#!/usr/bin/env python3
"""Measure a script against the channels it is competing with.

The corpus is `research/transcripts/`, fetched with `studio/transcripts.py`.
This does not score a script out of ten. It reports where a draft sits
against the measured range of videos that actually worked, and names only
the figures that fall outside it.

    python studio/scriptstats.py corpus                  # what the corpus says
    python studio/scriptstats.py check <script>.film.md  # a draft against it

Two artefacts have to be handled or the numbers lie:

* **Digits.** Our scripts spell numbers out, because Piper reads "$50,000"
  badly. Auto-captions write digits. Counting only digits reports our scripts
  as having no numbers at all, which is the opposite of true.
* **Punctuation.** Some auto-caption tracks carry none, so the whole
  transcript is one "sentence". Those are excluded from sentence-shape
  figures rather than allowed to drag the range to 3,306 words.
"""
from __future__ import annotations
import argparse, json, re, statistics as st, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "research" / "transcripts"

# Spelled-out numbers, which is how a script written for a synthetic voice
# carries a figure. Ordered longest-first so "eighteen" is not read as "eight".
WORD_NUMBERS = (
    "hundred|thousand|million|billion|trillion|"
    "eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|"
    "twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|"
    "one|two|three|four|five|six|seven|eight|nine|ten"
)
NUMBER_RE = re.compile(r"\b\d[\d,.]*\b|\b(?:" + WORD_NUMBERS + r")\b", re.I)
SENTENCE_RE = re.compile(r"(?<=[.!?])\s+")
LONG_SENTENCE = 25          # words; past this a synthetic voice loses the line
MIN_PUNCT_PER_1K = 8.0      # below this a transcript has no usable sentences


class StatsError(Exception):
    """Something that stops a measurement, said plainly."""


def punctuated(text: str) -> bool:
    words = max(1, len(text.split()))
    return len(re.findall(r"[.!?]", text)) / words * 1000 >= MIN_PUNCT_PER_1K


def measure(text: str, minutes: float) -> dict:
    """The five figures that separate a script from a lecture."""
    words = text.split()
    n = max(1, len(words))
    out = {
        "questions_per_10min": round(text.count("?") / max(1e-6, minutes) * 10, 2),
        "numbers_per_1k": round(len(NUMBER_RE.findall(text)) / n * 1000, 1),
        "you_per_1k": round(len(re.findall(r"\byou\b|\byour\b", text, re.I)) / n * 1000, 1),
    }
    if punctuated(text):
        sents = [p for p in SENTENCE_RE.split(text) if len(p.split()) > 1]
        if sents:
            lens = [len(p.split()) for p in sents]
            out["sentence_words"] = round(st.median(lens), 1)
            out["long_sentence_pct"] = round(
                100 * sum(1 for v in lens if v > LONG_SENTENCE) / len(lens), 1)
    return out


def load_corpus(path: Path | None = None) -> list[dict]:
    # Read the module attribute at call time, not at def time, so the corpus
    # can be pointed somewhere else - by a flag, or by a test.
    path = Path(path) if path is not None else CORPUS
    files = sorted(path.glob("*.json")) if path.is_dir() else []
    if not files:
        raise StatsError(
            f"no transcripts in {path}. Fetch them first:\n"
            f"    python studio/transcripts.py channels --per 6")
    out = []
    for f in files:
        d = json.loads(f.read_text(encoding="utf-8"))
        if not d.get("segments"):
            continue
        d["_text"] = " ".join(s["text"] for s in d["segments"])
        d["_minutes"] = (d.get("seconds") or 0) / 60
        out.append(d)
    if not out:
        raise StatsError(f"every transcript in {path} is missing captions")
    return out


def channels(rows: list[dict]) -> list[str]:
    return sorted({d.get("channel", "?") for d in rows})


def pick_channel(rows: list[dict], like: str) -> list[dict]:
    """The rows of one channel, matched loosely so '-like magnates' works."""
    want = like.strip().lower().replace(" ", "")
    hit = [d for d in rows if want in d.get("channel", "").lower().replace(" ", "")]
    if not hit:
        raise StatsError(
            f"no channel matching {like!r}. The corpus holds: "
            + ", ".join(channels(rows)))
    found = {d["channel"] for d in hit}
    if len(found) > 1:
        raise StatsError(f"{like!r} matches {len(found)}: " + ", ".join(sorted(found)))
    return hit


