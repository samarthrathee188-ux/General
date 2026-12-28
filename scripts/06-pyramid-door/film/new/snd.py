"""Sounds the pyramid film needs and synth.py does not have: people without words, cloth on stone, stone, paper, iron, sand, air, rooms.

Every sound is a function of its numbers and its own `seed`, so changing one cue never changes another. Mono in, unless it says stereo.
Nothing is recorded, downloaded or bought. `t_snd.py` beside this file makes the three hardest ones and measures them.
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "studio" / "scene3d" / "film"))
from synth import SR, TAU, T_, norm
from synth import filt as _filt

R = np.random.default_rng
def filt(x, lo=0, hi=0, o=4): return _filt(np.pad(x, 2400), lo, hi, o)[2400:-2400]          # synth's filter runs round the end of a short sound; this one does not
def nz(n, r): return r.standard_normal(int(n)).astype(np.float32)
def rms(x): return float(np.sqrt((np.asarray(x, np.float64) ** 2).mean()) + 1e-12)
def loud(x, w=.05):
    """The loudest `w` seconds, as an rms: what a level in the score refers to."""
    m = x if x.ndim == 1 else np.sqrt((x ** 2).mean(1)); n = max(1, min(int(w * SR), len(m))); c = np.cumsum(np.insert(m.astype(np.float64) ** 2, 0, 0)); return float(np.sqrt((c[n:] - c[:-n]).max() / n) + 1e-12)
def wob(d, rate, r, lo=0., hi=1.):
    """A smooth random curve, `rate` new values a second. Nothing alive runs at one speed."""
    n = int(d * SR); k = max(3, int(d * rate) + 3); v = r.uniform(lo, hi, k); x = np.arange(n) / SR * rate; i = np.minimum(x.astype(int), k - 2); u = x - i; u = u * u * (3 - 2 * u); return (v[i] * (1 - u) + v[i + 1] * u).astype(np.float32)
def shape(x, gain, n=1024):
    """Filter that changes with time. gain(f, t) gets the bins in Hz (row) and the times in s (column)."""
    h = n // 4; w = np.hanning(n + 1)[:-1].astype(np.float32); y = np.concatenate([np.zeros(n, np.float32), x, np.zeros(2 * n, np.float32)]); m = (len(y) - n) // h
    F = np.fft.rfft(np.lib.stride_tricks.sliding_window_view(y, n)[::h][:m] * w, axis=1); f = np.fft.rfftfreq(n, 1 / SR)[None]; t = ((np.arange(m) * h + n / 2 - n) / SR)[:, None]
    Y = np.fft.irfft(F * gain(f, t), n, axis=1) * w; out = np.zeros(len(y), np.float32)
    for k in range(4): z = Y[k::4].reshape(-1); out[k * h:k * h + len(z)] += z.astype(np.float32)
    return out[n:n + len(x)] / 1.5
def band(f, c, w): return np.exp(-(np.log2(np.maximum(f, 20) / c) / w) ** 2)          # a hump round c, w octaves wide
def plus(a, b, g=1.):
    """a + g * b, however long each of them is."""
    y = np.zeros(max(len(a), len(b)), np.float32); y[:len(a)] += a; y[:len(b)] += g * b; return y
def cat(parts, d):
    """[(time, sound, gain)] into one sound of d seconds."""
    y = np.zeros(int(d * SR), np.float32)
    for t, x, g in parts:
        i = max(0, int(t * SR)); x = x[:max(0, len(y) - i)]; y[i:i + len(x)] += x * g
    return y

# ---------------------------------------------------------------- rooms: a room is what comes back
ROOM = {                 # seconds, how fast it dies, low cut, high cut, how much comes back, first echo in ms, how much of that
    "open": (.25, 14., 200, 2500, .03, 0, 0), "giza": (1.3, 4.0, 150, 1300, .05, 420, .10), "tent": (.35, 15., 150, 2200, .22, 9, .1),
    "lattice": (.5, 11., 160, 4500, .20, 7, .15), "lamp": (.4, 13., 150, 3200, .18, 6, .15), "table": (.3, 17., 200, 4200, .12, 4, .1), "bank": (.3, 13., 200, 3000, .05, 0, 0),
    "rubble": (.35, 17., 120, 1500, .24, 3, .2), "passage": (1.4, 5.2, 170, 3800, .42, 3, .45), "chamber": (4.8, 1.45, 110, 2600, .55, 16, .25), "sandroom": (3.2, 2.1, 100, 1500, .40, 30, .1),
    "ship": (.35, 14., 120, 1800, .25, 5, .2), "door": (.6, 8., 80, 420, .9, 0, 0)}
IR = {}
def room(x, name, far=0., wet=1.):
    """Put a mono sound into a place, `far` 0 (at the lens) to 1 (as far as one can hear). Far is quieter, duller and wetter. Stereo out."""
    s, dec, lo, hi, amt, pre, ea = ROOM[name]
    if name not in IR:
        r = R(sum(map(ord, name))); n = int(s * SR); q = np.arange(n) / SR; ir = np.stack([filt(nz(n, r) * np.exp(-q * dec) * (1 - np.exp(-q * 400)), lo, hi) + .5 * filt(nz(n, r) * np.exp(-q * dec * 2.2), hi * .6, hi * 2) for _ in (0, 1)], 1)
        ir /= np.sqrt((ir ** 2).sum(0)); p = int(pre / 1000 * SR)
        if p:
            for k in range(1, 7): ir[min(n - 1, p * k + 7 * k * k), k % 2] += ea * .8 ** k * (-1) ** k
        IR[name] = ir.astype(np.float32)
    ir = IR[name]; n = len(x) + len(ir); L = 1 << int(np.ceil(np.log2(n))); d = filt(x, 0, 16000 * (1 - far) ** 1.8 + 700) if far else x; F = np.fft.rfft(d, L)
    y = np.stack([np.fft.irfft(F * np.fft.rfft(ir[:, c], L), L)[:n] for c in (0, 1)], 1).astype(np.float32) * amt * wet / (1 + 3.2 * far ** 1.3); y[:len(x)] += d[:, None] / (1 + 14 * far ** 1.6); return y

# ---------------------------------------------------------------- people, without a word
V = dict(a=(820, 1260, 2600), o=(560, 900, 2450), A=(700, 1090, 2500), e=(590, 1750, 2550), E=(440, 1980, 2600), u=(330, 820, 2300), x=(500, 1450, 2480), m=(260, 1050, 2200))
FS = SR // 2
def reson(f, F, B):
    g = 1.
    for Fi, Bi in zip(F, B): g = g * Fi * Fi / np.sqrt((Fi * Fi - f * f) ** 2 + (Bi * f) ** 2)
    return g
def _shelf(y): f = np.fft.rfftfreq(len(y), 1 / FS); return np.fft.irfft(np.fft.rfft(y) / np.sqrt(1 + (1700 / np.maximum(f, 1)) ** 6), len(y))    # a forced voice is hard, not only loud
def mouth(d, f0, vow, effort=.5, breathy=.1, tract=1., seed=0, curve=None, open_=None, top=7500):
    """One voice, d seconds: a throat and a mouth that moves between vowels, never through a consonant, so that there is no word in it.
    effort 0 is a mutter, 1 a shout. curve: pitch over the utterance (0 to 1), as a multiple of f0. open_: jaw, 0 to 1."""
    r = R(seed); n = int(d * FS); q = np.arange(n) / FS; u = q / d; up = lambda c: np.interp(q, np.arange(len(c)) * d / (len(c) - 1), c)
    if curve is None: curve = (.86, 1.06, 1.0, .74)
    slow = np.interp(np.arange(n), np.arange(int(d * 28) + 3) * FS / 28, r.normal(0, 1, int(d * 28) + 3)); f = f0 * up(np.array(curve)) * (1 + (.009 + .013 * effort) * slow); ph = TAU * np.cumsum(f) / FS
    cq = np.arange(0, n + 64, 64) / FS; pv = np.array([V[c] for c in vow]) / tract; F = [np.interp(cq / d, np.linspace(0, 1, len(vow)), pv[:, i]) for i in range(3)] + [np.full(len(cq), 3550 / tract), np.full(len(cq), 4500 / tract)]
    if open_ is None: open_ = np.interp(cq, np.arange(int(d * 4) + 3) / 4, r.uniform(.45, 1, int(d * 4) + 3))
    else: open_ = np.interp(cq / d, np.linspace(0, 1, len(open_)), open_)
    F[0] = F[0] * (.62 + .38 * open_) * (1 + .12 * effort); B = np.array([85, 110, 170, 260, 320]) * (1 + .5 * effort); tilt = 1.7 - 1.35 * effort; fc = np.interp(cq, q, f); y = np.zeros(n)
    for k in range(1, int(top / f.min()) + 1):
        a = reson(k * fc, F, B) * k ** -tilt * (k * fc < top); y += np.interp(q, cq, a) * np.sin(k * ph + r.uniform(0, 6))
    if effort > .6: y *= 1 + (.18 + .3 * r.random()) * np.sin(ph / 2 + r.uniform(0, 6)) * np.interp(q, np.linspace(0, d, 6), r.uniform(0, 1, 6))     # a voice that is forced goes rough
    y = y + 8. * effort ** 3 * _shelf(y); m = 2 * (n // 2); y = np.fft.irfft(np.pad(np.fft.rfft(y[:m]), (0, m // 2)), 2 * m) * 2; nn = nz(len(y), r)
    fr = lambda i: np.array(F[i]); air = shape(nn, lambda ff, t: reson(ff, [np.interp(t, cq, fr(i)) for i in range(5)], B * 1.6) * (ff > 250)); y = y / (rms(y) + 1e-9) + breathy * 1.6 * air / (rms(air) + 1e-9)
    Q = np.arange(len(y)) / SR; e = np.minimum(Q / (.05 - .025 * effort), 1) * np.clip((d - Q) / min(.16, d * .3), 0, 1) ** 1.2 * np.interp(Q, cq, .35 + .65 * open_); return (y * e).astype(np.float32)
def person(d, kind, seed):
    """One of many: somebody who shouts, is glad, laughs or mutters for d seconds, with his own height, age and temper.
    Who is glad holds one open cry; four openings a second is how people talk, and the recogniser then guessed at sentences."""
    r = R(seed); tract = r.uniform(.93, 1.08); low = r.random(); y = np.zeros(int(d * SR) + SR, np.float32); vs = "aAeoxE"
    def put(t, x, g=1.):
        i = int(t * SR); x = x[:max(0, len(y) - i)]; y[i:i + len(x)] += x * g
    t = r.uniform(-.5, .35)
    if kind == "laugh":
        t = max(0, t * .5); f = 118 + 130 * low; rate = r.uniform(4.3, 5.9); k = 0
        while t < d:
            run = int(r.integers(4, 10)); v = r.choice(list("aAxe"))
            for i in range(run):
                if t >= d: break
                p = 1.12 - .5 * i / 10; put(t, nz(int(.05 * SR), r) * .10 * np.hanning(int(.05 * SR)).astype(np.float32)); put(t + .035, mouth(r.uniform(.075, .125), f * p * r.uniform(.95, 1.06), v + v, .55, .55, tract, int(r.integers(1 << 30)), (1.06, 1, .86), (.6, 1, .5)), (.95 ** i) * r.uniform(.75, 1.1)); t += 1 / rate * r.uniform(.9, 1.15); rate *= .985
            t += r.uniform(.15, .5)
        return y[:int(d * SR)]
    while t < d:
        if kind == "shout": L, f, eff, br, cv = r.uniform(.3, .95), 185 + 170 * low, r.uniform(.85, 1.), .12, (.8, r.uniform(1.05, 1.3), r.uniform(.95, 1.15), .72); gap = r.uniform(.03, .22)
        elif kind == "glad": L, f, eff, br, cv = r.uniform(.5, 1.3), 150 + 170 * low, r.uniform(.6, .85), .22, (.8, 1.25, r.uniform(1.1, 1.4), .8); gap = r.uniform(.1, .7)
        else: L, f, eff, br, cv = r.uniform(.35, 1.2), 95 + 75 * low, r.uniform(.12, .3), .3, (1., r.uniform(.95, 1.15), r.uniform(.88, 1.02), .84); gap = r.uniform(.15, .9)
        w = r.choice(["aa", "aA", "Aa", "ea", "AA"]) if kind == "shout" else r.choice(["aa", "AA", "aA", "ee", "Ao"]) if kind == "glad" else "".join(r.choice(list(vs), int(r.integers(2, 5)))); a = max(t, 0); put(a, mouth(L, f, w, eff, br, tract, int(r.integers(1 << 30)), cv, (.45, 1, .9, .8, .4) if kind == "glad" else None), r.uniform(.45, 1.25) if kind == "shout" else r.uniform(.7, 1.1)); t = a + L + gap
    return y[:int(d * SR)]
def crowd(d, n, kind, seed=0, deep=False, wash=.5, near=6):
    """Stereo. n different people: `near` of them close and somewhere to the left or right, the others further back, and behind them the same
    people scattered over .5 s: the hundred that nobody can tell apart. deep=False leaves out the big low voice, Belzoni's (kind "glad")."""
    r = R(seed); y = np.zeros((int(d * SR), 2), np.float32); back = np.zeros(int(d * SR), np.float32)
    for i in range(n):
        x = person(d, kind, seed * 1000 + i); x = x / (loud(x, .2)); g = r.uniform(.7, 1.2) if i < near else r.uniform(.16, .36); p = r.uniform(-.85, .85); x = filt(x, 120, 9000 if i < near else r.uniform(3000, 6000)); back += x * g
        y[:, 0] += x * g * np.sqrt((1 - p) / 2); y[:, 1] += x * g * np.sqrt((1 + p) / 2)
    if deep: x = deep_voice(d, seed + 5); y += (x / loud(x, .2) * 1.5)[:, None] * .7
    k = int(.5 * SR); q = np.arange(k) / SR
    for c in (0, 1):
        ir = np.zeros(k, np.float32); at = r.integers(int(.02 * SR), k, 70); ir[at] = r.choice([-1, 1], 70) * np.exp(-at / SR * 4); ir /= np.sqrt((ir ** 2).sum()); L = 1 << int(np.ceil(np.log2(len(back) + k)))
        y[:, c] += wash * filt(np.fft.irfft(np.fft.rfft(back, L) * np.fft.rfft(ir, L), L)[:len(back)].astype(np.float32), 200, 2600)
    return y / loud(y, .4)
