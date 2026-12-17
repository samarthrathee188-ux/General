"""Checks on the motion-graphics renderer. These shell out to ffmpeg/ffprobe."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from studio.film.graphics import (  # noqa: E402
    GraphicError,
    GraphicSpec,
    parse_args,
    render_graphic,
)


def _probe(path: Path, entries: str) -> list[str]:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", entries,
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, check=True)
    return r.stdout.split()


def probe_seconds(path: Path) -> float:
    return float(_probe(path, "format=duration")[0])


def probe_size(path: Path) -> tuple[int, int]:
    w, h = _probe(path, "stream=width,height")[:2]
    return int(w), int(h)


def probe_stream(path: Path) -> dict[str, str]:
    """First video stream's codec_name, pix_fmt, r_frame_rate, width, height."""
    keys = ["codec_name", "width", "height", "pix_fmt", "r_frame_rate"]
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=" + ",".join(keys), "-of", "json", str(path)],
        capture_output=True, text=True, check=True)
    return {k: str(v) for k, v in json.loads(r.stdout)["streams"][0].items()}


def test_parse_args_splits_key_values():
    assert parse_args(["value=127", "label=PER CARAT"]) == {"value": "127", "label": "PER CARAT"}


def test_stat_renders_an_mp4_of_the_right_length_and_size(tmp_path):
    spec = GraphicSpec("stat", {"value": "127", "unit": "$", "label": "PER CARAT"}, seconds=4.0)
    out = render_graphic(spec, tmp_path / "s.mp4")
    assert out.exists()
    assert abs(probe_seconds(out) - 4.0) < 0.07      # within two frames
    assert probe_size(out) == (1920, 1080)
    # what `concat -c copy` needs to match against FilmSpec's parts
    st = probe_stream(out)
    assert st["pix_fmt"] == "yuv420p"
    assert st["codec_name"] == "h264"
    assert st["r_frame_rate"] == "30/1"


def test_stat_requires_a_numeric_value():
    with pytest.raises(GraphicError, match="value"):
        GraphicSpec("stat", {"label": "NO NUMBER"}, seconds=4.0).validate()


def test_ffmpeg_failure_is_a_graphic_error_carrying_stderr(tmp_path):
    # yuv420p cannot encode an odd width, so ffmpeg exits early mid-pipe
    spec = GraphicSpec("stat", {"value": "1"}, seconds=2.0, width=1921)
    with pytest.raises(GraphicError, match="(?i)not divisible|width"):
        render_graphic(spec, tmp_path / "bad.mp4")


def test_ledger_renders(tmp_path):
    spec = GraphicSpec("ledger", {
        "rows": "REVENUE=127;UNIT COST=-86;ROYALTIES=-3;OTHER=-48",
        "total": "-10", "unit": "$", "label": "PER CARAT, 2025"}, seconds=8.0)
    out = render_graphic(spec, tmp_path / "l.mp4")
    assert abs(probe_seconds(out) - 8.0) < 0.07
    assert probe_size(out) == (1920, 1080)
    st = probe_stream(out)
    assert st["pix_fmt"] == "yuv420p"
    assert st["codec_name"] == "h264"
    assert st["r_frame_rate"] == "30/1"


def test_ledger_refuses_rows_that_do_not_sum_to_the_total():
    spec = GraphicSpec("ledger", {"rows": "A=10;B=5", "total": "20"}, seconds=6.0)
    with pytest.raises(GraphicError, match="15"):
        spec.validate()


def test_ledger_total_label_is_overridable(tmp_path):
    spec = GraphicSpec("ledger", {
        "rows": "REALISED PRICE=127;UNIT COST=-86;ROYALTIES=-3;OTHER COSTS=-48",
        "total": "-10", "unit": "$", "total_label": "MARGIN"}, seconds=4.0)
    out = render_graphic(spec, tmp_path / "m.mp4")
    assert abs(probe_seconds(out) - 4.0) < 0.07
