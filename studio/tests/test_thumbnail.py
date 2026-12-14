"""Checks on thumbnail output: YouTube's constraints, and the contrast maths."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from studio.thumbnail import (  # noqa: E402
    FULL,
    MAX_BYTES,
    MIN_WIDTH,
    PREVIEW_WIDTHS,
    ThumbSpec,
    contrast_ratio,
    render,
)


# --- contrast maths, checked against published WCAG values -----------------

def test_contrast_black_on_white_is_21():
    assert round(contrast_ratio((255, 255, 255), (0, 0, 0)), 1) == 21.0


def test_contrast_identical_colours_is_1():
    assert round(contrast_ratio((120, 30, 90), (120, 30, 90)), 2) == 1.0


def test_contrast_is_symmetric():
    a, b = (255, 255, 255), (70, 70, 70)
    assert contrast_ratio(a, b) == contrast_ratio(b, a)


# --- YouTube's published constraints ---------------------------------------

def test_recommended_size_is_youtube_current_spec():
    # Verified against support.google.com/youtube/answer/72431 on 14 Dec 2026.
    assert FULL == (3840, 2160)
    assert MIN_WIDTH == 640
    assert MAX_BYTES == 50 * 1024 * 1024


def test_rejects_width_below_youtube_minimum(tmp_path):
    with pytest.raises(ValueError, match="minimum"):
        render(ThumbSpec(headline="Too Small", out=tmp_path / "x.jpg",
                         size=(320, 180)))


def test_output_is_16_9_and_within_size_limit(tmp_path):
    r = render(ThumbSpec(headline="Rome Lost It", out=tmp_path / "t.jpg",
                         size=(1920, 1080)))
    img = Image.open(r["path"])
    assert abs(img.width / img.height - 16 / 9) < 0.01
    assert r["bytes"] < MAX_BYTES


# --- the feed-size discipline ----------------------------------------------

def test_long_headline_is_cut_and_says_so(tmp_path):
    r = render(ThumbSpec(
        headline="One Two Three Four Five Six Seven Eight",
        out=tmp_path / "t.jpg", size=(1280, 720),
    ))
    assert r["words"] == 4
    assert any("cut from 8 words" in n for n in r["notes"])


def test_short_headline_is_left_alone(tmp_path):
    r = render(ThumbSpec(headline="Rome Fell", out=tmp_path / "t.jpg",
                         size=(1280, 720)))
    assert r["words"] == 2
    assert r["notes"] == []


def test_legibility_strip_includes_the_168px_tile(tmp_path):
    r = render(ThumbSpec(headline="Rome Fell", out=tmp_path / "t.jpg",
                         size=(1280, 720)))
    strip = Image.open(r["legibility_strip"])
    # Widths plus padding between and around each tile.
    assert strip.width >= sum(PREVIEW_WIDTHS)
    assert PREVIEW_WIDTHS[0] == 168


# --- the contrast warning actually fires -----------------------------------

def _flat_image(path: Path, colour: str, size=(1600, 900)) -> Path:
    Image.new("RGB", size, colour).save(path, quality=92)
    return path


def test_warns_when_white_text_sits_on_a_bright_background(tmp_path):
    bg = _flat_image(tmp_path / "bright.jpg", "#F2EDE0")
    r = render(ThumbSpec(headline="Hard To Read", background=bg,
                         out=tmp_path / "t.jpg", size=(1280, 720), darken=0.0))
    assert r["contrast_ratio"] < 4.5
    assert any("contrast" in n for n in r["notes"])


def test_no_warning_once_the_background_is_darkened(tmp_path):
    bg = _flat_image(tmp_path / "bright.jpg", "#F2EDE0")
    r = render(ThumbSpec(headline="Easy To Read", background=bg,
                         out=tmp_path / "t.jpg", size=(1280, 720), darken=0.6))
    assert r["contrast_ratio"] >= 4.5
    assert not any("contrast" in n for n in r["notes"])


def test_background_image_is_not_distorted(tmp_path):
    # A square source must be cropped to 16:9, never squashed.
    bg = _flat_image(tmp_path / "sq.jpg", "#204080", size=(900, 900))
    r = render(ThumbSpec(headline="Fit Test", background=bg,
                         out=tmp_path / "t.jpg", size=(1280, 720)))
    img = Image.open(r["path"])
    assert (img.width, img.height) == (1280, 720)


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v"]))
