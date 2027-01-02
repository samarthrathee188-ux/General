"""now_lead.py: the closer look at the subjects that lead in now.py: who won, how small, how long. Change S below. About 25 seconds."""
import sys,json,statistics as st
from pathlib import Path; H=Path(__file__).resolve().parent; sys.path[:0]=[str(H),str(H.parent/'ytscout')]
import now as N, outliers as O, topics as T, re
from concurrent.futures import ThreadPoolExecutor
S={'chernobyl':'chernobyl','titanic':'titanic','alcatraz':'alcatraz','pyramid':'pyramid','mount everest':'everest','pompeii':'pompeii|vesuvius'}
Q=lambda s:[s,s+' documentary','how '+s+' explained','inside '+s,'why '+s+' history']
def go(kv):
    s,m=kv;rows={}
    for q in Q(s):
        for r in O.safe(T.search,q,T.MONTH,40) or []:
            if re.search(m,r['title'],re.I) and T.english(r['title']) and not N.OUT.search(r['title']) and 7<=r['minutes']<=75: rows[r['id']]=r
    return s,sorted(rows.values(),key=lambda r:-r['views'])
with ThreadPoolExecutor(6) as ex: R=list(ex.map(go,S.items()))
J=[(s,r) for s,rows in R for r in rows[:16] if r['views']>=30000]
with ThreadPoolExecutor(10) as ex: U=list(ex.map(lambda j:O.safe(O.usual,j[1]['channel_id'],j[1]['id']),J))
subs=dict(zip({r['channel_id'] for _,r in J},[None]*99))
with ThreadPoolExecutor(10) as ex: subs=dict(zip(subs,ex.map(lambda c:O.safe(T.subscribers,c),list(subs))))
out={}
for (s,r),u in zip(J,U):
    b=(u or (None,))[0];en=(u or (0,0))[1];out.setdefault(s,[]).append({**r,'x':round(r['views']/b,1) if b else None,'subs':subs.get(r['channel_id']),'en':en})
for s,rows in R:
    L=out.get(s,[]);w=[r for r in L if (r['subs'] or 1e9)<100000 and r['views']>=100000]
    print(f"== {s}: {len(rows)} films, over 100K {sum(r['views']>=100000 for r in rows)}, by channels under 100K subs {len(w)}, middle length of those {st.median([r['minutes'] for r in w]) if w else '-'}")
    for r in L[:11]: print(f"  {r['views']:>10,} {r['minutes']:>5} x{r['x']} subs {r['subs']} en {r['en']:.1f} {r['title'][:88]} | {r['channel'][:18]}")
json.dump(out,open(H/'now-latest.json','w'),ensure_ascii=False,indent=0)
