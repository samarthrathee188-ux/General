// Shot 68, repair 1: a stage in London, 1803. He wears an iron frame, and eleven people stand and sit on it (sources.md T5). Four stand on the lower bar, four sit on the upper one, three stand behind them: 4, 4, 3.
// +x is towards us, his right is +z. Clothes as at the fair (fair3.js).
import {THREE,V,clamp,lerp,noise,rng,mesh,group} from "/kit.js";
import {fairman,giant,GI} from "/film/fair3.js";
import {build,solve} from "/film/rig.js";
import {POSE} from "/film/folk1818.js";
import {HIT} from "/film/hits.js";
const PI=Math.PI,io=u=>{u=clamp(u);return u*u*(3-2*u);},mixv=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));
const ROLL=HIT["68 a drum roll"],OFF=HIT["68 it breaks off"],LO=.20,UP=2.14;
export function stage(D){const PL=group(D),iron=new THREE.MeshStandardMaterial({color:"#54524F",roughness:.42,metalness:.7});iron.userData.plain=1;
 const bar=(a,b,r=.020)=>{const A=V(...a),B=V(...b),d=B.clone().sub(A),q=mesh(PL,new THREE.BoxGeometry(r*2,d.length()+r*2,r*2),iron);q.position.copy(A).lerp(B,.5);q.quaternion.setFromUnitVectors(V(0,1,0),d.normalize());return q;};
 const X=-.14,E=1.46;bar([X,UP,-E],[X,UP,E],.026);bar([X,LO,-E],[X,LO,-.34],.026);bar([X,LO,.34],[X,LO,E],.026);bar([X+.02,1.655,-.42],[X+.02,1.655,.42],.026);for(const s of[-1,1]){for(const z of[.40,.91,E])bar([X,LO,s*z],[X,UP,s*z],.016);bar([X,1.66,s*.42],[X,UP,s*.91],.013);bar([X,1.0,s*.40],[X,LO,s*.91],.013);}
 // the men on it. z, kind, height, colours
 const C=[["#5A4632","#2E2A2C","#B9AE98"],["#2E3A4C","#4A443C","#CFC6B0"],["#3F4A36","#6A5A44","#CFC6B0"],["#6A3A30","#2E2A2C","#D8D2C4"],["#6E6250","#3A3A44","#B9AE98"],["#2A2A30","#8A7A5A","#CFC6B0"],["#7A6238","#33302E","#D8D2C4"],["#37505A","#5A4A38","#CFC6B0"],["#4A3040","#6A6458","#D8D2C4"],["#8A7654","#2E2A2C","#B9AE98"],["#3A4434","#4A443C","#CFC6B0"]],VS=["#8A7A5A","#7A2C2A","#A8843A","#C9BFA6"];
 const L=[];for(const s of[1,-1])for(const z of[.655,1.185])L.push({k:"low",z:s*z,s});for(const s of[1,-1])for(const z of[.34,.91])L.push({k:"sit",z:s*z,s});for(const z of[0,.62,-.62])L.push({k:"top",z,s:Math.sign(z)});
 const R=rng(23);L.forEach((q,i)=>{const h=(q.k==="top"?1.60:1.56)+.13*R(),B=build(h),n=h/1.72,low=q.k==="low",sit=q.k==="sit",top=q.k==="top",x=top?X-.03:low?X+.06:X+.03,y=low?LO+.03:UP+.03,ph=R()*6.3,yaw=PI/2+(R()-.5)*.22,lk=(R()-.5)*.5,late=R()*.09;
  // e +1: his right hand, towards +z
  const pose=t=>{const sw=.006*Math.sin(t*1.9+ph),up=io((t-OFF+.10-late)/.22),z=q.z,H=y+(sit?.10:.90*n),sh=H+.50*n,
    rest=e=>low?[X+.06,1.14+.05*Math.sin(ph),(e>0?1:-1)*.0+(Math.abs(z)<.9?(e*q.s>0?.91:.40):(e*q.s>0?E:.91))*q.s]:sit?[x+.02,UP+.055,z+e*.205]:[x+.16,sh-.17,z+e*(z===0?.47:e===q.s?.27:.36)],
    hi=e=>[x+.14,sh+.50*n,z+e*(top?.36:.22)],raise=e=>top?1:sit?(e===q.s?1:0):(Math.abs(z)>.9&&e===q.s?1:0);
   const p={pel:[x+sw*.5,H,z+sw],rot:[yaw,sit?-.04:.02,sw*2],sp:[.05-.05*up,0,0],hd:[lk*(1-.6*up),.06+.10*up,sw*3],br:.004*Math.sin(t*2+ph)};
   for(const[S,e]of[["R",1],["L",-1]]){const u=up*raise(e);p["a"+S]=sit?[x+.37,UP-.40*n,z+e*.085]:[x+.01,y+.085,z+e*.085];p["k"+S]=sit?[1,.25,e*.05]:[1,0,e*.15];p["t"+S]=sit?[1,-.35,e*.2]:[1,-.12,e*.25];p["w"+S]=mixv(rest(e),hi(e),u);p["e"+S]=mixv([-.5,-.7,e],[0,.1,e],u);p["d"+S]=mixv(top?[.4,-.1,e*.9]:[.8,low?.1:-.6,e*.1],[.05,1,e*.15],u);p["b"+S]=mixv([0,1,0],[-1,0,0],u);}
   return p;};
  const c=C[i],M=fairman(PL,solve(B,pose(390)),{coat:c[0],breech:c[1],sock:c[2],vest:VS[i%4],neck:i%3?"#D8D2C4":"#7A2C2A",face:i%2?"smithA":"smithB",R:.90+.14*R(),cell:.0125,hcell:.0042,smile:1.2,jaw:.25});q.go=t=>{const P=solve(B,pose(t));M.pose(P,P,{R:POSE.grip,L:POSE.grip});};});
 // the giant under it: he rises from bent knees while the drum rolls
 const lift=t=>.115*io((t-ROLL-.08)/(OFF-ROLL-.25)),gp=t=>{const l=lift(t),tr=(t>ROLL&&t<OFF?.0022:.0006);return{pel:[0,.895+l+tr*Math.sin(t*61),0],rot:[PI/2,.03,0],sp:[.04,0,0],hd:[0,-.04+.03*io((t-OFF)/.2),0],wR:[.06,1.05+l,.40],wL:[.06,1.05+l,-.40],eR:[-.4,-.4,1],eL:[-.4,-.4,-1],dR:[.3,.2,-.9],dL:[.3,.2,.9],bR:[1,0,.3],bL:[1,0,-.3],aR:[-.02,.10,.23],aL:[-.02,.10,-.23],kR:[1,0,.45],kL:[1,0,-.45],tR:[1,-.1,.5],tL:[1,-.1,-.5],br:.008*Math.sin(t*2)};};
 const G=giant(D,solve(GI,gp(392)),{cell:.0105,hcell:.0030,lid:.6,dark:.85,hdark:.85});
 // boards, footlights behind a low tin rim, a dark red curtain, heads of the front row
 const wd=new THREE.MeshStandardMaterial({color:"#3A2A1C",roughness:.8});wd.userData.kind="wood";mesh(D,new THREE.BoxGeometry(5,.2,14),wd,-.6,-.10,0);
 const cg=new THREE.PlaneGeometry(16,8,260,1),cp=cg.attributes.position;for(let i=0;i<cp.count;i++){const a=cp.getX(i);cp.setZ(i,.16*Math.sin(a*5.2+.9*Math.sin(a*1.3))+.05*Math.sin(a*13));}cg.computeVertexNormals();const cm=new THREE.MeshStandardMaterial({color:"#5A1C18",roughness:.95,side:THREE.DoubleSide});cm.userData.kind="felt";const cu=mesh(D,cg,cm,-2.6,3.6,0);cu.rotation.y=PI/2;
 const fl=[],fm=new THREE.MeshBasicMaterial({color:new THREE.Color("#FFD9A0").multiplyScalar(2.4)}),tin=new THREE.MeshStandardMaterial({color:"#1C1713",roughness:.7});for(let i=0;i<11;i++){const z=(i-5)*.62,f=new THREE.Mesh(new THREE.SphereGeometry(.026,10,8),fm);f.scale.y=1.9;f.position.set(1.62,.075,z);D.add(f);fl.push(f);const q=mesh(D,new THREE.CylinderGeometry(.085,.085,.10,14,1,true,-PI*.5,PI),tin,1.66,.03,z);q.material.side=THREE.DoubleSide;}
 const ls=[-1.9,0,1.9].map((z,i)=>{const l=new THREE.SpotLight("#FFDCA8",13,11,1.1,.7,1.25);l.position.set(2.6,.25,z*1.1);l.target.position.set(-.1,2.1,z*.35);if(i===1){l.castShadow=true;l.shadow.mapSize.set(2048,2048);l.shadow.bias=-.0008;l.shadow.normalBias=.012;l.shadow.radius=5;l.shadow.camera.near=.4;}D.add(l,l.target);return l;});
 const rim=[[-2.1,4.4,2.6],[-2.1,4.4,-2.6]].map(p=>{const l=new THREE.DirectionalLight("#FFE0B0",1.5);l.position.set(...p);l.target.position.set(0,1.8,0);D.add(l,l.target);return l;});D.add(new THREE.HemisphereLight("#FFE0B8","#3A2A1C",.22));
 const bk=new THREE.MeshBasicMaterial({color:"#040302"});for(let i=0;i<9;i++){const z=(i-4)*.56+(R()-.5)*.16,x=3.5+R()*.3,y=-.10+R()*.10,h=mesh(D,new THREE.SphereGeometry(.115,20,16),bk,x,y,z);h.scale.y=1.2;h.castShadow=false;const s=mesh(D,new THREE.SphereGeometry(.24,20,12),bk,x,y-.34,z);s.scale.y=.75;s.castShadow=false;if(i%3===0){const a=mesh(D,new THREE.CylinderGeometry(.105,.10,.20,20),bk,x,y+.16,z),b=mesh(D,new THREE.CylinderGeometry(.17,.17,.014,24),bk,x,y+.07,z);a.castShadow=b.castShadow=false;}}
 return t=>{const l=lift(t);PL.position.set(0,l-.115,0);PL.rotation.set(.004*Math.sin(t*1.7)*(1-io((t-OFF)/.2)),0,.003*Math.sin(t*2.3));L.forEach(q=>q.go(t));const P=solve(GI,gp(t));G.pose(P,P,{R:POSE.grip,L:POSE.grip},null,0);const f=1+.05*Math.sin(t*11)+.03*Math.sin(t*23);ls.forEach((q,i)=>q.intensity=13*(1+(f-1)*(i-1||.6)));fl.forEach((m,i)=>m.scale.y=1.9+.25*Math.sin(t*13+i*2.1));};}