def deep_voice(d, seed=0):
    """Belzoni being glad: one big man, an octave under everybody else."""
    return cat([(.15, mouth(1.0, 92, "Aoo", .55, .2, 1.13, seed, (.85, 1.2, 1.05, .8)), 1.), (1.35, mouth(.7, 98, "oA", .5, .2, 1.13, seed + 1, (.9, 1.15, .8)), .8), (2.3, mouth(.8, 88, "oo", .45, .25, 1.13, seed + 2, (1, 1.1, .75)), .6)], d)
def mutter(d, f0, seed=0, tract=1., cut=650):
    """Somebody talking where one cannot hear a word: the tune of it only, through a wall."""
    return filt(filt(person(d, "mutter", seed) if f0 is None else cat([(i * .42 + .03 * (i % 3), mouth(.30 + .1 * (i % 2), f0 * (1.08 - .05 * i % .2), "xoA"[i % 3] + "xAo"[i % 3], .2, .2, tract, seed + i), 1.) for i in range(max(1, int(d / .42)))], d), 90, cut), 0, cut * 1.5)
def hah(seed=0, big=1.0):
    """The breath that a man lets go when the weight is up."""
    return cat([(0, breath(.42, True, big, seed), 1.), (.03, mouth(.2, 118 / big, "AA", .3, .9, big, seed, (1, .9, .7), (.8, 1, .3)) * .12, 1.)], .5)

