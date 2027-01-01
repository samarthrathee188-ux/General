# dusk.py <in> <out>: our own drawn frame (shot 5, 19.5 s, no words). The sky goes to a deep blue dusk, the stone keeps the last sun. No photograph.
import sys; from PIL import Image,ImageDraw,ImageFilter; import numpy as np
im=Image.open(sys.argv[1]).convert('RGB'); a=np.asarray(im).astype(float)/255; h,w,_=a.shape; lum=a.mean(2); y=np.arange(h)[:,None]/h
M=Image.new("L",(w,h),255); d=ImageDraw.Draw(M); d.polygon([(963,183),(429,845),(372,852),(372,868),(1514,868),(1512,848),(1474,845)],fill=0); d.rectangle([0,866,w,h],fill=0); d.ellipse([1540,774,1564,794],fill=0); M=np.asarray(M).copy()
box=np.zeros((h,w),bool); box[775:867,1532:1590]=True; M[box&(lum<.58)]=0
m=np.asarray(Image.fromarray(M).filter(ImageFilter.GaussianBlur(1.4)))/255.; m=m[...,None]
t=np.clip(y/.80,0,1)[...,None]
low=np.asarray(Image.fromarray((lum*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(120)))/255.
cl=(lum-low)[...,None]                                   # the drawn clouds stay, darker
s=np.clip(((1-t)*np.array([.03,.09,.20])+t*np.array([.56,.52,.47]))+cl*1.5,0,1)
g=np.clip(a**1.55*np.array([1.16,1.0,.84])*1.12,0,1)     # one curve, so no colour tears
f=np.clip((y-.80)/.2,0,1)[...,None]; g=g*(1-.5*f**.7)
hz=np.exp(-((y-.80)/.05)**2)[...,None]*.16*(np.arange(h)[:,None,None]<866); g=g*(1-hz)+np.array([.40,.43,.47])*hz   # dust at the foot
o=s*m+g*(1-m); n=np.random.default_rng(1).normal(0,.016,(h,w))[...,None]
X=np.linspace(-1,1,w)[None,:,None]; Y=np.linspace(-1,1,h)[:,None,None]; o=np.clip((o+n)*(1-.16*(X**2+Y**2)),0,1)
Image.fromarray((o*255).astype(np.uint8)).crop((170,40,1850,985)).resize((1920,1080),Image.LANCZOS).save(sys.argv[2],quality=95)
