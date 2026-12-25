// Faces that act. SALTED's people had no eyes and one fixed brow; these look, blink, frown and breathe.
// Everything is a pure function of the state passed in, so a pose never depends on the frame before it.
import {THREE,PI,TAU,clamp,lerp,V,rng,noise,mat,mesh,group,loft} from "/kit.js";
import {person,shell} from "/film/cast.js";
const S=(a,b,x)=>{const u=clamp((x-a)/(b-a));return u*u*(3-2*u);};
const EYE=.0200,EX=.0990,EY=.004,EZ=.0385;
function irisTex(col,seed){const c=document.createElement("canvas");c.width=c.height=256;const x=c.getContext("2d"),r=rng(seed);const g=x.createRadialGradient(128,128,20,128,128,126);g.addColorStop(0,col[0]);g.addColorStop(.62,col[1]);g.addColorStop(.90,col[2]);g.addColorStop(1,"#1A1410");x.fillStyle=g;x.fillRect(0,0,256,256);
 for(let i=0;i<220;i++){const a=r()*TAU,p=44+r()*10,q=p+20+r()*50;x.strokeStyle=r()<.5?"rgba(20,14,8,.30)":"rgba(255,240,210,.22)";x.lineWidth=1+r()*1.4;x.beginPath();x.moveTo(128+Math.cos(a)*p,128+Math.sin(a)*p);x.lineTo(128+Math.cos(a+.06*r())*q,128+Math.sin(a+.06*r())*q);x.stroke();}
 const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t;}
export const MEN={
 piccard:{coat:"#2F3B4C",vest:"#2F3B4C",trouser:"#23262B",hair:"#2A211B",neck:"#2F3B4C",iris:["#9A7A48","#5E4526","#2E2012"],skin:"#DDBE9E",long:1.06,brow:.0062,crop:.55,quiff:.9,part:.5,nohair:1,nose:1.0},
 walsh:{coat:"#8F8158",vest:"#8F8158",trouser:"#5E563E",hair:"#4A3524",neck:"#E6E0D2",iris:["#8FB0BE","#4F7484","#22343E"],skin:"#E2BD9A",long:.98,brow:.0056,crop:.30,quiff:.25,nohair:1,nose:1.12}};
