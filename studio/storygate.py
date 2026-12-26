#!/usr/bin/env python3
"""The gatekeeper of the script room: what is finished, what is missing, who works next.

    python studio/storygate.py <slug>                 # every step up to the first that is not good enough
    python studio/storygate.py <slug> --step plan     # one step
    python studio/storygate.py --topic                # the newest topic sheet
    python studio/storygate.py <slug> --sha           # the short name of the script as it stands
    python studio/storygate.py <slug> --freeze        # keep this draft, so that a later touch-up can be measured against it

A step passes only when its file holds what the next step needs AND its "Rules used" table shows, for each skill it had
to load, where in the work that skill changed something. A verdict counts only for the exact script it was given on.
It checks that the work was done, not that it is good. That is the judge's job.
"""
from __future__ import annotations
import argparse, difflib, hashlib, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "studio"))
import scriptcheck as C  # noqa: E402

# step -> who does it, the file it hands over, the skills it must load
STEPS = {
    "topic": ("topic-scout", "research/topics/<date>.md", ["contagious", "yt-package"]),
    "facts": ("story-researcher", "facts.md", ["made-to-stick"]),
    "plan": ("story-architect", "plan.md", ["creating-story-foundations", "storytelling", "developmental-editor"]),
    "script": ("script-writer", "writer-notes.md", ["viral-hooks", "spoken-script", "copy-editing", "line-editor", "ai-slop-detector"]),
    "factcheck": ("fact-checker", "factcheck.md", []),
    "viewers": ("cold-viewer, three at once", "viewers/<lens>.md", ["beta-reader-panel"]),
    "judge": ("script-judge", "review.md", ["developmental-editor", "revising-stories"]),
    "prompt": ("prompt-director", "production-prompt.md", ["director"]),
}
RULES_NEEDED = 3                 # rules of docs/rulebook.md each step must show at work
LENSES = ("thumb", "ears", "doubter")
TOUCH_UP = 14                    # spoken lines that may change after the viewers read it before they must read it again
WHERE = re.compile(r"\d|[\"“]|\b[A-Z]+\d")      # a time, a line, an id or the words themselves
HYPE = re.compile(r"\b(?:will|going to|guaranteed to) (?:go viral|blow up|be a hit)\b", re.I)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:12]


def table_after(text: str, heading: str) -> list[list[str]]:
    """The rows of the first table under a heading that contains these words."""
    m = re.search(rf"^#+[^\n]*{heading}[^\n]*$", text, re.I | re.M)
    if not m:
        return []
    part = re.split(r"^#{1,3} ", text[m.end():], maxsplit=1, flags=re.M)[0]
    rows = [[c.strip() for c in re.split(r"(?<!\\)\|", l.strip().strip("|"))] for l in part.splitlines() if l.strip().startswith("|")]
    return [r for r in rows[1:] if not re.fullmatch(r"[\s:|-]*", "".join(r))]


def receipts(text: str, step: str) -> list[str]:
    """What is wrong with the Rules used table."""
    rows, bad, seen = table_after(text, "Rules used"), [], set()
    if not rows:
        return ["no '## Rules used' table: | skill or rule | where | what it changed |"]
    for r in rows:
        r += [""] * (3 - len(r)); what = r[2].lower()
        if len(what.split()) < 6 or what in seen:
            bad.append(f"'{r[0]}': say what it changed, in a sentence of its own")
        if not WHERE.search(r[1]):
            bad.append(f"'{r[0]}': say where: a time, a line, an id, or the words")
        seen.add(what)
    names = " ".join(r[0].lower() for r in rows)
    bad += [f"skill not used: {s} (.claude/skills/{s}/SKILL.md)" for s in STEPS[step][2] if s not in names]
    n = len(set(re.findall(r"rule(?:book)?\s*(\d+)", names)))
    if n < RULES_NEEDED:
        bad.append(f"only {n} rules of docs/rulebook.md shown at work; {RULES_NEEDED} are needed, one row each, named 'rule 12'")
    return bad


def missing(text: str, heads: list[str]) -> list[str]:
    return [f"no section '{h}'" for h in heads if not re.search(rf"^(?:#+|[-*]|\d+\.)?\s*\**[^\n]*{h}", text, re.I | re.M)]


