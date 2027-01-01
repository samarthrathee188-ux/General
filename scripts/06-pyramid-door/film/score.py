"""Everything the viewer hears in "He Found the Pyramid's Door. He Couldn't Fit", besides the voice.

    python score.py <timing.json> <vo.wav> <mix.wav> [--bed bed.npy]      # two to four minutes, 5 GB; --bed: the sounds alone, to measure

No time in this file is typed. `W(line, "word", +s)` is a word of the narrator (film/words.json), `A`, `Z` and `H` the start and the end of a line
and the hold after it. A level is dB against the voice AS IT ENDS UP IN THE MIX: the mixer pushes everything down under the voice, undo()
takes that back, sample by sample, so no room swells in a pause. Cues with `hit=` are contacts: they are written to film/hits.json, and the picture takes its times from there. If a picture has to move, change the offset here and draw again.
The sheet is ../sound.md. The sounds are made in new/snd.py, on studio/scene3d/film/synth.py.
"""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE / "new"))
from snd import *
from synth import Mix, strings, pizz

OUT = Path(sys.argv[3]); M = Mix(sys.argv[1], sys.argv[2]); LN = [l for b in M.J["beats"] for l in b["lines"] if l.get("text")]; HD = {}
for b in M.J["beats"]:
    for x, y in zip(b["lines"], b["lines"][1:]):
        if y.get("hold"): HD[LN.index(x) + 1] = (y["a"], y["b"])
WD = json.loads((HERE / "words.json").read_text(encoding="utf-8")); low_ = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
# the recogniser's label lies inside the closed lips before these words; the lips open so much later (energy of the voice, 1/50 s)
LATE = {(52, "down"): .26, (35, "plowed"): .18, (142, "pieri"): .16, (119, "business"): .16, (103, "dropped"): .15, (50, "companions"): .14, (24, "pounds"): .12, (24, "explosions"): .12, (192, "argean"): .12, (110, "opened"): .11, (171, "bulk"): .10, (72, "granite"): .10, (184, "papers"): .08, (94, "crystals"): .08}
def W(n, w, d=0., k=1): L = [a for q, a, b in WD[n - 1]["words"] if low_(q) == low_(w)]; return L[k - 1] + LATE.get((n, low_(w)), 0.) + d
def A(n, d=0.): return LN[n - 1]["a"] + d
def Z(n, d=0.): return LN[n - 1]["b"] + d
def H(n, d=0.): return HD[n][0] + d
def HE(n, d=0.): return HD[n][1] + d

# ---------------------------------------------------------------- the voice, and how far the mixer will push things down under it
import soundfile as sf
vo, sr = sf.read(sys.argv[2], dtype="float32"); vo, S = ready(vo, sr, LN, cap=-3.0, ride={"close": -2.8, "urgent": .3}); M.voice = str(OUT.with_suffix(".vo.wav")); sf.write(M.voice, vo, sr, subtype="FLOAT")
print(f"voice: the s is held back in {S['held']:.1%} of the time, by {-S['most']:.1f} dB at most; close lines 2.8 dB softer, urgent ones .3 louder")
h_ = sr // 100; e_ = (vo[:len(vo) // h_ * h_].reshape(-1, h_).astype(np.float64) ** 2).mean(1); sm = lambda x, w: np.convolve(x, np.ones(w) / w, "same"); oh = np.clip(np.sqrt(sm(e_, 30)) / .035, 0, 1); on_ = sm(oh, 26); held_ = sm(np.max(np.lib.stride_tricks.sliding_window_view(np.concatenate([np.zeros(160), oh]), 161), axis=1), 26)
def undo(bus, i, n): k = np.arange(i, i + n) / 480 - .5; a = np.arange(len(on_)); return 1 / (.95 * (1 - .45 * np.interp(k, a, on_)) if bus is M.fx else 1 - .40 * np.interp(k, a, held_) if bus is M.amb else .80 * (1 - .62 * np.interp(k, a, held_)))

HITS, RUNS, HUSH = {}, {}, []; REF = .115
def runs(name, t, log): RUNS[name] = [round(float(t + x), 3) for x in log]          # many contacts in a row: drags, steps, blows, beads, breaths
def put(t, x, db, where="open", far=0., pan=0., hit=None, bus=None, w=.05, wet=1.):
    """x at t; its loudest 1/20 s ends up `db` against the voice."""
    bus = M.fx if bus is None else bus; y = room(x, where, far, wet) if x.ndim == 1 else x; g = REF * 10 ** (db / 20) / loud(y, w); i = int(t * SR); y = y[max(0, -i):]; i = max(0, i); y = y[:M.N - i]
    if hit: HITS[hit] = round(float(t), 3)
    g = (g * undo(bus, i, len(y))).astype(np.float32); bus[i:i + len(y), 0] += y[:, 0] * g * np.sqrt(1 - pan); bus[i:i + len(y), 1] += y[:, 1] * g * np.sqrt(1 + pan)
def air(a, b, f, db, fi=.06, fo=.06, bus=None, to=0.):
    """A place from a to b: f(seconds) makes it, `db` is its mean level under the voice; `to`: how many dB it has changed by the end."""
    y = f(b - a); q = np.arange(len(y)) / SR; e = np.minimum(q / fi, 1) * np.clip((q[-1] - q) / fo, 0, 1) * 10 ** (to * q / q[-1] / 20); bus = M.amb if bus is None else bus; i = int(a * SR); y = y[:M.N - i]; bus[i:i + len(y)] += y * (e[:len(y)] * undo(bus, i, len(y)) * REF * 10 ** (db / 20) / rms(y))[:, None].astype(np.float32)
def hush(a, b, to=0., r=.04): HUSH.append((a, b, to, r))
def feet(t, n, every, kind, db, where="open", far=(0., 0.), heavy=.6, seed=0, fall_=0., pan=0., hit=None, swing=.05):
    r = R(seed + 1); T = [i * every + (r.uniform(-swing, swing) * every if i else 0) for i in range(n)]
    if hit: runs(hit + ', every step', t, T)
    for i in range(n): k = i / max(1, n - 1); put(t + T[i], step(kind, seed + 5 * i, heavy), db + fall_ * k + r.uniform(-1.5, 1), where, far[0] + (far[1] - far[0]) * k, pan, hit if i == 0 else None)
def dig(d, seed=0, men=7, kind="thud", log=None):
    """Hatchets on set rubble, or shovels in sand. Every man has his own beat, and no two blows fall together."""
    r = R(seed); y = np.zeros((int(d * SR), 2), np.float32); T = sorted(t for m in range(men) for t in np.arange(r.uniform(0, 1.8), d, r.uniform(1.5, 2.1))); last = -.09
    for i, t in enumerate(T):
        t += r.uniform(-.08, .08)
        if t - last < .09 or t < 0: t = last + .09 + r.uniform(0, .04)
        if t > d - .02: break
        last = t; log is None or log.append(t); x = room((iron("thud", seed + i) if kind == "thud" else norm(grains(.22, [200, 2600, 900, 0], 900, 6500, seed + i, .0012))) * r.uniform(.5, 1), "giza" if kind == "thud" else "open", r.uniform(.05, .45)); j = int(t * SR); x = x[:max(0, len(y) - j)]; p = r.uniform(-.7, .7); y[j:j + len(x), 0] += x[:, 0] * np.sqrt(1 - p); y[j:j + len(x), 1] += x[:, 1] * np.sqrt(1 + p)
    return y
def mono_(f): return lambda d: np.repeat(f(d)[:, None], 2, 1)
quiet = lambda s=0: lambda d: tone(d, 700 + s, 80, 340, .035)              # a closed place
granite = lambda s=0: lambda d: tone(d, 720 + s, 140, 380, .05)             # the passage: narrow, so its air is higher
hall = lambda s=0: lambda d: tone(d, 740 + s, 55, 240, .03)                 # the great room: its air is lower
candle = lambda s=0: mono_(lambda d: flame(d, 760 + s))
NOON = crowd(4.6, 30, "glad", 41, False, .4, 7); BIG = deep_voice(4.6, 46); NK = loud(NOON, .4); BK = loud(BIG, .2)
def noon(d, belzoni=True):
    """The shout at the door. The second time the same sound, and the deep voice is not in it."""
    n = int(d * SR); y = NOON[:n] / NK + (.62 * BIG[:n, None] / BK if belzoni else 0); y = np.pad(y, ((0, n - len(y)), (0, 0))) if len(y) < n else y; return y.astype(np.float32)
LAUGH = crowd(2.1, 18, "laugh", 4, wash=.35, near=6)
SHOULDER = lambda: cat([(0, cloth(.78, .9, 29, .7)[:int(.755 * SR)], .6), (.75, thud(.18, 105, 30, .3), .9)], 1.0)        # his shoulder meets the granite: used twice, unchanged
BREATH = lambda: cat([(0, breath(1.05, True, 1.18, 31), 1.), (1.02, breath(.5, False, 1.18, 32), .8)], 1.6)              # the breath of the first minute: used three times

