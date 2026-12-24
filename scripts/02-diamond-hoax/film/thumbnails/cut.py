# Tiffany: descreen the newspaper halftone, set levels, cut out along a hand-drawn outline. Nothing in the face is redrawn.
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
import sys;D=sys.argv[1].rstrip('/')+'/'  # work folder holding port.jpg (images/29-...)
im=Image.open(D+'port.jpg').convert('L');W,H=im.size;S=3
P=[(0,1108),(0,838),(60,816),(130,782),(190,737),(233,690),(243,655),(238,612),(222,588),(200,560),(176,522),(154,480),(148,430),(143,372),(139,322),(144,282),(161,242),(186,206),(219,183),(258,158),(300,140),(350,130),(400,129),(440,139),(470,152),(497,182),(521,197),(549,209),(576,236),(592,275),(599,320),(603,370),(602,430),(610,480),(614,540),(610,600),(600,652),(588,702),(572,735),(561,752),(575,775),(640,815),(720,862),(790,925),(812,975),(816,1108)]
def smooth(P,n=10):
    o=[];N=len(P)
    for i in range(N):
        p0,p1,p2,p3=[np.array(P[(i+k-1)%N],float) for k in range(4)]
        if i in(0,1,N-2,N-1) or p1[0]<70 or p1[0]>800: o.append(tuple(p1));continue
        for t in np.linspace(0,1,n,endpoint=False): o.append(tuple(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3)))
    return o
m=Image.new('L',(W*S,H*S),0);ImageDraw.Draw(m).polygon([(x*S,y*S) for x,y in smooth(P)],fill=255)
m=m.resize((W,H),Image.LANCZOS).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.1))
g=im.filter(ImageFilter.GaussianBlur(1.5));a=np.asarray(g,float)
a=np.clip((a-22)/(232-22),0,1)
suit=np.asarray(Image.new('L',(W,H),0)).astype(float)
yy,xx=np.mgrid[0:H,0:W];
# the suit is film grain in black ink: calm it, keep the shirt and the bow tie
z=Image.new('L',(W,H),0);ImageDraw.Draw(z).polygon([(0,850),(190,745),(240,705),(350,835),(430,850),(520,800),(572,760),(816,900),(816,1160),(0,1160)],fill=255);ImageDraw.Draw(z).polygon([(336,930),(486,930),(420,1082)],fill=0);z=np.asarray(z.filter(ImageFilter.GaussianBlur(6)),float)/255
b=np.asarray(im.filter(ImageFilter.GaussianBlur(7)),float)/255;a=a*(1-z)+z*np.clip(b*.55,0,.30)
a=a**.92;a=a+.18*(a-np.asarray(Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(14)),float)/255)
g=Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).filter(ImageFilter.UnsharpMask(2.2,90,2))
o=Image.merge('LA',(g,m)).convert('RGBA').resize((W*2,H*2),Image.LANCZOS);o.crop((0,200,W*2,2216)).save(D+'tif_cut.png')
t=Image.new('RGBA',o.size,(210,30,40,255));t.alpha_composite(o);t.convert('RGB').resize((W,H)).save(D+'tif_test.jpg')
