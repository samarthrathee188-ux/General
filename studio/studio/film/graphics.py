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
