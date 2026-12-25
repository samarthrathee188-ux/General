"""How long should a film be? Lengths of the most-viewed videos of our kind in the last year, against ordinary recent uploads.

python research/length_study.py out.json      # about a minute; public YouTube search, no key
The most-viewed list alone misleads: if most uploads are 20 minutes, most hits will be too. So each length band is compared with its
share of recent uploads (sorted by date). A search is a sample, not a census, and English titles only stand in for Tier 1 viewers.
"""
import json, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ytscout"))
import topics as T

QUERIES = ["mariana trench", "bottom of the ocean documentary", "deepest dive true story", "submarine disaster documentary", "ocean mystery documentary",
           "lost at sea true story", "survival true story documentary", "cave diving disaster", "everest disaster documentary", "unsolved mystery documentary",
           "history mystery documentary", "expedition disaster true story", "space mission disaster documentary", "heist true story documentary",
           "explained in 10 minutes", "explained in 8 minutes", "mystery explained"]
DATE = "CAISAhAB"   # newest first, videos only
if __name__ == "__main__":
    t = time.time(); jobs = {}
    with ThreadPoolExecutor(8) as ex:
        for q in QUERIES:
            for k, sp, n in (("top", T.YEAR, 40), ("new", DATE, 40)): jobs[q, k] = ex.submit(T.search, q, sp, n)
        got = {k: f.result() for k, f in jobs.items()}
        top = {}
        for (q, k), rows in got.items():
            if k == "top":
                for r in rows:
                    if T.english(r["title"]): top.setdefault(r["id"], dict(r, q=q))
        ids = sorted({r["channel_id"] for r in top.values() if r["views"] >= 100_000 and r["channel_id"]})
        subs = dict(zip(ids, ex.map(T.subscribers, ids)))
    new = {}
    for (q, k), rows in got.items():
        if k == "new":
            for r in rows:
                if T.english(r["title"]): new.setdefault(r["id"], dict(r, q=q))
    out = dict(queries=QUERIES, top=[dict(r, subs=subs.get(r["channel_id"])) for r in top.values()], new=list(new.values()))
    json.dump(out, open(sys.argv[1], "w"), indent=0); print(len(top), "top,", len(new), "recent,", len(ids), "channels,", round(time.time() - t), "s")
