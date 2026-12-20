"""Craft rules (docs/varnish-craft.md) as measurements, plus the three
components that carry the film without photographs.

Written test-first: every test here failed before the code existed, except
where a test says "after". Assertions are on specific messages and on
measured pixels, never on GraphicError alone.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from studio.film import graphics as G  # noqa: E402
from studio.film.graphics import GraphicError, GraphicSpec, render_graphic  # noqa: E402
from test_graphics import probe_seconds, probe_stream  # noqa: E402

W, H, FPS = 1920, 1080, 30
REAL_ROWS = "REVENUE=127;UNIT COST=-86;ROYALTIES=-3;OTHER=-48"
INK = (0x0B, 0x0A, 0x0A)


def is_lacquer(p):
    return p[0] > 180 and p[1] < 70 and p[2] < 70


def collect(spec, wanted, box=None):
    """{frame_index: Image} for the wanted frames (cropped to box if given),
    plus the final frame under key -1. Streams: never holds the whole film."""
    spec.validate()
    want = set(wanted)
    got = {}
    last = None
    n = 0
    for i, fr in enumerate(G._REGISTRY[spec.component].frames(
            spec, G.CardStyle(size=(spec.width, spec.height)))):
        n = i
        last = fr
        if i in want:
            im = Image.frombytes("RGB", (spec.width, spec.height), fr)
            got[i] = im.crop(box) if box else im
    im = Image.frombytes("RGB", (spec.width, spec.height), last)
    got[-1] = im.crop(box) if box else im
    got["n"] = n + 1
    return got


def frame(spec, t):
    return collect(spec, [round(t * FPS)])[round(t * FPS)]


def lacquer_count(img, box=None):
    im = img.crop(box) if box else img
    px = im.load()
    return sum(1 for y in range(im.height) for x in range(im.width) if is_lacquer(px[x, y]))


def lum(img, box):
    c = img.crop(box).convert("L")
    return sum(c.getdata()) / (c.width * c.height)


def assert_format(path, seconds):
    st = probe_stream(path)
    assert (st["width"], st["height"]) == ("1920", "1080")
    assert st["codec_name"] == "h264"
    assert st["pix_fmt"] == "yuv420p"
    assert st["r_frame_rate"] == "30/1"
    assert abs(probe_seconds(path) - seconds) < 0.07


def ledger(seconds=12.0, **extra):
    return GraphicSpec("ledger", {"rows": REAL_ROWS, "total": "-10", "unit": "$",
                                  "total_label": "MARGIN", "label": "PER CARAT, 2025",
                                  **extra}, seconds=seconds)


def bars(**extra):
    return GraphicSpec("bars", {"series": "2023=25.1;2024=24.7;2025=21.7", "unit": "Mct",
                                **extra}, seconds=6.0)


# ------------------------------------------------------------ part 1a: wpm ---
def test_filmspec_wpm_is_the_measured_rate_of_the_current_narrator():
    from studio.film.build import FilmSpec
    assert FilmSpec().wpm == 197.7


def test_script_estimate_uses_the_same_rate():
    from studio.film.script import parse
    s = parse("## A\n\n[card: x]\n" + ("word " * 173) + "\n")
    # 173 words at 197.7 wpm = 52.5 s; at the old 173.1 it would have been 60.0 s
    assert abs(s.estimated_minutes * 60 - 173 / 197.7 * 60) < 0.01


def test_claude_md_states_the_measured_rate():
    text = (Path(__file__).resolve().parents[2] / "CLAUDE.md").read_text()
    # the rate that matters is the one of the voice actually narrating
    assert "197.7 words per\n  minute**" in text or "**197.7 words per minute**" in text
    assert "en_US-ryan-high" in text
    assert "179 words per minute" not in text


# ----------------------------------------------- part 1b: lacquer is spent ---
def test_bars_have_no_lacquer_by_default():
    img = collect(bars(), [])[-1]
    assert lacquer_count(img) == 0


def test_bars_emphasis_paints_only_the_named_bar_not_the_tallest():
    img = collect(bars(emphasis="2025"), [])[-1]      # 2025 is the SHORTEST
    cols = [lacquer_count(img, (x, 0, x + 160, H)) for x in range(0, W, 160)]
    xs = [i for i, c in enumerate(cols) if c]
    assert xs, "the emphasised bar is not lacquer"
    # slot centres: left=0.18W, slot=0.64W/3; the third bar is the right-most
    third_cx = W * 0.18 + (W * 0.64 / 3) * 2.5
    assert all(abs((i * 160 + 80) - third_cx) < 200 for i in xs)


def test_stat_unit_is_muted_not_lacquer():
    """Lacquer is the payoff and nothing else (Task 11): a stat recurs many
    times in a film and must not spend the colour."""
    spec = GraphicSpec("stat", {"value": "127", "unit": "$", "label": "PER CARAT"}, seconds=4.0)
    img = collect(spec, [], None)[-1]
    assert lacquer_count(img) == 0
    # the unit is still drawn, in muted: find its muted pixels right of the figure
    muted = sum(1 for y in range(0, H, 2) for x in range(0, W, 2)
                if abs(img.getpixel((x, y))[0] - 0x9B) < 6 and abs(img.getpixel((x, y))[1] - 0x8C) < 6
                and abs(img.getpixel((x, y))[2] - 0x87) < 6)
    no_unit = collect(GraphicSpec("stat", {"value": "127", "label": "PER CARAT"}, seconds=4.0),
                      [], None)[-1]
    muted0 = sum(1 for y in range(0, H, 2) for x in range(0, W, 2)
                 if abs(no_unit.getpixel((x, y))[0] - 0x9B) < 6 and abs(no_unit.getpixel((x, y))[1] - 0x8C) < 6
                 and abs(no_unit.getpixel((x, y))[2] - 0x87) < 6)
    assert muted > muted0 + 200, (muted, muted0)


def test_bars_emphasis_must_name_a_series_label():
    with pytest.raises(GraphicError, match=r"emphasis 'nope' is not one of the series labels"):
        bars(emphasis="nope").validate()


def test_quote_mark_is_muted_not_lacquer():
    spec = GraphicSpec("quote", {"text": "A DIAMOND IS FOREVER", "source": "x"}, seconds=6.0)
    assert lacquer_count(collect(spec, [])[-1]) == 0


# ------------------------------------------- part 1c: ledger payoff is late ---
def test_ledger_total_is_not_on_screen_until_near_the_end_of_the_beat():
    spec = ledger(12.0)
    fr = collect(spec, [round(12 * 0.70 * FPS), round(12 * 0.82 * FPS)])
    assert lacquer_count(fr[round(12 * 0.70 * FPS)]) == 0      # 8.4 s: nothing red yet
    assert lacquer_count(fr[round(12 * 0.82 * FPS)]) > 500     # 9.84 s: the total is there


def test_ledger_rows_are_all_down_by_55_percent_and_total_lands_near_80():
    spec = ledger(12.0)
    sounds = G.sound_at(spec)
    assert abs(sounds[-1] / 12.0 - 0.80) < 0.02
    # rows region (above the rule) is complete and still from 0.56 D onward
    box = (0, 0, W, 640)
    a, b = round(12 * 0.57 * FPS), round(12 * 0.70 * FPS)
    fr = collect(spec, [a, b], box)
    # the light is travelling to the total meanwhile, so compare the type, not the dark
    fin = fr[-1].convert("L")
    f = np.asarray(fin, dtype=int)
    solid = f > 120                       # the letters' cores; their anti-aliased edges blend with the light
    assert solid.sum() > 3000
    for k in (a, b):
        cur = np.asarray(fr[k].convert("L"), dtype=int)
        assert np.abs(cur - f)[solid].max() <= 4, f"rows still moving at frame {k}"


def test_ledger_has_a_floor_on_length():
    with pytest.raises(GraphicError, match=r"ledger: needs at least 2\.5 s"):
        ledger(2.0).validate()


# --------------------------------------------------- part 2: anticipation ---
def _top_series(spec, box, t0, t1, base_t=0.0):
    """Topmost pixel that differs from the frame at base_t, per frame, within box."""
    idx = list(range(round(t0 * FPS), round(t1 * FPS)))
    b0 = round(base_t * FPS)
    fr = collect(spec, [b0] + idx, box)
    base = np.asarray(fr[b0].convert("L"), dtype=int)
    out = []
    for i in idx:
        diff = np.abs(np.asarray(fr[i].convert("L"), dtype=int) - base) > 14
        rows = np.flatnonzero(diff.any(axis=1))
        out.append(int(rows[0]) if rows.size else None)
    return [v for v in out if v is not None]


def test_ledger_total_winds_back_before_it_arrives():
    spec = ledger(12.0)
    land = G.sound_at(spec)[-1]
    s = _top_series(spec, (W // 2, 640, W, 880), land - 0.7, land + 0.1, base_t=land - 0.75)
    assert max(s) - s[0] >= 5, f"no wind-back: top y went {s[0]} -> max {max(s)}"
    assert s[-1] < s[0], "and then it must arrive above where it started"


def test_stat_hero_figure_winds_back_before_it_arrives():
    spec = GraphicSpec("stat", {"value": "127", "label": "PER CARAT"}, seconds=4.0)
    s = _top_series(spec, (0, 0, W, 760), 0.0, 0.7)
    assert max(s) - s[0] >= 4, f"no wind-back: {s[:12]}"


def test_each_bar_top_winds_back_below_the_baseline_before_it_rises():
    spec = bars()
    base_y = int(H * 0.70)
    fr = collect(spec, list(range(0, 30)), (int(W * 0.18), base_y + 4, int(W * 0.82), base_y + 90))
    deepest = 0
    for i in range(30):
        px = fr[i].load()
        deepest = max(deepest, sum(1 for y in range(fr[i].height) for x in range(0, fr[i].width, 4)
                                   if abs(px[x, y][0] - 0x9B) < 8 and abs(px[x, y][1] - 0x8C) < 8))
    assert deepest > 0, "no bar sinks under the baseline before it rises"


# ------------------------------------------------------ part 2: follow-through ---
def _rule_row(img):
    px = img.load()
    for y in range(H):
        run = sum(1 for x in range(0, W, 2) if abs(px[x, y][0] - 0x9B) < 8 and abs(px[x, y][2] - 0x87) < 8)
        if run > 250:
            return y
    raise AssertionError("no rule found")


def test_ledger_rule_overshoots_then_settles():
    spec = ledger(12.0)
    fin = collect(spec, [])[-1]
    y = _rule_row(fin)
    box = (0, y, W, y + 2)
    idx = list(range(round(12 * 0.50 * FPS), round(12 * 0.72 * FPS)))
    fr = collect(spec, idx, box)

    def right(img):
        px = img.load()
        xs = [x for x in range(W) if abs(px[x, 0][0] - 0x9B) < 8 and abs(px[x, 0][2] - 0x87) < 8]
        return max(xs) if xs else 0
    ends = [right(fr[i]) for i in idx]
    final = right(fr[-1])
    assert max(ends) - final >= 15, f"rule never ran past its end: peak {max(ends)}, final {final}"
    assert ends[-1] == final


def test_doc_underline_runs_past_and_returns(tmp_path):
    page = tmp_path / "p.png"
    Image.new("RGB", (1600, 900), (240, 240, 240)).save(page)
    spec = GraphicSpec("doc", {"src": str(page), "highlight": "0.30,0.50,0.40,0.05"}, seconds=6.0)
    idx = list(range(round(1.1 * FPS), round(2.6 * FPS)))
    fr = collect(spec, idx)

    def right(img):
        a = np.asarray(img, dtype=int)
        m = (a[..., 0] > 180) & (a[..., 1] < 70) & (a[..., 2] < 70)
        cols = np.flatnonzero(m.any(axis=0))
        return int(cols[-1]) if cols.size else 0
    ends = [right(fr[i]) for i in idx]
    assert ends[-1] > 0 and max(ends) - ends[-1] >= 8, f"underline did not return: peak {max(ends)}, end {ends[-1]}"


# --------------------------------------------------------------- part 2: light ---
@pytest.mark.parametrize("spec", [
    GraphicSpec("stat", {"value": "127"}, seconds=4.0),
    ledger(6.0),
    bars(),
    GraphicSpec("quote", {"text": "A DIAMOND IS FOREVER"}, seconds=6.0),
])
def test_subject_is_at_least_twice_as_bright_as_the_surround(spec):
    img = collect(spec, [0])[0]            # frame 0: nothing has entered, only the light
    centre = lum(img, (W // 2 - 150, H // 2 - 100, W // 2 + 150, H // 2 + 100))
    corners = [lum(img, b) for b in [(0, 0, 200, 150), (W - 200, 0, W, 150),
                                     (0, H - 150, 200, H), (W - 200, H - 150, W, H)]]
    assert centre >= 2 * max(corners), f"centre {centre:.1f} vs corners {corners}"


def test_frame_carries_grain_but_only_a_trace():
    img = collect(GraphicSpec("stat", {"value": "1"}, seconds=2.0), [0])[0]
    c = img.crop((20, 20, 220, 170)).convert("L")
    vals = list(c.getdata())
    mean = sum(vals) / len(vals)
    sd = (sum((v - mean) ** 2 for v in vals) / len(vals)) ** 0.5
    assert 0.3 < sd < 3.0, f"grain sd {sd:.2f}"
    assert mean < INK[0] * 0.8      # and the vignette has pulled the corner below ink


def test_ledger_light_arrives_at_the_total_before_the_total_does():
    spec = ledger(12.0)
    land = G.sound_at(spec)[-1]
    t0, t1 = land - 1.3, land - 0.75        # before the total starts to enter
    box_total = (W // 2 - 200, 640, W // 2 + 200, 780)
    a, b = frame(spec, t0), frame(spec, t1)
    assert lum(b, box_total) > lum(a, box_total) + 1.5


# --------------------------------------------------------- part 2: sound ---
def _aligned(ts, seconds):
    return all(abs(t * FPS - round(t * FPS)) < 1e-6 and 0 <= t <= seconds for t in ts)


def test_sound_at_is_frame_aligned_and_sorted_for_every_component(tmp_path):
    page = tmp_path / "p.png"
    Image.new("RGB", (1600, 900), (240, 240, 240)).save(page)
    specs = [
        GraphicSpec("stat", {"value": "127"}, seconds=4.0),
        ledger(8.0), bars(),
        GraphicSpec("quote", {"text": "ONE TWO"}, seconds=4.0),
        GraphicSpec("doc", {"src": str(page), "highlight": "0.3,0.5,0.4,0.05"}, seconds=6.0),
        GraphicSpec("statement", {"text": "A diamond, physically, is carbon"}, seconds=5.0),
        GraphicSpec("timeline", {"dates": "1888=Founded;1939=War;1947=Slogan"}, seconds=6.0),
        GraphicSpec("delta", {"from": "100", "to": "106", "unit": "m", "label": "REVENUE"}, seconds=6.0),
    ]
    for s in specs:
        ts = G.sound_at(s)
        assert ts == sorted(ts), s.component
        assert _aligned(ts, s.seconds), (s.component, ts)
    assert len(G.sound_at(specs[1])) >= 2       # rule and total


def test_sound_lands_on_the_ledger_totals_contact_frame():
    spec = ledger(12.0)
    k = round(G.sound_at(spec)[-1] * FPS)
    box = (W // 2 - 100, 640, W - 300, 790)         # the total row only
    fr = collect(spec, [k, k - 4, k - 12], box)
    final = fr[-1]

    def err(im):
        return max(abs(a - b) for a, b in zip(im.tobytes(), final.tobytes()))
    assert err(fr[k]) <= 16, "total has not landed on the sound's frame"
    assert err(fr[k - 4]) > 16, "total had already landed four frames before the sound"
    assert err(fr[k - 12]) > 100


def test_bars_make_one_sound_not_one_per_bar():
    """Three to ten sounds per eight seconds; pile-ups are noise. Added with
    the thinning (Task 11): before it, a bars beat reported one hit per bar."""
    assert len(G.sound_at(bars())) == 1
    five = GraphicSpec("bars", {"series": "a=5;b=4;c=3;d=2;e=1"}, seconds=6.0)
    assert len(G.sound_at(five)) == 1


def test_bars_sound_is_on_the_emphasis_bar_else_the_last_to_land():
    spec = bars()
    all_tops = [G._first_frame(spec, lambda t, i=i, h=h: G.has_landed(
        t, i * G.STAGGER + G.BAR_GROW, dist=h, dur=G.BAR_GROW))
        for i, h in enumerate(G._bar_heights(G._parse_series(spec.args["series"]), H * 0.44))]
    assert G.sound_at(spec) == [max(all_tops)]
    assert G.sound_at(bars(emphasis="2023")) == [all_tops[0]]
    assert G.sound_at(bars(emphasis="2024")) == [all_tops[1]]


def test_sound_lands_on_the_top_of_the_last_bar_to_land():
    spec = bars()
    ts = G.sound_at(spec)
    assert len(ts) == 1
    base_y, max_h = H * 0.70, H * 0.44
    target = [max_h * v / 25.1 for v in (25.1, 24.7, 21.7)]
    for i, t in [(2, ts[0])]:
        k = round(t * FPS)
        cx = int(W * 0.18 + (W * 0.64 / 3) * (i + 0.5))
        fr = collect(spec, [k, k - 4], (cx - 5, 0, cx + 5, H))

        def top(im):
            px = im.load()
            ys = [y for y in range(H) if abs(px[5, y][0] - 0x9B) < 8 and abs(px[5, y][1] - 0x8C) < 8
                  and y < base_y - 2]
            return min(ys) if ys else None
        want = base_y - target[i]
        assert top(fr[k]) is not None and abs(top(fr[k]) - want) <= 2, (i, top(fr[k]), want)
        assert top(fr[k - 4]) is None or top(fr[k - 4]) - want > 2


def test_sound_lands_on_the_stat_figures_last_change():
    spec = GraphicSpec("stat", {"value": "127", "label": "PER CARAT"}, seconds=4.0)
    k = round(G.sound_at(spec)[0] * FPS)
    box = (0, 200, W, 700)
    fr = collect(spec, [k, k - 1], box)
    assert fr[k].tobytes() == fr[-1].tobytes()
    assert fr[k - 1].tobytes() != fr[-1].tobytes()


# ---------------------------------------------------- part 3: statement ---
def stmt(**extra):
    return GraphicSpec("statement", {"text": "A diamond, physically, is carbon", **extra}, seconds=6.0)


def test_statement_renders_in_the_house_format(tmp_path):
    out = render_graphic(stmt(sub="and nothing else"), tmp_path / "s.mp4")
    assert_format(out, 6.0)


def test_statement_requires_text():
    with pytest.raises(GraphicError, match=r"statement: text is required"):
        GraphicSpec("statement", {"sub": "x"}, seconds=6.0).validate()


def test_statement_refuses_text_too_long_to_set_large():
    with pytest.raises(GraphicError, match=r"statement: text is too long to set large"):
        stmt(text="word " * 60).validate()


def test_statement_refuses_a_sub_that_does_not_fit():
    with pytest.raises(GraphicError, match=r"statement: sub is .* wide"):
        stmt(sub="x" * 400).validate()


def test_statement_is_set_large_and_has_no_lacquer():
    img = collect(stmt(), [])[-1]
    assert lacquer_count(img) == 0
    px = img.load()
    ys = [y for y in range(H) for x in range(0, W, 3) if px[x, y][0] > 200 and px[x, y][2] > 200]
    assert max(ys) - min(ys) > 100          # at least a line of display type


def test_statement_lines_are_staggered_and_the_hold_is_still():
    spec = GraphicSpec("statement", {"text": "A diamond, physically, is carbon, and nothing else at all"},
                       seconds=6.0)
    fr = collect(spec, [0, 20, 150, 170, 179])
    assert fr[150].tobytes() == fr[170].tobytes() == fr[179].tobytes()
    assert fr[0].tobytes() != fr[20].tobytes()


# ----------------------------------------------------- part 3: timeline ---
def tl(**extra):
    return GraphicSpec("timeline", {"dates": "1888=Syndicate formed;1939=Ad agency hired;1947=Slogan coined",
                                    **extra}, seconds=9.0)


def test_timeline_renders_in_the_house_format(tmp_path):
    assert_format(render_graphic(tl(land="1947"), tmp_path / "t.mp4"), 9.0)


@pytest.mark.parametrize("dates,message", [
    ("", r"timeline: dates is required"),
    ("1888=A", r"timeline: dates needs at least two entries"),
    ("1888=A;oops=B", r"timeline: 'oops' is not a year"),
    ("1888=A;1888=B", r"timeline: dates must run in order, but 1888 follows 1888"),
    ("1939=A;1888=B", r"timeline: dates must run in order, but 1888 follows 1939"),
    ("1888;1939=B", r"timeline: bad entry '1888'"),
    ("1=a;2=b;3=c;4=d;5=e;6=f;7=g", r"timeline: at most six dates, got 7"),
])
def test_timeline_refuses_bad_dates(dates, message):
    with pytest.raises(GraphicError, match=message):
        GraphicSpec("timeline", {"dates": dates}, seconds=9.0).validate()


def test_timeline_land_must_be_one_of_the_years():
    with pytest.raises(GraphicError, match=r"timeline: land '1950' is not one of the years \[1888, 1939, 1947\]"):
        tl(land="1950").validate()


def test_timeline_refuses_a_label_that_would_print_over_its_neighbour():
    with pytest.raises(GraphicError, match=r"timeline: label 'x{60}' is \d+px wide but each date has \d+px"):
        GraphicSpec("timeline", {"dates": "1888=" + "x" * 60 + ";1939=B"}, seconds=9.0).validate()


def test_timeline_lacquer_is_only_the_landing_date_and_only_late():
    spec = tl(land="1947")
    a, b = round(9 * 0.70 * FPS), round(9 * 0.86 * FPS)
    fr = collect(spec, [a, b])
    assert lacquer_count(fr[a]) == 0
    img = fr[-1]
    n = lacquer_count(img)
    assert n > 300
    third = W * 0.5 + (W * 0.64 / 3) * 1          # right-most date's slot
    assert lacquer_count(img, (0, 0, int(third - 250), H)) == 0


def test_timeline_without_land_has_no_lacquer():
    assert lacquer_count(collect(tl(), [])[-1]) == 0


def test_timeline_dates_march_in_order_and_hold_is_still():
    spec = tl(land="1947")
    # leftmost label region fills before the rightmost
    left, right = (200, 400, 700, 700), (1250, 400, 1750, 700)
    fr = collect(spec, [round(9 * 0.3 * FPS), round(9 * 0.9 * FPS), round(9 * 0.95 * FPS)])
    early = fr[round(9 * 0.3 * FPS)]
    assert lum(early, left) > lum(early, right) + 1
    assert fr[round(9 * 0.9 * FPS)].tobytes() == fr[round(9 * 0.95 * FPS)].tobytes() == fr[-1].tobytes()


def test_timeline_sound_is_the_landing_date():
    spec = tl(land="1947")
    ts = G.sound_at(spec)
    assert abs(ts[-1] / 9.0 - 0.80) < 0.02


# --------------------------------------------------------- part 3: delta ---
def dl(**extra):
    return GraphicSpec("delta", {"from": "100", "to": "106", "unit": "m", "label": "REVENUE",
                                 "pct": "6", **extra}, seconds=7.0)


def test_delta_renders_in_the_house_format(tmp_path):
    assert_format(render_graphic(dl(), tmp_path / "d.mp4"), 7.0)


@pytest.mark.parametrize("args,message", [
    ({"to": "1"}, r"delta: from is required"),
    ({"from": "1"}, r"delta: to is required"),
    ({"from": "x", "to": "1"}, r"delta: from must be a number, got 'x'"),
    ({"from": "1", "to": "nan"}, r"delta: to must be a finite number, got 'nan'"),
    ({"from": "100", "to": "106", "pct": "abc"}, r"delta: pct must be a number, got 'abc'"),
    ({"from": "100", "to": "106", "pct": "20"},
     r"delta: pct says 20 but 100 to 106 is 6\.0%; refusing a change that does not match its figures"),
    ({"from": "100", "to": "94", "pct": "6"},
     r"delta: pct says 6 but 100 to 94 is -6\.0%"),
    ({"from": "0", "to": "5", "pct": "5"}, r"delta: pct is undefined when from is 0"),
    ({"from": "1", "to": "2", "payoff": "maybe"}, r"delta: payoff must be yes or no, got 'maybe'"),
])
def test_delta_refuses_bad_arguments(args, message):
    with pytest.raises(GraphicError, match=message):
        GraphicSpec("delta", args, seconds=7.0).validate()


def test_delta_accepts_rounded_percentages_within_one_point():
    GraphicSpec("delta", {"from": "24.7", "to": "21.7", "pct": "-12"}, seconds=7.0).validate()


def test_delta_shows_a_negative_to_figure_with_a_true_minus_and_no_default_lacquer():
    spec = GraphicSpec("delta", {"from": "120", "to": "-500", "unit": "m", "label": "EBITDA"}, seconds=7.0)
    assert lacquer_count(collect(spec, [])[-1]) == 0


def test_delta_payoff_paints_only_the_to_figure_and_only_late():
    spec = dl(payoff="yes")
    a = round(7 * 0.70 * FPS)
    fr = collect(spec, [a])
    assert lacquer_count(fr[a]) == 0
    img = fr[-1]
    assert lacquer_count(img, (W // 2 + 50, 0, W, H)) > 800
    assert lacquer_count(img, (0, 0, W // 2 - 50, H)) == 0


def test_delta_from_enters_before_the_change_before_the_to_figure():
    spec = dl()
    fr = collect(spec, [round(7 * 0.3 * FPS), round(7 * 0.55 * FPS), round(7 * 0.9 * FPS)])
    left, mid, right = (200, 300, 760, 760), (800, 300, 1120, 760), (1160, 300, 1720, 760)
    t1, t2 = fr[round(7 * 0.3 * FPS)], fr[round(7 * 0.55 * FPS)]
    assert lum(t1, left) > lum(t1, right) + 3 and lum(t1, mid) < lum(t1, left)
    assert lum(t2, right) < lum(t2, left)
    assert fr[round(7 * 0.9 * FPS)].tobytes() == fr[-1].tobytes()


def test_delta_sound_includes_the_to_figures_landing_near_80_percent():
    ts = G.sound_at(dl())
    assert len(ts) >= 2 and abs(ts[-1] / 7.0 - 0.80) < 0.02


def test_new_components_are_registered_not_dispatched():
    for name in ("statement", "timeline", "delta"):
        assert name in G._REGISTRY
    from studio.film.script import parse, check
    s = parse("[gfx: statement | text=A diamond is carbon]\nSome words that are said here now.\n")
    assert check(s, Path(".")) == []


# ------------------------------------------------- build wiring (after) ---
def test_build_places_transients_on_contact_frames_not_beat_starts():
    """Written after the code worked: the build reads sound_at, offset by the beat's start."""
    from studio.film.build import FilmSpec, gfx_sound_times
    from studio.film.script import parse
    s = parse("[gfx: ledger | rows=A=10;B=-5 | total=5 | unit=$]\n" + "word " * 20 + "\n")
    spec = FilmSpec()
    rows = [{"kind": "gfx", "start": 100.0, "duration": 8.0}]
    got = gfx_sound_times(s.beats, rows, Path("."), spec)
    want = [100.0 + t for t in G.sound_at(GraphicSpec(
        "ledger", {"rows": "A=10;B=-5", "total": "5", "unit": "$"}, seconds=8.0))]
    assert got == pytest.approx(want, abs=1e-3)
    assert len(got) == 2 and got[0] > 100.0


