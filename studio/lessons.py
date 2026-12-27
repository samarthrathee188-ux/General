#!/usr/bin/env python3
"""What Varnish has learned, and how sure we are of it. Every agent reads its own lines before it starts.

    python studio/lessons.py for sound                         # what this step must know
    python studio/lessons.py add --for sound,build --says "..." --because "..." --proof measured --film 04-mariana-trench
    python studio/lessons.py again 8 --film 06-next --held yes --because "..."     # it came up again: did it hold?
    python studio/lessons.py about 04-mariana-trench           # every lesson this film gave or tested
    python studio/lessons.py sure 45 100                       # 45 of 100 viewers did something: how far off can that be? Never for an average
    python studio/lessons.py check

One film proves nothing, so a new lesson is a TEST. It becomes a RULE when two different films agree and none disagrees, or when
the owner says so. It is DROPPED when it failed at least twice and more often than it held. Nobody promotes a lesson by hand.
A guess that a film later measured is raised with 'again ... --proof measured' (or viewers); until then it stays a TEST. The film a
guess came from does not count as having proved it. The file is public: directions and reasons go in it, never the channel's private figures.
"""
from __future__ import annotations
import argparse, datetime, json, re, sys
from pathlib import Path

FILE = Path(__file__).resolve().parent.parent / "research" / "lessons.json"
STEPS = ["topic", "facts", "leads", "plan", "script", "factcheck", "viewers", "judge", "prompt", "design", "sound", "stills", "build", "screening", "package", "release", "after"]
PROOF = {"owner": "the owner said it", "measured": "we measured it", "viewers": "real viewers did it (100 or more)", "panel": "pretend viewers said it", "guess": "a guess worth testing"}
MOST = 12                                             # more than this for one step and nobody reads them
PRIVATE = re.compile(r"(?<!than )(?<!under )(?<!over )(?<!least )\b(?:\d[\d,.:]*\s*(?:%|per ?cent)?\s*(?:of (?:our|the|them) )?(?:views?|viewers?|people|subscribers?|watch (?:hours?|time)|hours? of watch|minutes? of watch|impressions?|clicks?|click-through|CTR|retention|of the film|on average|still watching)\b|(?:watched|stayed) (?:for )?\d)", re.I)


def load(path: Path = None) -> list[dict]:
    p = path or FILE
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else []


