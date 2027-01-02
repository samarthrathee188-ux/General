#!/usr/bin/env python3
"""Does this script turn, hold together, sound like a person, and belong to us?

    python studio/scriptcheck.py scripts/<slug>/script.md            # a report, exit 1 if anything FAILS
    python studio/scriptcheck.py <file> --json                       # the same, for an agent to read
    python studio/scriptcheck.py <file> --read                       # the film as a viewer meets it: no marks, no ids
    python studio/scriptcheck.py --bands                             # what the hits measure

It reads script.md (the format in .claude/skills/varnish-script/format.md) and the older film/*.film.txt.
Limits come from the hit films in research/transcripts, not from taste. A figure in range proves nothing by
itself: it only stops a known fault from passing. The judge agent reads for the rest.
"""
from __future__ import annotations
import argparse, functools, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "studio"))
sys.path.insert(0, str(ROOT / "studio" / "scene3d" / "film"))
import scriptstats as S  # noqa: E402
import delivery as V  # noqa: E402

SPEAK = 17.6                    # Fenrir while speaking, letters a second (spaces counted): short words go by faster, so words a minute misleads
PACE = (800, 950)               # letters a minute over the whole film, silences left out: 150 to 178 words of ordinary length. The owner found slower dull
TURN = re.compile(r"\b(but|however|yet|except|instead|until|although|though|only then|suddenly|turns? out|unfortunately)\b", re.I)
LIST = re.compile(r"\b(and then|also|next(?! (?:morning|day|night|week|month|year|to)\b)|another|in addition|then)\b", re.I)
SHORT, LONG = (.10, .30), (.20, .50)     # share of sentences of 6 words or fewer, of 15 or more; fern's six films, widened a little
MAX_GAP = 120                   # seconds without a turn of fortune
BIG_TURN_FROM = .50             # models put the big setback too early (EMNLP 2024)
COPY, REPEAT = 8, 7             # words in a row shared with another channel, with our own films
QUOTED = re.compile(r"[\"“][^\"”]+[\"”]")
SENTENCE = re.compile(r"(?<=[.!?])\s+|(?<=[.!?][\"”])\s+")

TELLS = {                       # what readers name as machine writing; each is a pattern, not a word that people never use
    "not X, but Y": r"\b(?:it'?s|it is|this is|this was|it was|that'?s) not (?:just |only |about )?[^.?!]{2,60}[.,;:] (?:it'?s|it is|it was|but|this is)\b|\bwas(?:n't| not) (?:just|only|merely) [^.?!]{2,60}\b(?:it was|but)\b",
    "em dash": r"—",
    "trailer talk": r"\b(?:little did (?:he|she|they|anyone) know|what happened next|nothing would ever be the same|would never be the same|changed everything|chang(?:e|ed) the world forever|the rest is history|in a world where|buckle up|you won't believe|stay (?:tuned|with me)|but here'?s (?:the thing|where it gets)|let that sink in)\b",
    "borrowed grandeur": r"\b(?:testament to|tapestry|delve|realm|pivotal|crucial|intricate|unprecedented|shrouded in|chilling|haunting|relentless|a stark reminder|echoes? (?:of|through)|beacon|unravel(?:s|ed|ing)?|journey of|dance (?:of|between)|the very fabric)\b",
    "explains itself": r"\b(?:what (?:nobody|no one) tells you|what most people (?:miss|don't know)|this is where it gets|here'?s (?:where|why|the (?:twist|kicker|catch|best part|strange part|crazy part))|the (?:truth|reality) is|make no mistake|and that'?s when (?:it|everything)|the obvious question|you might be wondering|you may be asking|picture this|imagine a world|what if i told you|read that again|little by little)\b",
    "asks and answers itself": r"\b(?:the (?:result|reason|answer|problem|catch|twist|cost|price)|why|how|and then|the best part)\?\s+[A-Z]",
    "label instead of a fact": r"\b(?:surprisingly|remarkably|incredibly|astonishingly|interestingly|ironically|tragically|unbelievably|shockingly|mind-blowing|game.?changer|jaw-dropping|unimaginable|unthinkable)\b",
    "unnamed witness": r"\b(?:studies show|experts (?:say|agree|believe)|many believe|it is said that|legend has it|some say (?:that|he|she|it|they)|historians agree|according to (?:some|many|experts))\b",
    "wise last line": r"\b(?:and maybe,? just maybe|perhaps that is the real|the real (?:treasure|mystery|lesson|question) (?:is|was)|only time will tell|some (?:secrets|mysteries|stories) are|a story (?:of|about) (?:greed|hope|courage|human))\b",
    "hedge": r"\b(?:it could be argued|some might say|arguably|in many ways|needless to say|it'?s (?:worth|important) (?:noting|to note))\b",
}
ALLOWED = {"label instead of a fact": 2}        # even the hits say "incredibly" now and then
ADVICE = re.compile(r"\byou should (?:buy|sell|hold|invest)|\b(?:will|is going to) (?:rise|fall|crash|double|be worth)\b", re.I)


