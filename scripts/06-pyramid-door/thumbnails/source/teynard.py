# teynard.py <scan.tif> <out.jpg>: crop, tone and light only. Nothing is drawn in, moved or taken out of the pyramid.
import sys; from PIL import Image,ImageDraw,ImageFilter; import numpy as np
Image.MAX_IMAGE_PIXELS=None; k=4096/1600
im=Image.open(sys.argv[1]).convert('L')
x0,x1,y0,y1=[int(v*k) for v in (304,1258,196,872)]; p=np.asarray(im.crop((x0,y0,x1,y1))).astype(float)/255; h,w=p.shape
lo,hi=np.percentile(p,.5),np.percentile(p,99.5); p=np.clip((p-lo)/(hi-lo),0,1)
q=lambda a:[((X*k-x0),(Y*k-y0)) for X,Y in a]
M=Image.new('L',(w,h),255); d=ImageDraw.Draw(M)
d.polygon(q([(752,212),(690,283),(603,378),(520,470),(395,608),(299,724),(299,900),(1270,900),(1270,668),(1190,595),(1100,508),(1000,425),(905,338),(900,325),(820,262),(770,216)]),fill=0)
m=np.asarray(M.filter(ImageFilter.GaussianBlur(3)))/255.
Y,X=np.mgrid[0:h,0:w]; hx,hy=935*k-x0,748*k-y0
spot=np.exp(-(((X-hx)/(w*.30))**2+((Y-hy)/(h*.34))**2))                       # light falls where the dark opening is
st=np.clip((p-.45)*1.35+.42,0,1)**1.25*(.62+.62*spot)
sky=(.16+.20*(Y/h))*(.55+.5*p)
v=np.clip(sky*m+st*(1-m),0,1)
W=int(h*16/9); big=np.zeros((h,W)); sx=W-w; F=np.clip(np.arange(w)/(w*.42),0,1); F=F*F*(3-2*F); big[:,sx:]=v*F
big[:,sx:]+=.10*(1-F); big[:,:sx]=.10
c=np.array([[0,.020,.030,.055],[.35,.27,.24,.23],[.7,.80,.66,.46],[1,1,.93,.78]])   # one duotone: blue-black to warm stone
o=np.stack([np.interp(big,c[:,0],c[:,i]) for i in(1,2,3)],-1)
Image.fromarray((o*255).astype(np.uint8)).resize((1920,1080),Image.LANCZOS).save(sys.argv[2],quality=95)
