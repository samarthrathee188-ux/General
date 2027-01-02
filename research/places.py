import sys,json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path; ROOT=Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT.parent/'ytscout'))
import topics as T, outliers as O
P={'brooklyn bridge':['brooklyn bridge documentary','brooklyn bridge history','how the brooklyn bridge was built'],'golden gate':['golden gate bridge documentary','how the golden gate bridge was built'],'eiffel':['eiffel tower documentary','how the eiffel tower was built'],'hoover dam':['hoover dam documentary','how the hoover dam was built'],'panama canal':['panama canal documentary','how the panama canal was built']}
J=[(k,q,sp) for k,v in P.items() for q in v for sp in ('',T.YEAR)]
with ThreadPoolExecutor(6) as ex: R=list(ex.map(lambda j:(j[0],O.safe(T.search,j[1],j[2],25) or []),J))
seen={}
for k,rows in R:
    for r in rows:
        if k.split()[0] in r['title'].lower() and T.english(r['title']): seen[r['id']]={**r,'place':k}
rows=sorted(seen.values(),key=lambda r:-r['views'])
top=[r for k in P for r in [x for x in rows if x['place']==k][:14]]
with ThreadPoolExecutor(8) as ex: U=list(ex.map(lambda r:O.safe(O.usual,r['channel_id'],r['id']),top))
for r,u in zip(top,U): r['usual']=(u or (None,))[0]; r['x']=round(r['views']/r['usual'],1) if r['usual'] else None
json.dump({'n':len(rows),'top':top},open(ROOT/'places-2027-01-02.json','w'))
for r in top: print(r['place'][:8],r['views'],r['minutes'],r['x'],r['title'][:95],'|',r['channel'][:22])
