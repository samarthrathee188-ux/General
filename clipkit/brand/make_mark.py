#!/usr/bin/env python3
"""Channel avatar generator, built on what actually works at feed size.

Measured against fern's avatar (5.77M subscribers), which succeeds on three
things that a centred monogram on a dark field does not:

  1. A screaming background colour. In a feed of dark thumbnails, a
     high-chroma field is what the eye catches - not the letter.
  2. The glyph fills the frame and bleeds off it. No polite margins.
  3. Two shapes only, lowercase, no decoration.

So this draws one heavy lowercase letter at frame-filling size over a flat
saturated field, plus one optional second mark.

  python brand/make_mark.py --letter v --out brand/mark
"""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HEAVY_FONTS = [
    "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf",
    "/usr/share/fonts/opentype/inter/Inter-Black.otf",
    "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]

# field, ink. Chosen to sit away from fern's green and MagnatesMedia's orange.
COLOURWAYS = {
    "acid":    ("#E8FF00", "#0A0A0A"),   # acid yellow - reads as gold, screams
    "lacquer": ("#D81E28", "#0A0A0A"),   # lacquer red - varnish is a lacquer
    "cyan":    ("#00E0FF", "#0A0A0A"),   # electric cyan
    "bone":    ("#F2EDE3", "#101010"),   # bone/ivory - the quiet one
}

PREVIEW_WIDTHS = (40, 88, 168)


def _font(size: int) -> ImageFont.FreeTypeFont:
    for p in HEAVY_FONTS:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def build(
    letter: str = "v",
    colourway: str = "acid",
    size: int = 1024,
    drip: bool = True,
    fill_frac: float = 0.86,
) -> Image.Image:
    field, ink = COLOURWAYS[colourway]
    img = Image.new("RGB", (size, size), field)
    draw = ImageDraw.Draw(img)

    # Scale the glyph until it fills the frame's width, not a safe box.
    pt = int(size * 0.7)
    font = _font(pt)
    for _ in range(80):
        bb = draw.textbbox((0, 0), letter, font=font)
        if (bb[2] - bb[0]) >= size * fill_frac or pt > size * 2.2:
            break
        pt = int(pt * 1.05) + 2
        font = _font(pt)

    bb = draw.textbbox((0, 0), letter, font=font)
    gw, gh = bb[2] - bb[0], bb[3] - bb[1]
    x = (size - gw) / 2 - bb[0]
    # Sit high so a descending drip has room; a letter with no drip centres.
    y = (size - gh) / 2 - bb[1] - (size * 0.075 if drip else size * 0.01)
    draw.text((x, y), letter, font=font, fill=ink)

    return img


def build_dipped(
    letter: str = "v",
    colourway: str = "acid",
    size: int = 1024,
    dip: float = 0.42,
    fill_frac: float = 0.86,
) -> Image.Image:
    """REJECTED. Kept only as a record of what not to try.

    The letter half-submerged, the bottom `dip` of it coated. It fails
    because a V's identity is its vertex: cut the bottom off and the shape
    stops reading as a V at any size. Two earlier attempts failed too - a
    detached dot under a V reads as an exclamation mark at 40px, and a drop
    attached to the vertex reads as a pin.

    The conclusion from all three: at feed size the glyph has to stay whole.
    Colour and scale carry the mark, not an added device.
    """
    field, ink = COLOURWAYS[colourway]
    img = Image.new("RGB", (size, size), field)

    mask = Image.new("L", (size, size), 0)
    md = ImageDraw.Draw(mask)

    pt = int(size * 0.7)
    font = _font(pt)
    for _ in range(80):
        bb = md.textbbox((0, 0), letter, font=font)
        if (bb[2] - bb[0]) >= size * fill_frac or pt > size * 2.2:
            break
        pt = int(pt * 1.05) + 2
        font = _font(pt)

    bb = md.textbbox((0, 0), letter, font=font)
    gw, gh = bb[2] - bb[0], bb[3] - bb[1]
    x = (size - gw) / 2 - bb[0]
    y = (size - gh) / 2 - bb[1] - size * 0.01
    md.text((x, y), letter, font=font, fill=255)

    # Two-tone layer: ink above the waterline, field colour below it, so the
    # dipped part reads as the letter being coated by the background.
    layer = Image.new("RGB", (size, size), ink)
    ld = ImageDraw.Draw(layer)
    waterline = int(y + bb[1] + gh * (1 - dip))
    ld.rectangle([(0, waterline), (size, size)], fill=field)

    # A thin ink rule at the waterline keeps the lower half from dissolving
    # into the background at small sizes.
    rule = max(2, int(size * 0.016))
    ld.rectangle([(0, waterline), (size, waterline + rule)], fill=ink)

    img.paste(layer, (0, 0), mask)
    return img


def legibility_strip(img: Image.Image) -> Image.Image:
    tiles = [img.resize((w, w), Image.LANCZOS) for w in PREVIEW_WIDTHS]
    pad = 14
    w = sum(t.width for t in tiles) + pad * (len(tiles) + 1)
    h = max(t.height for t in tiles) + pad * 2
    sheet = Image.new("RGB", (w, h), "#8A8A90")
    x = pad
    for t in tiles:
        sheet.paste(t, (x, (h - t.height) // 2))
        x += t.width + pad
    return sheet


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--letter", default="v")
    ap.add_argument("--out", default="brand/mark")
    ap.add_argument("--size", type=int, default=1024)
    args = ap.parse_args()

    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)

    for cw in COLOURWAYS:
        for style, maker in (("plain", lambda c: build(args.letter, c, args.size, drip=False)),):
            img = maker(cw)
            p = outdir / f"mark_{args.letter}_{cw}_{style}.png"
            img.save(p)
            legibility_strip(img).save(outdir / f"legib_{cw}_{style}.png")
            print(p)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
