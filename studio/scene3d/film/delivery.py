"""How a line is performed, not only what it says. Used by voice.py; the marks are written by the script-writer agent.

In the words:   *word*   stress it: longer, higher, a little louder          (one, at most two, in a line)
                |  or |.6|   a pause inside the line, .25 s or the seconds given
On the line:    tone=plain    the storyteller; the default
                tone=close    quieter, lower, slower: a secret, a private thought
                tone=urgent   quicker, higher, wider: things are happening now
                tone=heavy    slow, low, narrow: the line that lands. Rare
                end=up        the last word hangs, unfinished: the viewer waits     end=down   it closes
                rate=.95      a pace of its own, on top of the tone (1 is Fenrir's usual)

Kokoro ignores capitals, dots and exclamation marks almost completely (measured, December 2026). But it plans a length and
a pitch for every sound before it speaks, so we open its graph, change the plan, and it says the line that way itself.
Nothing is pitch-shifted afterwards.
"""
from __future__ import annotations
import functools, os, re

RATE = 24000
# pace, pitch in semitones, how wide the pitch moves (1 is his own), level in dB
TONES = {"plain": (1.0, 0.0, 1.0, 0.0), "close": (.90, -1.2, .85, -2.5), "urgent": (1.10, 1.2, 1.25, 1.0), "heavy": (.80, -1.8, .80, .5)}
STRESS = (1.30, 2.6, 2.0)            # longer, semitones up, dB up
MARK = re.compile(r"\*([^*|]+)\*|\|\s*([\d.]+)\s*\||\|")
F0, DUR = "/encoder/Squeeze_output_0", "/encoder/Clip_output_0"


class DeliveryError(ValueError):
    pass


def segments(text: str) -> list[tuple[str, bool, float]]:
    """'It was *not* | there' -> [(words, stressed, pause after)]."""
    out, at = [], 0
    def add(words, hard):
        if words.strip():
            out.append([words.strip(), hard, 0.0])
    for m in MARK.finditer(text):
        add(text[at:m.start()], False)
        if m[1]:
            add(m[1], True)
        elif out:
            out[-1][2] += float(m[2]) if m[2] else .25
        else:
            raise DeliveryError(f"a pause cannot come before the first word: {text}")
        at = m.end()
    add(text[at:], False)
    # "*not*," : the comma belongs to the word before it
    for i in range(len(out) - 1, 0, -1):
        m = re.match(r"^([.,;:!?]+)\s*(.*)$", out[i][0])
        if m and not out[i - 1][2]:
            out[i - 1][0] += m[1]; out[i][0] = m[2]
            if not m[2]:
                out[i - 1][2] += out[i][2]; out.pop(i)
    if any("*" in s for s, *_ in out):
        raise DeliveryError(f"a * has no partner: {text}")
    return [tuple(s) for s in out]


def plain(text: str) -> str:
    """The words alone, for captions and for counting."""
    t = re.sub(r"\s+", " ", MARK.sub(lambda m: m[1] or " ", text)).strip()
    return re.sub(r"\s+([.,;:!?])", r"\1", t)


def marked(text: str, a: dict) -> bool:
    return bool(MARK.search(text)) or a.get("tone", "plain") != "plain" or "end" in a or float(a.get("rate", 1)) != 1


