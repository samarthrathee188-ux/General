"""snaps.py <timing.json> <probe.json> ...   Lists one-frame jumps and pop-ins found by `render.js <data> <probe.json> --probe`.

Smoke, dust and embers are sprites that recycle, so they are left out, and so are things that pop on cue
(coins, map pins, stamps). What remains is worth a look at the frame before and the frame after."""
import collections, json, sys


ON_CUE = {"paper", "money", "map", "warn", "chain", "tally", "mix", "quote", "price"}  # sets where things arrive on a word


def pops(marks):
    seen = collections.OrderedDict()
    for kind, t, d, beat, set_, cam, name in marks:
        if kind in ("appears", "vanishes") and set_ not in ON_CUE:
            q = (round(t, 3), beat, set_, cam, kind)
            seen[q] = seen.get(q, 0) + 1
    return [(*k, n) for k, n in seen.items()]


def snaps(marks, size=.012):
    seen = collections.OrderedDict()
    for kind, t, d, beat, set_, cam, name in marks:
        if kind != "snap" or name == "Sprite" or d < size:
            continue
        q = seen.setdefault((round(t, 3), beat, set_, cam), [0, 0.0])
        q[0] += 1; q[1] = max(q[1], d)
    return [(*k, n, round(d, 3)) for k, (n, d) in seen.items()]


if __name__ == "__main__":
    J = json.load(open(sys.argv[1]))
    marks = [m for p in sys.argv[2:] for m in json.load(open(p))]
    for t, beat, set_, cam, kind, n in pops(marks):
        print(f"{t:8.2f}s  beat {beat:3} {set_}/{cam}: {n} parts {kind[:-1]} in frame")
    rows = snaps(marks)
    for t, beat, set_, cam, n, d in rows:
        print(f"{t:8.2f}s  beat {beat:3} {set_}/{cam}: {n} parts moved {d:.0%} of the half-width in one frame")
    print(len(rows), "to look at in", len(J["beats"]), "beats")
