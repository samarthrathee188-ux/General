# contact.py clip t0 out.jpg "t,t,t" cols width [crop WxH+X+Y of 1280x720]   a contact sheet from a clip, with the second of the film on each picture
import sys,subprocess,io
from PIL import Image,ImageDraw,ImageFont
clip,t0,out,ts,cols,w=sys.argv[1],float(sys.argv[2]),sys.argv[3],[float(x) for x in sys.argv[4].split(',')],int(sys.argv[5]),int(sys.argv[6]); cr=sys.argv[7] if len(sys.argv)>7 else None
ims=[]
for t in ts:
    a=['ffmpeg','-v','error','-ss',f'{max(0,round((t-t0)*24)/24-.01):.4f}','-i',clip,'-frames:v','1','-f','image2pipe','-c:v','png','-']; ims.append(Image.open(io.BytesIO(subprocess.run(a,capture_output=True).stdout)).convert('RGB'))
if cr:
    s,x,y=cr.split('+'); W,H=map(int,s.split('x')); ims=[m.crop((int(x),int(y),int(x)+W,int(y)+H)) for m in ims]
h=round(w*ims[0].height/ims[0].width); rows=-(-len(ims)//cols); S=Image.new('RGB',(cols*w+(cols-1)*4,rows*h+(rows-1)*4),(255,255,255)); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',max(12,w//30))
for i,(t,m) in enumerate(zip(ts,ims)):
    m=m.resize((w,h),Image.LANCZOS); ImageDraw.Draw(m).text((6,4),f'{t:.2f}',fill=(255,230,120),font=f,stroke_width=2,stroke_fill=(0,0,0)); S.paste(m,((i%cols)*(w+4),(i//cols)*(h+4)))
q=88
while True:
    S.save(out,quality=q,optimize=True,progressive=True); import os
    if os.path.getsize(out)<295000 or q<40: break
    q-=4
print(out,S.size,os.path.getsize(out)//1024,'KB q',q)
