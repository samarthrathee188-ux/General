# jerk.py clip fps-frames...  per-frame picture change, and where it jumps (change much larger than its neighbours)
import sys,subprocess,numpy as np
f=sys.argv[1]; t0=float(sys.argv[2]) if len(sys.argv)>2 else 0
W,H=320,180; r=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'scale={W}:{H},crop={W}:150:0:0','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
a=np.frombuffer(r,np.uint8).reshape(-1,150,W).astype(float); d=np.abs(np.diff(a,axis=0)); m=d.mean((1,2)); p=np.percentile(d.reshape(len(d),-1),99.5,axis=1)
bad=[]
for i in range(1,len(m)-1):
    nb=max(m[i-1],m[i+1]); 
    if m[i]>.25 and m[i]>2.2*nb+.1: bad.append((round(t0+(i+1)/24,2),round(m[i],2),round(m[i-1],2),round(m[i+1],2)))
print('frames',len(a),'mean change',m.mean().round(2),'max',m.max().round(2),'at',round(t0+(m.argmax()+1)/24,2)); print('single-frame jumps:',bad)
print('per .5s:',[round(float(m[i:i+12].mean()),2) for i in range(0,len(m),12)])
