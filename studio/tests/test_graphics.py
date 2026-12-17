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


REAL_ROWS = "REVENUE=127;UNIT COST=-86;ROYALTIES=-3;OTHER=-48"


def _ledger(rows, total=None, **extra):
    args = {"rows": rows, **extra}
    if total is not None:
        args["total"] = total
    return GraphicSpec("ledger", args, seconds=6.0)


def test_render_graphic_itself_refuses_and_writes_no_file(tmp_path):
    out = tmp_path / "bad.mp4"
    with pytest.raises(GraphicError, match="15"):
        render_graphic(_ledger("A=10;B=5", "20"), out)
    assert not out.exists()


@pytest.mark.parametrize("rows,total", [
    ("", "10"),                    # empty rows
    ("A=10;B=oops", "10"),         # non-numeric row value
    ("A=10;B=5", None),            # missing total
    ("A=10;B=5", "fifteen"),       # non-numeric total
    ("A=10;B=nan", "10"),          # NaN row
    ("A=10;B=5", "inf"),           # infinite total
])
def test_ledger_refuses_bad_input(rows, total):
    with pytest.raises(GraphicError):
        _ledger(rows, total).validate()


def test_ledger_tolerance_is_point_zero_one():
    _ledger("A=10;B=5", "15.005").validate()       # within 0.01
    _ledger("A=10;B=5", "15.01").validate()        # on the boundary
    with pytest.raises(GraphicError):
        _ledger("A=10;B=5", "15.02").validate()    # clearly past it


def test_ledger_the_real_table_from_video_one_validates():
    _ledger(REAL_ROWS, "-10").validate()
    with pytest.raises(GraphicError, match="-10"):   # sign error must not slip through
        _ledger(REAL_ROWS, "10").validate()


def test_ledger_decimal_rows_sum_without_float_drift():
    _ledger("A=0.1;B=0.2;C=0.3", "0.6").validate()
    _ledger("A=1,000.10;B=-0.20", "999.90").validate()


def _last_frame(spec):
    from PIL import Image
    from studio.film.graphics import _REGISTRY, CardStyle
    spec.validate()
    frame = b""
    for frame in _REGISTRY[spec.component].frames(
            spec, CardStyle(size=(spec.width, spec.height))):
        pass
    return Image.frombytes("RGB", (spec.width, spec.height), frame)


def _lacquer_box(img):
    px = img.load()
    hits = [(x, y) for y in range(img.height) for x in range(img.width)
            if px[x, y][0] > 180 and px[x, y][1] < 70 and px[x, y][2] < 70]
    assert hits, "no lacquer pixels on screen at all"
    xs, ys = zip(*hits)
    return min(xs), min(ys), max(xs), max(ys)


def test_ledger_lacquer_is_only_the_total():
    spec = _ledger(REAL_ROWS, "-10", unit="$", label="PER CARAT, 2025",
                   total_label="MARGIN")
    img = _last_frame(spec)
    x0, y0, x1, y1 = _lacquer_box(img)
    # the rows and the rule sit above y=670 at 1080p; the caption sits below 850
    assert y0 > 670 and y1 < 850
    assert x0 > img.width // 2          # the figure, right-aligned; not the label
    # and nothing above the rule is lacquer
    px = img.load()
    assert not any(px[x, y][0] > 180 and px[x, y][1] < 70 and px[x, y][2] < 70
                   for y in range(0, 670) for x in range(img.width))


def test_ledger_total_label_changes_what_is_drawn():
    a = _last_frame(_ledger(REAL_ROWS, "-10", unit="$"))
    b = _last_frame(_ledger(REAL_ROWS, "-10", unit="$", total_label="MARGIN"))
    left = (0, 700, 960, 800)
    assert a.crop(left).tobytes() != b.crop(left).tobytes()
    right = (960, 0, 1920, 1080)
    assert a.crop(right).tobytes() == b.crop(right).tobytes()


# ------------------------------------------------------------ bars, quote ---
def test_bars_renders_two_series(tmp_path):
    spec = GraphicSpec("bars", {"series": "2024=24.7;2025=21.7", "unit": "Mct",
                                "label": "PRODUCTION"}, seconds=6.0)
    out = render_graphic(spec, tmp_path / "b.mp4")
    assert out.exists()
    assert abs(probe_seconds(out) - 6.0) < 0.07
    st = probe_stream(out)
    assert (st["width"], st["height"]) == ("1920", "1080")
    assert st["pix_fmt"] == "yuv420p"
    assert st["codec_name"] == "h264"
    assert st["r_frame_rate"] == "30/1"