def breath(d, out=True, big=1.0, seed=0, nose=False, shake=0.):
    """One breath, close. In is brighter and stops; out falls away. big > 1: a longer throat, so lower."""
    r = R(seed); n = int(d * SR); u = np.arange(n) / n; e = (np.minimum(u / .16, 1) * (1 - u) ** 1.3 * 1.6 if out else np.sin(np.pi * np.minimum(u, .999) ** .8) ** 1.1) * (1 + .25 * (wob(d, 9, r) - .5)) * (1 - shake * wob(d, 7, r)); s = 1 / big
    F = [(480, .5, .8), (1350, .42, 1.), (2700, .4, .55), (4600, .5, .16)] if out else [(620, .5, .45), (1750, .4, 1.), (3200, .38, .8), (5600, .5, .3)]
    if nose: F = [(330, .5, .9), (980, .45, 1.), (2300, .5, .30)]
    x = shape(nz(n, r), lambda f, t: sum(a * band(f, c * s * (1 + (-.10 if out else .10) * np.clip(t / d, 0, 1)), w) for c, w, a in F)); return norm(x * e).astype(np.float32)

# ---------------------------------------------------------------- things that rub, run and fall
def grains(d, dens, lo, hi, seed=0, dec=.004, size=1.):
    """Many small hard contacts: sand, grit, rain, dust, salt. dens: how many a second, a number or a list over time."""
    r = R(seed); n = int(d * SR); D = np.interp(np.arange(n), np.linspace(0, n, len(dens)), dens) if np.ndim(dens) else np.full(n, float(dens)); hit = r.random(n) < D / SR; y = np.zeros(n, np.float32)
    for lo_, hi_, g in ((lo, (lo * hi) ** .5, 1.), ((lo * hi) ** .5, hi, .8)):
        x = np.where(hit & (r.random(n) < .6), r.normal(0, 1, n) * r.pareto(2.6, n).clip(0, 5) ** size, 0).astype(np.float32); m = int(dec * 8 * SR); k = nz(m, r) * np.exp(-np.arange(m) / SR / dec); L = 1 << int(np.ceil(np.log2(n + m))); y += g * filt(np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(k, L), L)[:n].astype(np.float32), lo_, hi_)
    return y
