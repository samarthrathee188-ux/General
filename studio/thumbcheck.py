#!/usr/bin/env python3
"""Will this thumbnail and title survive a phone, and does it look like anything else on its shelf?

    python studio/thumbcheck.py thumb.jpg --title "The title"                    # reads thumb.json (written by packaging/lay.js) for the words
    python studio/thumbcheck.py thumb.jpg --title "..." --shelf shelf/           # and against the thumbnails it will sit beside
    python studio/thumbcheck.py --fetch "mariana trench" --out shelf/            # get that shelf: the real search results, no key
    python studio/thumbcheck.py --outliers shelf/                                # which of them beat their own channels? (about a minute)
    python studio/thumbcheck.py --feed a.jpg="Title A" --shelf shelf/ --out feed.png --seed 1    # a phone feed with ours among them

What it measures is whether a picture can be seen, read and told apart. It cannot know whether anybody will click.
"""
from __future__ import annotations
import argparse, json, random, re, sys, textwrap
from pathlib import Path

TILE, FEED = 168, 360                       # the small suggested tile, and a phone's home feed, in pixels
STOP = set("the a an of for to in on and or is are was were with your you my i this that it how what why who when they their he she his her at from by into".split())
VAGUE = re.compile(r"\b(shocking|insane|unbelievable|incredible|amazing|crazy|epic|ultimate|you won'?t believe|gone wrong|must see|mind[- ]?blowing)\b", re.I)


def words(t: str) -> list[str]:
    return re.findall(r"[\w'’]+(?:[.,]\d+)*", t.lower())


def load(p, w=None):
    import numpy as np
    from PIL import Image
    im = Image.open(p).convert("RGB")
    if abs(im.width / im.height - 4 / 3) < .05: im = im.crop((0, round(im.height * .125), im.width, round(im.height * .875)))   # YouTube's old letterbox
    if w: im = im.resize((w, round(w * 9 / 16)), Image.LANCZOS)
    return np.asarray(im).astype(float) / 255


def lum(a):
    import numpy as np
    return np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4) @ np.array([.2126, .7152, .0722])


def lab(a):
    import numpy as np
    x = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4) @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / np.array([.9505, 1, 1.089])
    f = np.where(x > .008856, np.cbrt(x), 7.787 * x + 16 / 116); return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def blur(c, r):
    """A soft blur of radius r pixels: a box, twice, with the edges held."""
    import numpy as np
    r = max(1, int(round(r))); k = 2 * r + 1
    for _ in range(2):
        for ax in (0, 1):
            q = np.cumsum(np.pad(c, [(r + 1, r) if i == ax else (0, 0) for i in (0, 1)], mode="edge"), axis=ax); n = c.shape[ax]
            c = (np.take(q, range(k, k + n), ax) - np.take(q, range(0, n), ax)) / k
    return c


def pull(a):
    """Where the eye is drawn by brightness and colour alone: difference between each place and its surroundings, at four sizes."""
    import numpy as np
    L = lab(a); s = np.zeros(L.shape[:2]); d = min(L.shape[:2])
    for r in (.012, .03, .06, .12): s += np.sqrt(sum((k * (blur(L[..., i], r * d) - blur(L[..., i], 4 * r * d))) ** 2 for i, k in enumerate((1, 1.3, 1.3))))
    return s / max(s.max(), 1e-9)


def stops(a, level=.5) -> list[tuple[float, float]]:
    """The separate things that shout, loudest first. Whatever differs from the picture's own edge-to-edge average in light or colour is one patch;
    a big round thing is one stop, not a ring of them. Brightness and colour only: it does not know what a face is. A hint, not a verdict."""
    import numpy as np
    L = blur3(lab(a), a.shape[1] * .022); d = np.sqrt((((L - np.median(L.reshape(-1, 3), 0)) * np.array([1, 1.3, 1.3])) ** 2).sum(-1)); h, w = d.shape; on = d > level * np.percentile(d, 99); out = []; seen = np.zeros_like(on)
    for j, i in zip(*np.nonzero(on)):
        if seen[j, i]: continue
        todo, k, best = [(j, i)], 0, (0, 0, 0); seen[j, i] = True
        while todo:
            y, x = todo.pop(); k += 1; best = max(best, (d[y, x], x, y))
            for v, u in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= v < h and 0 <= u < w and on[v, u] and not seen[v, u]: seen[v, u] = True; todo.append((v, u))
        if k > .004 * h * w: out.append((best[0] * k ** .5, round(float(best[1] / w), 2), round(float(best[2] / h), 2)))
    return [(x, y) for _, x, y in sorted(out, reverse=True)]


def blur3(L, r):
    import numpy as np
    return np.stack([blur(L[..., i], r) for i in range(3)], -1)


