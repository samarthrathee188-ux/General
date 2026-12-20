#!/usr/bin/env python3
"""Thumbnail CLI.

  python thumb.py make "Rome's Lost Recipe" --bg photo.jpg
  python thumb.py make "Rome's Lost Recipe" --out thumbs/v1.jpg --anchor centre
  python thumb.py ab   "Variant A" "Variant B" "Variant C" --bg photo.jpg
  python thumb.py check thumbs/v1.jpg
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from PIL import Image  # noqa: E402

from studio.thumbnail import (  # noqa: E402
    BRANDS,
    FULL,
    PREVIEW_WIDTHS,
    ThumbSpec,
    _legibility_strip,
    apply_brand,
    render,
)


def _report(r: dict) -> None:
    print(f"  {r['path']}")
    print(f"  {r['megabytes']} MB   contrast {r['contrast_ratio']}:1   "
          f"{r['words']} words   {r['font_pt']}pt")
    print(f"  lines: {' / '.join(r['lines'])}")
    print(f"  legibility strip -> {r['legibility_strip']}")
    for n in r["notes"]:
        print(f"  ! {n}")


def cmd_make(a) -> int:
    spec = ThumbSpec(
        headline=a.headline,
        background=a.bg,
        out=Path(a.out or f"thumbs/{a.headline[:28].replace(' ', '_').lower()}.jpg"),
        anchor=a.anchor,
        accent=a.accent,
        darken=a.darken,
        max_words=a.max_words,
        subject=a.subject, subject_side=a.subject_side, kicker=a.kicker,
        desaturate=a.desaturate, arrow=a.arrow,
        size=(a.width, int(a.width * 9 / 16)),
    )
    if a.brand:
        apply_brand(spec, a.brand)
    _report(render(spec))
    print("\nOpen the legibility strip. If you cannot read the headline in the "
          f"leftmost tile ({PREVIEW_WIDTHS[0]}px), the design has failed.")
    return 0


def cmd_ab(a) -> int:
    """Render variants and stack their feed-size previews for comparison."""
    outdir = Path(a.out or "thumbs/ab")
    strips = []
    for i, headline in enumerate(a.headline):
        spec_v = ThumbSpec(
            headline=headline, background=a.bg,
            out=outdir / f"v{i}.jpg", anchor=a.anchor, accent=a.accent,
            darken=a.darken, max_words=a.max_words,
            size=(a.width, int(a.width * 9 / 16)),
        )
        if a.brand:
            apply_brand(spec_v, a.brand)
        r = render(spec_v)
        print(f"[{i}] {headline}")
        _report(r)
        print()
        strips.append(Image.open(r["legibility_strip"]))

    pad = 14
    w = max(s.width for s in strips)
    h = sum(s.height for s in strips) + pad * (len(strips) + 1)
    sheet = Image.new("RGB", (w, h), "#6E6E76")
    y = pad
    for s in strips:
        sheet.paste(s, (0, y))
        y += s.height + pad
    out = outdir / "compare.png"
    sheet.save(out)
    print(f"side by side -> {out}")
    print("Pick on the leftmost column only. That is the one that decides clicks.")
    return 0


def cmd_check(a) -> int:
    """Re-run the feed-size test on any existing image."""
    img = Image.open(a.image).convert("RGB")
    out = Path(a.image).with_name(Path(a.image).stem + "_legibility.png")
    _legibility_strip(img).save(out)
    mb = Path(a.image).stat().st_size / 1e6
    print(f"{a.image}: {img.width}x{img.height}, {mb:.2f} MB")
    if img.width < 640:
        print("  ! below YouTube's 640px minimum width")
    if img.width < FULL[0]:
        print(f"  note: YouTube recommends {FULL[0]}x{FULL[1]}; this is smaller "
              f"(still accepted above 640px wide)")
    if mb > 50:
        print("  ! over YouTube's 50 MB limit")
    if abs(img.width / img.height - 16 / 9) > 0.02:
        print("  ! not 16:9")
    print(f"  legibility strip -> {out}")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="thumb", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    def shared(s):
        s.add_argument("--bg", default=None, help="background image")
        s.add_argument("--anchor", default="left", choices=["left", "centre", "right"])
        s.add_argument("--accent", default="#F5C518")
        s.add_argument("--darken", type=float, default=0.55)
        s.add_argument("--max-words", type=int, default=4)
        s.add_argument("--width", type=int, default=FULL[0])
        s.add_argument("--brand", default=None, choices=list(BRANDS),
                       help="apply a channel brand preset")
        s.add_argument("--out", default=None)
        # The cinematic school, measured on the eight biggest videos in
        # this niche: a face that is not yours, one saturated colour,
        # two weights of text, sometimes an arrow.
        s.add_argument("--subject", default=None,
                       help="a portrait to cut in; 7 of 8 big thumbnails carry one")
        s.add_argument("--subject-side", default="right", choices=["left", "right"])
        s.add_argument("--kicker", default="", help="the small line over the big words")
        s.add_argument("--desaturate", type=float, default=0.0,
                       help="0 keeps the colour, 0.85 leaves the accent the only saturated thing")
        s.add_argument("--arrow", action="store_true",
                       help="a red arrow at the subject; 2 of 8 used one")

    s = sub.add_parser("make", help="render one thumbnail")
    s.add_argument("headline")
    shared(s)
    s.set_defaults(func=cmd_make)

    s = sub.add_parser("ab", help="render variants and compare at feed size")
    s.add_argument("headline", nargs="+")
    shared(s)
    s.set_defaults(func=cmd_ab)

    s = sub.add_parser("check", help="feed-size test on an existing image")
    s.add_argument("image")
    s.set_defaults(func=cmd_check)

    a = p.parse_args(argv)
    return a.func(a)


if __name__ == "__main__":
    sys.exit(main())