def cloth(d, heavy=.4, seed=0, stone=.5, skin=False):
    """One stroke of cloth over stone: it starts, runs and stops. heavy 0 linen, 1 a big man in wool. stone: how much grit is under it."""
    r = R(seed); n = int(d * SR); u = np.arange(n) / n; v = np.sin(np.pi * u ** r.uniform(.62, .85)) ** 1.25 * (.72 + .56 * wob(d, 11, r)); c = (2500 - 1150 * heavy) * (1.35 if skin else 1)
    at = lambda t: np.interp(t, u * d, v); weave = .55 + .9 * wob(d, 46, r) ** 1.5                              # threads catch and let go
    x = shape(nz(n, r), lambda f, t: band(f, c * (.55 + .6 * at(t)), .95) + .5 * heavy * band(f, 330, .7) + .22 * at(t) * band(f, 5200, .6), 512) * v * weave; x /= rms(x)
    g = grains(d, 60 + 520 * stone * v[::480], 1300, 6500, seed + 1, .0016); g = g / (rms(g) + 1e-9) * v; y = x + (.25 + .5 * stone) * g
    if skin: y = y + .8 * norm(filt(nz(n, r), 900, 3800) * v * (np.sin(TAU * np.cumsum(70 + 70 * v) / SR) > .3))
    return norm(y)
def crawl(steps, every, near, far, heavy=.3, seed=0, where="passage", stone=.55, limp=.12, log=None):
    """Stereo. A body going away through a gap, on its elbows: a drag, a knee, a drag, a knee. From `near` to `far` (0 to 1): each one quieter,
    duller and with more of the room in it. This is the film's sound. `log` gets the start of every drag, for the picture."""
    r = R(seed); d = steps * every + 4; y = np.zeros((int(d * SR), 2), np.float32); t = 0.
    for i in range(steps):
        if log is not None: log.append(t)
        k = i / max(1, steps - 1); f = near + (far - near) * k; L = every * r.uniform(.60, .74); a = cloth(L, heavy, seed + 7 * i, stone); a = a / loud(a, .2) * .2; b = thud(.16, 150 - 50 * heavy, seed + 7 * i + 1); s = cat([(0, a, r.uniform(.92, 1.08)), (L * .92, b, .10 + .30 * heavy)], L + .3)
        x = room(s, where, f); j = int(t * SR); x = x[:len(y) - j]; y[j:j + len(x)] += x; t += every * r.uniform(1 - limp, 1 + limp)
    return y
def thud(d=.2, f=110, seed=0, click=.12):
    """Something soft and heavy that is put down: a knee, a purse, a bag."""
    r = R(seed); q = T_(d); return norm(np.sin(TAU * (f * q + 1.2 * (1 - np.exp(-q * 50)))) * np.exp(-q * 9 / d * .55) + click * 4 * filt(nz(len(q), r), 200, 1400) * np.exp(-q * 55)) * np.minimum(q / .003, 1)
def modal(fs, dec, d, seed=0, click=.3, lo=1500, hi=7000, soft=.0006):
    """A hard thing is struck. fs: what it rings at; dec: how fast each dies, per second."""
    r = R(seed); q = T_(d); y = sum(r.uniform(.6, 1) / (1 + .35 * i) * np.sin(TAU * f * r.uniform(.985, 1.015) * q + r.uniform(0, 6)) * np.exp(-q * k) for i, (f, k) in enumerate(zip(fs, dec)))
    return (norm(y) + click * norm(filt(nz(len(q), r), lo, hi)) * np.exp(-q * 260)).astype(np.float32) * np.minimum(q / soft, 1) * np.clip((d - q) / .02, 0, 1)
def stone(size=.2, seed=0, d=None, click=.5):
    """A stone of `size` metres knocks on stone. Big is low."""
    b = 260 / size ** .82; r = R(seed); f = b * np.array([1, 1.58, 2.21, 2.93, 3.7]) * r.uniform(.93, 1.07); f = np.minimum(f, 7000); k = 38 + 26 * np.arange(5) + f * .012; d = d or .12 + .25 * size ** .5; return norm(plus(modal(f, k, d, seed, click, max(700, b), 6500), thud(d, max(48, 95 / (1 + size)), seed + 1), .5 * min(1, size * 1.6)))
def rolling(times, size=.2, seed=0, down=.9, grit=.4):
    """A stone that rolls: knocks at the given times, each a little different, with grit under it; the last one lies still."""
    d = times[-1] + .6; r = R(seed); y = cat([(t, stone(size * r.uniform(.8, 1.2), seed + i), down ** i * r.uniform(.6, 1)) for i, t in enumerate(times)], d); return norm(y) + grit * norm(grains(d, np.interp(np.linspace(0, d, 40), [0, times[-1], times[-1] + .3], [260, 160, 0]), 900, 6000, seed + 90))
