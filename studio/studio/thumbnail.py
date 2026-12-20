"""Thumbnail generation, built for the size people actually see.

YouTube's current published recommendation (verified 14 Dec 2026) is
**3840 x 2160**, minimum width 640, JPG or PNG, under 50 MB. Most guides
still say 1280x720 / 2 MB; that is out of date.

But resolution is not the design constraint. In a suggested-videos column
on a phone a thumbnail is rendered around 168 px wide. Every decision here
- word count, type size, contrast - is driven by surviving that, which is
why `render()` always writes a legibility strip next to the full-size file.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageStat

# YouTube's published recommendation for 16:9 video thumbnails.
FULL = (3840, 2160)
MIN_WIDTH = 640
MAX_BYTES = 50 * 1024 * 1024

# The sizes a thumbnail is actually rendered at in feeds. The first is the
# one that kills most designs.
PREVIEW_WIDTHS = (168, 246, 360)

# Named brand presets, so every thumbnail on a channel matches without
# anyone remembering hex codes. Varnish: lacquer red field, black ink.
BRANDS = {
    "varnish": {
        "accent": "#D81E28",       # lacquer red - the channel's field colour
        "text_colour": "#FFFFFF",
        "gradient": ("#1A1012", "#070505"),
        "darken": 0.58,
    },
}

FONT_CANDIDATES = [
    "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf",
    "/usr/share/fonts/opentype/inter/Inter-Bold.otf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
]


class ThumbError(Exception):
    """A thumbnail that cannot be built, said plainly."""


@dataclass
class ThumbSpec:
    headline: str
    background: str | Path | None = None   # image file; None = gradient
    out: Path = Path("thumbs/out.jpg")
    # Text block position: "left", "right" or "centre".
    anchor: str = "left"
    text_colour: str = "#FFFFFF"
    accent: str = "#F5C518"
    # Words after this many get dropped, loudly. Three is the working limit
    # at 168px; four is a stretch; five is unreadable.
    max_words: int = 4
    darken: float = 0.55        # how far to knock the background back
    gradient: tuple[str, str] = ("#15243B", "#0A0D14")
    size: tuple[int, int] = FULL
    quality: int = 90
    notes: list[str] = field(default_factory=list)
    # --- the cinematic school, measured on the eight biggest videos in this
    # niche (docs/varnish-brand.md). 7 of 8 carry a human face, never the
    # creator's; red is the single saturated colour in 6 of 8; the text is
    # 2-4 words, usually split across two weights; 2 of 8 put a red arrow
    # on the subject.
    subject: str | Path | None = None   # a portrait, cut in on one side
    subject_side: str = "right"
    kicker: str = ""                    # the small line over the big words
    desaturate: float = 0.0             # 0 keeps the base colour, 1 removes it
    arrow: bool = False


def _font(size: int) -> ImageFont.FreeTypeFont:
    for p in FONT_CANDIDATES:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def _rel_luminance(rgb: tuple[float, float, float]) -> float:
    """WCAG relative luminance."""
    out = []
    for c in rgb[:3]:
        c = c / 255.0
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    r, g, b = out
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(a: tuple[float, float, float], b: tuple[float, float, float]) -> float:
    la, lb = _rel_luminance(a), _rel_luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def _hex_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))  # type: ignore[return-value]


def _gradient(size: tuple[int, int], top: str, bottom: str) -> Image.Image:
    w, h = size
    t, b = _hex_rgb(top), _hex_rgb(bottom)
    grad = Image.new("RGB", (1, h))
    px = grad.load()
    for y in range(h):
        f = y / max(1, h - 1)
        px[0, y] = tuple(int(t[i] + (b[i] - t[i]) * f) for i in range(3))  # type: ignore[index]
    return grad.resize(size, Image.BILINEAR)


def _cover(img: Image.Image, size: tuple[int, int]) -> Image.Image:
    """Scale to fill, then centre-crop. Never distorts."""
    w, h = size
    scale = max(w / img.width, h / img.height)
    img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))),
                     Image.LANCZOS)
    left = (img.width - w) // 2
    top = (img.height - h) // 2
    return img.crop((left, top, left + w, top + h))


def _wrap(words: list[str], per_line: int = 2) -> list[str]:
    return [" ".join(words[i : i + per_line]) for i in range(0, len(words), per_line)]


def apply_brand(spec: "ThumbSpec", brand: str) -> "ThumbSpec":
    """Stamp a named brand's colours onto a spec."""
    b = BRANDS[brand]
    spec.accent = b["accent"]
    spec.text_colour = b["text_colour"]
    spec.gradient = b["gradient"]
    spec.darken = b["darken"]
    return spec



SUBJECT_HEIGHT = 0.78       # share of frame height the subject fills
SUBJECT_MIN_PX = 900        # below this the upscale is visibly soft


