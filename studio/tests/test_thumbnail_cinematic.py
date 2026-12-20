"""Tests for the cinematic thumbnail school.

Measured on the eight highest-view videos across this niche: seven of eight
carry a human face that is never the creator's, red is the single saturated
colour in six, the text runs two to four words usually across two weights,
and two of eight put a red arrow on the subject. These tests hold the
renderer to that, and to the one thing that ruins it - words printed over
a face.
"""
from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio.thumbnail import ThumbSpec, ThumbError, render  # noqa: E402

SIZE = (1280, 720)      # the tests run small; the design rules are relative


def _bg(tmp: Path, name="bg.png", colour=(30, 120, 190)) -> str:
    a = np.zeros((900, 1600, 3), dtype=np.uint8)
    a[:, :] = colour
    p = tmp / name
    Image.fromarray(a).save(p)
    return str(p)


def _face(tmp: Path, w=600, h=760) -> str:
    """A plate with a white border, like the period book plates we have."""
    a = np.full((h, w, 3), 245, dtype=np.uint8)
    a[40:h - 40, 40:w - 40] = 120
    p = tmp / "face.png"
    Image.fromarray(a).save(p)
    return str(p)


def _spec(tmp: Path, **kw) -> ThumbSpec:
    base = dict(headline="THE DIAMONDS WERE REAL", size=SIZE,
                out=tmp / "t.jpg", background=_bg(tmp))
    base.update(kw)
    return ThumbSpec(**base)


def test_desaturate_leaves_the_accent_the_only_saturated_thing(tmp_path):
    """Six of the eight do this. Measure saturation, do not take it on faith."""
    plain = render(_spec(tmp_path, out=tmp_path / "a.jpg"))
    muted = render(_spec(tmp_path, out=tmp_path / "b.jpg", desaturate=0.9))
    def sat(p):
        hsv = Image.open(p).convert("HSV")
        return np.asarray(hsv)[:, :, 1].mean()
    assert sat(muted["path"]) < sat(plain["path"]) * 0.5


def test_the_subject_is_placed_and_its_white_border_is_cut(tmp_path):
    """An inset oval, not an expanded one. Expanding keeps exactly the border
    it is meant to remove, which was the first version's bug. The plate here
    is near-white (245) around a grey interior, so count how much of that
    near-white survives inside the subject's own span."""
    r = render(_spec(tmp_path, subject=_face(tmp_path), subject_side="right",
                     darken=0.0))
    span = r["subject_span"]
    assert span is not None
    img = np.asarray(Image.open(r["path"]).convert("L"))
    inside = img[:, span[0]:span[1]]
    near_white = float((inside > 225).mean())
    assert near_white < 0.02, f"{near_white:.1%} of the subject is still its white plate border"


def test_the_headline_never_prints_over_the_subject(tmp_path):
    """The fault that ruins it. The type block's right edge, stroke included,
    must stop before the subject begins - asserted from the measured extents
    rather than guessed at from pixels."""
    for headline in ("THE DIAMONDS WERE REAL", "UNPARALLELED", "A", "THE MINE"):
        r = render(_spec(tmp_path, headline=headline, out=tmp_path / "o.jpg",
                         subject=_face(tmp_path), subject_side="right"))
        text, span = r["text_box"], r["subject_span"]
        assert text[1] <= span[0], f"{headline!r}: text ends at {text[1]}, subject starts at {span[0]}"


def test_the_headline_clears_a_subject_on_the_left_too(tmp_path):
    for headline in ("THE DIAMONDS WERE REAL", "UNPARALLELED"):
        r = render(_spec(tmp_path, headline=headline, out=tmp_path / "l.jpg",
                         anchor="right", subject=_face(tmp_path), subject_side="left"))
        text, span = r["text_box"], r["subject_span"]
        assert text[0] >= span[1], f"{headline!r}: text starts at {text[0]}, subject ends at {span[1]}"


def test_a_small_subject_warns_with_the_measured_upscale(tmp_path):
    """Our period portraits are about 274x337. The tool must say so rather
    than quietly ship a soft face."""
    small = tmp_path / "small.png"
    Image.fromarray(np.full((337, 274, 3), 110, dtype=np.uint8)).save(small)
    s = _spec(tmp_path, subject=str(small))
    render(s)
    assert any("upscaled" in n and "read soft" in n for n in s.notes), s.notes


def test_a_large_subject_does_not_warn(tmp_path):
    s = _spec(tmp_path, subject=_face(tmp_path, w=1400, h=1800))
    render(s)
    assert not any("read soft" in n for n in s.notes), s.notes


def test_a_missing_subject_is_named(tmp_path):
    with pytest.raises(ThumbError) as e:
        render(_spec(tmp_path, subject=str(tmp_path / "nope.png")))
    assert "nope.png" in str(e.value)


def test_the_kicker_is_drawn_in_the_accent(tmp_path):
    """Two weights, not one. The kicker must appear and carry the accent."""
    none = render(_spec(tmp_path, out=tmp_path / "n.jpg", accent="#D81E28"))
    with_k = render(_spec(tmp_path, out=tmp_path / "k.jpg", accent="#D81E28",
                          kicker="Two prospectors, 1872"))
    def red(p):
        a = np.asarray(Image.open(p).convert("RGB")).astype(np.int16)
        return int(((a[:, :, 0] > 150) & (a[:, :, 1] < 90) & (a[:, :, 2] < 90)).sum())
    assert red(with_k["path"]) > red(none["path"]) * 1.2


def test_the_arrow_needs_a_subject_to_point_at(tmp_path):
    """An arrow pointing at nothing is noise, so it is simply not drawn."""
    a = render(_spec(tmp_path, out=tmp_path / "a.jpg", arrow=True))
    b = render(_spec(tmp_path, out=tmp_path / "b.jpg", arrow=False))
    assert Image.open(a["path"]).tobytes() == Image.open(b["path"]).tobytes()


def test_contrast_is_still_measured_and_reported(tmp_path):
    r = render(_spec(tmp_path, subject=_face(tmp_path), desaturate=0.85,
                     kicker="Measured", arrow=True))
    assert r["contrast_ratio"] >= 4.5
    assert Path(r["legibility_strip"]).is_file()