def slide(d=.8, seed=0, n=26, size=.05):
    """A patch of loose stones that runs away under a foot, the last one alone. The same sound twice in the film."""
    r = R(seed); t = np.sort(d * r.beta(1.1, 2.0, n)); t[0] = 0; t = np.append(t, d * 1.18); return norm(norm(cat([(a, stone(size * r.uniform(.5, 1.9), seed + i, .09), r.uniform(.25, .9)) for i, a in enumerate(t)], d * 1.18 + .4)) + .30 * norm(grains(d * 1.18 + .4, np.interp(np.linspace(0, 1, 30), [0, .2, .7, .85, 1], [600, 900, 500, 0, 0]), 700, 5000, seed + 50)))
def fall(seed=0):
    """The one great stone of the film: two and a half tonnes, .9 m down, on to two others. Low, short, dead: no boom and no tail, because
    broken stone swallows it. The middle of it (200 to 900 Hz) is there on purpose: a telephone plays nothing below that."""
    r = R(seed); d = 1.5; q = T_(d); f = 46 + 34 * np.exp(-q * 26); low = np.sin(TAU * np.cumsum(f) / SR) * np.exp(-q * 7.5); body = sum(a * np.sin(TAU * g * q + p) * np.exp(-q * k) for g, k, a, p in ((88, 11, .8, .4), (131, 15, .7, 2), (212, 20, .75, 1), (318, 26, .65, 3), (447, 33, .5, 5), (631, 42, .35, 2)))
    hit = filt(nz(len(q), r), 180, 2600) * np.exp(-q * 48); crush = filt(nz(len(q), r), 90, 900) * np.exp(-q * 13); second = np.where(q > .052, np.exp(-np.maximum(q - .052, 0) * 60), 0) * filt(nz(len(q), r), 300, 3500)       # it lands on one stone, then on the other
    y = .62 * norm(low) + .85 * norm(body) + 1.25 * norm(hit) + 1.0 * norm(crush) + .75 * norm(second); return np.tanh(2.2 * norm(y) * np.minimum(q / .0015, 1) * np.clip((d - q) / .4, 0, 1)).astype(np.float32)
def grind(d, seed=0, low=.6, r_=None):
    """Granite against granite, slowly: it catches and lets go."""
    r = R(seed); n = int(d * SR); q = np.arange(n) / SR; e = np.minimum(q / .06, 1) * np.clip((d - q) / .05, 0, 1); p = np.cumsum(38 + 34 * wob(d, 6, r)) / SR; tick = np.exp(-((p % 1) * 7)); x = filt(nz(n, r), 70, 520) * low * 2.2 + filt(nz(n, r), 600, 3200) * .8 * tick + .4 * filt(nz(n, r) * tick, 180, 900) * 2; return norm(x * e * (.7 + .5 * wob(d, 8, r)))
def scrape(d, lo=900, hi=5000, seed=0, rate=90):
    """A thin hard thing drawn over a rough one: a nail, a stick, the foot of a lamp."""
    r = R(seed); n = int(d * SR); u = np.arange(n) / n; p = np.cumsum(rate * (.7 + .6 * wob(d, 7, r))) / SR; return norm(filt(nz(n, r) * (.35 + np.exp(-((p % 1) * 6))), lo, hi) * np.sin(np.pi * u ** .8) ** .7)
def paper(kind="turn", seed=0, d=None):
    """turn: a big leaf goes over and lies down. smooth, fold, crush, settle, drop."""
    r = R(seed); D = d or dict(turn=.95, smooth=.6, fold=.5, crush=1.6, settle=.9, drop=.5)[kind]; n = int(D * SR); u = np.arange(n) / n; air = lambda c, w: shape(nz(n, r), lambda f, t: band(f, c * (1 + .5 * np.sin(np.pi * np.clip(t / D, 0, 1))), w), 512); crack = lambda dens, g: g * norm(grains(D, dens, 1100, 7500, seed + 3, .003))
    if kind == "turn": e = np.interp(u, [0, .1, .42, .62, .70, .74, 1], [0, .35, 1, .5, .15, .8, 0]); return norm(norm(air(2300, .9)) * e + crack(np.interp(u[::480], [0, .15, .6, .72, .78, 1], [500, 90, 60, 700, 80, 0]), .6) * np.maximum(e, .15) + cat([(.70 * D, thud(.16, 170, seed), .45)], D))
    if kind == "smooth": return norm(norm(air(1900, .8)) * np.sin(np.pi * u ** .7) + .3 * crack(120, 1) * np.sin(np.pi * u))
    if kind == "fold": return norm(crack(np.interp(u[::480], [0, .2, .5, 1], [200, 900, 300, 0]), 1.) + .5 * norm(air(2600, .8)) * np.sin(np.pi * u))
    if kind == "crush": return norm(crack(np.interp(u[::480], [0, .15, .5, .85, 1], [60, 420, 900, 260, 0]), 1.) * (.3 + wob(D, 9, r)) + .25 * norm(air(3000, .8)) * np.sin(np.pi * u))
    if kind == "settle": return norm(crack(np.interp(u[::480], [0, .1, .4, 1], [0, 160, 40, 0]), 1.) + .5 * norm(air(1500, .7)) * np.exp(-u * 5))
    return norm(cat([(0, thud(.2, 150, seed, .4), 1.), (.0, crack(np.exp(-u[::480] * 9) * 700, .7), 1.)], D))
def pen(d, rate=5., hard=.5, seed=0):
    """Strokes of a nib on paper, never quite even. rate: strokes a second. hard 0 a reed, 1 a steel pen that digs."""
    r = R(seed); y = np.zeros(int(d * SR), np.float32); t = .02
    while t < d - .08:
        L = r.uniform(.55, .9) / rate; x = scrape(L, 1500 + 1500 * hard, 5500 + 3500 * hard, int(r.integers(1 << 30)), 130 + 120 * hard) * r.uniform(.5, 1); i = int(t * SR); x = x[:len(y) - i]; y[i:i + len(x)] += x; t += r.uniform(.85, 1.25) / rate + (r.uniform(.1, .3) if r.random() < .13 else 0)
    return norm(y)