def test_bars_rejects_more_than_five_series():
    with pytest.raises(GraphicError, match="five"):
        GraphicSpec("bars", {"series": "a=1;b=2;c=3;d=4;e=5;f=6"}, seconds=6.0).validate()


@pytest.mark.parametrize("series,message", [
    ("", "at least two"),
    ("a=1", "at least two"),
    ("a=1;b=oops", "oops"),
    ("a=1;b=-2", "negative"),
    ("a=0;b=0", "zero"),
    ("a=1;b=nan", "finite"),
    ("a=1;b", "bad series entry"),
])
def test_bars_refuses_bad_series(series, message):
    with pytest.raises(GraphicError, match=message) as exc:
        GraphicSpec("bars", {"series": series}, seconds=6.0).validate()
    assert "unknown graphic" not in str(exc.value)   # it is registered; this is its own rule


def _bar_spec(**extra):
    return GraphicSpec("bars", {"series": "2024=24.7;2025=21.7", "unit": "Mct", **extra},
                       seconds=6.0)


def test_bars_lacquer_is_only_the_largest_bar():
    img = _last_frame(_bar_spec(label="PRODUCTION"))
    x0, y0, x1, y1 = _lacquer_box(img)
    assert x1 < img.width // 2          # the 2024 bar (largest) is the left one
    # the smaller bar, on the right, carries no lacquer at all
    px = img.load()
    assert not any(px[x, y][0] > 180 and px[x, y][1] < 70 and px[x, y][2] < 70
                   for y in range(img.height) for x in range(img.width // 2, img.width))


def _count(img, box, pred):
    px = img.load()
    x0, y0, x1, y1 = box
    return sum(1 for y in range(y0, y1) for x in range(x0, x1) if pred(px[x, y]))


def _is_muted(p):
    return abs(p[0] - 0x9B) < 6 and abs(p[1] - 0x8C) < 6 and abs(p[2] - 0x87) < 6


def test_bars_are_scaled_to_the_largest_value():
    img = _last_frame(_bar_spec())
    bx0, by0, bx1, by1 = _lacquer_box(img)          # the largest bar
    px = img.load()
    cx = (bx0 + bx1) // 2
    # the small bar is centred one slot to the right; measure its muted column
    slot = (1920 * 0.64) / 2
    sx = int(cx + slot)
    ys = [y for y in range(img.height) if _is_muted(px[sx, y])]
    # muted also paints the category label under the baseline; the bar ends at by1
    small_h = by1 - min(ys)
    assert abs(small_h / (by1 - by0) - 21.7 / 24.7) < 0.02


def test_bars_hold_is_still_and_growth_is_staggered():
    from studio.film.graphics import _REGISTRY, CardStyle
    from PIL import Image
    frames = list(_REGISTRY["bars"].frames(_bar_spec(), CardStyle(size=(1920, 1080))))
    assert frames[-1] == frames[-2] == frames[-30]          # nothing moves in the hold
    # 0.2 s in (frame 6): the first bar, started 80 ms earlier, has more of
    # its colour on screen than the second, though the second is not yet empty-handed
    f = Image.frombytes("RGB", (1920, 1080), frames[6])
    lac = _count(f, (0, 0, 960, 1080), lambda p: p[0] > 180 and p[1] < 70 and p[2] < 70)
    mut = _count(f, (960, 0, 1920, 1080), _is_muted)
    final = Image.frombytes("RGB", (1920, 1080), frames[-1])
    lac_final = _count(final, (0, 0, 960, 1080), lambda p: p[0] > 180 and p[1] < 70 and p[2] < 70)
    assert 0 < lac < lac_final                              # mid-growth, not arrived
    assert mut < _count(final, (960, 0, 1920, 1080), _is_muted)


def test_quote_renders_with_a_source_line(tmp_path):
    spec = GraphicSpec("quote", {"text": "DE BEERS BUILDS CONSUMER DEMAND",
                                 "source": "De Beers, Our History"}, seconds=6.0)
    out = render_graphic(spec, tmp_path / "q.mp4")
    assert out.exists()
    assert abs(probe_seconds(out) - 6.0) < 0.07
    st = probe_stream(out)
    assert (st["width"], st["height"]) == ("1920", "1080")
    assert st["pix_fmt"] == "yuv420p"
    assert st["codec_name"] == "h264"
    assert st["r_frame_rate"] == "30/1"


def _quote_spec(text="DE BEERS BUILDS CONSUMER DEMAND", **extra):
    return GraphicSpec("quote", {"text": text, "source": "De Beers, Our History", **extra},
                       seconds=6.0)


def test_quote_requires_text():
    with pytest.raises(GraphicError, match="text"):
        GraphicSpec("quote", {"source": "x"}, seconds=6.0).validate()


def test_quote_text_that_cannot_fit_readably_is_refused():
    with pytest.raises(GraphicError, match="(?i)too long"):
        _quote_spec("WORD " * 200).validate()


def test_quote_body_stays_within_two_thirds_of_the_frame():
    img = _last_frame(_quote_spec("A PULL QUOTE LONG ENOUGH TO WRAP ONTO SEVERAL LINES "
                                  "ACROSS THE FRAME WITHOUT EVER LEAVING THE MIDDLE"))
    px = img.load()
    white = [x for y in range(img.height) for x in range(img.width)
             if px[x, y][0] > 200 and px[x, y][1] > 200 and px[x, y][2] > 200]
    assert white
    assert max(white) - min(white) <= img.width * 0.70


def test_quote_lacquer_is_the_mark_only_never_the_body():
    img = _last_frame(_quote_spec())
    px = img.load()
    lac = _lacquer_box(img)
    white_ys = [y for y in range(img.height) for x in range(0, img.width, 2)
                if px[x, y][0] > 200 and px[x, y][1] > 200 and px[x, y][2] > 200]
    assert lac[3] < min(white_ys) + 5     # the mark sits above the body text


def test_quote_source_comes_in_last_and_hold_is_still():
    from studio.film.graphics import _REGISTRY, CardStyle
    frames = list(_REGISTRY["quote"].frames(_quote_spec(), CardStyle(size=(1920, 1080))))
    assert frames[-1] == frames[-2] == frames[-30]
    final = frames[-1]
    # a frame early in the entrance has no muted source line yet; the final one does
    from PIL import Image
    def muted_count(b):
        im = Image.frombytes("RGB", (1920, 1080), b)
        return _count(im, (0, 0, 1920, 1080), _is_muted)
    assert muted_count(frames[3]) == 0
    assert muted_count(final) > 200


def _lines(text, **extra):
    from studio.film.graphics import _fit_quote, _max_lines
    return _fit_quote(" ".join(text.split()), 1920, 1080, _max_lines(extra))[2]


def test_quote_video_one_breaks_into_two_lines():
    lines = _lines("DE BEERS BUILDS CONSUMER DEMAND")
    assert len(lines) == 2


def test_quote_lines_are_balanced_not_greedy():
    from PIL import Image, ImageDraw
    from studio.film.graphics import FONTS, _font
    font, size, lines = __import__("studio.film.graphics", fromlist=["x"])._fit_quote(
        "ONE TWO THREE FOUR FIVE SIX SEVEN EIGHT", 1920, 1080, 2)
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    w = [d.textlength(l, font=font) for l in lines]
    assert len(lines) == 2 and min(w) / max(w) > 0.6      # greedy would leave a stub


def test_quote_max_lines_defaults_to_two_and_is_overridable():
    long = "A QUOTE WITH ENOUGH WORDS THAT IT WILL NEED MORE THAN TWO LINES AT ANY SIZE " \
           "WORTH READING ON A PHONE SCREEN"
    assert len(_lines(long)) >= 3            # cannot honour 2 readably: overflow is allowed
    assert len(_lines("DE BEERS BUILDS CONSUMER DEMAND", max_lines="1")) == 1


@pytest.mark.parametrize("bad", ["0", "x", "-1"])
def test_quote_refuses_a_bad_max_lines(bad):
    with pytest.raises(GraphicError, match="max_lines"):
        _quote_spec(max_lines=bad).validate()


def test_quote_pathological_input_completes_quickly():
    import time
    from studio.film.graphics import _fit_quote
    text = " ".join(["WORD"] * 60 + ["X" * 80])      # one word wider than the frame
    t0 = time.perf_counter()
    assert _fit_quote(text, 1920, 1080, 1000) is None
    assert time.perf_counter() - t0 < 1.0
