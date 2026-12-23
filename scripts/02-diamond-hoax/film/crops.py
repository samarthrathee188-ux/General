"""Sharp newspaper close-ups, cut from the full-resolution Library of Congress scans.

python crops.py <lent_full.jpg> <dec5_full.jpg> <outDir>   ->  <mark>.jpg and marks.json
A mark is the line of type the film underlines: [x0, x1, y] in page pixels, y at the baseline.
"""
import json, sys
from pathlib import Path
from PIL import Image, ImageFilter, ImageOps
Image.MAX_IMAGE_PIXELS = None
I = Path(__file__).resolve().parents[1] / "images"
SUN17, SUN5, EAGLE = "sun17", "sun5", "15-white-oaks-eagle-1896-07-30-slack-obituary.jpg"
# mark: (page, lines, width of page shown, zoom)
MARKS = {
 "sold": (SUN17, [[262, 613, 519]], 1150), "sharpest": (SUN17, [[190, 762, 486], [262, 480, 519]], 1150),
 "page": (SUN17, [], 4400), "150": (SUN17, [[290, 789, 5420], [128, 571, 5443]], 980),
 "dilemma": (SUN17, [[1402, 1471, 1130], [806, 1016, 1153]], 1000),
 "8000": (SUN17, [[1092, 1493, 6182]], 900), "bearing": (SUN17, [[830, 1495, 6207], [830, 876, 6231]], 900),
 "trick": (SUN17, [[2560, 2895, 5227], [2215, 2895, 5251], [2215, 2270, 5275]], 980),
 "believers": (SUN5, [[1229, 1454, 4632]], 900), "swindler": (SUN5, [[1784, 2214, 1516], [1556, 1643, 1540]], 950),
 "befooled": (SUN5, [[2497, 2722, 4803]], 950),
 "exposed": ("02-tribune-1872-11-27-swindle-exposed.jpg", [[292, 1913, 190]], 2040),
 "frauds": ("07-herald-1872-11-27-great-diamond-frauds.jpg", [[205, 1893, 700], [187, 1072, 790]], 2400),
 "gone": (EAGLE, [[800, 1325, 122]], 950), "honest": (EAGLE, [[907, 1418, 2649], [782, 1419, 2692], [782, 948, 2734]], 900),
 "defense": ("06-tribune-1872-12-16-arnolds-defense.jpg", [[118, 1712, 1025]], 2040),
}
def prep(im):
    im = ImageOps.autocontrast(im, cutoff=(1, 2)).filter(ImageFilter.UnsharpMask(3, 140, 2))
    return im.point([int(255 * min(1, max(0, (v / 255 - .12) / .76)) ** .95) for v in range(256)])
def main(lent, dec, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True); src = {SUN17: Image.open(lent).convert("L"), SUN5: Image.open(dec).convert("L")}; J = {}
    for n, (pg, lines, w) in MARKS.items():
        im = src.get(pg) or Image.open(I / pg).convert("L")
        cx = sum(l[0] + l[1] for l in lines) / 2 / len(lines) if lines else im.width / 2; cy = sum(l[2] for l in lines) / len(lines) if lines else im.height * .30
        W = min(im.width, int(w * 1.7)); H = min(im.height, int(W * .72)); x = int(min(max(0, cx - W / 2), im.width - W)); y = int(min(max(0, cy - H / 2), im.height - H))
        c = im.crop((x, y, x + W, y + H)); k = min(2.4, 3400 / W); c = c.resize((int(W * k), int(H * k)), Image.LANCZOS); prep(c).save(out / f"{n}.jpg", quality=92)
        J[n] = {"ar": W / H, "view": w / W, "lines": [[(a - x) / W, (b - x) / W, (v - y) / H] for a, b, v in lines], "cx": (cx - x) / W, "cy": (cy - y) / H}
    (out / "marks.json").write_text(json.dumps(J))
if __name__ == "__main__": main(*sys.argv[1:4])