def corpus_bands(rows: list[dict]) -> dict:
    """Median and 10th-90th percentile for each figure, over the corpus.

    Pool these across channels only when the channels share a format. Measured
    on 36 videos, the question rate runs from 0.0 per ten minutes (James Jani)
    to 9.1 (ColdFusion): a pooled median says a script is "low on questions"
    when it is in fact exactly where its own format sits. Use --like.
    """
    gathered: dict[str, list[float]] = {}
    for d in rows:
        for k, v in measure(d["_text"], d["_minutes"]).items():
            gathered.setdefault(k, []).append(v)
    bands = {}
    for k, vals in gathered.items():
        vals.sort()
        lo = vals[max(0, int(len(vals) * 0.10) - 0)]
        hi = vals[min(len(vals) - 1, int(len(vals) * 0.90))]
        bands[k] = {"median": round(st.median(vals), 2),
                    "low": round(lo, 2), "high": round(hi, 2), "n": len(vals)}
    return bands


def cmd_corpus(a) -> int:
    rows = load_corpus(getattr(a, "corpus", None))
    bands = corpus_bands(rows)
    by: dict[str, list] = {}
    for d in rows:
        by.setdefault(d.get("channel", "?"), []).append(d)
    print(f"{len(rows)} videos, {sum(len(d['_text'].split()) for d in rows):,} words, "
          f"{sum(d['_minutes'] for d in rows) / 60:.1f} hours\n")
    for ch in sorted(by):
        rs = by[ch]
        print(f"  {ch:<24} {len(rs):>2} videos  "
              f"{st.median([d['_minutes'] for d in rs]):>5.1f} min median")
    print(f"\n{'figure':<22}{'median':>9}{'10th':>9}{'90th':>9}")
    for k, b in bands.items():
        print(f"{k:<22}{b['median']:>9}{b['low']:>9}{b['high']:>9}")
    unpunct = [d for d in rows if not punctuated(d["_text"])]
    if unpunct:
        print(f"\n{len(unpunct)} transcript(s) carry no punctuation and are left "
              f"out of the sentence figures:")
        for d in unpunct:
            print(f"  - {d.get('channel','?')}: {d.get('title','')[:58]}")
    return 0


def cmd_check(a) -> int:
    p = Path(a.script)
    if not p.is_file():
        print(f"scriptstats: script not found - {p}", file=sys.stderr)
        return 1
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from studio.film import parse            # noqa: E402
    from studio.film.script import MEASURED_WPM   # noqa: E402

    script = parse(p.read_text(encoding="utf-8"))
    text = " ".join(b.text for b in script.beats)
    minutes = script.words / MEASURED_WPM
    ours = measure(text, minutes)
    rows = load_corpus(getattr(a, "corpus", None))
    like = getattr(a, "like", None)
    if like:
        rows = pick_channel(rows, like)
    bands = corpus_bands(rows)

    against = (f"{rows[0]['channel']}, {len(rows)} videos" if like
               else f"all {len(rows)} videos, {len(channels(rows))} channels")
    print(f"{script.title}\n  {script.words:,} words, ~{minutes:.1f} min")
    print(f"  measured against: {against}\n")
    print(f"{'figure':<22}{'ours':>9}{'median':>9}{'10th':>9}{'90th':>9}   verdict")
    outside = 0
    for k, b in bands.items():
        v = ours.get(k)
        if v is None:
            continue
        if v < b["low"]:
            verdict, outside = "below the range", outside + 1
        elif v > b["high"]:
            verdict, outside = "above the range", outside + 1
        else:
            verdict = ""
        print(f"{k:<22}{v:>9}{b['median']:>9}{b['low']:>9}{b['high']:>9}   {verdict}")
    print()
    if outside:
        print(f"{outside} figure(s) outside the measured range. That is not a "
              f"verdict on the script, but each one is worth a reason.")
    else:
        print("Every figure sits inside the range the corpus actually occupies.")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("corpus", help="what the measured channels do")
    c.add_argument("--corpus", default=None, help="another folder of transcripts")
    c.set_defaults(fn=cmd_corpus)
    k = sub.add_parser("check", help="a draft against the corpus")
    k.add_argument("script")
    k.add_argument("--corpus", default=None, help="another folder of transcripts")
    k.add_argument("--like", default=None, metavar="CHANNEL",
                   help="compare against one channel that shares this format, "
                        "not the pooled median of every channel")
    k.set_defaults(fn=cmd_check)
    a = ap.parse_args(argv)
    try:
        return a.fn(a)
    except StatsError as e:
        print(f"scriptstats: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
