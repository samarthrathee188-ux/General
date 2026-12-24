import numpy as np
from PIL import Image,ImageFilter,ImageDraw
import sys;D=sys.argv[1].rstrip('/')+'/';F=sys.argv[2].rstrip('/')+'/'  # work folder, folder of stills from scene.json at 2 s and 6 s
b,w=[np.asarray(Image.open(F+f's_000{k}.00.jpg').convert('RGB'),float) for k in(2,6)]
d=(w-b).mean(2);bg=np.median(d[:60,:60]);k=Image.fromarray(((d>bg*.5)*255).astype('uint8')).copy();k.putpixel((0,0),k.getpixel((0,0)));ImageDraw.floodfill(k,(2,2),128);m=np.asarray(k)!=128
a=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2)),float)
c=np.clip((b/255-.02)/.90,0,1);c=np.clip(c+(c-.42)*.22,0,1)
o=Image.fromarray(np.dstack([c*255,a]).astype('uint8'),'RGBA');bb=o.getchannel('A').getbbox();o.crop(bb).save(D+'gem.png');print(bb,m.mean())
