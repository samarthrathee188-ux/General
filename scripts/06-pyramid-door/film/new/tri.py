import sys,numpy as np
from PIL import Image,ImageDraw
# how far the dark shape is from the outline of the real pyramid: point 960,190, sides 1.243 down for 1 across, to y 860 (of 1920x1080)
im=Image.open(sys.argv[1]).convert('RGB').resize((960,540)); L=np.asarray(im).astype(float)@np.array([.2126,.7152,.0722])/255
M=1.243; D=L<.30; out=[];gap=[]
for y in range(98,430,2):
    hw=(y-95)/M; row=D[y]; c=480
    xs=np.where(row[c-int(hw)-70 if c-int(hw)-70>0 else 0:c+int(hw)+70])[0]
    if len(xs)==0: continue
    x0=xs[0]+max(0,c-int(hw)-70); x1=xs[-1]+max(0,c-int(hw)-70)
    out+= [abs(x0-(c-hw)),abs(x1-(c+hw))]; ins=row[int(c-hw)+2:int(c+hw)-1]; gap.append(1-ins.mean() if len(ins) else 0)
o=np.array(out)/960*100
print(f"edge off by {o.mean():.1f}% of the frame's width on average, {np.percentile(o,90):.1f}% at the 90th percentile, worst {o.max():.1f}%; light inside the triangle {np.mean(gap)*100:.0f}%")
big=im.resize((1280,720)); d=ImageDraw.Draw(big); d.line([(640-359,573),(640,127),(640+359,573)],fill=(255,40,40),width=2); big.save(sys.argv[2],quality=90)
