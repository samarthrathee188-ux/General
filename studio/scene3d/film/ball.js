// Inside the steel ball: two metres across (W2), two men, one hatch, and whatever is outside the window.
// The fittings are invented and every shot is labelled a reconstruction. Sources give no plan of the cabin.
import {THREE,PI,TAU,clamp,lerp,ease,V,rng,noise,fbm,mat,mesh,group,scatter} from "/kit.js";
import {cam,dolly} from "/film/cams.js";
import {sit,hand,head} from "/film/cast.js";
import {actor,face,blink,keyed} from "/film/face.js";
import {F,text} from "/film/type.js";
const DC1=new THREE.Color("#3FB4C0"),DC2=new THREE.Color("#123A6A");
const S=(a,b,x)=>{const u=clamp((x-a)/(b-a));return u*u*(3-2*u);},R=1.04,C=V(0,1.0,0);
function steel(){const c=document.createElement("canvas");c.width=2048;c.height=1024;const x=c.getContext("2d"),r=rng(31);x.fillStyle="#76817C";x.fillRect(0,0,2048,1024);
 for(let i=0;i<5200;i++){const a=r();x.fillStyle=a<.5?`rgba(30,38,38,${.03+.07*r()})`:`rgba(200,214,204,${.02+.05*r()})`;const s=2+r()*26;x.beginPath();x.ellipse(r()*2048,r()*1024,s,s*(.2+.6*r()),r()*3,0,TAU);x.fill();}
 for(let i=0;i<150;i++){const X=r()*2048,Y=300+r()*520,w=2+r()*9;x.fillStyle="rgba(60,40,28,.55)";x.beginPath();x.ellipse(X,Y,w,w*.6,r()*3,0,TAU);x.fill();const g=x.createLinearGradient(0,Y,0,Y+70+r()*120);g.addColorStop(0,"rgba(88,52,30,.42)");g.addColorStop(1,"rgba(88,52,30,0)");x.fillStyle=g;x.fillRect(X-w*.35,Y,w*.7,190);}
 x.strokeStyle="rgba(24,30,30,.75)";x.lineWidth=5;for(const Y of[262,512,770]){x.beginPath();x.moveTo(0,Y);x.lineTo(2048,Y);x.stroke();}for(let i=0;i<8;i++){x.beginPath();x.moveTo(i*256+(i%2)*40,262);x.lineTo(i*256+(i%2)*40,770);x.stroke();}
 for(const Y of[240,284,490,534,748,792])for(let X=12;X<2048;X+=43){const g=x.createRadialGradient(X-2,Y-2,1,X,Y,8);g.addColorStop(0,"#B4BDB6");g.addColorStop(.7,"#5A6460");g.addColorStop(1,"rgba(20,26,26,.2)");x.fillStyle=g;x.beginPath();x.arc(X,Y,8,0,TAU);x.fill();}
 const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t;}
// a round instrument. v 0..1 sweeps the needle through 270 degrees
export function dial(parent,rad,o={}){const c=document.createElement("canvas");c.width=c.height=512;const x=c.getContext("2d");x.fillStyle=o.face||"#E9DFC0";x.beginPath();x.arc(256,256,256,0,TAU);x.fill();x.strokeStyle=x.fillStyle="#1A1612";const N=o.n||8;x.textAlign="center";x.textBaseline="middle";
 for(let i=0;i<=N*5;i++){const a=PI*.75+PI*1.5*i/(N*5),b=i%5===0;x.lineWidth=b?9:4;x.beginPath();x.moveTo(256+Math.cos(a)*(b?182:204),256+Math.sin(a)*(b?182:204));x.lineTo(256+Math.cos(a)*230,256+Math.sin(a)*230);x.stroke();if(b&&o.label!==0){x.font="700 40px Inter,sans-serif";x.fillText(String((o.from||0)+(o.step??1)*i/5),256+Math.cos(a)*146,256+Math.sin(a)*146);}}
 if(o.name){x.font="700 32px Inter,sans-serif";x.fillText(o.name,256,352);}if(o.red){x.strokeStyle="#C8202A";x.lineWidth=20;x.beginPath();x.arc(256,256,216,PI*(.75+1.5*o.red[0]),PI*(.75+1.5*o.red[1]));x.stroke();}
 const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;const G=group(parent),rm=mat("#2A3030",.4,.75);
 const fm=new THREE.MeshStandardMaterial({map:t,roughness:.5,emissiveMap:t,emissive:"#FFD9A0",emissiveIntensity:o.lit??.32});mesh(G,new THREE.CircleGeometry(rad,56),fm,0,0,.004).castShadow=false;mesh(G,new THREE.TorusGeometry(rad*1.04,rad*.10,16,60),rm,0,0,.006);
 const h=group(G,0,0,.012),nd=mesh(h,new THREE.BoxGeometry(rad*.86,rad*.045,.003),mat("#C8202A",.5),rad*.30,0,0);mesh(h,new THREE.CylinderGeometry(rad*.09,rad*.09,.008,20),rm).rotation.x=PI/2;nd.castShadow=false;
 for(let i=0;i<4;i++){const a=PI/4+i*PI/2,b=mesh(G,new THREE.CylinderGeometry(rad*.055,rad*.055,.014,6),rm,Math.cos(a)*rad*1.17,Math.sin(a)*rad*1.17,0);b.rotation.x=PI/2;}
 return{root:G,mat:fm,set(v){h.rotation.z=-(PI*.75+PI*1.5*v);}};}
