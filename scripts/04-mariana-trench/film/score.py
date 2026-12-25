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

def pads(a, z, notes, g=.07, hi=900, rel=.8):                 # a chord, spread across the room
    for k, n in enumerate(notes): add(mus, strings(n, z - a + rel, hi), a, 1.2 * g * (1.25 if k == 0 else 1), 0 if k == 0 else .38 * (-1) ** k)
def groove(a, z, seq, step, f=pizz, g=.12, d=.7, acc=4):      # a line of plucked notes that keeps the scene walking; None rests
    for k in range(int((z - a) / step)):
        n = seq[k % len(seq)]
        if n: add(mus, f(n, d), a + k * step, 1.55 * g * (1 if k % acc == 0 else .72), .25 * (-1) ** k)
def pulse(a, z, step=1.0, f=40, g=.20, d=.8):                 # a heart, or an engine
    for k in range(int((z - a) / step)): add(fx, low(f, d, .06), a + k * step, g)
def theme(t, step=.86, g=.15, up=0, rev=0, n=4, inst=None):
    for k, m in enumerate((THEME[::-1] if rev else THEME)[:n]): add(mus, (inst or piano)(m + up, 4.0), t + k * step, g, .15 * (-1) ** k)
def sea(a, z, g=.10):                                         # open water and wind, above the surface
    q = T_(z - a); n = noise(len(q)); w = .55 + .45 * np.sin(TAU * q / 5.3 + 1); e = fade(q, z - a, .25, .25); add(amb, norm(filt(n, 120, 1600)) * w * e, a, g, -.25); add(amb, norm(filt(noise(len(q)), 60, 700)) * (1.2 - w) * e, a, g, .25)
def room(a, z, f=100, g=.02): q = T_(z - a); add(amb, (np.sin(TAU * f * q) + .4 * np.sin(TAU * f * 2 * q) + .5 * norm(filt(noise(len(q)), 80, 900))) * fade(q, z - a, .15, .15), a, g)
def static(a, z, g=.06, v=None):                              # a voice you cannot make out, on a bad line
    q = T_(z - a); y = norm(filt(noise(len(q)), 700, 3000)) * .5
    if v is not None: y = y + norm(filt(np.sign(np.sin(TAU * np.cumsum(118 + 22 * np.sin(q * 5.1) + 12 * np.sin(q * 13)) / SR)), 420, 2300)) * np.clip(np.sin(q * 21) * np.sin(q * 5.7) + .25, 0, 1) * v(q)
    add(fx, y * fade(q, z - a, .03, .03), a, g)
def shot(a, z, g=.12):                                        # tons of steel shot, pouring
    q = T_(z - a); n = noise(len(q)) * (rg.random(len(q)) < .02); add(fx, norm(filt(n, 900, 7500)) * fade(q, z - a, .4, .8), a, g); add(fx, norm(filt(noise(len(q)), 60, 400)) * fade(q, z - a, .5, .9), a, g * .8)
def glass(t, g=.2):
    q = T_(1.6); add(fx, norm(sum(np.sin(TAU * f * q + i) * np.exp(-q * (5 + 2 * i)) for i, f in enumerate((2210, 3170, 4480, 6020))) + filt(noise(len(q)), 2500, 9000) * np.exp(-q * 40)) * np.minimum(q / .001, 1), t, g, -.2)
def click(t, g=.15, f=1900): add(fx, tock(f, .05), t, g)
def beep(t, f=1150, d=.22, g=.05): q = T_(d); add(fx, np.sin(TAU * f * q) * fade(q, d, .006, .02), t, g)

