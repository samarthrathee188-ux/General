#!/usr/bin/env python3
"""Generate profile-picture logos.

Built for the one size that actually matters: a ~40px circle in a feed.
That rules out detail. What survives is a high-contrast monogram with one
accent colour, which is why every variant here is exactly that.

  python brand/make_logo.py --initials FT --out brand/out
"""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT_CANDIDATES = [
    "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf",
    "/usr/share/fonts/opentype/inter/Inter-Bold.otf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
]

# ink, paper, accent
PALETTES = {
    "ink":    ("#0B0B0F", "#FFFFFF", "#F5C518"),
    "paper":  ("#FFFFFF", "#111318", "#1E63F0"),
    "signal": ("#101418", "#FFFFFF", "#17C964"),
}


def _font(size: int) -> ImageFont.FreeTypeFont:
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size)


def _rounded(size: int, radius_frac: float, fill: str) -> Image.Image:
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(img).rounded_rectangle(
        [(0, 0), (size - 1, size - 1)], radius=int(size * radius_frac), fill=fill
    )
    return img


def build(initials: str, palette: str, shape: str, size: int = 1024) -> Image.Image:
    bg, fg, accent = PALETTES[palette]
    if shape == "circle":
        img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        ImageDraw.Draw(img).ellipse([(0, 0), (size - 1, size - 1)], fill=bg)
    else:
        img = _rounded(size, 0.22, bg)

    draw = ImageDraw.Draw(img)
    text = initials.upper()

    # Fit the monogram to ~52% of the canvas width.
    target = size * 0.52
    pt = int(size * 0.5)
    font = _font(pt)
    for _ in range(40):
        w = draw.textbbox((0, 0), text, font=font)[2]
        if w >= target or pt > size:
            break
        pt += 8
        font = _font(pt)

    box = draw.textbbox((0, 0), text, font=font)
    tw, th = box[2] - box[0], box[3] - box[1]
    x = (size - tw) / 2 - box[0]
    y = (size - th) / 2 - box[1] - size * 0.045
    draw.text((x, y), text, font=font, fill=fg)

    # Accent bar under the monogram: the one element that makes two accounts
    # with the same initials look different, and it matches the caption colour.
    # A pointed glyph (V, A, W) ends where the bar wants to sit, so short
    # monograms need a wider gap or the two read as one broken shape.
    gap = 0.105 if len(text) > 1 else 0.165
    bar_w = tw * (0.82 if len(text) > 1 else 1.15)
    bar_h = max(6, int(size * 0.035))
    bar_y = y + th + size * gap
    draw.rounded_rectangle(
        [((size - bar_w) / 2, bar_y), ((size + bar_w) / 2, bar_y + bar_h)],
        radius=bar_h // 2,
        fill=accent,
    )
    return img


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--initials", default="FT")
    ap.add_argument("--out", default="brand/out")
    ap.add_argument("--size", type=int, default=1024)
    args = ap.parse_args()

    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)

    made = []
    for palette in PALETTES:
        for shape in ("circle", "square"):
            img = build(args.initials, palette, shape, args.size)
            path = outdir / f"logo_{args.initials.lower()}_{palette}_{shape}.png"
            img.save(path)
            # The real test: does it still read at feed size?
            img.resize((40, 40), Image.LANCZOS).resize(
                (160, 160), Image.NEAREST
            ).save(outdir / f"preview40_{palette}_{shape}.png")
            made.append(path)

    for p in made:
        print(p)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