def _place_subject(base: Image.Image, spec: ThumbSpec) -> Image.Image:
    """Cut the subject in on one side, lit from the frame and feathered into
    it. Warns rather than refuses when the source is too small: a soft period
    plate is often the only picture of a person that exists."""
    src = Path(spec.subject)
    if not src.is_file():
        raise ThumbError(f"subject not found - {src}")
    with Image.open(src) as im:
        sub = im.convert("RGB")
    W, H = base.size
    target_h = int(H * SUBJECT_HEIGHT)
    if sub.height < SUBJECT_MIN_PX:
        spec.notes.append(
            f"subject is {sub.width}x{sub.height}, upscaled {target_h / sub.height:.1f}x "
            f"to fill {SUBJECT_HEIGHT:.0%} of the frame; it will read soft. "
            f"Check it on the 168px strip before using it")
    scale = target_h / sub.height
    sub = sub.resize((max(1, round(sub.width * scale)), target_h), Image.LANCZOS)
    if spec.desaturate > 0:
        sub = ImageEnhance.Color(sub).enhance(max(0.0, 1.0 - spec.desaturate))
    # An inset oval, so the plate's own white margin is cut away and the
    # subject does not sit on the frame as a bordered rectangle. Inset, not
    # expanded: expanding keeps exactly the border it is meant to remove.
    mask = Image.new("L", sub.size, 0)
    ImageDraw.Draw(mask).ellipse(
        (sub.width * 0.05, sub.height * 0.03,
         sub.width * 0.95, sub.height * 1.02), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(sub.width * 0.05))
    x = W - sub.width - int(W * 0.04) if spec.subject_side == "right" else int(W * 0.04)
    base.paste(sub, (x, H - sub.height), mask)
    # Remember where the subject starts, so the words cannot print over a face.
    spec._subject_span = (x, x + sub.width)      # type: ignore[attr-defined]
    return base