class CheckError(Exception):
    pass


def line_seconds(said: str, how: dict) -> float:
    """What the line costs on the clock, with its tone, its own rate, the waits inside it and the gap after it."""
    pace = V.TONES[how.get("tone", "plain")][0] * float(how.get("rate", 1)); gap = float(how.get("gap", .4))
    return len(V.plain(said)) / SPEAK / pace + sum(p for *_, p in V.segments(said)) + gap * (.6 if said.endswith(",") and gap <= .5 else 1)


def parse(raw: str) -> dict:
    """Lines of speech with their ids and start times, the turns, the open questions, the chapters."""
    out = {"title": "", "lines": [], "turns": [], "opens": {}, "closes": {}, "chapters": []}
    t, film = 0.0, bool(re.search(r"^@ \w", raw, re.M))
    for no, line in enumerate(raw.splitlines(), 1):
        x = line.strip()
        if not x or x.startswith("<!--"):
            continue
        if x.startswith("== ") or x.startswith("## "):
            out["chapters"].append((t, x[3:].strip())); continue
        if x.startswith("# "):
            out["title"] = out["title"] or x[2:].strip(); continue
        if x[0] in "@>#%|":
            continue
        if film and x.startswith("~"):
            m = re.match(r"~\s*([\d.]+)", x); t += float(m[1]) if m else 0; continue
        m = re.fullmatch(r"\[hold ([\d.]+)\]", x)
        if m:
            t += float(m[1]); continue
        m = re.fullmatch(r"\[turn ([+-])(!?)\s*\|\s*(.+?)\]", x)
        if m:
            out["turns"].append({"t": t, "dir": m[1], "big": bool(m[2]), "what": m[3], "no": no}); continue
        m = re.fullmatch(r"\[(open|close) (\w+)(?:\s*\|\s*(.+?))?\]", x)
        if m:
            out["opens" if m[1] == "open" else "closes"].setdefault(m[2], (t, m[3] or "", no)); continue
        if re.match(r"\[(?:turn|open|close|hold)\b", x):
            raise CheckError(f"line {no}: cannot read this mark: {x}")
        how = dict(a.split("=", 1) for a in re.findall(r"\b(?:tone|rate|end|gap)=[\w.]+", (re.match(r"\[([^\]]*)\]", x) or ["", ""])[1]))
        ids = [i for g in re.findall(r"\{([^}]*)\}", x) for i in re.split(r"[,\s]+", g) if i]
        said = re.sub(r"\s+", " ", re.sub(r"\{[^}]*\}|\[[^\]]*\]", " ", x)).strip()
        if said:
            try:
                V.segments(said); text = V.plain(said)
                if how.get("tone", "plain") not in V.TONES or how.get("end", "up") not in ("up", "down"):
                    raise V.DeliveryError(f"unknown voice mark {how}")
            except V.DeliveryError as e:
                raise CheckError(f"line {no}: {e}") from None
            out["lines"].append({"no": no, "t": t, "text": text, "ids": ids, "how": how, "said": said}); out["talk"] = out.get("talk", 0.0) + line_seconds(said, how); t += line_seconds(said, how)
    out["seconds"] = t
    if not out["lines"]:
        raise CheckError("no narration found")
    return out


def words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9']+", text.lower().replace("’", "'"))


def shingles(text: str, n: int) -> dict:
    w = words(text)
    return {tuple(w[i:i + n]): i for i in range(len(w) - n + 1)}


@functools.lru_cache(maxsize=1)
def corpus() -> tuple:
    return tuple(S.load_corpus())


@functools.lru_cache(maxsize=1)
def bands() -> dict:
    """10th, 50th and 90th of the hits for the two connecting-word counts."""
    rows = {"turning": [], "listing": []}
    for d in corpus():
        k = len(d["_text"].split()) / 1000
        rows["turning"].append(len(TURN.findall(d["_text"])) / k); rows["listing"].append(len(LIST.findall(d["_text"])) / k)
    pick = lambda v, q: sorted(v)[min(len(v) - 1, int(len(v) * q))]
    return {k: {"low": round(pick(v, .10), 1), "median": round(pick(v, .50), 1), "high": round(pick(v, .90), 1)} for k, v in rows.items()}


