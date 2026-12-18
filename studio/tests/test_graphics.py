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


def test_bars_lacquer_is_only_the_emphasised_bar():
    # Was "only the largest bar"; the craft rule is that lacquer is the point, and
    # the point is named by the script (emphasis=), not inferred from height.
    img = _last_frame(_bar_spec(label="PRODUCTION", emphasis="2024"))
    x0, y0, x1, y1 = _lacquer_box(img)
    assert x1 < img.width // 2          # the 2024 bar is the left one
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
    img = _last_frame(_bar_spec(emphasis="2024"))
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
    frames = list(_REGISTRY["bars"].frames(_bar_spec(emphasis="2024"), CardStyle(size=(1920, 1080))))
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


def test_quote_has_no_lacquer_at_all():
    # The mark used to take it; lacquer is the payoff, and punctuation is not one.
    img = _last_frame(_quote_spec())
    px = img.load()
    assert not any(px[x, y][0] > 180 and px[x, y][1] < 70 and px[x, y][2] < 70
                   for y in range(img.height) for x in range(0, img.width, 2))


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


# ------------------------------------------------------------------- doc ---
# Written first (TDD). RED before studio/film/graphics.py knew "doc".
REAL_SLIDE = Path(__file__).resolve().parents[2] / "scripts/01-de-beers/images/10-appendix-slide39.jpg"


@pytest.fixture
def a_document_image(tmp_path):
    """A plain white 1600x900 'page': the slide size the real sources come in,
    and white so a dimmed pixel is unambiguous."""
    from PIL import Image
    p = tmp_path / "page.png"
    Image.new("RGB", (1600, 900), "#FFFFFF").save(p)
    return p


def _doc(src, rect="0.41,0.62,0.30,0.05", seconds=6.0, **extra):
    return GraphicSpec("doc", {"src": str(src), "highlight": rect, **extra}, seconds=seconds)


def test_doc_renders_with_a_highlight(tmp_path, a_document_image):
    spec = GraphicSpec("doc", {"src": str(a_document_image),
                               "highlight": "0.41,0.62,0.30,0.05"}, seconds=6.0)
    out = render_graphic(spec, tmp_path / "d.mp4")
    assert out.exists()
    assert abs(probe_seconds(out) - 6.0) < 0.07
    assert probe_size(out) == (1920, 1080)
    st = probe_stream(out)
    assert st["codec_name"] == "h264"
    assert st["pix_fmt"] == "yuv420p"
    assert st["r_frame_rate"] == "30/1"


@pytest.mark.parametrize("rect", ["1.2,0.1,0.2,0.1", "0.1,0.1,0,0.1", "0.1,0.1,0.2,-0.3"])
def test_doc_rejects_a_bad_highlight_rect(rect):
    with pytest.raises(GraphicError, match="highlight"):
        GraphicSpec("doc", {"src": "x.jpg", "highlight": rect}, seconds=6.0).validate()


@pytest.mark.parametrize("rect,fragment", [
    ("1.2,0.1,0.2,0.1", "between 0 and 1"),
    ("0.1,0.1,0,0.1", "wider and taller than 0.005"),
    ("0.1,0.1,0.2,-0.3", "between 0 and 1"),
    ("0.1,0.1,0.004,0.1", "wider and taller than 0.005"),
    ("0.9,0.1,0.2,0.1", "runs off the page"),
    ("0.1,0.2,0.3", "four numbers"),
    ("a,b,c,d", "four numbers"),
    ("nan,0.1,0.2,0.1", "between 0 and 1"),
    ("", "highlight is required"),
])
def test_doc_highlight_messages_are_specific(rect, fragment, a_document_image):
    with pytest.raises(GraphicError, match=fragment):
        _doc(a_document_image, rect).validate()


def test_doc_missing_src_is_caught_at_validate_not_at_render(tmp_path):
    with pytest.raises(GraphicError, match="doc: src not found"):
        _doc(tmp_path / "nope.jpg").validate()


def test_doc_src_that_is_not_an_image_is_refused(tmp_path):
    bad = tmp_path / "x.jpg"
    bad.write_text("not an image")
    with pytest.raises(GraphicError, match="doc: src is not a readable image"):
        _doc(bad).validate()


def test_doc_needs_time_for_the_sweep_to_finish(a_document_image):
    with pytest.raises(GraphicError, match="at least"):
        _doc(a_document_image, seconds=1.0).validate()


def test_doc_dims_outside_the_rect_to_35_percent_and_stays_neutral(a_document_image):
    img = _last_frame(_doc(a_document_image))
    # the zoom is anchored on the rect's centre, so that point does not move
    cx = round(1920 * (0.41 + 0.15))
    # a column through the rect: bright inside it, ~35% above and below
    px = img.load()
    bright = [y for y in range(1080) if px[cx, y][0] > 240]
    assert bright, "nothing at full brightness: the rect was dimmed too"
    outside = [y for y in range(1080) if 60 < px[cx, y][0] < 120]
    assert outside, "nothing at ~35%: the surround was not dimmed"
    v = px[cx, outside[0]]
    # 35% of a white page, which the vignette now lights at 85-100% here: 76-98, not exactly 89
    assert 74 <= v[0] <= 100, v
    assert v[0] == v[1] == v[2], f"dimming must be neutral, not tinted: {v}"


