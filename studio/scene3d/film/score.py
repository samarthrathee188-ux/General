"""Score and sound effects for SALTED. Everything here is synthesised, so nothing needs a licence.

python score.py <timing.json> <vo.wav> <out.wav> [--stems dir]

Music is written as sections tied to beats, so it follows the edit when timing changes.
Effects are placed on the same formulas the picture uses.
"""
import json, sys, os
import numpy as np, soundfile as sf

SR = 48000
J = json.load(open(sys.argv[1])); B = J["beats"]; DUR = J["dur"]; N = int(DUR * SR) + 1
rg = np.random.default_rng(1872); TAU = 2 * np.pi
mus = np.zeros((N, 2), np.float32); fx = np.zeros((N, 2), np.float32); amb = np.zeros((N, 2), np.float32)
noise = lambda n: rg.standard_normal(int(n)).astype(np.float32)
def filt(x, lo=0, hi=0, o=4):
    f = np.fft.rfftfreq(len(x), 1 / SR); g = np.ones_like(f)
    if lo: g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-6)) ** o)
    if hi: g *= 1 / np.sqrt(1 + (f / hi) ** o)
    return np.fft.irfft(np.fft.rfft(x) * g, len(x)).astype(np.float32)
def norm(x): return x / (np.abs(x).max() + 1e-9)
def add(bus, x, at, g=1.0, pan=0.0):
    i = int(at * SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[: max(0, N - i)]
    if len(x): bus[i:i + len(x), 0] += x * (g * np.sqrt(1 - pan)); bus[i:i + len(x), 1] += x * (g * np.sqrt(1 + pan))
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
T_ = lambda d: np.arange(int(d * SR), dtype=np.float32) / SR

# ---------------------------------------------------------------- instruments
memo = {}
def inst(f):
    def w(*a):
        k = (f.__name__,) + tuple(round(x, 2) for x in a)
        if k not in memo: memo[k] = f(*a)
        return memo[k]
    return w
@inst
def piano(m, d=3.0):
    q = T_(d); f = hz(m); y = np.zeros_like(q)
    for k in range(1, 9):
        fk = f * k * np.sqrt(1 + .0004 * k * k)
        if fk < 9000: y += np.sin(TAU * fk * q + k) * np.exp(-q * (.7 + .42 * k) * (f / 220) ** .35) / k ** 1.55
    y *= np.minimum(q / .004, 1); th = filt(noise(len(q)), 90, 900) * np.exp(-q * 45) * .10
    return norm(filt(y, 0, 2600) + th) * np.minimum((d - q) / .15, 1)
@inst
def pizz(m, d=.7):
    q = T_(d); f = hz(m); y = sum(np.sin(TAU * f * k * q) * np.exp(-q * (5.5 + 3.2 * k)) / k ** 1.2 for k in range(1, 8))
    return norm(y * np.minimum(q / .003, 1) + filt(noise(len(q)), 200, 2400) * np.exp(-q * 90) * .25)
@inst
def strings(m, d=4.0, hi=1100):
    q = T_(d); f = hz(m); y = np.zeros_like(q)
    for det, ph in ((-.11, .3), (.0, 1.9), (.09, 4.1), (.17, 5.2)):
        vib = .10 * np.sin(TAU * (5.1 + det) * q + ph) * np.minimum(q / 1.2, 1); fr = f * 2 ** ((det * .5 + vib * .35) / 12); p = TAU * np.cumsum(fr) / SR + ph
        for k in range(1, 13):
            if f * k > 6000: break
            y += np.sin(k * p) / k * (1 / np.sqrt(1 + (f * k / hi) ** 4))
    a, r = min(.9, d * .3), min(1.2, d * .35)
    return norm(y) * np.minimum(q / a, 1) ** 1.3 * np.minimum((d - q) / r, 1).clip(0) ** 1.3
@inst
def stac(m, d=.26):
    q = T_(d); f = hz(m); y = sum(np.sin(TAU * f * k * q + k * .7) / k / np.sqrt(1 + (f * k / 1500) ** 4) for k in range(1, 12))
    return norm(y + .22 * filt(noise(len(q)), 700, 3200)) * np.minimum(q / .014, 1) * np.exp(-q * 11) * np.minimum((d - q) / .04, 1)
@inst
def bell(m, d=3.2):
    q = T_(d); f = hz(m)
    return norm(np.sin(TAU * f * q + .8 * np.exp(-q * 3) * np.sin(TAU * f * 2.76 * q)) * np.exp(-q * 1.5) + .3 * np.sin(TAU * f * 4.07 * q) * np.exp(-q * 5)) * np.minimum(q / .004, 1) * np.minimum((d - q) / .2, 1)
@inst
def low(f=44, d=1.8, click=.25):
    q = T_(d); b = np.sin(TAU * (f * q + 30 * (1 - np.exp(-q * 16)) / 16)) * np.exp(-q * 3.0 * 1.8 / d)
    return norm(b + click * filt(noise(len(q)), 0, 1000) * np.exp(-q * 30))
@inst
def tock(f=900, d=.09):
    q = T_(d); return norm(np.sin(TAU * f * q) * np.exp(-q * 70) + .5 * np.sin(TAU * f * 2.3 * q) * np.exp(-q * 120) + .4 * filt(noise(len(q)), 1200, 6000) * np.exp(-q * 160))
@inst
def shaker(d=.10):
    q = T_(d); return norm(filt(noise(len(q)), 3500, 9000)) * np.sin(np.pi * q / d) ** 2
def rise(at, d, g, lo=200, hi=2500):
    q = T_(d) / d; add(mus, norm(filt(noise(len(q)), lo, hi)) * q ** 2.6, at - d, g)

# ---------------------------------------------------------------- music
CH = dict(Dm=(38, 50, 53, 57), Bb=(34, 50, 53, 58), Gm=(31, 50, 55, 58), A=(33, 49, 52, 57), F=(29, 48, 53, 57), C=(36, 48, 52, 55), Eo=(28, 50, 55, 58), D=(38, 50, 54, 57))
MOTIF = ((0, 74), (1, 77), (1.5, 76), (3, 69))   # D F E A: the tune that keeps coming back
def section(a, b, mood, g=1.0, tr=0, prog=None, bpm=None):
    if b - a < .4: return
    p = dict(con=("Dm Dm Gm A Dm Bb Eo A", 96), tense=("Dm Dm Bb A", 104), mystery=("Dm Bb Gm A", 58), wonder=("F C Dm Bb", 74), dread=("Dm Eo Bb A", 60), climb=("Dm F Gm A Dm Bb C A", 100), reflect=("Dm Bb F C Gm Dm A A", 68), end=("Bb F Gm Dm Bb C Dm Dm", 68))[mood]
    prog = (prog or p[0]).split(); q = 60 / (bpm or p[1]); bar = 4 * q; k = 0; t = a
    n = lambda x, at, v, pan=0.0: at < b - .05 and add(mus, x, at, v * g, pan)
    while t < b - .2:
        c = [x + tr for x in CH[prog[k % len(prog)]]]; hold = min(bar * 1.12, b - t + .5)
        if mood == "con":
            for i, m in ((0, c[0] + 12), (2, c[0] + 19 if k % 2 else c[0] + 12)): n(pizz(m, .8), t + i * q, .30, -.15)
            for i, m in ((.5, c[1]), (1, c[2]), (1.5, c[3]), (2.5, c[1]), (3, c[3]), (3.5, c[2])): n(pizz(m + 12, .5), t + i * q, .115, .3 if i % 1 else .1)
            for i in range(8): n(shaker(), t + i * q / 2, .030 if i % 2 else .016, .45)
            if k % 4 == 1:
                for i, m in MOTIF: n(piano(m + tr, 2.6), t + i * q, .15, .12)
            if k % 4 == 3: n(piano(c[3] + 12, 2.4), t + 2 * q, .10, .2); n(piano(c[2] + 12, 2.4), t + 3 * q, .09, .2)
            if k >= 4: n(strings(c[1], hold, 800), t, .06, -.3)
        elif mood == "tense":
            for i in range(8): n(stac(c[0] + 12, .24), t + i * q / 2, .20 if i in (0, 3, 6) else .10, -.12)
            if k % 2: n(stac(c[2] + 12, .24), t + 3.5 * q, .10, .3)
            for i in range(4): n(tock(1100 if i % 2 else 820), t + i * q, .034, .5 if i % 2 else -.5)
            n(strings(c[0], hold, 420), t, .16); n(strings(c[3] + 12, hold, 1300), t, .030 + .012 * min(k, 6), .35)
            if k % 4 == 3: n(low(48, 1.1, .3), t + 3 * q, .22)
        elif mood == "mystery":
            n(strings(c[0], hold, 380), t, .17); n(strings(c[0] + 7, hold, 500), t, .05, .3)
            if k % 2 == 0:
                for i, m in MOTIF: n(piano(m + 12 * (k % 4 == 2) + tr, 4.0), t + i * q, .11, .25)
            else: n(piano(c[1] - 12, 4.0), t, .13, -.2); n(piano(c[3] + 12, 4.0), t + 2 * q, .07, .3)
        elif mood == "wonder":
            for j, m in enumerate(c[1:]): n(strings(m + 12, hold, 1500), t, .052, (-.4, 0, .4)[j])
            n(strings(c[0] + 12, hold, 600), t, .10)
            for i in range(8): n(bell(c[1 + (i * 2) % 3] + 24 + 12 * (i % 4 == 3), 2.6), t + i * q / 2, .030, .7 * np.sin(i * 2.1))
        elif mood == "dread":
            n(strings(c[0], hold, 320), t, .20); n(strings(c[1] - 12, hold, 420), t, .08, -.3); n(strings(c[3], hold, 700), t, .040, .4)
            for i in (0, .42): n(low(46, .8, .10), t + i * q, .20 if i == 0 else .13)
            if k % 2: n(piano(c[0], 4.5), t + 2 * q, .16, -.1)
        elif mood == "climb":
            for i in range(8): n(piano((c[1], c[2], c[3], c[2], c[1] + 12, c[3], c[2], c[3])[i], 1.3), t + i * q / 2, .070 + .004 * min(k, 8), .25 * (-1) ** i)
            for i in (0, 1.5, 3): n(pizz(c[0] + 12, .7), t + i * q, .24, -.1)
            n(strings(c[0] + 12, hold, 700), t, .035 + .008 * min(k, 8), -.2)
            if k >= 2:
                for i in range(4): n(tock(700), t + i * q, .026, .4)
            if k >= 4: n(strings(c[3] + 12, hold, 1300), t, .05, .35); n(low(50, .7, .2), t, .16)
        else:
            for i, m in enumerate((c[0] + 12, c[1], c[2], c[3], c[1] + 12, c[3], c[2], c[1])): n(piano(m, 3.2), t + i * q / 2, .095 if i else .14, .3 * np.sin(i))
            for j, m in enumerate(c[1:]): n(strings(m, hold, 900), t, .05 + (.02 if mood == "end" else 0), (-.4, 0, .4)[j])
            n(strings(c[0], hold, 420), t, .13)
            if k % 2 == 0:
                for i, m in MOTIF: n(piano(m + (12 if mood == "end" else 0) + tr, 4.0), t + i * q, .12, .1)
            if mood == "end": n(low(46, 1.2, .15), t, .18)
        t += bar; k += 1
s = lambda i: B[i]["t0"]; L = lambda i, k=0: B[i]["lines"][k]["a"]; E = lambda i, k=0: B[i]["lines"][k]["b"]
rubyT = E(3, 3) - .45 + .1
SEC = [(0.0, s(3) - .1, "mystery", .95), (rubyT + .3, s(5), "dread", .8), (s(5), s(6) - .1, "tense", 1.0), (s(7), s(8), "climb", .8), (s(8), s(9) - .25, "dread", .9),
 (s(10), s(12) - .1, "con", .9), (s(13), s(14) - .1, "con", .75), (s(15), s(16), "mystery", .8), (s(17), L(17, 2) - .1, "con", .85), (L(17, 2) + .3, s(18), "wonder", 1.1), (s(18), s(20), "con", .9), (s(21), s(22), "con", .8, 3),
 (s(22), s(24), "mystery", 1.0), (s(24), L(24, 3), "climb", .75), (s(25), s(26), "wonder", 1.0), (s(26), L(26, 3) - .1, "tense", .75), (s(27), s(28), "con", .85), (s(28), s(29), "tense", .85), (s(30), s(32), "climb", .8), (s(32), s(33) - .1, "dread", .85),
 (s(33), s(34), "con", .85, -2), (s(34), s(35), "climb", .85), (s(35), s(36), "wonder", 1.05), (s(36), s(37), "climb", .8), (s(37), L(37, 2) - .1, "con", .85, -2), (s(38), s(39) - .1, "tense", .8), (s(40), s(41), "tense", .65), (s(41), L(41, 2) + .9, "climb", .7),
 (s(45), s(47), "tense", .7), (s(47), s(48), "con", .85), (s(48), L(48, 3) - .15, "reflect", .9), (s(49), s(53) - .1, "climb", 1.0, 0, None, 112), (s(54), s(55), "tense", .8), (s(55), s(57) - .1, "mystery", .9), (s(58), s(60), "dread", .85), (s(60), s(61), "con", .75, 0, None, 84), (s(61), s(62), "dread", 1.0),
 (s(62), s(66), "climb", .8), (s(66), s(67), "wonder", 1.0), (s(68), s(69), "mystery", 1.0), (s(69), L(71, 3) - .1, "climb", .9), (L(71, 4), L(71, 5) - .1, "tense", .7), (s(72), s(73), "climb", .85, 3), (s(73), s(74) - .1, "mystery", 1.0), (s(75), s(77), "dread", .95),
 (s(77), s(79), "climb", 1.0, 0, None, 112), (s(79), s(80), "dread", .9), (s(80), L(80, 5) - .15, "tense", .9), (L(80, 6), s(82), "climb", .9), (s(82), L(82, 4) - .1, "mystery", .95), (L(82, 4), s(83), "con", .85, -2), (s(83), s(84), "wonder", .85), (s(84), s(85), "dread", .8), (s(86), s(89), "mystery", .85),
 (s(89), L(89, 4) + 1.5, "tense", 1.0), (s(90), s(94), "dread", 1.05), (s(95), s(96), "mystery", .95), (s(96), s(98), "con", .85), (s(98), s(101), "con", .9, 2), (s(101), s(102), "dread", .95), (L(102, 1) + .8, s(103), "reflect", .8), (s(103), L(103, 5), "climb", .85), (L(103, 6), s(104), "wonder", .95),
 (s(104), s(107), "con", .85, -2), (s(108), s(109), "tense", .7), (s(109), s(110), "dread", .9), (s(110), s(114), "mystery", .95), (s(114), s(115), "tense", .85), (s(115), s(116), "reflect", .95), (s(116), s(118), "reflect", 1.1), (s(118), DUR - 2.6, "end", 1.25)]
for x in SEC: section(*x)
# the title: the only time the whole band plays at once
t0 = s(9); rise(t0, 2.6, .20)
add(mus, low(36, 3.6, .5), t0 + .02, .75)
for j, m in enumerate((26, 38, 50, 57, 62, 65)): add(mus, strings(m, 6.4, 1500), t0, .15, (-.4, 0, .3, -.2, .4, .1)[j])
for i, m in MOTIF: add(mus, piano(m, 4.5), t0 + .35 + i * .75, .26); add(mus, bell(m + 12, 4), t0 + .35 + i * .75, .06, .3)
for i in range(6): add(mus, low(52, .8, .4), t0 + 3.0 + i * .5, .12 + .03 * i)

# ---------------------------------------------------------------- places
def bed(a, b, x, g, fade=.35, pan=0.0):
    n = int((b - a) * SR); y = x[:n] if len(x) >= n else np.tile(x, n // len(x) + 1)[:n]; q = np.arange(n) / SR
    e = np.minimum(np.minimum(q / fade, 1), np.minimum((b - a - q) / fade, 1)).clip(0); add(amb, y * e, a, g, pan)
W = [norm(filt(noise(40 * SR), 160, 900) * (.55 + .45 * np.sin(TAU * .11 * T_(40) + p) * np.sin(TAU * .05 * T_(40)))) for p in (0, 2)]
SN = [norm(filt(noise(40 * SR), 420, 2600) * (.5 + .5 * np.sin(TAU * .16 * T_(40) + p) * np.sin(TAU * .07 * T_(40)))) for p in (0, 2)]
def babble(sec, n):
    y = np.zeros(int(sec * SR), np.float32); q = np.arange(len(y)) / SR
    for i in range(n):
        f0 = rg.uniform(85, 150); syl = np.repeat(rg.random(int(sec * 5) + 2) ** 1.5, SR // 5)[:len(y)]; syl = filt(syl.astype(np.float32), 0, 6)
        v = sum(np.sin(TAU * f0 * k * q + 3 * np.sin(TAU * .7 * q + i)) / k for k in range(1, 9)); y += filt(v.astype(np.float32), 200 + 90 * (i % 3), 900 + 200 * (i % 4)) * syl
    return norm(y)
BAB = [babble(24, 5), babble(24, 5)]; ROOM = norm(filt(noise(30 * SR), 60, 260))
def crackle(sec, rate):
    y = norm(filt(noise(sec * SR), 80, 500)) * .10
    for _ in range(int(sec * rate)):
        i = rg.integers(0, len(y) - 2400); q = np.arange(2400) / SR; y[i:i + 2400] += filt(noise(2400), 900, 6000) * np.exp(-q * rg.uniform(120, 420)) * rg.random() ** 2 * .35
    return norm(y)
FIRE = crackle(20, 16); HEARTH = crackle(20, 5)
def step(at, g, kind="dirt", pan=0.0):
    n = int(.16 * SR); q = np.arange(n) / SR
    x = {"dirt": filt(noise(n), 150, 1700) * np.exp(-q * 34), "stone": filt(noise(n), 250, 3200) * np.exp(-q * 60) + .6 * np.sin(TAU * 150 * q) * np.exp(-q * 45), "snow": filt(noise(n), 900, 5200) * np.sin(np.pi * q / .16) ** .7 * np.repeat(rg.random(n // 160 + 1), 160)[:n]}[kind]
    add(fx, norm(x), at, g * rg.uniform(.8, 1.1), pan)
def steps(a, b, off, g, kind="dirt", pan=0.0, T=.56):
    k = np.ceil((a + off) / T)
    while k * T - off < b: step(k * T - off, g, kind, pan); k += 1
def clinks(a, d, n, g, lo=2600, hi=6200):
    for _ in range(n):
        q = T_(.22); f = rg.uniform(lo, hi); add(fx, (np.sin(TAU * f * q) * np.exp(-q * 32) + .5 * np.sin(TAU * f * 1.51 * q) * np.exp(-q * 50)), a + d * rg.random() ** .8, g * rg.uniform(.3, 1), rg.uniform(-.6, .6))
def scrape(at, d, lo, hi, rough, g, pan=0.0):
    n = int(d * SR); q = np.arange(n) / n; r = np.repeat(rg.random(int(d * rough) + 2), int(SR / rough) + 1)[:n].astype(np.float32)
    add(fx, norm(filt(noise(n), lo, hi) * np.sin(np.pi * q) ** .6 * (.35 + .65 * filt(r, 0, 60))), at, g, pan)
def rustle(at, g, d=.42, lo=900, hi=7000):
    n = int(d * SR); q = np.arange(n) / n; r = np.repeat(rg.random(int(d * 44) + 2), SR // 44 + 1)[:n]; add(fx, norm(filt(noise(n), lo, hi) * r * np.sin(np.pi * q) ** .7), at, g, rg.uniform(-.2, .2))
def stamp(at, g=.62):
    add(fx, low(70, .55, .9), at, g); n = int(.12 * SR); add(fx, norm(filt(noise(n), 500, 4200) * np.exp(-np.arange(n) / SR * 42)), at, g * .5)
def whoosh(at, g=.12, d=.5): n = int(d * SR); q = np.arange(n) / n; add(fx, norm(filt(noise(n), 250, 2600)) * np.sin(np.pi * q) ** 2, at - d * .5, g, .0)
def paperhit(at, g=.20): add(fx, low(58, .6, .9), at, g); rustle(at - .05, g * .8)
def tear(at): pass
pf = lambda b, k: b["lines"][k]
prev = None
for i, b in enumerate(B):
    st, a, z, ls = b["set"], b["t0"], b["t1"], b["lines"]; lt = b.get("light")
    if st in ("desert", "blindfold"):
        A = SN if lt == "snow" else W; g = .13 if lt == "snow" else .075
        for ch in (0, 1): bed(a, z, np.roll(A[ch], int(a * SR) % len(A[ch])), g, .3, (-.8, .8)[ch])
        if st == "blindfold": steps(a, z, 0, .07, "dirt", -.2); steps(a, z, .3, .05, "dirt", .3)
        for l in ls:
            c = l.get("cam")
            if c == "walk": steps(a, l["t1"], .3, .17)
            elif c == "crouch" and i == 0: rustle(l["t0"] + .3, .05, .9, 300, 2500)
            elif c == "gems": clinks(l["a"], 2.6, 10, .035)
            elif c == "sieve": 
                for k in np.arange(l["t0"], l["t1"], .698): scrape(k, .6, 700, 4500, 60, .10)
            elif c == "sieveclose": scrape(l["t0"], min(1.6, l["t1"] - l["t0"]), 900, 5000, 60, .09)
            elif c == "dig":
                for k in np.arange(np.ceil(a * .42) / .42, l["t1"], 1 / .42):
                    if k > l["t0"]: scrape(k + .25, .45, 250, 3800, 48, .22); rustle(k + 1.55, .10, .5, 300, 3000)
            elif c in ("salt", "salt2"): scrape(l["a"] + .4, .9, 220, 2200, 34, .15, .2)
            elif c == "scatter": clinks(l["a"], 2.6, 40, .045); [rustle(l["a"] + k, .06, .4, 400, 3500) for k in (.2, 1.1, 2.0)]
            elif c == "plant": add(fx, tock(2600, .08), l["a"] + 1.1, .10)
            elif c == "find": clinks(l["a"], .5, 4, .07)
            elif c == "pick": clinks(l["a"] + .5, 1.2, 4, .05)
    elif st == "bore":
        for ch in (0, 1): bed(a, L(i, 2), W[ch], .05, .3, (-.8, .8)[ch])
        scrape(L(i, 1) - .25, 1.2, 220, 2200, 34, .30, .25); add(fx, low(60, .5, .9), L(i, 1) + .82, .26); scrape(L(i, 2) - .5, .75, 260, 2600, 40, .16, .3)
        n = int(1.9 * SR); q = np.arange(n) / n; add(fx, norm(filt(noise(n), 90, 700)) * q ** 2.4, rubyT - 2.1, .22)
        add(fx, low(38, 2.8, .25), rubyT, .60)
        for k, m in enumerate((74, 81, 86, 93)): add(mus, bell(m, 3.6), rubyT + .02 * k, .10 / (1 + .3 * k), (-.4, .4, -.2, .2)[k])
        for k in range(5): add(fx, low(52, .35, .15), a + .1 + k * .8, .11)
    elif st in ("paper", "quote", "photo", "portrait"):
        paperhit(a + .02, .17 if st != "photo" else .11)
        if b.get("mark") and st == "paper" and b["mark"] not in ("page",):
            d = min(2.4, .35 + (ls[0]["t1"] - ls[0]["t0"]) * .55) - .35; scrape(a + .35, max(.4, d), 1500, 5200, 55, .085)
    elif st in ("warn",):
        run = ls[0]["t1"] - ls[0]["t0"]; whoosh(a, .10); stamp(ls[0]["a"] + min(.75, run * .38) + .10, .70)
    elif st == "tally":
        whoosh(a, .10)
        for l in ls:
            if l.get("lit") and int(l["lit"]) < 6: add(fx, tock(420, .12), l["t0"] + .1, .16); stamp(l["a"] + .75, .30)
    elif st == "chain":
        for k in range(3): add(fx, tock(380, .14), ls[k]["a"] + .18, .26); rustle(ls[k]["a"] - .05, .07)
        add(fx, tock(380, .14), ls[4]["a"] + .2, .26); stamp(ls[4]["a"] + 1.65, .85)
    elif st == "stat":
        l = ls[0]; d = max(.6, (l["b"] - l["a"]) * .5); rise(l["a"] + d, min(1.6, d + .2), .10)
        for k in range(int(d * 22)): add(fx, tock(1500 + 25 * k, .05), l["a"] + k / 22, .045)
        add(fx, low(44, 1.8, .4), l["a"] + d, .50); clinks(l["a"], d, 12, .03)
    elif st == "wire":
        r = 9 if b.get("slow") else 15; txt = b.get("text") or b.get("label") or ""
        q = T_(.03); ck = norm(np.sin(TAU * 1900 * q) * np.exp(-q * 160) + filt(noise(len(q)), 1500, 7000) * np.exp(-q * 260)); paperhit(a, .10)
        for k, c in enumerate(txt or "X" * 20):
            if c != " ": add(fx, ck, a + .45 + k / r, .16, -.25); add(fx, ck, a + .45 + (k + (.32 if k % 3 else .62)) / r, .09, -.25)
    elif st == "map":
        rustle(a, .13, .5); pts = {"rail": [(0, .45), (1, .45), (2, 1.65)], "cable": [(0, .1), (0, 1.9)], "london": [(0, 3.2), (0, 5.6)], "search": [(2, 1.9)], "return": [(0, .2), (0, 2.8)], "marble": [(0, .2), (1, .1)]}.get(b.get("mode"), [])
        for k, d in pts:
            if k < len(ls): add(fx, tock(360, .14), ls[k]["a"] + d, .26)
        if b.get("mode") == "marble": n = int(5 * SR); q = np.arange(n) / SR; add(fx, norm(filt(noise(n), 300, 1500)) * np.sin(np.pi * q / 5) * (.6 + .4 * np.sin(TAU * (3 + q) * q)), ls[0]["a"] + 3.6, .06); add(fx, tock(2400, .15), ls[0]["a"] + 8.6, .22); add(fx, low(60, .6, .5), ls[0]["a"] + 8.6, .30)
        else: scrape(ls[0]["a"] + .6, 1.6, 900, 3800, 40, .04)
    elif st in ("street", "walkaway"):
        lon = b.get("city") == "london"; day = b.get("city") == "sfday"
        for ch in (0, 1): bed(a, z, BAB[ch], .075 if day else .030, .4, (-.8, .8)[ch]); bed(a, z, W[ch], .035, .4, (-.6, .6)[ch])
        if st == "walkaway": steps(a, z, 0, .15, "stone")
        elif not lon: steps(a, z, .1, .05, "stone", -.3); steps(a, z, .37, .045, "stone", .4)
        if not day:
            q = T_(2.6); add(fx, norm(np.sin(TAU * 98 * q) + .5 * np.sin(TAU * 147 * q) + .3 * np.sin(TAU * 196 * q)) * np.minimum(q / .3, 1) * np.minimum((2.6 - q) / .8, 1), a + .3, .045, .5)
    elif st == "train":
        q = T_(z - a); v = 5.0 if lt == "dusk" else 6.4; ch = np.abs(np.sin(np.pi * v * q / 2)) ** 5
        add(fx, norm(filt(noise(len(q)), 90, 1800)) * ch * np.minimum(q / .2, 1) * np.minimum((z - a - q) / .4, 1), a, .20)
        for k in np.arange(a, z, .62): add(fx, low(85, .16, .9), k, .10); add(fx, low(85, .16, .9), k + .13, .08)
        w = T_(1.5); add(fx, norm(sum(np.sin(TAU * f * w * (1 - .012 * np.exp(-w * 5))) for f in (311, 370, 466, 554)) + .25 * filt(noise(len(w)), 1500, 5000)) * np.minimum(w / .12, 1) * np.minimum((1.5 - w) / .5, 1), a + .25, .10, .3)
    elif st in ("campfire", "camp"):
        for l in ls:
            if l.get("cam") == "raft":
                n = int((l["t1"] - l["t0"]) * SR); q = np.arange(n) / n; add(fx, norm(filt(noise(n), 120, 2400)) * (.35 + .65 * q) * np.minimum((1 - q) * 12, 1) * np.minimum(q * 12, 1), l["t0"], .22)
                w0 = l["t0"] + (l["t1"] - l["t0"]) * .45
                for k in range(5): add(fx, low(110 - 8 * k, .3, 1.0), w0 + k * .36, .30, rg.uniform(-.4, .4)); scrape(w0 + k * .36, .25, 300, 3000, 50, .14)
            else: bed(l["t0"], l["t1"], FIRE, .16, .15)
    elif st in ("office", "parlour", "billiard", "hotel", "cafe", "house", "board", "court", "family", "jeweller", "vault", "hold"):
        g = .5 if st in ("hold",) else 1
        bed(a, z, ROOM, .030 * g, .25)
        if st in ("office", "board", "cafe", "court") and b.get("cast") not in ("pair", "lentalone"): [bed(a, z, BAB[ch], .012, .4, (-.6, .6)[ch]) for ch in (0, 1)]
        if st in ("parlour", "family", "hotel"): bed(a, z, HEARTH, .045, .3, .5)
        if st in ("parlour", "hotel", "family", "house") or lt == "low":
            for k in np.arange(np.ceil(a), z, 1.0): add(fx, tock(1250 if int(k) % 2 else 980, .07), k, .030, -.5)
        for l in ls:
            if l.get("do") == "pour": clinks(l["t0"] + .4, 3.4, 170, .055); scrape(l["t0"] + .5, 3.2, 1800, 8000, 30, .05)
            if l.get("tally"): [stamp(l["a"] + .05 + k * .17, .16) for k in range(int(l["tally"]))]
            if l.get("cam") == "door": add(fx, low(95, .3, .8), l["t0"] + .1, .20); scrape(l["t0"], .5, 200, 900, 18, .05, .4)
            if l.get("cam") == "bagopen": clinks(l["t0"], 1.4, 26, .05)
            if l.get("cam") == "book" : clinks(l["a"], .5, 5, .06, 1800, 3600)
            if l.get("cam") == "desk": rustle(l["t0"], .08)
    elif st == "press":
        bed(a, z, norm(filt(noise(8 * SR), 80, 500)), .08, .2)
        for k in np.arange(a, z, .30): add(fx, low(75, .18, 1.0), k, .20); add(fx, tock(520, .06), k + .15, .12, .3)
        rustle(a + .3, .06, 3.0)
    elif st in ("money", "settle"):
        for l in ls[: 7]:
            if b.get("kind") != "stack" and l.get("cam") in ("stack", "slack", "arnold", "cost") or l is ls[0]:
                for k in range(9): add(fx, low(120, .10, 1.4), l["a"] + .15 + k * .16, .085, rg.uniform(-.3, .3)); rustle(l["a"] + .13 + k * .16, .035, .10)
    elif st == "crash":
        add(fx, low(32, 3.2, .6), ls[0]["a"] + .62, .85); [rustle(a + k * .22, .07, .5) for k in range(12)]; whoosh(a, .16, .8)
    elif st == "drill":
        l = ls[0]; d = (l["b"] - l["a"]) * .4 + l["a"] - a; q = T_(d); add(fx, norm(filt(noise(len(q)), 180, 2800) * (.6 + .4 * np.sin(TAU * 27 * q)) + .5 * np.sin(TAU * 54 * q) + .25 * np.sin(TAU * 162 * q)) * np.minimum(q / .3, 1) * np.minimum((d - q) / .08, 1), a, .17); clinks(a + d, 2.2, 45, .045)
    elif st == "ratio": clinks(ls[0]["a"] + .9, 2.2, 34, .05); clinks(ls[1]["a"] - .6, 1.4, 40, .035)
    elif st == "mix":
        for k, u in enumerate((.29, .40, .50, .62, .72)): add(mus, bell((74, 77, 81, 84, 88)[k], 3.0), ls[0]["a"] + (ls[0]["b"] - ls[0]["a"]) * u - .1, .12, (k - 2) * .3)
        add(fx, low(44, 1.6, .3), ls[1]["a"] + .5, .30)
    elif st == "word": l = ls[0]; at = l["a"] + (l["b"] - l["a"]) * .62; rise(at, 1.2, .10); add(fx, low(36, 3.0, .5), at, .80); clinks(a, 1.6, 50, .05)
    elif st == "title": clinks(a + .1, 4.6, 150, .035)
    elif st == "price":
        for l in ls: paperhit(l["t0"] + .42, .20)
    elif st == "duo": whoosh(a, .07); add(fx, low(46, 1.4, .1), a + .05, .20)
    elif st == "montage": [(whoosh(l["t0"], .12), add(fx, low(44, 1.2, .5), l["t0"] + .02, .34)) for l in ls]; clinks(ls[0]["t0"] + .3, 2.0, 60, .05)
    if prev and b["chapter"] != prev and st != "title": add(fx, low(40, 2.4, .2), a + .02, .34)
    prev = b["chapter"]
# single hits where the story turns
for i in (25,): add(fx, low(40, 2.4, .3), L(i) + .1, .50)
add(fx, low(34, 3.4, .35), L(43) + .1, .80)
k80 = L(80, 5); add(fx, low(36, 2.6, .4), k80 + .05, .60)

# ---------------------------------------------------------------- one room, then the voice
def verb(bus, sec, decay, lo, hi, amt):
    n = int(sec * SR); step_ = 1 << 21; M = step_ + n; Lf = 1 << int(np.ceil(np.log2(M)))
    for ch in (0, 1):
        ir = filt(noise(n) * np.exp(-np.arange(n) / SR * decay), lo, hi); ir /= np.sqrt((ir ** 2).sum()); F = np.fft.rfft(ir, Lf); out = np.zeros(N + n, np.float32); x = bus[:, ch]
        for o in range(0, N, step_): y = np.fft.irfft(np.fft.rfft(x[o:o + step_], Lf) * F, Lf); e = min(N + n - o, step_ + n); out[o:o + e] += y[:e].astype(np.float32)
        bus[:, ch] += amt * out[:N]
verb(mus, 2.6, 2.4, 180, 5200, .30); verb(fx, 1.3, 5.0, 220, 5000, .14)
# keep the score out of the way of consonants
vo, r = sf.read(sys.argv[2], dtype="float32"); assert SR == 2 * r, r
# In blocks with a margin, because one transform over eighteen minutes needs several gigabytes.
v = np.zeros(N, np.float32); BL, MG = 1 << 20, 1 << 13
for o in range(0, len(vo), BL):
    a = max(0, o - MG); x = np.zeros(BL + 2 * MG, np.float32); y = vo[a:o + BL + MG]; x[:len(y)] = y
    f = np.fft.rfft(x); y = np.fft.irfft(np.pad(f, (0, len(x) + 1 - len(f))), 2 * len(x)).astype(np.float32) * 2
    y = filt(y, 78, 0); y = y + .30 * filt(y, 2600, 7500); k = 2 * (o - a); e = min(N, 2 * (o + BL)); v[2 * o:e] = y[k:k + e - 2 * o]
HOP = SR // 100; nh = N // HOP
def smooth(x, w): c = np.cumsum(np.insert(x, 0, 0.0)); i = np.arange(len(x)); h = w // 2; return (c[np.minimum(i + h, len(x))] - c[np.maximum(i - h, 0)]) / w
eh = np.sqrt(smooth((v[:nh * HOP].reshape(nh, HOP).astype(np.float64) ** 2).mean(1), 30).clip(0)); oh = smooth(np.clip(eh / .035, 0, 1), 26)
at = np.arange(nh) * HOP + HOP // 2; up = lambda x: np.concatenate([np.interp(np.arange(a, min(N, a + BL)), at, x).astype(np.float32) for a in range(0, N, BL)])
VREF = np.sqrt(np.mean(np.repeat(eh > .03, HOP) * v[:nh * HOP] ** 2) / (eh > .03).mean()); on = up(oh); v *= .115 / VREF          # speech at a fixed level
mus *= .80 * (1 - .72 * on)[:, None]; amb *= (1 - .30 * on)[:, None]; fx *= .95 * (1 - .50 * on)[:, None]
bedmix = mus + amb; bedmix += fx; n = int(2.2 * SR); bedmix[-n:] *= np.linspace(1, 0, n, dtype=np.float32)[:, None]
out = bedmix + v[:, None]
if "--stems" in sys.argv:
    d = sys.argv[sys.argv.index("--stems") + 1]; os.makedirs(d, exist_ok=True)
    for n_, x in (("music", mus), ("amb", amb), ("fx", fx)): sf.write(f"{d}/{n_}.wav", x, SR)
pk = np.abs(out).max(); sf.write(sys.argv[3], out / max(1.0, pk / .99), SR, subtype="FLOAT")
db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
sp = on > .9
print(f"peak {pk:.2f}  voice {db(v[sp]):.1f} dB  bed under voice {db(bedmix[sp].mean(1)) - db(v[sp]):+.1f}  music {db(mus[sp].mean(1)) - db(v[sp]):+.1f}  fx {db(fx[sp].mean(1)) - db(v[sp]):+.1f}  amb {db(amb[sp].mean(1)) - db(v[sp]):+.1f}")
gap = on < .05; print(f"bed in the gaps {db(bedmix[gap].mean(1)):.1f} dB over {gap.sum() / SR:.0f} s")
for n_, a in (("before ruby", rubyT - .15), ("ruby", rubyT + .3), ("title", s(9) + .4), ("before $8,000", s(42) + .3), ("$8,000", L(43) + .3)): print(f"{n_:14s} {db(out[int((a - .1) * SR):int((a + .1) * SR)]):.1f} dB")
