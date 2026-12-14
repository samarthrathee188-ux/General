"""Full teardown of the target niche: 10 established business-story channels."""
import json
import statistics as stats
import sys
import time
from pathlib import Path

sys.path.insert(0, "/home/user/General/ytscout")
from ytscout import channel_listing, download_thumbnail, report

OUT = Path("/tmp/claude-0/s/475399372586/scratchpad/teardown")
OUT.mkdir(exist_ok=True)

CHANNELS = [
    ("James Jani", "@JamesJani"),
    ("MagnatesMedia", "@MagnatesMedia"),
    ("ColdFusion", "@Coldfusion"),
    ("Modern MBA", "@ModernMBA"),
    ("Logically Answered", "@LogicallyAnswered"),
    ("Business Casual", "@BusinessCasual"),
    ("Asianometry", "@Asianometry"),
    ("Wendover Productions", "@Wendoverproductions"),
    ("Bright Sun Films", "@BrightSunFilms"),
    ("How Money Works", "https://www.youtube.com/channel/UCkCGANrihzExmu9QiqZpPlQ"),
    ("fern", "https://www.youtube.com/channel/UCODHrzPMGbNv67e84WDZhQQ"),
]

results = []
for name, handle in CHANNELS:
    try:
        ch = channel_listing(handle, limit=80)
        r = report(ch)
    except Exception as e:
        print(f"FAILED {name}: {str(e)[:120]}")
        continue

    # Breakouts: videos well above this channel's own median.
    med = r.median_views or 0
    breakouts = [v for v in r.best if v.view_count and med and v.view_count >= med * 2]

    rec = {
        "name": ch.name,
        "handle": handle,
        "subs": ch.subscribers,
        "sampled": r.sampled,
        "median_views": r.median_views,
        "p90_views": r.p90_views,
        "max_views": r.max_views,
        "outlier_ratio": r.outlier_ratio,
        "views_per_sub": r.views_per_sub,
        "median_minutes": r.median_minutes,
        "long_form_share": r.long_form_share,
        "title_median_chars": r.title_median_chars,
        "pct_numeric": r.pct_numeric_titles,
        "pct_question": r.pct_question_titles,
        "title_phrases": r.title_phrases,
        "title_starts": r.title_starts,
        "best": [{"title": v.title, "views": v.view_count,
                  "minutes": round(v.minutes, 1) if v.minutes else None, "id": v.id}
                 for v in r.best],
        "worst": [{"title": v.title, "views": v.view_count,
                   "minutes": round(v.minutes, 1) if v.minutes else None}
                  for v in r.worst],
        "n_breakouts": len(breakouts),
        "all_lengths": sorted(round(v.minutes, 1) for v in ch.videos if v.minutes),
    }
    results.append(rec)

    subs = f"{ch.subscribers:,}" if ch.subscribers else "?"
    print(f"{ch.name[:22]:<22} subs {subs:>11}  med {r.median_views or 0:>9,.0f}  "
          f"max {r.max_views or 0:>10,.0f}  ratio {r.outlier_ratio or 0:>4.1f}x  "
          f"len {r.median_minutes or 0:>5.1f}m  n={r.sampled}")

    # Thumbnails of the top 3 breakouts, for visual pattern study.
    for i, v in enumerate(r.best[:3]):
        download_thumbnail(v.id, OUT / f"{ch.name.replace(' ', '_')[:16]}_{i}_{v.view_count}.jpg")
    time.sleep(1.2)

(OUT / "teardown.json").write_text(json.dumps(results, indent=1))
print(f"\n{len(results)} channels -> {OUT / 'teardown.json'}")
