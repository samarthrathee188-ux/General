"""Parse a .film.txt, speak it with Kokoro am_fenrir, write timing.json, vo.wav and the SRT.

python voice.py <script.film.txt> <kokoro.onnx> <voices.bin> <outDir> [--jobs 3] [--first 2]
Each line is cached by its text, so an edit re-speaks one line. Pace comes from the pauses.
say.json beside the script holds how names sound. --first N builds only the first N chapters, for a demo.
A line can also be performed: *stress*, | pause |, tone=close|urgent|heavy, end=up|down, rate=. See delivery.py.
As soon as one line of a script is performed, all of it is spoken in passages of several lines, which is where this voice is
clearest, and cleaned up for the mix. A script with no marks is spoken as it always was. Then listen: studio/voicecheck.py
"""
import hashlib, json, re, shlex, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import delivery

RATE, SPEED, VOICE, CUTIN = 24000, .90, "am_fenrir", .22
TOGETHER = 1.0                  # in one breath. Gives about 17.6 letters a second, the pace of SALTED (17.3), which the owner approved; 1.08 gave 19.1
# How names sound, from say.json: another spelling, or the exact sounds between slashes ("Pliny": "/plˈɪni/"). Captions always use the script's own spelling.
SAY = {}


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
            m = re.match(r'\[((?:[^\]"]|"[^"]*")*)\]\s*(.*?)\s*(?:\{(.*?)\})?$', l); assert m and m[2] and "{" not in m[2], (n, "a source tag must come last, or it is read aloud", l)
            a = attrs(m[1]); beats[-1]["lines"].append({**a, "gap": float(a.get("gap", .4)) * (.6 if m[2].strip().endswith(",") and float(a.get("gap", .4)) <= .5 else 1), "text": delivery.plain(m[2]), "said": m[2].strip(), "src_ids": (m[3] or "").split()}); continue
        if beats or chapter: raise SystemExit(f"line {n}: {l}")
    return beats


_k = None
def speak(job):
    global _k
    text, model, voices, out, say, how = job
    import numpy as np, soundfile as sf
    if _k is None:
        import onnxruntime as ort
        from kokoro_onnx import Kokoro
        o = ort.SessionOptions(); o.intra_op_num_threads = 1
        _k = Kokoro.from_session(ort.InferenceSession(model, o, providers=["CPUExecutionProvider"]), voices)
    if how is not None:                                   # text, out and how are lists here: one passage, line by line
        for (x, times), o in zip(delivery.perform_lines(_k, model, list(zip(text, how)), VOICE, TOGETHER, say), out):
            Path(o).with_suffix(".json").write_text(json.dumps(times)); sf.write(o, x, RATE)
        return
    if any(b[:1] == "/" and a in text for a, b in say.items()):
        a, r = _k.create(delivery.phonemes(_k, text, say), voice=VOICE, speed=SPEED, is_phonemes=True)
    else:
        for a, b in say.items(): text = text.replace(a, b)
        a, r = _k.create(text, voice=VOICE, speed=SPEED, lang="en-us")
    assert r == RATE
    e = np.where(np.abs(a) > .01)[0]
    sf.write(out, a[max(0, e[0] - 480): e[-1] + 1440].astype("float32"), RATE)


def chunks(text, cap=44):
    """Caption phrases: whole sentences where they fit, otherwise the most even split that
    prefers a comma and never leaves a word on its own or ends on 'the', 'a', 'of'."""
    import re
    weak = {"a", "an", "the", "of", "to", "in", "on", "at", "and", "or", "but", "for", "his", "her", "their", "that", "he", "it", "is", "was", "with", "as", "by", "from", "mr.", "henry", "philip", "george", "william", "general", "clarence", "j.", "b."}
    out = []
    for sent in re.findall(r".*?(?<!Mr)(?<!\bJ)(?<!\bB)[.?!](?:\s+|$)|.+$", text):
        w = sent.split(); n = len(w); best = [(0, None)] + [(1e9, None)] * n
        for e in range(1, n + 1):
            for b in range(e):
                L = len(" ".join(w[b:e]))
                if L > cap and e - b > 1: continue
                c = best[b][0] + 6 + ((cap * .72 - L) / 9) ** 2 * (1 if not (b == 0 and e == n) else 0)
                if e < n: c += 0 if w[e - 1][-1] in ",:;" else 5; c += 14 if w[e - 1].lower() in weak else 0
                if e - b == 1 and n > 1: c += 30
                if c < best[e][0]: best[e] = (c, b)
        cut, e = [], n
        while e: b = best[e][1]; cut.append(" ".join(w[b:e])); e = b
        out += cut[::-1]
    return out