def save(rows: list[dict], path: Path = None) -> None:
    (path or FILE).write_text("[\n" + ",\n".join(" " + json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n", encoding="utf-8")


def state(r: dict) -> str:
    yes = {s["film"] for s in r["seen"] if s["held"]}; no = [s for s in r["seen"] if not s["held"]]
    if len(no) >= 2 and len(no) > len(yes):
        return "DROPPED"
    if r["proof"] == "owner":
        return "RULE"
    return "RULE" if len(yes) >= 2 and not no and r["proof"] != "guess" else "TEST"


def for_step(step: str, rows: list[dict] = None) -> list[dict]:
    r = [x for x in (load() if rows is None else rows) if step in x["for"] and state(x) != "DROPPED"]
    return sorted(r, key=lambda x: (state(x) != "RULE", -x["id"]))[:MOST]


def add(rows, steps, says, because, proof, film, today=None, viewers=0) -> dict:
    if proof == "viewers" and viewers < 100:
        raise SystemExit("not added: proof 'viewers' needs --viewers with the real number, 100 or more (it is not stored); with fewer it is a guess")
    r = {"id": max([x["id"] for x in rows], default=0) + 1, "for": steps, "says": says.strip(), "because": because.strip(), "proof": proof,
         "from": film, "seen": [] if proof == "guess" else [{"film": film, "held": True, "date": today or datetime.date.today().isoformat()}]}
    bad = wrong(r, [x["says"].lower() for x in rows])
    if bad:
        raise SystemExit("not added: " + "; ".join(bad))
    rows.append(r); return r


def again(rows, n, film, held, because, today=None, proof=None, viewers=0) -> dict:
    r = next((x for x in rows if x["id"] == n), None)
    if r is None:
        raise SystemExit(f"no lesson {n}")
    if PRIVATE.search(because):
        raise SystemExit("not added: a private figure in a public file; say which way it went, not the number")
    if proof:
        if r["proof"] != "guess" or proof not in ("measured", "viewers"):
            raise SystemExit("only a guess can be raised, to 'measured' or 'viewers'")
        if proof == "viewers" and viewers < 100:
            raise SystemExit("proof 'viewers' needs --viewers with the real number, 100 or more (it is not stored)")
        r["proof"] = proof
    r["seen"] = [s for s in r["seen"] if s["film"] != film] + [{"film": film, "held": held, "date": today or datetime.date.today().isoformat(), "because": because}]
    return r


def wrong(r: dict, others: list[str] = ()) -> list[str]:
    bad = [f"unknown step '{s}'" for s in r["for"] if s not in STEPS] + ([] if r["for"] else ["for which step?"])
    if r["proof"] not in PROOF: bad.append(f"proof is one of {', '.join(PROOF)}")
    if not 5 <= len(r["says"].split()) <= 45: bad.append("say it in 5 to 45 words: what to do, so that somebody can do it")
    if len(r["because"].split()) < 5: bad.append("because what? What happened, where")
    if PRIVATE.search(r["says"] + " " + r["because"]): bad.append("a private figure in a public file; say which way it went, not the number")
    if r["says"].lower() in others: bad.append("we have that one: use 'again'")
    return bad


def sure(share: float, n: int) -> tuple[float, float]:
    """The range a share can really lie in, 95 times out of 100 (Wilson)."""
    p, z = share / 100, 1.96; d = 1 + z * z / n; m = (p + z * z / (2 * n)) / d; w = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** .5) / d
    return 100 * max(0, m - w), 100 * min(1, m + w)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sub = ap.add_subparsers(dest="do", required=True)
    f = sub.add_parser("for"); f.add_argument("step", choices=STEPS)
    a = sub.add_parser("add"); a.add_argument("--for", dest="steps", required=True); a.add_argument("--says", required=True); a.add_argument("--because", required=True); a.add_argument("--proof", choices=list(PROOF), required=True); a.add_argument("--film", required=True); a.add_argument("--viewers", type=int, default=0)
    g = sub.add_parser("again"); g.add_argument("id", type=int); g.add_argument("--film", required=True); g.add_argument("--held", choices=["yes", "no"], required=True); g.add_argument("--because", required=True); g.add_argument("--proof", choices=["measured", "viewers"]); g.add_argument("--viewers", type=int, default=0)
    s = sub.add_parser("sure"); s.add_argument("share", type=float); s.add_argument("views", type=int); sub.add_parser("check"); f2 = sub.add_parser("about"); f2.add_argument("film")
    o = ap.parse_args(argv); rows = load()
    if o.do == "for":
        if not for_step(o.step, rows): print(f"no lesson for {o.step} yet")
        for r in for_step(o.step, rows):
            print(f"lesson {r['id']} [{state(r)}, {PROOF[r['proof']]}] {r['says']}\n    because: {r['because']}")
        return 0
    if o.do == "about":
        for r in rows:
            if o.film == r["from"] or any(x["film"] == o.film for x in r["seen"]): print(f"lesson {r['id']} [{state(r)}] {r['says']}")
        return 0
    if o.do == "sure":
        lo, hi = sure(o.share, o.views); print(f"{o.share:g}% of {o.views}: really somewhere from {lo:.0f}% to {hi:.0f}%." + (" Too few viewers to learn anything from." if hi - lo > 20 else "")); return 0
    if o.do == "check":
        bad = [f"lesson {r['id']}: {b}" for r in rows for b in wrong(r)]
        bad += [f"{st}: more than {MOST} lessons; join some" for st in STEPS if sum(st in r["for"] and state(r) != "DROPPED" for r in rows) > MOST]
        print("\n".join(bad) or f"ok   {len(rows)} lessons: " + ", ".join(f"{sum(state(r) == k for r in rows)} {k}" for k in ("RULE", "TEST", "DROPPED"))); return bool(bad)
    r = add(rows, [x.strip() for x in o.steps.split(",")], o.says, o.because, o.proof, o.film, viewers=o.viewers) if o.do == "add" else again(rows, o.id, o.film, o.held == "yes", o.because, proof=o.proof, viewers=o.viewers)
    save(rows); print(f"lesson {r['id']} is now a {state(r)}"); return 0


if __name__ == "__main__":
    sys.exit(main())