@functools.lru_cache(maxsize=1)
def session(model: str):
    """The same model with its plan opened: a pace for each sound, a pitch curve to multiply, and the lengths given back."""
    import onnx, onnxruntime as ort
    from onnx import TensorProto, helper
    m = onnx.load(model); g = m.graph
    if not any(F0 in n.output for n in g.node) or not any(DUR in n.output for n in g.node):
        raise DeliveryError("this Kokoro export has other layer names; use kokoro-v1.0.onnx, the one docs/toolbox.md fetches")
    i = next(i for i, n in enumerate(g.node) if F0 in n.output)
    for n in g.node:
        n.input[:] = ["f0_directed" if x == F0 else x for x in n.input]
    g.node.insert(i + 1, helper.make_node("Mul", [F0, "bend"], ["f0_directed"], name="directed"))
    g.input.append(helper.make_tensor_value_info("bend", TensorProto.FLOAT, [1, None]))
    s = next(x for x in g.input if x.name == "speed"); s.type.tensor_type.shape.dim[0].Clear(); s.type.tensor_type.shape.dim[0].dim_param = "sounds"
    g.output.append(helper.make_tensor_value_info(DUR, TensorProto.FLOAT, None)); g.output.append(helper.make_tensor_value_info(F0, TensorProto.FLOAT, None))
    o = ort.SessionOptions(); o.intra_op_num_threads = int(os.environ.get("VOICE_THREADS", 1)); o.log_severity_level = 3
    return ort.InferenceSession(m.SerializeToString(), o, providers=["CPUExecutionProvider"])


VOWEL = set("aeiouyæɑɒɔəɚɛɜɝɪʊʌɐᵻɨʉAIOWYQ")
BUNDLE = (110, 330)                  # sounds in one breath of the model: Kokoro's makers say 100 to 200 is best, short lines worst


def phonemes(kokoro, text: str, say: dict) -> str:
    """The text as sounds. say.json gives a name another spelling ("Pee-car") or its exact sounds ("/plˈɪni/")."""
    vocab = kokoro.tokenizer.vocab; ph = lambda t: " ".join("".join(c for c in kokoro.tokenizer.phonemize(t, "en-us") if c in vocab).split())
    exact = {x: y[1:-1] for x, y in say.items() if y[:1] == "/" and y[-1:] == "/" and re.search(rf"(?<!\w){re.escape(x)}(?!\w)", text)}   # a whole word: Mycenae is not in Mycenaeans
    for x, y in say.items():
        if x not in exact and y[:1] != "/":
            text = text.replace(x, y)
    out = ph(text)
    for x, y in exact.items():
        if ph(x) not in out:
            raise DeliveryError(f"cannot find {x} in the sounds of: {text[:70]}")
        out = out.replace(ph(x), y)
    return out


def sounds(kokoro, text: str, say: dict) -> tuple[list[str], list[bool], dict]:
    """The sounds of one line, which of them are stressed, and the waits: {position: seconds}.

    The whole line is turned into sounds first and the marks are found in it afterwards. Doing it piece by piece made the
    voice read a lone "a" as "ay" (heard by the owner, 27 December 2026)."""
    from difflib import SequenceMatcher
    vocab = kokoro.tokenizer.vocab
    def ph(t):
        return phonemes(kokoro, t, say)
    whole = ph(plain(text)); segs = segments(text); hard = [False] * len(whole); waits = {}
    if len(segs) > 1 or segs[0][1]:
        cut, ends = "", []
        for words, *_ in segs:
            cut += (" " if cut else "") + ph(words); ends.append(len(cut))
        blocks = SequenceMatcher(None, cut, whole, autojunk=False).get_matching_blocks()
        spaces = [i for i, c in enumerate(whole) if c == " "] + [len(whole)]
        def there(e):                                  # the same place in the line as it is really said
            b = max((b for b in blocks if b.a <= e and b.size), key=lambda b: b.a, default=blocks[0]); q = b.b + min(e - b.a, b.size) if e >= b.a else 0
            near = min(spaces, key=lambda x: abs(x - q)); return near if abs(near - q) <= 3 else q
        at = [there(e) for e in ends[:-1]] + [len(whole)]; a = 0
        for (words, stress, wait), b in zip(segs, at):
            if stress:
                hard[a:b] = [whole[j] != " " for j in range(a, b)]
            if wait:
                waits[b] = wait
            a = b
    return list(whole), hard, waits


