// FINGERS: a hand (palm.js) that opens, shuts, pinches and is pressed by what it holds. Found once, carried by its twenty bones, laid on its true shape again in every pose:
// so a fist has knuckles and not square corners, and the skin of the palm goes flat under a coin.
//   const h=skinHand(parent,POSE.offer,1,{...}); h.to(pose,[press,...]); h.set(wrist,direction,back)
import {THREE,clamp,lerp,group} from "/kit.js";
import {flesh} from "/film/clay.js";
import {bones,handField,handPaint,POSE,blendPose} from "/film/palm.js";
import {handFrame} from "/film/folk1818.js";
import {skin} from "/film/rig.js";
// the hand's own skeleton: the palm, four fingers and a thumb of three bones each
const HB={palm:[]};for(let i=0;i<4;i++){HB[`f${i}0`]=["palm",`f${i}_0`,`f${i}_1`];HB[`f${i}1`]=[`f${i}0`,`f${i}_1`,`f${i}_2`];HB[`f${i}2`]=[`f${i}1`,`f${i}_2`,`f${i}_3`];}HB.t0=["palm","t_0","t_1"];HB.t1=["t0","t_1","t_2"];HB.t2=["t1","t_2","t_3"];
const pack=(p,s,o)=>{const B=bones(p,s),J={palm:[0,0,0]};B.F.forEach((f,i)=>f.forEach((v,k)=>J[`f${i}_${k}`]=v));B.T.forEach((v,k)=>J[`t_${k}`]=v);return{J,Q:{palm:new THREE.Quaternion()},p:{pose:p,s,o}};};
// which bone every shape of handField hangs on, in the order in which it writes them
const tag=P=>{const G=handField(P.p.pose,P.p.s,P.p.o).F.groups;for(let i=0;i<4;i++){const q=G[i].s,f=k=>`f${i}${k}`;[0,1,2].forEach(k=>q[k].bn=f(k));let n=3;for(const k of[1,2]){q[n++].bn=[f(k-1),f(k)];q[n++].bn=[f(k-1),f(k)];q[n-1].mid=1;}for(let k=0;k<3;k++)q[n++].bn=f(k);q[n].bn=f(2);}
 G[4].s.forEach((q,k)=>q.bn=k<3?`t${k}`:"t2");G[5].s.forEach((q,k)=>{q.bn="palm";if(k===4)q.bn="t0";if(k>=6&&k<22&&(k-6)%4===2)q.bn=["palm",`f${(k-6)>>2}0`];});return G;};
export function skinHand(parent,p0,s=1,o={}){const P0=pack(p0,s,o),H=handField(p0,s,o),G=group(parent),press=[];
 // what lies on the skin: a disc (c its under side, n the way out of the hand, r its size, k how steeply the flesh rises round it). The flesh ends where it begins
 const hit=v=>{for(const q of press){const x=v[0]-q.c[0],y=v[1]-q.c[1],z=v[2]-q.c[2],h=x*q.n[0]+y*q.n[1]+z*q.n[2];if(h<-.012||h>.012)continue;const a=x-h*q.n[0],b=y-h*q.n[1],c=z-h*q.n[2],e=Math.max(0,Math.hypot(a,b,c)-q.r),m=(q.k||60)*e*e-.00015;if(h>m){const d=(m-h);v[0]+=d*q.n[0];v[1]+=d*q.n[1];v[2]+=d*q.n[2];}else if(e>0&&e<.006&&h>m-.004){const d=(q.up??.0006)*Math.sin(Math.min(1,e/.006)*3.1416);v[0]+=d*q.n[0];v[1]+=d*q.n[1];v[2]+=d*q.n[2];}}};
 const m=skin(G,P0,tag,{bones:HB,reach:.014,step:.005,its:8,cell:o.cell||.0014,pad:.006,ao:[.003,.008,.018],paint:handPaint(H,o),disp:H.F.disp?(x,y,z,d)=>H.F.disp(x,y,z,d):null,mat:flesh({vc:true,rough:o.rough??.48,w:o.w}),sig:.0035,even:12,hit:[hit]});
 if(o.scale)G.scale.setScalar(o.scale);G.H=H;G.m=m;G.to=(p,pr=[])=>{press.length=0;press.push(...pr);m.pose(pack(p,s,o));return G;};G.set=(w,d,b)=>handFrame(G,w,d,b);return G;}
// thumb and first finger (and the second one behind it) meet on something th thick. Found by walking downhill from a likely pose; the same every time
export function pinch(th=.0012,s=1,o={}){const st=o.from||{f:[[.75,.75,.35],[.95,.85,.45],[1.10,1.0,.55],[1.18,1.05,.55]],th:[.95,.62,.20,.25],sp:[-.02,0,.03,.07]};let p=JSON.parse(JSON.stringify(st));const pad=(p)=>{const B=bones(p,1),v=a=>new THREE.Vector3(...a);const J=B.F[0],d=v(J[3]).sub(v(J[2])).normalize(),x=new THREE.Vector3(1,0,0);x.addScaledVector(d,-x.dot(d)).normalize();const z=x.clone().cross(d).normalize(),I=v(J[2]).lerp(v(J[3]),.66).addScaledVector(z,-.0090);const T=B.T,e=v(T[3]).sub(v(T[2])).normalize(),c=v(T[2]).lerp(v(T[3]),.66);return{I,iz:z,id:d,c,e};};
 const cost=p=>{const{I,iz,id,c,e}=pad(p),to=I.clone().sub(c),l=to.length(),n=to.clone().normalize();const gap=l-(.0108+th);return(gap*900)**2+(n.dot(e)*2.2)**2*3+((1-n.dot(iz))*2)**2+((1-Math.max(-1,Math.min(1,e.dot(id))))*.55)**2+["f0","th"].reduce((a,k)=>{const u=k==="f0"?p.f[0]:p.th,w=k==="f0"?st.f[0]:st.th;return a+u.reduce((b,v,i)=>b+((v-w[i])*.35)**2,0);},0);};
 let best=cost(p),h=.12;for(let it=0;it<260;it++){let moved=false;for(const[a,i]of[["f",0],["f",1],["f",2],["th",0],["th",1],["th",2],["th",3]])for(const g of[-1,1]){const q=a==="f"?p.f[0]:p.th,was=q[i];q[i]+=g*h;if(a==="f"&&q[i]<0){q[i]=was;continue;}const c=cost(p);if(c<best){best=c;moved=true;}else q[i]=was;}if(!moved)h*=.6;if(h<1e-4)break;}
 const g=pad(p),n=g.I.clone().sub(g.c).normalize(),mid=g.I.clone().addScaledVector(n,-th/2);p.nail=[-n.x*s,-n.y,-n.z];p.cost=best;p.at=[mid.x*s,mid.y,mid.z];p.n=[n.x*s,n.y,n.z];const f=g.id.clone().add(g.e).normalize();f.addScaledVector(n,-f.dot(n)).normalize();p.fwd=[f.x*s,f.y,f.z];return p;}
export {POSE,blendPose};
