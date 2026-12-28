"""mouth.py <voice dir> [line=from:to ...]   Shapes of a talking mouth from the narrator's own words, for sets/mouths.js.

When a man on the screen says what the voice is saying, his lips must meet on every m, b and p and part on every vowel. The sounds of a word come from
espeak (inside kokoro_onnx), the time of the word from words.json; inside a word a vowel gets more time than a consonant. The mouth is 50 ms ahead of
the sound, as it is in life. line=from:to takes only the words that begin between two times (a quotation).
Writes for each line a list of [t, opening in mm, wide, round, press, bite, upper lip]."""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
#        open wide round press bite up      seconds weigh
V = {"ɑː": (14, .1, 0), "ɑ": (14, .1, 0), "a": (13, .3, 0), "æ": (12, .55, 0), "ɛ": (9, .45, 0), "ʌ": (8, .1, 0), "ə": (6, .1, 0), "ɚ": (6, 0, .35), "ɜː": (7, 0, .35),
     "ᵻ": (5, .4, 0), "ɪ": (5, .5, 0), "iː": (4.5, .9, 0), "i": (4.5, .8, 0), "ɔː": (11, 0, .5), "ɔ": (10, 0, .5), "oʊ": (8, 0, .85), "oː": (8, 0, .8), "uː": (4, 0, 1), "u": (4, 0, 1), "ʊ": (5, 0, .7),
     "aɪ": (12, .4, 0), "eɪ": (8, .7, 0), "aʊ": (12, 0, .5), "ɔɪ": (9, .2, .5)}
C = {"m": (0, 0, 0, 1), "b": (0, 0, 0, 1), "p": (0, 0, 0, 1), "f": (1.5, 0, 0, 0, 1, .4), "v": (1.5, 0, 0, 0, 1, .4), "θ": (4, .2, 0), "ð": (4, .2, 0), "t": (3.5, .25, 0), "d": (3.5, .25, 0), "n": (4, .2, 0),
     "l": (5, .15, 0), "s": (2.5, .45, 0), "z": (2.5, .45, 0), "ʃ": (3, 0, .6), "ʒ": (3, 0, .6), "k": (5, .1, 0), "ɡ": (5, .1, 0), "g": (5, .1, 0), "ŋ": (5, .15, 0), "ɹ": (4.5, 0, .45), "ɾ": (4, .2, 0), "j": (4, .6, 0), "w": (3, 0, 1), "h": (6, .1, 0)}
SOUNDS = sorted(list(V) + list(C), key=len, reverse=True)


def sounds(tok, word):
    s = re.sub(r"[ˌ‿.,!?;:\"“” ]", "", tok.phonemize(word, "en-us")); out, stress, i = [], False, 0
    while i < len(s):
        if s[i] == "ˈ": stress = True; i += 1; continue
        p = next((p for p in SOUNDS if s.startswith(p, i)), None)
        if p is None: i += 1; continue
        v = p in V; out.append((p, (2.0 if len(p) > 1 else 1.5) * (1.35 if stress and v else 1) if v else (.8 if p in "tdkɡgɾ" else 1.0), stress and v))
        if v: stress = False
        i += len(p)
    return out


def line(tok, words, a=None, b=None):
    K, LEAD, last = [], .050, None
    for w, t0, t1 in words:
        if a is not None and not a - 1e-3 <= t0 < b: continue
        if last is not None and t0 - last > .16: K += [[last + .05, 0, 0, 0, 0, 0, 0], [t0 - .06, 0, 0, 0, 0, 0, 0]]
        elif last is None: K.append([t0 - .16, 0, 0, 0, 0, 0, 0])
        S = sounds(tok, w); T = sum(d for _, d, _ in S) or 1; t = t0
        for p, d, st in S:
            q = (list(V.get(p) or C[p]) + [0] * 6)[:6]; n = d / T * (t1 - t0); q[0] *= 1.1 if st else .85 if p in V else 1
            if p in "mbp": K += [[t + n * .25, *q], [t + max(n * .75, n * .25 + .034), *q]]
            else: K.append([t + n * .5, *q])
            t += n
        last = t1
    K.append([last + .12, 0, 0, 0, 0, 0, 0]); out = []
    for k in K:
        k[0] -= LEAD
        if out and k[0] <= out[-1][0] + .012: k[0] = out[-1][0] + .014
        out.append([round(v, 3) for v in k])
    return out


if __name__ == "__main__":
    from kokoro_onnx.tokenizer import Tokenizer
    tok, W, R = Tokenizer(), {l["n"]: l["words"] for l in json.loads(Path(sys.argv[1], "words.json").read_text())}, {}
    for a in sys.argv[2:]:
        n, _, r = a.partition("="); K = []
        for part in (r.split(",") if r else [""]):
            lo, hi = map(float, part.split(":")) if part else (None, None); K += line(tok, W[int(n)], lo, hi)
        R[n] = K
    (HERE / "sets" / "mouths.js").write_text("// written by film/mouth.py from the narrator's words: [t, opening mm, wide, round, press, bite, upper lip]\nexport const MOUTH=" + json.dumps(R, separators=(",", ":")) + ";\n")
    print({n: len(k) for n, k in R.items()}, "to", HERE / "sets" / "mouths.js")