# ================================================================ 1. The giant
air(0.0, A(5), lambda d: .8 * crowd(d, 13, "mutter", 11, near=2, wash=.6) + .10 * wind(d, 12, 300), -19, .02, .004)
put(A(1, -.17), creak(1.75, 360, 13, (14, 40)), -11, "tent", hit="1 chair starts to creak"); put(W(1, "pyramid", .08), coin("ring", 14), -20, "tent", .35, .5)
put(W(2, "sixpence"), coin("silver", 2), -9, "tent", hit="2 sixpence touches his palm", wet=.5); hush(W(2, "and"), W(2, "booth", .25), .42, .3)
put(W(3, "on"), thud(.2, 130, 15, .35), -13, "tent", 0, -.3, hit="3 first man lands"); put(W(3, "shoulders"), thud(.18, 150, 16, .5), -12, "tent", 0, .3, hit="3 second man lands"); put(W(3, "arms"), cloth(.45, .8, 17, .1), -14, "tent", hit="3 third man in his arms")
feet(W(3, "tall", .16), 4, .2, "plank", -14, "tent", (.0, .0), .3, 18, 3, hit="3 thin man starts to run"); put(W(3, "hanging"), cat([(0, thud(.12, 210, 19, .8), 1.), (.09, thud(.12, 230, 20, .8), .9)], .4), -10, "tent", hit="3 thin man is on")
put(W(4, "the"), wood("knock", 21), -9, "tent", .1, hit="4 the showman's stick")
def bench(s): r = R(s); return cat([(r.uniform(0, .7), x, g) for k in range(12) for x, g in ((wood("bump", s + k), .5), (step("plank", s + 20 + k, .5), .7), (cloth(.4, .5, s + 40 + k, .1), .4))], 1.4)
put(W(4, "showman"), room(bench(1300), "tent") * [1, .35] + room(bench(1400), "tent") * [.35, 1], -14, hit="4 the crowd gets up")
i = int((A(5) - W(4, "pyramid", .27)) * SR); put(W(4, "pyramid", .27), LAUGH[:i] * np.interp(np.arange(i) / i, [0, .4, .55, 1], [.12, .22, 1, 1])[:, None].astype(np.float32), -3, hit="4 the laugh starts"); HITS["5 the cut, all sound stops"] = round(A(5), 3)
hush(A(5), A(5, .3), 0, .004)
air(A(5, .3), A(6), lambda d: wind(d, 22), -23, .5, .05); put(W(5, "egypt", .31), bird("kite", 23), -27, "giza", .6, .5)
air(A(6), A(11, -.09), granite(), -32)
put(W(6, "slab", .06), thud(.25, 95, 24, .5), -14, "passage", hit="6 he leans on the wall")
for t, s, h in ((W(6, "they"), 25, "6 first heave"), (W(6, "room", .12), 26, "6 second heave")): put(t, heave(s), -9, "passage", .04, hit=h, wet=.6)
put(W(6, "crawl"), tap2(27), -14, "passage", hit="6 stone tapped in")
put(W(7, "him") - .75, SHOULDER(), -8, "passage", hit="7 his shoulder goes in", wet=.35); HITS["7 his shoulder stops dead"] = round(W(7, "him"), 3); hush(W(7, "him") + .16, H(7), .0, .03)
put(H(7, .05), BREATH(), -14, "passage", 0, -.25, hit="7 he breathes", wet=.4)
K = []; put(W(8, "somebody"), crawl(12, .68, .16, .97, .2, 90, "passage", .55, log=K), -15, 0, bus=M.amb, hit="8 the other man goes away"); runs("8 his drags, the light sways at each", W(8, "somebody"), K)
put(W(10, "name", .10), breath(1.1, True, 1.18, 33, True), -21, "passage")
put(A(11, -.22), paper("turn", 34), -10, "lattice", hit="9 a page turns")
# ================================================================ 2. Other people's names
air(A(11), W(15, "siberia"), lambda d: street(d, 35), -23, .3, .02); put(W(11, "newspapers"), paper("smooth", 36), -14, "lattice", hit="9 the sheet is smoothed")
for k, (t, d) in enumerate(((W(12, "everything"), 1.15), (W(12, "egypt", .11), 1.0), (W(12, "says"), .85), (W(12, "elses", .18), .55), (W(13, "as"), .9), (W(13, "see", .22), .62))): put(t, paper("smooth", 37 + k, d), -19, "table", 0, -.2 + .1 * k)
hush(W(13, "mention"), A(14), 0, .02); HITS["10 the finger stops in the white"] = round(W(13, "mention"), 3)
put(W(14, "that"), paper("crush", 44, 1.7), -13, "table", hit="11 he crushes the page")
for k, t in enumerate((W(15, "people"), W(15, "in"), W(15, "he"))): put(t, thud(.09, 240, 45 + k, .7), -16, "table", hit=f"12 finger taps {k + 1}")
air(W(15, "siberia"), A(16), lambda d: wind(d, 48, 520, .6), -13, .01, .01); put(W(15, "siberia", .25), pen(.95, 4.5, .9, 49), -13, "open", hit="12 the pen in the snow")
air(A(16), A(18), lambda d: street(d, 50), -24, .05, .05); put(W(16, "money"), purse(4, 51), -7, "table", hit="13 the purse lands"); put(W(17, "hes"), paper("smooth", 52, .85), -18, "table")
air(A(18), A(19), lambda d: water(d, 53, 1.3), -20, .05, .05)
for k, t in enumerate((W(18, "digs"), W(18, "to", .22), W(18, "thinks"))): put(t, creak(.8, 640, 54 + k, (22, 60)), -15, "bank", .05, -.4 + .4 * k, hit=f"15 pull {k + 1}")
put(W(18, "that", .11), creak(1.1, 170, 57, (10, 26)), -13, "bank"); put(W(18, "british"), plus(water(.9, 58, .3).mean(1) * .3, thud(.4, 70, 59, .5)), -11, "bank", hit="15 the boat takes the weight")
air(A(19), A(21, -.25), quiet(1), -33); put(W(19, "paying"), purse(2, 60), -12, "lamp", hit="16 the purse on the table"); put(W(19, "belzonis", .39), scrape(W(19, "the", 0, 2) - W(19, "belzonis", .39), 350, 2600, 61, 60), -13, "lamp", hit="16 the lamp starts"); put(W(19, "credit"), wood("put", 62), -10, "lamp", hit="16 the lamp stands before Belzoni")
hush(W(19, "the", 0, 2), W(19, "credit"), 0, .02); put(A(21, -.30), paper("fold", 63), -14, "lamp", hit="17 the newspaper folds shut")
# ================================================================ 3. The shade of a stone
air(A(21), W(21, "next", .07), lambda d: wind(d, 64, 420, .1), -22, .2, 1.2); air(W(21, "pyramid", .33), A(24), lambda d: wind(d, 65, 620, .9), -24, 1.4, .05)
put(W(21, "money"), purse(1, 66), -11, "open", hit="17 one clink"); put(W(21, "down"), cloth(.9, .95, 67, .4), -15, "giza"); put(W(21, "stone"), thud(.25, 85, 68, .3), -13, "giza", hit="17 he sits")
put(W(22, "hollow"), stone(.13, 69, .09, .7), -7, "open", hit="18 he knocks"); hush(W(22, "hollow") + .12, A(23), .25, .08)
for k, t in enumerate((W(23, "looked", .10), W(23, "a", 0, 2), W(23, "in"), W(23, "and", 0, 2), W(23, "never", .06))): put(t, paper("drop", 70 + k, .22), -20, "giza", .15, R(k).uniform(-.6, .6))
put(W(23, "found"), paper("drop", 76, .3), -11, "giza", hit="19 the last notebook shuts")
air(A(24), A(27), quiet(2), -33); air(W(24, "now"), W(25, "charge"), lambda d: room(crowd(d, 5, "mutter", 77, near=5, wash=.2).mean(1), "door", .1)[:int(d * SR)], -26, .4, .01)
put(W(24, "20"), pen(.85, 9, .8, 78), -14, "table", hit="20 the sum is written"); put(W(24, "pounds", .18), scrape(.52, 2600, 8000, 79, 160), -13, "table", hit="20 the line runs"); put(W(24, "explosions"), grains(.22, [2600, 900, 0], 1800, 9000, 80, .002), -9, "table", hit="20 the ink spits")
for k in range(5): put(W(25, "quarreling") + .1 * k, thud(.12, 175 + 12 * k, 81 + k, .8), -13, "lamp", 0, -.6 + .3 * k, hit="21 five palms" if k == 0 else None)
put(W(25, "charge"), wood("fall", 86), -7, "lamp", hit="21 the chair goes over"); hush(A(26, -.37), A(26), 0, .05)
put(W(26, "less"), purse(1, 87), -13, "table", hit="22 one clink")
air(A(27), A(28), lambda d: wind(d, 88), -22, .05, .05); feet(W(27, "been"), 7, .63, "grit", -17, "giza", heavy=.9, seed=89, hit="23 he walks"); put(W(27, "behind", .16), rolling([0, .22, .47, .69, .86, .98, 1.06], .2, 96), -11, "giza", .05, .3, hit="23 a stone rolls by itself")
# ================================================================ 4. A little private business
air(A(28), A(33), lambda d: water(d, 97, 2.0), -21, .05, .05); put(W(28, "else", .11), cat([(0, modal((2900, 4700), (60, 80), .1, 98, .8), 1.), (.02, thud(.05, 300, 98), .3)], .2), -11, "bank", hit="24 the watch snaps shut")
for k, d in enumerate((0, .09, .21, .3, .42)): put(W(29, "great", .19) + d, hah(99 + k, .95 + .04 * k), -17, "bank", .08, -.5 + .25 * k, hit="24 six men push" if k == 0 else None)
put(W(30, "back"), wood("bump", 105), -9, "bank", hit="25 the boat touches"); feet(W(30, "back", .26), 3, .3, "plank", -17, "bank", (.1, .1), .3, 106)
hush(W(30, "it", .34), A(31, -.05), .7, .1); put(W(31, "and"), paper("fold", 109), -15, "table", hit="26 one fold open"); put(W(31, "hes", .15), paper("fold", 110, .35), -16, "table", hit="26 and shut"); put(W(32, "doesnt"), paper("smooth", 111, .4), -15, "table", hit="26 he turns it over"); put(W(32, "is", .17), thud(.06, 330, 112, 1.), -19, "table", hit="26 tapped on his thumb")
air(A(33), A(34), lambda d: wind(d, 113, 380), -25, .05, .05)
for k in range(22): put(W(33, "out", .12) + k * .138, stone(.05 + .012 * (k % 2), 114 + k, .07, .5), -18 - .28 * k, "open", .1 + .025 * k, -.7 + .064 * k, hit="27 the donkey" if k == 0 else None)
air(A(34), A(35), lambda d: wind(d, 140, 380), -25, .05, .05); put(W(34, "laughter"), LAUGH[i:i + int(.95 * SR)] * np.interp(np.arange(int(.95 * SR)) / SR, [0, .85, .95], [1, .8, 0])[:, None].astype(np.float32), -10, hit="28 the laugh of the fair goes on")
air(A(35), A(36), quiet(3), -33, .05, .004)
fit = lambda x, n: x[:n] if len(x) >= n else np.pad(x, (0, n - len(x)))
def pair(a, b, notes, db):
    """Two low strings a fifth apart, bowed so softly that nobody notices them come. The note in the middle is missing, as the man in the middle is."""
    air(a, b, lambda d: np.repeat(sum(g * fit(strings(m, round(d + .06, 1), 620), int(d * SR)) for m, g in notes)[:, None], 2, 1), db, .4, .25, M.mus)
