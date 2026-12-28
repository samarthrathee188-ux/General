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
// ---- what the men have dug. A cut has a level floor, a wall at its back and two steep sides. st: {hole:0..1, door:0..1} how far each is dug
export const FL=.55,WZ=113.2;                                        // the floor of a cut, and where its back wall stands
const cutY=(x,z,xc,k,w=2.2)=>{const t=Math.abs(x-xc-.25*noise(z*.5,xc))+.18*noise(x*1.3,z*1.3,2),b=Math.max(0,t-w)*1.25,q=Math.max(0,WZ-z)*7;return lerp(40,FL+.05*noise(x*1.7,z*1.7,xc),k)+Math.max(b,q);};
export const northY=(x,z,st)=>{let h=heapY(x,z);if(st){if(st.hole)h=Math.min(h,Math.max(cutY(x,z,HOLE,st.hole),0));if(st.door)h=Math.min(h,Math.max(cutY(x,z,DOOR,st.door,2.0),0));}const g=plainY(x,z);return h>.02?Math.max(h,g):g;};
const tone=(R,k=1)=>{const v=k*(.80+.36*R()),w=R();return[.62*v,.52*v*(1-.03*w),.375*v*(1-.10*w)];};
// stones lying on the heap: big ones first, sunk by a third, smaller ones round them. at/span: the part of it that is needed; y: another ground
export function stones(D,o={}){const R=rng(o.seed||9),m=o.mat||earth({c:"#FFFFFF",local:1,s:[.7,3.2,30],a:[.24,.28,.16],b:[.010,.035,0],tint:"#8E7753",tk:.35,sk:.34,flat:1,far:90}),n=o.n||900,[x0,x1]=o.x||[-108,108],[r0,r1]=o.size||[.4,2.4],V_=o.kinds||9,S=Array.from({length:V_},()=>[]),Y=o.y||northY,z=o.z||((x,u)=>{const h=crest(x);return lerp(faceZ(h),faceZ(h)+h/TAL+3,u);});
 for(let i=0;i<n;i++){const x=lerp(x0,x1,R()),u=Math.pow(R(),o.low||.75),Z=z(x,u),s=r0+(r1-r0)*Math.pow(R(),o.pw||3.2);if(o.skip&&o.skip(x,Z,s))continue;const y=Y(x,Z);S[Math.floor(R()*V_)].push({p:[x,y+s*(o.sink??.12),Z],r:[(R()-.5)*.9,R()*6.28,(R()-.5)*.9],s,c:tone(R,o.k||1)});}
 return S.map((L,i)=>many(D,o.fine?boulder(40+i+(o.seed||0)*7):broken(40+i+(o.seed||0)*7,15+i%3*3),m,L,{cast:o.cast}));}
// a big stone that the lens comes near to: split along flat faces, blunt as a block, its corners knocked off
export const boulder=seed=>broken(seed,44,{sq:4.6});

