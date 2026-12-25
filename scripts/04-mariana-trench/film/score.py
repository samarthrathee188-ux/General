"""Score and sound for the Mariana Trench film. Everything is placed from timing.json, so it follows the edit.

python score.py <timing.json> <vo.wav> <out.wav>

The hull hums and drops as the gauge falls. The theme is four notes going down, and the fifth is kept for the last handshake.
"""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "studio" / "scene3d" / "film"))
from synth import *

M = Mix(sys.argv[1], sys.argv[2]); mus, fx, amb = M.mus, M.fx, M.amb; add = M.add
THEME = (62, 60, 57, 53)
def at(l, k): return l["a"] + (l["b"] - l["a"]) * k          # a point inside a spoken line
def swell(t0, d, m, g, hi=900, pan=0): add(mus, strings(m, d, hi), t0, g, pan)
def drop(t, g=.16, pan=.2):                                   # one bead of water on steel
    q = T_(.5); f = 1500 + 900 * np.exp(-q * 60); add(fx, norm(np.sin(TAU * np.cumsum(f) / SR) * np.exp(-q * 22)) * np.minimum(q / .002, 1), t, g, pan)
def creak(t, g=.2, f=170, d=1.5):                             # steel under load: a slow stick and slip
    q = T_(d); rate = 24 + 30 * np.sin(np.pi * q / d) ** 2; p = np.cumsum(rate) / SR; tick = np.exp(-((p % 1) * 9)); body = np.sin(TAU * f * (1 + .05 * np.sin(q * 5)) * q) + .6 * np.sin(TAU * f * 2.71 * q)
    add(fx, norm(filt(tick * (body + .5 * noise(len(q))), 90, 1500)) * np.sin(np.pi * q / d) ** 1.5, t, g, -.25)
def bang(t, g=1.0, far=0):
    q = T_(4.2); f = (61, 118, 187, 263, 391, 552, 790); ring = sum(np.sin(TAU * k * q + i) * np.exp(-q * (1.0 + .42 * i)) / (1 + .55 * i) for i, k in enumerate(f))
    hit = filt(noise(len(q)), 60, 5200) * np.exp(-q * 34) * 2.2 + filt(noise(len(q)), 0, 240) * np.exp(-q * 7) * 1.4; y = norm(hit + 1.1 * ring) * np.minimum(q / .0012, 1) * np.minimum((4.2 - q) / .4, 1)
    add(fx, filt(y, 0, 300) if far else y, t, g); add(fx, low(34, 3.0, .5), t, .75 * g)
def whoosh(t, d=.7, g=.12, lo=200, hi=1800): q = T_(d); add(fx, norm(filt(noise(len(q)), lo, hi)) * np.sin(np.pi * q / d) ** 2, t - d * .5, g)
def breath(t, g=.05, out=1): d = 1.1 if out else .8; q = T_(d); add(fx, norm(filt(noise(len(q)), 500, 2600 if out else 3600)) * np.sin(np.pi * q / d) ** 1.4, t, g, -.1)

def hum(a, b, depth, g=.10):                                  # inside: the hull, the oxygen
    q = T_(b - a); f = 58 * 2 ** (-(depth / 6000) / 12); y = sum(np.sin(TAU * f * k * q + k + .25 * np.sin(q * .7 * k)) / k ** 1.3 for k in (1, 2, 3, 4, 6)) * (1 + .12 * np.sin(TAU * .43 * q))
    e = fade(q, b - a, .05, .05); add(amb, norm(y) * e, a, g); add(amb, norm(filt(noise(len(q)), 3000, 7000)) * e, a, .012, .3)
def water(a, b, g=.10, hi=380):
    q = T_(b - a); add(amb, norm(filt(noise(len(q)), 30, hi)) * (1 + .3 * np.sin(q * .9)) * fade(q, b - a, .08, .08), a, g, -.2); add(amb, norm(filt(noise(len(q)), 30, hi * 1.2)) * fade(q, b - a, .08, .08), a, g, .2)
def bubbles(a, b, n, g=.05):
    for t in np.sort(rg.uniform(a, b, n)): d = rg.uniform(.05, .13); q = T_(d); f0 = rg.uniform(300, 900); add(fx, np.sin(TAU * (f0 * q + f0 * 3 * q * q)) * np.sin(np.pi * q / d) ** 2, t, g * rg.uniform(.4, 1), rg.uniform(-.6, .6))