// a 1960 man: the period coat loses its lapels, buttons and waistcoat, the head gains a working face
export function actor(parent,name,x=0,z=0,ry=0,o={}){
 const L={...MEN[name],...o},m=person(parent,"piccard",x,z,ry,{...L,hat:0,bald:0});m.L=L;m.name=name;
 for(const c of [...m.spine.children]){if(!c.isMesh)continue;const g=c.geometry,h=c.material.color.getHexString();if(g.type==="BoxGeometry"||(g.type==="SphereGeometry"&&g.parameters.radius<.02))c.visible=false;if(h==="d9cfbb"){c.material=c.material.clone();c.material.color.set(L.neck);}}
 for(const s of[m.left,m.right])s.elbow.traverse(q=>{if(q.isMesh&&q.material.color.getHexString()==="d9cfbb"){q.material=q.material.clone();q.material.color.set(L.neck);}});
 if(L.bust)for(const s of[m.left,m.right]){s.hip.visible=false;if(L.bust>1)s.elbow.visible=false;}
 const skin=m.head.children[0].material;skin.color.set(L.skin);skin.roughness=.58;m.skin=skin;m.head.scale.set(1.10,1.10*L.long,1.10);
 for(const c of m.head.children)if(c.isMesh&&c.geometry.type==="CapsuleGeometry"&&c.geometry.parameters.radius===.010)c.visible=false; // the old one-piece brow
 m.dress=()=>{const hc=new THREE.Color(L.hair).getHexString(),sc=skin.color.getHexString();m.head.traverse(q=>{const k=q.material;if(q.isMesh&&k?.isMeshStandardMaterial&&!k.userData.kind){const h=k.color.getHexString();if(k===skin||h===sc)k.userData.kind="skin";else if(h===hc)k.userData.kind="hair";else{k.userData.kind="none";k.userData.plain=1;}}});m.root.traverse(q=>{const k=q.material;if(!q.isMesh||!k?.isMeshStandardMaterial||k.userData.kind)return;k.userData.kind=k===skin?"skin":k.color.getHexString()===hc?"hair":k.metalness>.2?"metal":k.roughness>=.75?"cloth":k.roughness<.35?null:"rough";if(!k.userData.kind)k.userData.plain=1;});};
 const nose=m.head.children.find(c=>c.isMesh&&c.geometry.type==="SphereGeometry"&&Math.abs(c.scale.x-.020)<1e-6);if(nose)nose.visible=false;
 // a nose with a bridge, a tip and wings, lofted so the light runs down it
 const nz=mesh(m.head,loft([[-.050,0,0,.108],[-.049,.012,.013,.110],[-.041,.021,.0175,.114],[-.030,.0215,.0150,.115],[-.012,.0170,.0125,.112],[.010,.0125,.0122,.108],[.026,.009,.0150,.106],[.034,0,0,.106]],26),skin);nz.scale.set(1,1,L.nose||1);
 for(const s of[-1,1]){const q=mesh(m.head,new THREE.SphereGeometry(1,16,12),skin,.1165,-.0405,s*.0125);q.scale.set(.0125,.0085,.0075);}
 // short hair, cut for 1960
 const hm=mat(L.hair,.92),HL=a=>a<.95?lerp(.096,.088,S(.3,.95,a)):a<1.30?lerp(.088,-.012,S(.95,1.30,a)):a<1.85?lerp(-.012,-.020,S(1.3,1.85,a)):lerp(-.020,-.085,S(1.85,2.4,a));
 shell(m.head,hm,-.10,.153,(c,z,y)=>{const a=Math.abs(Math.atan2(z,c)),t=S(HL(a)-.004,HL(a)+.012,y);return t*(L.crop||.45)*(1+(L.quiff||0)*S(.09,.14,y)*S(-.2,.8,c+(L.part||0)*z));});
 const lidm=skin.clone();lidm.color.multiplyScalar(.93);const E=[],bm=mat(L.hair,.95),it=irisTex(L.iris,name.length*7);
 // sockets: a soft dark hollow, so the eye sits in the head and not on it
 for(const s of[-1,1]){const g=group(m.head,EX,EY,s*EZ);g.rotation.y=-s*.16;
  const ball=group(g);mesh(ball,new THREE.SphereGeometry(EYE,36,26),new THREE.MeshPhysicalMaterial({color:"#EDE6DA",roughness:.22,clearcoat:.8}));
  const cap=(r,th,mt)=>{const q=mesh(ball,new THREE.SphereGeometry(EYE*r,40,22,0,TAU,0,th),mt);q.rotation.z=-PI/2;q.castShadow=false;return q;};
  const ir=new THREE.SphereGeometry(EYE*1.010,40,22,0,TAU,0,.56),u=ir.attributes.uv,p=ir.attributes.position,k=EYE*1.010*Math.sin(.56);for(let i=0;i<p.count;i++)u.setXY(i,.5+p.getX(i)/k*.5,.5+p.getZ(i)/k*.5);
  const im=mesh(ball,ir,new THREE.MeshPhysicalMaterial({map:it,roughness:.08,clearcoat:1,emissiveMap:it,emissive:"#FFFFFF",emissiveIntensity:.05}));im.rotation.z=-PI/2;im.castShadow=false;
  const pu=cap(1.026,.30,new THREE.MeshPhysicalMaterial({color:"#050403",roughness:.05,clearcoat:1}));
  const hi=mesh(g,new THREE.SphereGeometry(EYE*.115,10,8),new THREE.MeshBasicMaterial({color:"#FFFFFF"}),EYE*.97,EYE*.36,-EYE*.26);hi.castShadow=false;
  const up=mesh(g,new THREE.SphereGeometry(EYE*1.105,34,18,0,TAU,0,PI/2),lidm),lo=mesh(g,new THREE.SphereGeometry(EYE*1.09,34,18,0,TAU,PI/2,PI/2),lidm);up.material.side=THREE.DoubleSide;
  const brow=group(m.head,.1185,.0375,s*EZ);const bb=mesh(brow,new THREE.CapsuleGeometry(L.brow,.032,6,14),bm);bb.rotation.x=PI/2;bb.scale.set(.62,1,1);
  E.push({s,g,ball,pu,hi,up,lo,brow});}
 // mouth: one soft ring of lip round a dark opening, reshaped every frame
 const mo=group(m.head,.1205,-.0700,0),dark=mesh(mo,new THREE.SphereGeometry(1,28,18),mat("#2A100E",.9)),RN=44,TN=10,lg=new THREE.BufferGeometry(),li=[];for(let i=0;i<RN;i++)for(let k=0;k<TN;k++){const a=i*TN+k,b=((i+1)%RN)*TN+k,c=i*TN+(k+1)%TN,d=((i+1)%RN)*TN+(k+1)%TN;li.push(a,b,c,c,b,d);}lg.setAttribute("position",new THREE.Float32BufferAttribute(new Float32Array(RN*TN*3),3));lg.setIndex(li);
 const lip=mesh(mo,lg,mat("#B4806C",.58));lip.material.side=THREE.DoubleSide;lip.frustumCulled=false;
 m.face={E,mo,dark,lip,RN,TN};face(m,{});m.dress();return m;}