pair(W(35, "to", .07), W(35, "plowed"), ((38, 1.), (45, .8)), -23)
K = []; put(W(35, "have", .10), beads(6, 1., 141, K), -15, "lamp", 0, -.3, hit="29 beads, one a second"); runs("29 beads", W(35, "have", .10), K); HITS["29 the beads stop"] = round(W(35, "plowed"), 3); put(W(35, "plowed", .02), bird("lark", 147), -15, "open", .1, .4)
air(A(36), A(37), lambda d: wind(d, 148, 520), -21, .01, .3)
# ================================================================ 5. Sixpence
air(A(37), A(44), lambda d: wind(d, 149), -26, .3, .02)
K = []; put(W(37, "february"), dig(A(38) - W(37, "february"), 150, log=K), -16, bus=M.amb, hit="31 the hatchets"); runs("31 every blow", W(37, "february"), K); put(A(38), dig(A(40) - A(38), 151), -24, bus=M.amb)
put(W(38, "piaster"), coin("worn", 2), -9, "open", hit="32 the worn coin lands"); put(W(39, "ride"), coin("silver", 2), -10, "open", hit="32 the sixpence beside it")
hush(A(40), A(41), .0, .03)
for k, (t, n) in enumerate(((W(40, "boys", .24), 6), (W(40, "who", .14), 5), (W(40, "away"), 5))): feet(t, n, .32, "bare", -17 + k, "open", (.02, .10 + .05 * k), .15, 152 + 40 * k, -3, -.5 + .4 * k, hit="33 the last child" if k == 2 else None)
put(W(40, "threepence"), creak(.55, 900, 270, (26, 50)), -15, "open")
put(W(41, "looser"), slide(.8, 271), -10, "giza", hit="34 the stones run"); K = []; put(A(42), dig(W(42, "hatchets", .40) - A(42), 272, 6, log=K), -21, bus=M.amb); runs("35 every blow", A(42), K); put(W(42, "cement", .30), iron("thud", 273), -13, "open"); put(W(42, "broken"), iron("snap", 274), -6, "giza", hit="35 the blade snaps", wet=.5); put(A(43, -.27), cat([(0, iron("blade", 275), 1.), (.16, iron("blade", 276), .4)], .9), -13, "open", hit="35 it falls on the others")
put(W(43, "then"), dig(1.5, 277, 6) * np.interp(np.arange(int(1.5 * SR)) / SR, [0, .9, 1.5], [1, 1, 0])[:, None].astype(np.float32), -18, bus=M.amb); put(W(43, "starts", .18), person(.75, "shout", 278), -13, "giza", .35, .2, hit="36 somebody shouts")
hush(W(43, "hes", .06), A(44), 0, .06); HITS["36 every hatchet has stopped"] = round(W(43, "entrance"), 3)
put(W(44, "man"), cloth(.7, .5, 279, .8), -16, "rubble", hit="37 his arm goes in"); put(W(44, "and", .17, 2), scrape(W(44, "feet") - W(44, "and", .17, 2), 700, 4200, 280, 70), -12, "rubble", .05, hit="37 the stick goes in", wet=1.4); HITS["37 the fist stops"] = round(W(44, "feet"), 3)
air(A(45), A(47), lambda d: wind(d, 281, 300), -27, .05, .05); put(W(45, "evening"), cat([(0, grind(.95, 282, .7), .5), (.12, rolling([0, .34, .72, 1.05], .6, 283, .85), 1.)], 2.0), -10, "giza", hit="38 the stone rolls out"); put(W(46, "somebodys", .23), scrape(.16, 1200, 5000, 284), -16, "open", hit="38 his thumb finds a mark")
air(A(47), A(48), quiet(4), -30); put(W(47, "hole", .34), breath(1.1, True, 1.18, 285), -20, "rubble"); put(W(47, "by", .20), grains(.7, [0, 260, 120, 0], 1200, 7000, 286, .002), -20, "rubble")
put(W(48, "in"), paper("settle", 287, 1.1), -13, "table", hit="39 the big sheet settles")
air(A(49), A(51, -.24), lambda d: wind(d, 288, 340), -26, .05, .3); put(W(49, "hole"), grains(.75, [900, 700, 400, 0], 900, 6500, 289, .002), -13, "rubble", hit="40 grit runs out of the hole")
for k in range(9): put(W(50, "companions", .08) + R(290 + k).uniform(0, 1.0), breath(R(300 + k).uniform(.7, 1.2), True, R(310 + k).uniform(.95, 1.15), 320 + k), -17, "open", R(330 + k).uniform(0, .25), R(340 + k).uniform(-.8, .8), hit="40 the men breathe out" if k == 0 else None)
# ================================================================ 6. The hole
air(A(51), W(52, "down", .53), quiet(5), -30, .02, .02); put(W(51, "go", .10), crawl(5, .74, .05, .15, .6, 350, "rubble", .9), -18, bus=M.amb)
air(W(51, "hanging"), W(52, "comes"), lambda d: np.repeat(sand(d, (300, 420, 420), 351)[:, None], 2, 1), -19, .15, .008); HITS["41 grit begins to run"] = round(W(51, "hanging"), 3); HITS["42 the grit stops"] = round(W(52, "comes"), 3); hush(W(52, "comes"), W(52, "down", .51), .15, .02)
HITS["42 the block lets go"] = round(W(52, "down", .10), 3); put(W(52, "down", .53), fall(1), 2.6, "rubble", hit="42 the block lands", wet=.35)
put(W(52, "down", .72), rolling([0, .07, .19, .26, .43], .06, 352, .8, .5), -9, "rubble", .1); air(W(52, "down", .85), H(53, 2.2), lambda d: np.repeat(filt(sand(d, (900, 500, 260, 140, 60), 353), 0, 4500)[:, None], 2, 1), -19, .5, .4, to=-5)
put(H(53, 1.30), rolling([0, .24, .42, .54], .07, 354, .8, .5), -13, "rubble", hit="43 one small stone rolls"); put(H(53, 2.72), breath(.42, False, 1., 355), -13, "rubble", .05, hit="43 somebody breathes in", wet=1.5)
air(H(53, 3.00), A(56), quiet(6), -31)
for k in range(4): put(W(54, "landed", .17) + 1.02 * k, cat([(0, breath(.46, True, 1., 356 + k), 1.), (.5, breath(.38, False, 1., 360 + k), .8)], .95), -18, "rubble", .05, .1, wet=1.6)
put(W(55, "pull"), cloth(.8, .7, 364, .9), -13, "rubble", hit="44 they pull him out")
for k, d in enumerate((0, .17, .33, .5)): put(W(55, "back", .14) + d, breath(.13, True, 1., 365 + k), -14 - k, "rubble", hit="44 he laughs, all air" if k == 0 else None)
feet(W(56, "gets"), 7, .25, "grit", -17, "open", (.05, .7), .4, 369, -8, .4, hit="45 the drawn men run"); put(W(56, "hole"), scrape(W(56, "come") - W(56, "hole"), 2600, 8000, 376, 120), -18, "table", hit="45 the tunnel is drawn")
for k in range(6): put(W(56, "roofs") + .15 * k, scrape(.09, 1800, 7000, 377 + k, 150), -14, "table", hit="45 six stones are drawn" if k == 0 else None)
air(A(57), A(58, -.10), quiet(7), -31); feet(W(57, "get", .13), 3, .7, "grit", -19, "rubble", (.05, .15), .7, 383); put(W(57, "from", .08), stone(.035, 386), -17, "rubble", .1)
# ================================================================ 7. Hello
air(A(58), W(61, "to", .70), lambda d: wind(d, 387, 480, .2), -23, .02, .01)
for k in range(4): put(W(58, "belzonis", .28) + 1.02 * k, cloth(.5, .3, 388 + k, .1), -20, "open", hit="47 he winds rope" if k == 0 else None)
HITS["47 the puff, no sound"] = round(W(58, "somebody"), 3); hush(W(58, "somebody"), W(58, "pistol"), .3, .05); put(W(58, "pistol"), pistol(False, 392), -9, "giza", .1, -.3, hit="47 the crack arrives")
put(W(59, "on", .16), room(filt(crowd(4.6, 7, "glad", 393, near=2, wash=.5).mean(1), 700, 2600), "giza", .6), -25, 0, 0, .3); put(A(60, -.30), pistol(False, 394), -15, "giza", .3, -.3, hit="48 a second crack, late")
put(W(60, "out", .11), breath(.55, True, 1.18, 395, True), -15, "open", hit="49 he sighs"); put(W(60, "says"), modal((1700, 3100), (70, 90), .08, 396, .7), -14, "open", hit="49 the cock"); put(W(60, "back"), pistol(True, 397), -4, "open", hit="49 his own shot")
put(W(60, "so"), dig(W(61, "to", .70) - W(60, "so"), 398, 4), -26, bus=M.amb); put(W(61, "they"), room(filt(crowd(2.3, 6, "mutter", 399, near=3).mean(1), 150, 900), "open", .1), -24)
for k in range(14): put(W(61, "cairo", .08) + .135 * k, step("grit", 400 + k, .5), -18 - .5 * k, "giza", .1 + .05 * k, R(k + 400).uniform(-.6, .7), hit="50 the hats walk away" if k == 0 else None)
# ================================================================ 8. Next door
HITS["51 the hatchets just end"] = round(W(61, "to", .70), 3); air(W(62, "wrong", .53), A(64), lambda d: wind(d, 420, 380), -28, 1.5, .5)
put(W(62, "marked"), rolling([0, .2, .42, .58, .70, .78], .25, 421), -11, "giza", 0, .4, hit="51 a stone lets go")
feet(W(63, "great"), 11, .385, "grit", -15, "giza", (0, .08), .9, 430, -2, hit="52 eleven steps"); put(W(63, "where", .08), cloth(.35, .1, 441, .9, True), -18, "giza", hit="52 his palm on the wall")
put(W(64, "middle"), string(50), -8, "table", hit="53 the line lands beside the door"); put(W(65, "middle"), string(48), -8, "table", hit="54 the line goes into his hole")
air(A(66), A(68), lambda d: wind(d, 442, 400), -26, .3, .05); put(W(66, "again"), breath(.8, False, 1.18, 443), -19, "open"); put(W(66, "marks"), slide(.8, 271), -11, "giza", .05, .2, hit="55 the same stones run, over here")
put(W(67, "says"), breath(.5, True, 1.18, 444, True), -14, "open", hit="56 one breath through his nose"); put(W(67, "pyramidical"), string(55), -13, "table", hit="56 the corner of his mouth")
put(A(68), dig(W(70, "madmen") - A(68), 445, 5), -22, bus=M.amb)
def whisper(d, seed):
    r = R(seed); t = 0.; P = []
    while t < d - .2: L = r.uniform(.09, .2); P.append((t, breath(L, r.random() < .7, r.uniform(.85, 1.1), int(r.integers(1 << 30))), r.uniform(.5, 1))); t += L * r.uniform(.8, 1.3)
    return cat(P, d + .1)