# ------------------------------------------- no dark ghost before an entrance ---
def _grey(v=40, size=(200, 120)):
    return Image.new("RGB", size, (v, v, v))


def test_a_fade_composites_over_the_backdrop_never_darker_than_it():
    """Fading toward flat ink on a lit stage left a dark ghost of the text at low
    opacity. A fade must blend with what is behind it."""
    font = G._font(G.FONTS, 60)
    img = _grey()
    d = G._Draw(img)
    d.text((10, 20), "88", font=font, fill=G._mix("#FFFFFF", "#0B0A0A", 0.3))
    a = np.asarray(img, dtype=int)
    assert a.min() == 40, f"a pixel went darker than the backdrop: {a.min()}"
    assert 40 + 0.3 * 215 - 12 <= a.max() <= 40 + 0.3 * 215 + 2, a.max()   # 0.3 of the way to white


def test_a_fade_at_zero_draws_nothing_and_at_one_draws_the_colour():
    font = G._font(G.FONTS, 60)
    zero, one = _grey(), _grey()
    G._Draw(zero).text((10, 20), "88", font=font, fill=G._mix("#FFFFFF", "#0B0A0A", 0.0))
    G._Draw(one).text((10, 20), "88", font=font, fill=G._mix("#FFFFFF", "#0B0A0A", 1.0))
    assert zero.tobytes() == _grey().tobytes()
    assert np.asarray(one, dtype=int).max() == 255


def test_a_fading_ellipse_is_not_a_dark_disc():
    img = _grey()
    G._Draw(img).ellipse([50, 30, 90, 70], fill=G._mix("#FFFFFF", "#0B0A0A", 0.2))
    a = np.asarray(img, dtype=int)
    assert a.min() == 40 and a.max() == round(40 + 0.2 * 215)


def test_the_first_frame_of_a_centred_statement_is_the_bare_lit_stage():
    spec = GraphicSpec("statement", {"text": "A diamond is carbon", "sub": "x"}, seconds=6.0)
    img = collect(spec, [0])[0]
    stage = G._stage(G.CardStyle(), W, H, (0.5, 0.5))
    # the stage is focused a little above centre in a statement, so compare by
    # structure: no pixel may be darker than its blurred neighbourhood by a ghost's margin
    a = np.asarray(img.convert("L"), dtype=int)
    b = np.asarray(stage.convert("L"), dtype=int)
    centre = (slice(H // 2 - 200, H // 2 + 200), slice(W // 2 - 500, W // 2 + 500))
    assert a[centre].min() >= b[centre].min() - 8
