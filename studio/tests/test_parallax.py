"""Tests for the parallax shot renderer.

The expensive part (depth estimation) is never exercised here: every test
passes an explicit depth map, so the suite needs no model download and stays
fast. What is tested is the part that can silently publish a broken shot -
the guards, the easing, and the format contract the film assembler depends on.
"""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import parallax  # noqa: E402

pytest.importorskip("cv2")


def _image(tmp: Path, name="src.png", w=2000, h=1400) -> Path:
    """A picture with structure, so a remap that does nothing is detectable."""
    rng = np.random.default_rng(7)
    a = rng.integers(0, 255, (h, w, 3), dtype=np.uint8)
    a[:, : w // 2] = 20          # a dark block on the left
    p = tmp / name
    Image.fromarray(a).save(p)
    return p


def _depth(tmp: Path, name="d.png", w=2000, h=1400, flat=False) -> Path:
    """Near on the left, far on the right - or flat, to trip the guard."""
    if flat:
        a = np.full((h, w), 128, dtype=np.uint8)
    else:
        a = np.tile(np.linspace(255, 0, w, dtype=np.uint8), (h, 1))
    p = tmp / name
    Image.fromarray(a, mode="L").save(p)
    return p


def _probe(mp4: Path) -> dict:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_name,width,height,r_frame_rate,pix_fmt,nb_frames",
         "-show_entries", "format=duration", "-of", "default=nw=1", str(mp4)],
        capture_output=True, text=True, check=True).stdout
    return dict(line.split("=", 1) for line in out.strip().splitlines() if "=" in line)


def test_output_meets_the_format_contract(tmp_path):
    """1920x1080, 30fps, h264, yuv420p - or concat -c copy breaks later."""
    out = tmp_path / "shot.mp4"
    parallax.render(_image(tmp_path), out, depth=_depth(tmp_path), seconds=2.0)
    p = _probe(out)
    assert p["codec_name"] == "h264"
    assert (int(p["width"]), int(p["height"])) == (1920, 1080)
    assert p["r_frame_rate"] == "30/1"
    assert p["pix_fmt"] == "yuv420p"
    assert abs(float(p["duration"]) - 2.0) < 0.05


def test_requested_length_is_the_frame_count(tmp_path):
    out = tmp_path / "shot.mp4"
    r = parallax.render(_image(tmp_path), out, depth=_depth(tmp_path), seconds=3.0)
    assert r["frames"] == 90
    assert int(_probe(out)["nb_frames"]) == 90


def test_the_shot_actually_moves(tmp_path):
    """A renderer that returned the same frame 60 times would pass everything
    above. Compare the first and last frames as pixels."""
    out = tmp_path / "shot.mp4"
    parallax.render(_image(tmp_path), out, depth=_depth(tmp_path), seconds=2.0,
                    path="dolly", strength=0.04)
    frames = []
    for t in ("0", "1.9"):
        png = tmp_path / f"f{t}.png"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", t,
                        "-i", str(out), "-frames:v", "1", str(png)], check=True)
        frames.append(np.asarray(Image.open(png).convert("L"), dtype=np.int16))
    assert np.abs(frames[0] - frames[1]).mean() > 2.0


def test_depth_drives_the_move_not_just_the_zoom(tmp_path):
    """The point of parallax. Render the same picture twice with the depth
    gradient mirrored. A renderer that ignored depth - a plain pan, or a plain
    zoom - would produce two identical files. These must differ."""
    img = _image(tmp_path)
    near_left = _depth(tmp_path, "left.png")
    a = np.asarray(Image.open(near_left), dtype=np.uint8)[:, ::-1]
    near_right = tmp_path / "right.png"
    Image.fromarray(a, mode="L").save(near_right)

    frames = []
    for name, dep in (("a.mp4", near_left), ("b.mp4", near_right)):
        mp4 = tmp_path / name
        parallax.render(img, mp4, depth=dep, seconds=1.0, path="dolly",
                        strength=0.05, zoom=0.0)
        png = mp4.with_suffix(".png")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "0.9",
                        "-i", str(mp4), "-frames:v", "1", str(png)], check=True)
        frames.append(np.asarray(Image.open(png).convert("L"), dtype=np.int16))
    assert np.abs(frames[0] - frames[1]).mean() > 2.0


def test_flat_depth_is_refused_with_advice(tmp_path):
    with pytest.raises(parallax.ParallaxError) as e:
        parallax.render(_image(tmp_path), tmp_path / "o.mp4",
                        depth=_depth(tmp_path, flat=True), seconds=1.0)
    assert "flat" in str(e.value) and "push" in str(e.value)


def test_unknown_path_is_refused_before_any_work(tmp_path):
    with pytest.raises(parallax.ParallaxError) as e:
        parallax.render(_image(tmp_path), tmp_path / "o.mp4",
                        depth=_depth(tmp_path), path="orbit")
    assert "orbit" in str(e.value)
    assert not (tmp_path / "o.mp4").exists()


def test_excessive_strength_is_refused(tmp_path):
    """Past about 0.05 the holes behind foreground edges become visible.
    Refusing is better than shipping a shot with torn edges."""
    with pytest.raises(parallax.ParallaxError) as e:
        parallax.render(_image(tmp_path), tmp_path / "o.mp4",
                        depth=_depth(tmp_path), strength=0.9)
    assert "0.25" in str(e.value)


@pytest.mark.parametrize("bad,why", [
    ("0.1,0.1,0.1", "four numbers"),
    ("a,b,c,d", "four numbers"),
])
def test_bad_crop_text_is_refused(bad, why):
    with pytest.raises(parallax.ParallaxError) as e:
        parallax._crop(bad)
    assert why in str(e.value)


def test_crop_past_the_edge_is_refused(tmp_path):
    with pytest.raises(parallax.ParallaxError) as e:
        parallax.render(_image(tmp_path), tmp_path / "o.mp4",
                        depth=_depth(tmp_path), crop=(0.8, 0.1, 0.5, 0.5))
    assert "past the edge" in str(e.value)


def test_missing_image_is_named(tmp_path):
    with pytest.raises(parallax.ParallaxError) as e:
        parallax.render(tmp_path / "nope.jpg", tmp_path / "o.mp4")
    assert "nope.jpg" in str(e.value)


def test_a_mismatched_depth_map_is_resized_not_rejected(tmp_path):
    """Depth at half size is normal - the model may run on a smaller copy."""
    out = tmp_path / "o.mp4"
    parallax.render(_image(tmp_path), out,
                    depth=_depth(tmp_path, "half.png", w=1000, h=700), seconds=1.0)
    assert _probe(out)["pix_fmt"] == "yuv420p"


def test_cli_reports_the_rate(tmp_path):
    out = tmp_path / "o.mp4"
    rc = parallax.main(["shot", str(_image(tmp_path)), str(out),
                        "--depth", str(_depth(tmp_path)), "--seconds", "1"])
    assert rc == 0 and out.is_file()


def test_cli_returns_nonzero_on_a_bad_shot(tmp_path, capsys):
    rc = parallax.main(["shot", str(tmp_path / "missing.png"), str(tmp_path / "o.mp4")])
    assert rc == 1
    assert "parallax:" in capsys.readouterr().err