for k, (t, d, l, f) in enumerate(((W(68, "word"), .7, -24, .35), (W(68, "in"), .6, -22, .25), (W(68, "voice", .18), .6, -20, .15), (W(68, "hearing"), .75, -18, .03))): put(t, whisper(d, 450 + k), l, "open", f, .6 - .4 * k, hit="57 the word starts far off" if k == 0 else None)
hush(A(69, -.04), A(70, -.05), 0, .05); hush(W(70, "madmen"), W(70, "madmen", .42), 0, .03); HITS["57 his shadow, both stop"] = round(W(70, "madmen"), 3); put(W(70, "madmen", .42), dig(1.35, 455, 12), -17, bus=M.amb)
air(A(71), W(75, "door"), lambda d: wind(d, 456, 420), -25, .1, .01); put(W(71, "days", .08), buckle(457), -13, "open", hit="58 first buckle"); put(W(71, "even"), buckle(458), -12, "open", hit="58 second buckle"); put(W(71, "ready"), cloth(.4, .5, 459, .1), -16, "open")
put(W(72, "day"), iron("thud", 460), -11, "open", hit="59 thud"); put(W(72, "come", .14), iron("thud", 461), -10, "open", hit="59 thud again"); put(W(72, "granite"), iron("ring", 462), -5, "giza", hit="59 the ring: granite")
for k in range(4): put(A(73, -.38) + .42 * k, cloth(.36, .2, 463 + k, .9, True), -17, "open", 0, -.4 + .25 * k)
T0, T1 = W(73, "big", .18), W(75, "at", .09); BEAT = .58; P = np.arange(T0, T1, BEAT); runs("59 the pulse", 0, P)
for k, t in enumerate(P): put(t, pizz(38, .8) if k % 4 or t > A(74, -.06) else plus(pizz(38, .8), pizz(26, .8), .5), -19 + 3 * k / len(P), "table", bus=M.mus)
for t in P[P > A(74)][::2]: put(t + BEAT / 2, pizz(45, .6), -20, "table", bus=M.mus)
put(W(73, "night"), plus(thud(.3, 90, 467, .3), cloth(.4, .4, 468, .3), .5), -9, "open", hit="59 the bag is down again"); put(W(74, "blocks"), sand(.9, (1500, 1500, 900, 300, 0), 469), -14, "open", hit="60 the last sand runs off")
put(W(75, "noon", .34), cat([(0, grind(.5, 470, .8), .6), (.05, rolling([0, .2, .38, .47], .5, 471, .9), 1.)], 1.2), -9, "giza", hit="61 the last stone rolls out"); HITS["61 the door is open"] = round(W(75, "door"), 3); hush(W(75, "door", .27), Z(75, .06), 0, .04)
put(Z(75, .06), room(noon(4.6).mean(1), "giza", 0, 1.)[:int(4.6 * SR)] * .5 + noon(4.6) * .6, -1.5, hit="61 thirty people are glad", w=.2); hush(A(76, -.02), A(77), .15, .12)
put(W(76, "gunpowder"), paper("crush", 472, .3), -12, "open", hit="62 a foot on the sheet"); put(W(76, "all"), tick(2300, 473), -14, "table", hit="62 a ring round the holes"); put(W(76, "all", .42), tick(2900, 474), -14, "table", hit="62 a ring round the door")
# ================================================================ 9. Nothing beyond this
x = noon(3.2)[int(1.0 * SR):].mean(1); put(A(77), room(filt(x, 0, 700), "door", .1)[:int(2.4 * SR)] * np.interp(np.arange(int(2.4 * SR)) / SR, [0, .5, 1.6, 2.4], [1, .7, .06, 0])[:, None].astype(np.float32), -19, bus=M.amb, hit="63 the day shuts behind us")
air(W(77, "theres"), A(80), granite(1), -30, 1.2, .02); feet(W(77, "passage"), 6, .62, "stone", -18, "passage", (0, .05), .8, 480)
for k in range(2): put(W(77, "jammed") + 1.0 * k, plus(stone(.3, 490 + k), hah(492 + k), .25), -14, "passage", .05 + .1 * k, .2, hit="63 stones, from hand to hand" if k == 0 else None)
feet(W(78, "four"), 3, .45, "stone", -18, "passage", (0, 0), .9, 494); put(W(78, "six"), cloth(.5, 1., 497, .8), -10, "passage", hit="64 his back finds the roof", wet=.5); put(W(78, "six", .10, 2), breath(.6, True, 1.18, 498), -18, "passage")
for k, t in enumerate((W(79, "stones"), W(79, "that"))): put(t, stone(.35, 499 + k), -15, "passage", .05)
put(W(79, "and", 0, 2), cat([(0, grind(.5, 501, .7), .5), (.05, rolling([0, .28, .58, .85], .5, 502, .8), 1.)], 1.6), -11, "passage", hit="65 the last stone goes"); put(W(79, "slab", .08), breath(.9, True, 1.18, 503), -13, "passage", hit="65 a long breath out", wet=.7)
air(A(80), A(82), quiet(8), -35, .02, .05); put(W(80, "beyond"), breath(.7, True, 1.18, 504), -19, "open", hit="65 his breath on the slab")
put(W(81, "all"), plus(stone(.05, 505), scrape(.14, 1500, 6000, 506), .5), -13, "rubble", hit="66 the lamp goes down"); put(W(81, "down", .64), cloth(.75, .6, 507, .5), -15, "rubble", hit="66 his hand goes under"); put(W(81, "inches"), scrape(.22, 2200, 7500, 508, 45), -16, "rubble", hit="66 his nails on the underside")
thread = lambda s: lambda d: np.repeat((filt(nz(d * SR, R(s)), 700, 2600) * wob(d, .8, R(s + 1), .4, 1))[:, None], 2, 1); air(W(81, "off", .37), A(83), thread(509), -33, 1., .05)
for k, t in enumerate((W(82, "pushes"), W(82, "and", 0, 2), W(82, "going"), W(82, "more", .13))): put(t, scrape(.5, 3800, 11000, 511 + k, 210), -15 + .6 * k, "table", hit=f"67 the straw, push {k + 1}")
put(W(82, "feet"), tick(3600, 515), -14, "table", hit="67 the straw touches the end"); put(W(83, "slab", .16), grind(.6, 516, 1.), -11, "passage", .1, hit="67 the slab slides up"); put(A(84, -.20), stone(1.6, 517), -10, "passage", .1, hit="67 and comes down")
def roll(d, seed): r = R(seed); return cat([(k / 17 + r.uniform(-.006, .006), thud(.11, 165, seed + k % 6, 1.4), .5 + .5 * k / (17 * d)) for k in range(int(17 * d))], d)
put(W(84, "stage", .20), roll(W(84, "11") - W(84, "stage", .20), 518), -14, "tent", .15, hit="68 a drum roll"); HITS["68 it breaks off"] = round(W(84, "11"), 3)
air(A(85), A(88, -.37), granite(2), -31, .1, .05); put(W(85, "use"), cloth(.6, .8, 520, .6), -16, "passage"); put(W(85, "side", .29, 2), cloth(.65, .8, 521, .7), -14, "passage", hit="69 the elbow comes up"); put(W(85, "even"), thud(.2, 120, 522, .5), -11, "passage", hit="69 it meets granite")
for t, s, h in ((W(86, "lift"), 523, "70 heave"), (W(86, "and", .14, 2), 524, "70 heave again")): put(t, heave(s), -7, "passage", .02, hit=h, wet=.7)
put(W(86, "stone"), tap2(525), -11, "passage", 0, .2, hit="70 a stone tapped in"); put(A(87, -.36), tap2(526), -12, "passage", 0, .2, hit="70 another stone")
put(W(88, "belzoni") - .75, SHOULDER(), -8, "passage", hit="71 the same shoulder goes in", wet=.35); HITS["71 the same stop"] = round(W(88, "belzoni"), 3); hush(W(88, "belzoni", .16), A(89, -.05), 0, .03)
air(A(89), H(90), candle(1), -33, .3, .3); air(A(89), W(92, "him", .36), granite(3), -34, .5, .4); put(W(89, "himself"), cloth(1.4, .9, 527, .6), -17, "passage")
# the five seconds. He goes in on "under", and is still going when the voice comes back; the man at the levers breathes to the end
K = []; put(W(90, "goes", .11), crawl(10, .635, .10, .66, .22, 90, "passage", .6, log=K), -8.5, 0, bus=M.amb, hit="72 two soles go under"); runs("72 his drags, the light and the four shadows sway at each", W(90, "goes", .11), K); HITS["72 the quiet begins"] = round(H(90), 3)
air(H(90, -.3), HE(90, .3), lambda d: tone(d, 755, 320, 1700, .12), -31, .3, .3)
for t, d, o, l, s in ((.18, 1.25, True, -16.5, 530), (1.62, .95, False, -18, 531), (2.70, 1.40, True, -16.5, 532), (4.02, .94, False, -18, 533)): put(H(90, t), breath(d, o, 1.06, s), l, "passage", .02, -.3, hit=f"72 he breathes {'out' if o else 'in'}, {s - 529}", wet=.5)
put(W(91, "comes"), crawl(3, .4, .45, .10, .22, 534, "passage", .6), -14, bus=M.amb, hit="73 he comes back"); put(W(91, "that"), plus(stone(.04, 537), thud(.1, 200, 538), .5), -14, "passage", hit="73 the candle is set down")
hush(A(92, -.34), A(93), .3, .2); put(W(92, "thats"), paper("settle", 539, 1.0), -14, "table", hit="74 a page lies down")
# ================================================================ 10. Two or three paces
air(A(93), A(94), granite(4), -32, .3, .1)
for k in range(6): put(W(93, "of") + .09 * k, iron("set", 540 + k), -16 + k * .4, "passage", .1, R(k).uniform(-.5, .5), hit="75 two hours of levers" if k == 0 else None)
put(W(93, "belzoni"), cloth(.75, 1., 546, .9), -12, "passage", hit="75 his shoulders in the gap", wet=.6); put(W(93, "squeeze"), plus(grains(.17, [4000, 4000, 0], 2500, 9000, 547, .0008), cloth(.4, 1., 548, .8), .6), -9, "passage", hit="75 the jerk, a seam rips"); put(A(94, -.29), thud(.22, 100, 549, .5), -13, "passage", hit="75 his boots are through")
air(A(94), A(95), quiet(9), -31); put(W(94, "down"), creak(.9, 520, 550, (16, 40)), -14, "chamber", 0, 0, hit="76 the rope jerks", wet=.3); put(W(94, "a", .06, 2), creak(.7, 560, 551, (20, 44)), -15, "chamber", 0, .2, wet=.3); put(W(94, "rope", .29), step("stone", 552, .8), -16, "chamber", 0, 0, wet=.3)
put(W(94, "crystals"), grains(3.6, [0, 26, 16, 22, 10, 0], 3000, 11000, 553, .005, 1.), -15, "table", hit="76 the salt crackles")
air(A(95), W(97, "nothing"), hall(), -30, .1, .6)
for k, t in enumerate((W(95, "takes"), W(95, "three"), W(95, "steps", .07), W(95, "stands"))): put(t, step("grit", 554 + 7 * k, .9), (-10, -9, -9, -7)[k], "chamber", .0, 0, hit=("77 first pace", "77 second", "77 third", "77 he stands still")[k], wet=1.5)
air(A(95), H(95, 1.48), candle(14), -29, .3, .3); put(H(95, .12), breath(1.15, True, 1.18, 579), -18, "chamber", hit="77 only his breath, and the room", wet=1.7); put(W(96, "ought"), breath(.9, True, 1.18, 580), -20, "chamber")
air(A(98), A(99), hall(2), -31, .3, .05); feet(W(98, "walks", .14), 6, .42, "stone", -13, "chamber", (0, .0), .9, 581, 1); put(W(98, "then", .06), step("stone", 590, .3), -18, "chamber", hit="79 the last step stops half-way"); put(W(98, "right", .10), thud(.05, 420, 591, .8), -17, "chamber", hit="79 wax drips")
feet(W(99, "60"), 3, .5, "stone", -16, "chamber", (0, 0), .5, 592); air(A(99), A(104), quiet(10), -34)
rod = lambda s: modal((1150, 2480, 4100, 6200), (14, 19, 27, 40), .5, s, .3); put(W(99, "measures"), rod(600), -11, "chamber", hit="80 the rod along the coffin", wet=.5); put(W(99, "and", .21), rod(601), -13, "chamber", hit="80 the rod across the door", wet=.5)
put(W(99, "passage"), scrape(1.75, 900, 3600, 602, 40), -19, "table", hit="80 the outline goes"); put(W(100, "wide"), plus(stone(.09, 603, .08), tick(1900, 604), .6), -8, "table", hit="80 it touches: too wide")
def pens(d, n, seed): return cat([(R(seed + k).uniform(0, .25), pen(d - .3, R(seed + k).uniform(4, 7), R(seed + k).uniform(.3, .9), seed + k), 1.) for k in range(n)], d)
put(A(101), pen(A(102, -.10) - A(101), 4.5, .6, 610), -19, "table", hit="81 one pen", bus=M.amb); put(A(102), pens(W(102, "built") - A(102), 4, 611), -18, "table", bus=M.amb); put(W(102, "built"), pens(W(102, "top", .09) - W(102, "built") + .25, 14, 616) * np.linspace(.6, 1, int((W(102, "top", .09) - W(102, "built") + .25) * SR)), -14, "table", hit="81 a workshop of pens", bus=M.amb); hush(W(102, "top", .14), A(103), 0, .03); HITS["81 the last stone is drawn"] = round(W(102, "top", .14), 3)
put(W(102, "coffin"), stone(1.3, 632), -11, "rubble", hit="81 the coffin goes down")
put(W(103, "when"), grind(.9, 633, .9), -12, "passage", hit="82 the lid slides"); pin = lambda s: plus(modal((610, 1240, 2300), (40, 55, 80), .22, s, .5), thud(.14, 140, s), .6); put(W(103, "dropped"), pin(634), -6, "passage", hit="82 the first pin"); put(W(103, "dropped", .4), pin(635), -7, "passage", hit="82 the second pin"); put(W(103, "stuck"), grind(.14, 636, .9), -15, "passage", hit="82 somebody pushes, nothing")
air(A(104), W(109, "arabic", .88), hall(3), -31, .1, 1.5)
for k, t in enumerate((W(105, "worked"), W(105, "down"), W(105, "up", 0, 2), W(105, "down", .19, 2))): put(t, scrape(.12, 1700, 6500, 637 + k, 50), -17, "chamber", 0, -.2 + .15 * k, wet=.5)
put(W(105, "gave"), modal((1500, 2900, 4300), (110, 140, 190), .08, 641, .9), -12, "chamber", hit="83 a splinter breaks", wet=.6)
# ================================================================ 11. The wall
put(W(106, "now", .19), cloth(W(106, "writing") - W(106, "now", .19), .1, 650, .7, True), -19, "chamber", hit="84 fingers along the plaster", wet=.4); put(W(106, "writing", .46), cloth(1.9, .1, 651, .7, True), -20, "chamber", wet=.4); HITS["84 the fingers stop"] = round(W(106, "writing"), 3); put(W(106, "goes", .12), grains(4.4, [6, 14, 5, 12, 0], 1500, 8000, 652, .003), -21, "chamber", wet=.4)
put(W(107, "isnt"), step("stone", 653, .8), -16, "chamber"); put(W(107, "in", .20), rolling([0, .12, .2], .03, 654), -19, "chamber", .05); feet(W(107, "stop", .08), 2, .55, "stone", -17, "chamber", (0, .05), .8, 656, hit="85 he does not stop")
put(W(108, "touches"), breath(.5, False, 1.18, 658), -20, "chamber"); put(W(108, "turn"), grains(.75, [900, 900, 500, 0], 2500, 9000, 659, .0008), -20, "table", hit="86 the soot falls")
feet(W(109, "then", .14), 2, .6, "stone", -14, "chamber", (0, 0), .8, 660, hit="87 two steps"); put(W(109, "end"), cloth(.6, .5, 662, .1), -19, "chamber", wet=.4)
air(A(109), H(109), candle(2), -30, .5, .5); air(H(109, -.5), W(110, "says", .17), candle(12), -25, .5, .5); air(H(109, 2.32), A(116, -.21), candle(13), -29, .5, .3)
# ================================================================ 12. His own pen
air(A(116), A(119), hall(4), -32, .5, .1); feet(W(116, "have"), 2, .55, "stone", -13, "chamber", (0, .1), .8, 670, hit="92 two steps away"); feet(W(116, "some", .17), 2, .5, "stone", -14, "chamber", (.1, 0), .8, 673, hit="92 two steps back"); put(W(116, "hed"), wood("put", 675), -14, "chamber", hit="92 a stool", wet=.5)
put(W(117, "trust"), pen(W(117, "and", 0, 2) - W(117, "trust"), 5, .1, 676), -19, "table", 0, .3, hit="93 the reed pen", bus=M.amb); put(W(117, "him", .24), pen(.6, 5, .1, 677), -17, "table", 0, .3, hit="93 it does it again"); put(W(117, "a"), breath(1.2, True, 1.18, 678), -18, "open", 0, -.4); put(W(117, "down"), breath(.95, False, 1.18, 679), -17, "open", 0, -.4)
put(W(118, "first", .08), paper("fold", 680, .4), -14, "table", hit="94 one fold"); put(W(118, "report", .12), paper("fold", 681, .4), -13, "table", hit="94 the other fold"); put(W(118, "to", .19), thud(.22, 120, 682, .15), -11, "table", hit="94 the seal")
air(A(119), A(121), quiet(11), -33); put(W(119, "by"), mutter(W(119, "what") - W(119, "by"), 128, 683), -23, "door", .05, .6); put(W(120, "own", .12), thud(.05, 520, 690, .5), -14, "table", hit="96 a drop of ink"); put(W(120, "tells"), pen(W(120, "discovery", .78) - W(120, "tells"), 4.6, .8, 691), -19, "table", hit="96 Salt writes", bus=M.amb)
put(W(120, "gives", .08), scrape(W(120, "to", .06, 2) - W(120, "gives", .08), 350, 2600, 692, 60), -13, "lamp", hit="96 the lamp turns"); put(W(120, "belzoni"), wood("put", 62), -10, "lamp", hit="96 it stands: Belzoni")
air(A(121), A(126), hall(5), -32, .1, .05); feet(W(121, "belzoni", .23), 6, .66, "stone", -15, "chamber", (.05, 0), .9, 693, -2, hit="97 he walks to another wall")
put(W(123, "door"), noon(1.3), -12, hit="98 noon, for one second"); hush(W(123, "account", .15), W(123, "he"), 0, .004); air(A(124), A(126, -.32), candle(3), -31, .5, .2); put(W(125, "stay"), filt(nz(.6 * SR, R(700)), 200, 1600) * np.hanning(int(.6 * SR)).astype(np.float32), -14, "chamber", hit="99 the flame leans", wet=.5)
# ================================================================ 13. The king
air(A(126), A(127), hall(6), -30, .02, .05)
for k in range(7): put(W(126, "cairo", .38) + .29 * k, norm(grains(.5, [900, 1400, 500, 100, 0], 700, 5500, 710 + k, .002)) + .5 * np.pad(stone(.07, 720 + k), (0, int(.5 * SR)))[:int(.5 * SR)], -14, "chamber", .02, R(k + 7).uniform(-.6, .6), hit="100 rubbish flies" if k == 0 else None, wet=.6)
put(W(126, "bone"), hah(730, .92), -13, "chamber", hit="100 the arm comes up")
air(A(127), A(129), quiet(12), -34); put(W(127, "that", .14), thud(.09, 260, 731, .8), -16, "table"); put(W(127, "probably", .06), scrape(.3, 2200, 7000, 732, 140), -13, "table", hit="101 the pencil: a hook"); put(W(127, "king", .24), tick(1500, 733), -13, "table", hit="101 and a dot")
put(W(128, "takes"), cloth(.8, .1, 734, .1), -16, "table", hit="102 linen"); put(W(128, "for"), cloth(.35, .1, 735, .2), -17, "table")
air(A(129), A(130), lambda d: ship(d, 736), -21, .02, .02); put(W(129, "his"), scrape(.7, 1500, 5200, 737, 40), -18, "ship", 0, .4); plate = lambda s: modal((1850, 3420, 5200), (18, 26, 38), .35, s, .3); put(W(129, "he", .06), modal((1300, 2500), (120, 160), .08, 738, .6), -14, "ship", hit="102 he taps the king"); put(W(129, "sure", .06), plate(739), -10, "ship", hit="102 the king on a plate")
air(A(130), A(132, -.26), lambda d: rain(d, 740), -24, .02, .02); put(W(130, "writes"), pen(W(130, "taste", .29) - W(130, "writes"), 5, .9, 741), -18, "table", hit="103 the expert writes", bus=M.amb); put(W(131, "do"), plus(plate(742), thud(.1, 180, 743), .4), -13, "table", hit="103 a glass is put down")
put(W(132, "its"), scrape(.26, 1800, 7500, 744, 170), -8, "table", hit="104 one stroke"); hush(W(132, "ox", .07), A(133), 0, .02)
air(A(133), A(137), hall(7), -31, .3, .05); feet(W(133, "in"), 7, .6, "stone", -16, "chamber", (.05, .75), .8, 745, -12, hit="104 somebody walks away")
# ================================================================ 14. Two walls
feet(W(134, "the"), 10, .62, "stone", -16, "chamber", (.05, 0), .35, 760, hit="105 another man's shoes")
for t, s in ((W(134, "years", .22), 775), (W(134, "names"), 776), (W(136, "cutters"), 777), (W(136, "read", .06), 778)): put(t, creak(.28, 1650, s, (30, 60)), -17, "chamber", 0, .2, hit="106 the lamp is tilted" if s == 777 else None, wet=.4)
feet(W(135, "ones", .15), 2, .6, "stone", -17, "chamber", (0, 0), .35, 779); put(W(137, "four", .07), chain(4.0, 781, W(137, "isn't") - W(137, "four", .07)), -11, "chamber", hit="107 a chain", wet=.5); HITS["107 the chain is tight"] = round(W(137, "isn't"), 3); hush(A(138, -.02), A(139, -.04), .0, .15)
air(W(138, "neither"), W(139, "photograph"), quiet(13), -35, .5, .01); put(W(139, "photograph"), shutter(782), -8, "open", hit="108 the photograph"); air(A(140), A(143), candle(4), -32, .3, .3); put(W(140, "stonecutters", .60), paper("settle", 783, .9), -17, "table", hit="109 the copy lifts and lies down")
# ================================================================ 15. The page about the slab
put(W(141, "belzoni", .25), plus(wood("put", 784), thud(.3, 78, 785, .3), .9), -7, "table", hit="110 a heavy book"); put(W(142, "Pieri"), tick(2600, 786), -14, "table", hit="111 Pieri lights up"); put(W(142, "chevalier"), tick(2600, 787), -14, "table", hit="111 Frediani lights up"); put(W(142, "the", 0, 4), buckle(457), -16, "table")
for k, t in enumerate((A(143, -.18), W(143, "turn"), W(143, "the", .06))): put(t, paper("turn", 34 + 754 * (k < 2) + k, 1.15), (-16, -15, -10)[k], "table", hit=("112 one leaf", "112 another", "112 the last leaf, down on slab")[k])
hush(W(143, "both", .27), H(144), 0, .5); put(H(144, .18), paper("settle", 790, .85), -14, "table", hit="113 the newspaper settles"); air(H(144, 1.20), W(145, "anything", .54), candle(5), -32, .4, .8)
# ================================================================ 16. The hole in the sand
air(A(146), W(146, "earlier", .10), candle(6), -34, .05, .5)
for k, t in enumerate((W(146, "page", .10), W(146, "like"), W(146, "like", .28), W(146, "that", .21), W(146, "that", .51), W(146, "before", .12), W(146, "go"), W(146, "ask"), W(146, "that", 0, 2))): put(t, paper("turn", 791 + k, .42 if k < 6 else (.5, .7, .95)[k - 6]), -18 + .5 * k, "table", hit="115 the pages go back" if k == 0 else None)
sheet = lambda s, c=5200: lambda d: st(lambda k: filt(sand(d, (700, 900, 800, 900), s + k), 700, c)); air(W(146, "an"), A(147), sheet(800), -18, .4, .01, to=3); HITS["115 sand runs out of the book"] = round(W(146, "an"), 3)
air(A(147), A(149), sheet(802), -21, .01, .3); air(A(147), A(149), lambda d: wind(d, 804, 360), -27, .1, .3); K = []; put(W(147, "summer", .12), dig(W(148, "nearly", .35) - W(147, "summer", .12), 805, 7, "sand", K), -18, bus=M.amb, hit="116 the spades"); runs("116 every spade", W(147, "summer", .12), K)
put(W(147, "under", .20), sand(1.05, (2000, 2600, 2200, 700, 0), 806), -11, "open", hit="116 the slope comes down"); put(W(148, "evening"), sand(2.6, (1500, 1500, 1200, 900, 300), 807, .5), -15, "sandroom", .05, hit="117 sand runs inwards", wet=1.6)
air(A(149), A(151, -.32), lambda d: crickets(d, 808), -32, .3, .02)
for k in range(26): put(W(149, "its", .13) + k * .29 + R(k + 809).uniform(-.08, .08), step("sandy", 809 + k, .5), -24 + .32 * k, "open", max(0, .45 - .02 * k), R(k + 840).uniform(-.8, .8), hit="118 the crew come up" if k == 0 else None)
for t, l, s in ((W(149, "swords"), -13, 870), (W(149, "rusty", .11), -13, 871), (A(150, -.21), -15, 872), (W(150, "that"), -17, 873)): put(t, iron("blade", s), l, "open", .05, R(s).uniform(-.6, .6), hit={870: "118 the first sword", 871: "118 two pistols"}.get(s))
put(W(150, "half"), coin("worn", 5), -13, "open", hit="118 one coin"); put(W(150, "half", .29), coin("worn", 6), -13, "open", hit="118 two coins"); put(W(150, "theyve", 0, 2), thud(.05, 300, 874, .3), -21, "open", hit="118 an empty place"); put(W(150, "earned"), thud(.05, 300, 875, .3), -21, "open", hit="118 another")
# the shouting. Before the word it is a noise that comes nearer; it opens with the mouths, and after the word nothing holds it back
T = W(151, "shouting"); END = A(152, -.03); N0 = A(151, -.25); n = int((END - N0) * SR); q = np.arange(n) / SR; at = lambda t: t - N0
Y = crowd(END - N0 + .5, 34, "shout", 151, wash=.4, near=9)[:n]; I = np.zeros((n, 2), np.float32)
for k in range(9): x = room(iron("blade", 880 + k), "open"); j = int(R(890 + k).uniform(.2, .95) * n); x = x[:n - j]; I[j:j + len(x)] += x * .35
F = np.zeros((n, 2), np.float32)
for k in range(14): x = room(plus(step("sandy", 900 + k, 1.), thud(.18, 90, 915 + k, .4), .8), "open"); j = int(k / 14 * n); x = x[:n - j]; F[j:j + len(x)] += x * .30
rise = 10 ** (np.interp(q, [0, at(A(151)), at(T), at(T) + .25, at(Z(151, -.17)), at(Z(151, -.05)), at(END) - .05, at(END)], [-22, -15, -12, -10.5, -8, 6.8, 7.0, 6.0]) / 20); Y = np.tanh((Y / loud(Y, .4) * .5 + I * .5 + F * .5) * 1.6); Y /= loud(Y, .3)
put(N0, (Y * rise[:, None]).astype(np.float32), 8.4, hit="119 the shouting comes near", w=.3); HITS["119 every mouth is open"] = round(T, 3); HITS["119 the door shuts on it"] = round(END, 3)
SH = crowd(6.4, 20, "shout", 152, wash=.6, near=4).mean(1); put(END, room(filt(SH, 0, 480), "door", .2)[:int(6.4 * SR)] * np.interp(np.arange(int(6.4 * SR)) / SR, [0, .02, 3.4, 5.4, 6.2], [0, 1, .5, .10, 0])[:, None].astype(np.float32), -20, bus=M.amb)
put(W(152, "slenderest"), cloth(.45, .2, 920, .1), -18, "open"); put(W(152, "lies"), cloth(.8, .3, 921, .8), -13, "open", hit="120 he lies down")
for k, t in enumerate((W(152, "down", .49), W(152, "a", .14), W(152, "said", .26), W(152, "in", -.28))): put(t, plus(cloth(.55, .22, 922 + k, .8), sand(.5, (300, 1200, 300), 926 + k), .35), -13 - 1.3 * k, "open", .06 + .10 * k, .15, hit="120 three waves and he is in" if k == 0 else None)
HITS["120 the heels are gone"] = round(W(152, "in", .27), 3); air(W(152, "in"), HE(152), lambda d: np.repeat(sand(d, (700, 900, 420, 240, 160), 930)[:, None], 2, 1), -17, .15, .15, to=-5)
hole = "rubble"
for k in range(3): put(W(153, "got") + 2.45 * k, breath(1.05, True, 1., 931 + k), -16, hole if k < 2 else "sandroom", 0, 0, hit="121 one man's breath, small space" if k == 0 else "121 the same breath, a big room" if k == 2 else None, wet=1.8); put(W(153, "air", .12) + 2.45 * k, breath(.8, False, 1., 935 + k), -18, hole if k < 1 else "sandroom", 0, 0, wet=1.8)
for t in (W(153, "air"), W(153, "bath")): put(t, thud(.09, 170, int(t), .6), -17, "rubble")
HITS["121 his hand finds nothing"] = round(W(153, "first"), 3)
air(A(154), A(156), candle(7), -35, .1, .1)
for k, t in enumerate((W(154, "belzonis", .48), W(154, "page", .40), W(155, "wider", .49))): put(t, tick(4200 + 500 * k, 940 + k), -19, "table", hit=f"122 a grain of sand {k + 1}")
put(W(156, "we", .61), sand(.9, (900, 900, 500, 0), 944), -17, "open"); put(W(156, "first", .78), bird("dawn", 945), -17, "open", .2, .4, hit="123 a bird, once"); put(W(157, "names"), paper("settle", 946, .8), -16, "table")
air(A(158), A(159), lambda d: crickets(d, 947), -27, .1, .02); put(W(158, "writes"), pen(W(158, "hole", .23) - W(158, "writes"), 5, .35, 949), -19, "table", hit="124 the captain writes", bus=M.amb)
air(A(159), A(160, -.04), lambda d: rain(d, 950), -24, .02, .02); put(W(159, "years", .07), mutter(5.2, 118, 952, 1.05), -25, "door", 0, -.4, bus=M.amb); put(W(159, "later", .13), pen(5.1, 6.5, .5, 965), -20, "table", 0, .5, bus=M.amb); HITS["126 the rain stops for him"] = round(A(160, -.04), 3)
put(W(160, "finotti"), tick(2600, 966), -14, "table", hit="126 his name lights up"); put(W(160, "on", .14), plus(wood("put", 967), paper("drop", 968, .3), .5), -14, "table", hit="126 his book"); put(W(160, "first"), tick(2600, 969), -13, "table", hit="126 the letter I")
air(A(161), A(162), lambda d: ship(d, 970), -22, .05, .02); put(W(161, "that"), wood("knock", 973), -15, "ship", .1, .4, hit="127 a block knocks once")
# ================================================================ 17. The third man in the room
air(A(162), A(164), granite(5), -31); put(W(162, "know"), breath(.95, False, 1., 974), -18, "passage", .15, .3, hit="128 one breath, not his"); put(W(163, "weve"), plus(heave(524), np.pad(hah(975, .88), (int(.68 * SR), 0)), .22), -11, "passage", .02, hit="129 the same heave, one chest more", wet=.7)
air(A(164), A(171), quiet(3), -33, .05, .1); K = []; put(W(164, "back", .15), beads(28, 1., 141, K), -16, "lamp", 0, -.3, hit="130 beads, one a second"); runs("130 beads", W(164, "back", .15), K); HITS["134 the beads stop"] = round(W(170, "called", .10), 3); pair(W(164, "back", .25), W(168, "the", 0, 3), ((38, 1.), (45, .8)), -24); pair(W(165, "him"), W(168, "the", 0, 3), ((41, .9),), -25)
put(W(165, "interpreter"), plus(wood("put", 976), plate(977), .3), -13, "lamp", 0, .3, hit="130 a cup, and he is there"); put(W(166, "belzoni", .11), mutter(1.3, 92, 978, 1.15, 420), -22, "lamp", 0, -.5, hit="131 the deep voice"); put(W(166, "to", .08, 2), mutter(.85, 150, 981, .95, 700), -23, "lamp", 0, .5, hit="131 the light voice")
put(W(167, "belzoni", .31), thud(.12, 140, 984, .3), -14, "lamp", hit="132 hand on his heart"); put(W(167, "friends"), chain(.6, 985), -15, "lamp", hit="132 the turban meets the lamp")
put(W(171, "hes"), cloth(.7, .3, 986, .2), -17, "passage", hit="135 he turns round"); air(A(171), A(172), granite(6), -33)
air(A(172), W(173, "answer", .77), candle(8), -33, .1, .1); put(W(172, "own"), wood("put", 987), -10, "table", hit="136 the second book"); put(W(172, "own", .37), scrape(.3, 500, 3000, 988, 50), -19, "table"); air(W(173, "west"), W(173, "cant"), lambda d: wind(d, 989, 700, .9), -14, .05, .05); put(W(173, "cant", .25), scrape(.3, 500, 3000, 990, 60), -14, "table", hit="136 the candle is moved")
put(A(174, -.05), room(noon(4.6, False).mean(1), "giza")[:int(4.6 * SR)] * .5 + noon(4.6, False) * .6, -13, hit="137 noon again, one voice less", w=.2, bus=M.amb); air(A(174, -.05), A(175, -.03), lambda d: wind(d, 991, 420), -25, .05, .05)
air(A(175), A(177), granite(7), -33); put(W(175, "clothes"), cloth(.4, .2, 992, .1), -16, "passage", hit="138 his shirt on the lever"); put(W(175, "slab", .56), cloth(.7, .2, 993, .7, True), -16, "passage", wet=.6); put(W(175, "clothes", .14), cloth(.6, .2, 994, .7, True), -15, "passage", wet=.6)
SKIN = cloth(.42, .2, 995, 1., True); put(W(175, "scraped"), SKIN, -8, "passage", hit="138 the stone takes skin", wet=.6); put(W(175, "through"), breath(.4, False, .9, 996), -14, "passage", .05, hit="138 a hiss"); put(W(175, "and", .20, 2), crawl(4, .42, .12, .5, .15, 997, "passage", .7), -16, bus=M.amb, hit="138 he is through")
for t, d, w_, l, s, h in ((W(176, "makes"), .4, .15, -14, 1002, "139 first pair"), (W(176, "belzoni", .17), .42, .25, -13, 1003, "139 second pair"), (W(176, "third", .06), .5, 1., -11, 1004, "139 the third sticks"), (Z(176, .28), .6, 1., -9, 1005, "139 a kick, and he is in")): put(t, cloth(d, w_, s, .8), l, "passage", .02, hit=h, wet=.6)
air(A(177), A(180), candle(9), -34, .1, .1); put(W(177, "belzonis", .33), paper("drop", 1006, .3), -14, "table", hit="140 the picture of noon"); put(W(177, "cairo"), wood("knock", 1007), -6, "table", hit="140 first knock")
pair(W(177, "in", .07, 2), W(179, "belzoni"), ((38, 1.), (45, .8)), -25); pair(W(180, "and"), W(180, "himself", .19), ((36, 1.), (43, .8)), -25); pair(W(181, "so"), W(181, "twice"), ((34, 1.), (41, .8)), -24)
put(W(178, "never"), pen(W(178, "salt", 0, 2) - W(178, "never"), 6, 1., 1008), -19, "table", hit="141 Athanasi writes hard", bus=M.amb); put(W(178, "salt", .11, 2), modal((3900, 6100), (150, 190), .06, 1009, 1.2), -12, "table", hit="141 the nib breaks"); put(W(179, "himself", .38), paper("smooth", 1010, .5), -12, "table", hit="141 Salt's paper comes over it"); put(W(179, "belzoni", .10), wood("knock", 1011), -6, "table", hit="141 second knock")
air(A(180), A(181, -.31), lambda d: wind(d, 1012, 340), -26, .1, .1); put(W(180, "so"), cloth(.6, .2, 1013, .1), -15, "open", hit="142 the shirt again"); put(W(180, "and", .23, 2), cloth(.4, .2, 992, .1), -17, "open"); put(W(180, "first", .12), SKIN, -11, "rubble", hit="142 the same scrape"); put(W(180, "workman", .13), cloth(.5, .3, 1014, .8), -16, "rubble", .1, hit="142 the workman's soles"); put(W(180, "says", .17), cloth(1.0, 1., 1015, .8), -13, "rubble", hit="142 or was it Belzoni"); put(W(180, "himself", .29), wood("knock", 1016), -7, "table", hit="142 third knock")
air(A(181), A(182), candle(10), -34, .1, .1); put(W(181, "story", .27), paper("smooth", 1017, 1.1), -14, "table", hit="143 one drawing slides over the other"); put(W(181, "twice"), tick(1900, 604), -11, "table", hit="143 they fit")
put(A(182), room(noon(2.75, False).mean(1), "giza", .25)[:int((W(182, "settle") - A(182)) * SR)], -18, bus=M.amb, w=.2, hit="144 noon, further off"); hush(W(182, "settle"), W(183, "man", .12), 0, .01); HITS["144 the sound stops"] = round(W(182, "settle"), 3)
put(W(183, "might"), breath(1.0, True, 1., 1018, True), -18, "open", hit="144 one man under a straw hat"); put(W(183, "was"), breath(.8, False, 1., 1019, True), -20, "open"); put(W(183, "stayed"), scrape(.35, 500, 3500, 1020, 35), -14, "open", hit="144 he pushes the bag back")
air(W(184, "and", .14), A(186, -.15), lambda d: wind(d, 1021, 600, .7), -20, .5, .05, to=5); put(W(184, "and", .14), plus(thud(.25, 110, 1022, .4), buckle(1023), .4), -12, "open", hit="145 the bag falls open")
for k in range(15): put(W(184, "destroyed", .11) + .17 * k + .012 * k * k, paper("smooth" if k % 3 else "fold", 1024 + k, .4), -16 - .8 * k, "open", min(.9, .05 + .06 * k), min(.9, -.3 + .09 * k), hit="145 the papers go" if k == 0 else None)
hush(A(186, -.13), W(186, "leaves"), 0, .04); put(W(186, "leaves"), plus(wood("put", 1040), paper("drop", 1041, .3), .4), -9, "table", hit="146 his book is shut"); air(W(186, "leaves", .11), A(187, -.23), candle(11), -31, .3, .3)
# ================================================================ 18. The candle
air(W(186, "witness", .75), H(191), granite(8), -33, .5, .02); put(Z(186, .02), BREATH()[:int(1.02 * SR)], -15, "passage", 0, -.25, hit="147 the breath of the first minute", wet=.4); put(W(187, "candle", .74), cloth(.5, .2, 97, .5), -15, "passage", .12, .3, hit="147 cloth on stone, once")
put(W(189, "sixpence") - .15, coin("worn", 2), -9, "open", hit="148 the worn coin"); put(W(189, "sixpence"), coin("silver", 2), -8, "open", hit="148 the sixpence on top of it")
for k, (t, d) in enumerate(((W(191, "third"), .4), (W(191, "was", .06, 2), .4), (W(191, "and", .09, 2), .32))): put(t, scrape(d, 500, 3000, 1042 + k, 45), -15, "table", 0, .5 - .15 * k, hit="149 the small book comes" if k == 0 else None)
put(W(191, "was", 0, 3), thud(.12, 130, 1045, .4), -13, "table", hit="149 they touch"); put(W(191, "first"), filt(nz(.35 * SR, R(1046)), 250, 2600) * np.exp(-T_(.35) * 9) * np.minimum(T_(.35) / .03, 1), -13, "table", hit="149 the flame catches"); hush(W(191, "first", .88), H(191, .26), 0, .1)
put(H(191, .31), plus(stone(.05, 1047), thud(.12, 180, 1048), .7), -8, "passage", hit="150 a candle is set down"); put(H(191, .76), cloth(.6, .2, 1049, .45), -15, "passage", 0, .2); air(H(191, 1.50), A(197), granite(9), -34, .5, .3)
put(H(191, 1.41), plus(stone(.03, 1056), cloth(.3, .1, 1057, .1), .6), -17, "passage", 0, -.1, hit="150 he lifts the candle"); put(W(193, "man"), plus(thud(.09, 210, 1050, .8), cloth(.25, .05, 1051, .5, True), .5), -13, "passage", 0, .2, hit="150 his palm on the wall"); put(W(193, "man", .15), cloth(.5, .2, 1052, .35), -15, "passage", 0, .1, hit="150 he pushes himself up")
put(W(193, "gigantic", .25), thud(.16, 125, 1053, .4), -13, "passage", hit="150 his back finds the roof"); put(W(193, "thats"), creak(.9, 1150, 1054, (9, 20)), -19, "open", hit="150 a fish on a string")
for k, t in enumerate((W(194, "talks", .06), W(194, "he", .06, 2), W(194, "out", .26), W(194, "rooms"))): put(t, cloth(.32, .1, 1055 + k, .05), -17 + (k == 3) * 2, "passage", 0, (-.5, .5, .6, 0)[k], hit="151 his whole arm" if k == 3 else None)
put(H(194), room(plus(crowd(1.62, 14, "mutter", 11, near=2, wash=.6).mean(1), LAUGH[:int(1.4 * SR)].mean(1), .5), "tent", .55)[:int(1.52 * SR)], -17, hit="151 the fair, a long way off", w=.3)
put(W(195, "books"), cat([(0, breath(1.2, True, 1.18, 31), 1.), (1.7, breath(.9, False, 1.18, 32), .8)], 2.8), -18, "passage", .22, .4, hit="152 his breath, from the other side"); put(W(196, "he"), plus(stone(.03, 1060), cloth(.3, .1, 1061, .1), .6), -16, "passage", 0, -.3, hit="152 the candle is lifted")
for k in range(12):
    t = W(196, "says", .28) + .555 * k; RUNS.setdefault("153 bare feet, every step", []).append(round(t, 3)); put(t, plus(step("bare", 1062 + k, .25), np.pad(cloth(.36, .2, 90 + 7 * k, .35), (int(.1 * SR), 0)), .7), -13 - 1.9 * k, "passage", min(.98, .04 + .085 * k), -.15 * (k < 3), hit="152 bare feet, away from us" if k == 0 else None)