def ids_in(text: str) -> set[str]:
    return set(re.findall(r"\b[A-Z]{1,2}\d+(?:\.\d+)?\b", text))


def topic(path: Path | None = None) -> list[str]:
    files = sorted((ROOT / "research/topics").glob("*.md"))
    p = path or (files[-1] if files else None)
    if p is None:
        return ["no topic sheet in research/topics"]
    t = p.read_text(encoding="utf-8"); bad = missing(t, ["What is winning", "The table", "pick", "Also considered"])
    if len(re.findall(r"^### ", t, re.M)) < 5:
        bad.append("fewer than five stories, each under its own ### heading")
    if len(re.findall(r"https?://", t)) < 12:
        bad.append("fewer than a dozen links: films and facts must be checkable")
    if HYPE.search(t):
        bad.append(f"it promises success: '{HYPE.search(t)[0]}'")
    return bad + receipts(t, "topic")


def facts(d: Path) -> list[str]:
    t = (d / "facts.md").read_text(encoding="utf-8"); got = C.source_ids(d)
    if got is None:
        return ["no sources.md"]
    ids, lead, _ = got; rows = table_after(t, "bank")
    bad = missing(t, ["big idea", "takes away", "bank", "follow", "Do not say"])
    if len(rows) < 30:
        bad.append(f"{len(rows)} facts in the bank; 30 are needed")
    unknown = sorted(i for r in rows for i in ids_in(r[0]) - ids)
    if unknown:
        bad.append("ids that are not in sources.md: " + ", ".join(unknown[:8]))
    solid = [r for r in rows if ids_in(r[0]) and not ids_in(r[0]) & lead]
    if len(solid) < 20:
        bad.append(f"only {len(solid)} facts rest on pages somebody opened; 20 are needed")
    return bad + receipts(t, "facts")


def plan(d: Path) -> list[str]:
    t = (d / "plan.md").read_text(encoding="utf-8"); ids, lead, _ = C.source_ids(d) or (set(), set(), set())
    bad = missing(t, ["Promise", "Shape", "first 40 seconds", "Turns", "Questions", "Facts spent", "facts against us", "voice map", "Last minute", "weakest minute"])
    turns = table_after(t, "Turns")
    if len(turns) < 6:
        bad.append(f"{len(turns)} turns in the table; a film of 12 minutes needs at least 6")
    if sum("BIG" in " ".join(r) for r in turns) != 1:
        bad.append("exactly one turn must be marked BIG")
    used = set().union(*[ids_in(r[-1]) for r in turns]) if turns else set()
    bad += [f"turns rest on ids that are {w}: {', '.join(sorted(x)[:8])}" for w, x in (("not in sources.md", used - ids), ("only LEADs", used & lead)) if x]
    return bad + receipts(t, "plan")


def script(d: Path) -> list[str]:
    p = d / "script.md"
    if not p.is_file():
        return ["no script.md"]
    bad = [f"scriptcheck: {x['check']}: {(x['lines'] or [x['said']])[0]}" for x in C.check(p) if x["result"] == "FAIL"]
    n = d / "writer-notes.md"
    if not n.is_file():
        return bad + ["no writer-notes.md: the openings you tried, the passes you made, the rules you used"]
    t = n.read_text(encoding="utf-8")
    if len(table_after(t, "Openings")) < 3:
        bad.append("fewer than three openings tried, in a table under '## Openings'")
    if len(table_after(t, "Passes")) < 5:
        bad.append("five passes are needed under '## Passes', one job each, with a line before and after")
    return bad + receipts(t, "script")


def for_this_script(t: str, d: Path) -> list[str]:
    now = sha(d / "script.md")
    return [] if now in t else [f"it was written for another version of the script; this one is {now}"]


def factcheck(d: Path) -> list[str]:
    t = (d / "factcheck.md").read_text(encoding="utf-8"); bad = for_this_script(t, d)
    m = re.search(r"^Open:\s*(\d+)", t, re.M)
    if not m or int(m[1]):
        bad.append(f"{m[1]} lines are still wrong, over or thin" if m else "no line 'Open: 0'")
    if len(table_after(t, "Lines")) < 10:
        bad.append("fewer than ten lines compared with their source under '## Lines'")
    return bad + missing(t, ["Against us"])


