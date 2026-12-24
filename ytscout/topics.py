"""topics.py: is a story idea in demand, crowded, and winnable by a small channel?

    python ytscout/topics.py ideas.txt --out out.json        # ideas.txt: "slug|search words|must-have word" per line; the last part is optional

For each idea it reads public YouTube search results three ways: best match (all time), the last year by views,
and the last month. It then looks up subscriber counts of the channels that did well this year. No API key.
Numbers are what the search page shows; a search is a sample, not a census.
"""
from __future__ import annotations
import argparse, json, re, statistics as st, subprocess, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

YEAR, MONTH = "CAMSBAgFEAE%3D", "CAMSBAgEEAE%3D"       # sorted by views; uploaded this year / this month; videos only
UA = {"User-Agent": "Mozilla/5.0", "Accept-Language": "en-US,en;q=0.9", "Cookie": "CONSENT=YES+1"}


def search(words: str, sp: str = "", n: int = 25) -> list[dict]:
    url = f"https://www.youtube.com/results?search_query={urllib.parse.quote_plus(words)}" + (f"&sp={sp}" if sp else "")
    r = subprocess.run([sys.executable, "-m", "yt_dlp", "--flat-playlist", "--no-warnings", "-J", "--socket-timeout", "15",
                        "--playlist-end", str(n), url], capture_output=True, text=True, timeout=60)
    try:
        rows = json.loads(r.stdout).get("entries") or []
    except (ValueError, AttributeError):
        return []
    return [dict(id=e["id"], title=e.get("title") or "", views=e["view_count"], minutes=round((e.get("duration") or 0) / 60, 1),
                 channel=e.get("channel") or "", channel_id=e.get("channel_id") or "")
            for e in rows if e and e.get("view_count") and (e.get("duration") or 0) >= 240]


OWN = re.compile(r'"accessibilityLabel":"([\d.,]+)\s*(thousand|million|billion|[KMB])? subscribers?, [\d.,]+')


def own_subscribers(page: str) -> int | None:
    """The channel's own count. Other channels it recommends also print "N subscribers", so the first match is a trap."""
    m = OWN.search(page)
    if not m:
        return None
    return int(float(m.group(1).replace(",", "")) * {"t": 1e3, "k": 1e3, "m": 1e6, "b": 1e9}.get((m.group(2) or " ")[0].lower(), 1))


def subscribers(channel_id: str) -> int | None:
    try:
        return own_subscribers(urllib.request.urlopen(urllib.request.Request(f"https://www.youtube.com/channel/{channel_id}", headers=UA), timeout=15).read().decode("utf8", "ignore"))
    except OSError:
        return None


def on_topic(rows: list[dict], words: str, must: str = "") -> list[dict]:
    """Year and month searches are sorted by views, so they drift off the subject. Keep titles that share a key word."""
    if must:
        return [r for r in rows if must.lower() in r["title"].lower()]
    keys = [w for w in re.findall(r"[a-z0-9]{3,}", words.lower()) if w not in STOP]
    return [r for r in rows if any(k in r["title"].lower() for k in keys)]


def english(title: str) -> bool:
    """Plain Latin letters and at least one common English word. Rough, but it drops Hindi, Telugu, Spanish and Russian films."""
    if re.search(r"[^\x00-\x7f\u2010-\u2026\u20ac£’‘“”|–—]", re.sub(r"[\U0001F000-\U0001FAFF\u2600-\u27bf\ufe0f]", "", title)):
        return False
    return bool(set(re.findall(r"[a-z']+", title.lower())) & ENGLISH)


ENGLISH = set("the of and to a in is was how why what who that his her he she they it this from with on for you when never most world's after out into inside".split())
STOP = set("the and who how why what story true documentary history man of for with that was his her stolen real".split())


def summarise(all_, year, month, subs) -> dict:
    v = sorted((r["views"] for r in all_), reverse=True)
    small = [r for r in year if r["views"] >= 100_000 and (subs.get(r["channel_id"]) or 9e9) < 100_000]
    return dict(over_1m=sum(x >= 1e6 for x in v), best=v[0] if v else 0, median=int(st.median(v)) if v else 0,
                year_over_300k=sum(r["views"] >= 3e5 for r in year), year_best=max([r["views"] for r in year], default=0),
                small_wins=len(small), small_best=max([r["views"] for r in small], default=0),
                month_over_50k=sum(r["views"] >= 5e4 for r in month), month_uploads=len(month))


def main(argv=None):
    a = argparse.ArgumentParser(); a.add_argument("ideas"); a.add_argument("--out", default="topics.json"); a.add_argument("--jobs", type=int, default=6)
    a.add_argument("--english", action="store_true", help="count English titles only, a rough stand-in for Tier 1 viewers")
    a = a.parse_args(argv)
    ideas = [(l.strip().split("|") + [""])[:3] for l in open(a.ideas, encoding="utf8") if "|" in l and not l.startswith("#")]
    with ThreadPoolExecutor(a.jobs) as ex:
        jobs = {(s, k): ex.submit(search, q, sp) for s, q, _ in ideas for k, sp in (("all", ""), ("year", YEAR), ("month", MONTH))}
        got = {k: f.result() for k, f in jobs.items()}
        for s, q, must in ideas:
            for k in ("year", "month"):
                got[s, k] = [r for r in on_topic(got[s, k], q, must) if not a.english or english(r["title"])]
        ids = {r["channel_id"] for s, _, _ in ideas for r in got[s, "year"] if r["views"] >= 100_000 and r["channel_id"]}
        subs = dict(zip(ids, ex.map(subscribers, ids)))
    out = {}
    for s, q, _ in ideas:
        out[s] = dict(query=q, **summarise(got[s, "all"], got[s, "year"], got[s, "month"], subs), all=got[s, "all"][:8],
                      year=[dict(r, subs=subs.get(r["channel_id"])) for r in got[s, "year"][:12]], month=got[s, "month"][:6])
    json.dump(out, open(a.out, "w", encoding="utf8"), indent=1)
    print(f"{'idea':12}{'>1M':>5}{'best':>8}{'median':>8} | {'year>300K':>9}{'best':>8} | {'small wins':>10}{'best':>8} | {'month>50K':>9}{'uploads':>8}")
    f = lambda x: f"{x/1e6:.1f}M" if x >= 1e6 else f"{x/1e3:.0f}K"
    for s, r in out.items():
        print(f"{s:12}{r['over_1m']:5}{f(r['best']):>8}{f(r['median']):>8} | {r['year_over_300k']:9}{f(r['year_best']):>8} | {r['small_wins']:10}{f(r['small_best']):>8} | {r['month_over_50k']:9}{r['month_uploads']:8}")


if __name__ == "__main__":
    main()
