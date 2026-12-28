# sheet.py out.jpg cols width dir-or-files...   tiles stills with their time
import sys,glob,os
from PIL import Image,ImageDraw,ImageFont
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=[]
for a in sys.argv[4:]: fs+=sorted(glob.glob(a+'/*.jpg')) if os.path.isdir(a) else [a]
ims=[Image.open(f).convert('RGB') for f in fs]; h=int(w*ims[0].height/ims[0].width); rows=-(-len(ims)//cols)
S=Image.new('RGB',(cols*w+(cols-1)*4,rows*h+(rows-1)*4),(255,255,255))
try: ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',max(11,w//28))
except: ft=None
for i,(f,m) in enumerate(zip(fs,ims)):
    m=m.resize((w,h),Image.LANCZOS); d=ImageDraw.Draw(m); t=os.path.basename(f)[2:-4].lstrip('0') if os.path.basename(f).startswith('s_') else ''
    d.text((6,4),t,fill=(255,230,120),font=ft,stroke_width=2,stroke_fill=(0,0,0)); S.paste(m,((i%cols)*(w+4),(i//cols)*(h+4)))
S.save(out,quality=86,optimize=True); print(out,S.size,os.path.getsize(out)//1024,'KB')
