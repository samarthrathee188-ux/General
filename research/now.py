"""now.py: which famous places and events are being watched NOW? English long films uploaded in the last month, by subject.

    python research/now.py > now.txt            # about a minute, no key

For each subject: how many films of the last month passed 20,000 / 100,000 views, and how many of those come from a channel whose
usual film does far less. News, live streams, walks, music and games are left out by their titles. A sample of a search page, not a census.
"""
import json, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "ytscout"))
import outliers as O, topics as T  # noqa: E402

S = {"brooklyn bridge": "brooklyn bridge", "golden gate bridge": "golden gate", "titanic": "titanic", "pyramids": "pyramid", "pompeii": "pompeii|vesuvius|herculaneum", "herculaneum scrolls": "scroll",
     "chernobyl": "chernobyl", "panama canal": "panama canal", "hoover dam": "hoover", "eiffel tower": "eiffel", "statue of liberty": "liberty", "colosseum": "colosseum|coliseum", "great wall of china": "great wall",
     "hindenburg": "hindenburg", "alcatraz": "alcatraz", "mount everest": "everest", "channel tunnel": "channel tunnel|chunnel", "empire state building": "empire state", "petra": "petra", "machu picchu": "machu",
     "stonehenge": "stonehenge", "great fire of london": "great fire|fire of london", "suez canal": "suez", "notre dame": "notre", "mount rushmore": "rushmore", "twin towers construction": "twin tower|world trade", "venice": "venice", "taj mahal": "taj"}
OUT = re.compile(r"\b(news|live|breaking|walk(ing)?|vlog|tour|4k|ambience|music|jazz|game|gameplay|movie|trailer|reaction|recap|march|protest|christmas|new year|fireworks|sleep|lego|minecraft|roblox)\b", re.I)


def one(s, must):
    rows = {r["id"]: r for q in (s, s + " documentary", "how " + s + " built history") for r in O.safe(T.search, q, T.MONTH, 40) or []
            if re.search(must, r["title"], re.I) and T.english(r["title"]) and not OUT.search(r["title"])}
    top = sorted(rows.values(), key=lambda r: -r["views"])[:6]
    for r in top[:4]:
        u = O.safe(O.usual, r["channel_id"], r["id"]) if r["views"] >= 20000 else None
        r["x"] = round(r["views"] / u[0], 1) if u and u[0] else None
    return s, rows, top


if __name__ == "__main__":
    with ThreadPoolExecutor(7) as ex:
        R = list(ex.map(lambda kv: one(*kv), S.items()))
    R.sort(key=lambda t: -sum(r["views"] for r in t[2][:3]))
    for s, rows, top in R:
        print(f"{s:<26}{sum(r['views'] >= 20000 for r in rows.values()):>3} over 20K {sum(r['views'] >= 100000 for r in rows.values()):>3} over 100K  of {len(rows)}")
        for r in top[:3]:
            print(f"      {r['views']:>10,}  {r['minutes']:>5} min  x{r.get('x')}  {r['title'][:84]} | {r['channel'][:22]}")