for i, b in enumerate(M.B):
    a, z, st, m, ls = b["t0"], b["t1"], b["set"], b.get("m", ""), b["lines"]; d0 = float(b.get("d0", 0)); L = [l for l in ls if l["text"]]; cams = {l.get("cam") for l in ls}; ch = b["chapter"]; D = z - a
    by = lambda c, k=0: [l for l in ls if l.get("cam") == c][k]
    if st == "ball" and not b.get("mute"): hum(a, z, d0)
    elif st in ("floor", "tunnel", "jamieson", "cukes", "dent") and m not in ("mirror",): water(a, z, .055 if m != "top" else .10, 340 if m != "top" else 900)
    if st == "floor" and m == "settle":                        # mud: a low roll, coming towards you
        dn = b.get("down"); q = T_(D); e = np.minimum(q / (.95 if dn else 1.6), 1) ** 2 * np.minimum((D - q) / .8, 1); add(fx, norm(filt(noise(len(q)), 35, 480)) * e * (1 + .4 * np.sin(q * 2.3)), a, .20, -.2); add(fx, norm(filt(noise(len(q)), 300, 1700)) * e, a, .045, .3)
        if dn: add(fx, low(30, 2.6, .05), a + .95, .60); add(fx, low(52, .9, .3), a + .95, .30); creak(a + 1.5, .13, 104, 1.6); bubbles(a + 1, z, 26, .03)
    elif st == "floor" and m == "pane" and b.get("milk"):      # a hand on wet glass, and nothing to hear outside
        hum(a, z, 35800, .055); q = T_(D); add(fx, norm(filt(noise(len(q)), 60, 700)) * fade(q, D, .5, .5) * (1 + .3 * np.sin(q * 2)), a, .05)
        if b.get("wipe"):
            for k in range(int(max(0, D - 1.0) / .75)): q = T_(.42); f = 640 + 260 * np.sin(np.pi * q / .42) + 40 * (k % 2); add(fx, norm(filt(np.sin(TAU * np.cumsum(f) / SR) + .7 * noise(len(q)), 400, 2600)) * np.sin(np.pi * q / .42) ** 2, a + .7 + k * .75, .035, -.3)
            breath(a + .3, .05); breath(a + 1.9, .04, 0)
    elif st == "floor" and m == "alone":                       # and then smaller, and smaller
        q = T_(D); water(a, z, .06); pads(a, a + D * .72, (38, 50, 57, 62, 66), .075, 1500, 2.0); [add(mus, piano(n, 6.0), a + .6 + k * 1.7, .13, .2 * (-1) ** k) for k, n in enumerate((62, 60, 57, 53))]; add(mus, bell(86, 5), at(L[-1], .1), .05, .3); add(mus, strings(88, z - L[-1]["t0"] + 1.5, 4200), L[-1]["t0"], .035, .15)
    elif st == "floor" and m == "window":
        hum(a, z, 35800, .07); t = a + .78 if i == 0 else L[1]["t0"]
        if i == 0: add(fx, low(36, 3.4, .1), a + .02, .55)
        swell(a, D + 1.0, 38, .16, 420); swell(a + .5, D + .8, 45, .07, 600, .3)
        add(mus, strings(88, 5.4, 4200), t, .060, .15); add(mus, strings(87, 5.4, 4200), t + .06, .034, -.2); add(fx, tock(420, .12), t, .12)
        for k, n in enumerate(THEME[:2]): add(mus, piano(n + 12, 4.0), at(L[1], .35) + k * .62, .17, .1)
    elif st == "floor" and m == "far":
        swell(a, D + .6, 41, .13, 500); swell(a + .2, D + .4, 57, .05, 900, -.3); theme(a + .45, .86)
        if ch == "What broke" and d0 > 31800: pads(a + 3.4, z, (43, 50, 58), .07, 700); creak(z - 1.6, .12, 104)
    elif st == "floor" and m == "top":
        rev = b.get("rev"); whoosh(a + .1, 1.2, .22 if not rev else .14, 120, 1400); bubbles(a, z, 46, .05)
        for n, g, p in ((50, .15, 0), (57, .09, -.3), (62, .08, .3), (66, .06, 0), (69, .05, .2)): swell(a, D + (.25 if not rev else .9), n, g, 1900, p)
        add(mus, bell(86, 3), a + .3, .05, .4); add(mus, bell(90, 3), a + .8, .04, -.4)
        if rev: theme(a + .5, .62, .12, 12, 1)
    elif st == "floor" and m == "pane":                        # the snow: high, slow, wide
        pads(a, z + 1.2, (53, 60, 64, 71), .055, 1600); [add(mus, bell(n, 3.4), a + .5 + k * .52, .045, .5 * (-1) ** k) for k, n in enumerate((83, 88, 84, 91, 86, 95, 88))]
    elif st == "floor" and m == "out":
        pads(a, z, (53, 60, 65, 71), .065, 1800); [add(mus, bell(n, 3.4), a + .2 + k * .47, .046, .6 * (-1) ** k) for k, n in enumerate((95, 88, 91, 84, 89, 83, 86, 79, 84, 77, 81, 76, 79, 72))]; bubbles(a, z, 18, .02)
    elif st == "floor" and m == "ping":                        # a sound goes down, and is not answered
        t = a + 1.4; q = T_(5.0)
        for k in range(4): add(fx, np.sin(TAU * 1480 * q) * np.exp(-q * 3.2) * np.minimum(q / .004, 1), t + k * .42, .17 * .72 ** k, .1 * (-1) ** k)
        for k in range(1, 6): add(fx, filt(np.sin(TAU * 1480 * q) * np.exp(-q * 4) * np.minimum(q / .03, 1), 0, 2600 / k), t + k * .95, .10 * .52 ** k, .4 * (-1) ** k)
        swell(a, 2.6, 38, .10, 420)
    elif st == "floor" and m == "lift":
        shot(a + .2, z - .1, .17); add(fx, low(33, 3.4, .1), a + .3, .5); pads(a, z + .8, (43, 50, 59, 62, 67), .09, 1500); whoosh(a + 2.2, 2.6, .16, 60, 700)
    elif st == "floor" and m == "split":
        half = z - D * .5; [add(mus, pizz(n, .8), a + .3 + k * .52, .10, -.7) for k, n in enumerate((74, 73, 74, 70, 69))]; q = T_(D); add(fx, norm(filt(noise(len(q)), 200, 1500)) * fade(q, D, .4, .8), a, .035, .75); swell(a, D, 38, .08, 420); add(mus, piano(57, 4), at(L[-1], .45), .13, -.4); add(mus, piano(53, 4.5), at(L[-1], .92), .14, -.4)
    elif st == "floor" and m == "mirror":                      # the lamp goes off, and the window looks back
        hum(a, z, 35800, .08); click(a + .15, .22, 900); pads(a + .4, z + .3, (50, 57, 62), .08, 900); add(mus, strings(74, D, 1800), a + .5, .035, .2)
    elif st == "ball" and "shake" in cams:                     # the fifth note of the theme has been kept for this
        t = a + 1.25; q = T_(.5); [add(fx, norm(filt(noise(int(.55 * SR)), 300, 3200)) * np.hanning(int(.55 * SR)), a + .25 + k * .38, .06, .3 * (-1) ** k) for k in range(2)]; add(fx, norm(filt(noise(len(q)), 90, 1700)) * np.exp(-q * 18), t, .26); add(fx, low(62, .6, .1), t, .24)
        for k in range(4): add(fx, norm(filt(noise(int(.24 * SR)), 150, 1500)) * np.hanning(int(.24 * SR)), t + .16 + k * .54, .045 * .8 ** k, .1)
        g = by("grip"); pads(a, g["t0"] + .4, (50, 57, 62, 65), .085, 1200); e = at(g, .86); [add(mus, piano(n, 5.0), t + .4 + k * (e - t - .4) / 4, .17, .12 * (-1) ** k) for k, n in enumerate(THEME)]; add(mus, piano(50, 6.0), e, .24); add(mus, piano(38, 6.0), e, .18); pads(g["t0"], z + 1.8, (38, 50, 57, 62, 66), .105, 1700)
    elif st == "floor" and "star" in cams:                     # one light, a very long way up, coming down to us
        for k, (n, g, hi) in enumerate(((38, .13, 400), (50, .10, 700), (57, .075, 1000), (62, .065, 1400), (66, .055, 1900), (69, .045, 2400))): swell(a + k * 1.35, D - k * 1.35 + .5, n, g, hi, .3 * (-1) ** k)
        add(mus, bell(93, 4), a + .4, .045, .2); [add(mus, bell(n, 3), a + 6.2 + k * .8, .035, .4 * (-1) ** k) for k, n in enumerate((81, 86, 90, 93))]
    elif st == "floor" and b.get("again"):                     # the milk: the sea goes, the hull goes, and there is only his voice
        k = next(l for l in ls if l.get("cam") == "milk"); hum(a, k["t0"] + .6, 35800, .06); swell(a, k["t0"] - a + .8, 38, .11, 420); [add(mus, pizz(n, .8), a + .5 + j * .52, .09, .1) for j, n in enumerate((74, 73, 74, 70))]
        q = T_(3.6); add(fx, norm(filt(noise(len(q)), 40, 520)) * np.sin(np.pi * q / 3.6) ** 1.4, k["t0"] - .5, .30); M.hush(amb, k["t0"] + 1.2, z, .10, 1.4)
    elif st == "floor" and not m:
        if cams == {"stare"}: add(mus, piano(THEME[2], 5), at(L[0], .6), .19)
        for l in L:
            c = l.get("cam")
            if c in ("eyes", "stare", "up"): swell(l["t0"], l["t1"] - l["t0"] + .4, 50 if c != "stare" else 53, .11, 520); [add(mus, pizz(n, .8), l["a"] + k * .52, .11, .2) for k, n in enumerate((74, 73, 74, 70, 69) if c != "stare" else (77, 76, 77, 74, 72))]
            if c == "stare": add(mus, strings(88, l["t1"] - l["t0"], 4200), l["t0"], .035, .15)
            if c == "away": whoosh(l["a"] + .5, 1.3, .10, 90, 600); whoosh(l["a"] + 1.9, 1.5, .07, 90, 500); add(mus, piano(57, 4), at(l, .55), .14, -.1); add(mus, piano(53, 4.5), at(l, .92), .14, .1)
        if "touch" in cams: add(fx, low(30, 2.4, .02), a + 1.15, .46); q = T_(3.2); add(fx, norm(filt(noise(len(q)), 40, 420)) * np.sin(np.pi * q / 3.2) ** 1.2, a + 1.1, .16)
    elif st == "specimen":
        for k in range(int(D / .46)): add(mus, pizz((50, 57, 62, 57, 53, 57, 62, 65)[k % 8] + (12 if k % 4 == 3 else 0), .6), a + .15 + k * .46, .15, .25 * (-1) ** k)
        add(fx, tock(1500, .06), a + .05, .22); my = next((l for l in L if l.get("do") == "myth"), None)
        if my and not b.get("hunt"): t = at(my, .62); add(fx, tock(700, .1), t, .35); add(fx, low(44, 2.2, .5), t, .60); M.hush(mus, t, z, .12, .05)
        elif my: add(fx, tock(700, .1), at(my, .42), .22)
    elif st == "tunnel" and b.get("up") and len(L) == 1: glass(a + .15, .20); creak(a + .5, .12, 190, 1.0); add(mus, piano(THEME[1], 5), at(L[0], .72), .19)
    elif st == "tunnel" and b.get("up"):
        c = by("crack"); glass(a + .25, .20); creak(a + .7, .15, 190, 1.2); swell(a, D + .4, 38, .13, 420); add(mus, strings(75, 4.0, 2400), a + .2, .045, .2); glass(at(by("crack", 1), .30), .09); bubbles(a, z, 24, .03)
        l = by("climb"); [add(fx, tock(230 + 30 * (k % 2), .14), l["t0"] + .1 + k * .34, .20, .2 * (-1) ** k) for k in range(int((z - l["t0"]) / .34))]; theme(l["t0"] - 4.4, .9, .13)
    elif st == "tunnel":
        fl = next((l for l in ls if l.get("cam") == "fill"), None); whoosh(a + .75, 1.0, .10, 90, 700); add(fx, low(52, 1.6, .9), a + 1.15, .60); [add(fx, tock(340 + 40 * (k % 3), .12), a + 1.45 + k * .31, .09, .1) for k in range(7)]; q = T_(1.4); add(fx, norm(sum(np.sin(TAU * f * q) * np.exp(-q * (3 + k)) for k, f in enumerate((142, 311, 505, 823)))) * np.minimum(q / .002, 1), a + 1.15, .32)
        if fl:
            t0, d = fl["t0"], z - fl["t0"]; q = T_(d); n = noise(len(q)); w = np.clip((q - d * .45) / (d * .27), 0, 1); y = filt(n, 300, 4200) * (1 - w) ** .5 + filt(n, 60, 420) * 1.6 * w; add(fx, norm(y) * np.minimum(q / .5, 1) * np.minimum((d - q) / .3, 1), t0, .26); bubbles(t0 + d * .62, z, 60, .06)
            add(mus, strings(50, d + 6, 700), t0, .10)
    elif st == "ball" and float(b.get("dying", 0)) > 0:
        for k, n in enumerate(THEME): add(mus, strings(n, D - k * 1.5 + 1.2, 1500 - 300 * k), a + k * 1.55, .085, .25 * (-1) ** k); add(mus, piano(n, 4.2), a + k * 1.55, .13, .1)
        creak(z - 1.6, .12, 120)
    elif st == "ball" and b.get("dying"):                      # and the light comes back
        for k, n in enumerate(THEME[::-1]): add(mus, strings(n, D - k * .8 + 1.4, 700 + 350 * k), a + k * .85, .085, .25 * (-1) ** k); add(mus, piano(n, 4.2), a + k * .85, .13, .1)
    elif st == "ball" and "rack" in cams:
        swell(a, D + .3, 38, .13, 420); add(mus, piano(50, 4), a + 2.0, .13); add(mus, piano(57, 4), at(L[-1], .86), .15, .2); add(mus, piano(53, 4.5), at(L[-1], .86) + .55, .15, -.1); drop(a + 1.5, .10)
    elif st == "ball" and b.get("mute"): add(fx, low(31, 2.2, .02), a + .35, .34)   # their faces when it broke, and no sound but this
    elif st == "ball" and "release" in cams:                   # the choice
        r = by("look"); pads(a, r["t0"], (38, 45, 53), .085, 560); pulse(a + .2, r["t0"] - .1, 1.05, 42, .20); add(mus, strings(77, 7.5, 2600), a + .8, .030, .3); M.hush(mus, r["t0"], r["t1"], .25, .15); breath(r["t0"] + .5, .06)
        t = r["t1"]; pads(t, z + .6, (46, 53, 62, 65), .085, 1100); theme(at(ls[-1], .15), .92, .14)
    elif st == "ball" and "phone" in cams:
        p = by("phone"); pads(a, z, (50, 57, 65), .06, 800); q = T_(.3); add(fx, norm(filt(noise(len(q)), 90, 1200)) * np.exp(-q * 20), a + .9, .12); click(at(p, .55), .16, 1300); click(at(p, .55) + .16, .10, 900); static(by("phone", 1)["a"] - .35, z, .018); add(mus, strings(74, 5, 1800), by("phone", 1)["t0"], .035, .2)
    elif st == "ball" and "photo" in cams:
        groove(a, z, (62, 69, 74, 69, 65, 69, 74, 77), .30, g=.10)
        for t in (L[0]["a"] + .55, L[1]["a"] + .62): click(t - .03, .26, 2300); q = T_(1.1); add(fx, norm(filt(noise(len(q)), 1500, 8000)) * np.exp(-q * 14), t, .16); add(fx, np.sin(TAU * np.cumsum(2400 + 5200 * q / 1.1) / SR) * np.sin(np.pi * q / 1.1) ** 2, t + .15, .008)
    elif st == "ball" and "bars" in cams:
        t = by("bars")["t0"] + 1.2; groove(a, z, (50, None, 57, 62, None, 57, 53, None) if d0 < 20000 else (53, None, 60, 65, None, 60, 57, None), .34, g=.11); q = T_(.9); add(fx, norm(filt(noise(len(q)) * (rg.random(len(q)) < .05), 1800, 8000)) * np.sin(np.pi * q / .9) ** 2, t, .06, .2); swell(a, D + .3, 38 if d0 < 20000 else 41, .09, 420)
    elif st == "ball" and "cold" in cams:
        swell(a, D + .4, 37, .13, 420); swell(a + .3, D, 44, .06, 700, .3); [breath(a + .8 + k * 1.7, .05) for k in range(3)]; t = by("leak")["t0"]; creak(t + .2, .20, 150, 1.6); creak(t + 1.6, .15, 212, 1.1); q = T_(2.2); add(fx, norm(filt(noise(len(q)), 3200, 9000)) * fade(q, 2.2, .08, .25), at(by("leak"), .42), .06, .2); [drop(at(by("leak"), .42) + 2.3 + k * .62, .13, .2) for k in range(3)]
    elif st == "ball" and "high" in cams:                      # past the record, and nothing to do but listen
        d = by("dials"); swell(a, D + .4, 36, .12, 420); groove(a, d["t0"], (48, None, 55, None, 51, None, 55, None), .43, g=.10); [click(d["t0"] + k * .5, .10, 1500) for k in range(int((d["t1"] - d["t0"]) / .5))]; add(fx, low(40, 2.6, .1), at(d, .62), .50); pads(by("two")["t0"], by("two", -1)["t1"], (36, 43, 51, 55), .075, 700); h = by("high"); M.hush(mus, h["t0"], z + .1, .25, .7); q = T_(h["t1"] - h["t0"]); add(fx, norm(filt(noise(len(q)), 3400, 9500)) * fade(q, len(q) / SR, .5, .3), h["t0"], .040, .25); drop(h["t0"] + 3.6, .13)
    elif st == "ball" and "listen" in cams: M.hush(amb, a, z, .45, .3); creak(z - 1.25, .08, 98, 1.1); drop(a + .5, .09, .3)
    elif st == "ball" and ch == "What broke" and "dials" in cams:
        d = by("dials"); swell(d["t0"], z - d["t0"] + .3, 37, .12, 420); [click(d["t0"] + .25 + k * .58, .11, 1500 + 120 * (k % 3)) for k in range(int((d["t1"] - d["t0"]) / .58))]; add(mus, strings(74, z - d["t0"], 2400), d["t0"], .032, .3); add(mus, strings(75, z - by("two")["t0"], 2400), by("two")["t0"], .030, -.3)
    elif st == "ball" and "piccard" in cams and len(L) > 1:
        swell(a, D + .3, 50, .10, 620); [add(mus, piano(n, 4.2), a + .3 + k * 1.1, .12, .15 * (-1) ** k) for k, n in enumerate((65, 64, 60, 57, 62, 60, 57, 53))]
    elif st == "ball" and "bang" not in cams:                  # the two of them, sinking
        swell(a, D + .5, 38, .11, 420); swell(a + .3, D, 45, .055, 640, .3); [add(mus, piano(n, 4.2), a + .5 + k * 1.35, .11, .15 * (-1) ** k) for k, n in enumerate((62, 57, 60, 53, 57, 50)) if k * 1.35 < D - 1.2]
    elif st == "yard":                                         # a job, and a joke, and then the pieces
        l, p = by("list"), by("pile"); groove(a, p["t0"] - .1, (38, 50, 57, 50, 41, 53, 57, 53), .30, g=.13); [add(fx, shaker(), a + .15 + k * .30, .035, .3) for k in range(int((p["t0"] - a) / .30))]; room(a, z, 60, .012)
        [add(fx, norm(filt(noise(int(.09 * SR)), 1800, 8000)) * np.hanning(int(.09 * SR)), at(l, .12) + k * .07, .06, .2) for k in range(int((by("list", 1)["t0"] - at(l, .12) - .6) / .07))]
        for t in np.arange(a, z, 2.99): q = T_(1.4); add(fx, norm(filt(noise(len(q)) * (rg.random(len(q)) < .15), 2200, 9000)) * fade(q, 1.4, .05, .2), t, .030, -.5)
        t = p["t0"]; add(fx, low(40, 2.4, .5), t + .05, .45); add(fx, tock(210, .3), t + .05, .3); swell(t, z - t + .4, 38, .12, 420); groove(at(p, .45), z, (50, None, 49, None, 48, None, 47, None), .36, g=.13)
    elif st == "tank":
        groove(a, z, (62, 69, 74, 69, 60, 67, 72, 67, 58, 65, 70, 65, 57, 64, 69, 64), .27, g=.105, d=.6); pads(a, z, (46, 53, 62), .05, 900); bubbles(a, z, 40, .035); sk, dr = by("shot"), by("drop"); shot(sk["a"], sk["a"] + 2.0, .09); shot(dr["a"] + .3, dr["a"] + 1.7, .12); [add(mus, bell(n, 2.5), dr["a"] + .9 + k * .24, .05, .3) for k, n in enumerate((74, 78, 81, 86))]
        [click(l_, .12, 1700) for l_ in (at(by("sink", 1), .13), at(by("sink", 1), .72))]
    elif st == "deck" and not b.get("wet"):
        sea(a, z, .10); f, t, w = by("fuse"), by("throw"), by("wait"); groove(a, t["t0"] + 1.1, (38, None, 45, 50, 38, None, 44, 50), .28, g=.13); q = T_(t["t0"] + .9 - f["a"] - 1); add(fx, norm(filt(noise(len(q)), 2600, 9500)) * (.7 + .3 * np.sin(q * 40)) * fade(q, len(q) / SR, .1, .1), f["a"] + 1, .05)
        whoosh(t["t0"] + 1.25, .6, .16, 300, 2200); u = t["t0"] + 1.15 + 1.62; q = T_(.7); add(fx, norm(filt(noise(len(q)), 300, 4000)) * np.exp(-q * 9), u, .10, .3); u = t["t0"] + 1.15 + 2.65; bang(u, .55, 1); q = T_(2.6); add(fx, norm(filt(noise(len(q)), 150, 3800)) * np.exp(-q * 1.7) * np.minimum(q / .05, 1), u, .24, .3)
        [click(w["t0"] + .1 + k * .5, .13, 2100) for k in range(int((w["t1"] - w["t0"]) / .5))]; [click(by("wait", 1)["t0"] + .1 + k * .5, .08, 2100) for k in range(int((z - by("wait", 1)["t0"]) / .5))]; swell(t["t0"] + 4.2, z - t["t0"] - 4.0, 38, .09, 420)
    elif st == "deck":                                         # out, wet, alive, and a long way from anybody
        sea(a, z, .11); pads(a, z, (50, 57, 62, 66), .075, 1300); [add(fx, tock(2600, .03), by("teeth")["t0"] + .3 + k * .075, .035 * (k % 9 < 6), .2) for k in range(int((by("float")["t0"] - a) / .075) - 6)]; [add(mus, piano(n, 4.5), by("float")["t0"] + .3 + k * 1.05, .12, .2 * (-1) ** k) for k, n in enumerate((62, 66, 69, 64, 62, 57))]
    elif st == "chart":
        room(a, z, 60, .010); groove(a, z, (50, 57, 62, 57, 53, 60, 65, 60), .34, g=.11); swell(a, D + .4, 38, .08, 420); q = T_(1.15); t = at(L[0], .36); add(fx, norm(filt(noise(len(q)), 1500, 6000)) * (.6 + .4 * np.sin(q * 34)) * fade(q, 1.15, .02, .05), t, .11, .1); click(at(L[1], .42), .2, 700)
    elif st == "sputnik": pads(a, z + .4, (45, 52, 59, 64), .06, 1500); [beep(a + .5 + k * .59, 1480, .28, .030) for k in range(int((z - a - .6) / .59))]
    elif st == "quote":
        l = next(l for l in ls if l.get("q")); W = l["q"].split(); t0 = at(l, float(b.get("at", .12))); w = (l["b"] - t0) / len(W); r = np.random.default_rng(3); [click(t0 + k * w + j * w / 4 + .02 * r.random(), .13, 1200 + 500 * r.random()) for k in range(len(W)) for j in range(4)]
        swell(a, D, 38, .15, 420); add(mus, strings(62, D, 900), a, .055, .2)
        if b.get("bg") in ("sea", "dusk"): sea(a, z, .09)
        elif b.get("bg"): q = T_(D); add(fx, norm(filt(noise(len(q)), 40, 520)) * fade(q, D, .4, .5) * (1 + .4 * np.sin(q * 1.7)), a, .10)
        if b.get("mark"): add(mus, bell(93, 1.6), l["b"] + .1, .05, .4); whoosh(l["b"] + .15, .4, .12, 600, 4000); M.hush(mus, l["b"] + .3, z, 0, .1)
    elif st == "radio":                                        # a voice, and then the place where it was
        c = by("cloth"); u = c["a"] + (c["b"] - c["a"]) * .72; d = c["b"] - .05; static(a, d + .1, .085, lambda q: np.clip(1 - (a + q - u) / max(.05, d - u), 0, 1) ** .7); click(d, .20, 600); sea(d, z, .035); room(a, z, 60, .016); add(mus, piano(57, 5), by("sea")["t0"] + .3, .12); add(mus, piano(53, 5.5), at(by("sea"), .8), .13)
    elif st == "voice" and b.get("ship"):                      # and somebody hears
        static(a, z, .045, lambda q: np.minimum(q / .3, 1)); room(a, z, 60, .014); sea(a, z, .03); pads(a + .2, z + 1.0, (50, 57, 62, 66, 69), .085, 1700); [add(mus, piano(n, 4.5), a + .45 + k * .28, .13, .2 * (-1) ** k) for k, n in enumerate((62, 66, 69, 74))]
    elif st == "voice":                                        # seven seconds, seven notes, going up
        c = next(l for l in ls if l.get("count")); s_ = (c["t1"] - c["t0"]) / 7; water(a, z, .05); q = T_(c["t1"] - c["t0"]); add(fx, norm(filt(noise(len(q)), 200, 2600)) * (q / q[-1]) ** 2, c["t0"], .12); swell(a, D + .4, 38, .12, 500)
        for k, n in enumerate((62, 64, 65, 69, 70, 72, 73)): t = c["t0"] + k * s_; add(mus, piano(n, 3.0), t, .15, .2 * (-1) ** k); add(mus, bell(n + 12, 2.4), t, .045, -.2 * (-1) ** k); swell(t, c["t1"] - t + .3, n - 12, .028, 900 + 260 * k, .3 * (-1) ** k); add(fx, low(46 + 4 * k, .7, .05), t, .20)
    elif st == "scale":                                        # the weight
        w, c, f = by("wall"), by("coin"), by("foot"); swell(a, c["t0"] - a + .4, 38, .12, 420); [add(fx, tock(320, .3), at(w, k), .30) for k in (.16, .74)]; [add(fx, low(50, 1.2, .3), at(w, k), .25) for k in (.16, .74)]; groove(a + .3, c["t0"], (38, None, 38, None, 41, None, 40, None), .40, g=.10)
        for k, n in enumerate((38, 45, 51, 57, 63)): swell(c["t0"] + k * 1.1, f["a"] + (f["b"] - f["a"]) * .42 - c["t0"] - k * 1.1, n, .055 + .012 * k, 500 + 300 * k, .3 * (-1) ** k)
        t = f["a"] + (f["b"] - f["a"]) * .42; whoosh(t - .25, .6, .22, 80, 900); add(fx, low(30, 2.6, .8), t, .95); add(fx, tock(260, .3), t, .5); M.hush(mus, t, t + .75, 0, .03); [add(mus, pizz(n, .9), t + 1.0 + k * .32, .17, .2 * (-1) ** k) for k, n in enumerate((38, 45, 41, 45, 38, 45, 33)) if t + 1.0 + k * .32 < z - .2]
    elif st == "house60":                                      # polished floors
        n_ = by("news"); room(a, n_["t0"], 60, .010); pads(a, by("ask")["t0"], (50, 57, 62, 66), .085, 1500); pads(by("ask")["t0"], by("walsh")["t0"], (55, 59, 62, 67), .075, 1500); pads(by("walsh")["t0"], n_["t0"], (45, 57, 61, 64), .075, 1500); groove(a, n_["t0"], (62, None, 66, None, 69, None, 66, None), .36, g=.09)
        swell(n_["t0"], z - n_["t0"], 38, .10, 420); q = T_(.5); add(fx, norm(filt(noise(len(q)), 1200, 7000)) * np.exp(-q * 11), n_["t0"] + .05, .12); [(whoosh(l["b"] + .08, .35, .14, 500, 4500), add(fx, low(44, 1.6, .5), l["b"] + .10, .42)) for l in ls if l.get("cam") == "news"]
    elif st == "gaugewrong" and b.get("recap"): swell(a, D + 6.5, 38, .10, 420); [click(a + .2 + k * .5, .09, 1500) for k in range(int(D / .5))]; add(mus, piano(THEME[0], 5), at(L[0], .72), .19); add(fx, low(44, 1.8, .4), at(L[0], .72), .36)
    elif st == "gaugewrong": swell(a, D, 38, .10, 420); [click(a + .2 + k * .5, .09, 1500) for k in range(int(D / .5))]; t = at(L[1], .72); q = T_(.9); add(fx, np.sin(TAU * np.cumsum(420 - 190 * q / .9) / SR) * np.sin(np.pi * q / .9), t, .06); add(fx, low(44, 1.8, .4), t + .88, .42); groove(a, t, (50, None, 53, None, 57, None, 53, None), .43, g=.09)
    elif st == "cradle" and m == "lost": water(a, z, .05); swell(a, D + .6, 38, .13, 420); swell(a + .4, D, 45, .06, 600, .3); add(mus, bell(62, 6.0), a + .8, .10); add(mus, bell(62, 6.0), a + 4.0, .06)
    elif st == "cradle" and b.get("years"): sea(a, z, .025); [click(a + .15 + D * (1 - (1 - k / 22) ** 1.6), .10, 1300 + 200 * (k % 2)) for k in range(22)]; pads(a, z + .4, (41, 48, 57), .075, 900); theme(a + .4, 1.05, .14)
    elif st == "cradle": sea(a, z, .045); swell(a, D + .3, 43, .14, 500); [add(mus, piano(n, 4.2), a + .4 + k * 1.2, .11, .15 * (-1) ** k) for k, n in enumerate((62, 58, 55, 58))]
    elif st == "dent":
        o, r, f = by("moon"), by("robot"), by("fill"); M.hush(amb, a, r["t0"], .0, .05); pads(a, r["t0"] + .3, (50, 57, 64, 69), .08, 1900); beep(a + .25, 2475, .20, .022); beep(r["t0"] - .35, 2525, .20, .022); q = T_(r["t1"] - r["t0"]); add(fx, (np.sin(TAU * np.cumsum(210 + 60 * np.sin(q * 1.6)) / SR) + .4 * np.sin(TAU * np.cumsum(420 + 120 * np.sin(q * 1.6)) / SR)) * fade(q, len(q) / SR, .2, .2), r["t0"], .018, .3); groove(r["t0"], f["t0"], (50, 57, 50, 60, 50, 57, 50, 62), .22, g=.08, d=.4); swell(f["t0"], z - f["t0"] + .6, 38, .13, 420); add(mus, piano(53, 5), at(f, .8), .15)
    elif st == "cameron" and "sub" in cams:                    # a modern engine under it, that stops when there is nothing there
        e = by("empty"); u = e["a"] + (e["b"] - e["a"]) * .45; water(a, z, .05); groove(a, u, (38, 38, 50, 38, 41, 38, 50, 45), .20, stac, .12, .24); pads(a, u, (38, 45, 50), .06, 700); [add(fx, shaker(.07), a + .1 + k * .2, .028, .3) for k in range(int((u - a) / .2))]; h = by("hat"); hum(h["t0"], h["t1"], 20000, .06); [breath(h["t0"] + .8 + k * 2.1, .045) for k in range(3)]; M.hush(mus, u, z, .08, .25); add(mus, piano(53, 5), u + .5, .15)
    elif st == "cameron":
        l, y, h = by("mud"), by("eyes"), by("ship"); r = np.random.default_rng(68); [add(mus, bell(int(r.choice((74, 76, 79, 81, 83, 86, 88, 91))), 1.6), l["t0"] + .2 + k * .036, .012 + .012 * r.random(), r.uniform(-.7, .7)) for k in range(68)]; pads(a, y["t0"], (43, 50, 59, 62), .06, 1300); groove(l["t0"] + 2.8, y["t0"], (55, 62, 67, 62, 59, 62, 67, 71), .27, g=.08)
        swell(y["t0"], y["t1"] - y["t0"], 38, .12, 420); [add(mus, pizz(n, .8), y["a"] + 1.6 + k * .52, .11, .2) for k, n in enumerate((74, 73, 74, 70, 69))]; sea(h["t0"], z, .06); pads(h["t0"], by("old")["t0"], (46, 53, 62, 65), .085, 1300); o = by("old"); pads(o["t0"], z + .8, (50, 57, 62, 66), .10, 1700); [add(mus, piano(n, 5), o["t0"] + .25 + k * .5, .15, .15 * (-1) ** k) for k, n in enumerate((62, 66, 69, 74))]
    elif st == "jamieson":
        c, n_ = by("come"), by("snail"); pads(a, c["t0"], (38, 45, 53), .08, 700); groove(a, n_["t0"], (50, None, 57, None, 53, None, 57, 60), .30, g=.10); whoosh(a + .8, 1.8, .10, 60, 600); add(fx, low(40, 1.6, .2), c["t0"] - .3, .34); pads(c["t0"], n_["t0"], (41, 48, 57), .07, 900); pads(n_["t0"], z, (46, 53, 62, 65), .085, 1500); [add(mus, bell(n, 2.6), n_["t0"] + .3 + k * .42, .05, .4 * (-1) ** k) for k, n in enumerate((77, 81, 84, 81, 86, 84, 81, 77, 79, 82, 86))]
    elif st == "cukes":                                        # three small things, plucked, and then nothing under "none of them is a fish"
        e = [l for l in L if l.get("cam") == "slow"][-1]["t0"]
        for l in ls:
            if l["t0"] < e - .05: r0 = {"slow": 50, "cells": 53, "shrimp": 57}[l["cam"]]; groove(l["t0"], l["t1"], (r0, r0 + 7, r0 + 12, r0 + 7, r0 + 3, r0 + 7, r0 + 15, r0 + 7), .24 if l["cam"] != "shrimp" else .15, g=.115, d=.5)
        swell(a, e - a, 38, .08, 420); add(mus, piano(53, 5), e + .9, .11)
    elif st == "hotel60":
        room(a, z, 60, .018)
        if b.get("late"): add(mus, piano(57, 5), a + .3, .12); add(mus, piano(53, 5), a + 1.5, .13)
        else: [add(mus, piano(n, 5), t, .12, .15 * (-1) ** k) for k, (n, t) in enumerate(((62, a + .3), (57, a + 1.5), (53, by("chair")["t0"] + .4), (50, by("chair")["t0"] + 2.2), (57, by("wide", 1)["t0"] + .4), (60, by("wide", 1)["t0"] + 1.9), (62, by("wide", 1)["t0"] + 3.4), (65, by("face")["t0"] + .4), (64, by("face")["t0"] + 1.8), (60, by("face")["t0"] + 3.0)))]; swell(a + 2.0, D - 1.5, 50, .05, 700); swell(by("face")["t0"], z - by("face")["t0"] + .4, 45, .06, 600, .2)
    elif st == "endcard":                                      # the theme, whole, with somewhere to go
        for k, c in enumerate(((50, 57, 62, 65), (46, 53, 62, 65), (41, 53, 60, 65), (45, 52, 61, 64), (38, 50, 57, 62, 66))):
            t = a + .2 + k * 2.6; e = min(z, t + 2.9 if k < 4 else z); pads(t, e, c, .085, 1500, .6); [add(mus, pizz(n + 12, .7), t + j * .325, .09, .3 * (-1) ** j) for j, n in enumerate((c[0], c[1], c[2], c[3], c[2], c[1], c[2], c[3])) if t + j * .325 < z - .6]
        [add(mus, piano(n + 12, 4.5), a + .2 + k * 2.6, .16) for k, n in enumerate((62, 60, 57, 53, 50))]; water(a, z, .04)
    hold = next((l for l in ls if l.get("cam") == "bang" and not l["text"]), None)
    if hold:
        t = hold["t0"] + (.40 if hold is not ls[0] else .62); M.hush(mus, a - .02, z + .02, 0, .03); M.hush(amb, t - 1.1, z, .16, .2); bang(t); creak(t + 3.1, .17, 150, 1.3); drop(t + 2.35, .13, -.3)
        if hold["t1"] - t > 9: [breath(t + 8.6, .08), breath(t + 10.3, .05, 0), drop(t + 6.8, .15)]