def measure(p, boxes=()):
    """boxes: [x, y, w, h] of the words, all as shares of the width (so the picture is .5625 high)."""
    import numpy as np
    a = load(p, 1280); Y = lum(a); g = load(p, 16); G = lum(g) ** (1 / 2.2); m = {"blur": float(G.std()), "crushed": float((Y < .0012).mean()), "clipped": 0.0}
    w = a.min(2) > .985
    for x, y, u, v in boxes: w[max(0, int(y * 1280)):int((y + v) * 1280), max(0, int(x * 1280)):int((x + u) * 1280)] = False      # white letters are meant to be white
    m["clipped"] = float(w.mean())
    m["stops"] = len(stops(load(p, 160)))
    lb = lab(load(p, 320)); c = np.hypot(lb[..., 1], lb[..., 2]); m["colour"] = float(np.percentile(c, 97)); m["hues"] = _hues(lb, c)
    if boxes:
        m["text_area"] = float(sum(b[2] * b[3] for b in boxes) / .5625); m["letter"] = float(max(b[3] for b in boxes) * TILE); r = []
        for x, y, w, h in boxes:
            z = Y[int(y * 1280):int((y + h) * 1280), int(max(0, x) * 1280):int((x + w) * 1280)].ravel(); hi, lo = np.percentile(z, 88), np.percentile(z, 12); r.append((max(hi, lo) + .05) / (min(hi, lo) + .05))
        m["contrast"] = float(min(r)); m["badge"] = any(x + w > .80 and y + h > .5625 * .84 for x, y, w, h in boxes); m["edge"] = any(x < .015 or y < .012 or x + w > .985 or y + h > .5625 - .012 for x, y, w, h in boxes)
    return m


def _hues(L, c):
    import numpy as np
    h = (np.degrees(np.arctan2(L[..., 2], L[..., 1])) + 360) % 360; k = c > 14; n = []
    if k.mean() < .02: return []
    H, _ = np.histogram(h[k], 12, (0, 360), weights=c[k]); H = H / H.sum(); return [int(i * 30) for i in np.argsort(-H) if H[i] > .15]


def shelf(d):
    return sorted(p for p in Path(d).glob("*.jpg"))


def unlike(p, others) -> float:
    """0 to 1: the share of the shelf that looks more like its own neighbours than ours looks like any of them (colour and light, seen small)."""
    import numpy as np
    f = lambda q: lab(load(q, 16)).reshape(-1); V = np.stack([f(q) for q in others]); d = lambda v, M: np.sort(np.sqrt(((M - v) ** 2).mean(1)))
    near = np.array([d(V[i], np.delete(V, i, 0))[:5].mean() for i in range(len(V))]); return float((near < d(f(p), V)[:5].mean()).mean())


def judge(m, title="", say=(), un=None) -> list[str]:
    bad = []; T = " ".join(say); n = len(words(T)); t = title.strip()
    if n > 4: bad.append(f"{n} words on the picture; three is plenty, four the most")
    if "letter" in m and m["letter"] < 14: bad.append(f"letters are {m['letter']:.0f} px high on a {TILE} px tile; 14 or more can be read")
    if m.get("contrast", 9) < 4.5: bad.append(f"words against their background: {m['contrast']:.1f} to 1; 4.5 is the floor")
    if m.get("badge"): bad.append("words run under YouTube's length badge, bottom right")
    if m.get("edge"): bad.append("words touch the edge")
    if m["blur"] < .15: bad.append(f"blurred, it is one grey field ({m['blur']:.2f}; .15 or more): more light on the hero, less behind it")
    if m.get("stops", 0) > 9: bad.append(f"{m['stops']} places shout for the eye; quieten all but a few")
    if m["crushed"] > .45: bad.append(f"{m['crushed']:.0%} of it is pure black: on a phone that is a hole")
    if m["clipped"] > .06: bad.append(f"{m['clipped']:.0%} is burnt white")
    if un is not None and un < .5: bad.append(f"it looks like the shelf: only {un:.0%} of the others blend in more")
    if t:
        if len(t) > 60: bad.append(f"title is {len(t)} characters; search cuts near 60")
        if len(words(t)) > 10: bad.append(f"title has {len(words(t))} words; short ones do better")
        same = (set(words(t)) & set(words(T))) - STOP
        if same: bad.append(f"title and picture both say '{', '.join(sorted(same))}'; one of them is wasted")
        if VAGUE.search(t + " " + T): bad.append(f"'{VAGUE.search(t + ' ' + T)[0]}' says nothing; name the thing")
        if sum(w.isupper() and len(w) > 2 for w in t.split()) > 1: bad.append("shouting in the title")
    return bad


