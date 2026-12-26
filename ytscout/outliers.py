"""outliers.py: which true stories are beating their own channels right now?

    python ytscout/outliers.py --out found.json              # the searches in ytscout/outlier-seeds.txt
    python ytscout/outliers.py "cave rescue" "lost at sea"   # your own searches

A video with a million views says little: the channel may always get a million. This compares each video with the
MEDIAN of the same channel's other long videos, so a small channel's surprise hit rises to the top. That is the
signal that a STORY is working, not a brand. Subjects already in research/story-ledger.json are left out.
Search pages are a sample, not a census, and YouTube shows translated titles: open a win before trusting it.
"""
from __future__ import annotations
import argparse, json, re, statistics as st, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "ytscout"))
import topics as T  # noqa: E402

LEDGER = ROOT / "research" / "story-ledger.json"
SEEDS = ROOT / "ytscout" / "outlier-seeds.txt"
# Not stories we could tell: other people's footage, recaps, live news, sermons, sleep and children's videos.
SKIP = re.compile(r"\b(full movie|movie recap|recap(?:ped)?|trailer|episode \d+|s\d+e\d+|live|news|podcast|asmr|sleep|kids|cartoon|nursery|reaction|bodycam|compilation|hours? of|marathon|audiobook|sermon|gameplay|gaming|game|roblox|minecraft|gta|vlog|doku|hindi|interview|tells all|christmas|full episode)\b", re.I)


def ledger(path: Path | None = None) -> list[dict]:
    p = path or LEDGER
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else []


def used(title: str, rows: list[dict]) -> str | None:
    """The slug of the film that already covers this subject, if any."""
    low = title.lower()
    return next((r["slug"] for r in rows for k in r.get("keywords", []) if k.lower() in low), None)


def usual(channel_id: str, skip_id: str = "") -> tuple[float | None, float]:
    """The channel's ordinary long video, and how many of its titles read as English.
    The median of its last 40, without the newest three and the video itself."""
    r = subprocess.run([sys.executable, "-m", "yt_dlp", "--flat-playlist", "--no-warnings", "-J", "--socket-timeout", "15", "--playlist-end", "40",
                        f"https://www.youtube.com/channel/{channel_id}/videos"], capture_output=True, text=True, timeout=70)
    try:
        rows = json.loads(r.stdout).get("entries") or []
    except (ValueError, AttributeError):
        return None, 0.0
    names = [e.get("title") or "" for e in rows if e]
    v = [e["view_count"] for e in rows[3:] if e and e.get("view_count") and (e.get("duration") or 0) >= 240 and e.get("id") != skip_id]
    return (st.median(v) if len(v) >= 5 else None), sum(map(T.english, names)) / max(1, len(names))


def keep(row: dict, books: list[dict], lo: float = 8, hi: float = 60) -> bool:
    return lo <= row["minutes"] <= hi and T.english(row["title"]) and not SKIP.search(row["title"]) and not used(row["title"], books)


def find(seeds: list[str], per: int = 12, channels: int = 60) -> list[dict]:
    books, seen = ledger(), {}
    jobs = [(s, sp, when) for s in seeds for sp, when in ((T.MONTH, "month"), (T.YEAR, "year"))]
    with ThreadPoolExecutor(6) as ex:
        for (s, _, when), rows in zip(jobs, ex.map(lambda j: safe(T.search, j[0], j[1], 25) or [], jobs)):
            for r in [x for x in rows if x["channel_id"] and keep(x, books)][:per]:
                seen.setdefault(r["id"], {**r, "seed": s, "when": when})
        rows = sorted(seen.values(), key=lambda r: (r["when"] != "month", -r["views"]))
        # the best few of each channel are enough, and this month's come first
        first: dict[str, dict] = {}
        for r in rows:
            first.setdefault(r["channel_id"], r)
        month, year = [[r for r in first.values() if r["when"] == w] for w in ("month", "year")]
        pick = (month[:channels // 2] + year[:channels - min(len(month), channels // 2)])[:channels]
        for r, u in zip(pick, ex.map(lambda r: safe(usual, r["channel_id"], r["id"]), pick)):
            r["usual"], r["english"] = u or (None, 0.0); r["times"] = round(r["views"] / r["usual"], 1) if r["usual"] else None
        won = [r for r in pick if r["times"] and r["times"] >= 3 and r["english"] >= .5]
        for r, n in zip(won, ex.map(lambda r: safe(T.subscribers, r["channel_id"]), won)):
            r["subscribers"] = n
    return sorted(won, key=lambda r: -r["times"])


def safe(fn, *a):
    try:
        return fn(*a)
    except (OSError, subprocess.SubprocessError, ValueError):
        return None


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("seeds", nargs="*"); ap.add_argument("--out"); ap.add_argument("--channels", type=int, default=60); a = ap.parse_args(argv)
    seeds = a.seeds or [l.strip() for l in SEEDS.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    rows = find(seeds, channels=a.channels)
    if a.out:
        Path(a.out).write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(rows)} videos beat their own channel three times over\n")
    for r in rows[:40]:
        subs = f"{r['subscribers']:,}" if r.get("subscribers") else "?"
        print(f"{r['times']:>7.1f}x  {r['views']:>11,} views  {r['minutes']:>5.1f} min  this {r['when']:<5}  {subs:>11} subs  {r['title'][:74]}  [{r['channel'][:22]}] {r['id']}")
    return 0 if rows else 1


if __name__ == "__main__":
    raise SystemExit(main())
