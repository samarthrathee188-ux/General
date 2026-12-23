"""Parse salted.film.txt, speak it with Kokoro am_fenrir, write timing.json, vo.wav and the SRT.

python voice.py <kokoro.onnx> <voices.bin> <outDir> [--jobs 3]
Each line is cached by its text, so an edit re-speaks one line. Pace comes from the pauses.
"""
import hashlib, json, re, shlex, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
RATE, SPEED, VOICE, CUTIN = 24000, .90, "am_fenrir", .22
# Only how a name sounds. Captions always use the script's own spelling.
SAY = {"Janin": "Jannin", "Harpending": "Harpen-ding", "exposé": "expozay", "J. B. Cooper": "Jay Bee Cooper"}


def attrs(s):
    return dict(x.split("=", 1) if "=" in x else (x, "1") for x in shlex.split(s))


def parse(text):
    beats, chapter = [], None
    for n, raw in enumerate(text.splitlines(), 1):
        l = raw.strip()
        if not l or l.startswith("# ") or l.startswith("#,"): continue
        if l.startswith("== "): chapter = l[3:]; continue
        if l.startswith("@ "):
            p = l[2:].split(None, 1)
            beats.append({"set": p[0], **(attrs(p[1]) if len(p) > 1 else {}), "chapter": chapter, "lines": []}); continue
        if l.startswith("~"):
            m = re.match(r"~\s+([\d.]+)\s*\[(.*)\]$", l); assert m, (n, l)
            beats[-1]["lines"].append({"text": "", "hold": float(m[1]), **attrs(m[2])}); continue
        if l.startswith("["):
            m = re.match(r'\[((?:[^\]"]|"[^"]*")*)\]\s*(.*?)\s*(?:\{(.*?)\})?$', l); assert m and m[2], (n, l)
            a = attrs(m[1]); beats[-1]["lines"].append({**a, "gap": float(a.get("gap", .4)), "text": m[2].strip(), "src_ids": (m[3] or "").split()}); continue
        if beats or chapter: raise SystemExit(f"line {n}: {l}")
    return beats


_k = None
def speak(job):
    global _k
    text, model, voices, out = job
    import numpy as np, soundfile as sf
    if _k is None:
        import onnxruntime as ort
        from kokoro_onnx import Kokoro
        o = ort.SessionOptions(); o.intra_op_num_threads = 1
        _k = Kokoro.from_session(ort.InferenceSession(model, o, providers=["CPUExecutionProvider"]), voices)
    for a, b in SAY.items(): text = text.replace(a, b)
    a, r = _k.create(text, voice=VOICE, speed=SPEED, lang="en-us"); assert r == RATE
    e = np.where(np.abs(a) > .01)[0]
    sf.write(out, a[max(0, e[0] - 480): e[-1] + 1440].astype("float32"), RATE)


def chunks(text, cap=44):
    out, cur = [], ""
    for w in text.split():
        if cur and (len(cur) + len(w) + 1 > cap or (cur[-1] in ".?!" ) or (cur[-1] in ",:" and len(cur) > 22)): out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    if cur: out.append(cur)
    return out


def main(model, voices, outdir, jobs=3):
    import numpy as np, soundfile as sf
    out = Path(outdir); (out / "lines").mkdir(parents=True, exist_ok=True)
    B = parse((HERE / "salted.film.txt").read_text())
    key = lambda s: out / "lines" / (hashlib.sha1(f"{VOICE}{SPEED}{sorted(SAY.items())}{s}".encode()).hexdigest()[:16] + ".wav")
    todo = {l["text"]: (l["text"], model, voices, str(key(l["text"]))) for b in B for l in b["lines"] if l["text"] and not key(l["text"]).exists()}
    print(len(todo), "lines to speak", flush=True)
    with ProcessPoolExecutor(jobs) as ex: list(ex.map(speak, todo.values()))
    t, parts, srt, words, spoken = 0.0, [], [], 0, 0.0
    def push(x):
        nonlocal t; parts.append(x); t += len(x) / RATE
    z = lambda s: np.zeros(int(round(s * RATE)), "float32")
    for b in B:
        b["t0"] = t
        for i, l in enumerate(b["lines"]):
            l["t0"] = t
            if not l["text"]: push(z(l["hold"])); l["a"], l["b"] = l["t0"], t; l["t1"] = t; continue
            if i == 0: push(z(CUTIN))
            x, _ = sf.read(str(key(l["text"])), dtype="float32"); l["a"] = t; push(x); l["b"] = t
            words += len(l["text"].split()); spoken += l["b"] - l["a"]
            c = chunks(l["text"]); w = [len(q) + 6 for q in c]; q0 = l["a"]; l["caps"] = []
            for q, v in zip(c, w):
                q1 = q0 + (l["b"] - l["a"]) * v / sum(w); l["caps"].append([round(q0, 3), round(q1, 3), q]); q0 = q1
            l["caps"][-1][1] = round(l["b"] + min(.25, l["gap"] * .6), 3)
            srt += l["caps"]; push(z(l["gap"])); l["t1"] = t
        b["t1"] = t
    x = np.concatenate(parts); sf.write(str(out / "vo.wav"), x, RATE)
    json.dump({"dur": round(t, 3), "beats": B}, open(out / "timing.json", "w"), indent=0)
    st = lambda s: f"{int(s//3600):02}:{int(s%3600//60):02}:{int(s%60):02},{int(s*1000%1000):03}"
    (out / "salted.srt").write_text("\n".join(f"{i}\n{st(a)} --> {st(b)}\n{q}\n" for i, (a, b, q) in enumerate(srt, 1)), encoding="utf-8")
    print(f"{words} words, speech {spoken/60:.2f} min = {words/spoken*60:.0f} wpm; film {t/60:.2f} min = {words/t*60:.0f} wpm overall; {len(B)} beats, {sum(len(b['lines']) for b in B)} lines")
    seen = None
    for b in B:
        if b["chapter"] != seen: seen = b["chapter"]; print(f"{int(b['t0']//60)}:{int(b['t0']%60):02} {seen}")


if __name__ == "__main__": main(*sys.argv[1:4], jobs=int(sys.argv[sys.argv.index("--jobs") + 1]) if "--jobs" in sys.argv else 3)
