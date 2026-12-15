#!/usr/bin/env python3
"""Produce the full YouTube asset set for the channel, to spec.

Specs verified against YouTube's own "Manage your channel branding" page
(support.google.com/youtube/answer/10456525) on 14 Dec 2026:

  Profile picture  JPG/GIF/BMP/PNG, no animated GIF, under 15 MB,
                   "Image that renders at 98 X 98 px"
  Banner           minimum 2048x1152 (16:9); SAFE AREA for text and logos
                   1235x338 at that minimum; recommended 2560x1440;
                   under 6 MB; "Do not include any additional file
                   embellishments (e.g. shadows, borders, and frames)"
  Watermark        square, minimum 150x150, under 1 MB

The safe area is why the banner is not just the mark scaled up: on a phone
only the centre strip is visible, so everything that must be read lives
inside it, and the rest is field colour.

  python brand/make_channel_assets.py --out brand/varnish
"""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_mark import COLOURWAYS, _font, build  # noqa: E402

# Banner geometry, from the spec above.
BANNER_MIN = (2048, 1152)
SAFE_AT_MIN = (1235, 338)
BANNER_RECOMMENDED = (2560, 1440)
AVATAR = 1024
WATERMARK = 300          # comfortably over the 150px minimum


def safe_area(banner: tuple[int, int]) -> tuple[int, int, int, int]:
    """The safe rectangle, scaled from the spec's 2048x1152 reference."""
    w, h = banner
    sw = SAFE_AT_MIN[0] * w / BANNER_MIN[0]
    sh = SAFE_AT_MIN[1] * h / BANNER_MIN[1]
    return (int((w - sw) / 2), int((h - sh) / 2), int(sw), int(sh))


def _fit(draw, text, font_path_size, target_w):
    pt = 40
    f = _font(pt)
    while pt < 400:
        if draw.textbbox((0, 0), text, font=f)[2] >= target_w:
            break
        pt += 4
        f = _font(pt)
    return f