def main(script, model, voices, outdir, jobs=3, first=0):
    import numpy as np, soundfile as sf
    out = Path(outdir); (out / "lines").mkdir(parents=True, exist_ok=True)
    script = Path(script); say = script.with_name("say.json"); SAY.update(json.loads(say.read_text(encoding="utf-8")) if say.exists() else {})
    B = parse(script.read_text(encoding="utf-8"))
    if first: keep = list(dict.fromkeys(b["chapter"] for b in B))[:first]; B = [b for b in B if b["chapter"] in keep]
    key = lambda s: out / "lines" / (hashlib.sha1(f"{VOICE}{SPEED}{sorted(SAY.items())}{s}".encode()).hexdigest()[:16] + ".wav")
    # a script with no marks keeps the names and the sound it always had
    L = [l for b in B for l in b["lines"] if l["text"]]; directed = any(delivery.marked(l["said"], l) for l in L)
    if directed:
        breaks, n, seen = set(), 0, None
        for b in B:
            for l in b["lines"]:
                if not l["text"]:
                    breaks |= {n} if l["hold"] >= 1 else set(); continue
                breaks |= {n} if b["chapter"] != seen else set(); seen = b["chapter"]; n += 1
        how = [{k: l[k] for k in ("tone", "rate", "end") if k in l} for l in L]; todo = {}
        for g in delivery.bundles([(l["said"], h) for l, h in zip(L, how)], breaks):
            name = f"{[(L[i]['said'], sorted(how[i].items())) for i in g]}{delivery.TONES}{delivery.STRESS}{TOGETHER}"
            for i in g: L[i]["_wav"] = str(key(f"{name}{i - g[0]}"))
            if not all(Path(L[i]["_wav"]).exists() for i in g):
                todo[name] = ([L[i]["said"] for i in g], model, voices, [L[i]["_wav"] for i in g], dict(SAY), [how[i] for i in g])
    else:
        for l in L: l["_wav"] = str(key(l["text"]))
        todo = {l["text"]: (l["text"], model, voices, l["_wav"], dict(SAY), None) for l in L if not Path(l["_wav"]).exists()}
    print(len(todo), "passages to speak" if directed else "lines to speak", flush=True)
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
            x, _ = sf.read(l["_wav"], dtype="float32"); l["a"] = t; push(x); l["b"] = t
            words += len(l["text"].split()); spoken += l["b"] - l["a"]
            c = chunks(l["text"]); w = [len(q) + 6 for q in c]; q0 = l["a"]; l["caps"] = []
            for q, v in zip(c, w):
                q1 = q0 + (l["b"] - l["a"]) * v / sum(w); l["caps"].append([round(q0, 3), round(q1, 3), q]); q0 = q1
            if directed:                        # a pause or a slow word moves the caption with it
                at, sec = zip(*json.loads(Path(l["_wav"]).with_suffix(".json").read_text())); done = 0
                for cap in l["caps"]:
                    cap[0] = round(l["a"] + float(np.interp(done, at, sec)), 3); done += len(cap[2]) + 1; cap[1] = round(l["a"] + float(np.interp(done, at, sec)), 3)
            l["caps"][-1][1] = round(l["b"] + min(.25, l["gap"] * .6), 3)
            srt += l["caps"]; push(z(l["gap"])); l["t1"] = t
        b["t1"] = t
    x = np.concatenate(parts); sf.write(str(out / "vo.wav"), x, RATE)
    if directed:
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(out / "vo.wav"), "-af", delivery.CLEAR, "-ar", str(RATE), "-ac", "1", str(out / "vo_clear.wav")], check=True)
        y, _ = sf.read(str(out / "vo_clear.wav"), dtype="float32"); y = np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]; sf.write(str(out / "vo.wav"), y, RATE); (out / "vo_clear.wav").unlink()
    for l in L: l.pop("_wav")
    json.dump({"dur": round(t, 3), "beats": B}, open(out / "timing.json", "w"), indent=0)
    st = lambda s: f"{int(s//3600):02}:{int(s%3600//60):02}:{int(s%60):02},{int(s*1000%1000):03}"
    (out / (script.name.split(".")[0] + ".srt")).write_text("\n".join(f"{i}\n{st(a)} --> {st(b)}\n{q}\n" for i, (a, b, q) in enumerate(srt, 1)), encoding="utf-8")
    print(f"{words} words, speech {spoken/60:.2f} min = {words/spoken*60:.0f} wpm; film {t/60:.2f} min = {words/t*60:.0f} wpm overall; {len(B)} beats, {sum(len(b['lines']) for b in B)} lines")
    seen = None
    for b in B:
        if b["chapter"] != seen: seen = b["chapter"]; print(f"{int(b['t0']//60)}:{int(b['t0']%60):02} {seen}")


if __name__ == "__main__":
    a = sys.argv; opt = lambda k, d: int(a[a.index(k) + 1]) if k in a else d
    main(*a[1:5], jobs=opt("--jobs", 3), first=opt("--first", 0))
