"""Tests for the scene component.

scene exists to answer a measured defect: the first two films were 93% stills
and flat cards, which bang-motion's anti-PPT rules call a slideshow with
lighting. Its whole job is to put a persisting world, several elements that
arrive across the beat, and a moving camera into one beat. Each of those three
is tested as a pixel fact, because a scene that silently renders a static card
would pass every structural test and still be the bug.
"""
from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio.film import graphics as G  # noqa: E402
from studio.film.cards import CardStyle  # noqa: E402

STYLE = CardStyle()


def _pic(tmp: Path, w=2400, h=1600) -> str:
    """A picture with a bright side and a dark side, so a camera move shows."""
    rng = np.random.default_rng(3)
    a = rng.integers(40, 70, (h, w, 3), dtype=np.uint8)
    a[:, : w // 2] += 150
    p = tmp / "world.png"
    Image.fromarray(a).save(p)
    return str(p)


def _spec(seconds=6.0, **args) -> G.GraphicSpec:
    base = {"e1": "0.05 FIGURE $150,000", "e2": "0.45 LINE Valued in New York"}
    base.update(args)
    return G.GraphicSpec(component="scene", seconds=seconds, args=base)


def _frames(spec) -> list[np.ndarray]:
    out = []
    for b in G._REGISTRY["scene"].frames(spec, STYLE):
        out.append(np.frombuffer(b, dtype=np.uint8)
                   .reshape(spec.height, spec.width, 3).astype(np.int16))
    return out


def _err(**args) -> str:
    with pytest.raises(G.GraphicError) as e:
        _spec(**args).validate()
    return str(e.value)


# ------------------------------------------------- the three things it owes ---

def test_the_elements_arrive_across_the_beat_not_at_its_start():
    """The defining difference from `statement`, which lands everything in the
    first 400 ms. Sample at the moments between arrivals and require the
    amount of drawn text to keep rising."""
    spec = _spec(seconds=9.0, e1="0.05 FIGURE 93", e2="0.40 LINE Test holes dug",
                 e3="0.75 NOTE Not one held a stone")
    fr = _frames(spec)
    fps = spec.fps
    bright = [int((fr[int(t * fps)] > 200).sum()) for t in (0.5, 3.9, 7.2)]
    assert bright[0] < bright[1] < bright[2], bright


def test_the_camera_moves_through_the_world(tmp_path):
    """Compare the picture region at the start and end. A static card would
    leave them identical."""
    spec = _spec(seconds=6.0, src=_pic(tmp_path), move="arc")
    fr = _frames(spec)
    right = slice(int(spec.width * 0.62), spec.width)
    a, b = fr[0][:, right], fr[-1][:, right]
    assert np.abs(a - b).mean() > 1.0


def test_move_still_really_holds_the_world_still(tmp_path):
    """The escape hatch must work, or a scene that needs stillness cannot
    have it. Only the text may change between the first and last frame."""
    spec = _spec(seconds=6.0, src=_pic(tmp_path), move="still")
    fr = _frames(spec)
    right = slice(int(spec.width * 0.70), spec.width)
    assert np.abs(fr[0][:, right] - fr[-1][:, right]).mean() < 0.01


def test_the_text_side_is_darkened_so_words_read(tmp_path):
    """The dark pocket. Without it a white word lands on whatever the
    photograph has there. The left must be darker than the right."""
    spec = _spec(seconds=5.0, src=_pic(tmp_path), move="still")
    first = _frames(spec)[0]
    # The source picture is BRIGHTER on the left, so if the left is darker in
    # the render, only the scrim can have done it.
    left = first[:, : int(spec.width * 0.22)].mean()
    right = first[:, int(spec.width * 0.78):].mean()
    assert left < right, (left, right)


def test_one_hit_per_arrival_on_a_whole_frame():
    spec = _spec(seconds=8.0, e1="0.10 FIGURE 93", e2="0.40 RULE",
                 e3="0.70 NOTE A note")
    times = G.sound_at(spec)
    assert len(times) == 3
    for t in times:
        assert abs(t * spec.fps - round(t * spec.fps)) < 1e-6


# ----------------------------------------------------------------- guards ---

def test_a_single_element_is_refused_as_the_thing_it_replaces():
    msg = _err(e2="")
    assert "at least 2" in msg and "slideshow" in msg


def test_elements_must_build_in_order():
    assert "not after" in _err(e1="0.60 FIGURE 93", e2="0.20 LINE Later")


def test_an_arrival_in_the_last_tenth_is_refused():
    assert "last tenth" in _err(e2="0.97 LINE Too late")


def test_two_figures_compete_and_are_refused():
    assert "one FIGURE" in _err(e2="0.5 FIGURE 93")


def test_a_short_beat_cannot_hold_a_scene():
    """Under four seconds the arrivals overlap and it is a card again."""
    with pytest.raises(G.GraphicError) as e:
        _spec(seconds=2.0).validate()
    assert "at least 4.0 s" in str(e.value)


def test_an_unknown_element_kind_is_named():
    assert "BANNER" in _err(e2="0.5 BANNER Nope")


def test_a_malformed_element_says_the_shape_it_wants():
    assert "<fraction>" in _err(e2="0.5")


def test_text_too_wide_for_the_frame_is_refused():
    assert "shorten it" in _err(e2="0.5 LINE " + "a very long sentence " * 12)


def test_a_missing_picture_is_named():
    assert "nowhere.jpg" in _err(src="nowhere.jpg")


def test_an_unknown_move_lists_the_moves():
    assert "orbit" in _err(move="orbit")


def test_scene_is_registered_and_reaches_check():
    assert "scene" in G.components()


def test_a_six_element_scene_is_refused():
    assert "at most 5" in _err(e3="0.2 NOTE c", e4="0.3 NOTE d",
                               e5="0.5 NOTE e", e6="0.6 NOTE f")