// az 0 is the back wall, + to the right of picture; el up. Things sit on the wall and face the middle.
const on=(o,az,el,d=.03)=>{const r=R-d;o.position.set(C.x+r*Math.sin(az)*Math.cos(el),C.y+r*Math.sin(el),C.z-r*Math.cos(az)*Math.cos(el));o.lookAt(C);return o;};
export function cabin(D){
 const U={},wt=steel(),wall=mesh(D,new THREE.SphereGeometry(R,110,80),new THREE.MeshStandardMaterial({map:wt,bumpMap:wt,bumpScale:1.6,color:"#9BA6A2",roughness:.42,metalness:.45,side:THREE.BackSide}),C.x,C.y,C.z);wall.castShadow=false;wall.rotation.y=PI/2;
 const dk=mat("#2B3232",.5,.6),gn=mat("#5D6B5A",.6,.3),bk=mat("#161A1A",.7,.3),cu=mat("#A5673A",.38,.8),cl=mat("#6B5B44",.95);
 mesh(D,new THREE.CylinderGeometry(.62,.55,.05,48),mat("#3A3F3C",.85,.2),0,.12,0);
 for(const s of[-1,1]){const p=mesh(D,new THREE.BoxGeometry(.40,.10,.40),cl,s*.27,.38,-.20);p.rotation.y=-s*.10;mesh(D,new THREE.BoxGeometry(.34,.24,.34),dk,s*.27,.24,-.20);}
 // the instrument board, behind and between them
 const bd=on(group(D),0,.06,.10);mesh(bd,new THREE.BoxGeometry(.62,.34,.05),gn,0,0,-.03);U.d=[];for(const[x,y,r,o]of[[0,.03,.095,{n:8,step:5,name:"DEPTH",lit:.55}],[-.20,.08,.050,{n:5,name:"AMPS"}],[.20,.08,.050,{n:5,step:2,name:"VOLTS"}],[-.20,-.06,.050,{n:6,step:5,name:"O2",red:[0,.2]}],[.20,-.06,.050,{n:4,step:10,name:"TEMP"}]]){const q=dial(bd,r,o);q.root.position.set(x,y,.0);U.d.push(q);}
 for(let i=0;i<7;i++){const q=mesh(bd,new THREE.CylinderGeometry(.007,.009,.035,10),dk,-.10+i*.034,-.115,.012);q.rotation.x=PI/2-.5+(i%3?0:1.0);}
 U.lamps=[];for(const[az,el,c]of[[-.62,.34,"#FFB24A"],[-.54,.34,"#6FD08A"],[.66,.30,"#6FD08A"],[.74,.30,"#FFB24A"]]){const q=on(group(D),az,el,.06),l=mesh(q,new THREE.SphereGeometry(.011,14,10),new THREE.MeshBasicMaterial({color:c}));l.castShadow=false;U.lamps.push(l);}
 // hatch, pipes, boxes, bottles, a coil of hose
 const ht=on(group(D),.0,.92,.03);U.hatch=ht;mesh(ht,new THREE.CylinderGeometry(.30,.33,.07,56),gn).rotation.x=PI/2;mesh(ht,new THREE.TorusGeometry(.315,.022,14,64),dk,0,0,.03);for(let i=0;i<12;i++){const a=TAU*i/12,b=mesh(ht,new THREE.CylinderGeometry(.015,.015,.03,6),dk,Math.cos(a)*.262,Math.sin(a)*.262,.045);b.rotation.x=PI/2;}
 mesh(ht,new THREE.TorusGeometry(.12,.011,12,48),mat("#B5342C",.45,.3),0,0,.09);for(let i=0;i<4;i++){const q=mesh(ht,new THREE.CylinderGeometry(.007,.007,.24,8),mat("#B5342C",.45,.3),0,0,.088);q.rotation.z=i*PI/4;}
 const pipe=(pts,r,m)=>mesh(D,new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(([az,el,d])=>{const g=on(new THREE.Object3D(),az,el,d||.05);return g.position.clone();})),70,r,10),m);
 pipe([[-1.5,.10],[-1.1,.16],[-.72,.16],[-.60,.40],[-.42,.62]],.014,cu);pipe([[-1.5,.02],[-1.0,.05],[-.62,.04],[-.44,.0]],.010,dk);pipe([[1.5,.30],[1.05,.36],[.7,.52],[.46,.72]],.018,dk);pipe([[1.5,-.05],[1.1,-.02],[.75,.06],[.46,.02]],.012,cu);pipe([[1.4,-.30],[1.0,-.22],[.60,-.26],[.2,-.34],[-.3,-.36],[-.8,-.28],[-1.3,-.34]],.016,bk);
 const bx=(az,el,w,h,d,m)=>{const g=on(group(D),az,el,.03+d/2);mesh(g,new THREE.BoxGeometry(w,h,d),m);return g;};const rd=bx(-.86,.32,.26,.17,.12,gn);U.cloth=mesh(rd,new THREE.CircleGeometry(.055,36),mat("#4A3E2C",1),-.055,0,.062);mesh(rd,new THREE.TorusGeometry(.058,.006,8,40),dk,-.055,0,.062);for(const y of[-.035,.035])mesh(rd,new THREE.CylinderGeometry(.014,.016,.022,18),bk,.065,y,.068).rotation.x=PI/2;
 bx(.98,.16,.20,.24,.10,gn);bx(1.22,.46,.16,.12,.08,dk);bx(-1.24,-.02,.18,.24,.10,dk);bx(.62,-.12,.12,.10,.06,bk);
 for(const az of[-1.0,-1.16,1.12])for(const e of[-.36]){const g=on(group(D),az,e,.10);g.rotation.set(0,g.rotation.y,0);mesh(g,new THREE.CapsuleGeometry(.055,.30,10,22),az<0?mat("#3F6E54",.45,.35):mat("#8A8F8A",.4,.6));}
 const co=on(group(D),-.40,-.42,.06);for(let i=0;i<4;i++)mesh(co,new THREE.TorusGeometry(.085-.004*i,.011,8,44),bk,0,0,i*.014);
 // the wall sweats: beads that hang, and let go when the ball is struck
 const r=rng(77),B=[];for(let i=0;i<520;i++){const az=lerp(-1.35,1.35,r()),el=lerp(-.35,1.15,r());B.push({az,el,s:lerp(.0022,.0062,r()**2),k:r()});}
 const gm=new THREE.MeshPhysicalMaterial({color:"#C8DCDC",roughness:.05,metalness:0,clearcoat:1,transparent:true,opacity:.75}),im=new THREE.InstancedMesh(new THREE.SphereGeometry(1,10,8),gm,B.length);im.castShadow=false;im.frustumCulled=false;D.add(im);const j=new THREE.Object3D();
 U.beads=(amt,hit)=>{B.forEach((b,i)=>{on(j,b.az,b.el,.004);const f=hit===undefined?0:Math.max(0,hit-b.k*.10);j.position.y-=Math.min(2,f<=0?0:.25*f+4.6*f*f);const s=b.k<amt?b.s:0;j.scale.set(s,s*(f>0?1.9:1.25),s);j.updateMatrix();im.setMatrixAt(i,j.matrix);});im.instanceMatrix.needsUpdate=true;};U.beads(0);
 // light: one dial lamp below left, a little of whatever is outside the window, and nothing else
 const k=new THREE.SpotLight("#FFBE7C",4.6,5,.80,.85,1.55);k.position.set(-.62,.62,.92);k.target.position.set(.04,1.12,-.1);k.castShadow=true;k.shadow.mapSize.set(1536,1536);k.shadow.bias=-.0004;k.shadow.normalBias=.006;k.shadow.radius=5;k.shadow.camera.near=.1;D.add(k,k.target);U.key=k;
 const w=new THREE.SpotLight("#4FB4C4",1.5,5,.9,.9,1.4);w.position.set(.85,1.12,.95);w.target.position.set(0,1.1,-.1);D.add(w,w.target);U.win=w;const bl=new THREE.PointLight("#FFB060",.20,1.1,1.4);bl.position.set(0,1.12,-.62);D.add(bl);U.back=bl;const hl=new THREE.PointLight("#7FA8B4",.13,1.6,1.4);hl.position.set(.1,1.55,.1);D.add(hl);U.fill=hl;return U;}
