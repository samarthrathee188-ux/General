#!/usr/bin/env python3
"""The test with the sound off: can somebody who knows nothing say what each picture shows?

    python studio/silent.py stills/ blind/                    # numbered pages without captions, in a shuffled order; the key stays shut
    python studio/silent.py --open blind/key.json scripts/<slug>/design.md     # afterwards: which picture was which shot, its words, its meaning

The builder saves three stills of every shot, near its start, middle and end: shot-07-a.jpg, shot-07-b.jpg, shot-07-c.jpg.
"""
from __future__ import annotations
import argparse, json, random, re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
CAPTIONS = .80                       # captions live in the lowest fifth; the pages show what is above it
W, PER = 420, 5                      # one frame's width; shots on a page


def groups(folder: Path) -> dict[str, list[Path]]:
    out: dict[str, list[Path]] = {}
    for p in sorted(folder.glob("shot-*-?.jpg")):
        out.setdefault(re.match(r"shot-(.+)-\w\.jpg", p.name)[1].lstrip("0") or "0", []).append(p)
    return out


def pages(folder: Path, out: Path, seed: int | None = None) -> list[Path]:
    g = groups(folder)
    if not g:
        raise SystemExit(f"no stills called shot-07-a.jpg in {folder}")
    order = list(g); random.Random(seed).shuffle(order); out.mkdir(parents=True, exist_ok=True); done = []
    im = Image.open(g[order[0]][0]); h = int(W * im.height / im.width * CAPTIONS); f = ImageFont.load_default(28)
    for k in range(0, len(order), PER):
        part = order[k:k + PER]; page = Image.new("RGB", (60 + 3 * (W + 6), len(part) * (h + 8)), "#000"); d = ImageDraw.Draw(page)
        for i, s in enumerate(part):
            d.text((8, i * (h + 8) + h // 2 - 14), str(k + i + 1), fill="#fff", font=f)
            for j, p in enumerate(g[s][:3]):
                im = Image.open(p).convert("RGB"); page.paste(im.crop((0, 0, im.width, int(im.height * CAPTIONS))).resize((W, h), Image.LANCZOS), (60 + j * (W + 6), i * (h + 8)))
        done.append(out / f"page-{k // PER + 1:02d}.jpg"); page.save(done[-1], quality=88)
    (out / "key.json").write_text(json.dumps({str(i + 1): s for i, s in enumerate(order)}), encoding="utf-8")
    return done


def opened(key: Path, sheet: Path) -> list[str]:
    import shotcheck as V
    shots = {s["n"].lstrip("0") or "0": s for s in V.parse(sheet.read_text(encoding="utf-8"))}; out = []
    for pic, n in json.loads(key.read_text(encoding="utf-8")).items():
        f = shots[n]["f"] if n in shots else {}
        out.append(f"picture {pic} = shot {n} | says {f.get('Says', '-')} | should read as: {f.get('Reads', '-')} | should hit by: {f.get('Hits', '-')}")
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("a", type=Path); ap.add_argument("b", type=Path); ap.add_argument("--open", action="store_true"); o = ap.parse_args(argv)
    print(*(opened(o.a, o.b) if o.open else pages(o.a, o.b)), sep="\n"); return 0


if __name__ == "__main__":
    sys.exit(main())