def feed(ours, others, out, seed=0, n=9, dark=True):
    """Three columns like a tablet or desktop shelf, ours in a random place. Returns the place, counted from 1."""
    from PIL import Image, ImageDraw, ImageFont
    r = random.Random(seed); rows = r.sample(others, n - 1); at = r.randrange(n); rows.insert(at, ours); w, h = FEED, FEED * 9 // 16; gap, cap = 14, 62; C = 3; R = (n + C - 1) // C
    W = Image.new("RGB", (C * (w + gap) + gap, R * (h + cap + gap) + gap), "#0f0f0f" if dark else "#fff"); d = ImageDraw.Draw(W)
    try: f = ImageFont.truetype("DejaVuSans-Bold.ttf", 15)
    except OSError: f = ImageFont.load_default()
    for i, (p, t) in enumerate(rows):
        x, y = gap + (i % C) * (w + gap), gap + (i // C) * (h + cap + gap); W.paste(Image.fromarray((load(p, w)[:h] * 255).astype("uint8")), (x, y)); d.text((x + 2, y + h + 6), "\n".join(textwrap.wrap(t, 40)[:2]), font=f, fill="#f1f1f1" if dark else "#0f0f0f"); d.text((x + w - 24, y + 5), str(i + 1), font=f, fill="#fff", stroke_width=3, stroke_fill="#000")
    W.save(out); return at + 1


def fetch(query, out):
    import urllib.request
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ytscout")); import topics as T
    from concurrent.futures import ThreadPoolExecutor
    out = Path(out); out.mkdir(parents=True, exist_ok=True); rows = {r["id"]: r for r in T.search(query, "", 25) + T.search(query, T.YEAR, 25)}
    def get(i):
        for n in ("maxresdefault", "hqdefault"):
            try: (out / f"{i}.jpg").write_bytes(urllib.request.urlopen(urllib.request.Request(f"https://i.ytimg.com/vi/{i}/{n}.jpg", headers={"User-Agent": "Mozilla/5.0"}), timeout=15).read()); return 1
            except OSError: pass
        return 0
    with ThreadPoolExecutor(8) as ex: k = sum(ex.map(get, rows))
    (out / "shelf.json").write_text(json.dumps(rows)); print(f"{k} thumbnails in {out}")


def outliers(d, floor=30000):
    """Views against the channel's own ordinary film. A big channel's hit is its size; a small channel's hit is its idea."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ytscout")); import outliers as O
    from concurrent.futures import ThreadPoolExecutor
    f = Path(d) / "shelf.json"; J = json.loads(f.read_text()); V = [v for v in J.values() if v["views"] >= floor]
    def one(v):
        try: u = O.usual(v["channel_id"], v["id"])[0]
        except Exception: u = None       # a channel that will not load is left out, not guessed
        if u: v["usual"], v["times"] = u, round(v["views"] / u, 1)
    with ThreadPoolExecutor(12) as ex: list(ex.map(one, V))
    f.write_text(json.dumps(J)); R = sorted((v for v in V if v.get("times")), key=lambda v: -v["times"]); print(f"{len(R)} of {len(V)} could be compared")
    for v in R[:20]: print(f"{v['times']:>8}x  {v['views']:>11,}  usual {v['usual']:>9,.0f}  {v['channel'][:20]:<20}  {v['title'][:70]}")


def titles(d):
    j = Path(d) / "shelf.json"; return {i: r["title"] for i, r in json.loads(j.read_text()).items()} if j.is_file() else {}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("thumbs", nargs="*"); ap.add_argument("--title", default=""); ap.add_argument("--shelf"); ap.add_argument("--fetch"); ap.add_argument("--outliers"); ap.add_argument("--feed"); ap.add_argument("--out"); ap.add_argument("--seed", type=int, default=0); a = ap.parse_args(argv)
    if a.fetch: fetch(a.fetch, a.out); return 0
    if a.outliers: outliers(a.outliers); return 0
    S = shelf(a.shelf) if a.shelf else []
    if a.feed:
        p, _, t = a.feed.partition("="); N = titles(a.shelf); print("ours is number", feed((p, t), [(q, N.get(q.stem, "")) for q in S if N.get(q.stem)], a.out, a.seed)); return 0
    worst = 0
    for p in a.thumbs:
        j = Path(p).with_suffix(".json"); W = json.loads(j.read_text())["words"] if j.is_file() else []; m = measure(p, [w["box"] for w in W]); un = unlike(p, S) if S else None; b = judge(m, a.title, [w["say"] for w in W], un); worst |= bool(b)
        print(f"{'look' if b else 'ok  '} {Path(p).name}  " + "  ".join(f"{k} {v:.2f}" for k, v in m.items() if isinstance(v, float)) + (f"  unlike the shelf {un:.0%}" if S else "") + f"  stops {m['stops']}  hues {m['hues']}")
        for x in b: print("       -", x)
    return int(worst)


if __name__ == "__main__":
    raise SystemExit(main())
