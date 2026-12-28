import json
# one 10 s beat per set; line cams
S=[("t_hand",["x"]),("t_head",["a","b","c"]),("gapA",["gap","gapin","lev"]),("argA",["arg","argw"]),("fairA",["lit","dark","coin"]),("coinA",["palm"]),("t_body",["x","y"]),("t_carry",["x"]),("t_eye",["x"]),("argB",["arg","argw"]),("fairB",["lit","dark","giza"]),("coinB",["palm"])]
b=[];t=0
for s,c in S:
    L=[]
    t0=t
    for q in c:
        L.append(dict(text="",said="",t0=t,a=t+.1,b=t+9,t1=t+10,caps=[],cam=q));t+=10
    b.append(dict(set=s,chapter=s,**{"in":"0"},t0=t0,t1=t,lines=L))
json.dump(dict(dur=t,beats=b),open('/tmp/claude-0/s/475399372586/scratchpad/design6/data/timing.json','w'))
for x in b: print(x['set'],x['t0'],x['t1'])