def sand(d, dens=(900, 900), seed=0, wide=1.): return norm(grains(d, np.array(dens, float), 1400, 9000, seed, .0009) + .7 * wide * filt(nz(d * SR, R(seed + 2)), 900, 6000) * np.interp(np.arange(int(d * SR)), np.linspace(0, d * SR, len(dens)), np.array(dens) / max(dens)) * .06)

# ---------------------------------------------------------------- things that are put down, struck and shut
def coin(kind="silver", seed=0):
    """silver: the sixpence on a palm, bright, one tip-over .16 s later. worn: the piastre, lower and duller. ring: one coin in a tin."""
    if kind == "silver": a = modal((5900, 8700, 11900), (62, 85, 120), .16, seed, .25, 3000, 11000); return cat([(0, a, 1.), (.165, a, .33)], .4)
    if kind == "worn": a = modal((2450, 3900, 5600), (120, 150, 200), .1, seed, .35, 1200, 5000); return cat([(0, a, 1.), (.17, a, .25)], .35)
    return modal((3100, 4700, 7300, 9100), (9, 12, 18, 26), .7, seed, .3)
def purse(clinks=3, seed=0):
    r = R(seed); return norm(cat([(0, thud(.22, 115, seed, .25), 1.)] + [(.02 + .05 * i + r.uniform(0, .03), modal(r.uniform(.9, 1.1) * np.array([3300, 5200, 7600]), (40, 55, 80), .2, seed + i, .2), .30 * .8 ** i) for i in range(clinks)], .5))
def wood(kind="knock", seed=0):
    """knock: a knuckle on a table. put: a lamp, a book, a stick is put down. fall: a chair goes over. bump: a boat."""
    if kind == "knock": return norm(modal((205, 420, 790, 1330), (42, 55, 75, 110), .22, seed, .35, 900, 4000, .001))
    if kind == "put": return norm(plus(modal((170, 340, 610, 980), (55, 60, 85, 120), .2, seed, .25, 700, 3000, .002), thud(.2, 95, seed), .5))
    if kind == "bump": return norm(plus(modal((92, 171, 288, 455), (16, 21, 30, 45), .5, seed, .12, 400, 2000, .004), thud(.4, 62, seed), .5))
    r = R(seed); return cat([(0, wood("bump", seed), 1.), (.02, wood("knock", seed + 1), .8), (.17, wood("knock", seed + 2), .45), (.27, wood("put", seed + 3), .25)], .8)
def creak(d=1.2, f=430, seed=0, rate=(18, 46)):
    """Wood or rope under a weight: it sticks and slips, faster when it gives."""
    r = R(seed); n = int(d * SR); q = np.arange(n) / SR; p = np.cumsum(rate[0] + (rate[1] - rate[0]) * np.sin(np.pi * q / d) ** 2 * (.7 + .6 * wob(d, 5, r))) / SR; tick = np.where(np.diff(np.floor(p), prepend=0) > 0, r.uniform(.5, 1, n), 0).astype(np.float32); k = T_(.06); ir = sum(np.exp(-k * (60 + 25 * i)) * np.sin(TAU * f * m * k) / (1 + .5 * i) for i, m in enumerate((1, 1.93, 3.1, 4.6))); L = 1 << int(np.ceil(np.log2(n + len(k))))
    return norm(np.fft.irfft(np.fft.rfft(tick, L) * np.fft.rfft(ir, L), L)[:n] * np.sin(np.pi * q / d) ** .8).astype(np.float32)
def iron(kind="set", seed=0):
    """set: a lever goes under granite. thud: a hatchet in set rubble. ring: the same hatchet on granite. snap: it breaks. blade: iron on iron."""
    if kind == "set": return norm(cat([(0, modal((730, 1490, 2810, 4350), (30, 34, 45, 60), .25, seed, .5), 1.), (.03, scrape(.18, 1200, 5500, seed + 1, 160), .4)], .35))
    if kind == "thud": return norm(plus(modal((390, 820, 1500), (75, 90, 120), .12, seed, .9, 1200, 5200), thud(.12, 120, seed), .7))
    if kind == "ring": return norm(modal((2870, 4640, 6900), (9, 13, 20), .7, seed, .5) + .35 * modal((520, 990), (60, 80), .7, seed + 1, .3))
    if kind == "snap": return norm(cat([(0, modal((3300, 5150, 7800, 9600), (22, 30, 42, 60), .5, seed, 1.4, 2500, 12000), 1.), (.004, thud(.1, 160, seed), .6)] + [(.05 + .083 * i, modal((4100, 6200), (60, 80), .06, seed + i, .1), .10 * .7 ** i) for i in range(6)], .7))
    r = R(seed); return norm(modal(r.uniform(.8, 1.25) * np.array([1730, 2960, 4480, 6350]), (7, 9, 14, 20), .8, seed, .5))
def heave(seed=0):
    """Stereo, dry: iron finds the edge, four chests let go, granite comes up .4 s and down one centimetre on to the stones."""
    return cat([(0, iron("set", seed), .5), (.14, grind(.42, seed + 1), .8), (.60, stone(.7, seed + 2), 1.), (.64, hah(seed + 3, 1.05), .22), (.72, hah(seed + 4, .95), .16)], 1.3)
