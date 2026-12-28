"""shots.py <voice dir> <out dir> [shot ...]   Turns the table SHOTS into the timing.json that film.js plays.

The voice gives lines; the design gives shots that begin and end in the middle of a line. So a line is cut where a shot changes:
each piece keeps the captions and their times, and film.js sees one beat a shot. Times are seconds of the film, always.
It also copies hits.json, the one list of contacts for picture and sound, to sets/hits.js: every movement that makes a sound takes its time from there.
Give shot names to get only those (a proof, a repair): everything before the first of them is one empty beat."""
import json, sys
from pathlib import Path

# name: set, camera, from, to. Grows with the film; the design's shot numbers
SHOTS = {
    "2": ("coin", "palm", 5.40, 8.50),
    "4": ("fair", "pile", 14.85, 17.33),
    "5": ("fair", "giza", 17.33, 21.5576),
    "6": ("slab", "gap", 21.5576, 40.6366),
    "132": ("talk", "friends", 816.9, 822.0),
    "133x": ("talk", "brow", 822.0, 827.23),   # a proof: the design shows 133 from further away
    "150": ("far", "far", 952.59, 957.9),
}


def cut(lines, t0, t1, cam):
    out = []
    for l in lines:
        a, b = max(l["t0"], t0), min(l["t1"], t1)
        if b - a > 1e-6:
            out.append({**l, "t0": a, "t1": b, "cam": cam})
    if not out:
        return [dict(text="", t0=t0, t1=t1, a=t0, b=t1, caps=[], cam=cam)]
    if out[0]["t0"] > t0 + 1e-6 or out[-1]["t1"] < t1 - 1e-6:
        raise SystemExit(f"the voice has a hole inside {t0} to {t1}")
    return out


def build(voice, names):
    j = json.loads(Path(voice, "timing.json").read_text())
    lines = [l for b in j["beats"] for l in b["lines"]]
    beats, t = [], 0.0
    for n in sorted(names, key=lambda n: SHOTS[n][2]):
        s, cam, a, b = SHOTS[n]
        if a > t + 1e-6:
            beats.append({"set": "none", "chapter": "x", "in": "0", "t0": t, "t1": a, "lines": [dict(text="", t0=t, t1=a, a=t, b=a, caps=[], cam="x")]})
        beats.append({"set": s, "shot": n, "chapter": "x", "in": "0", "t0": a, "t1": b, "lines": cut(lines, a, b, cam)})
        t = b
    # one empty second after the last shot, or film.js fades the end of a proof to black
    beats.append({"set": "none", "chapter": "x", "in": "0", "t0": t, "t1": t + 1, "lines": [dict(text="", t0=t, t1=t + 1, a=t, b=t, caps=[], cam="x")]})
    return {"dur": t + 1, "beats": beats}


if __name__ == "__main__":
    voice, out, *names = sys.argv[1:]
    Path(out).mkdir(parents=True, exist_ok=True)
    j = build(voice, names or list(SHOTS))
    Path(out, "timing.json").write_text(json.dumps(j))
    here = Path(__file__).resolve().parent
    if (here / "hits.json").is_file():
        (here / "sets" / "hits.js").write_text("// copied from film/hits.json by film/shots.py. HIT[name] is a second of the film, RUN[name] a list of them\n" + "".join(
            f"export const {n}={json.dumps(json.loads((here / 'hits.json').read_text())[k], separators=(',', ':'))};\n" for n, k in (("HIT", "contacts"), ("RUN", "runs"))))
    print(len(j["beats"]), "beats to", round(j["dur"], 2))
