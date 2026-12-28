"""The people of the third film: one skin, carried by its bones. Kept so that a later film can rely on them."""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILM = ROOT / "studio/scene3d/film"


def test_every_part_is_there():
    has = {"clay.js": ["skinOf", "field", "bind", "carry"], "rig.js": ["track", "sprung", "solve", "skin", "ik", "floor", "block"], "fingers.js": ["skinHand", "pinch"], "live.js": ["liveHead"]}
    for f, names in has.items():
        t = (FILM / f).read_text(encoding="utf-8")
        assert not [n for n in names if not re.search(rf"export (function|const) {n}\b", t)], f


def test_a_films_own_sets_are_found():
    assert "MOD[b.set]||b.set" in (FILM / "film.js").read_text(encoding="utf-8") and "opt('sets'" in (FILM / "render.js").read_text(encoding="utf-8")


def test_stone_and_plaster_are_new_and_the_old_surfaces_are_as_they_were():
    t = (FILM / "surface.js").read_text(encoding="utf-8")
    assert " granite:{" in t and " lime: {" in t and " rough:{f:1.9,a:[.20,.14,0,.10],r:[.06,.08,0,0],b:[.003,.0024,0,.0010]}" in t


def test_shots_cut_a_line_in_two(tmp_path):
    line = {"text": "a b", "t0": 0.0, "t1": 4.0, "a": 0.1, "b": 3.8, "caps": [[0.1, 3.8, "a b"]]}
    (tmp_path / "timing.json").write_text(json.dumps({"dur": 4.0, "beats": [{"set": "x", "lines": [line]}]}))
    sys.path.insert(0, str(ROOT / "scripts/06-pyramid-door/film"))
    try:
        import shots
        shots.SHOTS = {"1": ("fair", "crowd", 0.0, 1.5), "2": ("coin", "palm", 1.5, 4.0)}
        j = shots.build(tmp_path, ["1", "2"])
    finally:
        sys.path.pop(0)
    a, b, end = j["beats"]
    assert (a["t0"], a["t1"], b["t0"], b["t1"]) == (0.0, 1.5, 1.5, 4.0) and a["lines"][0]["caps"] == b["lines"][0]["caps"] and end["set"] == "none"


def test_a_jump_in_one_corner_is_found_and_a_movement_is_not():
    import numpy as np
    sys.path.insert(0, str(ROOT / "studio"))
    try:
        import jumps
    finally:
        sys.path.pop(0)
    a = np.full((12, 180, 320), 40, "float32")
    for i in range(12):
        a[i, 40:60, 20 + 4 * i:60 + 4 * i] = 90          # something wide moves, four pixels a frame
    a[6:, 100:120, 260:280] = 120                         # a shadow is there from one frame to the next
    found = jumps.jumps(a)
    assert [f for f, *_ in found] == [6] and found[0][3:5] == (5, 13)
