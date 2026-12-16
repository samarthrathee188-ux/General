"""Narration: one audio file per beat, so visuals can be cut to real timings.

Synthesising per beat rather than in one pass is what lets each visual hold
for exactly as long as its narration, with no manual timing anywhere.

piper is called with -i (an input file) rather than stdin. Piping text into
a native process goes through the shell's encoding, which mangles anything
non-ASCII on Windows; a UTF-8 file does not.
"""

from __future__ import annotations

import subprocess
import wave
from dataclasses import dataclass
from pathlib import Path


class NarrationError(RuntimeError):
    pass


@dataclass
class Track:
    path: Path
    seconds: float
    words: int

    @property
    def wpm(self) -> float:
        return (self.words / self.seconds * 60.0) if self.seconds else 0.0


def wav_seconds(path: str | Path) -> float:
    with wave.open(str(path)) as w:
        return w.getnframes() / float(w.getframerate())


def _piper_cmd(python: str | None) -> list[str]:
    # Prefer the module form: it works wherever the package is importable,
    # including a venv whose Scripts directory is not on PATH.
    return [python or "python", "-m", "piper"] if python else ["piper"]


def speak(
    text: str,
    out: Path,
    model: str | Path,
    python: str | None = None,
    sentence_silence: float = 0.38,
) -> Track:
    """Synthesise one beat. Returns the file and its measured duration."""
    text = " ".join(text.split())
    if not text:
        raise NarrationError("nothing to speak")

    out.parent.mkdir(parents=True, exist_ok=True)
    src = out.with_suffix(".txt")
    src.write_text(text, encoding="utf-8")

    cmd = _piper_cmd(python) + [
        "-m", str(model),
        "-i", str(src),
        "-f", str(out),
        "--sentence-silence", str(sentence_silence),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not out.exists():
        raise NarrationError(
            "piper failed\n" + " ".join(cmd) + "\n" + (res.stderr or "")[-1500:]
        )
    return Track(path=out, seconds=wav_seconds(out), words=len(text.split()))


def speak_all(
    beats,
    outdir: Path,
    model: str | Path,
    python: str | None = None,
    on_beat=None,
) -> list[Track | None]:
    """One track per beat. A beat with no narration gets None."""
    tracks: list[Track | None] = []
    for b in beats:
        if not b.text:
            tracks.append(None)
        else:
            t = speak(b.text, outdir / f"vo_{b.index:03d}.wav", model, python)
            tracks.append(t)
        if on_beat:
            on_beat(b, tracks[-1])
    return tracks
