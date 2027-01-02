"""month.py: which explainers blew up in the last month, and on whose channel?

    python ytscout/month.py --out wins.json              # the searches in ytscout/month-seeds.txt (about 2 minutes)
    python ytscout/month.py "how it works 3d" "what if"  # your own searches
    python ytscout/month.py --titles @kurzgesagt @Vox    # does a question title beat a plain one on these channels?

YouTube's own filter, "this month, most viewed", then every video against the median of its channel's other long ones
(outliers.usual). `uploads` is how many of the channel's last 60 there are, `hits` how many passed 100,000 views: one hit in
nine uploads is luck or a subject; five in eleven is a form that repeats. A list of winners never shows who tried and sank.
"""
from __future__ import annotations
import argparse, json, re, statistics as st, subprocess, sys, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import outliers as O  # noqa: E402

SEEDS = Path(__file__).with_name("month-seeds.txt")
MONTH = "CAMSBAgEEAE%3D"      # most viewed, this month, videos only
WORDS = ["how", "what if", "what", "why", "when", "where"]


def opener(title: str) -> str:
    """The question word a title starts with, or 'other'."""
    t = title.lower().strip(" \"'“”‘’")
    return next((w for w in WORDS if re.match(w + r"\b", t)), "other")


def listing(url: str, n: int) -> list[dict]:
    O.T.need_ytdlp()
    r = subprocess.run([sys.executable, "-m", "yt_dlp", "--flat-playlist", "-J", "--no-warnings", "--playlist-end", str(n), url],
                       capture_output=True, text=True, timeout=110)
    return json.loads(r.stdout).get("entries", []) if r.stdout.strip().startswith("{") else []


def against_neighbours(videos: list[tuple[str, int]]) -> list[tuple[str, float]]:
    """Each video's views over the median of the ten before and ten after it, so a growing channel does not fool us."""
    out = []
    for i, (title, views) in enumerate(videos):
        near = [v for _, v in videos[max(0, i - 10):i] + videos[i + 1:i + 11]]
        if i >= 3 and len(near) >= 8 and st.median(near):
            out.append((opener(title), views / st.median(near)))
    return out


def titles(handles: list[str]) -> None:
    def one(h):
        v = [(e["title"], e["view_count"]) for e in listing(f"https://www.youtube.com/{h}/videos", 200) if e.get("view_count") and (e.get("duration") or 0) >= 180]
        return against_neighbours(v)
    with ThreadPoolExecutor(6) as ex:
        rows = [r for l in ex.map(one, handles) for r in l]
    for w in WORDS + ["other"]:
        x = [r for k, r in rows if k == w]
        if x:
            print(f"{w:8} {len(x):5} videos  median x{st.median(x):.2f}  three times usual or more: {100 * sum(r >= 3 for r in x) / len(x):.1f}%")


def main() -> int:
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("words", nargs="*"); a.add_argument("--titles", action="store_true"); a.add_argument("--out")
    a.add_argument("--views", type=int, default=150_000); a.add_argument("--times", type=float, default=5); a.add_argument("--top", type=int, default=60)
    o = a.parse_args()
    if o.titles:
        titles(o.words); return 0
    words = o.words or [l.strip() for l in SEEDS.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    url = lambda q: f"https://www.youtube.com/results?search_query={urllib.parse.quote(q)}&sp={MONTH}&hl=en&gl=US"
    with ThreadPoolExecutor(4) as ex:
        found = {e["id"]: e for l in ex.map(lambda q: listing(url(q), 60), words) for e in l}
    good = sorted((e for e in found.values() if (e.get("view_count") or 0) >= o.views and (e.get("duration") or 0) >= 240 and e.get("channel_id")
                   and opener(e.get("title") or "") != "other"), key=lambda e: -e["view_count"])[:200]

    def measure(e):
        try:
            usual, english = O.usual(e["channel_id"], e["id"])
        except Exception:
            return None
        if not usual or english < .6 or e["view_count"] / usual < o.times:
            return None
        v = [x.get("view_count") or 0 for x in listing(f"https://www.youtube.com/channel/{e['channel_id']}/videos", 60)]
        return {"times": round(e["view_count"] / usual, 1), "views": e["view_count"], "usual": int(usual), "minutes": round(e["duration"] / 60, 1),
                "uploads": len(v), "hits": sum(x >= 100_000 for x in v), "channel": e.get("channel"), "title": e["title"], "id": e["id"]}
    with ThreadPoolExecutor(6) as ex:
        rows = [r for r in ex.map(measure, good) if r]
    rows.sort(key=lambda r: (-r["hits"] / max(r["uploads"], 1), -r["views"]))
    print(f"{len(found)} videos read, {len(good)} with a question title and {o.views:,} views, {len(rows)} of them at {o.times:g} times their channel's usual")
    for r in rows[:o.top]:
        print(f"{r['views']:>11,}  x{r['times']:<7} {r['hits']:>2} of {r['uploads']:<2} {r['minutes']:>5} min  {r['channel']} | {r['title'][:90]}")
    if o.out:
        Path(o.out).write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
