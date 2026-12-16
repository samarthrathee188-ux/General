"""SRT captions, built from the script rather than from transcription.

Long-form takes an uploaded caption file, not burned-in text: burning is a
Shorts convention and costs a full re-encode.

The obvious approach - run speech recognition over the narration - is wrong
here, and measurably so. Asked to caption our own synthetic narration, a
`base` Whisper model turned "The warehouses filled slowly, then all at once"
into "The warehouse is filled slowly than all at once." We already hold the
exact words, so transcribing them can only lose information.

Instead each beat's known text is split into sentence-sized cues and its
measured duration shared out by character count. Synthetic speech runs at a
near-constant rate, so that lands within a fraction of a second, and the
words are exactly right - which is what a caption is for.
"""

from __future__ import annotations

import re
from pathlib import Path

SENTENCE = re.compile(r"(?<=[.!?])\s+")


def _stamp(t: float) -> str:
    t = max(0.0, t)
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")


def _split(text: str, max_chars: int) -> list[str]:
    """Sentences, with an over-long one broken at a word boundary."""
    out: list[str] = []
    for part in SENTENCE.split(text.strip()):
        part = " ".join(part.split())
        while len(part) > max_chars:
            cut = part.rfind(" ", 0, max_chars)
            if cut <= 0:
                break
            out.append(part[:cut])
            part = part[cut + 1:]
        if part:
            out.append(part)
    return out


def from_script(beats, rows, out: Path, max_chars: int = 84,
                lead_out: float = 0.0) -> Path:
    """Write an SRT from the script's own words and the measured timeline.

    `rows` is the timeline: one entry per beat with `start` and `duration`.
    A beat with no narration (a card holding in silence) produces no cues.
    """
    cues: list[tuple[float, float, str]] = []

    for beat, row in zip(beats, rows):
        text = (beat.text or "").strip()
        if not text:
            continue
        pieces = _split(text, max_chars)
        if not pieces:
            continue

        # The tail added after each beat is breath, not speech, so share out
        # only the spoken part. Fall back to the full duration if unknown.
        spoken = max(0.1, row["duration"] - lead_out)
        total_chars = sum(len(p) for p in pieces)
        t = row["start"]
        for p in pieces:
            share = (len(p) / total_chars) if total_chars else 1.0 / len(pieces)
            d = spoken * share
            cues.append((t, t + d, p))
            t += d

    blocks = [
        f"{i}\n{_stamp(a)} --> {_stamp(b)}\n{text}\n"
        for i, (a, b, text) in enumerate(cues, start=1)
    ]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(blocks), encoding="utf-8")
    return out


def from_audio(wav: Path, out: Path, model_size: str = "small",
               max_chars: int = 84) -> Path | None:
    """Transcribe instead. Only for narration this tool did not write.

    Returns None when faster-whisper is not installed.
    """
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        return None

    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(str(wav), language="en", vad_filter=True)

    blocks, n = [], 0
    for seg in segments:
        for piece in _split(seg.text, max_chars):
            n += 1
            blocks.append(f"{n}\n{_stamp(seg.start)} --> {_stamp(seg.end)}\n{piece}\n")

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(blocks), encoding="utf-8")
    return out
