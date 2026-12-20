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
  * lacquer red is spent sparingly, on the payoff and nothing else: a stat's
    unit is muted, so the ledger's total can be the full payoff; bars,
    timelines and deltas take it only when the script names the point
    (emphasis= / land= / payoff=yes)

Craft rules (docs/varnish-craft.md), as code:
  * anticipation: `arrive()` winds back 12% of the distance over the first third
  * follow-through: `settle()` runs a little past the end and returns
  * light: `_stage()` gives every frame a radial falloff on the subject, a
    vignette and a trace of (static, so holds stay byte-identical) grain
  * sound: `sound_at(spec)` lists the frame-exact time of every contact
  * a long beat's payoff arrives near its end: ledgers, timelines and deltas
    schedule against a fraction of the beat, not a fixed number of seconds
"""

from __future__ import annotations

import math
import subprocess
from functools import lru_cache
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterator

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFont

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
    sounds: Callable[[GraphicSpec], list[float]] | None = None


_REGISTRY: dict[str, _Component] = {}


def register(
    name: str,
    validate: Callable[[GraphicSpec], None],
    frames: Callable[[GraphicSpec, CardStyle], Iterator[bytes]],
    sounds: Callable[[GraphicSpec], list[float]] | None = None,
) -> None:
    """Plug a component in. `frames` yields one RGB24 frame (bytes) per frame.
    `sounds` returns the times (seconds from the start) of its contacts."""
    _REGISTRY[name] = _Component(validate, frames, sounds)


def components() -> list[str]:
    """Every registered component name; the one place scripts are checked against."""
    return sorted(_REGISTRY)


def sound_at(spec: GraphicSpec) -> list[float]:
    """Seconds from the start of the beat at which a hit belongs: the exact
    frame on which each significant arrival makes contact. Sorted, and every
    value is a whole number of frames, so the mix can place a transient on
    the frame and not near it. Validates first; [] for a component with none."""
    spec.validate()
    fn = _REGISTRY[spec.component].sounds
    if fn is None:
        return []
    return sorted(_on_frame(t, spec.fps) for t in fn(spec) if 0 <= t <= spec.seconds)


def _on_frame(t: float, fps: int) -> float:
    return math.ceil(t * fps - 1e-6) / fps


def _first_frame(spec: GraphicSpec, pred: Callable[[float], bool]) -> float:
    """Time of the first frame whose time satisfies pred; the last frame if none.
    Scans the same frame times the renderer draws, so a contact can never fall
    between frames."""
    n = max(1, round(spec.seconds * spec.fps))
    for f in range(n):
        if pred(f / spec.fps):
            return f / spec.fps
    return (n - 1) / spec.fps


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


def ease_in_out_cubic(t: float) -> float:
    t = min(max(t, 0.0), 1.0)
    return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


ANTICIPATION = 0.12      # wind-back, as a share of the distance (craft: 10-15%)
WIND_SHARE = 1 / 3       # of the entrance's time spent winding back
HERO_ENTRANCE = 0.60     # a hero arrival is given longer than an ordinary entrance
HERO_SLIDE = 90          # px a hero travels (a 12% wind-back is then 11 px, visible)
LANDED_PX = 0.5          # within half a pixel of home the body has stopped


def arrive(p: float, windback: float = ANTICIPATION) -> float:
    """Progress along the distance (0 = start, 1 = home) for an arrival with
    anticipation. Over the first third it pulls back *against* the move to
    -windback; then it travels the whole way, easing out. p is time, 0..1."""
    p = min(max(p, 0.0), 1.0)
    if p < WIND_SHARE:
        return -windback * ease_in_out_cubic(p / WIND_SHARE)
    q = (p - WIND_SHARE) / (1 - WIND_SHARE)
    return -windback + (1 + windback) * ease_out_cubic(q)


def hero(t: float, land: float, dist: float = HERO_SLIDE,
         dur: float = HERO_ENTRANCE) -> tuple[float, float]:
    """(opacity, y-offset px) of an element that makes contact at time `land`.
    It is already visible while it winds back, so the wind-back reads."""
    p = (t - (land - dur)) / dur
    return ease_out_cubic(min(p, 1.0) * 1.5), (1 - arrive(p)) * dist


def has_landed(t: float, land: float, dist: float = HERO_SLIDE,
               dur: float = HERO_ENTRANCE) -> bool:
    """True from the first frame at which the body is within half a pixel of home."""
    p = (t - (land - dur)) / dur
    return p > WIND_SHARE and abs((1 - arrive(p)) * dist) < LANDED_PX


def settle(p: float, over: float) -> float:
    """0 -> 1 with follow-through: runs past home by `over` (a share of the
    length), then comes back and rests exactly on 1."""
    p = min(max(p, 0.0), 1.0)
    if p < 0.7:
        return (1 + over) * ease_out_cubic(p / 0.7)
    return 1 + over - over * ease_in_out_cubic((p - 0.7) / 0.3)


def reaches(p_of_t: Callable[[float], float], at: float = 1.0) -> Callable[[float], bool]:
    return lambda t: p_of_t(t) >= at - 1e-9


# ----------------------------------------------------------------- light ---
LIGHT_LIFT = 26          # levels added to ink at the focus: the one bright spot
LIGHT_SIGMA = 0.30       # of frame height: how far the pool of light reaches
VIGNETTE_FLOOR = 0.55    # brightness multiplier in the corners
GRAIN_SIGMA = 1.1        # levels; static, so a hold is still byte-identical


@lru_cache(maxsize=4)
def _grain(W: int, H: int) -> np.ndarray:
    return np.random.default_rng(1888).normal(0.0, GRAIN_SIGMA, (H, W, 1)).astype(np.float32)


@lru_cache(maxsize=48)
def _stage_bytes(W: int, H: int, ink: str, fx: float, fy: float) -> bytes:
    ys = ((np.arange(H, dtype=np.float32) + 0.5) / H)[:, None]
    xs = ((np.arange(W, dtype=np.float32) + 0.5) / W)[None, :]
    aspect = W / H
    d2 = ((xs - fx) * aspect) ** 2 + (ys - fy) ** 2
    glow = np.exp(-d2 / (2 * LIGHT_SIGMA ** 2))
    vd = np.sqrt(((xs - 0.5) * aspect) ** 2 + (ys - 0.5) ** 2) / (0.5 * math.sqrt(aspect ** 2 + 1))
    vig = 1.0 - (1.0 - VIGNETTE_FLOOR) * np.clip(vd, 0, 1) ** 2
    base = np.array([int(ink[i:i + 2], 16) for i in (1, 3, 5)], dtype=np.float32)
    rgb = (base[None, None, :] + LIGHT_LIFT * glow[..., None]) * vig[..., None] + _grain(W, H)
    return np.clip(np.rint(rgb), 0, 255).astype(np.uint8).tobytes()


@lru_cache(maxsize=4)
def _vignette_bytes(W: int, H: int) -> bytes:
    ys = ((np.arange(H, dtype=np.float32) + 0.5) / H)[:, None]
    xs = ((np.arange(W, dtype=np.float32) + 0.5) / W)[None, :]
    aspect = W / H
    vd = np.sqrt(((xs - 0.5) * aspect) ** 2 + (ys - 0.5) ** 2) / (0.5 * math.sqrt(aspect ** 2 + 1))
    vig = 1.0 - (1.0 - VIGNETTE_FLOOR) * np.clip(vd, 0, 1) ** 2
    return np.repeat(np.rint(vig * 255).astype(np.uint8)[..., None], 3, axis=2).tobytes()


def _vignette(W: int, H: int) -> Image.Image:
    """A multiply mask: 255 at the centre, falling to the corner floor."""
    return Image.frombytes("RGB", (W, H), _vignette_bytes(W, H))


def _stage(style: CardStyle, W: int, H: int, focus: tuple[float, float] = (0.5, 0.5)) -> Image.Image:
    """The lit empty frame: a radial falloff centred on `focus` (fractions of
    the frame), a vignette and a trace of grain. Returns a fresh image."""
    return Image.frombytes("RGB", (W, H),
                           _stage_bytes(W, H, style.ink, round(focus[0], 3), round(focus[1], 3)))


def _lit(style: CardStyle, W: int, H: int, a: tuple[float, float],
         b: tuple[float, float] | None = None, m: float = 0.0) -> Image.Image:
    """The stage with its light part-way from focus `a` to focus `b`: the
    brightest point travels to the next subject before the story does."""
    m = round(min(max(m, 0.0), 1.0), 2)
    if b is None or m == 0.0:
        return _stage(style, W, H, a)
    if m == 1.0:
        return _stage(style, W, H, b)
    return Image.blend(_stage(style, W, H, a), _stage(style, W, H, b), m)


def _tracked(draw, xy, text, font, fill, tracking):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking


def _tracked_width(draw, text, font, tracking):
    return sum(draw.textlength(c, font=font) + tracking for c in text) - tracking


class Fade(tuple):
    """An RGB colour that carries an opacity. Drawn through `_Draw`, it is
    composited over whatever is behind it: fading toward the *backdrop*, not
    toward flat ink, which on a lit frame would leave a dark ghost of the text."""
    alpha: float = 1.0


def _mix(fg: str, bg: str, a: float) -> Fade:
    """`fg` at opacity `a`. (`bg` is accepted for the old call shape; the
    backdrop is whatever the frame actually holds.)"""
    f = Fade(int(fg[i:i + 2], 16) for i in (1, 3, 5))
    f.alpha = min(max(a, 0.0), 1.0)
    return f


class _Draw(ImageDraw.ImageDraw):
    """ImageDraw whose text and ellipses honour a Fade's opacity."""

    def __init__(self, im: Image.Image):
        super().__init__(im)
        self._target = im

    def _faded(self, fill, box, paint) -> bool:
        a = getattr(fill, "alpha", 1.0)
        if a >= 0.999:
            return False
        if a > 0.002:
            ix, iy = math.floor(box[0]) - 3, math.floor(box[1]) - 3
            w, h = math.ceil(box[2] - box[0]) + 8, math.ceil(box[3] - box[1]) + 8
            mask = Image.new("L", (w, h), 0)
            paint(ImageDraw.Draw(mask), ix, iy)
            self._target.paste(tuple(fill), (ix, iy), mask.point(lambda v: round(v * a)))
        return True

    def text(self, xy, text, fill=None, font=None, **kw):
        x, y = xy
        l, t, r, b = font.getbbox(text)
        if self._faded(fill, (x + l, y + t, x + r, y + b),
                       lambda m, ix, iy: m.text((x - ix, y - iy), text, font=font, fill=255)):
            return
        super().text(xy, text, fill=fill, font=font, **kw)

    def ellipse(self, xy, fill=None, **kw):
        x0, y0, x1, y1 = xy
        if self._faded(fill, (x0, y0, x1, y1),
                       lambda m, ix, iy: m.ellipse([x0 - ix, y0 - iy, x1 - ix, y1 - iy], fill=255)):
            return
        super().ellipse(xy, fill=fill, **kw)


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


