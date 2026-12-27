// ROUGH, for blocking only: the gap under the slab from both sides (key shots 2 and 5). Nothing here is finished or part of the film.
// To see it: copy studio/scene3d/ to a scratch folder, put this beside film.js, add gap:"gap" to MOD, and make a beat {set:"gap"} with cam=gap or cam=gapin.
import {THREE,PI,clamp,lerp,V,mat,mesh,group,loft,rng} from "/kit.js";
import {cam,dolly} from "/film/cams.js";
import {actor,face} from "/film/face.js";
import {person,hand} from "/film/cast.js";
export function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.03;D.background=new THREE.Color("#050403");
 const W=1.07,H=1.22,st=mat("#5A5650",.34,0,{userData:{plain:1}}),sl=mat("#6B645B",.42,0,{userData:{plain:1}}),GAP=.36;
 // passage along z; slab at z=0, viewer side z>0
 for(const z of[2.2,-2.4]){const L=4;mesh(D,new THREE.BoxGeometry(W+1,.2,L),st,0,-.1,z);mesh(D,new THREE.BoxGeometry(W+1,.2,L),st,0,H+.1,z);for(const s of[-1,1])mesh(D,new THREE.BoxGeometry(.4,H,L-(z<0?.0:.0)),st,s*(W/2+.2),H/2,z);}
 mesh(D,new THREE.BoxGeometry(W+1,.2,1),st,0,-.1,0);
 mesh(D,new THREE.BoxGeometry(1.52,1.83,.38),sl,0,GAP+.915,0);
 for(const s of[-1,1])mesh(D,new THREE.BoxGeometry(.15,GAP,.24),st,s*(W/2+.10),GAP/2,0);
 const m=person(D,"man",0,0,0,{coat:"#2A2D33",vest:"#D8CFBC",trouser:"#3A3A3E",hat:0,hair:"#1C1512",beard:1.2});m.root.scale.setScalar(1.105);m.root.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(V(0,-1,0),V(0,0,-1),V(1,0,0)));m.root.position.set(-.14,.235,1.98);
 m.spine.rotation.set(0,0,.10);m.head.rotation.set(0,.0,.9);for(const l of[m.left,m.right]){l.arm.rotation.set(l.s*.5,0,2.3);l.elbow.rotation.set(0,0,.9);l.hip.rotation.set(0,0,.15);l.knee.rotation.set(0,0,-.35);}
 const wh=mat("#D8CFBC",.95,0,{userData:{kind:"felt"}}),tg=group(m.head,-.02,.08,0);for(let i=0;i<7;i++){const q=mesh(tg,new THREE.TorusGeometry(.105+.022*Math.sin(i*.55+.3),.042,12,44),wh,0,-.03+.026*i,0);q.rotation.set(PI/2+.22*(i%2?1:-1),.12*(i%3-1),0);}const tp=mesh(tg,new THREE.SphereGeometry(.125,30,20),wh,0,.10,0);tp.scale.y=.8;
 const lamp=new THREE.PointLight("#FFC27A",1.6,4,1.6);lamp.position.set(-.45,.95,1.1);D.add(lamp);
 const c=group(D,.28,0,-.42);mesh(c,new THREE.CylinderGeometry(.014,.016,.15,16),mat("#E8DCC0",.6),0,.075,0);const fl=mesh(c,new THREE.SphereGeometry(1,16,12),new THREE.MeshBasicMaterial({color:new THREE.Color("#FFC070").multiplyScalar(4)}),0,.18,0);fl.scale.set(.011,.026,.011);fl.castShadow=false;const cl=new THREE.PointLight("#FFB45E",3.2,5,1.6);cl.position.set(0,.19,0);cl.castShadow=true;cl.shadow.bias=-.002;c.add(cl);
 return{scene:D,draw(s){const q=s.cam;if(q==="gap"){const f=dolly([.30,.50,1.75],[.30,.50,1.73],[.06,.36,0],[.06,.36,0],40,s,.002);return{focus:f,ap:2,ex:1.3,vig:.6,bloom:.6,ao:.9,aoR:.15};}
  if(q==="gaphigh"){const f=dolly([.18,.80,1.95],[.18,.80,1.93],[.04,.36,0],[.04,.36,0],36,s,.002);return{focus:f,ap:2,ex:1.3,vig:.6,bloom:.6,ao:.9,aoR:.15};}
  const f=dolly([-.18,.16,-1.55],[-.18,.16,-1.53],[.02,.24,.2],[.02,.24,.2],34,s,.002);return{focus:f-.1,ap:3,ex:1.2,vig:.6,bloom:.6,ao:.9,aoR:.15};}};}