export function chocolate(parent){const G=group(parent),br=mat("#4A2413",.42),pa=mat("#E9E2D0",.8),fo=mat("#C9CED0",.28,.8);const n=6;for(let i=0;i<n;i++)for(const s of[-1,1]){const q=mesh(G,new THREE.BoxGeometry(.0185,.0095,.0205),br,(i-n/2+.5)*.0205,0,s*.0112);q.scale.y=.95;}mesh(G,new THREE.BoxGeometry(n*.0205,.006,.044),br,0,-.0025,0);const w=group(G,-.030,0,0);mesh(w,new THREE.BoxGeometry(.066,.0125,.0475),pa);mesh(w,new THREE.BoxGeometry(.012,.0132,.0482),fo,.036,0,0);return G;}
// a soft puff that grows and goes: u 0..1
function puffs(D,n){const c=document.createElement("canvas");c.width=c.height=128;const x=c.getContext("2d"),g=x.createRadialGradient(64,64,4,64,64,62);g.addColorStop(0,"rgba(255,255,255,.55)");g.addColorStop(.5,"rgba(255,255,255,.18)");g.addColorStop(1,"rgba(255,255,255,0)");x.fillStyle=g;x.fillRect(0,0,128,128);const t=new THREE.CanvasTexture(c),A=[];for(let i=0;i<n;i++){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:t,transparent:true,depthWrite:false,color:"#C9D6D8",opacity:0}));D.add(s);A.push(s);}return A;}
export async function make(env,b){
 const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.045;D.background=new THREE.Color("#020405");const U=cabin(D),N=-PI/2;
 const P=actor(D,"piccard",-.285,-.17,N+.16,{y:.14}),W=actor(D,"walsh",.285,-.17,N-.16,{y:.14}),bar=chocolate(D),pf=puffs(D,6),cold=+(b.cold??.6);
 const seat=(m,t,o)=>{sit(m,t,{seat:.29,arms:0,lean:.10,...o});};
 return{scene:D,cam,draw(s){const t=s.t,rt=s.rt,q=s.cam;U.d.forEach((d,i)=>d.set([lerp(+(b.v0??.70),+(b.v1??.72),s.u),.46,.52,.62,.12][i]+.004*Math.sin(t*(3+i))));
  let a={yaw:0,pitch:0},w={yaw:0,pitch:0},ha=[0,0],hw=[0,0],hit,wet=+(b.wet??.75),shot,op={focus:1.3,ap:4,maxBlur:9,ex:1.12,vig:.85,bloom:.6};const bp=blink(t,1),bw=blink(t,2);let barry=0,jolt=0;
  seat(P,t,{lean:.08});seat(W,t,{lean:.10});
  if(q==="bang"){ // K2: the sound, and then only eyes
   const hb=s.run.lines.find(l=>!l.text),h=t-((hb||s.run).t0+(hb&&hb!==s.run.lines[0]?.40:.62));hit=h>0?h:undefined;jolt=h>0?Math.exp(-h*7)*Math.sin(h*46):0;const sc=S(0,.10,h),calm=S(5.5,9,h);
   const gw=keyed(h,[[-9,-.10,-.30],[.02,0,.05],[.75,-.42,-.10],[1.5,-.55,.05],[2.1,-.30,.12],[2.9,.35,.10],[3.8,-.45,.0]]),gp=keyed(h,[[-9,.05,-.12],[.03,0,.12],[1.0,.10,.42],[3.4,.35,.10],[4.4,.12,.40]]);
   a={yaw:gp[0],pitch:gp[1],lid:lerp(.74,1.06,sc),brow:lerp(0,8,sc),tilt:.26*sc,pupil:lerp(1,1.35,sc),jaw:.35*sc*(1-S(1,3,h))};w={yaw:gw[0],pitch:gw[1],lid:lerp(.74,1.04,sc),brow:lerp(0,6,S(.03,.14,h)),browL:3*sc,tilt:.20*sc,pupil:lerp(1,1.3,sc),jaw:.22*sc*(1-S(.8,2.4,h)),press:1.5*S(2,3,h)};
   ha=[.10*gp[0]*sc,lerp(.10,-.16*S(1.0,1.9,h),sc)];hw=[.22*gw[0]*S(.1,.4,h),lerp(.26,.02,sc)];barry=h>0?1:0;shot=()=>dolly([0,1.12,1.42],[0,1.13,1.27],[0,1.13,0],[0,1.14,0],35,s,.004);
  }else if(q==="still"){ // thumbnail: both of them, a tenth of a second after
   a={yaw:.12,pitch:.10,lid:1.12,brow:11,tilt:.36,jaw:1.0,pupil:.8};w={yaw:-.30,pitch:.16,lid:1.10,brow:10,browL:2,tilt:.30,jaw:.8,pupil:.8};ha=[.16,-.04];hw=[-.10,-.05];shot=()=>dolly([.0,1.13,.86],[.0,1.13,.86],[.0,1.205,-.1],[.0,1.205,-.1],47,s,0);op={focus:.95,ap:0,maxBlur:0,ex:1.65,vig:.2,bloom:.5,grain:0,sat:1.15,nocap:1};
  }else if(q==="chew"){const g=S(.5,1.3,rt);w={yaw:-.05,pitch:-.42,lid:.62};hw=[-.05,.42];a={yaw:.1,pitch:0,lid:.7};ha=[.1,.03];shot=()=>{const p=bar.position;op.focus=dolly([p.x+.02,p.y+.24,p.z+.46],[p.x+.01,p.y+.20,p.z+.37],[p.x-.01,p.y+.035,p.z],[p.x-.01,p.y+.03,p.z],33,s,.005);};op.ap=6;
  }else if(q==="piccard"){const g=keyed(rt,[[-9,.30,-.05],[1.0,.05,.0],[2.4,.34,.06]]);a={yaw:g[0],pitch:g[1],lid:.92,brow:3+3*S(1.0,1.2,rt)};ha=[.30*g[0]+.05,.04];w={yaw:-.3,pitch:0};hw=[-.1,.05];shot=()=>dolly([-.12,1.25,.76],[-.18,1.24,.64],[-.27,1.235,-.1],[-.285,1.23,-.1],31,s,.005);op.focus=.72;op.ap=7;
  }else if(q==="two"){const g=keyed(rt,[[-9,.30,-.05],[1.4,-.25,.02],[3.0,.30,-.02]]);a={yaw:-g[0]*.6+.1,pitch:-.05,lid:.72};w={yaw:g[0],pitch:g[1]-.12,lid:.68,browL:2*S(1.4,1.7,rt)};ha=[.12,.05];hw=[.18*g[0],.12];shot=()=>dolly([-.16,1.12,1.36],[.10,1.10,1.28],[0,1.08,0],[0,1.09,0],35,s,.005);
  }else if(q==="walsh"){const g=keyed(rt,[[-9,-.45,.0],[.9,-.05,.02],[2.6,-.40,-.10],[3.3,.02,.03]]);w={yaw:g[0],pitch:g[1],lid:.80,browL:4*S(.9,1.1,rt),brow:1.5};hw=[.45*g[0]+.10,.02];a={yaw:.5,pitch:0};ha=[.35,.02];shot=()=>dolly([.10,1.22,.78],[.17,1.21,.66],[.27,1.205,-.1],[.285,1.20,-.1],31,s,.005);op.focus=.74;op.ap=7;
  }else if(q==="rack"){ // from Piccard's face to the man beside him
   const k=S(.8,1.7,rt);a={yaw:.35,pitch:-.10,lid:.92,brow:4};ha=[.42,.02];const g=keyed(rt,[[-9,.40,-.05],[1.9,-.02,.02]]);w={yaw:g[0],pitch:g[1],lid:.80,browL:4*S(2.0,2.2,rt),brow:1};hw=[.20*(1-S(1.8,2.3,rt)),.02];shot=()=>dolly([-.62,1.25,.44],[-.50,1.24,.50],[.02,1.20,-.10],[.20,1.19,-.12],33,s,.004);op.focus=lerp(.55,1.02,k);op.ap=9;op.maxBlur=13;
  }else if(q==="eye"){const g=keyed(rt,[[-9,-.20,.12],[.5,.12,.0],[1.1,-.04,.05]]);w={yaw:g[0],pitch:g[1],lid:1.02,brow:4,tilt:.15,pupil:1.3};hw=[.05,.0];shot=()=>{const e=W.face.E[1].g.getWorldPosition(V());op.focus=dolly([e.x+.03,e.y+.012,e.z+.27],[e.x+.02,e.y+.008,e.z+.23],[e.x-.012,e.y+.004,e.z],[e.x-.012,e.y+.004,e.z],19,s,.004);};op.ap=2.5;
  }else if(q==="dials"){shot=()=>dolly([.0,1.13,-.28],[.0,1.12,-.34],[0,1.10,-.9],[0,1.10,-.9],40,s,.004);op.focus=.62;op.ap=2;}
  else shot=()=>dolly([0,1.10,1.36],[0,1.10,1.28],[0,1.10,0],[0,1.10,0],35,s,.004);
  head(P,ha[0]+.02*Math.sin(t*.7),ha[1]);head(W,hw[0]+.02*Math.sin(t*.6+1),hw[1]);face(P,{shut:bp*(q==="bang"&&hit<3?0:1),...a});face(W,{shut:bw*(q==="bang"&&hit<3?0:1),...w});
  hand(P,P.left,.30,.52,-.15,.5);hand(P,P.right,.34,.50,.13,.5);const by=q==="chew"?.74:.67;hand(W,W.left,.33,by,-.055,.6);hand(W,W.right,.33,by,.055,.6);for(const l of[W.left,W.right])l.hand.rotation.set(l.s*.55,l.s*-.5,-.95);W.root.updateMatrixWorld(true);
  const bp0=W.root.localToWorld(V(.345,by-.045,0)),fall=barry?Math.max(0,hit-.22):0;bar.position.copy(bp0);bar.position.y-=Math.min(.42,4.4*fall*fall);bar.rotation.set(.25+Math.min(1.2,fall*4),W.root.rotation.y+PI/2+Math.min(.8,fall*2.2),Math.min(.5,fall*2));
  U.beads(wet,hit);const br=(t*.72)%1;pf.forEach((p,i)=>{const m=i%2?W:P,ph=(t/3.1+(i%2)*.43+Math.floor(i/2)*.10)%1,z=m.head.localToWorld(V(.145,-.07,0)),d=m.head.localToWorld(V(.42,-.02,0)).sub(z);const hold=q==="bang"&&hit>0&&hit<5?0:1;p.position.copy(z).addScaledVector(d,ph*.9);p.position.y+=.05*ph;p.scale.setScalar(.05+.20*ph);p.material.opacity=cold*hold*.42*Math.sin(PI*Math.min(1,ph*1.7))*(ph<.59?1:0);});
  if(b.dying){const u=clamp((t-b.t0)/(b.t1-b.t0)),day=1-S(.10,.80,u),c=U.win.color;c.set("#BFF0DC").lerp(DC1,S(.0,.40,u)).lerp(DC2,S(.35,.75,u));U.win.intensity=lerp(1.5,11,day*day);U.fill.color.copy(c);U.fill.intensity=lerp(.13,1.3,day*day);U.key.intensity=lerp(4.6,1.2,day);op.ex=lerp(1.12,1.05,day);}
  const sw=q==="bang"&&hit>0?.05*Math.exp(-hit*.55)*Math.sin(hit*4.6):.008*Math.sin(t*1.1);U.key.position.set(-.62+sw*2,.62,.92);D.updateMatrixWorld(true);shot();cam.position.y+=jolt*.020;cam.rotation.z+=jolt*.012;cam.updateMatrixWorld();return op;}};}
