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
import functools, re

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
    o = ort.SessionOptions(); o.intra_op_num_threads = 1; o.log_severity_level = 3
    return ort.InferenceSession(m.SerializeToString(), o, providers=["CPUExecutionProvider"])


def perform(kokoro, model: str, text: str, a: dict, voice: str, speed: float, say: dict):
    """The audio, and [(letters of the plain text spoken so far, seconds)] so that captions follow the real voice."""
    import numpy as np
    tone = a.get("tone", "plain")
    if tone not in TONES or a.get("end", "up") not in ("up", "down"):
        raise DeliveryError(f"tone is one of {', '.join(TONES)}; end is up or down: {a}")
    pace, semis, wide, level = TONES[tone]; pace *= speed * float(a.get("rate", 1))
    toks, hard, brk, letters = [], [], {}, [(0, 0)]
    vocab = kokoro.tokenizer.vocab; n = 0
    for words, stress, pause in segments(text):
        said = words
        for x, y in say.items():
            said = said.replace(x, y)
        t = [vocab[c] for c in " ".join(kokoro.tokenizer.phonemize(said, "en-us").split()) if c in vocab]
        if toks:
            toks.append(vocab[" "]); hard.append(False)
        toks += t; hard += [stress] * len(t); n += len(words) + 1; letters.append((n, len(toks)))
        if pause:
            brk[len(toks)] = pause
    if len(toks) > 500:
        raise DeliveryError(f"line too long to perform in one breath, split it: {text[:60]}")
    H = np.array([False, *hard, False]); N = len(H)
    pacev = np.full(N, pace, "float32"); pacev[H] /= STRESS[0]
    s = session(model); style = kokoro.get_voice_style(voice)[len(toks) - 1].reshape(1, -1).astype("float32")
    feed = {"tokens": np.array([[0, *toks, 0]], dtype="int64"), "style": style, "speed": pacev}
    _, dur, f0 = s.run(None, {**feed, "bend": np.ones((1, 1), "float32")})
    dur = dur.ravel().astype(int); f0 = f0.ravel(); per = len(f0) // dur.sum(); edge = np.concatenate([[0], np.cumsum(dur)])
    bend = np.zeros(len(f0)); on = np.repeat(np.repeat(H, dur), per); voiced = f0 > 40
    if voiced.any():                                       # widen or narrow his own melody around its middle, then move it
        mid = np.median(np.log2(f0[voiced])); bend[voiced] = (np.log2(f0[voiced]) - mid) * 12 * (wide - 1)
    bend = np.clip(bend, -4, 4) + semis + on * STRESS[1]
    if "end" in a:                                         # the last half second turns up or falls away
        k = min(len(bend), int(.55 * RATE / 600 * per)); tail = int(np.nonzero(voiced)[0][-1]) + 1 if voiced.any() else len(bend)
        k = min(k, tail); ramp = np.linspace(0, 1, k) ** 1.3 * (6.0 if a["end"] == "up" else -3.5); bend[tail - k:tail] += ramp; bend[tail:] += ramp[-1]
    w = np.hanning(2 * per * 2 + 1); bend = np.convolve(np.pad(bend, len(w) // 2, mode="edge"), w / w.sum(), "valid")
    x = s.run(None, {**feed, "bend": (2 ** (bend / 12)).astype("float32")[None]})[0].ravel()
    hop = len(x) / edge[-1]; at = lambda i: int(edge[i + 1] * hop)          # where sound i starts; +1 skips the lead-in
    gain = np.full(len(x), float(level)); gain[np.repeat(np.repeat(H, dur), int(round(hop)))[:len(x)]] += STRESS[2]
    w = np.hanning(int(.05 * RATE)); gain = np.convolve(np.pad(gain, len(w) // 2, mode="edge"), w / w.sum(), "same")[len(w) // 2:][:len(x)]
    x = x * 10 ** (gain / 20)
    loud = np.where(np.abs(x) > .01)[0]; lo, hi = max(0, loud[0] - 480), min(len(x), loud[-1] + 1440)
    parts, prev, shift, cuts = [], lo, 0, []
    for i, sec in sorted(brk.items()):                     # cut where the voice is quietest near the space, and wait
        c = min(max(at(i), lo + 1), hi - 1); a0, b0 = max(prev + 1, c - 1200), min(hi - 1, c + 2400); e = np.convolve(np.abs(x[a0:b0]), np.ones(240), "same"); c = a0 + int(np.argmin(e))
        p = x[prev:c].copy(); f = min(120, len(p)); p[-f:] *= np.linspace(1, 0, f); parts += [p, np.zeros(int(sec * RATE))]; cuts.append((c, int(sec * RATE))); prev = c
    parts.append(x[prev:hi]); y = np.concatenate(parts).astype("float32")
    real = lambda q: (min(max(q, lo), hi) - lo + sum(z for c, z in cuts if c < q)) / RATE
    times = [(0, 0.0)] + [(l, real(at(i) if i < len(toks) else hi)) for l, i in letters[1:]]
    return np.clip(y, -1, 1), times
