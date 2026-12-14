#!/usr/bin/env python3
"""ytscout CLI - find and judge YouTube niches without an API key.

  python scout.py search  "roman concrete" --limit 20
  python scout.py channel @SomeChannel --sample 60 --dates 12
  python scout.py niche   "q one" "q two" "q three" --dates 6
  python scout.py thumbs  @SomeChannel --top 9
  python scout.py maths   --views 40000 --minutes 18 --avd 0.35
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ytscout import (  # noqa: E402
    channel_listing,
    download_thumbnail,
    hydrate,
    opportunity_score,
    report,
    search,
    watch_hours_needed,
)


def _n(x: float | int | None, width: int = 0) -> str:
    if x is None:
        return "?".rjust(width)
    x = float(x)
    for div, suf in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if abs(x) >= div:
            return f"{x / div:.1f}{suf}".rjust(width)
    return f"{x:.0f}".rjust(width)


def cmd_search(a) -> int:
    vids = search(a.query, limit=a.limit)
    print(f"{len(vids)} results for {a.query!r}\n")
    print(f"{'views':>8}  {'len':>6}  {'channel':<26} title")
    for v in vids:
        mins = f"{v.minutes:.0f}m" if v.minutes else "?"
        print(f"{_n(v.view_count, 8)}  {mins:>6}  {(v.channel or '?')[:26]:<26} {v.title[:64]}")
    return 0


def _print_report(r, maths_avd: float) -> None:
    score, why = opportunity_score(r)
    print(f"\n=== {r.name} ===")
    print(f"{r.url}")
    print(f"subscribers {_n(r.subscribers)}   sampled {r.sampled} videos")
    if r.first_seen:
        print(f"uploads sampled from {r.first_seen} to {r.last_seen}"
              + (f"  (~{r.uploads_per_month:.1f}/month)" if r.uploads_per_month else ""))

    print("\n  views    median %s   p90 %s   max %s" %
          (_n(r.median_views), _n(r.p90_views), _n(r.max_views)))
    if r.outlier_ratio:
        print(f"  outlier ratio (p90/median)  {r.outlier_ratio:.1f}x")
    if r.views_per_sub:
        print(f"  views per subscriber        {r.views_per_sub:.2f}")
    if r.median_minutes:
        print(f"  median length               {r.median_minutes:.1f} min"
              + (f"   ({r.long_form_share * 100:.0f}% are 10min+)" if r.long_form_share is not None else ""))

    print("\n  titles   median %s chars" % (f"{r.title_median_chars:.0f}" if r.title_median_chars else "?"))
    if r.pct_numeric_titles is not None:
        print(f"           {r.pct_numeric_titles * 100:.0f}% contain a number, "
              f"{r.pct_question_titles * 100:.0f}% are questions")
    if r.title_starts:
        print("           common openers: " + ", ".join(f"{s!r}x{c}" for s, c in r.title_starts[:4]))
    if r.title_phrases:
        print("           repeated phrases: " + ", ".join(f"{p!r}x{c}" for p, c in r.title_phrases[:5]))

    if r.median_views and r.median_minutes:
        m = watch_hours_needed(r.median_views, r.median_minutes, avd=maths_avd)
        print(f"\n  at this performance and {maths_avd:.0%} retention:")
        print(f"           {m['hours_per_video']} watch-hours per video "
              f"-> ~{m['videos_for_8000h']} videos to reach 8,000")

    print("\n  best:")
    for v in r.best:
        print(f"    {_n(v.view_count, 8)}  {v.title[:68]}")
    print("  weakest in sample:")
    for v in r.worst:
        print(f"    {_n(v.view_count, 8)}  {v.title[:68]}")

    print(f"\n  opportunity score {score}")
    for w in why:
        print(f"    - {w}")
    for n in r.notes:
        print(f"    note: {n}")


def cmd_channel(a) -> int:
    ch = channel_listing(a.channel, limit=a.sample)
    hstats = None
    if a.dates:
        print(f"dating {a.dates} videos (~{a.dates * 4}s)...", file=sys.stderr)
        ch.videos, hstats = hydrate(ch.videos, limit=a.dates)
        # Channel listings often omit the subscriber count; video pages don't.
        if ch.subscribers is None and hstats.subscribers:
            ch.subscribers = hstats.subscribers
    r = report(ch)
    if hstats:
        # Drop the generic 'run with --dates' hint: they did.
        r.notes = [n for n in r.notes if '--dates' not in n]
        r.notes.append(hstats.summary())
        if not hstats.ok:
            r.notes.append(
                "cadence and channel age below are unreliable - too few dates"
            )
    _print_report(r, a.avd)
    if a.json:
        Path(a.json).write_text(json.dumps({
            "name": r.name, "url": r.url, "subscribers": r.subscribers,
            "median_views": r.median_views, "views_per_sub": r.views_per_sub,
            "median_minutes": r.median_minutes, "uploads_per_month": r.uploads_per_month,
            "outlier_ratio": r.outlier_ratio, "score": opportunity_score(r)[0],
        }, indent=1))
    return 0


def cmd_niche(a) -> int:
    """Run several searches and surface the channels that keep appearing."""
    hits: dict[str, list] = defaultdict(list)
    for q in a.query:
        print(f"searching {q!r}...", file=sys.stderr)
        for v in search(q, limit=a.limit):
            if v.channel:
                hits[v.channel].append(v)

    rows = []
    for name, vids in hits.items():
        views = [v.view_count for v in vids if v.view_count]
        mins = [v.minutes for v in vids if v.minutes]
        if not views:
            continue
        rows.append({
            "channel": name,
            "appearances": len(vids),
            "median_views": sorted(views)[len(views) // 2],
            "max_views": max(views),
            "median_min": sorted(mins)[len(mins) // 2] if mins else None,
            "example": max(vids, key=lambda v: v.view_count or 0),
        })

    # Rank by reach, but require the channel to show up more than once:
    # one viral video is noise, repeat appearances mean the niche is theirs.
    rows.sort(key=lambda r: (r["appearances"] >= 2, r["median_views"]), reverse=True)

    print(f"\n{len(rows)} channels across {len(a.query)} queries\n")
    print(f"{'hits':>4}  {'med views':>9}  {'max':>8}  {'len':>5}  channel")
    for r in rows[: a.top]:
        ml = f"{r['median_min']:.0f}m" if r["median_min"] else "?"
        print(f"{r['appearances']:>4}  {_n(r['median_views'], 9)}  {_n(r['max_views'], 8)}  "
              f"{ml:>5}  {r['channel'][:40]}")
        print(f"{'':>32}  e.g. {r['example'].title[:60]}")

    print("\nNext: run `channel` on the two or three that look young and "
          "long-form, with --dates to date them.")
    return 0


def cmd_thumbs(a) -> int:
    ch = channel_listing(a.channel, limit=a.sample)
    top = sorted((v for v in ch.videos if v.view_count),
                 key=lambda v: v.view_count or 0, reverse=True)[: a.top]
    outdir = Path(a.out or f"thumbs/{ch.name.replace(' ', '_')}")
    got = 0
    for i, v in enumerate(top):
        p = download_thumbnail(v.id, outdir / f"{i:02d}_{_n(v.view_count)}.jpg")
        if p:
            got += 1
            print(f"  {_n(v.view_count, 8)}  {p}")
    print(f"\n{got} thumbnails -> {outdir}")
    print("Study them side by side: face or no face, word count, where the "
          "contrast sits, how much of the frame the subject fills.")
    return 0


def cmd_maths(a) -> int:
    print(f"\n8,000 watch hours = 480,000 watch minutes\n")
    print(f"{'retention':>10}  {'min/view':>9}  {'views needed':>13}  {'videos @':>9}")
    for avd in (0.20, 0.25, 0.30, 0.35, 0.40, 0.50):
        m = watch_hours_needed(a.views, a.minutes, avd=avd)
        print(f"{avd:>9.0%}  {m['minutes_per_view']:>9.2f}  "
              f"{m['views_for_8000h']:>13,}  {m['videos_for_8000h']:>9}")
    print(f"\n(at {a.views:,} views and {a.minutes} min per video)")
    print("Retention is an assumption - YouTube publishes nobody's but yours.")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="scout", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("search", help="search YouTube")
    s.add_argument("query")
    s.add_argument("--limit", type=int, default=20)
    s.set_defaults(func=cmd_search)

    s = sub.add_parser("channel", help="tear down one channel")
    s.add_argument("channel")
    s.add_argument("--sample", type=int, default=60, help="videos to list")
    s.add_argument("--dates", type=int, default=0, help="how many to date (~3s each)")
    s.add_argument("--avd", type=float, default=0.35, help="assumed retention")
    s.add_argument("--json", default=None)
    s.set_defaults(func=cmd_channel)

    s = sub.add_parser("niche", help="scan a niche across several queries")
    s.add_argument("query", nargs="+")
    s.add_argument("--limit", type=int, default=20)
    s.add_argument("--top", type=int, default=15)
    s.add_argument("--dates", type=int, default=0)
    s.set_defaults(func=cmd_niche)

    s = sub.add_parser("thumbs", help="download a channel's best thumbnails")
    s.add_argument("channel")
    s.add_argument("--sample", type=int, default=60)
    s.add_argument("--top", type=int, default=9)
    s.add_argument("--out", default=None)
    s.set_defaults(func=cmd_thumbs)

    s = sub.add_parser("maths", help="watch-hour arithmetic")
    s.add_argument("--views", type=float, default=20000)
    s.add_argument("--minutes", type=float, default=18)
    s.set_defaults(func=cmd_maths)

    a = p.parse_args(argv)
    return a.func(a)


if __name__ == "__main__":
    sys.exit(main())