hush(W(197, "wrote", -.08), M.N / SR + 1, 0, .25); HITS["153 out of hearing"] = round(W(197, "wrote", -.08), 3); HITS["153 the light goes out"] = round(W(197, "down"), 3)

# ================================================================ no place without air: what was left without one
for a, b, f, db in ((A(40, -.03), W(41, "on"), lambda d: wind(d, 1100, 420), -31), (A(44), A(45), quiet(20), -34), (A(48), A(49), quiet(21), -34), (A(56), A(57), quiet(22), -34), (A(64), A(66), lambda d: wind(d, 1101, 480), -32), (A(68), A(71), lambda d: wind(d, 1102, 420), -31),
                    (A(83), A(85), quiet(23), -34), (W(92, "belzonis", .14), A(93), quiet(24), -35), (A(132, -.26), A(133), quiet(25), -34), (W(139, "photograph"), W(140, "you"), quiet(26), -36), (A(143), W(143, "both", .37), candle(20), -34), (A(156), A(157), lambda d: wind(d, 1103, 360), -31), (A(157), A(158), candle(21), -36), (A(160, -.04), A(161), quiet(27), -34), (W(182, "settle", .07), A(184), lambda d: wind(d, 1104, 420), -33), (A(184), W(184, "and", .14), quiet(28), -34)): air(a, b, f, db, .04, .04)