first = next(k for k, b in enumerate(M.B) if b.get("again"))    # written silences, after everything that could spill into them
for i, b in enumerate(M.B):
    st, m, a, z = b["set"], b.get("m", ""), b["t0"], b["t1"]; L = [l for l in b["lines"] if l["text"]]
    if m == "settle" and b.get("down"): M.hush(mus, a - .05, z + .02, 0, .5)
    if b.get("again"): k = next(l for l in b["lines"] if l.get("cam") == "milk"); M.hush(mus, k["t0"] + 1.2, z + .5, 0, 1.2)
    if i > first and i < first + 4 and m in ("pane", "settle"): M.hush(mus, a - .5, z + .3, 0, .4)
    if m == "ping": M.hush(mus, a + 2.6, z + 2.4, 0, .4)
    if st == "ball" and b.get("mute"): M.hush(mus, a - .02, z, 0, .04); M.hush(amb, a - .02, z, 0, .04)
    if m == "pane" and b.get("milk") and i > first + 4: add(mus, piano(THEME[3], 5), at(L[0], .75), .19); swell(a, z - a + .5, 38, .10, 420)

M.verb(mus, 2.8, 2.2, 160, 5200, .34); M.verb(fx, 1.7, 3.6, 120, 4200, .20)
M.finish(sys.argv[3])