def tap2(seed=0): return cat([(0, stone(.10, seed), 1.), (.15, stone(.10, seed + 1), .8)], .4)
def step(kind="grit", seed=0, heavy=.6):
    r = R(seed); g = dict(grit=(700, 5200, 520), sandy=(1100, 7000, 700), bare=(500, 2600, 160), stone=(400, 3200, 220), plank=(300, 2200, 90))[kind]; d = .28
    y = norm(grains(d, np.interp(np.linspace(0, 1, 28), [0, .12, .5, 1], [g[2], g[2] * 1.6, g[2] * .5, 0]), g[0], g[1], seed, .002)) * (.35 if kind in ("bare", "stone", "plank") else .75)
    return norm(cat([(0, y, 1.), (0, thud(.16, 125 - 45 * heavy, seed), .3 + .6 * heavy)] + ([(0, wood("bump", seed), .8)] if kind == "plank" else []), .5))
def steps(times, kind="grit", seed=0, heavy=.6, away=None, where="open"):
    """Stereo. Feet at the given times, each a different one. away: how far the last one is, 0 to 1."""
    d = times[-1] + 1.2; y = np.zeros((int((d + 4) * SR), 2), np.float32)
    for i, t in enumerate(times):
        x = room(step(kind, seed + 3 * i, heavy) * R(seed + i).uniform(.75, 1), where, 0 if away is None else away * i / max(1, len(times) - 1)); j = int(t * SR); y[j:j + len(x)] += x[:len(y) - j]
    return y
def bead(seed=0): a = modal((2300, 3850, 5400), (95, 120, 160), .07, seed, .3); return cat([(0, a, .6), (.045, a, 1.)], .15)
def beads(n, every=1., seed=0, log=None):
    r = R(seed); L = [(i * every + r.uniform(-.03, .03) * (i > 0), bead(seed + i), r.uniform(.7, 1)) for i in range(n)]
    if log is not None: log += [t for t, _, _ in L]
    return cat(L, n * every + .2)
def pistol(near=False, seed=0):
    """far: a small dry crack, and then the desert answers from three sides. near: close, sharp, no tail."""
    r = R(seed); q = T_(.25); c = filt(nz(len(q), r), 350, 9000 if near else 3000) * np.exp(-q * (55 if near else 80)) + .7 * filt(nz(len(q), r), 90, 500) * np.exp(-q * 32) * (1.3 if near else .5); c = norm(c * np.minimum(q / .0006, 1))
    if near: return c
    D = 3.4; y = cat([(0, c, 1.)] + [(t, filt(c, 150, h), g) for t, h, g in ((.41, 1500, .20), (.86, 1100, .15), (1.32, 800, .11))], D); T = T_(D); return y + .10 * norm(filt(nz(len(T), r), 140, 850)) * np.minimum(T / .12, 1) * np.exp(-T * 1.7)
def string(m, seed=0):
    """The film's own line falls: one gut string, plucked once, very dry. m: MIDI note."""
    from synth import pizz
    return pizz(m, 1.1)
def shutter(seed=0): return cat([(0, modal((1900, 3300, 5200), (120, 150, 190), .06, seed, .8), 1.), (.055, modal((1500, 2700), (110, 140), .06, seed + 1, .7), .7)], .2)
def buckle(seed=0): return cat([(0, modal((2600, 4300), (45, 60), .15, seed, .4), .7), (.07, modal((1900, 3500), (60, 80), .12, seed + 1, .5), 1.)], .3)
def chain(d, seed=0, tight=None):
    """A measuring chain, link by link; at `tight` seconds it snaps straight and hums."""
    r = R(seed); y = cat([(t, modal(r.uniform(.8, 1.25) * np.array([2100, 3700, 5900]), (40, 55, 70), .15, seed + i, .3), r.uniform(.15, .6)) for i, t in enumerate(np.sort(r.uniform(0, tight or d, int(14 * (tight or d)))))], d)
    return norm(y) if tight is None else norm(norm(y) * .6 + cat([(tight, iron("blade", seed + 77), 1.), (tight + .01, np.sin(TAU * 196 * T_(.6)) * np.exp(-T_(.6) * 6), .35)], d))
def tick(f=2600, seed=0): return modal((f, f * 1.62), (120, 170), .06, seed, .3)
def flame(d, seed=0):
    """A candle by itself: air that trembles, and now and then a crumb of the wick."""
    r = R(seed); n = int(d * SR); x = filt(nz(n, r), 180, 1100) * (.45 + .9 * wob(d, 5, r) ** 2); w = grains(d, 1.3, 1600, 6000, seed + 1, .003, 1.); return norm(x / rms(x) + .5 * np.clip(w / (np.abs(w).max() + 1e-9), -1, 1) * 6)

# ---------------------------------------------------------------- the air of a place, stereo, as long as it is needed
def st(f): return np.stack([f(0), f(1)], 1)
def wind(d, seed=0, body=420, thin=0.):
    """Air over stone. thin 0 at the ground, 1 at the top of a pyramid. No whistle."""
    a = R(seed); w = wob(d, .45, a);
    def one(c):
        r = R(seed + 11 + c); n = int(d * SR); g = .35 + .65 * w * (.8 + .4 * wob(d, 1.7, r)); return (filt(nz(n, r), 160 + 260 * thin, body * 2) * g + .33 * filt(nz(n, r), 1200, 4200) * g ** 2 * (.5 + thin)) * .5
    y = st(one); return y / rms(y)
def tone(d, seed=0, lo=70, hi=420, hiss=.05):
    """What a closed place sounds like when nobody moves in it. Never nothing."""
    def one(c): r = R(seed + c); n = int(d * SR); return filt(nz(n, r), lo, hi) + hiss * filt(nz(n, r), 1500, 5000)
    y = st(one); return y / rms(y)
