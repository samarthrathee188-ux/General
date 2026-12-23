"""Sound for the ant hill scene, synthesised here so it needs no licence.

python ant_hill_sound.py <timing.json> <voice.wav> <out.wav>
"""
import json, sys
import numpy as np, soundfile as sf

SR = 48000
T = json.load(open(sys.argv[1])); vo, r = sf.read(sys.argv[2], dtype="float32")
N = int(T["dur"] * SR); t = np.arange(N) / SR; rg = np.random.default_rng(1872)
bus = np.zeros((N, 2))
noise = lambda n: rg.standard_normal(n)
def filt(x, lo, hi):
    # zero-phase, 12 dB per octave, done on the spectrum
    f = np.fft.rfftfreq(len(x), 1 / SR); g = np.ones_like(f)
    if lo: g *= 1 / (1 + (lo / np.maximum(f, 1e-6)) ** 4) ** .5
    if hi: g *= 1 / (1 + (f / hi) ** 4) ** .5
    return np.fft.irfft(np.fft.rfft(x) * g, len(x))
def add(x, at, gain=1.0, pan=0.0):
    i = int(at * SR); x = x[: max(0, N - i)]
    bus[i:i + len(x), 0] += x * gain * np.sqrt((1 - pan) / 2 * 1.0) * 1.414
    bus[i:i + len(x), 1] += x * gain * np.sqrt((1 + pan) / 2 * 1.0) * 1.414
def curve(pts): return np.interp(t, *zip(*pts))
def hit(f=46, d=1.6, click=.3):
    n = int(d * SR); q = np.arange(n) / SR
    b = np.sin(2 * np.pi * (f * q + 26 * (1 - np.exp(-q * 14)) / 14)) * np.exp(-q * 3.2)
    return b + click * filt(noise(n), 0, 900) * np.exp(-q * 26)

hole, macro = T["hole"][0] - .3, T["noant"][0] - .2
stick, follow, ruby = T["stick"][0], T["follow"][0], T["ruby"][0]
reveal = ruby + .95
gems, paid = T["gems"][0] - .12, T["paid"][0] - .12
# wind: open desert, gone indoors for the newspaper, thin inside the mound
w = filt(noise(N), 180, 1100); w /= np.abs(w).max()
gust = .55 + .45 * np.sin(2 * np.pi * .13 * t + 1) * np.sin(2 * np.pi * .047 * t)
for ch, ph in ((0, 0), (1, .9)):
    bus[:, ch] += np.roll(w, int(ph * SR)) * gust * curve([(0, 0), (.8, .20), (paid - .05, .17), (paid + .05, .02), (hole - .05, .02), (hole + .05, .15), (macro, .10), (follow, .06), (ruby - .3, 0), (T["dur"], 0)])
# drone: two detuned low notes with a slow opening filter
dr = sum(np.sin(2 * np.pi * f * t + p) * g for f, p, g in ((55, 0, .5), (55.3, 1, .5), (82.4, 2, .25), (110.5, 3, .10), (65.4, 1, .18)))
pulse = 1 + .22 * np.sin(2 * np.pi * .5 * t)
dr = dr * pulse * curve([(0, 0), (2, .05), (gems, .06), (paid, .07), (hole, .05), (macro, .085), (follow, .11), (ruby - .55, .15), (ruby - .25, 0), (reveal - .05, 0), (reveal + .1, .13), (T["dur"] - .9, .10), (T["dur"], 0)])
bus += dr[:, None]
# heartbeat ticks under the tension passage
for i, x in enumerate(np.arange(macro, ruby - .6, .72)): add(hit(52, .35, .15), x, .10 + .012 * i)
add(hit(44, 2.0), .5, .30)                                    # title
for i in range(9):                                            # gems glinting
    n = int(.9 * SR); q = np.arange(n) / SR; f = rg.uniform(2600, 5200)
    add(np.sin(2 * np.pi * f * q) * np.exp(-q * 7) + .4 * np.sin(2 * np.pi * f * 1.507 * q) * np.exp(-q * 11), gems + .15 + i * .33, .018, rg.uniform(-.7, .7))
add(hit(50, 1.0, .8), paid, .28)                              # newspaper lands
def scrape(d, lo, hi, rough):
    n = int(d * SR); q = np.arange(n) / n; g = np.repeat(rg.random(int(d * rough) + 2), int(SR / rough) + 1)[:n]
    return filt(noise(n), lo, hi) * np.sin(np.pi * q) ** .6 * (.35 + .65 * filt(g, 0, 60))
x = scrape(.92, 1400, 5200, 55); add(x / np.abs(x).max(), paid + 1.25, .11)     # the pencil line
add(hit(48, 1.2, .3), hole, .22)
x = scrape(1.2, 220, 2200, 34); add(x / np.abs(x).max(), stick - .25, .30, .25)  # the stick going in
add(hit(60, .5, .9), stick + .82, .26)
x = scrape(.75, 260, 2600, 40); add(x / np.abs(x).max(), follow - .75, .17, .3)  # and out
n = int(1.9 * SR); q = np.arange(n) / n; x = filt(noise(n), 90, 700) * q ** 2.4; add(x / np.abs(x).max(), ruby - .25 - 1.9, .20)  # rush down the bore
add(hit(38, 2.6, .25), reveal, .55)                           # the ruby
for k, f in enumerate((523.3, 784, 1046.5, 1568)):
    n = int(2.6 * SR); q = np.arange(n) / SR; add(np.sin(2 * np.pi * f * q + .3 * np.sin(2 * np.pi * 4.1 * q)) * np.minimum(q / .25, 1) * np.exp(-q * 1.3), reveal, .026 / (1 + .5 * k), (-.4, .4, -.2, .2)[k])
# a small room so nothing sits dry
n = int(1.1 * SR); ir = noise(n) * np.exp(-np.arange(n) / SR * 5.5); ir = filt(ir, 200, 5000); ir /= np.sqrt((ir ** 2).sum())
L = 1 << int(np.ceil(np.log2(N + n)))
for ch in (0, 1): bus[:, ch] += .16 * np.fft.irfft(np.fft.rfft(bus[:, ch], L) * np.fft.rfft(np.roll(ir, ch * 400), L), L)[:N]
assert SR == 2 * r, f"expected a 24 kHz voice, got {r}"
F = np.fft.rfft(vo); v = np.fft.irfft(np.pad(F, (0, len(vo) + 1 - len(F))), 2 * len(vo)) * 2  # exact 2x resample
v = v[:N]; v = np.pad(v, (0, N - len(v)))
env = np.sqrt(filt(v ** 2, 0, 4).clip(0)); duck = 1 - .5 * np.clip(env / .05, 0, 1)
out = bus * duck[:, None] + v[:, None] * 1.0
sf.write(sys.argv[3], out / max(1, np.abs(out).max() / .97), SR)
rms = lambda a, b, y: 20 * np.log10(np.sqrt((y[int(a * SR):int(b * SR)] ** 2).mean()) + 1e-9)
print("bed under speech", round(rms(*T["king"], bus * duck[:, None]) - rms(*T["king"], v), 1), "dB | gap before ruby", round(rms(ruby - .2, ruby - .02, out), 1), "| reveal", round(rms(reveal, reveal + .5, out), 1))
