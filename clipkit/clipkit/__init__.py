"""clipkit - a CPU-only short-form clip pipeline.

Transcribe once, shortlist moments, then cut / reframe / caption / render in a
single ffmpeg pass.
"""

from .captions import CaptionStyle, build_ass, write_ass
from .moments import Moment, find_moments
from .render import ClipSpec, RenderError, duration, probe, render
from .transcribe import Segment, Word, transcribe, words_in_range

__all__ = [
    "CaptionStyle",
    "ClipSpec",
    "Moment",
    "RenderError",
    "Segment",
    "Word",
    "build_ass",
    "duration",
    "find_moments",
    "probe",
    "render",
    "transcribe",
    "words_in_range",
    "write_ass",
]