# ================================================================ silences are written last, after every room
for a, b, to, r in HUSH:
    for bus in (M.mus, M.fx, M.amb): i, j = int(max(0, a - r) * SR), min(M.N, int((b + r) * SR)); t = np.arange(i, j) / SR; k = np.clip((t - a) / r + 1, 0, 1) * np.clip((b - t) / r + 1, 0, 1); bus[i:j] *= (1 - (1 - to) * k)[:, None].astype(np.float32)
# one floor under the whole film, 45 dB down, so that a silence is a room and never a hole. Two places go without it: the cut to Giza, and the end
f = tone(41, 1200, 90, 900, .08); q = int(SR); u = np.linspace(0, 1, q)[:, None]; f[:q] = f[:q] * np.sqrt(u) + f[-q:] * np.sqrt(1 - u); f = f[:-q].astype(np.float32); E1 = int(W(197, "wrote", .2) * SR)
for i in range(0, E1, len(f)): j = min(i + len(f), E1); M.amb[i:j] += f[:j - i] * (REF * 10 ** (-45 / 20) * undo(M.amb, i, j - i))[:, None].astype(np.float32)
i, j = int(A(5) * SR), int(A(5, .3) * SR); M.amb[i:j] = 0; i = E1 - SR // 3; M.amb[i:E1] *= np.linspace(1, 0, E1 - i)[:, None].astype(np.float32)
# and the voice wins, always: over any word where the sounds come nearer than 8 dB in the band that carries speech, everything steps back for that word
bp = lambda x, r: (lambda f: np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (300 / np.maximum(f, 1e-3)) ** 8) / np.sqrt(1 + (f / 4000) ** 8), len(x)))(np.fft.rfftfreq(len(x), 1 / r)); full = lambda bus: (1 / undo(bus, 0, M.N)).astype(np.float32)
bed = bp(sum((bus.mean(1) * full(bus))[::3] for bus in (M.fx, M.amb, M.mus)), SR / 3); vb = bp(vo, sr); vb = vb * REF / np.sqrt(np.mean(vo[np.repeat(np.sqrt(sm(e_, 30)) > .03, h_).nonzero()[0]] ** 2)); near = 0
for l in WD:
    for q, a, b in l["words"]:
        p = lambda x, r: 10 * np.log10(np.mean(x[int(a * r):max(int(b * r), int(a * r) + 20)] ** 2) + 1e-12); d = p(bed, SR / 3) - p(vb, sr) + 8.
        if d > 0:
            near += 1; i, j = int((a - .04) * SR), int((b + .04) * SR); t = np.arange(i, j) / SR; k = np.clip((t - a) / .04 + 1, 0, 1) * np.clip((b - t) / .04 + 1, 0, 1); g = (10 ** (-d * k / 20))[:, None].astype(np.float32)
            for bus in (M.fx, M.amb, M.mus): bus[i:j] *= g