def _draw_arrow(img: Image.Image, spec: ThumbSpec) -> None:
    """The red arrow, pointing at the subject. Two of the eight used one."""
    W, H = img.size
    d = ImageDraw.Draw(img)
    col = _hex_rgb(spec.accent)
    y = int(H * 0.46)
    if spec.subject_side == "right":
        x0, x1 = int(W * 0.50), int(W * 0.63)
        head = [(x1, y), (x1 - H * 0.045, y - H * 0.040), (x1 - H * 0.045, y + H * 0.040)]
    else:
        x0, x1 = int(W * 0.50), int(W * 0.37)
        head = [(x1, y), (x1 + H * 0.045, y - H * 0.040), (x1 + H * 0.045, y + H * 0.040)]
    d.line([(x0, y), (x1, y)], fill=col, width=max(4, H // 90))
    d.polygon(head, fill=col)


def render(spec: ThumbSpec) -> dict:
    """Build the thumbnail and return a report including the contrast check."""
    w, h = spec.size
    if w < MIN_WIDTH:
        raise ValueError(f"width {w} is below YouTube's {MIN_WIDTH}px minimum")

    words = spec.headline.upper().split()
    if len(words) > spec.max_words:
        spec.notes.append(
            f"headline cut from {len(words)} words to {spec.max_words}: "
            f"more will not read at {PREVIEW_WIDTHS[0]}px"
        )
        words = words[: spec.max_words]

    if spec.background:
        base = _cover(Image.open(spec.background).convert("RGB"), (w, h))
        base = ImageEnhance.Brightness(base).enhance(1.0 - spec.darken)
        # A touch of blur keeps busy photos from fighting the type.
        base = base.filter(ImageFilter.GaussianBlur(radius=w / 900))
    else:
        base = _gradient((w, h), *spec.gradient)

    # The cinematic school: knock the colour out of the base so the accent is
    # the only saturated thing in the frame. Six of the eight biggest videos
    # in this niche do exactly that.
    if spec.desaturate > 0:
        base = ImageEnhance.Color(base).enhance(max(0.0, 1.0 - spec.desaturate))
    if spec.subject:
        # A face has to be the brightest thing in the frame, so the ground
        # behind it goes down further than it would on its own.
        base = ImageEnhance.Brightness(base).enhance(0.72)
        base = _place_subject(base, spec)

    draw = ImageDraw.Draw(base)
    margin0 = int(w * 0.06)
    lines = _wrap(words, per_line=2 if len(words) > 2 else len(words))

    # Fit type to the widest line. With a subject in the frame the words get
    # the other half, or they print over a face.
    span = getattr(spec, "_subject_span", None)
    if span is None:
        target = w * 0.62
    elif spec.subject_side == "right":
        target = max(w * 0.30, span[0] - margin0 - w * 0.03)
    else:
        target = max(w * 0.30, w - span[1] - margin0 - w * 0.03)
    pt = int(h * 0.16)
    font = _font(pt)
    for _ in range(60):
        widest = max(draw.textbbox((0, 0), ln, font=font)[2] for ln in lines)
        if widest >= target or pt > h * 0.42:
            break
        pt = int(pt * 1.06) + 2
        font = _font(pt)

    # The loop above steps up until it crosses the target, so it ends one step
    # over. Step back down until every line genuinely fits, or the words print
    # across the subject's face.
    while pt > h * 0.05:
        widest = max(draw.textbbox((0, 0), ln, font=font)[2] for ln in lines)
        if widest <= target:
            break
        pt = int(pt * 0.96)
        font = _font(pt)

    line_h = max(draw.textbbox((0, 0), ln, font=font)[3] for ln in lines)
    gap = int(line_h * 0.18)
    block_h = len(lines) * line_h + (len(lines) - 1) * gap
    margin = int(w * 0.06)

    y = (h - block_h) / 2
    stroke = max(3, int(pt * 0.085))

    # Sample what sits behind the text before drawing, for the contrast check.
    box_top, box_bottom = int(max(0, y)), int(min(h, y + block_h))
    region = base.crop((margin, box_top, w - margin, box_bottom))
    bg_mean = tuple(ImageStat.Stat(region).mean[:3])
    ratio = contrast_ratio(_hex_rgb(spec.text_colour), bg_mean)  # type: ignore[arg-type]

    for i, ln in enumerate(lines):
        bb = draw.textbbox((0, 0), ln, font=font)
        tw = bb[2] - bb[0]
        if spec.anchor == "centre":
            x = (w - tw) / 2 - bb[0]
        elif spec.anchor == "right":
            x = w - margin - tw - bb[0]
        else:
            x = margin - bb[0]
        ly = y + i * (line_h + gap) - bb[1]
        draw.text((x, ly), ln, font=font, fill=spec.text_colour,
                  stroke_width=stroke, stroke_fill="#000000")

    # The kicker: the small line over the big words. The measured pattern is
    # two weights, not one - "THE UNTOLD TRUTH ABOUT" small, "MONEY" huge.
    if spec.kicker:
        kf = _font(max(12, int(pt * 0.26)))
        kb = draw.textbbox((0, 0), spec.kicker.upper(), font=kf)
        kx = (margin - kb[0] if spec.anchor == "left" else
              (w - (kb[2] - kb[0])) / 2 - kb[0] if spec.anchor == "centre" else
              w - margin - (kb[2] - kb[0]) - kb[0])
        draw.text((kx, y - (kb[3] - kb[1]) - h * 0.035 - kb[1]),
                  spec.kicker.upper(), font=kf, fill=spec.accent,
                  stroke_width=max(2, int(pt * 0.02)), stroke_fill="#000000")

    if spec.arrow and spec.subject:
        _draw_arrow(base, spec)

    # Accent rule under the block: cheap, and it makes a series look designed.
    rule_y = y + block_h + h * 0.035
    draw.rounded_rectangle(
        [(margin, rule_y), (margin + w * 0.16, rule_y + h * 0.018)],
        radius=int(h * 0.009), fill=spec.accent,
    )

    widest = max(draw.textbbox((0, 0), ln, font=font)[2] -
                 draw.textbbox((0, 0), ln, font=font)[0] for ln in lines)
    if spec.anchor == "centre":
        text_box = ((w - widest) / 2, (w + widest) / 2)
    elif spec.anchor == "right":
        text_box = (w - margin - widest, w - margin)
    else:
        text_box = (margin, margin + widest)
    text_box = (text_box[0] - stroke, text_box[1] + stroke)

    out = Path(spec.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    base.save(out, quality=spec.quality, optimize=True)

    size_bytes = out.stat().st_size
    if size_bytes > MAX_BYTES:
        spec.notes.append(f"{size_bytes / 1e6:.1f} MB exceeds YouTube's 50 MB limit")

    strip = _legibility_strip(base)
    strip_path = out.with_name(out.stem + "_legibility.png")
    strip.save(strip_path)

    if ratio < 4.5:
        spec.notes.append(
            f"contrast {ratio:.1f}:1 against the background is weak - "
            f"darken the background or move the text"
        )

    report_extra = {
        "text_box": (round(text_box[0]), round(text_box[1])),
        "subject_span": getattr(spec, "_subject_span", None),
    }
    return {
        **report_extra,
        "path": str(out),
        "legibility_strip": str(strip_path),
        "bytes": size_bytes,
        "megabytes": round(size_bytes / 1e6, 2),
        "contrast_ratio": round(ratio, 2),
        "words": len(words),
        "lines": lines,
        "font_pt": pt,
        "notes": spec.notes,
    }


def _legibility_strip(img: Image.Image) -> Image.Image:
    """Render the thumbnail at real feed sizes, side by side, on grey.

    This is the only honest test of a thumbnail. If the headline cannot be
    read in the leftmost tile, the design has failed regardless of how it
    looks at full size.
    """
    tiles = []
    for pw in PREVIEW_WIDTHS:
        ph = int(pw * img.height / img.width)
        tiles.append(img.resize((pw, ph), Image.LANCZOS))
    pad = 16
    total_w = sum(t.width for t in tiles) + pad * (len(tiles) + 1)
    total_h = max(t.height for t in tiles) + pad * 2
    sheet = Image.new("RGB", (total_w, total_h), "#9A9AA2")
    x = pad
    for t in tiles:
        sheet.paste(t, (x, (total_h - t.height) // 2))
        x += t.width + pad
    return sheet
