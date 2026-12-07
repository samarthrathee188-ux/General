"""Checks on the generated ASS: structure, and no blank gaps mid-speech.

A caption that blinks out between cards reads as a glitch on a phone, so
coverage is treated as a correctness property, not a style preference.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from clipkit.captions import CaptionStyle, build_ass  # noqa: E402
from clipkit.transcribe import Word  # noqa: E402

STYLE_FIELDS = 23
EVENT_FIELDS = 10


def _words(spec: list[tuple[float, float, str]]) -> list[Word]:
    return [Word(start=s, end=e, text=t) for s, e, t in spec]


SPEECH = _words(
    [
        (0.00, 0.24, "Here"), (0.24, 0.42, "is"), (0.42, 0.58, "the"),
        (0.58, 0.78, "thing"), (0.78, 1.06, "nobody"), (1.06, 1.52, "tells"),
        (1.52, 1.76, "you."),
        # a real pause, then speech resumes
        (3.40, 3.62, "Most"), (3.62, 3.90, "people"), (3.90, 4.30, "quit."),
    ]
)


def _events(ass: str) -> list[tuple[float, float]]:
    out = []
    for line in ass.splitlines():
        if not line.startswith("Dialogue:"):
            continue
        parts = line.split(",", 9)
        out.append((_secs(parts[1]), _secs(parts[2])))
    return out


def _secs(stamp: str) -> float:
    h, m, s = stamp.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def test_header_field_counts_match_format_lines():
    ass = build_ass(SPEECH)
    style_fmt = next(l for l in ass.splitlines() if l.startswith("Format: Name"))
    style_row = next(l for l in ass.splitlines() if l.startswith("Style: "))
    assert len(style_fmt.split(",")) == STYLE_FIELDS
    assert len(style_row.split(",")) == STYLE_FIELDS

    ev_fmt = next(l for l in ass.splitlines() if l.startswith("Format: Layer"))
    assert len(ev_fmt.split(",")) == EVENT_FIELDS
    for line in ass.splitlines():
        if line.startswith("Dialogue:"):
            assert len(line.split(",", 9)) == EVENT_FIELDS


def test_every_word_is_the_active_word_exactly_once():
    ass = build_ass(SPEECH)
    highlighted = re.findall(r"\\fscx112\\fscy112\}([^{]+)\{", ass)
    assert len(highlighted) == len(SPEECH)
    assert [h.strip() for h in highlighted] == [w.text.upper() for w in SPEECH]


def test_no_gap_while_someone_is_speaking():
    """Within a run of speech, some caption must be on screen at all times."""
    ass = build_ass(SPEECH)
    events = sorted(_events(ass))
    assert events

    # Sample at 20ms through each word; a caption must cover every sample.
    uncovered = []
    for w in SPEECH:
        t = w.start + 0.02
        if not any(s <= t < e for s, e in events):
            uncovered.append((w.text, round(t, 2)))
    assert not uncovered, f"no caption on screen during: {uncovered}"


def test_events_do_not_overlap():
    events = sorted(_events(build_ass(SPEECH)))
    for (s1, e1), (s2, _e2) in zip(events, events[1:]):
        assert e1 <= s2 + 1e-6, f"overlapping events: {e1} > {s2}"


def test_long_pause_clears_the_screen():
    """A 1.6s silence should not leave a stale card sitting there."""
    events = sorted(_events(build_ass(SPEECH)))
    covered_at_mid_pause = [1 for s, e in events if s <= 2.6 < e]
    assert not covered_at_mid_pause, "card lingered through a long pause"


def test_caption_sits_above_platform_ui():
    style = CaptionStyle()
    assert style.margin_v >= 420, "captions would sit under the app's own UI"


if __name__ == "__main__":
    import pytest

    raise SystemExit(pytest.main([__file__, "-v"]))