// lid 0 shut, .78 at rest, 1 wide. brow in millimetres up, tilt + worried / - angry. eyes yaw + to his left, pitch + up
export function face(m,o){const F=m.face,L=o.lid??.78,shut=o.shut??0;for(const e of F.E){
  const yaw=clamp(o.yaw||0,-.46,.46),pit=clamp(o.pitch||0,-.45,.45);e.ball.rotation.set(0,yaw+e.s*.175,pit,"YXZ");e.pu.scale.set(1,o.pupil??1,o.pupil??1);e.pu.scale.set(o.pupil??1,1,o.pupil??1);
  const op=lerp(L,0,shut);e.up.rotation.z=lerp(-.30,.86,op)+pit*.42*op;e.lo.rotation.z=lerp(-.02,-.52,clamp(L*1.05)*(1-shut*.45))+pit*.20;e.hi.visible=op>.25;
  const up=(o.brow||0)+(e.s<0?(o.browR||0):(o.browL||0));e.brow.position.y=.0385+up*.001;e.brow.position.x=.1185-Math.max(0,up)*.00022;e.brow.rotation.x=e.s*(o.tilt||0)+e.s*-.10;}
 const j=o.jaw||0,w=(o.wide??1)*(1-.16*j),A=.0195*w,B=.0004+.0131*j,p=F.lip.geometry.attributes.position,cur=o.curl??lerp(-.12,-.55,Math.min(1,j*3));
 for(let i=0;i<F.RN;i++){const a=TAU*i/F.RN,cz=Math.cos(a)*A,cy=Math.sin(a)*B,bend=cur*cz*cz*14,dep=-cz*cz*9.5,tr=(Math.sin(a)>0?.0030:.0042)*(1-.62*Math.abs(Math.cos(a))**3);for(let k=0;k<F.TN;k++){const q=TAU*k/F.TN,r=Math.cos(q)*tr;p.setXYZ(i*F.TN+k,dep+Math.sin(q)*tr*.9+.001,cy+Math.sin(a)*r*1.0+bend+(Math.sin(a)>=0?1:-1)*.0018*Math.abs(Math.sin(a))**.5,cz+Math.cos(a)*r*.6);}}
 p.needsUpdate=true;F.lip.geometry.computeVertexNormals();F.dark.scale.set(.0045,j>.02?B+.0008:.0004,A*.90);F.dark.position.set(-.0030,-.0002,0);F.mo.position.y=-.0700-(o.press||0)*.001-.004*j;F.mo.rotation.set(o.skew||0,0,-.14);}
// fixed per name: a blink every 2.6 to 5 s, .16 s long
export function blink(t,seed){const r=rng(seed*977+13);let a=r()*2.2+.6;while(a<t+.2){const u=(t-a)/.17;if(u>=0&&u<=1)return Math.sin(PI*u)**.6;a+=2.6+2.4*r();}return 0;}
// keys: [[time, value(s)...], ...]. Eyes jump in about three frames and then rest; d sets how long a move takes.
export function keyed(t,K,d=.13){let v=K[0].slice(1);for(let i=1;i<K.length;i++){const k=S(K[i][0],K[i][0]+(K[i].d||d),t);if(k<=0)break;v=v.map((q,j)=>lerp(q,K[i][j+1],k));}return v;}