for i, b in enumerate(M.B):
    a, z, st, m, ls = b["t0"], b["t1"], b["set"], b.get("m", ""), b["lines"]; d0 = float(b.get("d0", 0)); L = [l for l in ls if l["text"]]; cams = {l.get("cam") for l in ls}
    if st == "ball": hum(a, z, d0)
    elif st in ("floor", "tunnel", "snow", "voice"): water(a, z, .055 if m != "top" else .10, 340 if m != "top" else 900)
    if st == "floor" and m == "window":
        if i == 0:
            hum(a, z, 35800, .07); add(fx, low(36, 3.4, .1), a + .02, .55); swell(a, z - a + 1.0, 38, .16, 420); swell(a + .5, z - a + .8, 45, .07, 600, .3)
            t = a + .78; add(mus, strings(88, 5.4, 4200), t, .060, .15); add(mus, strings(87, 5.4, 4200), t + .06, .034, -.2); add(fx, tock(420, .12), t, .12)
            for k, n in enumerate(THEME[:2]): add(mus, piano(n + 12, 4.0), at(L[1], .35) + k * .62, .17, .1)
    elif st == "floor" and m == "far":
        swell(a, z - a + .6, 41, .13, 500); swell(a + .2, z - a + .4, 57, .05, 900, -.3)
        for k, n in enumerate(THEME): add(mus, piano(n, 4.0), a + .45 + k * .86, .15, .15 * (-1) ** k)
    elif st == "floor" and m == "top":
        whoosh(a + .1, 1.2, .22, 120, 1400); bubbles(a, z, 46, .05)
        for n, g, p in ((50, .15, 0), (57, .09, -.3), (62, .08, .3), (66, .06, 0), (69, .05, .2)): swell(a, z - a + .25, n, g, 1900, p)
        add(mus, bell(86, 3), a + .3, .05, .4); add(mus, bell(90, 3), a + .8, .04, -.4)
    elif st == "floor" and not m:
        for l in L:
            if l.get("cam") == "eyes": swell(l["t0"], l["t1"] - l["t0"] + .4, 50, .12, 520); [add(mus, pizz(n, .8), l["a"] + k * .52, .11, .2) for k, n in enumerate((74, 73, 74, 70, 69))]
            if l.get("cam") == "away": whoosh(l["a"] + .5, 1.3, .10, 90, 600); whoosh(l["a"] + 1.9, 1.5, .07, 90, 500); add(mus, piano(57, 4), at(l, .55), .14, -.1); add(mus, piano(53, 4.5), at(l, .92), .14, .1)
            if l.get("cam") == "touch": pass
    elif st == "specimen":
        for k in range(int((z - a) / .46)): add(mus, pizz((50, 57, 62, 57, 53, 57, 62, 65)[k % 8] + (12 if k % 4 == 3 else 0), .6), a + .15 + k * .46, .15, .25 * (-1) ** k)
        add(fx, tock(1500, .06), a + .05, .22); my = next((l for l in L if l.get("do") == "myth"), None)
        if my: t = at(my, .62); add(fx, tock(700, .1), t, .35); add(fx, low(44, 2.2, .5), t, .60); M.hush(mus, t, z, .12, .05); add(fx, whoosh(at(my, .42), .4, .16, 600, 5000) or np.zeros(1, np.float32), 0, 0)
    elif st == "tunnel":
        fl = next((l for l in ls if l.get("cam") == "fill"), None); whoosh(a + .75, 1.0, .10, 90, 700); add(fx, low(52, 1.6, .9), a + 1.15, .60); [add(fx, tock(340 + 40 * (k % 3), .12), a + 1.45 + k * .31, .09, .1) for k in range(7)]; q = T_(1.4); add(fx, norm(sum(np.sin(TAU * f * q) * np.exp(-q * (3 + k)) for k, f in enumerate((142, 311, 505, 823)))) * np.minimum(q / .002, 1), a + 1.15, .32)
        if fl:
            t0, d = fl["t0"], z - fl["t0"]; q = T_(d); n = noise(len(q)); w = np.clip((q - d * .45) / (d * .27), 0, 1); y = filt(n, 300, 4200) * (1 - w) ** .5 + filt(n, 60, 420) * 1.6 * w; add(fx, norm(y) * np.minimum(q / .5, 1) * np.minimum((d - q) / .3, 1), t0, .26); bubbles(t0 + d * .62, z, 60, .06)
            add(mus, strings(50, d + 6, 700), t0, .10)
    elif st == "ball" and b.get("dying"):
        for k, n in enumerate(THEME): add(mus, strings(n, z - a - k * 1.5 + 1.2, 1500 - 300 * k), a + k * 1.55, .085, .25 * (-1) ** k); add(mus, piano(n, 4.2), a + k * 1.55, .13, .1)
        creak(z - 1.6, .12, 120)
    elif st == "ball" and "rack" in cams:
        swell(a, z - a + .3, 38, .13, 420); add(mus, piano(50, 4), a + 2.0, .13); add(mus, piano(57, 4), at(L[-1], .86), .15, .2); add(mus, piano(53, 4.5), at(L[-1], .86) + .55, .15, -.1); drop(a + 1.5, .10)
    hold = next((l for l in ls if l.get("cam") == "bang" and not l["text"]), None)
    if hold:
        t = hold["t0"] + (.40 if hold is not ls[0] else .62); M.hush(mus, a - .02, z + .02, 0, .03); M.hush(amb, t - 1.1, z, .16, .2); bang(t); creak(t + 3.1, .17, 150, 1.3); drop(t + 2.35, .13, -.3)
        if hold["t1"] - t > 9: [breath(t + 8.6, .08), breath(t + 10.3, .05, 0), drop(t + 6.8, .15)]

M.verb(mus, 2.8, 2.2, 160, 5200, .34); M.verb(fx, 1.7, 3.6, 120, 4200, .20)
M.finish(sys.argv[3])