def test_doc_lacquer_is_only_the_underline(a_document_image):
    img = _last_frame(_doc(a_document_image))
    x0, y0, x1, y1 = _lacquer_box(img)
    assert y1 - y0 <= 12, f"lacquer is more than a line: {(x0, y0, x1, y1)}"
    assert x1 - x0 > 400, "the sweep did not reach across the rect by the end"


def test_doc_underline_sweeps_left_to_right(a_document_image):
    from PIL import Image
    from studio.film.graphics import _REGISTRY, CardStyle
    spec = _doc(a_document_image)
    spec.validate()
    st = CardStyle(size=(1920, 1080))
    frames = list(_REGISTRY["doc"].frames(spec, st))
    widths = []
    for f in (45, 55, 70, 179):   # 1.5 s, 1.83 s, 2.33 s, end
        img = Image.frombytes("RGB", (1920, 1080), frames[f])
        try:
            x0, _, x1, _ = _lacquer_box(img)
            widths.append(x1 - x0)
        except AssertionError:
            widths.append(0)
    assert widths == sorted(widths) and widths[0] < widths[-1], widths


def test_doc_hold_is_still_and_push_in_is_not(a_document_image):
    from studio.film.graphics import _REGISTRY, CardStyle
    spec = _doc(a_document_image, seconds=9.0)
    spec.validate()
    frames = list(_REGISTRY["doc"].frames(spec, CardStyle(size=(1920, 1080))))
    assert len(frames) == 270
    assert frames[270 - 60] == frames[-1], "something moves in the last two seconds"
    assert frames[30] != frames[60], "no push-in"


def test_doc_fits_a_page_that_is_not_16_9_without_cropping_it(tmp_path):
    """A tall page is contained: ink either side, never stretched or cropped."""
    from PIL import Image
    p = tmp_path / "tall.png"
    Image.new("RGB", (800, 1200), "#FFFFFF").save(p)
    img = _last_frame(_doc(p, "0.3,0.3,0.4,0.05", seconds=3.0))
    assert max(img.getpixel((20, 540))) < 20           # left margin is ink (dimmed with the rest)
    assert img.getpixel((960, 400))[0] > 60            # the page itself is there


def test_doc_label_is_drawn_when_given(a_document_image):
    a = _last_frame(_doc(a_document_image))
    b = _last_frame(_doc(a_document_image, label="SLIDE 39"))
    assert a.tobytes() != b.tobytes()


def test_doc_renders_the_real_slide_39(tmp_path):
    assert REAL_SLIDE.exists()
    out = render_graphic(_doc(REAL_SLIDE, "0.05,0.5,0.9,0.06", seconds=6.0,
                              label="ANGLO AMERICAN, 2025 RESULTS"), tmp_path / "r.mp4")
    assert probe_size(out) == (1920, 1080)


# -------------------------------------------------------------- pick-rect ---
def test_pickrect_normalises_against_the_image_size():
    from studio.film.pickrect import normalise_rect
    assert normalise_rect((400, 450), (1200, 540), 1600, 900) == (0.25, 0.5, 0.5, 0.1)


def test_pickrect_accepts_a_drag_in_any_direction():
    from studio.film.pickrect import normalise_rect
    assert normalise_rect((1200, 540), (400, 450), 1600, 900) == (0.25, 0.5, 0.5, 0.1)


def test_pickrect_clamps_a_drag_that_leaves_the_image():
    from studio.film.pickrect import normalise_rect
    assert normalise_rect((-50, 450), (1700, 540), 1600, 900) == (0.0, 0.5, 1.0, 0.1)


@pytest.mark.parametrize("a,b", [((100, 100), (100, 400)), ((100, 100), (400, 102)),
                                 ((100, 100), (100, 100))])
def test_pickrect_rejects_a_drag_with_no_area(a, b):
    from studio.film.pickrect import normalise_rect
    with pytest.raises(GraphicError, match="too small"):
        normalise_rect(a, b, 1600, 900)


def test_pickrect_rejects_a_drag_wholly_outside_the_image():
    from studio.film.pickrect import normalise_rect
    with pytest.raises(GraphicError, match="too small"):
        normalise_rect((1700, 100), (1800, 400), 1600, 900)


def test_pickrect_directive_is_ready_to_paste():
    from studio.film.pickrect import format_directive
    line = format_directive("images/10-appendix-slide39.jpg", (0.25, 0.5, 0.5, 0.1))
    assert line == "[gfx: doc | src=images/10-appendix-slide39.jpg | highlight=0.25,0.5,0.5,0.1]"


