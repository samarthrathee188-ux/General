"""Animated full-frame graphics, rendered with Pillow and piped to ffmpeg.

Pillow over Remotion was settled by measurement (docs/graphics-benchmark.md):
0.31-0.38 s of work per second of output against 3.4-3.5. A graphic is its own
beat and its MP4 is joined to the others with `concat -c copy`, so the encode
settings here must equal FilmSpec's: 1920x1080, 30 fps, h264, CRF 20, yuv420p.

Adding a component: write `_validate_x(spec)` and `_frames_x(spec, style)`,
then register both with `register("x", validate=..., frames=...)`. validate()
and render_graphic() dispatch through that registry; nothing else changes.

House motion rules, as code:
  * one entrance per element: a fade plus a slide, never also a scale
  * 80 ms stagger between elements of a group
  * the count-up eases out over 1.2 s, then holds; nothing moves in the hold
  * lacquer red is spent sparingly: a stat's unit takes it as an accent so the
    ledger's total can be the full payoff
"""

from __future__ import annotations

import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterator

from PIL import Image, ImageDraw, ImageFont

from .cards import FONTS, FONTS_BODY, CardStyle, _font

BACKEND = "pillow"   # decided by studio/bench_graphics.py; see docs/graphics-benchmark.md

STAGGER = 0.080          # seconds between elements in a group
ENTRANCE = 0.40          # seconds for one fade-plus-slide
SLIDE_PX = 36            # how far an element travels while it fades in
COUNT_SECONDS = 1.2      # the count-up eases out over this, then holds
CRF = 20


class GraphicError(ValueError):
    pass


@dataclass
class GraphicSpec:
    component: str
    args: dict[str, str] = field(default_factory=dict)
    seconds: float = 4.0
    width: int = 1920
    height: int = 1080
    fps: int = 30

    def validate(self) -> None:
        """Raise GraphicError if the spec cannot be rendered. Dispatches to the
        component's own rules, so each component owns its own arguments."""
        if self.component not in _REGISTRY:
            raise GraphicError(
                f"unknown graphic '{self.component}'; expected one of {sorted(_REGISTRY)}"
            )
        if not self.seconds > 0:
            raise GraphicError(f"{self.component}: seconds must be positive, got {self.seconds}")
        if self.width <= 0 or self.height <= 0 or self.fps <= 0:
            raise GraphicError(f"{self.component}: width, height and fps must be positive")
        _REGISTRY[self.component].validate(self)


@dataclass(frozen=True)
class _Component:
    validate: Callable[[GraphicSpec], None]
    frames: Callable[[GraphicSpec, CardStyle], Iterator[bytes]]


_REGISTRY: dict[str, _Component] = {}


def register(
    name: str,
    validate: Callable[[GraphicSpec], None],
    frames: Callable[[GraphicSpec, CardStyle], Iterator[bytes]],
) -> None:
    """Plug a component in. `frames` yields one RGB24 frame (bytes) per frame."""
    _REGISTRY[name] = _Component(validate, frames)


def parse_args(lines: list[str]) -> dict[str, str]:
    """['value=127', 'label=PER CARAT'] -> {'value': '127', 'label': 'PER CARAT'}.
    Splits on the first '=' only, so a value may itself contain '='. A part
    with no '=' or an empty key is an error, not silently dropped."""
    out: dict[str, str] = {}
    for part in lines:
        key, sep, val = part.partition("=")
        key = key.strip().lower()
        if not sep or not key:
            raise GraphicError(f"bad argument '{part}'; expected key=value")
        out[key] = val.strip()
    return out


# ---------------------------------------------------------------- motion ---
def ease_out_cubic(t: float) -> float:
    t = min(max(t, 0.0), 1.0)
    return 1 - (1 - t) ** 3


def entrance(t: float, index: int) -> tuple[float, float]:
    """(opacity, y-offset in px) of element `index` in a group at time t.
    One entrance only: fade and slide together, 80 ms after the previous."""
    p = ease_out_cubic((t - index * STAGGER) / ENTRANCE)
    return p, (1 - p) * SLIDE_PX


def _tracked(draw, xy, text, font, fill, tracking):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking


def _tracked_width(draw, text, font, tracking):
    return sum(draw.textlength(c, font=font) + tracking for c in text) - tracking


