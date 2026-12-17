"""Checks on the motion-graphics renderer. These shell out to ffmpeg/ffprobe."""

from __future__ import annotations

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


def test_parse_args_splits_key_values():
    assert parse_args(["value=127", "label=PER CARAT"]) == {"value": "127", "label": "PER CARAT"}


def test_stat_renders_an_mp4_of_the_right_length_and_size(tmp_path):
    spec = GraphicSpec("stat", {"value": "127", "unit": "$", "label": "PER CARAT"}, seconds=4.0)
    out = render_graphic(spec, tmp_path / "s.mp4")
    assert out.exists()
    assert abs(probe_seconds(out) - 4.0) < 0.07      # within two frames
    assert probe_size(out) == (1920, 1080)


def test_stat_requires_a_numeric_value():
    with pytest.raises(GraphicError, match="value"):
        GraphicSpec("stat", {"label": "NO NUMBER"}, seconds=4.0).validate()
