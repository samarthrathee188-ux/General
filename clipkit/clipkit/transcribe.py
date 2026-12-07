"""Word-level transcription with faster-whisper, cached to JSON.

CPU-only by design. `int8` quantisation is what makes the `small` model
usable on a laptop without a discrete GPU.
"""

from __future__ import annotations

import json
import os
from dataclasses import asdict, dataclass
from pathlib import Path

_MODEL_CACHE: dict[tuple[str, str], object] = {}


@dataclass
class Word:
    start: float
    end: float
    text: str


@dataclass
class Segment:
    start: float
    end: float
    text: str
    words: list[Word]


def _load_model(model_size: str, compute_type: str):
    key = (model_size, compute_type)
    if key not in _MODEL_CACHE:
        from faster_whisper import WhisperModel

        _MODEL_CACHE[key] = WhisperModel(
            model_size,
            device="cpu",
            compute_type=compute_type,
            cpu_threads=os.cpu_count() or 4,
        )
    return _MODEL_CACHE[key]


def transcribe(
    media: str | Path,
    model_size: str = "small",
    compute_type: str = "int8",
    language: str | None = "en",
    cache: bool = True,
) -> list[Segment]:
    """Transcribe `media` and return segments carrying word-level timings.

    Results are cached beside the media file as `<name>.words.json` so that
    re-cutting the same source costs nothing.
    """
    media = Path(media)
    cache_path = media.with_suffix(".words.json")

    if cache and cache_path.exists():
        raw = json.loads(cache_path.read_text())
        return [
            Segment(
                start=s["start"],
                end=s["end"],
                text=s["text"],
                words=[Word(**w) for w in s["words"]],
            )
            for s in raw
        ]

    model = _load_model(model_size, compute_type)
    seg_iter, _info = model.transcribe(
        str(media),
        language=language,
        word_timestamps=True,
        vad_filter=True,
        beam_size=1,
    )

    segments: list[Segment] = []
    for s in seg_iter:
        words = [
            Word(start=float(w.start), end=float(w.end), text=w.word.strip())
            for w in (s.words or [])
            if w.word.strip()
        ]
        if not words:
            continue
        segments.append(
            Segment(start=float(s.start), end=float(s.end), text=s.text.strip(), words=words)
        )

    if cache:
        cache_path.write_text(json.dumps([asdict(s) for s in segments], indent=1))

    return segments


def words_in_range(segments: list[Segment], start: float, end: float) -> list[Word]:
    """Return words overlapping [start, end), re-timed to the clip's own zero."""
    out: list[Word] = []
    for seg in segments:
        for w in seg.words:
            if w.end <= start or w.start >= end:
                continue
            out.append(
                Word(
                    start=max(0.0, w.start - start),
                    end=min(end - start, w.end - start),
                    text=w.text,
                )
            )
    return out