// ---- the place where they dig, as far as a shot needs it. at: x in the middle, half: how far to each side, st: what is dug, chips: small stuff near the lens [x,z,radius,number]
export function site(D,o={}){const cx=o.at??0,H=o.half||16,st=o.st||null,Y=(x,z)=>northY(x,z,st),z0=o.z0||98,z1=o.z1||128;
 const rub=o.rub||earth({c:"#C6B795",top:0,s:[.6,3.6,40],a:[.26,.30,.16],b:[.006,.045,0],tint:"#97805A",tk:.3,far:50});
 const top=(x,z)=>{const h=Y(x,z),r=sst(.05,.5,h);return h+r*(.07*noise(x*2.3,z*2.3,1)+.035*noise(x*6,z*6,7))+.012*noise(x*5,z*5,3);};
 const g=new THREE.Group();D.add(g);g.top=top;const nx=Math.round(H*2/(o.cell||.16)),nz=Math.round((z1-z0)/(o.cell||.16));
 {const x0=cx-H,x1=cx+H,P=new Float32Array((nx+1)*(nz+1)*3),ix=[];let k=0;for(let j=0;j<=nz;j++)for(let i=0;i<=nx;i++){const x=lerp(x0,x1,i/nx),z=lerp(z0,z1,j/nz),h=top(x,z);P[k++]=x;P[k++]=h;P[k++]=z;}for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i,b=a+1,c=a+nx+1,d=c+1;if(o.open){const X=P[a*3],Y_=P[a*3+1],Z=P[a*3+2];if(o.open(X,Y_,Z))continue;}ix.push(a,c,b,b,c,d);}const q=new THREE.BufferGeometry();q.setAttribute("position",new THREE.BufferAttribute(P,3));q.setIndex(ix);q.computeVertexNormals();const m=mesh(g,q,rub);m.frustumCulled=false;}
 // which way the ground falls: stones lie with it
 const free=(x,z,s)=>{if(!st)return true;for(const[k,c,w]of[["hole",HOLE,2.2],["door",DOOR,2.0]])if(st[k]>.9&&Math.abs(x-c)<w+.2-s*.3&&z>WZ-.4&&Y(x,z)<FL+.5)return false;return true;};
 const mat=o.mat||earth({c:"#FFFFFF",local:1,s:[.62,2.6,30],a:[.26,.28,.12],b:[.011,.030,0],tint:"#8E7753",tk:.30,sk:.30,flat:1,far:50});
 const zz=(x,u)=>{const h=crest(x);return lerp(faceZ(h)+1,faceZ(h)+h/TAL+(o.toe??1.6),u);};
 const m2=earth({c:"#FFFFFF",flat:1,local:1,s:[.55,2.2,30],a:[.30,.34,.12],b:[.008,.030,0],tint:"#8E7753",tk:.30,sk:.30,far:50});
 const S=(n,size,pw,seed,kinds,sink,fine)=>stones(g,{fine,n:Math.round(n*(o.dens||1)),x:[cx-H,cx+H],size,pw,seed,kinds,sink,mat:fine?m2:mat,z:zz,low:.8,y:Y,skip:(x,z,s)=>!free(x,z,s)||z<z0+.5||o.skip?.(x,z,s)});
 S(H*16,[.55,o.big??2.1],2.4,11,7,.02,1);S(H*52,[.22,.75],2.2,12,8,.10);S(H*110,[.08,.30],2,13,6,.16);
 // what lies at one's feet
 for(const[x,z,r,n,big]of o.chips||[]){const R=rng(77+n),K=[[],[],[],[]];for(let i=0;i<n;i++){const a=R()*6.283,q=r*Math.sqrt(R()),X=x+Math.cos(a)*q,Z=z+Math.sin(a)*q,s=(.012+R()*R()*R()*(big||.10));K[i&3].push({p:[X,Y(X,Z)+s*.16,Z],r:[R()*3,R()*6,R()*3],s,c:tone(R,1.05)});}K.forEach((L,i)=>many(g,broken(90+i,11+i),mat,L));}
 g.Y=Y;return g;}
// the back wall of a cut: old broken stone, laid by nobody, with a mouth left open. mouth(x,y) -> true where it is open
export function backWall(D,xc,o={}){const R=rng(o.seed||61),L=[[],[],[],[],[]],m=o.mat||earth({c:"#FFFFFF",local:1,s:[.62,2.4,30],a:[.28,.28,.10],b:[.012,.034,0],tint:"#8E7753",tk:.30,sk:.2,flat:1,far:40}),w=o.w||3.2,H_=o.h||3.4,put=[];
 // big ones first; a stone goes where none lies yet, the small ones fill what is left, all of them half in the wall and none in line with its neighbour
 for(const[n,s0,s1]of[[34,.62,1.0],[90,.34,.60],[260,.14,.32]])for(let k=0;k<n*9&&put.length<9999;k++){const s=lerp(s0,s1,R()),x=xc+(R()*2-1)*w,y=FL-.1+R()*H_;if(o.mouth?.(x,y,s))continue;if(Math.abs(x-xc)>2.3+(y-FL)*.75+.3)continue;if(put.some(q=>Math.hypot((q[0]-x)*.9,(q[1]-y)*1.15)<(q[2]+s)*.40))continue;put.push([x,y,s]);const a=.55+R()*.35;L[Math.floor(R()*5)].push({p:[x,y,WZ-(y-FL)*.143-.14*s-(R()*.22)*s],r:[(R()-.5)*.7,(R()-.5)*.9,(R()-.5)*1.2],s:[s*1.15,s*a*1.1,s*1.1],c:tone(R,.98)});}
 L.forEach((q,i)=>many(D,broken(70+i,20,{sq:5}),m,q));}