def grade(text: str) -> float:
    """Flesch-Kincaid. Rough, and good enough to see a line that needs a second hearing."""
    s = [x for x in SENTENCE.split(text) if x.split()]; w = words(text)
    syl = sum(max(1, len(re.findall(r"[aeiouy]+", re.sub(r"e$", "", x)))) for x in w)
    return .39 * len(w) / max(1, len(s)) + 11.8 * syl / max(1, len(w)) - 15.59


def source_ids(folder: Path) -> tuple[set, set, set] | None:
    """Every id, those nobody has opened (LEAD), and those where part of the row could not be read."""
    p = next((q for q in (folder / "sources.md", folder.parent / "sources.md") if q.is_file()), None)
    if p is None:
        return None
    ids, lead, part = set(), set(), set()
    for line in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*\**\s*([A-Z]+\d+(?:\.\d+)?)\s*\**\s*\|", line) or re.match(r"[-*#\s]*\**([A-Z]+\d+(?:\.\d+)?)\**[\s.:|]", line)
        if m:
            ids.add(m[1])
            if re.search(r"\bLEAD\b", line) and "Confirmed" not in line:
                lead.add(m[1])
            if "OCR-UNCERTAIN" in line:
                part.add(m[1])
    return ids, lead, part


def own_films(skip: Path) -> list[tuple[str, str]]:
    out = []
    for p in sorted((ROOT / "scripts").glob("*/film/*.film.txt")) + sorted((ROOT / "scripts").glob("*/script.md")):
        if p.resolve() == skip.resolve() or p.parts[-2 if p.name == "script.md" else -3] in skip.resolve().parts or "de-beers" in str(p):
            continue
        try:
            out.append((p.parts[-2 if p.name == "script.md" else -3], " ".join(l["text"] for l in parse(p.read_text(encoding="utf-8"))["lines"])))
        except CheckError:
            pass
    return out


FLAT = 75                       # seconds in one unchanged voice before it drones


def add_voice(add, L: list[dict], seconds: float, at) -> None:
    """A voice that never changes is dull, and one that performs every line is worse."""
    kind = [(l["how"].get("tone", "plain"), l["how"].get("rate"), l["how"].get("end"), "*" in l["said"], "|" in l["said"], float(l["how"].get("gap", .4)) >= .8) for l in L]
    flat, since = [], 0.0
    for l, k in zip(L, kind):
        if k != ("plain", None, None, False, False, False):
            if l["t"] - since > FLAT:
                flat.append(f"the voice never changes from {at(since)} to {at(l['t'])}")
            since = l["t"]
    if seconds - since > FLAT:
        flat.append(f"the voice never changes from {at(since)} to {at(seconds)}")
    heavy = sum(k[0] == "heavy" for k in kind); stress = sum(k[3] for k in kind) / len(kind); toned = sum(k[0] != "plain" for k in kind) / len(kind)
    crowded = [f"{l['no']}: more than two stressed words" for l in L if l["said"].count("*") > 4]
    over = ([f"{heavy} heavy lines; about one every two minutes is the most that still lands"] if heavy > max(2, seconds / 120) else []) + ([f"{stress:.0%} of lines have a stressed word; above 40% nothing stands out"] if stress > .4 else []) + ([f"{toned:.0%} of lines leave the plain voice; above 45% it becomes the plain voice"] if toned > .45 else [])
    add("voice", not (flat or crowded or over), f"{toned:.0%} of lines change tone, {stress:.0%} stress a word, {heavy} heavy", flat + crowded + over)


def wanted_length(path: Path) -> tuple[float, float, str]:
    """8 to 20 minutes, unless plan.md beside the script says in one line what the owner asked for: 'Length set by the owner: 30 to 36 minutes'."""
    p = path.parent / "plan.md"
    m = re.search(r"^Length set by the owner: (\d+) to (\d+) minutes", p.read_text(encoding="utf-8"), re.M) if p.is_file() else None
    return (float(m[1]), float(m[2]), f"the owner asked for {m[1]} to {m[2]}") if m else (8.0, 20.0, "12 to 17 is the aim")


def check(path: Path) -> list[dict]:
    raw = path.read_text(encoding="utf-8"); f = parse(raw); L = f["lines"]; text = " ".join(l["text"] for l in L); W = len(text.split()); k = W / 1000
    out, film = [], path.name.endswith(".film.txt")
    def add(name, ok, said, lines=()):
        out.append({"check": name, "result": "ok" if ok else "FAIL", "said": said, "lines": list(lines)[:12]})
    at = lambda s: f"{int(s) // 60}:{int(s) % 60:02d}"
    b = bands(); tw = len(TURN.findall(text)) / k; lw = len(LIST.findall(text)) / k

    lo, hi, why = wanted_length(path)
    add("length", lo <= f["seconds"] / 60 <= hi or W < 700, f"{W} words, about {f['seconds'] / 60:.1f} min ({why}; excerpts under 700 words are let through)")
    add("turning words", tw >= b["turning"]["low"], f"{tw:.1f} per 1,000; hits {b['turning']['low']} to {b['turning']['high']}, median {b['turning']['median']}. If low, the STORY does not turn: change what happens next, do not sprinkle 'but'")
    add("listing words", lw <= b["listing"]["high"], f"{lw:.1f} per 1,000; hits at most {b['listing']['high']}, median {b['listing']['median']}", [f"{l['no']}: {l['text']}" for l in L if LIST.search(l["text"])] if lw > b["listing"]["high"] else [])

    pace = sum(len(l["text"]) for l in L) / (f["talk"] / 60)
    add("pace", PACE[0] <= pace <= PACE[1], f"{pace:.0f} letters a minute with its pauses, [hold]s left out ({PACE[0]} to {PACE[1]}; our first two films run at about 900). Pay for a slow line with quicker ones around it")
    if not film:
        T = f["turns"]; marks = [0.0] + [x["t"] for x in T] + [f["seconds"]]
        gaps = [(a, c) for a, c in zip(marks, marks[1:]) if c - a > MAX_GAP]
        add("turns of fortune", bool(T) and not gaps, f"{len(T)} marked" + ("" if T else ": mark each with [turn + | ...] or [turn - | ...]"), [f"nothing turns from {at(a)} to {at(c)}" for a, c in gaps])
        same = [T[i]["no"] for i in range(2, len(T)) if T[i]["dir"] == T[i - 1]["dir"] == T[i - 2]["dir"]]
        add("up and down", not same and (not T or {x["dir"] for x in T} == {"+", "-"} or W < 700), "fortune must go both ways, and never three times running the same way", [f"line {n} is the third in a row" for n in same])
        big = [x for x in T if x["big"]]
        add("the big turn", W < 700 or (len(big) == 1 and big[0]["t"] >= BIG_TURN_FROM * f["seconds"]), f"exactly one, marked [turn -! | ...], in the second half; found {[at(x['t']) for x in big]} of {at(f['seconds'])}")
        O, C = f["opens"], f["closes"]
        never = [q for q in O if q not in C and O[q][1] and "unanswered" not in O[q][1].lower()]; ghost = [q for q in C if q not in O]
        add("questions kept", bool(O) and not (never or ghost) or W < 700 and not ghost, f"{len(O)} opened", [f"{q} is opened at {at(O[q][0])} and never answered (write 'unanswered' in it if that is the point)" for q in never] + [f"{q} is closed but was never opened" for q in ghost])
        pts = sorted({t for t, *_ in list(O.values()) + list(C.values())}); last = f["seconds"] - 60
        bare = [t for t in pts if t < last and not any(o[0] <= t and (q not in C or C[q][0] > t) for q, o in O.items())]
        add("always one open", not bare, "before the last minute there is always one question the viewer is waiting on", [f"nothing is open at {at(t)}" for t in bare])

        add_voice(add, L, f["seconds"], at)

    sents = [x for x in SENTENCE.split(text) if x.split()]; n = [len(x.split()) for x in sents]
    sh, lo = sum(x <= 6 for x in n) / len(n), sum(x >= 15 for x in n) / len(n)
    add("rhythm", SHORT[0] <= sh <= SHORT[1] and LONG[0] <= lo <= LONG[1], f"{sh:.0%} of sentences have 6 words or fewer ({SHORT[0]:.0%} to {SHORT[1]:.0%}), {lo:.0%} have 15 or more ({LONG[0]:.0%} to {LONG[1]:.0%})")
    add("easy to follow once", grade(text) <= 8 and not [x for x in n if x > 38], f"reading grade {grade(text):.1f} (8 at most)", [f"{c} words: {s[:110]}..." for s, c in zip(sents, n) if c > 38])
    runs = [sents[i] for i in range(2, len(sents)) if words(sents[i])[:1] == words(sents[i - 1])[:1] == words(sents[i - 2])[:1] != []]
    add("openings vary", not runs, "no three sentences in a row begin with the same word", [r[:100] for r in runs])

    hits = []
    for name, p in TELLS.items():
        found = [f"{l['no']}: {name}: {l['text'][:110]}" for l in L if re.search(p, QUOTED.sub(" ", l["text"]), re.I)]
        hits += found if len(found) > ALLOWED.get(name, 0) else []
    add("machine tells", not hits, "phrases people hear as AI", hits)

    ids = source_ids(path.parent)
    need = lambda l: bool(S.NUMBER_RE.search(re.sub(r"\b(?:one|two|three)\b", " ", l["text"], flags=re.I)) or QUOTED.search(l["text"]))
    if ids is None:
        add("sources", False, "no sources.md beside the script")
    else:
        bad = [f"{l['no']}: no source: {l['text'][:100]}" for l in L if need(l) and not l["ids"]]
        bad += [f"{l['no']}: {i} is {'only a LEAD' if i in ids[1] else 'not in sources.md'}" for l in L for i in l["ids"] if i in ids[1] or i not in ids[0]]
        half = [f"{l['no']}: part of {i} could not be read; say only the part that could" for l in L for i in l["ids"] if i in ids[2]]
        add("sources", not bad, "every number and quotation carries an id that exists and is confirmed", bad + half)
    adv = [f"{l['no']}: {l['text'][:100]}" for l in L if ADVICE.search(l["text"])]
    add("no advice, no forecast", not adv, "past and present only", adv)

    mine = shingles(QUOTED.sub(" | ", text), COPY); cop = []
    for d in corpus():
        w = words(d["_text"]); hay = {tuple(w[i:i + COPY]) for i in range(len(w) - COPY + 1)}
        cop += [f"{d['channel']}: \"{' '.join(g)}\"" for g in mine if g in hay]
    add("not copied", not cop, f"no {COPY} words in a row from the {len(corpus())} films we study", cop)
    mine = shingles(QUOTED.sub(" | ", text), REPEAT); rep = [f"{name}: \"{' '.join(g)}\"" for name, t2 in own_films(path) for g in mine if g in shingles(t2, REPEAT)]
    add("not a repeat of ourselves", not rep, f"no {REPEAT} words in a row from an earlier Varnish film", rep)
    return out


def one_minute(text: str, n: int) -> str:
    """One minute of the reading copy, so that a blind reader cannot see what comes next."""
    title, *parts = re.split(r"\n\n(?=--- minute )", text); got = [p for p in parts if p.startswith(f"--- minute {n} ---")]
    if not got:
        return "The film is over."
    return (title + "\n\n" if n == 1 else "") + got[0].strip()


def reading_copy(path: Path) -> str:
    """What a viewer gets: the words, the pictures and the clock. No turn marks, no question names, no ids: those would tell
    a blind reader what to feel."""
    raw = path.read_text(encoding="utf-8"); f = parse(raw); at = {l["no"]: l for l in f["lines"]}; out, minute = [f["title"]], -1
    for no, line in enumerate(raw.splitlines(), 1):
        x = line.strip()
        if no in at:
            m = int(at[no]["t"] // 60)
            if m != minute:
                minute = m; out.append(f"\n--- minute {m + 1} ---")
            out.append(f"{no}: {at[no]['text']}")
        elif x.startswith(">"):
            out.append(f"      (picture: {x[1:].strip()})")
        elif re.fullmatch(r"\[hold ([\d.]+)\]", x):
            out.append(f"      (nobody speaks for {x[6:-1]} seconds)")
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("script", nargs="?"); ap.add_argument("--json", action="store_true"); ap.add_argument("--bands", action="store_true"); ap.add_argument("--read", nargs="?", const=0, type=int, metavar="MINUTE", help="print the film as a viewer meets it, for a blind reader; with a number, that minute only"); a = ap.parse_args(argv)
    if a.bands:
        print(json.dumps(bands(), indent=1)); return 0
    try:
        if not a.script or not Path(a.script).is_file():
            raise CheckError(f"script not found: {a.script}")
        if a.read is not None:
            print(one_minute(reading_copy(Path(a.script)), a.read) if a.read else reading_copy(Path(a.script))); return 0
        r = check(Path(a.script))
    except (CheckError, S.StatsError) as e:
        print(f"scriptcheck: {e}", file=sys.stderr); return 2
    bad = [x for x in r if x["result"] == "FAIL"]
    if a.json:
        print(json.dumps({"pass": not bad, "checks": r}, ensure_ascii=False, indent=1))
    else:
        for x in r:
            print(f"{x['result']:<5}{x['check']:<26}{x['said']}"); [print(f"       - {l}") for l in x["lines"]]
        print(f"\n{len(bad)} of {len(r)} failed" if bad else f"\nall {len(r)} pass; now it needs the judge")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
