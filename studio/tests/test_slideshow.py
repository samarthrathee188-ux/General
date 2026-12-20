"""Tests for the slideshow detector.

The laws are ported from bang-motion (MIT), which names the failure mode the
first two Varnish films had. These tests exist because the detector is the
only thing standing between a script and another twenty minutes of lit
slideshow, and a detector that quietly never fires is worse than none.
"""
from __future__ import annotations
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio.film import parse, slideshow_warnings  # noqa: E402
from studio.film.script import RUN_LIMIT, STATIC_SHARE  # noqa: E402

WORDS = " ".join(["word"] * 40) + "."


def _script(beats: list[str]) -> str:
    return "\n\n".join(f"{d}\n\n{WORDS}" for d in beats) + "\n"


def _statements(n: int) -> list[str]:
    return [f"[gfx: statement | text=LINE {i}]" for i in range(n)]


def _moving(n: int) -> list[str]:
    kinds = ["[gfx: ledger | rows=A=2;B=3 | total=5]",
             "[gfx: bars | series=X=1;Y=2]",
             "[gfx: timeline | dates=1871=ONE;1872=TWO]"]
    return [kinds[i % len(kinds)] for i in range(n)]


def _warn(beats: list[str]) -> str:
    return " || ".join(slideshow_warnings(parse(_script(beats))))


def test_a_short_script_is_not_judged():
    """Five beats cannot be a slideshow; do not nag over a teaser."""
    assert slideshow_warnings(parse(_script(_statements(5)))) == []


def test_a_long_run_of_one_component_is_named_with_its_first_beat():
    w = _warn(_statements(4) + _moving(8))
    assert "4 'statement' beats in a row" in w
    assert "beats 0+" in w


def test_a_run_at_the_limit_is_allowed():
    """Three is the documented limit. Exactly three must not warn, or every
    script warns and the warning stops being read."""
    w = _warn(_statements(3) + _moving(9))
    assert "in a row" not in w


def test_the_static_share_is_measured_and_reported():
    w = _warn(_statements(9) + _moving(1))
    assert "9 of 10 beats" in w and "90%" in w
    assert f"{STATIC_SHARE:.0%}" in w


def test_a_moving_film_passes_clean():
    assert slideshow_warnings(parse(_script(_moving(12)))) == []


def test_images_count_as_static_even_with_a_push_in():
    """A Ken Burns push is the exact motion bang-motion calls a template, so
    an image must not buy its way out of the static count."""
    beats = ["[img: a.jpg]"] * 8 + _moving(2)
    w = _warn(beats)
    assert "8 of 10 beats are a still" in w


def test_a_long_stretch_with_no_motion_is_timed_and_located():
    """Twenty statements at 40 words each is about four minutes of nothing,
    comfortably past the three-minute limit."""
    w = _warn(_moving(1) + _statements(20) + _moving(1))
    assert "minutes pass with nothing" in w
    assert "beats 1+" in w


def test_a_clip_resets_the_motion_gap():
    """The same length of statements, broken by one clip, must not warn
    about the gap - otherwise the check cannot be satisfied."""
    half = _statements(10)   # about two minutes each, so neither half alone warns
    w = _warn(_moving(1) + half + ["[clip: shot.mp4]"] + half + _moving(1))
    assert "minutes pass with nothing" not in w


def test_title_cards_are_not_counted_as_beats():
    """A chapter card is silent punctuation, not a scene; counting it would
    let a script dodge the static share by adding chapters."""
    with_titles = []
    for i, b in enumerate(_statements(9) + _moving(1)):
        with_titles.append(f"[title: PART {i} | sub]")
        with_titles.append(b)
    assert "9 of 10 beats" in _warn(with_titles)


def test_every_warning_says_what_to_do_about_it():
    """A warning that only names a sin gets ignored. Each must carry a fix."""
    for w in slideshow_warnings(parse(_script(_statements(14)))):
        assert any(k in w for k in ("parallax", "carry one subject",
                                    "Put a clip", "a graphic that builds")), w


def test_the_detector_fires_on_the_real_video_two_script():
    """The script that was actually built and rejected. If the detector does
    not fire on it, it measures nothing."""
    p = Path(__file__).resolve().parents[2] / "scripts/02-diamond-hoax/script.film.md"
    if not p.is_file():
        pytest.skip("video two script not in this checkout")
    warns = slideshow_warnings(parse(p.read_text()))
    assert any("slideshow" in w for w in warns), warns
    assert any("90%" in w or "93%" in w for w in warns), warns


def test_constants_are_the_documented_ones():
    assert RUN_LIMIT == 3
    assert STATIC_SHARE == 0.55