def since(d: Path, t: str) -> int | None:
    """How many spoken lines have changed since the draft this text was written about. None if we did not keep that draft."""
    now = [l["text"] for l in C.parse((d / "script.md").read_text(encoding="utf-8"))["lines"]]
    for p in (d / "drafts").glob("*.md"):
        if p.stem in t:
            old = [l["text"] for l in C.parse(p.read_text(encoding="utf-8"))["lines"]]
            return sum(max(i2 - i1, j2 - j1) for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old, now, autojunk=False).get_opcodes() if tag != "equal")
    return None


def viewers(d: Path) -> list[str]:
    files = {p.stem: p.read_text(encoding="utf-8") for p in (d / "viewers").glob("*.md")} if (d / "viewers").is_dir() else {}
    bad = [f"no viewer has read it as '{l}'" for l in LENSES if l not in files]
    for l, t in files.items():
        if for_this_script(t, d):
            n = since(d, t)
            if n is None or n > TOUCH_UP:
                bad.append(f"{l}: read another version" + (f", and {n} lines have changed since" if n else "") + ". Ask for a new cold read")
        if len(table_after(t, "Log")) < 5:
            bad.append(f"{l}: no minute-by-minute table under '## Log'")
        if not re.search(r"^Left(?: at)?:", t, re.M):
            bad.append(f"{l}: no line 'Left at: ...' or 'Left: never'")
    return bad


def judge(d: Path) -> list[str]:
    t = (d / "review.md").read_text(encoding="utf-8"); bad = for_this_script(t, d) + missing(t, ["Verdict", "most people leave", "Must fix", "Keep"])
    v = re.search(r"Verdict[^A-Za-z]*\**\s*(SHIP|TOUCH-UP|FIX)", t)
    if not v or v[1] != "SHIP":
        bad.append(f"the judge says {v[1]}" if v else "no verdict: SHIP, TOUCH-UP or FIX")
    return bad + receipts(t, "judge")


def prompt(d: Path) -> list[str]:
    t = (d / "production-prompt.md").read_text(encoding="utf-8")
    bad = for_this_script(t, d) + missing(t, ["Title and thumbnail", "World", "People", "Shots", "Sound", "Attention map", "Build list", "Checks"])
    return bad + receipts(t, "prompt")


def run(step: str, d: Path) -> list[str]:
    if step == "topic":
        return topic()
    file = {"facts": "facts.md", "plan": "plan.md", "script": "script.md", "factcheck": "factcheck.md", "viewers": "script.md", "judge": "review.md", "prompt": "production-prompt.md"}[step]
    if not (d / file).is_file():
        return [f"not started: {file} does not exist"]
    try:
        return globals()[step](d)
    except C.CheckError as e:
        return [f"scriptcheck cannot read the script: {e}"]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug", nargs="?"); ap.add_argument("--step", choices=list(STEPS)); ap.add_argument("--topic", action="store_true"); ap.add_argument("--sha", action="store_true"); ap.add_argument("--freeze", action="store_true")
    a = ap.parse_args(argv)
    if not a.slug and not a.topic:
        ap.error("give a slug, or --topic")
    d = ROOT / "scripts" / (a.slug or "")
    if a.freeze:
        (d / "drafts").mkdir(exist_ok=True); shutil.copy(d / "script.md", d / "drafts" / f"{sha(d / 'script.md')}.md")
    if a.sha or a.freeze:
        print(sha(d / "script.md")); return 0
    for step in ["topic"] if a.topic else [a.step] if a.step else [s for s in STEPS if s != "topic"]:
        bad = run(step, d); who, file, skills = STEPS[step]
        print(f"{'ok  ' if not bad else 'STOP'} {step:<8} {who} -> {file}")
        for b in bad[:14]:
            print(f"       - {b}")
        if bad:
            print(f"\nNEXT: {who}." + (f" It must load: {', '.join(skills)}, and docs/rulebook.md" if skills else ""))
            return 1
    print("\neverything asked for is in place"); return 0


if __name__ == "__main__":
    raise SystemExit(main())
