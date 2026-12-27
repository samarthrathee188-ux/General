#!/usr/bin/env python3
"""Is every object in every shot designed, in words our tools can carry out?

    python studio/shotcheck.py scripts/<slug>/design.md
    python studio/shotcheck.py --words            # the dictionary: what each word does and whether we can do it

The sheet's form is in .claude/agents/visual-director.md. It checks that the thinking was done, not that it is beautiful.
"""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORDS = json.loads((HERE / "visual_words.json").read_text(encoding="utf-8"))
BY = {n.lower(): w for w in WORDS for n in [w["word"], *w["also"]]}
VAGUE = re.compile(r"\b(cinematic|stunning|epic|beautiful(?:ly)?|realistic(?:ally)?|photo-?real(?:istic)?|high[- ]quality|breathtaking|dramatic(?:ally)?|amazing|gorgeous|visually striking|immersive|awesome|professional[- ]looking|ultra[- ]?detailed|atmospheric|moody|dynamic)\b", re.I)
FIELDS = ["Job", "Eye", "Size", "Camera", "Sound", "Light", "Air", "Lens", "Still"]
COLS = ["object", "why", "made of", "used by", "light on it", "moves", "words"]
SIZES = ["macro", "close", "medium", "full", "wide", "vast"]


class SheetError(Exception):
    pass


def parse(text: str) -> list[dict]:
    out = []
    for part in re.split(r"^## Shot ", text, flags=re.M)[1:]:
        head, body = part.split("\n", 1); body = re.split(r"^#{1,2} ", body, maxsplit=1, flags=re.M)[0]; bits = [b.strip() for b in head.split("|")]
        if len(bits) < 4:
            raise SheetError(f"a shot starts '## Shot 3 | lines 57-59 | 4.6 s | London street, night', not '{head}'")
        sec = re.search(r"([\d.]+)\s*s\b", bits[2])
        s = {"n": bits[0], "lines": bits[1], "seconds": float(sec[1]) if sec else 0.0, "place": bits[3].split(",")[0].lower(), "f": {}, "objects": []}
        for m in re.finditer(r"^([A-Z][a-z]+):\s*(.+)$", body, re.M):
            s["f"][m[1]] = m[2].strip()
        rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in body.splitlines() if l.strip().startswith("|")]
        for r in rows[1:]:
            if not re.fullmatch(r"[\s:-]*", "".join(r)):
                s["objects"].append(dict(zip(COLS, r + [""] * (len(COLS) - len(r)))))
        out.append(s)
    if not out:
        raise SheetError("no shots: each starts with '## Shot'")
    return out


def check(text: str) -> list[str]:
    shots, bad = parse(text), []
    for s in shots:
        say = lambda m: bad.append(f"shot {s['n']}: {m}")
        for k in FIELDS:
            if not s["f"].get(k):
                say(f"no '{k}:' line")
        if s["f"].get("Size", "").split(",")[0].split()[:1] and s["f"]["Size"].split(",")[0].split()[0].lower() not in SIZES:
            say(f"Size is one of {', '.join(SIZES)}")
        if not re.search(r"\d", s["f"].get("Camera", "")):
            say("Camera needs numbers: lens or fov, height, how far it moves")
        if len(s["objects"]) < 2:
            say("fewer than two objects: what else is in this world?")
        heroes = [o for o in s["objects"] if re.search(r"\bhero\b", o["why"], re.I)]
        if len(heroes) != 1:
            say(f"{len(heroes)} heroes; mark exactly one object 'HERO' in the why column")
        for o in s["objects"]:
            name = o["object"]
            if not re.search(r"\d", re.sub(r"#[0-9A-Fa-f]{6}\b", "", o["made of"])):
                say(f"{name}: 'made of' needs a value besides the colour (roughness, metalness, a size)")
            if len(o["used by"].split()) < 2:
                say(f"{name}: who used it, or what has weather done to it?")
            if len(o["light on it"].split()) < 3:
                say(f"{name}: which light, from which side?")
            if not re.search(r"\d", o["moves"]) and not re.search(r"\bstill\b.*\b(because|so)\b", o["moves"], re.I):
                say(f"{name}: how it moves, with seconds; or 'still, because ...'")
            words = [x.strip().lower() for x in re.split(r"[,;+]", o["words"]) if x.strip()]
            if not words:
                say(f"{name}: no words from studio/visual_words.json")
            for x in words:
                e = BY.get(x)
                if e is None:
                    say(f"{name}: '{x}' is not in the dictionary")
                elif e["state"] == "prompt":
                    say(f"{name}: '{x}' {e['how'] if 'does nothing' in e['how'] else 'is for picture generators'}; name the reflection, shadow or surface you want")
                elif e["state"] == "build" and not re.search(r"\bbuild\b", " ".join(o.values()), re.I):
                    say(f"{name}: '{x}' has to be written for this set; say 'build: ...' and how")
        for m in VAGUE.finditer(" ".join([*s["f"].values(), *(v for o in s["objects"] for v in o.values())])):
            say(f"'{m[0]}' tells a builder nothing; say what you would see")
        alive = sum(bool(re.search(r"\d", o["moves"])) for o in s["objects"])
        if alive < 2 and s["seconds"] > 1.5:
            say("fewer than two things move besides the camera")
        if s["seconds"] > 9 and "New" not in s["f"]:
            say("over nine seconds: add a 'New:' line with what arrives and when")
    for a, b in zip(shots, shots[1:]):
        i, j = (SIZES.index(w) if (w := x["f"].get("Size", "").split(",")[0].split(" ")[0].lower()) in SIZES else None for x in (a, b))
        if i is not None and i == j and a["place"] == b["place"]:
            bad.append(f"shots {a['n']} and {b['n']}: the same size in the same place; the cut will jump")
    return bad


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sheet", nargs="?"); ap.add_argument("--words", action="store_true"); a = ap.parse_args(argv)
    if a.words:
        for w in WORDS:
            print(f"{w['state']:<8}{w['group']:<22}{w['word']}: {w['shows']}. Use on {w['use']}. How: {w['how']}")
        return 0
    try:
        t = Path(a.sheet).read_text(encoding="utf-8"); bad = check(t); n = parse(t)
    except (SheetError, OSError, TypeError) as e:
        print(f"shotcheck: {e}", file=sys.stderr); return 2
    print(f"{len(n)} shots, {sum(len(s['objects']) for s in n)} objects, {sum(s['seconds'] for s in n):.1f} s")
    for b in bad:
        print("  -", b)
    print("every object is designed" if not bad else f"{len(bad)} to fix"); return int(bool(bad))


if __name__ == "__main__":
    raise SystemExit(main())