def _stat_layout(spec: GraphicSpec):
    raw = spec.args["value"].strip()
    target = _number(raw)
    decimals = len(raw.split(".", 1)[1]) if "." in raw else 0
    commas = "," in raw
    unit = spec.args.get("unit", "").strip()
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
    return target, decimals, commas, unit, final, big, mid, fw, uw, gap, size


STAT_LAND = HERO_ENTRANCE    # the hero figure makes contact here


def _stat_text(spec: GraphicSpec, t: float) -> str:
    raw = spec.args["value"].strip()
    decimals = len(raw.split(".", 1)[1]) if "." in raw else 0
    return _format(_number(raw) * ease_out_cubic(t / COUNT_SECONDS), decimals, "," in raw)


def _sounds_stat(spec: GraphicSpec) -> list[float]:
    """The tick lands on the first frame that shows the final figure, once the
    figure itself has stopped moving."""
    final = _stat_text(spec, COUNT_SECONDS)
    return [_first_frame(spec, lambda t: _stat_text(spec, t) == final
                         and has_landed(t, STAT_LAND))]


def _frames_stat(spec: GraphicSpec, style: CardStyle) -> Iterator[bytes]:
    (target, decimals, commas, unit, final, big, mid, fw, uw, gap, size) = _stat_layout(spec)
    label = spec.args.get("label", "").strip().upper()
    W, H = spec.width, spec.height
    lab_font = _font(FONTS_BODY, int(H * 0.058))
    tracking = H * 0.012
    total_w = fw + gap + uw
    x0 = (W - total_w) / 2
    fig_y = H * 0.50 - size * 0.62
    unit_y = fig_y + size * 0.14
    lab_y = H * 0.50 + size * 0.46
    bg = _stage(style, W, H, (0.5, 0.47))

    n_frames = max(1, round(spec.seconds * spec.fps))
    last_key, last_bytes = None, b""
    for f in range(n_frames):
        t = f / spec.fps
        shown = target * ease_out_cubic(t / COUNT_SECONDS)
        text = _format(shown, decimals, commas)
        fig = hero(t, STAT_LAND)
        ops = [fig, entrance(t, 1), entrance(t, 2)]
        key = (text, tuple(round(a, 3) for a, _ in ops), tuple(round(d, 1) for _, d in ops))
        if key != last_key:   # during the hold nothing changes: reuse the frame
            img = bg.copy()
            d = _Draw(img)
            a, dy = ops[0]
            d.text((x0, fig_y + dy), text, font=big, fill=_mix(style.text, style.ink, a))
            if unit:
                a, dy = ops[1]
                d.text((x0 + fw + gap, unit_y + dy), unit, font=mid,
                       fill=_mix(style.muted, style.ink, a))
            if label:
                a, dy = ops[2]
                lw = _tracked_width(d, label, lab_font, tracking)
                _tracked(d, ((W - lw) / 2, lab_y + dy), label, lab_font,
                         _mix(style.muted, style.ink, a), tracking)
            last_key, last_bytes = key, img.tobytes()
        yield last_bytes


register("stat", validate=_validate_stat, frames=_frames_stat, sounds=_sounds_stat)


# ---------------------------------------------------------------- ledger ---
LEDGER_TOLERANCE = 0.01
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


LEDGER_MIN_SECONDS = 2.5   # craft: a ledger assembling takes at least 2 s, plus its caption
ROWS_DONE = 0.55           # the rows occupy the first 55% of the beat
RULE_AT = 0.55             # the rule draws from here ...
RULE_DONE = 0.65           # ... to here
TOTAL_LANDS = 0.80         # the total makes contact at 80% of the beat
RULE_OVER = 0.03           # the rule runs 3% past its end, then settles