print(f"{near} of {sum(len(l['words']) for l in WD)} words made the sounds step back")
rows = lambda d, key: ",\n".join(f"{json.dumps(k, ensure_ascii=False)}: {json.dumps(v)}" for k, v in sorted(d.items(), key=key))
(HERE / "hits.json").write_text('{"contacts": {\n' + rows(HITS, lambda z: z[1]) + '\n},\n"runs": {\n' + rows(RUNS, lambda z: z[1][0]) + '\n}}\n', encoding="utf-8"); print(len(HITS), "contacts and", len(RUNS), "runs in film/hits.json")
if "--bed" in sys.argv: np.save(sys.argv[sys.argv.index("--bed") + 1], sum((bus.mean(1) * full(bus))[::3] for bus in (M.fx, M.amb, M.mus)).astype(np.float32))
if "--mute" in sys.argv:                                        # --mute 714.1 719.3: a sentence that was cut after the first screening; measured as before, not heard
    i = sys.argv.index("--mute"); i, j = (int(float(q) * sr) for q in sys.argv[i + 1:i + 3]); k = int(.03 * sr); vo[i:i + k] *= np.linspace(1, 0, k); vo[i + k:j] = 0; sf.write(M.voice, vo, sr, subtype="FLOAT")
M.finish(str(OUT), hold=1.6)
