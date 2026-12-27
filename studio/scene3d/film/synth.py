"""Instruments, room and final mix shared by every film's score. All synthesised, so nothing needs a licence.

A film's own score.py calls `Mix(timing, voice)`, adds to the three buses, then `finish(out)`.
"""
import json
import numpy as np, soundfile as sf

SR = 48000; TAU = 2 * np.pi; rg = np.random.default_rng(1960)
noise = lambda n: rg.standard_normal(int(n)).astype(np.float32)
def filt(x, lo=0, hi=0, o=4):
    f = np.fft.rfftfreq(len(x), 1 / SR); g = np.ones_like(f)
    if lo: g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-6)) ** o)
    if hi: g *= 1 / np.sqrt(1 + (f / hi) ** o)
    return np.fft.irfft(np.fft.rfft(x) * g, len(x)).astype(np.float32)
def norm(x): return x / (np.abs(x).max() + 1e-9)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
T_ = lambda d: np.arange(int(d * SR), dtype=np.float32) / SR
fade = lambda q, d, a, r: np.minimum(q / a, 1) * np.minimum((d - q) / r, 1).clip(0)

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


class Mix:
    def __init__(self, timing, voice):
        self.J = json.load(open(timing)); self.B = self.J["beats"]; self.N = int(self.J["dur"] * SR) + 1; self.voice = voice
        self.mus, self.fx, self.amb = (np.zeros((self.N, 2), np.float32) for _ in range(3))
    def add(self, bus, x, at, g=1.0, pan=0.0):
        i = int(at * SR)
        if i < 0: x = x[-i:]; i = 0
        x = x[: max(0, self.N - i)]
        if len(x): bus[i:i + len(x), 0] += x * (g * np.sqrt(1 - pan)); bus[i:i + len(x), 1] += x * (g * np.sqrt(1 + pan))
    def hush(self, bus, a, b, to=0.0, r=.25):
        """Pull a bus down between a and b. Silence is written, not left over."""
        t = np.arange(self.N) / SR; k = np.clip((t - a) / r, 0, 1) * np.clip((b - t) / r, 0, 1); bus *= (1 - (1 - to) * k)[:, None].astype(np.float32)
    def verb(self, bus, sec, decay, lo, hi, amt):
        N = self.N; n = int(sec * SR); step_ = 1 << 21; Lf = 1 << int(np.ceil(np.log2(step_ + n)))
        for ch in (0, 1):
            ir = filt(noise(n) * np.exp(-np.arange(n) / SR * decay), lo, hi); ir /= np.sqrt((ir ** 2).sum()); F = np.fft.rfft(ir, Lf); out = np.zeros(N + n, np.float32); x = bus[:, ch]
            for o in range(0, N, step_): y = np.fft.irfft(np.fft.rfft(x[o:o + step_], Lf) * F, Lf); e = min(N + n - o, step_ + n); out[o:o + e] += y[:e].astype(np.float32)
            bus[:, ch] += amt * out[:N]
    def finish(self, path, tail=1.2, hold=0.0):
        """The music steps back under the voice. With hold=0 it comes up again in every pause, so no pause is ever quiet (both films so far
        were mixed that way). New films: hold=1.6 keeps music and room down across the pauses between lines; they only return
        where nobody speaks for longer. Effects are never held: a hit in a pause must land at full weight. A note meant for a pause goes on fx."""
        N = self.N; mus, fx, amb = self.mus, self.fx, self.amb; vo, r = sf.read(self.voice, dtype="float32"); assert SR == 2 * r, r
        v = np.zeros(N, np.float32); BL, MG = 1 << 20, 1 << 13
        for o in range(0, len(vo), BL):
            a = max(0, o - MG); x = np.zeros(BL + 2 * MG, np.float32); y = vo[a:o + BL + MG]; x[:len(y)] = y
            f = np.fft.rfft(x); y = np.fft.irfft(np.pad(f, (0, len(x) + 1 - len(f))), 2 * len(x)).astype(np.float32) * 2
            y = filt(y, 78, 0); y = y + .30 * filt(y, 2600, 7500); k = 2 * (o - a); e = min(N, 2 * (o + BL)); v[2 * o:e] = y[k:k + e - 2 * o]
        HOP = SR // 100; nh = N // HOP
        def smooth(x, w): c = np.cumsum(np.insert(x, 0, 0.0)); i = np.arange(len(x)); h = w // 2; return (c[np.minimum(i + h, len(x))] - c[np.maximum(i - h, 0)]) / w
        eh = np.sqrt(smooth((v[:nh * HOP].reshape(nh, HOP).astype(np.float64) ** 2).mean(1), 30).clip(0)); oh = np.clip(eh / .035, 0, 1)
        k = int(hold * 100); held = np.max(np.lib.stride_tricks.sliding_window_view(np.concatenate([np.zeros(k), oh]), k + 1), axis=1) if k else oh
        at = np.arange(nh) * HOP + HOP // 2; wide = lambda e: np.concatenate([np.interp(np.arange(a, min(N, a + BL)), at, smooth(e, 26)).astype(np.float32) for a in range(0, N, BL)])
        on = wide(oh); stay = wide(held) if k else on
        ref = np.sqrt(np.mean(np.repeat(eh > .03, HOP) * v[:nh * HOP] ** 2) / (eh > .03).mean()); v *= .115 / ref
        mus *= .80 * (1 - .62 * stay)[:, None]; amb *= (1 - .40 * stay)[:, None]; fx *= .95 * (1 - .45 * on)[:, None]
        bed = mus + amb + fx; n = int(tail * SR); bed[-n:] *= np.linspace(1, 0, n, dtype=np.float32)[:, None]; out = bed + v[:, None]
        pk = np.abs(out).max(); sf.write(path, out / max(1.0, pk / .99), SR, subtype="FLOAT"); db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); sp = on > .9
        print(f"peak {pk:.2f}  voice {db(v[sp]):.1f} dB  bed under voice {db(bed[sp].mean(1)) - db(v[sp]):+.1f}")
        L = [l for b in self.B for l in b.get("lines", []) if l.get("text")]; cut = lambda x, a, b: x[int(a * SR):max(int(b * SR), int(a * SR) + 1)]; b1 = bed.mean(1)
        near = sorted((round(db(cut(b1, l["a"], l["b"])) - db(cut(v, l["a"], l["b"])), 1), i + 1) for i, l in enumerate(L)); near = [x for x in near if x[0] > -10][::-1]
        up = [(i + 1, round(r, 1)) for i, (x, y) in enumerate(zip(L, L[1:])) if y["a"] - x["b"] >= .5 for r in [db(cut(b1, x["b"] + .15, y["a"] - .05)) - db(cut(b1, x["b"] - 1, x["b"]))] if r > 1]
        if L: print(f"lines with the bed less than 10 dB under the voice: {', '.join(f'{n} ({d})' for d, n in near[:12]) or 'none'}\npauses that swell, after line: {', '.join(f'{n} (+{r})' for n, r in up[:12]) or 'none'}")
        return out
