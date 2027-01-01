"""shots.py <voice dir> <out dir> [shot ...]   Turns the table SHOTS into the timing.json that film.js plays.

The voice gives lines; the design gives shots that begin and end in the middle of a line. So a line is cut where a shot changes:
each piece keeps the captions and their times, and film.js sees one beat a shot. Times are seconds of the film, always.
It also copies hits.json, the one list of contacts for picture and sound, to sets/hits.js: every movement that makes a sound takes its time from there.
Give shot names to get only those (a proof, a repair): everything before the first of them is one empty beat.

The rows of the film stand in rows_*.py, one file for each builder, so that two can work at once: a dictionary ROWS, shot -> (set, camera, from, to).
camera may be a list [(camera, from), ...] where a shot has cuts in it. The words on the screen are one list for the whole film, titles.py."""
import importlib.util, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent

# what was drawn as a proof. A row in rows_*.py with the same shot number wins
SHOTS = {
    "2": ("coin", "palm", 5.40, 8.50),
    "4": ("fair", "pile", 14.85, 17.33),
    "5": ("fair", "giza", 17.33, 21.5576),
    "6": ("slab", "gap", 21.5576, 40.6366),
    "132": ("talk", "friends", 816.9, 822.0),
    "150": ("far", "far", 952.59, 957.9),
}


def load(name):
    spec = importlib.util.spec_from_file_location(Path(name).stem, name); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


_who = {}
for f in sorted(HERE.glob("rows_*.py")):
    for k, v in getattr(load(f), "ROWS", {}).items():
        if k in _who:
            raise SystemExit(f"shot {k} stands in {_who[k]} and in {f.name}")
        _who[k] = f.name; SHOTS[k] = v


def cut(lines, t0, t1, cam):
    cams = [(cam, t0)] if isinstance(cam, str) else [(c, max(a, t0)) for c, a in cam]
    out = []
    for i, (c, a0) in enumerate(cams):
        a1 = cams[i + 1][1] if i + 1 < len(cams) else t1
        for l in lines:
            a, b = max(l["t0"], a0), min(l["t1"], a1)
            if b - a > 1e-6:
                out.append({**l, "t0": a, "t1": b, "cam": c})
    if not out:
        return [dict(text="", t0=t0, t1=t1, a=t0, b=t1, caps=[], cam=cams[0][0])]
    if out[0]["t0"] > t0 + 1e-6 or out[-1]["t1"] < t1 - 1e-6:
        raise SystemExit(f"the voice has a hole inside {t0} to {t1}")
    return out


def build(voice, names):
    j = json.loads(Path(voice, "timing.json").read_text())
    lines = [l for b in j["beats"] for l in b["lines"]]
    beats, t = [], 0.0
    for n in sorted(names, key=lambda n: SHOTS[n][2]):
        s, cam, a, b = SHOTS[n]
        if beats and t < a < t + .05 and beats[-1]["set"] != "none":
            beats[-1]["t1"] = beats[-1]["lines"][-1]["t1"] = t = a   # a sliver between two rows is no black frame: the shot before it stays
        if a > t + 1e-6:
            beats.append({"set": "none", "chapter": "x", "in": "0", "t0": t, "t1": a, "lines": [dict(text="", t0=t, t1=a, a=t, b=a, caps=[], cam="x")]})
        beats.append({"set": s, "shot": n, "chapter": "x", "in": "0", "t0": a, "t1": b, "lines": cut(lines, a, b, cam)})
        t = b
    # one empty second after the last shot, or film.js fades the end of a proof to black
    beats.append({"set": "none", "chapter": "x", "in": "0", "t0": t, "t1": t + 1, "lines": [dict(text="", t0=t, t1=t + 1, a=t, b=t, caps=[], cam="x")]})
    T = load(HERE / "titles.py")
    return {"dur": t + 1, "beats": beats, "titles": T.TITLES, "account": T.ACCOUNT, "clean": T.CLEAN, "nocap": T.NOCAP}


if __name__ == "__main__":
    voice, out, *names = sys.argv[1:]
    Path(out).mkdir(parents=True, exist_ok=True)
    j = build(voice, names or list(SHOTS))
    Path(out, "timing.json").write_text(json.dumps(j))
    if (HERE / "hits.json").is_file():
        (HERE / "sets" / "hits.js").write_text("// copied from film/hits.json by film/shots.py. HIT[name] is a second of the film, RUN[name] a list of them\n" + "".join(
            f"export const {n}={json.dumps(json.loads((HERE / 'hits.json').read_text())[k], separators=(',', ':'))};\n" for n, k in (("HIT", "contacts"), ("RUN", "runs"))))
    print(len(j["beats"]), "beats to", round(j["dur"], 2))