def _mix(fg: str, bg: str, a: float) -> tuple[int, int, int]:
    f = [int(fg[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(bg[i:i + 2], 16) for i in (1, 3, 5)]
    return tuple(round(b[i] + (f[i] - b[i]) * a) for i in range(3))  # type: ignore[return-value]


# ------------------------------------------------------------------ stat ---
def _number(value: str) -> float:
    return float(value.replace(",", ""))


def _validate_stat(spec: GraphicSpec) -> None:
    raw = spec.args.get("value", "").strip()
    try:
        n = _number(raw)
    except ValueError:
        raise GraphicError(f"stat: value must be a number, got {raw!r}" if raw
                           else "stat: value is required (a number)") from None
    if n != n or n in (float("inf"), float("-inf")):
        raise GraphicError(f"stat: value must be a finite number, got {raw!r}")


def _format(n: float, decimals: int, commas: bool) -> str:
    return f"{n:,.{decimals}f}" if commas else f"{n:.{decimals}f}"


def _frames_stat(spec: GraphicSpec, style: CardStyle) -> Iterator[bytes]:
    raw = spec.args["value"].strip()
    target = _number(raw)
    decimals = len(raw.split(".", 1)[1]) if "." in raw else 0
    commas = "," in raw
    unit = spec.args.get("unit", "").strip()
    label = spec.args.get("label", "").strip().upper()
    W, H = spec.width, spec.height
    final = _format(target, decimals, commas)

    # Size the figure so the final string plus unit fits; layout is fixed
    # from the final width so nothing shifts while the digits change.
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    size = int(H * 0.39)
    while True:
        big = _font(FONTS, size)
        mid = _font(FONTS, size // 2)
        fw = probe.textlength(final, font=big)
        uw = probe.textlength(unit, font=mid) if unit else 0
        gap = size * 0.06 if unit else 0
        if fw + gap + uw <= W * 0.8 or size <= 40:
            break
        size -= 8
    lab_font = _font(FONTS_BODY, int(H * 0.058))
    tracking = H * 0.012
    total_w = fw + gap + uw
    x0 = (W - total_w) / 2
    fig_y = H * 0.50 - size * 0.62
    unit_y = fig_y + size * 0.14
    lab_y = H * 0.50 + size * 0.46

    n_frames = max(1, round(spec.seconds * spec.fps))
    last_key, last_bytes = None, b""
    for f in range(n_frames):
        t = f / spec.fps
        shown = target * ease_out_cubic(t / COUNT_SECONDS)
        text = _format(shown, decimals, commas)
        ops = [entrance(t, i) for i in range(3)]
        key = (text, tuple(round(a, 3) for a, _ in ops), tuple(round(d, 1) for _, d in ops))
        if key != last_key:   # during the hold nothing changes: reuse the frame
            img = Image.new("RGB", (W, H), style.ink)
            d = ImageDraw.Draw(img)
            a, dy = ops[0]
            d.text((x0, fig_y + dy), text, font=big, fill=_mix(style.text, style.ink, a))
            if unit:
                a, dy = ops[1]
                d.text((x0 + fw + gap, unit_y + dy), unit, font=mid,
                       fill=_mix(style.lacquer, style.ink, a))
            if label:
                a, dy = ops[2]
                lw = _tracked_width(d, label, lab_font, tracking)
                _tracked(d, ((W - lw) / 2, lab_y + dy), label, lab_font,
                         _mix(style.muted, style.ink, a), tracking)
            last_key, last_bytes = key, img.tobytes()
        yield last_bytes


register("stat", validate=_validate_stat, frames=_frames_stat)


# ---------------------------------------------------------------- ledger ---
LEDGER_TOLERANCE = 0.01
RULE_SECONDS = 0.5       # the rule draws left to right over this
MINUS = "\u2212"         # a true minus, not a hyphen: costs read as costs


def _parse_rows(raw: str) -> list[tuple[str, float]]:
    rows: list[tuple[str, float]] = []
    for part in (p for p in raw.split(";") if p.strip()):
        label, sep, val = part.rpartition("=")
        if not sep or not label.strip():
            raise GraphicError(f"ledger: bad row {part.strip()!r}; expected LABEL=NUMBER")
        try:
            n = _number(val.strip())
        except ValueError:
            raise GraphicError(
                f"ledger: row {label.strip()!r} needs a number, got {val.strip()!r}") from None
        if n != n or n in (float("inf"), float("-inf")):
            raise GraphicError(f"ledger: row {label.strip()!r} must be finite, got {val.strip()!r}")
        rows.append((label.strip(), n))
    return rows


def _fmt_sum(n: float) -> str:
    return f"{n:,.2f}".rstrip("0").rstrip(".")


def _validate_ledger(spec: GraphicSpec) -> None:
    rows = _parse_rows(spec.args.get("rows", ""))
    if not rows:
        raise GraphicError("ledger: rows is required (LABEL=NUMBER;LABEL=NUMBER;...)")
    raw = spec.args.get("total", "").strip()
    try:
        total = _number(raw)
    except ValueError:
        raise GraphicError(f"ledger: total must be a number, got {raw!r}" if raw
                           else "ledger: total is required (a number)") from None
    if total != total or total in (float("inf"), float("-inf")):
        raise GraphicError(f"ledger: total must be a finite number, got {raw!r}")
    # The guard. A ledger that animates arithmetic which does not add up
    # publishes a false figure with full visual confidence. No bypass.
    computed = sum(v for _, v in rows)
    if abs(computed - total) > LEDGER_TOLERANCE:
        raise GraphicError(
            f"ledger: rows sum to {_fmt_sum(computed)}, but total says {_fmt_sum(total)}; "
            f"refusing to render arithmetic that does not add up"
        )


def _signed(n: float, decimals: int, unit: str) -> str:
    body = _format(abs(n), decimals, True)
    return f"{MINUS if n < 0 else ''}{unit}{body}"


def _decimals(raw: str) -> int:
    return len(raw.split(".", 1)[1]) if "." in raw else 0


def _frames_ledger(spec: GraphicSpec, style: CardStyle) -> Iterator[bytes]:
    rows = _parse_rows(spec.args["rows"])
    raw_vals = [p.rpartition("=")[2].strip() for p in spec.args["rows"].split(";") if p.strip()]
    total_raw = spec.args["total"].strip()
    total = _number(total_raw)
    dec = max([_decimals(r) for r in raw_vals] + [_decimals(total_raw)])
    unit = spec.args.get("unit", "").strip()
    caption = spec.args.get("label", "").strip().upper()
    total_label = (spec.args.get("total_label", "").strip() or "TOTAL").upper()
    W, H = spec.width, spec.height
    n = len(rows)

    # Fit n rows plus the total row between 12% and 86% of the frame height.
    row_h = min(H * 0.115, (H * 0.60) / (n + 1.6))
    fsize = int(row_h * 0.52)
    font = _font(FONTS_BODY, fsize)
    tfont = _font(FONTS, int(fsize * 1.45))
    cap_font = _font(FONTS_BODY, int(H * 0.038))
    tracking = H * 0.006
    left, right = W * 0.22, W * 0.78
    top = H * 0.5 - (row_h * (n + 1.6) + (H * 0.07 if caption else 0)) / 2
    rule_y = top + row_h * n + row_h * 0.15
    total_y = rule_y + row_h * 0.35
    cap_y = total_y + row_h * 1.45

    rule_start = (n - 1) * STAGGER + ENTRANCE          # after the last row lands
    total_start = rule_start + RULE_SECONDS
    total_index = round(total_start / STAGGER)         # the total's slot in the cascade
    total_text = _signed(total, dec, unit)
    row_text = [_signed(v, dec, unit) for _, v in rows]

    n_frames = max(1, round(spec.seconds * spec.fps))
    last_key, last_bytes = None, b""
    for f in range(n_frames):
        t = f / spec.fps
        ops = [entrance(t, i) for i in range(n)]
        rule_p = ease_out_cubic((t - rule_start) / RULE_SECONDS)
        tot = entrance(t, total_index)
        cap = entrance(t, total_index + 1)
        key = (tuple((round(a, 3), round(d, 1)) for a, d in ops), round(rule_p, 3),
               round(tot[0], 3), round(tot[1], 1), round(cap[0], 3), round(cap[1], 1))
        if key != last_key:     # during the hold nothing changes: reuse the frame
            img = Image.new("RGB", (W, H), style.ink)
            d = ImageDraw.Draw(img)
            for i, ((label, _), txt) in enumerate(zip(rows, row_text)):
                a, dy = ops[i]
                y = top + i * row_h + dy
                d.text((left, y), label.upper(), font=font, fill=_mix(style.muted, style.ink, a))
                d.text((right - d.textlength(txt, font=font), y), txt, font=font,
                       fill=_mix(style.text, style.ink, a))
            if rule_p > 0:
                d.rectangle([left, rule_y, left + (right - left) * rule_p, rule_y + 3],
                            fill=style.muted)
            a, dy = tot
            if a > 0:
                d.text((left, total_y + dy), total_label, font=font, fill=_mix(style.muted, style.ink, a))
                d.text((right - d.textlength(total_text, font=tfont), total_y + dy - fsize * 0.2 ),
                       total_text, font=tfont, fill=_mix(style.lacquer, style.ink, a))
            a, dy = cap
            if caption and a > 0:
                cw = _tracked_width(d, caption, cap_font, tracking)
                _tracked(d, ((W - cw) / 2, cap_y + dy), caption, cap_font,
                         _mix(style.muted, style.ink, a), tracking)
            last_key, last_bytes = key, img.tobytes()
        yield last_bytes


register("ledger", validate=_validate_ledger, frames=_frames_ledger)


# ------------------------------------------------------------------ bars ---
MAX_BARS = 5
BAR_GROW = 0.9           # a bar grows from zero over this, ease-out


def _parse_series(raw: str) -> list[tuple[str, str, float]]:
    """'2024=24.7;2025=21.7' -> [(label, raw_value, number)]."""
    out: list[tuple[str, str, float]] = []
    for part in (p for p in raw.split(";") if p.strip()):
        label, sep, val = part.rpartition("=")
        if not sep or not label.strip():
            raise GraphicError(f"bars: bad series entry {part.strip()!r}; expected LABEL=NUMBER")
        try:
            n = _number(val.strip())
        except ValueError:
            raise GraphicError(
                f"bars: {label.strip()!r} needs a number, got {val.strip()!r}") from None
        if n != n or n in (float("inf"), float("-inf")):
            raise GraphicError(f"bars: {label.strip()!r} must be finite, got {val.strip()!r}")
        if n < 0:
            raise GraphicError(f"bars: {label.strip()!r} is negative ({val.strip()}); "
                               f"bars start at zero and cannot show it")
        out.append((label.strip(), val.strip(), n))
    return out


def _validate_bars(spec: GraphicSpec) -> None:
    series = _parse_series(spec.args.get("series", ""))
    if len(series) < 2:
        raise GraphicError("bars: series needs at least two entries (LABEL=NUMBER;LABEL=NUMBER)")
    if len(series) > MAX_BARS:
        raise GraphicError(f"bars: at most five series, got {len(series)}")
    if max(v for _, _, v in series) <= 0:
        raise GraphicError("bars: every value is zero; nothing to scale against")
    # Labels that are wider than their slot are drawn over their neighbours:
    # found on the real film ("2024 PRODUCTION" over "2025 PRODUCTION").
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    lab_font = _font(FONTS_BODY, int(spec.height * 0.042))
    slot = (spec.width * 0.64) / len(series)
    for label, _, _ in series:
        w = probe.textlength(label.upper(), font=lab_font)
        if w > slot * 0.95:
            raise GraphicError(
                f"bars: label {label!r} is {w:.0f}px wide but each bar has {slot:.0f}px; "
                f"it would print over its neighbour. Shorten it, or use fewer bars")


def _frames_bars(spec: GraphicSpec, style: CardStyle) -> Iterator[bytes]:
    series = _parse_series(spec.args["series"])
    n = len(series)
    unit = spec.args.get("unit", "").strip()
    caption = spec.args.get("label", "").strip().upper()
    W, H = spec.width, spec.height
    peak = max(v for _, _, v in series)
    dec = max(_decimals(raw) for _, raw, _ in series)
    commas = any("," in raw for _, raw, _ in series)
    texts = [(_format(v, dec, commas) + (f" {unit}" if unit else "")) for _, _, v in series]

    slot = (W * 0.64) / n
    bar_w = min(slot * 0.58, W * 0.14)
    left = W * 0.18
    base_y = H * 0.70
    max_h = H * 0.44
    val_font = _font(FONTS, int(H * 0.055))
    lab_font = _font(FONTS_BODY, int(H * 0.042))
    cap_font = _font(FONTS_BODY, int(H * 0.038))
    tracking = H * 0.006
    cap_y = base_y + H * 0.12
    top_i = next(i for i, (_, _, v) in enumerate(series) if v == peak)   # the first largest

    n_frames = max(1, round(spec.seconds * spec.fps))
    last_key, last_bytes = None, b""
    for f in range(n_frames):
        t = f / spec.fps
        grow = [ease_out_cubic((t - i * STAGGER) / BAR_GROW) for i in range(n)]
        cap = entrance(t, n)
        key = (tuple(round(g, 4) for g in grow), round(cap[0], 3), round(cap[1], 1))
        if key != last_key:     # during the hold nothing changes: reuse the frame
            img = Image.new("RGB", (W, H), style.ink)
            d = ImageDraw.Draw(img)
            for i, ((label, _, v), txt) in enumerate(zip(series, texts)):
                cx = left + slot * (i + 0.5)
                h = max_h * (v / peak) * grow[i]
                color = style.lacquer if i == top_i else style.muted
                if h >= 1:
                    d.rectangle([cx - bar_w / 2, base_y - h, cx + bar_w / 2, base_y], fill=color)
                a = grow[i]
                if a > 0:   # the value rides the bar's top and fades with its growth
                    vw = d.textlength(txt, font=val_font)
                    d.text((cx - vw / 2, base_y - h - H * 0.095), txt, font=val_font,
                           fill=_mix(style.text, style.ink, a))
                    lw = d.textlength(label.upper(), font=lab_font)
                    d.text((cx - lw / 2, base_y + H * 0.025), label.upper(), font=lab_font,
                           fill=_mix(style.muted, style.ink, a))
            a, dy = cap
            if caption and a > 0:
                cw = _tracked_width(d, caption, cap_font, tracking)
                _tracked(d, ((W - cw) / 2, cap_y + dy), caption, cap_font,
                         _mix(style.muted, style.ink, a), tracking)
            last_key, last_bytes = key, img.tobytes()
        yield last_bytes


register("bars", validate=_validate_bars, frames=_frames_bars)


# ----------------------------------------------------------------- quote ---
QUOTE_WIDTH = 2 / 3      # the body is set within this share of the frame width
QUOTE_MAX_SIZE = 0.15    # of frame height: the largest the body is ever set
QUOTE_MIN_SIZE = 0.045   # below this it is not readable on a phone: refuse
QUOTE_MAX_BLOCK = 0.46   # of frame height: the most vertical room the body may take


DEFAULT_MAX_LINES = 2


def _max_lines(args: dict[str, str]) -> int:
    raw = args.get("max_lines", "").strip()
    if not raw:
        return DEFAULT_MAX_LINES
    try:
        n = int(raw)
    except ValueError:
        n = 0
    if n < 1:
        raise GraphicError(f"quote: max_lines must be a whole number of 1 or more, got {raw!r}")
    return n


def _balanced(draw, words: list[str], font, max_w: float, n: int,
              memo: dict | None = None) -> list[str] | None:
    """Split words into exactly n lines, each within max_w, minimising the widest
    line, so the lines come out of similar length instead of greedy-then-stub."""
    if len(words) < n:
        return None
    memo = {} if memo is None else memo

    def w(i: int, j: int) -> float:
        if (i, j) not in memo:
            memo[(i, j)] = draw.textlength(" ".join(words[i:j]), font=font)
        return memo[(i, j)]
    INF = float("inf")
    # best[k][j] = smallest possible widest line splitting words[:j] into k lines
    best = [[INF] * (len(words) + 1) for _ in range(n + 1)]
    cut = [[0] * (len(words) + 1) for _ in range(n + 1)]
    best[0][0] = 0.0
    for k in range(1, n + 1):
        for j in range(k, len(words) + 1):
            for i in range(k - 1, j):
                width = w(i, j)
                if width > max_w or best[k - 1][i] == INF:
                    continue
                cand = max(best[k - 1][i], width)
                if cand < best[k][j]:
                    best[k][j], cut[k][j] = cand, i
    if best[n][len(words)] == INF:
        return None
    lines, j = [], len(words)
    for k in range(n, 0, -1):
        i = cut[k][j]
        lines.append(" ".join(words[i:j]))
        j = i
    return lines[::-1]


def _set_at(text, W, H, limit):
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    words = text.split()
    size = int(H * QUOTE_MAX_SIZE)
    while size >= int(H * QUOTE_MIN_SIZE):
        font = _font(FONTS, size)
        if max(probe.textlength(wd, font=font) for wd in words) > W * QUOTE_WIDTH:
            size -= 4           # a single word too wide: no line count can fix it
            continue
        memo: dict = {}
        total = probe.textlength(text, font=font)
        space = probe.textlength(" ", font=font)
        for n in range(1, min(limit, len(words)) + 1):
            if n * (W * QUOTE_WIDTH + space) < total:
                continue        # cannot possibly fit in n lines at this size
            lines = _balanced(probe, words, font, W * QUOTE_WIDTH, n, memo)
            if lines is not None:
                if len(lines) * size * 1.18 <= H * QUOTE_MAX_BLOCK:
                    return font, size, lines
                break           # more lines only get taller at this size
        size -= 4
    return None


def _overflow_lines(H: int) -> int:
    """Most lines the vertical budget can hold even at the smallest size."""
    return max(1, int(H * QUOTE_MAX_BLOCK / (H * QUOTE_MIN_SIZE * 1.18)))


def _fit_quote(text: str, W: int, H: int, max_lines: int = DEFAULT_MAX_LINES):
    """Largest size whose balanced lines fit two thirds of the width, in at most
    max_lines. A pull quote is a designed object: two balanced lines beat three
    greedy ones, so size gives way before the line count does. If it cannot be
    set readably within max_lines, overflow is allowed rather than illegibility.
    Returns (font, size, lines) or None."""
    cap = _overflow_lines(H)      # more lines than the frame can hold are never feasible
    return _set_at(text, W, H, min(max_lines, cap)) or _set_at(text, W, H, cap)


def _validate_quote(spec: GraphicSpec) -> None:
    text = " ".join(spec.args.get("text", "").split())
    if not text:
        raise GraphicError("quote: text is required")
    limit = _max_lines(spec.args)
    if _fit_quote(text, spec.width, spec.height, limit) is None:
        raise GraphicError(
            f"quote: text is too long to set readably in two thirds of the frame "
            f"({len(text)} characters); shorten it or split it across two quotes")


def _frames_quote(spec: GraphicSpec, style: CardStyle) -> Iterator[bytes]:
    text = " ".join(spec.args["text"].split())
    source = spec.args.get("source", "").strip().upper()
    W, H = spec.width, spec.height
    font, size, lines = _fit_quote(text, W, H, _max_lines(spec.args))
    line_h = size * 1.18
    mark_font = _font(FONTS, int(H * 0.22))
    src_font = _font(FONTS_BODY, int(H * 0.036))
    tracking = H * 0.006

    mark_h = H * 0.10                      # room the mark takes (its glyph sits high)
    block_h = len(lines) * line_h
    src_h = H * 0.05 if source else 0
    gap = H * 0.05
    total = mark_h + gap + block_h + (gap + src_h if source else 0)
    mark_y = (H - total) / 2 - H * 0.075   # shift up: the glyph's box is taller than it looks
    text_y = (H - total) / 2 + mark_h + gap
    src_y = text_y + block_h + gap

    n_frames = max(1, round(spec.seconds * spec.fps))
    last_key, last_bytes = None, b""
    for f in range(n_frames):
        t = f / spec.fps
        mk, body, src = entrance(t, 0), entrance(t, 1), entrance(t, 2)
        key = tuple((round(a, 3), round(d, 1)) for a, d in (mk, body, src))
        if key != last_key:     # during the hold nothing changes: reuse the frame
            img = Image.new("RGB", (W, H), style.ink)
            d = ImageDraw.Draw(img)
            a, dy = mk
            if a > 0:               # the mark takes the accent; the words never do
                mw = d.textlength("\u201c", font=mark_font)
                d.text(((W - mw) / 2, mark_y + dy), "\u201c", font=mark_font,
                       fill=_mix(style.lacquer, style.ink, a))
            a, dy = body
            if a > 0:
                for i, line in enumerate(lines):
                    lw = d.textlength(line, font=font)
                    d.text(((W - lw) / 2, text_y + i * line_h + dy), line, font=font,
                           fill=_mix(style.text, style.ink, a))
            a, dy = src
            if source and a > 0:
                sw = _tracked_width(d, source, src_font, tracking)
                _tracked(d, ((W - sw) / 2, src_y + dy), source, src_font,
                         _mix(style.muted, style.ink, a), tracking)
            last_key, last_bytes = key, img.tobytes()
        yield last_bytes


register("quote", validate=_validate_quote, frames=_frames_quote)


# ------------------------------------------------------------------- doc ---
# The source document itself, on screen: pushed in slowly, everything outside
# the relevant line dimmed once, a lacquer underline swept across that line.
# Lacquer is the underline only; the dimming is neutral so red keeps escalating
# toward the ledger's total.
MIN_RECT = 0.005         # a highlight narrower or shorter than this is invisible
DIM_TO = 0.35            # brightness left outside the rect
DIM_START = 0.50         # s: the dim comes in once, after the page has settled
SWEEP_START = 1.10       # s: underline starts once the dim has finished
SWEEP_SECONDS = 0.80
PUSH_SECONDS = 5.0       # push-in eases out over this, then the frame is still
PUSH_ZOOM = 0.10         # +10% by the end of the push
PAGE_BOX = (0.94, 0.86)  # fraction of the frame a page may occupy (contain-fit)
PAD_PX = 8               # clear margin around the rect so glyphs are not clipped
UNDERLINE_PX = 6
DOC_MIN_SECONDS = SWEEP_START + SWEEP_SECONDS + 0.5


def parse_highlight(raw: str) -> tuple[float, float, float, float]:
    """'x,y,w,h' normalised 0..1 -> floats, or GraphicError. Shared by doc's
    validate and by pick-rect, so the picker can never print what check refuses."""
    raw = (raw or "").strip()
    if not raw:
        raise GraphicError("doc: highlight is required, as x,y,w,h each 0..1")
    try:
        parts = [float(p) for p in raw.split(",")]
    except ValueError:
        parts = []
    if len(parts) != 4:
        raise GraphicError(f"doc: highlight must be four numbers x,y,w,h, got {raw!r}")
    x, y, w, h = parts
    if not all(0.0 <= v <= 1.0 for v in parts):   # NaN fails this too
        raise GraphicError(f"doc: highlight values must each be between 0 and 1, got {raw!r}")
    if not (w > MIN_RECT and h > MIN_RECT):
        raise GraphicError(
            f"doc: highlight must be wider and taller than {MIN_RECT}, got w={w} h={h}")
    if x + w > 1.0 + 1e-9 or y + h > 1.0 + 1e-9:
        raise GraphicError(f"doc: highlight runs off the page (x+w={x + w:g}, y+h={y + h:g})")
    return x, y, w, h


def _validate_doc(spec: GraphicSpec) -> None:
    parse_highlight(spec.args.get("highlight", ""))   # rect first: no file needed
    src = spec.args.get("src", "").strip()
    if not src:
        raise GraphicError("doc: src is required (path to the page image)")
    p = Path(src)
    if not p.is_file():
        raise GraphicError(f"doc: src not found - {src}")
    try:
        with Image.open(p) as im:
            im.verify()
    except Exception:
        raise GraphicError(f"doc: src is not a readable image - {src}") from None
    if spec.seconds < DOC_MIN_SECONDS:
        raise GraphicError(
            f"doc: needs at least {DOC_MIN_SECONDS:.1f} s for the dim and the sweep, "
            f"got {spec.seconds}")


def _frames_doc(spec: GraphicSpec, style: CardStyle) -> Iterator[bytes]:
    W, H = spec.width, spec.height
    rx, ry, rw, rh = parse_highlight(spec.args["highlight"])
    label = spec.args.get("label", "").strip().upper()
    with Image.open(spec.args["src"]) as im:
        page = im.convert("RGB")

    # Contain-fit: scale to the largest size inside the box, centred, never
    # cropped or stretched. A page of another aspect ratio gets ink either side.
    bw, bh = W * PAGE_BOX[0], H * PAGE_BOX[1]
    s = min(bw / page.width, bh / page.height)
    pw, ph = round(page.width * s), round(page.height * s)
    px0, py0 = round((W - pw) / 2), round(H * 0.47 - ph / 2)
    base = Image.new("RGB", (W, H), style.ink)
    base.paste(page.resize((pw, ph), Image.LANCZOS), (px0, py0))
    dimmed = base.point(lambda v: round(v * DIM_TO))

    # rect in canvas pixels, padded, as a mask: 255 inside
    L, T = px0 + rx * pw - PAD_PX, py0 + ry * ph - PAD_PX
    R, B = px0 + (rx + rw) * pw + PAD_PX, py0 + (ry + rh) * ph + PAD_PX
    keep = Image.new("L", (W, H), 0)
    ImageDraw.Draw(keep).rectangle([L, T, R, B], fill=255)
    cx, cy = (L + R) / 2, (T + B) / 2          # zoom anchor: the rect's centre
    ul_y = B + 2                                # underline sits just below the rect
    ul_x0, ul_x1 = px0 + rx * pw, px0 + (rx + rw) * pw

    lab_font = _font(FONTS_BODY, int(H * 0.036))
    tracking = H * 0.006
    push_t = min(spec.seconds, PUSH_SECONDS)

    # The push-in must never lose part of the document it is citing. Cap the
    # zoom so the whole page still fits the visible window (and, with a label,
    # stays above the label strip), then clamp the crop window to the page.
    strip = int(H * 0.095) if label else 0
    avail_h = H - strip
    z_max = min(1.0 + PUSH_ZOOM, W / pw, avail_h / ph)
    pb = py0 + ph

    def window(z: float) -> tuple[float, float]:
        """Top-left of the crop box: centred so the rect's centre stays put as
        far as the clamp allows; always containing the whole page."""
        left, top = cx - cx / z, cy - cy / z
        lo_x, hi_x = max(px0 + pw - W / z, 0.0), min(float(px0), W - W / z)
        lo_y, hi_y = max(pb - avail_h / z, 0.0), min(float(py0), H - H / z)
        return (min(max(left, lo_x), max(lo_x, hi_x)),
                min(max(top, lo_y), max(lo_y, hi_y)))

    def dim_level(a: float) -> Image.Image:
        return Image.composite(base, Image.blend(base, dimmed, a), keep)

    n_frames = max(1, round(spec.seconds * spec.fps))
    last_key, last_bytes = None, b""
    lit_cache: dict[float, Image.Image] = {}
    for f in range(n_frames):
        t = f / spec.fps
        a = ease_out_cubic((t - DIM_START) / ENTRANCE)
        z = 1.0 + (z_max - 1.0) * ease_out_cubic(t / push_t)
        sweep = ease_out_cubic((t - SWEEP_START) / SWEEP_SECONDS)
        lab_a, lab_dy = entrance(t - SWEEP_START, 0)
        key = (round(a, 4), round(z, 5), round(sweep, 4), round(lab_a, 3))
        if key == last_key:               # hold: nothing changes, reuse the frame
            yield last_bytes
            continue
        lit = lit_cache.get(round(a, 4))
        if lit is None:
            lit = lit_cache[round(a, 4)] = dim_level(a)
        if z == 1.0:
            img = lit.copy()
        else:   # out = anchor + (p - anchor) * z: crop a 1/z box around the anchor and
                # scale it up. resize(box=) takes float edges (smooth sub-pixel push)
                # and is ~3x faster than a bicubic affine transform (measured).
            left, top = window(z)
            img = lit.resize((W, H), Image.BICUBIC,
                             box=(left, top, left + W / z, top + H / z))
        d = ImageDraw.Draw(img)
        wl, wt = window(z)
        if sweep > 0:
            x0 = (ul_x0 - wl) * z
            y = (ul_y - wt) * z
            d.rectangle([x0, y, x0 + (ul_x1 - ul_x0) * z * sweep,
                         y + UNDERLINE_PX - 1], fill=style.lacquer)
        if label and lab_a > 0:
            d.rectangle([0, H - strip, W, H], fill=style.ink)
            lw = _tracked_width(d, label, lab_font, tracking)
            _tracked(d, ((W - lw) / 2, H - strip * 0.72 + lab_dy), label, lab_font,
                     _mix(style.muted, style.ink, lab_a), tracking)
        last_key, last_bytes = key, img.tobytes()
        yield last_bytes


register("doc", validate=_validate_doc, frames=_frames_doc)


# ------------------------------------------------------------ from a beat ---
def beat_spec(beat, root: Path, seconds: float,
              width: int = 1920, height: int = 1080, fps: int = 30) -> GraphicSpec:
    """Build a GraphicSpec from a gfx beat. Raises GraphicError on bad args.

    A `src` path is made absolute against the script's directory (as `img`
    beats are), never the working directory."""
    args = parse_args(beat.lines)
    if args.get("src", "").strip():
        args["src"] = str((Path(root) / args["src"].strip()).resolve())
    return GraphicSpec(beat.component, args, seconds=seconds,
                       width=width, height=height, fps=fps)


# ---------------------------------------------------------------- render ---
def render_graphic(spec: GraphicSpec, out: Path, style: CardStyle | None = None) -> Path:
    """Write a silent MP4 of exactly spec.seconds. Validates first."""
    spec.validate()
    st = style or CardStyle(size=(spec.width, spec.height))
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{spec.width}x{spec.height}",
        "-r", str(spec.fps), "-i", "-",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", str(CRF),
        "-pix_fmt", "yuv420p", "-g", str(spec.fps * 2), "-an", str(out),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    broken = False
    try:
        try:
            for frame in _REGISTRY[spec.component].frames(spec, st):
                try:
                    proc.stdin.write(frame)
                except BrokenPipeError:   # only the write: ffmpeg died early
                    broken = True
                    break
        finally:
            try:   # always send EOF, or ffmpeg waits and stderr.read() hangs
                proc.stdin.close()
            except BrokenPipeError:
                broken = True
        err = proc.stderr.read().decode(errors="replace")
        rc = proc.wait()
    except BaseException:
        proc.kill()
        proc.wait()
        raise
    if rc == 0 and broken:
        raise GraphicError(
            f"ffmpeg closed its input early while rendering {spec.component} "
            f"but exited 0; output would be truncated: {err[-1500:]}"
        )
    if rc != 0:
        raise GraphicError(f"ffmpeg failed rendering {spec.component}: {err[-1500:]}")
    return out