def _slot(t: float, start: float, dur: float = ENTRANCE, dist: float = SLIDE_PX):
    """(opacity, y-offset) of an ordinary entrance that begins at `start`."""
    p = ease_out_cubic((t - start) / dur)
    return p, (1 - p) * dist


def _ledger_times(spec: GraphicSpec, n: int) -> dict:
    """Every moment in a ledger, as a fraction of the beat. The narration of a
    ledger runs the whole beat, so the payoff must not be on screen until the
    narrator reaches it."""
    D = spec.seconds
    gap = (ROWS_DONE * D - ENTRANCE) / (n - 1) if n > 1 else 0.0
    return {
        "row_gap": gap,
        "rule_start": RULE_AT * D,
        "rule_dur": max(0.25, (RULE_DONE - RULE_AT) * D),
        "land": TOTAL_LANDS * D,
        "cap_start": TOTAL_LANDS * D + STAGGER,
    }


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
    if spec.seconds < LEDGER_MIN_SECONDS:
        raise GraphicError(
            f"ledger: needs at least {LEDGER_MIN_SECONDS} s to assemble and land its total, "
            f"got {spec.seconds}")
    if len(rows) > 1 and _ledger_times(spec, len(rows))["row_gap"] < STAGGER:
        need = (ENTRANCE + STAGGER * (len(rows) - 1)) / ROWS_DONE
        raise GraphicError(
            f"ledger: {len(rows)} rows need at least {need:.1f} s so each row can start "
            f"{int(STAGGER * 1000)} ms after the last, got {spec.seconds}")


def _signed(n: float, decimals: int, unit: str) -> str:
    body = _format(abs(n), decimals, True)
    return f"{MINUS if n < 0 else ''}{unit}{body}"


def _decimals(raw: str) -> int:
    return len(raw.split(".", 1)[1]) if "." in raw else 0


def _ledger_geometry(spec: GraphicSpec, n: int, caption: str):
    W, H = spec.width, spec.height
    row_h = min(H * 0.115, (H * 0.60) / (n + 1.6))
    top = H * 0.5 - (row_h * (n + 1.6) + (H * 0.07 if caption else 0)) / 2
    rule_y = top + row_h * n + row_h * 0.15
    total_y = rule_y + row_h * 0.35
    return row_h, top, rule_y, total_y


def _sounds_ledger(spec: GraphicSpec) -> list[float]:
    n = len(_parse_rows(spec.args["rows"]))
    tm = _ledger_times(spec, n)
    rule = _first_frame(spec, lambda t: settle((t - tm["rule_start"]) / tm["rule_dur"], RULE_OVER) >= 1.0)
    total = _first_frame(spec, lambda t: has_landed(t, tm["land"]))
    return [rule, total]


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
    row_h, top, rule_y, total_y = _ledger_geometry(spec, n, caption)
    fsize = int(row_h * 0.52)
    font = _font(FONTS_BODY, fsize)
    tfont = _font(FONTS, int(fsize * 1.45))
    cap_font = _font(FONTS_BODY, int(H * 0.038))
    tracking = H * 0.006
    left, right = W * 0.22, W * 0.78
    cap_y = total_y + row_h * 1.45

    tm = _ledger_times(spec, n)
    total_text = _signed(total, dec, unit)
    row_text = [_signed(v, dec, unit) for _, v in rows]

    # The light starts on the rows and is on the total before the total moves.
    focus_rows = (0.5, (top + row_h * n / 2) / H)
    focus_total = (0.5, (total_y + row_h * 0.45) / H)
    light_from = tm["land"] - HERO_ENTRANCE - 0.9
    light_len = 0.65

    n_frames = max(1, round(spec.seconds * spec.fps))
    last_key, last_bytes = None, b""
    for f in range(n_frames):
        t = f / spec.fps
        ops = [_slot(t, i * tm["row_gap"]) for i in range(n)]
        rule_p = settle((t - tm["rule_start"]) / tm["rule_dur"], RULE_OVER)
        tot = hero(t, tm["land"])
        cap = _slot(t, tm["cap_start"])
        lm = round(ease_in_out_cubic((t - light_from) / light_len), 2)
        key = (tuple((round(a, 3), round(d, 1)) for a, d in ops), round(rule_p, 3),
               round(tot[0], 3), round(tot[1], 1), round(cap[0], 3), round(cap[1], 1), lm)
        if key != last_key:     # during the hold nothing changes: reuse the frame
            img = _lit(style, W, H, focus_rows, focus_total, lm)
            d = _Draw(img)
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


register("ledger", validate=_validate_ledger, frames=_frames_ledger, sounds=_sounds_ledger)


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


def _emphasis_index(spec: GraphicSpec, series) -> int | None:
    """Which bar is the point. None unless the script names one: lacquer is the
    payoff, and the tallest bar is not automatically the point."""
    raw = spec.args.get("emphasis", "").strip()
    if not raw:
        return None
    for i, (label, _, _) in enumerate(series):
        if label.strip().lower() == raw.lower():
            return i
    raise GraphicError(
        f"bars: emphasis {raw!r} is not one of the series labels {[l for l, _, _ in series]}")


def _validate_bars(spec: GraphicSpec) -> None:
    series = _parse_series(spec.args.get("series", ""))
    if len(series) < 2:
        raise GraphicError("bars: series needs at least two entries (LABEL=NUMBER;LABEL=NUMBER)")
    if len(series) > MAX_BARS:
        raise GraphicError(f"bars: at most five series, got {len(series)}")
    if max(v for _, _, v in series) <= 0:
        raise GraphicError("bars: every value is zero; nothing to scale against")
    _emphasis_index(spec, series)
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


def _bar_heights(series, max_h: float) -> list[float]:
    peak = max(v for _, _, v in series)
    return [max_h * (v / peak) for _, _, v in series]


def _sounds_bars(spec: GraphicSpec) -> list[float]:
    """One hit, on the bar that matters: the emphasised bar if the script names
    one, otherwise the last to land. A hit per bar rattles (craft: three to ten
    sounds per eight seconds; pile-ups are noise). Each is the first frame the
    top is within half a pixel of its height."""
    series = _parse_series(spec.args["series"])
    hs = _bar_heights(series, spec.height * 0.44)
    tops = [_first_frame(spec, lambda t, i=i, h=h: has_landed(
        t, i * STAGGER + BAR_GROW, dist=h, dur=BAR_GROW)) for i, h in enumerate(hs)]
    pick = _emphasis_index(spec, series)
    return [tops[pick] if pick is not None else max(tops)]