def test_pickrect_directive_with_label_and_windows_path():
    from studio.film.pickrect import format_directive
    line = format_directive("images\\slide.jpg", (0.1, 0.2, 0.3, 0.4), label="SLIDE 39")
    assert line == "[gfx: doc | src=images/slide.jpg | highlight=0.1,0.2,0.3,0.4 | label=SLIDE 39]"


def test_pickrect_rounding_cannot_push_the_rect_off_the_page():
    from studio.film.pickrect import normalise_rect
    x, y, w, h = normalise_rect((0, 0), (1600, 900), 1600, 900)
    assert x + w <= 1.0 and y + h <= 1.0
    x, y, w, h = normalise_rect((1, 1), (1599, 899), 1600, 900)
    assert round(x + w, 4) <= 1.0 and round(y + h, 4) <= 1.0


def test_pickrect_output_round_trips_through_doc_validation(a_document_image):
    """Whatever the picker prints, `check` must accept."""
    from studio.film.pickrect import format_directive, normalise_rect
    rect = normalise_rect((333, 417), (1111, 563), 1600, 900)
    line = format_directive(str(a_document_image), rect)
    hl = line.split("highlight=")[1].rstrip("]")
    _doc(a_document_image, hl).validate()


def test_pickrect_refuses_a_directive_that_would_break_the_parser():
    from studio.film.pickrect import format_directive
    with pytest.raises(GraphicError, match="src"):
        format_directive("a|b.jpg", (0.1, 0.1, 0.2, 0.2))


# --- the push-in may not crop or cover the document (review finding) ---
def _bordered_page(path, size):
    """A white page with a 12 px edge band per side: top green, bottom blue,
    left yellow, right cyan. If a band is on screen, that edge is."""
    from PIL import Image, ImageDraw
    im = Image.new("RGB", size, "#FFFFFF")
    d = ImageDraw.Draw(im)
    w, h = size
    d.rectangle([0, 0, w, 11], fill=(0, 255, 0))
    d.rectangle([0, h - 12, w, h], fill=(0, 0, 255))
    d.rectangle([0, 0, 11, h], fill=(255, 255, 0))
    d.rectangle([w - 12, 0, w, h], fill=(0, 255, 255))
    im.save(path)


def _run(values, pred):
    """Longest run of consecutive values satisfying pred."""
    best = cur = 0
    for v in values:
        cur = cur + 1 if pred(v) else 0
        best = max(best, cur)
    return best


@pytest.mark.parametrize("size", [(1600, 900), (3000, 1000)])
@pytest.mark.parametrize("rect", ["0.84,0.88,0.14,0.08", "0.02,0.02,0.10,0.05"])
@pytest.mark.parametrize("label", [None, "SOURCE"])
def test_doc_push_in_never_crops_or_covers_the_page(tmp_path, size, rect, label):
    """Every edge band must be on screen at its FULL thickness (a 12 px band at
    the contain-fit scale or more), not merely present as a sliver."""
    p = tmp_path / "p.png"
    _bordered_page(p, size)
    extra = {"label": label} if label else {}
    img = _last_frame(_doc(p, rect, seconds=7.0, **extra))
    s = min(1920 * 0.94 / size[0], 1080 * 0.86 / size[1])
    need = int(12 * s) - 1            # band thickness on screen, minus rounding slack
    px = img.load()
    col = [px[960, y] for y in range(img.height)]
    row = [px[x, 540] for x in range(img.width)]
    green = lambda v: v[1] > 60 and v[0] < 40 and v[2] < 40
    blue = lambda v: v[2] > 60 and v[0] < 40 and v[1] < 40
    yellow = lambda v: v[0] > 60 and v[1] > 60 and v[2] < 40
    cyan = lambda v: v[1] > 60 and v[2] > 60 and v[0] < 40
    assert _run(col, green) >= need, "top edge cropped"
    assert _run(col, blue) >= need, "bottom edge cropped or covered"
    assert _run(row, yellow) >= need, "left edge cropped"
    assert _run(row, cyan) >= need, "right edge cropped"


def test_pickrect_refuses_a_label_that_would_break_the_parser():
    from studio.film.pickrect import format_directive
    with pytest.raises(GraphicError, match="label"):
        format_directive("a.jpg", (0.1, 0.1, 0.2, 0.2), label="SLIDE [39]")


def test_pickrect_refuses_a_pipe_in_the_label():
    from studio.film.pickrect import format_directive
    with pytest.raises(GraphicError, match="label"):
        format_directive("a.jpg", (0.1, 0.1, 0.2, 0.2), label="A | B")


def test_bars_refuses_labels_that_would_overprint():
    """Real film: four bars labelled '2024 PRODUCTION' printed over each other."""
    spec = GraphicSpec("bars", {"series": "2024 PRODUCTION=24.7;2025 PRODUCTION=21.7;"
                                          "2024 SALES=17.9;2025 SALES=20.9"})
    with pytest.raises(GraphicError, match="over its neighbour"):
        spec.validate()
    GraphicSpec("bars", {"series": "2024 MINED=24.7;2025 MINED=21.7;"
                                   "2024 SOLD=17.9;2025 SOLD=20.9"}).validate()