def build_banner(
    colourway: str = "lacquer",
    wordmark: str = "VARNISH",
    tagline: str = "THE SHINE IS THE PRODUCT",
    size: tuple[int, int] = BANNER_RECOMMENDED,
    guides: bool = False,
) -> Image.Image:
    field, ink = COLOURWAYS[colourway]
    w, h = size
    img = Image.new("RGB", (w, h), field)
    draw = ImageDraw.Draw(img)

    sx, sy, sw, sh = safe_area(size)

    # Wordmark sized to about 70% of the safe width, so it survives the
    # mobile crop with room to breathe.
    f = _fit(draw, wordmark, None, sw * 0.70)
    bb = draw.textbbox((0, 0), wordmark, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    tx = sx + (sw - tw) / 2 - bb[0]
    ty = sy + sh * 0.30 - th / 2 - bb[1]
    draw.text((tx, ty), wordmark, font=f, fill=ink)

    # Tagline, small, inside the safe area.
    f2 = _fit(draw, tagline, None, sw * 0.46)
    bb2 = draw.textbbox((0, 0), tagline, font=f2)
    t2w = bb2[2] - bb2[0]
    draw.text(
        (sx + (sw - t2w) / 2 - bb2[0], sy + sh * 0.72 - bb2[1]),
        tagline, font=f2, fill=ink,
    )

    if guides:
        # Proofing overlay only. Never on the uploaded file: the spec
        # forbids borders and frames.
        g = ImageDraw.Draw(img)
        g.rectangle([(sx, sy), (sx + sw, sy + sh)], outline="#00E0FF", width=6)
        g.text((sx + 12, sy + 12), f"SAFE AREA {sw}x{sh}", font=_font(34), fill="#00E0FF")
    return img


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--colourway", default="lacquer", choices=list(COLOURWAYS))
    ap.add_argument("--letter", default="v")
    ap.add_argument("--wordmark", default="VARNISH")
    ap.add_argument("--tagline", default="THE SHINE IS THE PRODUCT")
    ap.add_argument("--out", default="brand/varnish")
    a = ap.parse_args()

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    made = []

    mark = build(a.letter, a.colourway, AVATAR, drip=False)
    p = out / "avatar_1024.png"
    mark.save(p)
    made.append(p)

    # The size YouTube actually renders the avatar at.
    p = out / "avatar_98_proof.png"
    mark.resize((98, 98), Image.LANCZOS).save(p)
    made.append(p)

    p = out / "watermark_solid_300.png"
    mark.resize((WATERMARK, WATERMARK), Image.LANCZOS).save(p)
    made.append(p)
    made.extend(write_watermarks(out, a.letter))

    banner = build_banner(a.colourway, a.wordmark, a.tagline)
    p = out / "banner_2560x1440.png"
    banner.save(p)
    made.append(p)

    p = out / "banner_guides_proof.png"
    build_banner(a.colourway, a.wordmark, a.tagline, guides=True).save(p)
    made.append(p)

    # Mobile crop proof: what a phone actually shows.
    sx, sy, sw, sh = safe_area(BANNER_RECOMMENDED)
    p = out / "banner_mobile_proof.png"
    banner.crop((sx, sy, sx + sw, sy + sh)).save(p)
    made.append(p)

    for f in made:
        mb = f.stat().st_size / 1e6
        print(f"  {f}  ({mb:.2f} MB)")

    bmb = (out / "banner_2560x1440.png").stat().st_size / 1e6
    amb = (out / "avatar_1024.png").stat().st_size / 1e6
    print(f"\nbanner {bmb:.2f} MB  (limit 6)   avatar {amb:.2f} MB  (limit 15)")
    print(f"safe area at 2560x1440: {sw}x{sh}")
    if bmb > 6:
        print("  ! banner exceeds YouTube's 6 MB limit")
    return 0




# --- watermark -------------------------------------------------------------
# The avatar makes a poor watermark. YouTube overlays it on the bottom-right
# of the video, so a solid red square reads as a sticker pasted on the frame.
# A watermark wants a transparent field, and breathing room rather than a
# full-bleed glyph, because YouTube's own margin is small.

def build_watermark(
    letter: str = "v",
    ink: str = "#FFFFFF",
    size: int = 480,
    fill_frac: float = 0.62,
    shadow: bool = True,
) -> Image.Image:
    """Transparent-background mark for the video overlay."""
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    pt = int(size * 0.5)
    font = _font(pt)
    for _ in range(80):
        bb = draw.textbbox((0, 0), letter, font=font)
        if (bb[2] - bb[0]) >= size * fill_frac or pt > size * 2:
            break
        pt = int(pt * 1.05) + 2
        font = _font(pt)

    bb = draw.textbbox((0, 0), letter, font=font)
    gw, gh = bb[2] - bb[0], bb[3] - bb[1]
    x = (size - gw) / 2 - bb[0]
    y = (size - gh) / 2 - bb[1]

    if shadow:
        # Footage is unpredictable; a soft dark halo keeps a white mark
        # readable over a pale frame without drawing a box around it.
        halo = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        hd = ImageDraw.Draw(halo)
        hd.text((x, y), letter, font=font, fill=(0, 0, 0, 150))
        halo = halo.filter(ImageFilter.GaussianBlur(radius=size * 0.018))
        img = Image.alpha_composite(img, halo)
        draw = ImageDraw.Draw(img)

    draw.text((x, y), letter, font=font, fill=ink)
    return img


def write_watermarks(outdir: Path, letter: str = "v") -> list[Path]:
    outdir.mkdir(parents=True, exist_ok=True)
    made = []
    for name, ink in (("white", "#FFFFFF"), ("lacquer", COLOURWAYS["lacquer"][0])):
        p = outdir / f"watermark_{name}_480.png"
        build_watermark(letter, ink).save(p)
        made.append(p)
    return made

if __name__ == "__main__":
    raise SystemExit(main())