def _frames_bars(spec: GraphicSpec, style: CardStyle) -> Iterator[bytes]:
    series = _parse_series(spec.args["series"])
    n = len(series)
    unit = spec.args.get("unit", "").strip()
    caption = spec.args.get("label", "").strip().upper()
    W, H = spec.width, spec.height
    dec = max(_decimals(raw) for _, raw, _ in series)
    commas = any("," in raw for _, raw, _ in series)
    texts = [(_format(v, dec, commas) + (f" {unit}" if unit else "")) for _, _, v in series]

    slot = (W * 0.64) / n
    bar_w = min(slot * 0.58, W * 0.14)
    left = W * 0.18
    base_y = H * 0.70
    max_h = H * 0.44
    heights = _bar_heights(series, max_h)
    val_font = _font(FONTS, int(H * 0.055))
    lab_font = _font(FONTS_BODY, int(H * 0.042))
    cap_font = _font(FONTS_BODY, int(H * 0.038))
    tracking = H * 0.006
    cap_y = base_y + H * 0.12
    point = _emphasis_index(spec, series)     # None: every bar muted
    bg = _stage(style, W, H, (0.5, 0.55))

    n_frames = max(1, round(spec.seconds * spec.fps))
    last_key, last_bytes = None, b""
    for f in range(n_frames):
        t = f / spec.fps
        prog = [arrive((t - i * STAGGER) / BAR_GROW) for i in range(n)]   # <0: wound back
        cap = entrance(t, n)
        key = (tuple(round(g, 4) for g in prog), round(cap[0], 3), round(cap[1], 1))
        if key != last_key:     # during the hold nothing changes: reuse the frame
            img = bg.copy()
            d = _Draw(img)
            d.rectangle([left, base_y, left + W * 0.64, base_y + 1], fill=style.muted)
            for i, ((label, _, v), txt) in enumerate(zip(series, texts)):
                cx = left + slot * (i + 0.5)
                h = heights[i] * prog[i]
                color = style.lacquer if i == point else style.muted
                if h >= 1:
                    d.rectangle([cx - bar_w / 2, base_y - h, cx + bar_w / 2, base_y], fill=color)
                elif h <= -1:   # anticipation: the bar's top sinks under the baseline first
                    d.rectangle([cx - bar_w / 2, base_y + 2, cx + bar_w / 2, base_y + 1 - h],
                                fill=color)
                a = ease_out_cubic((t - i * STAGGER) / BAR_GROW)
                if a > 0:   # the value rides the bar's top and fades with its growth
                    top = max(h, 0.0)
                    vw = d.textlength(txt, font=val_font)
                    d.text((cx - vw / 2, base_y - top - H * 0.095), txt, font=val_font,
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


register("bars", validate=_validate_bars, frames=_frames_bars, sounds=_sounds_bars)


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
    bg = _stage(style, W, H, (0.5, (text_y + block_h / 2) / H))

    n_frames = max(1, round(spec.seconds * spec.fps))
    last_key, last_bytes = None, b""
    for f in range(n_frames):
        t = f / spec.fps
        mk, body, src = entrance(t, 0), entrance(t, 1), entrance(t, 2)
        key = tuple((round(a, 3), round(d, 1)) for a, d in (mk, body, src))
        if key != last_key:     # during the hold nothing changes: reuse the frame
            img = bg.copy()
            d = _Draw(img)
            a, dy = mk
            if a > 0:               # the mark is muted: lacquer is the payoff, not punctuation
                mw = d.textlength("\u201c", font=mark_font)
                d.text(((W - mw) / 2, mark_y + dy), "\u201c", font=mark_font,
                       fill=_mix(style.muted, style.ink, a))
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


def _sounds_quote(spec: GraphicSpec) -> list[float]:
    return [_first_frame(spec, lambda t: entrance(t, 1)[0] >= 0.999)]


register("quote", validate=_validate_quote, frames=_frames_quote, sounds=_sounds_quote)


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
UNDERLINE_OVER_PX = 16   # follow-through: the underline runs this far past, then returns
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
    backdrop = _stage(style, W, H, (0.5, 0.47))
    base = backdrop.copy()
    sheet = Image.new("RGB", (W, H), (0, 0, 0))
    sheet.paste(page.resize((pw, ph), Image.LANCZOS), (px0, py0))
    sheet = ImageChops.multiply(sheet, _vignette(W, H))      # the page is lit like everything else
    box = (max(px0, 0), max(py0, 0), min(px0 + pw, W), min(py0 + ph, H))
    base.paste(sheet.crop(box), box[:2])
    dimmed = base.point(lambda v: round(v * DIM_TO))

    # rect in canvas pixels, padded, as a mask: 255 inside
    L, T = px0 + rx * pw - PAD_PX, py0 + ry * ph - PAD_PX
    R, B = px0 + (rx + rw) * pw + PAD_PX, py0 + (ry + rh) * ph + PAD_PX
    keep = Image.new("L", (W, H), 0)
    ImageDraw.Draw(keep).rectangle([L, T, R, B], fill=255)
    cx, cy = (L + R) / 2, (T + B) / 2          # zoom anchor: the rect's centre
    ul_y = B + 2                                # underline sits just below the rect
    ul_x0, ul_x1 = px0 + rx * pw, px0 + (rx + rw) * pw
    ul_over = UNDERLINE_OVER_PX / (ul_x1 - ul_x0)    # follow-through, as a share of its length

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
        sweep = settle((t - SWEEP_START) / SWEEP_SECONDS, ul_over)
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
        d = _Draw(img)
        wl, wt = window(z)
        if sweep > 0:
            x0 = (ul_x0 - wl) * z
            y = (ul_y - wt) * z
            d.rectangle([x0, y, x0 + (ul_x1 - ul_x0) * z * sweep,
                         y + UNDERLINE_PX - 1], fill=style.lacquer)
        if label and lab_a > 0:
            img.paste(backdrop.crop((0, H - strip, W, H)), (0, H - strip))
            lw = _tracked_width(d, label, lab_font, tracking)
            _tracked(d, ((W - lw) / 2, H - strip * 0.72 + lab_dy), label, lab_font,
                     _mix(style.muted, style.ink, lab_a), tracking)
        last_key, last_bytes = key, img.tobytes()
        yield last_bytes


def _sounds_doc(spec: GraphicSpec) -> list[float]:
    """The underline's arrival: the first frame it reaches the end of the line."""
    rx, ry, rw, rh = parse_highlight(spec.args["highlight"])
    with Image.open(spec.args["src"]) as im:
        iw, ih = im.size
    scale = min(spec.width * PAGE_BOX[0] / iw, spec.height * PAGE_BOX[1] / ih)
    over = UNDERLINE_OVER_PX / (rw * iw * scale)
    return [_first_frame(spec, lambda t: settle((t - SWEEP_START) / SWEEP_SECONDS, over) >= 1.0)]


register("doc", validate=_validate_doc, frames=_frames_doc, sounds=_sounds_doc)


# ------------------------------------------------------------- statement ---
# A full-frame typographic line, for the scene-setting prose a film that has no
# photographs still has to say. Set large; one entrance per line, 80 ms apart.
STATEMENT_WIDTH = 0.78       # share of the frame width a line may take
STATEMENT_MAX_SIZE = 0.17    # of frame height
STATEMENT_MIN_SIZE = 0.06    # smaller than this is not "set large": refuse
STATEMENT_MAX_LINES = 3
STATEMENT_MAX_BLOCK = 0.60   # of frame height
SUB_SIZE = 0.045


def _fit_statement(text: str, W: int, H: int):
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    words = text.split()
    size = int(H * STATEMENT_MAX_SIZE)
    while size >= int(H * STATEMENT_MIN_SIZE):
        font = _font(FONTS, size)
        if max(probe.textlength(w, font=font) for w in words) <= W * STATEMENT_WIDTH:
            memo: dict = {}
            for n in range(1, min(STATEMENT_MAX_LINES, len(words)) + 1):
                lines = _balanced(probe, words, font, W * STATEMENT_WIDTH, n, memo)
                if lines is not None:
                    if len(lines) * size * 1.15 <= H * STATEMENT_MAX_BLOCK:
                        return font, size, lines
                    break
        size -= 4
    return None


def _validate_statement(spec: GraphicSpec) -> None:
    text = " ".join(spec.args.get("text", "").split())
    if not text:
        raise GraphicError("statement: text is required")
    if _fit_statement(text, spec.width, spec.height) is None:
        raise GraphicError(
            f"statement: text is too long to set large ({len(text)} characters); "
            f"shorten it or split it across two statements")
    sub = " ".join(spec.args.get("sub", "").split())
    if sub:
        probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
        w = probe.textlength(sub, font=_font(FONTS_BODY, int(spec.height * SUB_SIZE)))
        if w > spec.width * STATEMENT_WIDTH:
            raise GraphicError(
                f"statement: sub is {w:.0f}px wide but the frame allows "
                f"{spec.width * STATEMENT_WIDTH:.0f}px; shorten it")


def _sounds_statement(spec: GraphicSpec) -> list[float]:
    text = " ".join(spec.args["text"].split())
    n = len(_fit_statement(text, spec.width, spec.height)[2])
    return [_first_frame(spec, lambda t: entrance(t, n - 1)[1] < LANDED_PX)]


def _frames_statement(spec: GraphicSpec, style: CardStyle) -> Iterator[bytes]:
    text = " ".join(spec.args["text"].split())
    sub = " ".join(spec.args.get("sub", "").split())
    W, H = spec.width, spec.height
    font, size, lines = _fit_statement(text, W, H)
    line_h = size * 1.15
    sub_font = _font(FONTS_BODY, int(H * SUB_SIZE))
    gap = H * 0.05
    block = len(lines) * line_h + (gap + H * SUB_SIZE if sub else 0)
    y0 = (H - block) / 2
    bg = _stage(style, W, H, (0.5, (y0 + len(lines) * line_h / 2) / H))

    n_frames = max(1, round(spec.seconds * spec.fps))
    last_key, last_bytes = None, b""
    for f in range(n_frames):
        t = f / spec.fps
        ops = [entrance(t, i) for i in range(len(lines) + 1)]
        key = tuple((round(a, 3), round(d, 1)) for a, d in ops)
        if key != last_key:     # during the hold nothing changes: reuse the frame
            img = bg.copy()
            d = _Draw(img)
            for i, line in enumerate(lines):
                a, dy = ops[i]
                if a > 0:
                    lw = d.textlength(line, font=font)
                    d.text(((W - lw) / 2, y0 + i * line_h + dy), line, font=font,
                           fill=_mix(style.text, style.ink, a))
            a, dy = ops[len(lines)]
            if sub and a > 0:
                sw = d.textlength(sub, font=sub_font)
                d.text(((W - sw) / 2, y0 + len(lines) * line_h + gap + dy), sub, font=sub_font,
                       fill=_mix(style.muted, style.ink, a))
            last_key, last_bytes = key, img.tobytes()
        yield last_bytes


register("statement", validate=_validate_statement, frames=_frames_statement,
         sounds=_sounds_statement)


# -------------------------------------------------------------- timeline ---
# Dates marching across one axis, one of them the point. The landing date is
# the only thing on the screen that takes lacquer, and it arrives at 80% of the
# beat like every other payoff.
TIMELINE_MIN_SECONDS = 4.0
TIMELINE_MAX_DATES = 6
TL_LABEL_SIZE = 0.026   # of frame height
TL_TRACKING = 0.0035
TL_FIRST = 0.15          # the first date lands here, as a share of the beat
TL_LAST = 0.80           # the last lands here


def _parse_dates(raw: str) -> list[tuple[int, str]]:
    parts = [p for p in raw.split(";") if p.strip()]
    if not parts:
        raise GraphicError("timeline: dates is required (YEAR=LABEL;YEAR=LABEL;...)")
    out: list[tuple[int, str]] = []
    for part in parts:
        year, sep, label = part.partition("=")
        if not sep or not year.strip() or not label.strip():
            raise GraphicError(f"timeline: bad entry {part.strip()!r}; expected YEAR=LABEL")
        try:
            y = int(year.strip())
        except ValueError:
            raise GraphicError(f"timeline: {year.strip()!r} is not a year") from None
        if out and y <= out[-1][0]:
            raise GraphicError(
                f"timeline: dates must run in order, but {y} follows {out[-1][0]}")
        out.append((y, label.strip()))
    return out


def _validate_timeline(spec: GraphicSpec) -> None:
    dates = _parse_dates(spec.args.get("dates", ""))
    if len(dates) < 2:
        raise GraphicError("timeline: dates needs at least two entries (YEAR=LABEL;YEAR=LABEL)")
    if len(dates) > TIMELINE_MAX_DATES:
        raise GraphicError(f"timeline: at most six dates, got {len(dates)}")
    land = spec.args.get("land", "").strip()
    if land and land not in [str(y) for y, _ in dates]:
        raise GraphicError(
            f"timeline: land {land!r} is not one of the years {[y for y, _ in dates]}")
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    lab = _font(FONTS_BODY, int(spec.height * TL_LABEL_SIZE))
    slot = spec.width * 0.64 / len(dates)
    for _, label in dates:
        w = _tracked_width(probe, label.upper(), lab, spec.height * TL_TRACKING)
        if w > slot * 0.90:      # tracked caps need air between neighbours, not just no overlap
            raise GraphicError(
                f"timeline: label {label!r} is {w:.0f}px wide but each date has {slot:.0f}px; "
                f"it would print over its neighbour. Shorten it, or use fewer dates")
    if spec.seconds < TIMELINE_MIN_SECONDS:
        raise GraphicError(
            f"timeline: needs at least {TIMELINE_MIN_SECONDS} s for the dates to march, "
            f"got {spec.seconds}")


def _tl_lands(spec: GraphicSpec, n: int) -> list[float]:
    D = spec.seconds
    return [D * (TL_FIRST + (TL_LAST - TL_FIRST) * k / (n - 1)) for k in range(n)]


def _tl_point(spec: GraphicSpec, dates) -> int | None:
    land = spec.args.get("land", "").strip()
    for i, (y, _) in enumerate(dates):
        if land and str(y) == land:
            return i
    return None


def _sounds_timeline(spec: GraphicSpec) -> list[float]:
    dates = _parse_dates(spec.args["dates"])
    lands = _tl_lands(spec, len(dates))
    point = _tl_point(spec, dates)
    out = []
    for k, L in enumerate(lands):
        if k == point:
            out.append(_first_frame(spec, lambda t, L=L: has_landed(t, L)))
        else:
            out.append(_first_frame(spec, lambda t, L=L: _slot(t, L - ENTRANCE)[1] < LANDED_PX))
    return out


def _frames_timeline(spec: GraphicSpec, style: CardStyle) -> Iterator[bytes]:
    dates = _parse_dates(spec.args["dates"])
    n = len(dates)
    point = _tl_point(spec, dates)
    W, H = spec.width, spec.height
    lands = _tl_lands(spec, n)
    slot = W * 0.64 / n
    xs = [W * 0.18 + slot * (i + 0.5) for i in range(n)]
    axis_y = H * 0.56
    year_font = _font(FONTS, int(H * 0.13))
    lab_font = _font(FONTS_BODY, int(H * TL_LABEL_SIZE))
    tracking = H * TL_TRACKING
    start_x, end_x = xs[0], xs[-1]
    line_t0 = lands[0] - ENTRANCE
    line_t1 = lands[-1]
    focus_a, focus_b = (xs[0] / W, 0.5), (xs[point if point is not None else -1] / W, 0.5)
    pl = lands[point] if point is not None else lands[-1]
    light_from = pl - HERO_ENTRANCE - 0.9

    n_frames = max(1, round(spec.seconds * spec.fps))
    last_key, last_bytes = None, b""
    for f in range(n_frames):
        t = f / spec.fps
        line_p = ease_out_cubic((t - line_t0) / (line_t1 - line_t0))
        ops = []
        for k, L in enumerate(lands):
            yr = hero(t, L) if k == point else _slot(t, L - ENTRANCE)
            ops.append((yr, _slot(t, L - ENTRANCE + STAGGER)))
        lm = round(ease_in_out_cubic((t - light_from) / 0.65), 2)
        key = (round(line_p, 4), lm,
               tuple((round(y[0], 3), round(y[1], 1), round(l[0], 3), round(l[1], 1)) for y, l in ops))
        if key != last_key:     # during the hold nothing changes: reuse the frame
            img = _lit(style, W, H, focus_a, focus_b, lm)
            d = _Draw(img)
            if line_p > 0:
                d.rectangle([start_x, axis_y, start_x + (end_x - start_x) * line_p, axis_y + 2],
                            fill=style.muted)
            for k, ((year, label), x) in enumerate(zip(dates, xs)):
                (ya, ydy), (la, ldy) = ops[k]
                is_point = k == point
                if ya > 0:
                    r = 13 if is_point else 8
                    cy = axis_y + 1 + (ydy if is_point else 0) * 0
                    d.ellipse([x - r, cy - r, x + r, cy + r],
                              fill=_mix(style.lacquer if is_point else style.text, style.ink, ya))
                    txt = str(year)
                    yw = d.textlength(txt, font=year_font)
                    d.text((x - yw / 2, axis_y - H * 0.04 - H * 0.13 * 1.1 + ydy), txt, font=year_font,
                           fill=_mix(style.lacquer if is_point else style.text, style.ink, ya))
                if la > 0:
                    lab = label.upper()
                    lw = _tracked_width(d, lab, lab_font, tracking)
                    _tracked(d, (x - lw / 2, axis_y + H * 0.05 + ldy), lab, lab_font,
                             _mix(style.muted, style.ink, la), tracking)
            last_key, last_bytes = key, img.tobytes()
        yield last_bytes


register("timeline", validate=_validate_timeline, frames=_frames_timeline,
         sounds=_sounds_timeline)


# ----------------------------------------------------------------- delta ---
# Two figures and the change between them. The figure it ends on arrives last,
# at 80% of the beat; it takes lacquer only if the script says it is the payoff.
DELTA_MIN_SECONDS = 3.0
PCT_TOLERANCE = 1.0      # percentage points: reported figures are rounded
DELTA_FROM_AT = 0.25     # the first figure lands here, as a share of the beat
ARROW_AT = 0.45          # the change draws from here ...
ARROW_OVER = 0.04        # ... running 4% past, then settling
PCT_AT = 0.66            # the percentage lands here
TO_AT = 0.80             # the closing figure lands here


def _delta_number(args: dict[str, str], key: str) -> tuple[str, float]:
    raw = args.get(key, "").strip()
    if not raw:
        raise GraphicError(f"delta: {key} is required (a number)")
    try:
        n = _number(raw)
    except ValueError:
        raise GraphicError(f"delta: {key} must be a number, got {raw!r}") from None
    if n != n or n in (float("inf"), float("-inf")):
        raise GraphicError(f"delta: {key} must be a finite number, got {raw!r}")
    return raw, n


def _validate_delta(spec: GraphicSpec) -> None:
    a = spec.args
    fraw, f = _delta_number(a, "from")
    traw, t = _delta_number(a, "to")
    praw = a.get("pct", "").strip()
    if praw:
        try:
            p = _number(praw)
        except ValueError:
            raise GraphicError(f"delta: pct must be a number, got {praw!r}") from None
        if p != p or p in (float("inf"), float("-inf")):
            raise GraphicError(f"delta: pct must be a finite number, got {praw!r}")
        if f == 0:
            raise GraphicError("delta: pct is undefined when from is 0")
        actual = (t - f) / abs(f) * 100
        if abs(actual - p) > PCT_TOLERANCE:
            raise GraphicError(
                f"delta: pct says {praw} but {fraw} to {traw} is {actual:.1f}%; "
                f"refusing a change that does not match its figures")
    payoff = a.get("payoff", "").strip().lower()
    if payoff not in ("", "yes", "no"):
        raise GraphicError(f"delta: payoff must be yes or no, got {a.get('payoff', '').strip()!r}")
    if spec.seconds < DELTA_MIN_SECONDS:
        raise GraphicError(
            f"delta: needs at least {DELTA_MIN_SECONDS} s for both figures and the change, "
            f"got {spec.seconds}")


def _arrow_dur(spec: GraphicSpec) -> float:
    return max(0.3, 0.12 * spec.seconds)


def _sounds_delta(spec: GraphicSpec) -> list[float]:
    D, dur = spec.seconds, _arrow_dur(spec)
    arrow = _first_frame(spec, lambda t: settle((t - ARROW_AT * D) / dur, ARROW_OVER) >= 1.0)
    to = _first_frame(spec, lambda t: has_landed(t, TO_AT * D))
    return [arrow, to]


def _frames_delta(spec: GraphicSpec, style: CardStyle) -> Iterator[bytes]:
    a = spec.args
    fraw, f = _delta_number(a, "from")
    traw, t_ = _delta_number(a, "to")
    dec = max(_decimals(fraw), _decimals(traw))
    unit = a.get("unit", "").strip()
    label = a.get("label", "").strip().upper()
    praw = a.get("pct", "").strip()
    payoff = a.get("payoff", "").strip().lower() == "yes"
    W, H = spec.width, spec.height
    D, dur = spec.seconds, _arrow_dur(spec)
    ftxt, ttxt = _signed(f, dec, ""), _signed(t_, dec, "")

    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    size = int(H * 0.21)
    while True:
        big, mid = _font(FONTS, size), _font(FONTS, size // 2)
        gap = size * 0.06 if unit else 0
        widths = [probe.textlength(x, font=big) + gap
                  + (probe.textlength(unit, font=mid) if unit else 0) for x in (ftxt, ttxt)]
        if max(widths) <= W * 0.31 or size <= 40:
            break
        size -= 8
    cx_from, cx_to = W * 0.24, W * 0.76
    fig_y = H * 0.5 - size * 0.62
    unit_y = fig_y + size * 0.14
    lab_y = H * 0.5 + size * 0.46
    arrow_y = H * 0.5
    ax0, ax1 = W * 0.43, W * 0.57
    pct_font = _font(FONTS, int(H * 0.06))
    lab_font = _font(FONTS_BODY, int(H * 0.04))
    tracking = H * 0.006
    if praw:
        pv = _number(praw)
        sign = "+" if pv > 0 else (MINUS if pv < 0 else "")
        ptxt = f"{sign}{_format(abs(pv), _decimals(praw), False)}%"
    else:
        ptxt = ""
    light_from = TO_AT * D - HERO_ENTRANCE - 0.9

    def figure(d, txt, cx, w, dy, fill, ufill, alpha):
        x = cx - w / 2
        d.text((x, fig_y + dy), txt, font=big, fill=fill)
        if unit:
            d.text((x + d.textlength(txt, font=big) + gap, unit_y + dy), unit, font=mid, fill=ufill)

    n_frames = max(1, round(spec.seconds * spec.fps))
    last_key, last_bytes = None, b""
    for fr in range(n_frames):
        t = fr / spec.fps
        fa, fdy = _slot(t, DELTA_FROM_AT * D - ENTRANCE)
        arrow_p = settle((t - ARROW_AT * D) / dur, ARROW_OVER)
        pa, pdy = _slot(t, PCT_AT * D - ENTRANCE)
        ta, tdy = hero(t, TO_AT * D)
        la, ldy = _slot(t, TO_AT * D + STAGGER)
        lm = round(ease_in_out_cubic((t - light_from) / 0.65), 2)
        key = (round(fa, 3), round(fdy, 1), round(arrow_p, 4), round(pa, 3), round(pdy, 1),
               round(ta, 3), round(tdy, 1), round(la, 3), round(ldy, 1), lm)
        if key != last_key:     # during the hold nothing changes: reuse the frame
            img = _lit(style, W, H, (0.24, 0.5), (0.76, 0.5), lm)
            d = _Draw(img)
            if fa > 0:
                w = d.textlength(ftxt, font=big) + gap + (d.textlength(unit, font=mid) if unit else 0)
                figure(d, ftxt, cx_from, w, fdy, _mix(style.muted, style.ink, fa),
                       _mix(style.muted, style.ink, fa), fa)
            if arrow_p > 0:
                x1 = ax0 + (ax1 - ax0) * arrow_p
                d.rectangle([ax0, arrow_y - 2, x1, arrow_y + 2], fill=style.muted)
                if arrow_p >= 0.12:
                    d.polygon([(x1 + 18, arrow_y), (x1 - 8, arrow_y - 16), (x1 - 8, arrow_y + 16)],
                              fill=style.muted)
            if ptxt and pa > 0:
                pw = d.textlength(ptxt, font=pct_font)
                d.text(((ax0 + ax1) / 2 - pw / 2, arrow_y - H * 0.11 + pdy), ptxt, font=pct_font,
                       fill=_mix(style.text, style.ink, pa))
            if ta > 0:
                w = d.textlength(ttxt, font=big) + gap + (d.textlength(unit, font=mid) if unit else 0)
                figure(d, ttxt, cx_to, w, tdy,
                       _mix(style.lacquer if payoff else style.text, style.ink, ta),
                       _mix(style.muted, style.ink, ta), ta)
            if label and la > 0:
                lw = _tracked_width(d, label, lab_font, tracking)
                _tracked(d, ((W - lw) / 2, lab_y + ldy), label, lab_font,
                         _mix(style.muted, style.ink, la), tracking)
            last_key, last_bytes = key, img.tobytes()
        yield last_bytes


register("delta", validate=_validate_delta, frames=_frames_delta, sounds=_sounds_delta)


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


# ------------------------------------------------------------- scene ---------
# The component that answers the slideshow finding.
#
# bang-motion (MIT) states the failure plainly: "One image and one sentence per
# scene, changing each scene, is still a slideshow even if the camera moves."
# Its remedy is three things at once - a world that persists, three to five
# elements that enter across the beat rather than at its start, and a camera
# that moves through that world. Every other component here does one of those
# at best. `scene` does all three in one beat.
#
#   [gfx: scene | src=images/canyon.jpg | move=arc
#               | e1=0.08 FIGURE $150,000
#               | e2=0.38 LINE Valued in New York
#               | e3=0.70 NOTE Nobody asked where it came from]
#
# Each element is "<fraction of the beat> <KIND> <text>". Fractions must rise,
# so the scene builds. FIGURE is the display face, LINE a sentence, NOTE a
# small muted aside, RULE a drawn line with no text.

SCENE_KINDS = ("FIGURE", "LINE", "NOTE", "RULE")
SCENE_MOVES = ("push", "arc", "dolly", "still")
SCENE_MIN_ELEMENTS = 2
SCENE_MAX_ELEMENTS = 5
SCENE_LAST_AT = 0.90          # nothing may arrive in the final tenth
SCENE_MIN_SECONDS = 4.0
SCENE_DRIFT = 0.055           # how far the world travels, as a share of frame


def _scene_elements(args: dict[str, str]) -> list[tuple[float, str, str]]:
    """Parse e1..e5 into (at, kind, text), in the order they are numbered."""
    out: list[tuple[float, str, str]] = []
    for i in range(1, SCENE_MAX_ELEMENTS + 2):     # +1 so an e6 is caught
        raw = args.get(f"e{i}", "").strip()
        if not raw:
            continue
        parts = raw.split(None, 2)
        if len(parts) < 2:
            raise GraphicError(
                f"scene: e{i} must read '<fraction> <{'|'.join(SCENE_KINDS)}> <text>', got {raw!r}")
        try:
            at = float(parts[0])
        except ValueError:
            raise GraphicError(
                f"scene: e{i} starts with a fraction of the beat, got {parts[0]!r}") from None
        kind = parts[1].upper()
        if kind not in SCENE_KINDS:
            raise GraphicError(
                f"scene: e{i} kind {parts[1]!r} is not one of {', '.join(SCENE_KINDS)}")
        text = parts[2].strip() if len(parts) > 2 else ""
        if kind != "RULE" and not text:
            raise GraphicError(f"scene: e{i} is a {kind} with no text")
        out.append((at, kind, text))
    return out


def _validate_scene(spec: GraphicSpec) -> None:
    a = spec.args
    move = a.get("move", "push").strip().lower()
    if move not in SCENE_MOVES:
        raise GraphicError(f"scene: move {move!r} is not one of {', '.join(SCENE_MOVES)}")
    els = _scene_elements(a)
    if len(els) < SCENE_MIN_ELEMENTS:
        raise GraphicError(
            f"scene: needs at least {SCENE_MIN_ELEMENTS} elements (e1, e2, ...); "
            f"one element on a picture is the slideshow this component exists to replace")
    if len(els) > SCENE_MAX_ELEMENTS:
        raise GraphicError(f"scene: at most {SCENE_MAX_ELEMENTS} elements, got {len(els)}")
    last = -1.0
    for i, (at, kind, _) in enumerate(els, 1):
        if not 0.0 <= at <= SCENE_LAST_AT:
            raise GraphicError(
                f"scene: e{i} arrives at {at}, outside 0..{SCENE_LAST_AT}; "
                f"an element in the last tenth of the beat is cut off by the next one")
        if at <= last:
            raise GraphicError(
                f"scene: e{i} arrives at {at}, not after e{i-1} at {last}; "
                f"the elements must build in order")
        last = at
    if sum(1 for _, k, _ in els if k == "FIGURE") > 1:
        raise GraphicError("scene: one FIGURE a scene; two large numbers compete")
    if spec.seconds < SCENE_MIN_SECONDS:
        raise GraphicError(
            f"scene: needs at least {SCENE_MIN_SECONDS} s for elements to arrive "
            f"separately, got {spec.seconds}")
    src = a.get("src", "").strip()
    if src:
        p = Path(src)
        if not p.is_file():
            raise GraphicError(f"scene: src not found - {src}")
        try:
            with Image.open(p) as im:
                im.verify()
        except Exception:
            raise GraphicError(f"scene: src is not a readable image - {src}") from None
    crop = a.get("crop", "").strip()
    if crop and not src:
        raise GraphicError("scene: crop is only meaningful with a src")
    if crop:
        parts = crop.split(",")
        if len(parts) != 4:
            raise GraphicError(f"scene: crop takes four numbers x,y,w,h - got {crop!r}")
        try:
            cx, cy, cw, ch = (float(v) for v in parts)
        except ValueError:
            raise GraphicError(
                f"scene: crop takes four numbers x,y,w,h - got {crop!r}") from None
        if not all(0.0 <= v <= 1.0 for v in (cx, cy, cw, ch)) or cw <= 0 or ch <= 0:
            raise GraphicError("scene: crop is x,y,w,h as fractions 0..1, w and h above 0")
        if cx + cw > 1.0 + 1e-6 or cy + ch > 1.0 + 1e-6:
            raise GraphicError(f"scene: crop {crop} runs past the edge of the image")
    # Every element must fit the frame before a single frame is drawn.
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    for i, (_, kind, text) in enumerate(els, 1):
        if kind == "RULE":
            continue
        f = _scene_font(kind, spec.height)
        w = probe.textlength(text.upper() if kind == "NOTE" else text, font=f)
        if w > spec.width * 0.82:
            raise GraphicError(
                f"scene: e{i} is {w:.0f}px wide but the frame allows "
                f"{spec.width * 0.82:.0f}px; shorten it")


def _scene_font(kind: str, H: int):
    if kind == "FIGURE":
        return _font(FONTS, int(H * 0.165))
    if kind == "LINE":
        return _font(FONTS, int(H * 0.062))
    return _font(FONTS_BODY, int(H * 0.034))


def _scene_world(spec: GraphicSpec, style: CardStyle) -> Image.Image:
    """The ground the scene stands on: a lit field, or the picture itself,
    cropped wide so the camera has somewhere to travel."""
    W, H = spec.width, spec.height
    src = spec.args.get("src", "").strip()
    pad = 1.0 + SCENE_DRIFT * 2.4
    if not src:
        return _stage(style, round(W * pad), round(H * pad), (0.5, 0.5))
    with Image.open(src) as im:
        pic = im.convert("RGB")
    crop = spec.args.get("crop", "").strip()
    if crop:
        cx, cy, cw, ch = (float(v) for v in crop.split(","))
        pic = pic.crop((int(cx * pic.width), int(cy * pic.height),
                        int((cx + cw) * pic.width), int((cy + ch) * pic.height)))
    tw, th = round(W * pad), round(H * pad)
    s = max(tw / pic.width, th / pic.height)
    pic = pic.resize((round(pic.width * s), round(pic.height * s)), Image.LANCZOS)
    left, top = (pic.width - tw) // 2, (pic.height - th) // 2
    pic = pic.crop((left, top, left + tw, top + th))
    pic = ImageChops.multiply(pic, _vignette(tw, th))
    pic = Image.blend(pic, Image.new("RGB", (tw, th), style.ink), 0.42)
    # The dark pocket the text reads out of. Without it a white word lands on
    # whatever the photograph happens to have there, and on half the frames of
    # a moving camera that is a light rock face.
    scrim = Image.new("L", (tw, th), 0)
    px = scrim.load()
    for x in range(tw):
        u = x / max(1, tw - 1)
        v = int(235 * (1.0 - min(1.0, max(0.0, (u - 0.04) / 0.62)) ** 1.6))
        for y in range(th):
            px[x, y] = v
    return Image.composite(Image.new("RGB", (tw, th), style.ink), pic, scrim)


def _scene_camera(move: str, p: float, W: int, H: int) -> tuple[float, float, float]:
    """(x offset, y offset, scale) of the world at eased progress p."""
    k = (p - 0.5) * 2.0 * SCENE_DRIFT
    if move == "still":
        return 0.0, 0.0, 1.0
    if move == "push":
        return 0.0, 0.0, 1.0 + 0.055 * p
    if move == "dolly":
        return k * W, 0.0, 1.0 + 0.02 * p
    return k * W * 0.72, k * H * 0.38, 1.0 + 0.035 * p      # arc


def _frames_scene(spec: GraphicSpec, style: CardStyle) -> Iterator[bytes]:
    W, H = spec.width, spec.height
    move = spec.args.get("move", "push").strip().lower()
    els = _scene_elements(spec.args)
    world = _scene_world(spec, style)
    n = max(1, round(spec.seconds * spec.fps))

    # Lay the elements down the left third, in the order they arrive, so the
    # eye reads top to bottom and the picture keeps the right of the frame.
    rows, y = [], H * 0.30
    for kind, text in ((k, t) for _, k, t in els):
        f = _scene_font(kind, H) if kind != "RULE" else None
        h = (H * 0.17 if kind == "FIGURE" else
             H * 0.085 if kind == "LINE" else
             H * 0.028 if kind == "RULE" else H * 0.055)
        rows.append((kind, text, f, y))
        y += h
    lift = (y - H * 0.30) / 2
    rows = [(k, t, f, yy - lift + H * 0.08) for k, t, f, yy in rows]

    last_key, last_bytes = None, b""
    for frame in range(n):
        t = frame / spec.fps
        p = ease_in_out_cubic(t / spec.seconds)
        ox, oy, sc = _scene_camera(move, p, W, H)
        states = []
        for (at, _, _) in els:
            a = ease_out_cubic((t - at * spec.seconds) / ENTRANCE)
            states.append((a, (1 - a) * SLIDE_PX))
        key = (round(ox, 1), round(oy, 1), round(sc, 4),
               tuple((round(a, 3), round(d, 1)) for a, d in states))
        if key != last_key:
            cw, ch = round(world.width / sc), round(world.height / sc)
            cx, cy = (world.width - cw) / 2 + ox, (world.height - ch) / 2 + oy
            cx = min(max(cx, 0), world.width - cw)
            cy = min(max(cy, 0), world.height - ch)
            img = world.crop((round(cx), round(cy), round(cx) + cw,
                              round(cy) + ch)).resize((W, H), Image.BILINEAR)
            d = _Draw(img)
            x0 = W * 0.09
            for (kind, text, f, yy), (a, dy) in zip(rows, states):
                if a <= 0:
                    continue
                if kind == "RULE":
                    d.line([(x0, yy + dy), (x0 + W * 0.26 * a, yy + dy)],
                           fill=_mix(style.lacquer, style.ink, a), width=max(2, H // 300))
                    continue
                colour = (style.text if kind in ("FIGURE", "LINE") else style.muted)
                d.text((x0, yy + dy), text.upper() if kind == "NOTE" else text,
                       font=f, fill=_mix(colour, style.ink, a))
            last_key, last_bytes = key, img.tobytes()
        yield last_bytes


def _sounds_scene(spec: GraphicSpec) -> list[float]:
    """One contact per arrival. A RULE draws, so it gets one too."""
    return [at * spec.seconds for at, _, _ in _scene_elements(spec.args)]


register("scene", validate=_validate_scene, frames=_frames_scene, sounds=_sounds_scene)