def perform_lines(kokoro, model: str, lines: list[tuple[str, dict]], voice: str, speed: float, say: dict) -> list[tuple]:
    """Several lines said in one breath, each with its own tone, and handed back one by one: [(audio, times)].
    times is [(letters of the plain text said so far, seconds)], so that captions follow the real voice."""
    import numpy as np
    vocab = kokoro.tokenizer.vocab; chars, hard, spans, waits = [], [], [], []
    for text, a in lines:
        tone = a.get("tone", "plain")
        if tone not in TONES or a.get("end", "up") not in ("up", "down"):
            raise DeliveryError(f"tone is one of {', '.join(TONES)}; end is up or down: {a}")
        c, h, w = sounds(kokoro, text, say)
        if chars:
            chars.append(" "); hard.append(False)
        spans.append((len(chars), len(chars) + len(c))); waits.append({spans[-1][0] + k: v for k, v in w.items()}); chars += c; hard += h
    if len(chars) > 500:
        raise DeliveryError(f"too much for one breath, split it: {lines[0][0][:60]}")
    N = len(chars) + 2; pace = np.full(N, speed, "float32"); semis, wide, level = np.zeros(N), np.ones(N), np.zeros(N)
    for (text, a), (b, e) in zip(lines, spans):
        p, s, w, l = TONES[a.get("tone", "plain")]; pace[b + 1:e + 1] = speed * p * float(a.get("rate", 1)); semis[b + 1:e + 1] = s; wide[b + 1:e + 1] = w; level[b + 1:e + 1] = l
    H = np.array([False, *hard, False]); V = np.array([False, *[c in VOWEL for c in chars], False])
    pace[H & V] /= STRESS[0]; pace[H & ~V] /= 1 + (STRESS[0] - 1) * .3        # a stressed word is a longer vowel, not longer consonants
    ses = session(model); style = kokoro.get_voice_style(voice)[len(chars) - 1].reshape(1, -1).astype("float32")
    feed = {"tokens": np.array([[0, *[vocab[c] for c in chars], 0]], dtype="int64"), "style": style, "speed": pace}
    _, dur, f0 = ses.run(None, {**feed, "bend": np.ones((1, 1), "float32")})
    dur = dur.ravel().astype(int); f0 = f0.ravel(); per = len(f0) // dur.sum(); edge = np.concatenate([[0], np.cumsum(dur)])
    spread = lambda v: np.repeat(np.repeat(v, dur), per); voiced = f0 > 40; bend = spread(semis)
    for (text, a), (b, e) in zip(lines, spans):
        m = np.zeros(len(f0), bool); m[edge[b + 1] * per:edge[e + 1] * per] = True; m &= voiced
        if not m.any():
            continue
        w = TONES[a.get("tone", "plain")][2]; mid = np.median(np.log2(f0[m])); bend[m] += np.clip((np.log2(f0[m]) - mid) * 12 * (w - 1), -4, 4)
        if "end" in a:                                 # the last half second turns up or falls away
            tail = int(np.nonzero(m)[0][-1]) + 1; k = min(tail - edge[b + 1] * per, int(.55 * RATE / 600 * per))
            bend[tail - k:tail] += np.linspace(0, 1, k) ** 1.3 * (6.0 if a["end"] == "up" else -3.5)
    bend += spread(H.astype(float)) * STRESS[1]
    w = np.hanning(2 * per * 3 + 1); bend = np.convolve(np.pad(bend, len(w) // 2, mode="edge"), w / w.sum(), "valid")
    x = ses.run(None, {**feed, "bend": (2 ** (bend / 12)).astype("float32")[None]})[0].ravel(); hop = len(x) / edge[-1]
    gain = np.repeat(np.repeat(level + H * STRESS[2], dur), int(round(hop)))[:len(x)]; gain = np.pad(gain, (0, len(x) - len(gain)), mode="edge")
    w = np.hanning(int(.05 * RATE)); gain = np.convolve(np.pad(gain, len(w) // 2, mode="edge"), w / w.sum(), "same")[len(w) // 2:][:len(x)]; x = x * 10 ** (gain / 20)
    power = np.convolve(np.abs(x), np.ones(360) / 360, "same"); at = lambda i: int(edge[min(i + 1, len(edge) - 1)] * hop)
    def quiet(i, back=.03, on=.12):                    # the quietest instant beside the space, so that no sound is cut in two
        c = at(i); a0, b0 = max(0, c - int(back * RATE)), min(len(x) - 1, c + int(on * RATE)); return a0 + int(np.argmin(power[a0:b0]))
    def soft(y, a=True, b=True):
        y = y.copy(); f = min(144, len(y) // 2)
        if f and a: y[:f] *= np.linspace(0, 1, f)
        if f and b: y[-f:] *= np.linspace(1, 0, f)
        return y
    out, cuts = [], [0] + [quiet(e) for _, e in spans[:-1]] + [len(x)]
    for (text, a), (b, e), w, lo, hi in zip(lines, spans, waits, cuts, cuts[1:]):
        loud = np.where(np.abs(x[lo:hi]) > .01)[0]; hi = min(hi, lo + int(loud[-1]) + 1440); lo = max(lo, lo + int(loud[0]) - 480)
        parts, prev, stops = [], lo, []
        for i, sec in sorted(w.items()):
            c = min(max(quiet(i), prev + 1), hi - 1); parts += [soft(x[prev:c], prev > lo), np.zeros(int(sec * RATE))]; stops.append((c, int(sec * RATE))); prev = c
        parts.append(x[prev:hi]); y = soft(np.concatenate(parts)).astype("float32")
        real = lambda q: (min(max(q, lo), hi) - lo + sum(z for c, z in stops if c < q)) / RATE
        n = len(plain(text)) + 1; L = max(1, e - b); marks = sorted({0, *w, *[j for j in range(b, e) if chars[j] == " "]} - {0}) + [e]
        out.append((np.clip(y, -1, 1), [(0, 0.0)] + [(round((j - b) / L * n), round(real(at(j)), 4)) for j in marks[:-1]] + [(n, round(real(hi), 4))]))
    return out


def bundles(lines: list[tuple[str, dict]], breaks: set[int]) -> list[list[int]]:
    """Which lines to say in one breath. breaks holds the lines that must start a new one: a chapter, a long silence."""
    out, size = [], 0
    for i, (text, _) in enumerate(lines):
        n = int(len(plain(text)) * 1.05) + 1
        if not out or i in breaks or size + n > BUNDLE[1] or (size >= BUNDLE[0] and plain(lines[i - 1][0])[-1:] in ".?!"):
            out.append([]); size = 0
        out[-1].append(i); size += n
    if len(out) > 1 and sum(len(plain(lines[i][0])) for i in out[-1]) < BUNDLE[0] // 2 and out[-1][0] not in breaks and sum(len(plain(lines[i][0])) for i in out[-2] + out[-1]) < BUNDLE[1]:
        last = out.pop(); out[-1] += last
    return out


def perform(kokoro, model: str, text: str, a: dict, voice: str, speed: float, say: dict):
    """One line by itself. Prefer perform_lines: short lines alone are where this voice is weakest."""
    return perform_lines(kokoro, model, [(text, a)], voice, speed, say)[0]


# What the voice gets before the mix: rumble out, a little less box, more edge on the consonants, some air, steadier level.
CLEAR = ("highpass=f=75,equalizer=f=260:t=q:w=1.1:g=-2.2,equalizer=f=3600:t=q:w=1.0:g=3.0,equalizer=f=8200:t=q:w=.8:g=2.5,"
         "deesser=i=.25:m=.5:f=.5,acompressor=threshold=-22dB:ratio=2.2:attack=8:release=140:makeup=2.2,alimiter=limit=.93:level=false")