def water(d, seed=0, every=1.7, wide=1.):
    """Slow water against wood or reeds: laps, and a bubble in some."""
    r = R(seed); y = np.zeros((int(d * SR), 2), np.float32); t = r.uniform(0, .6)
    while t < d - .3:
        L = r.uniform(.5, 1.1); x = norm(shape(nz(L * SR, r), lambda f, q: band(f, 900 - 420 * np.clip(q / L, 0, 1), .8))) * np.sin(np.pi * (np.arange(int(L * SR)) / (L * SR)) ** .6) ** 1.4 * r.uniform(.4, 1)
        for _ in range(int(r.integers(0, 4))): b = T_(.05); k = int(r.uniform(.1, .7) * len(x)); z = np.sin(TAU * np.cumsum(r.uniform(420, 900) * (1 + 7 * b)) / SR) * np.exp(-b * 70) * r.uniform(.1, .3); z = z[:len(x) - k]; x[k:k + len(z)] += z
        p = r.uniform(-.6, .6) * wide; i = int(t * SR); x = x[:len(y) - i].astype(np.float32); y[i:i + len(x), 0] += x * np.sqrt((1 - p) / 2); y[i:i + len(x), 1] += x * np.sqrt((1 + p) / 2); t += every * r.uniform(.6, 1.4)
    y += .10 * tone(d, seed + 5, 250, 1200, .1); return y / rms(y)
def street(d, seed=0):
    """Cairo behind a wooden lattice: people without words, a hoof, a pan. All of it further away than the paper."""
    y = crowd(d, 9, "mutter", seed, near=0, wash=.8); y = np.stack([filt(y[:, c], 150, 1300) for c in (0, 1)], 1); r = R(seed + 3)
    for t in np.arange(.7, d - .5, 1.9): i = int((t + r.uniform(-.4, .4)) * SR); x = room(norm(modal((1300, 2350, 3600), (22, 30, 45), .3, int(t * 100), .2)) * r.uniform(.08, .22), "lattice", .5); x = x[:len(y) - i]; y[i:i + len(x)] += x
    return y / rms(y)
def rain(d, seed=0): y = st(lambda c: norm(grains(d, 420, 1500, 8000, seed + c, .0012)) + .5 * norm(filt(nz(d * SR, R(seed + 9 + c)), 700, 5000)) * .5); return y / rms(y)
def ship(d, seed=0): y = .7 * water(d, seed, 2.6) + .6 * tone(d, seed + 3, 60, 240, .02); y[:, 0] += .5 * cat([(t, creak(1.3, 260, seed + i, (9, 22)), .8) for i, t in enumerate(np.arange(.3, max(.4, d - 1.4), 2.9))], d); return y / rms(y)
def crickets(d, seed=0):
    def one(c): r = R(seed + c); q = T_(d); return sum(np.sin(TAU * f * q) * (np.sin(TAU * p * q + s) > .55) * (np.sin(TAU * 1.1 * q * k + s) > -.2) * .3 for f, p, s, k in ((4150, 31, 0, 1), (4420, 27, 2, .8))) * (.6 + .4 * wob(d, 1, r))
    y = st(one); return y / rms(y)
def bird(kind="kite", seed=0):
    """kite: one falling, trembling whistle, very far. lark: half a second of quick notes. dawn: three soft notes."""
    if kind == "kite": q = T_(1.5); return np.sin(TAU * np.cumsum((3100 - 900 * (q / 1.5) ** .7) * (1 + .03 * np.sin(TAU * 11 * q) * (q > .35))) / SR) * np.sin(np.pi * (q / 1.5) ** .5) ** 1.5
    r = R(seed); L = [(i * .052, r.uniform(3300, 5200), .042) for i in range(9)] if kind == "lark" else [(0, 2650, .13), (.21, 2950, .10), (.36, 2480, .19)]; d = L[-1][0] + .25
    return cat([(t, np.sin(TAU * np.cumsum(np.linspace(f, f * r.uniform(.85, 1.2), int(l * SR))) / SR) * np.hanning(int(l * SR)), .8) for t, f, l in L], d)

# ---------------------------------------------------------------- the narrator, before the mix
def ready(x, sr, lines, cap=-3.0, ride=None):
    """The voice as it goes into the mixer. (1) The s: whatever lies over 4.2 kHz is held at `cap` dB against the voice's own level, for as long
    as it sticks out and no longer. The mixer lifts 2.6 to 7.5 kHz by up to 2.3 dB afterwards, so the cap allows for that. (2) `ride`: dB a tone,
    e.g. {"close": -2}: he leans in, we do not turn him up. Gains change only in the pauses between lines."""
    n = len(x); f = np.fft.rfftfreq(n, 1 / sr); hp = 1 / np.sqrt(1 + (4200 / np.maximum(f, 1e-6)) ** 10); hi = np.fft.irfft(np.fft.rfft(x) * hp, n).astype(np.float32); low = x - hi
    h = sr // 500; m = n // h; e = np.sqrt((hi[:m * h].reshape(m, h).astype(np.float64) ** 2).mean(1)); e = np.maximum.reduce([np.roll(e, k) for k in (-2, -1, 0, 1, 2)]); full = np.sqrt((x[:m * h].reshape(m, h).astype(np.float64) ** 2).mean(1)); ref = np.sqrt((full[full > .01] ** 2).mean())
    g = np.minimum(1, ref * 10 ** (cap / 20) / np.maximum(e, 1e-9)); k = np.hanning(9); k /= k.sum(); g = np.convolve(g, k, "same"); y = low + hi * np.interp(np.arange(n), np.arange(m) * h + h / 2, g).astype(np.float32)
    if ride:
        at, v = [0.], [0.]
        for a, b in zip([None] + lines, lines):
            t = b["a"] if a is None else (a["b"] + b["a"]) / 2; w = .0 if a is None else min(.12, (b["a"] - a["b"]) / 2); p = 0. if a is None else ride.get(a.get("tone", "-"), 0.); q = ride.get(b.get("tone", "-"), 0.); at += [t - w, t + w + 1e-4]; v += [p, q]
        y = y * (10 ** (np.interp(np.arange(n) / sr, at, v) / 20)).astype(np.float32)
    return y, dict(held=float((g < .98).mean()), most=float(20 * np.log10(g.min())))
