"""Full-frame graphics: data cards and chapter titles.

These are the channel's only original visuals, so they carry the brand:
ink field, white type, one lacquer rule. Three lines at most, because a
viewer reads a card in the two seconds before the narration moves on.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONTS = [
    "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf",
    "/usr/share/fonts/opentype/inter/Inter-Black.otf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
]
FONTS_BODY = [
    "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "C:/Windows/Fonts/arial.ttf",
]


@dataclass
class CardStyle:
    ink: str = "#0B0A0A"
    text: str = "#FFFFFF"
    muted: str = "#9B8C87"
    lacquer: str = "#D81E28"
    size: tuple[int, int] = (1920, 1080)


def _font(paths: list[str], size: int) -> ImageFont.FreeTypeFont:
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def _fit(draw, text, paths, target_w, start, cap):
    pt = start
    f = _font(paths, pt)
    while pt < cap:
        if draw.textbbox((0, 0), text, font=f)[2] >= target_w:
            break
        pt += 2
        f = _font(paths, pt)
    return f


def data_card(lines: list[str], style: CardStyle | None = None) -> Image.Image:
    """Up to three lines. The middle line is the figure and gets the weight."""
    st = style or CardStyle()
    w, h = st.size
    img = Image.new("RGB", (w, h), st.ink)
    draw = ImageDraw.Draw(img)

    if not lines:
        return img

    # One line: it is the statement. Two or three: the LAST line is the
    # payoff and takes the emphasis, the ones above set it up.
    hero_i = len(lines) - 1
    blocks = []
    for i, ln in enumerate(lines):
        if i == hero_i:
            f = _fit(draw, ln.upper(), FONTS, w * 0.74, int(h * 0.09), int(h * 0.26))
            colour = st.text
        else:
            f = _fit(draw, ln.upper(), FONTS_BODY, w * 0.42, int(h * 0.028), int(h * 0.055))
            colour = st.muted
        bb = draw.textbbox((0, 0), ln.upper(), font=f)
        blocks.append((ln.upper(), f, colour, bb))

    gap = int(h * 0.045)
    total = sum(b[3][3] - b[3][1] for b in blocks) + gap * (len(blocks) - 1)
    y = (h - total) / 2 - h * 0.02

    for text, f, colour, bb in blocks:
        tw = bb[2] - bb[0]
        draw.text(((w - tw) / 2 - bb[0], y - bb[1]), text, font=f, fill=colour)
        y += (bb[3] - bb[1]) + gap

    rule_w, rule_h = w * 0.07, max(4, int(h * 0.007))
    draw.rounded_rectangle(
        [((w - rule_w) / 2, y + h * 0.015), ((w + rule_w) / 2, y + h * 0.015 + rule_h)],
        radius=rule_h // 2, fill=st.lacquer,
    )
    return img


def title_card(lines: list[str], style: CardStyle | None = None) -> Image.Image:
    """Chapter opener: a left-aligned title with a lacquer bar."""
    st = style or CardStyle()
    w, h = st.size
    img = Image.new("RGB", (w, h), st.ink)
    draw = ImageDraw.Draw(img)

    margin = w * 0.11
    head = (lines[0] if lines else "").upper()
    sub = lines[1] if len(lines) > 1 else ""

    bar_w, bar_h = w * 0.055, max(5, int(h * 0.009))
    draw.rounded_rectangle(
        [(margin, h * 0.42), (margin + bar_w, h * 0.42 + bar_h)],
        radius=bar_h // 2, fill=st.lacquer,
    )

    f = _fit(draw, head, FONTS, w * 0.62, int(h * 0.06), int(h * 0.15))
    bb = draw.textbbox((0, 0), head, font=f)
    draw.text((margin - bb[0], h * 0.47 - bb[1]), head, font=f, fill=st.text)
    y = h * 0.47 + (bb[3] - bb[1]) + h * 0.03

    if sub:
        fs = _font(FONTS_BODY, int(h * 0.030))
        bbs = draw.textbbox((0, 0), sub, font=fs)
        draw.text((margin - bbs[0], y - bbs[1]), sub, font=fs, fill=st.muted)

    return img


def render(kind: str, lines: list[str], out: Path, style: CardStyle | None = None) -> Path:
    if kind not in ("card", "title"):
        raise ValueError(f"unknown card kind '{kind}'; expected 'card' or 'title'")
    out.parent.mkdir(parents=True, exist_ok=True)
    img = title_card(lines, style) if kind == "title" else data_card(lines, style)
    img.save(out, quality=95)
    return out
