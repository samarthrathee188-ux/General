"""Scores the finalists of 24 December 2026. Formula explained in docs/growth-playbook.md."""
import json,math
from pathlib import Path
D=json.load(open(Path(__file__).with_name("topic-scores-2026-12-24.json")))["finalists"]
K=dict(alcatraz=(379979,43),earhart=(227767,72),cooper=(423580,48),oceangate=(142884,61),backrooms=(244032,49),celeste=(461713,62))   # vidIQ: searches a month, competition
J=dict(alcatraz=(11,7),earhart=(10,8),cooper=(10,6),oceangate=(10,4),backrooms=(8,5),celeste=(10,7))                                          # my judgement: hook of 12, sources and safety of 8
c=lambda x:max(0,min(1,x));R=[]
for k,(vol,comp) in K.items():
    d=D[k];L=lambda x:math.log10(max(x,1))
    a=15*c((L(vol)-3.5)/2.2);b=10*c(d['year_over_300k']/15)+10*c((L(d['year_best'])-5)/2);s=14*c(d['small_wins']/8)+6*c((L(d['small_best'])-5)/1.5);m=10*c(d['month_over_50k']/5);r=15*c((80-comp)/45)
    R.append((a+b+s+m+r+sum(J[k]),k,[round(v,1) for v in(a,b,s,m,r)],J[k],d['year_over_300k'],d['small_wins'],d['small_best'],d['month_over_50k']))
print('score idea  [search15 views20 small20 alive10 room15] hook12,safe8 | year>300K small best month>50K')
for x in sorted(R,reverse=True): print(round(x[0]),*x[1:])
