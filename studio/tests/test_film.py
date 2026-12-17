"""Checks on the long-form assembler.

No ffmpeg and no piper: these cover the parsing, timing and caption logic,
which is where the two real bugs in this tool were found.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from studio.film.build import FilmSpec, beat_duration, chapter_list, timeline  # noqa: E402
from studio.film.captions import _split, from_script  # noqa: E402
from studio.film.narrate import Track  # noqa: E402
from studio.film.script import ScriptError, check, parse  # noqa: E402

SCRIPT = """---
title: Test film
---

## Cold open

[img: a.jpg]
First beat. Two sentences here.

[card: ROUGH PRICES | 2019 to 2026 | down 46 per cent]

## Act one

[img: b.jpg]
Second beat, the last before a heading.

## Act two

[img: c.jpg]
Third beat.
"""


# --- parsing ---------------------------------------------------------------

def test_front_matter_and_beats():
    s = parse(SCRIPT)
    assert s.title == "Test film"
    assert len(s.beats) == 4
    assert [b.kind for b in s.beats] == ["img", "card", "img", "img"]


def test_heading_does_not_blank_the_beat_above_it():
    """The bug this tool shipped with.

    A heading flushes the beat above it, and the next directive flushes
    again immediately. An unconditional write blanked what the first flush
    had just set, silently losing the last paragraph of every chapter.
    """
    s = parse(SCRIPT)
    assert s.beats[2].text == "Second beat, the last before a heading."
    assert s.beats[0].text == "First beat. Two sentences here."


def test_no_narration_is_lost_anywhere():
    s = parse(SCRIPT)
    spoken = " ".join(b.text for b in s.beats if b.text)
    for phrase in ("First beat", "Second beat", "Third beat"):
        assert phrase in spoken


def test_silent_card_keeps_empty_text():
    s = parse(SCRIPT)
    assert s.beats[1].kind == "card"
    assert s.beats[1].text == ""


def test_chapters_in_order_without_duplicates():
    assert parse(SCRIPT).chapters() == ["Cold open", "Act one", "Act two"]


def test_card_lines_split_on_pipe():
    s = parse(SCRIPT)
    assert s.beats[1].lines == ["ROUGH PRICES", "2019 to 2026", "down 46 per cent"]


def test_narration_before_any_visual_is_refused():
    with pytest.raises(ScriptError, match="before any visual"):
        parse("Words with no image above them.")


def test_empty_script_is_refused():
    with pytest.raises(ScriptError, match="no visual directives"):
        parse("---\ntitle: x\n---\n\n## Only a heading\n")


def test_check_reports_missing_images(tmp_path):
    s = parse(SCRIPT)
    problems = check(s, tmp_path)
    assert sum("image not found" in p for p in problems) == 3


def test_check_flags_an_overlong_card():
    s = parse("[card: a | b | c | d]\nWords.\n")
    assert any("three is the most" in p for p in check(s, Path(".")))


# --- timing ----------------------------------------------------------------

def _tracks(seconds):
    return [None if x is None else Track(Path("x.wav"), x, 10) for x in seconds]


def test_beat_duration_adds_the_tail():
    spec = FilmSpec(tail=0.35)
    assert beat_duration(Track(Path("x"), 10.0, 5), spec) == 10.35


def test_silent_beat_uses_the_card_hold():
    spec = FilmSpec(card_hold=3.0)
    assert beat_duration(None, spec) == 3.0


def test_timeline_starts_are_cumulative():
    s = parse(SCRIPT)
    spec = FilmSpec(tail=0.0, card_hold=3.0)
    rows = timeline(s.beats, _tracks([10.0, None, 20.0, 5.0]), spec)
    assert [r["start"] for r in rows] == [0.0, 10.0, 13.0, 33.0]
    assert sum(r["duration"] for r in rows) == 38.0


def test_chapters_always_begin_at_zero():
    """YouTube ignores every chapter unless the first is at 0:00."""
    rows = [{"chapter": "Later", "start": 42.0}, {"chapter": "Even later", "start": 90.0}]
    assert chapter_list(rows)[0] == ("0:00", "Open")


def test_chapter_timestamps_are_formatted_for_youtube():
    rows = [{"chapter": "A", "start": 0.0}, {"chapter": "B", "start": 3725.0}]
    assert chapter_list(rows) == [("0:00", "A"), ("1:02:05", "B")]


# --- captions --------------------------------------------------------------

def test_captions_use_the_script_text_exactly(tmp_path):
    """Transcribing our own narration loses words; the script does not.

    A base Whisper model turned "The warehouses filled slowly, then all at
    once" into "The warehouse is filled slowly than all at once".
    """
    s = parse(SCRIPT)
    spec = FilmSpec(tail=0.0, card_hold=3.0)
    rows = timeline(s.beats, _tracks([6.0, None, 4.0, 2.0]), spec)
    out = from_script(s.beats, rows, tmp_path / "t.srt")
    text = out.read_text()

    words = lambda t: re.sub(r"[^a-z0-9 ]", " ", t.lower()).split()
    from_srt = words(" ".join(
        b.split("\n", 2)[2] for b in text.strip().split("\n\n") if b.count("\n") >= 2
    ))
    from_src = words(" ".join(b.text for b in s.beats if b.text))
    assert from_srt == from_src


def test_silent_beats_produce_no_cues(tmp_path):
    s = parse(SCRIPT)
    rows = timeline(s.beats, _tracks([6.0, None, 4.0, 2.0]), FilmSpec())
    text = from_script(s.beats, rows, tmp_path / "t.srt").read_text()
    assert "ROUGH PRICES" not in text


def test_cues_never_overlap_or_run_backwards(tmp_path):
    s = parse(SCRIPT)
    rows = timeline(s.beats, _tracks([6.0, None, 4.0, 2.0]), FilmSpec())
    text = from_script(s.beats, rows, tmp_path / "t.srt").read_text()

    def sec(t):
        h, m, rest = t.split(":")
        sx, ms = rest.split(",")
        return int(h) * 3600 + int(m) * 60 + int(sx) + int(ms) / 1000

    spans = [(sec(a), sec(b)) for a, b in
             re.findall(r"([\d:,]+) --> ([\d:,]+)", text)]
    assert spans
    for a, b in spans:
        assert b > a
    for (_, end), (start, _) in zip(spans, spans[1:]):
        assert start >= end - 1e-6


def test_long_sentence_is_broken_at_a_word_boundary():
    long = "word " * 60
    for piece in _split(long.strip() + ".", max_chars=80):
        assert len(piece) <= 80
        assert not piece.startswith(" ")


def test_split_keeps_sentences_whole_when_they_fit():
    assert _split("One. Two. Three.", 84) == ["One.", "Two.", "Three."]


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v"]))


def test_gfx_directive_parses_component_and_args():
    s = parse("[gfx: stat | value=127 | label=PER CARAT]\nNarration.")
    assert s.beats[0].kind == "gfx"
    assert s.beats[0].component == "stat"
    assert s.beats[0].lines == ["value=127", "label=PER CARAT"]


def test_unknown_gfx_component_is_a_check_problem():
    s = parse("[gfx: piechart | value=1]\nWords.")
    problems = check(s, Path("."))
    assert any("piechart" in p and "beat 0" in p for p in problems)


def test_existing_directives_are_unchanged():
    s = parse("[card: A | B]\nWords.\n[title: T | sub]\nMore.")
    assert [b.kind for b in s.beats] == ["card", "title"]
