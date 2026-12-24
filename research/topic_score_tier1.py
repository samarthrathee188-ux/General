"""Second scoring, 25 December 2026: which story stops an English-speaking viewer who was not looking for it?

Same idea as topic_score.py, but search volume is left out (this is about recommendations), only English titles count, and
the small channels behind each win were read by hand. NOT_COUNTED lists the ones dropped and why.
"""
import json, math, statistics as st
from pathlib import Path
D = json.load(open(Path(__file__).with_name("topic-scores-2026-12-24.json")))["tier1"]
NOT_COUNTED = {"FILMI VOX": "Urdu film recaps", "ExplainFlix": "film recaps", "FRAME": "Russian", "Akash Arora": "Hindi mix", "Shivan Decode": "language unclear",
               "First Humans": "'AI solved it' clickbait", "AI Discovery": "'AI solved it' clickbait", "Paso a Paso": "Spanish",
               "Ciencia Salvaje": "Spanish", "Naturaleza Secreta": "Spanish", "Planeta F5": "Spanish"}
JUDGED = dict(mariana=(14, 4, 9), alcatraz=(13, 3, 8), earhart=(12, 3, 9), cooper=(12, 3, 7), kola=(12, 3, 5), biosphere=(12, 4, 6))   # hook of 15, room of 5, sources and safety of 10
c = lambda x: max(0, min(1, x)); L = lambda x: math.log10(max(x, 1))


def row(k):
    d = D[k]; w = [e for e in d["year"] if e["views"] >= 1e5 and (e["subs"] or 9e9) < 1e5 and e["channel"].strip() not in NOT_COUNTED]
    small = 15 * c(len(w) / 6) + (15 * c((L(st.median(e["views"] for e in w)) - 5) / 1.3) if w else 0)
    views = 10 * c(d["year_over_300k"] / 15) + 10 * c((L(d["year_best"]) - 5) / 2)
    parts = [round(x, 1) for x in (small, views, 10 * c(d["month_over_50k"] / 6), 10 * c(d["over_1m"] / 10))]
    return round(sum(parts) + sum(JUDGED[k])), k, parts, JUDGED[k], [(e["channel"], e["views"]) for e in w]


if __name__ == "__main__":
    print("score idea [small channels 30, views 20, alive 10, ceiling 10] (hook 15, room 5, sources 10)")
    for r in sorted(map(row, JUDGED), reverse=True):
        print(*r)
