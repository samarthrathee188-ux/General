// GIZA, the north side: the heap of fallen stone at the foot of the second pyramid. One shape for every shot.
// The wrong hole is in the middle, x 0. The door is 30 feet to the EAST of it: on the LEFT for somebody who faces the pyramid, x -9.1.
import {THREE,V,clamp,lerp,noise,fbm,rng,mesh,group} from "/kit.js";
import {earth,limestone,sandMat,worn,broken,many,B2,H2,sst} from "/film/giza_land.js";
export const HOLE=0,DOOR=-9.1,TAL=.62;                               // TAL: how steep broken stone lies, up for one out
export const faceZ=y=>B2/2*(1-y/H2);
// how high the heap reaches up the face at x
export const crest=x=>3.0+10.6*Math.exp(-((x/44)**2))+1.5*noise(x*.055,3)+.7*noise(x*.21,8);
export const heapY=(x,z)=>{const h=crest(x),z0=faceZ(h),d=z-z0;if(d<0)return h;const y=h-d*TAL*(1+.10*noise(x*.07,z*.07))+.55*noise(x*.16,z*.16,4)*clamp(d/4)+.22*noise(x*.5,z*.5,9);const t=clamp(-y/1.4);return y>0?y*sst(-.2,1.2,y)+.0:0;};
// the plain: rock with sand on it, long low swells, higher ones far out
export const plainY=(x,z)=>{const d=Math.hypot(Math.max(0,Math.abs(x)-108),Math.max(0,Math.abs(z)-108)),k=sst(6,120,d);return.10*fbm(x*.09,z*.09,2,3)+k*(1.5*noise(x*.011,z*.017,6)+.5*noise(x*.05,z*.07,2))-0*k;};
export const northY=(x,z)=>{const h=heapY(x,z);return h>.02?Math.max(h,plainY(x,z)):plainY(x,z);};
const tone=(R,k=1)=>{const v=k*(.80+.36*R()),w=R();return[.62*v,.52*v*(1-.03*w),.375*v*(1-.10*w)];};
// stones lying on the heap: big ones first, sunk by a third, smaller ones round them. at/span: the part of it that is needed; y: another ground
export function stones(D,o={}){const R=rng(o.seed||9),m=o.mat||earth({c:"#FFFFFF",local:1,s:[.7,3.2,30],a:[.24,.28,.16],b:[.010,.035,0],tint:"#8E7753",tk:.35,sk:.34,flat:1,far:90}),n=o.n||900,[x0,x1]=o.x||[-108,108],[r0,r1]=o.size||[.4,2.4],V_=o.kinds||9,S=Array.from({length:V_},()=>[]),Y=o.y||northY,z=o.z||((x,u)=>{const h=crest(x);return lerp(faceZ(h),faceZ(h)+h/TAL+3,u);});
 for(let i=0;i<n;i++){const x=lerp(x0,x1,R()),u=Math.pow(R(),o.low||.75),Z=z(x,u),s=r0+(r1-r0)*Math.pow(R(),o.pw||3.2);if(o.skip&&o.skip(x,Z,s))continue;const y=Y(x,Z);S[Math.floor(R()*V_)].push({p:[x,y+s*(o.sink??.12),Z],r:[(R()-.5)*.9,R()*6.28,(R()-.5)*.9],s,c:tone(R,o.k||1)});}
 return S.map((L,i)=>many(D,broken(40+i+(o.seed||0)*7,15+i%3*3),m,L,{cast:o.cast}));}
