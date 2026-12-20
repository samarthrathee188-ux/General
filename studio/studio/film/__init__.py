"""film - assemble a long-form documentary from a script, stills and narration."""

from .build import (
    BuildError,
    FilmSpec,
    beat_duration,
    apply_music,
    build_audio,
    chapter_list,
    mux,
    preflight,
    render_beat,
    timeline,
    write_sidecars,
)
from .cards import CardStyle, data_card, title_card
from .narrate import NarrationError, Track, speak, speak_all, wav_seconds
from .script import (
    Beat, FilmScript, ScriptError, check, load, parse, slideshow_warnings,
)

__all__ = [
    "slideshow_warnings",
    "Beat", "BuildError", "CardStyle", "FilmScript", "FilmSpec",
    "NarrationError", "ScriptError", "Track",
    "apply_music", "beat_duration", "build_audio", "chapter_list", "check", "data_card",
    "load", "mux", "parse", "preflight", "render_beat", "speak", "speak_all",
    "timeline", "title_card", "wav_seconds", "write_sidecars",
]
