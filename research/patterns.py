"""Extract the shared pattern across breakout videos in the niche."""
import json
import re
import statistics as stats
from collections import Counter
from pathlib import Path

D = json.loads(Path("/tmp/claude-0/s/475399372586/scratchpad/teardown/teardown.json").read_text())

print("=" * 78)
print("1. BREAKOUTS vs the channel's own median")
print("=" * 78)
all_break, all_weak = [], []
for c in D:
    med = c["median_views"] or 0
    for v in c["best"]:
        if v["views"] and med and v["views"] >= med * 1.5:
            all_break.append({**v, "channel": c["name"]})
    for v in c["worst"]:
        if v["views"] and med and v["views"] <= med * 0.8:
            all_weak.append({**v, "channel": c["name"]})
print(f"breakout videos (>=1.5x own median): {len(all_break)}")
print(f"underperformers (<=0.8x own median): {len(all_weak)}")

def title_stats(vids, label):
    titles = [v["title"] for v in vids if v["title"]]
    if not titles:
        return
    lens = [len(t) for t in titles]
    words = [len(t.split()) for t in titles]
    print(f"\n--- {label} (n={len(titles)}) ---")
    print(f"  title chars   median {stats.median(lens):.0f}   range {min(lens)}-{max(lens)}")
    print(f"  title words   median {stats.median(words):.0f}")
    print(f"  has a number        {sum(1 for t in titles if re.search(r'\\d', t))/len(titles)*100:.0f}%")
    print(f"  is a question       {sum(1 for t in titles if '?' in t)/len(titles)*100:.0f}%")
    print(f"  has a colon         {sum(1 for t in titles if ':' in t)/len(titles)*100:.0f}%")
    print(f"  ALL-CAPS word       {sum(1 for t in titles if re.search(r'\\b[A-Z]{3,}\\b', t))/len(titles)*100:.0f}%")
    print(f"  starts 'How'        {sum(1 for t in titles if t.lower().startswith('how'))/len(titles)*100:.0f}%")
    print(f"  starts 'Why'        {sum(1 for t in titles if t.lower().startswith('why'))/len(titles)*100:.0f}%")
    print(f"  starts 'The'        {sum(1 for t in titles if t.lower().startswith('the'))/len(titles)*100:.0f}%")
    STOP = {"the","a","an","of","and","or","to","in","on","for","is","was","that",
            "this","it","with","at","by","from","as","be","are","but","you","your",
            "how","why","what","who","when","s","i"}
    uni = Counter()
    for t in titles:
        for w in re.findall(r"[a-z']+", t.lower()):
            if w not in STOP and len(w) > 2:
                uni[w] += 1
    print(f"  top words: {', '.join(f'{w}({c})' for w, c in uni.most_common(12))}")

title_stats(all_break, "BREAKOUT TITLES")
title_stats(all_weak, "UNDERPERFORMING TITLES")

print("\n" + "=" * 78)
print("2. LENGTH: where the winners sit")
print("=" * 78)
blen = [v["minutes"] for v in all_break if v["minutes"]]
wlen = [v["minutes"] for v in all_weak if v["minutes"]]
if blen:
    print(f"  breakouts        median {stats.median(blen):.1f} min   "
          f"IQR {sorted(blen)[len(blen)//4]:.0f}-{sorted(blen)[3*len(blen)//4]:.0f}")
if wlen:
    print(f"  underperformers  median {stats.median(wlen):.1f} min")
for c in D:
    ls = c["all_lengths"]
    if not ls:
        continue
    band = sum(1 for l in ls if 15 <= l <= 30) / len(ls) * 100
    print(f"  {c['name'][:22]:<22} median {c['median_minutes'] or 0:>5.1f}m   {band:>3.0f}% sit in 15-30 min")

print("\n" + "=" * 78)
print("3. THE TOP 18 VIDEOS IN THE NICHE")
print("=" * 78)
top = sorted(all_break, key=lambda v: v["views"], reverse=True)[:18]
for v in top:
    print(f"  {v['views']:>11,}  {str(v['minutes']):>5}m  {v['channel'][:18]:<18} {v['title'][:62]}")

print("\n" + "=" * 78)
print("4. WEAKEST VIDEOS - what to avoid")
print("=" * 78)
for v in sorted(all_weak, key=lambda v: v["views"])[:12]:
    print(f"  {v['views']:>11,}  {str(v['minutes']):>5}m  {v['channel'][:18]:<18} {v['title'][:62]}")

print("\n" + "=" * 78)
print("5. OUTLIER RATIO = how much format choice matters")
print("=" * 78)
for c in sorted(D, key=lambda c: c["outlier_ratio"] or 0, reverse=True):
    vps = f"{c['views_per_sub']:.2f}" if c["views_per_sub"] else "  ?"
    print(f"  {c['name'][:22]:<22} ratio {c['outlier_ratio'] or 0:>4.1f}x   v/sub {vps:>5}   "
          f"videos sampled {c['sampled']:>3}")
