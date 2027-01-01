// The long table: the copyist's sheet on the left, Belzoni's book on the right. Shots 74, 109 to 115, 122, 124 (first half), 149
import {THREE,PI,clamp,lerp,V,rng,noise,mesh,group} from "/kit.js";
import {track} from "/film/rig.js";
import {HIT} from "/film/hits.js";
import * as K from "/film/books_kit.js";
import {bag} from "/film/books_things.js";
const {sm,eo,lp,aim,orbit,px,flick}=K;
const load=u=>new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=j;i.src=u;});
const BX=.235;                       // the spine of the big book
const CX=-.175;                      // the middle of the copy
const words=async()=>await load("/film/wall-arabic.png");
let AR=null;
async function copySheet(D){AR??=await words();const W=2100,H=1400,[c,x]=K.paperTex(W,H,{seed:41,fox:22,edge:.30});const k=W*.84/2735,X0=W*.08,Y0=H*.26;const[q,y]=K.cnv(2735,716);y.drawImage(AR,0,0);const d=y.getImageData(0,0,2735,716);for(let i=0;i<d.data.length;i+=4){const v=d.data[i];d.data[i]=58;d.data[i+1]=36;d.data[i+2]=20;d.data[i+3]=255-v;}y.putImageData(d,0,0);x.save();x.globalAlpha=.90;x.drawImage(q,X0,Y0,2735*k,716*k*1.12);x.globalAlpha=.25;x.filter="blur(5px)";x.drawImage(q,X0,Y0,2735*k,716*k*1.12);x.restore();
 // folded once, a corner soft, the ring of a cup that just missed the words
 const g=x.createLinearGradient(W/2-16,0,W/2+16,0);g.addColorStop(0,"rgba(60,36,14,0)");g.addColorStop(.47,"rgba(60,36,14,.30)");g.addColorStop(.55,"rgba(255,250,232,.32)");g.addColorStop(1,"rgba(255,250,232,0)");x.fillStyle=g;x.fillRect(W/2-16,0,32,H);x.strokeStyle="rgba(120,74,30,.30)";x.lineWidth=11;x.beginPath();x.arc(W*.845,H*.86,150,.3,5.6);x.stroke();
 const S=K.sheet(D,K.tex(c),.30,.20,{x:CX,z:0,ry:.035,curl:.006,seed:4,glow:.5});
 S.word=(k)=>{const u0=(X0+1235*k_)/W,u1=(X0+1950*k_)/W,v0=(Y0+20*k_)/H,v1=(Y0+300*k_*1.12)/H;S.mat.lit(k,(u0+u1)/2,1-(v0+v1)/2,(u1-u0)/2-.005,(v1-v0)/2-.01,.05,.06);};const k_=k;return S;}
const page=(o)=>K.tex(K.pageTex(o));
const bigBook=(D,o={})=>{const b=K.tome(D,{w:.24,h:.30,T:.018,cover:"#5A3A26",L:o.L||page({seed:11,side:-1}),R:o.R||page({seed:12,side:1}),...o});b.position.set(BX,0,0);return b;};
const oldLight=(D,p,to,I,o)=>K.lamp(D,p,to,I,{a:1.0,...o});
const front=()=>K.boardTex(.244,.308,[["G. BELZONI",31,128,.05],["1820",30,186,.10]],{c:"#7A5034",seed:6,gold:"#F0CC82"});
// "you": a bare right hand, with its forearm
export const YOU={skin:"#C09C82",palm:"#D2AE98",crease:"#5E3A2A",tip:"#B07C66",cell:.0017,wrist:.05};
const fore=(o={})=>[{k:.022,s:[(()=>{const c=K.cone([0,-.045,0],[0,-.34,.012],.0262,.046,{k:.02,sq:[0,0,1,.82]});c.bn="palm";return c;})()]}];
export const bareHand=(D,p,s=1,o={})=>K.skinHand(D,p,s,{...YOU,cut:fore(),...o});
// ------------------------------------------------------------------ 109 and 110: one picture
async function copy(env,b){const D=K.world(env,{env:.045}),S=await copySheet(D);const L=oldLight(D,[-.6,.36,-.34],[-.05,0,.02],.62,{a:1.2});K.fill(D);
 const P=group(D,CX+.035,.0052,.066);const pn=K.pen(P,"reed");pn.rotation.z=PI/2;P.rotation.y=.16;
 const f=front(),B=bigBook(D,{front:f.map,frontM:f.metal}),two=b.shot!=="109";B.visible=two;const L5=[0,1,2,3].map(i=>K.leaf(B,page({seed:60+i,side:1,px:700}),page({seed:70+i,side:-1,px:700}),{}));const R=K.track||track;
 let H=null;if(two){H=bareHand(D,K.POSE.grip,1);}
 const T1=HIT["110 a heavy book"],mo=K.motes(D,70,[-.4,.02,-.25,.5,.30,.25],{a:.28});const y=track([[T1-.62,.24],[T1,0,"hit"]]),x_=track([[T1-.62,.10],[T1-.05,0]]);
 return{scene:D,draw(s){const t=s.t,n=sm(683.25,683.75,t);const n2=two?sm(685.95,686.6,t):0;L.position.set(lerp(-.60,.015,n)+.09*n2,lerp(.36,.29,n)+.05*n2,lerp(-.34,-.26,n));L.target.position.set(lerp(-.05,.10,n2),0,.02);L.intensity=lerp(1.0,1.05,n)*(1+.35*n2)*flick(t);
  const T0=HIT["109 the copy lifts and lies down"],br=t=>Math.max(0,Math.sin((t-T0)*PI))*Math.exp(-0*(t-T0));const lf=.009*(sm(T0-.45,T0,t)*(1-sm(T0,T0+.4,t)))+.004*(.5-.5*Math.cos((t-T0)*PI))*sm(T0+.4,T0+1,t)+.012*sm(T1,T1+.07,t)*(1-sm(T1+.07,T1+.45,t));S.lift(lf,1,1,.45);S.word(.42*sm(683.4,683.9,t)*flick(t));P.position.y=.0052+.0;
  if(two){const u=sm(687.28,688.0,t),sh=1-u;B.position.set(BX+x_(t),y(t),0);B.rotation.z=.10*Math.min(1,y(t)/.08);B.set(sh);L5.forEach((q,i)=>{const w=sm(687.52+i*.10,688.28+i*.11,t);q.visible=t>687.40;q.set(w,{off:lerp((3-i)*.0003,i*.0003,w)});});
   // the hand: lets the book down by its right edge, then takes the board by the corner and goes with it
   const back=sm(T1+.04,T1+.30,t),tk=sm(T1+.30,687.28,t),go=clamp((u)/.62),aw=sm(687.72,688.25,t);const e0=[BX+x_(t)+.250,y(t)+.020,.055],a=-PI*(1-go*.62)+PI;const ang=PI*go*.62,c1=[BX+.243*Math.cos(ang),.020+.250*Math.sin(ang),.085];let p=lp(e0,[BX+.285,.030,.09],back);p=lp(p,c1,tk);const off=lp([.055,.010,.050],[.050,.022,.045],tk);p=p.map((v,i)=>v+off[i]);p=lp(p,[BX+.34,.20,.36],aw);
   H.visible=t<688.3;H.to(K.blendPose(K.POSE.grip,{f:[[.62,.60,.30],[.70,.66,.34],[.78,.7,.36],[.86,.7,.36]],th:[.75,.60,.15,.25],sp:[-.06,0,.04,.09]},.75+.25*back*(1-tk)));H.set(p,[-.88,-.10+.35*go,-.42],[.10+.5*go,.95,.10]);}
  const u=sm(685.95,687.05,t)*.9+.1*sm(686.5,689.6,t),c=[lerp(CX+.012,.185,u),0,lerp(.012,.022,u)],d=lerp(.60,.88,u);const f=aim(orbit(c,d,lerp(46,48,u)),c,28,t);mo.at(t,.3+.7*sm(T1,T1+.2,t)*(1-sm(T1+.8,T1+2,t)));
  return{focus:f,ap:7,ao:.7,aoR:.02,ex:1.05,vig:.85,bloom:.2,grain:.035};}};}
// ------------------------------------------------------------------ 111: two names, two owners
async function names(env){const D=K.world(env,{env:.04}),S=await copySheet(D),B=bigBook(D,{L:page({seed:21,side:-1,blur:4.4,a:.8}),R:page({seed:22,side:1,blur:4.4,a:.8})});const L=oldLight(D,[-.30,.30,-.30],[.2,0,.02],.30);K.fill(D,"#5A6E8C","#3A2A1C",.10);const T1=HIT["111 Pieri lights up"],T2=HIT["111 Frediani lights up"];
 const l1=K.lamp(D,[.12,.13,-.02],[-.13,.07,.05],0,{shadow:0,a:1.2,c:"#FFF0D4",decay:1.4}),l2=K.lamp(D,[.40,.16,-.02],[.70,.12,.02],0,{shadow:0,a:1.2,c:"#FFF0D4",decay:1.4});
 // the dusty arm of the clerk, a bone in its fist
 const AG=group(D),h=K.skinHand(AG,K.blendPose(K.POSE.grip,K.POSE.fist,.25),1,{skin:"#A8704C",palm:"#C08E6C",crease:"#4A2A1A",tip:"#96583E",dirt:"#1E1812",dirtK:.75,cell:.0017,wrist:.05});K.sleeve(AG,{c:"#8C8066",dark:"#1C1610",l:.34,r:.047,s0:.085,dust:.5,amp:.008});const bo=K.bone(AG,0,{cell:.0012});bo.scale.setScalar(1.3);bo.position.set(-.052,.076,-.034);bo.rotation.set(.35,PI,.05);
 const G=bag(D);G.position.set(.715,0,-.10);G.rotation.y=-.18;G.scale.setScalar(.82);const mo=K.motes(D,60,[-.3,.02,-.2,.8,.3,.2],{a:.3});
 const up=track([[690.35,0],[690.72,1.04],[690.85,1]]),wv=track([[691.72,0],[691.90,.34],[692.10,-.26],[692.30,.12],[692.5,0]]),by=track([[694.22,.80],[T2-.22,0,"hit"]]);
 return{scene:D,draw(s){const t=s.t,a=up(t),k1=sm(T1-.05,T1+.25,t)*(1-.75*sm(693.6,694.6,t)),k2=sm(T2-.05,T2+.25,t);L.intensity=.62*flick(t);l1.intensity=.62*k1;l2.intensity=.95*k2;
  AG.visible=t>690.3&&t<695;K.place(AG,[lerp(-.36,-.130,a),lerp(-.16,.070,a),lerp(.28,.105,a)],[.50,.70+wv(t)*.45,-.42],[.10+wv(t)*.1,.42,.86]);
  const q=clamp((t-T2+.22)/.4);G.visible=t>694.2;G.position.y=by(t);G.sink(t<T2-.22?0:1-.45*Math.exp(-q*5)*Math.cos(q*9));
  B.L.lit(.30*k1,.5,.53,.36,.02,.16,.06);B.R.lit(.30*k2,.5,.53,.36,.02,.16,.06);
  const u=sm(692.7,T2+.05,t),c=[lerp(.115,.455,u),lerp(0,.05,u),.0];const f=aim(orbit(c,lerp(.77,1.0,u),lerp(47,44,u)),c,30,t);mo.at(t);const n1=px([BX-.125,.02,-.01]),n2=px([BX+.10,.02,-.01]);
  return{focus:f,ap:6,ao:.7,aoR:.03,ex:1.05,vig:.8,bloom:.25,grain:.035,at:{pieri:[n1[0],n1[1]+20],frediani:[Math.max(690,n2[0]),n2[1]+20]}};}};}
// ------------------------------------------------------------------ pages that turn: 112 and 115
// Belzoni, Narrative (1820): the words of these pages that stand in pages.md, section 8. Page 417 is a right-hand page, 416, 328 and 316 are left-hand pages. Line numbers from 0
const L417={23:"the levers, it was raised high enough for a man",25:"and returned saying, that the place within was",26:"very fine. I continued to raise the portcullis,",27:"and at last made the entrance large enough"};
const ARAB="to pass. An Arab then entered with a candle,";
const p417=(o={})=>K.tex(K.realPage({seed:42,side:1,px:2400,a:.8,lines:{...L417,24:o.cut?[ARAB,0,.19]:ARAB},head:["","IN EGYPT, NUBIA, &c.","417"],foot:[["VOL. I.",.07],["E E",.66]],...o}),{an:16});
const c416=(o={})=>K.realPage({seed:41,side:-1,px:1500,a:.8,lines:{19:"of stone, which stared me in the face, and",20:"said _ne _plus _ultra, putting an end to all my"},head:["416","RESEARCHES AND OPERATIONS",""],...o}),p416=()=>K.tex(c416());
const thumbHold={f:[[.42,.50,.25],[.52,.58,.30],[.62,.62,.32],[.70,.62,.32]],th:[.80,.75,.10,.20],sp:[-.05,0,.05,.12]};
function sandGrains(D,n,em=.10){const g=new THREE.IcosahedronGeometry(1,0),m=new THREE.MeshStandardMaterial({color:"#FFFFFF",roughness:1,emissive:"#CDB07A",emissiveIntensity:em});m.userData.plain=1;const I=new THREE.InstancedMesh(g,m,n);I.castShadow=I.receiveShadow=true;I.frustumCulled=false;D.add(I);const c=new THREE.Color(),R=rng(5);for(let i=0;i<n;i++)I.setColorAt(i,c.set("#DCC898").multiplyScalar(.7+.45*R()));I.J=new THREE.Object3D();return I;}
function turning(fwd){return async env=>{const D=K.world(env,{env:.045}),S=await copySheet(D);const T=fwd?[[HIT["112 one leaf"],1.0],[HIT["112 another"],.98],[HIT["112 the last leaf, down on slab"],698.49-HIT["112 the last leaf, down on slab"]]]:[0,.32,.60,.90,1.20,1.50,1.90,2.40,3.06].map((a,i)=>[HIT["115 the pages go back"]+a,[.50,.50,.50,.50,.50,.54,.62,.78,1.02][i]]);
 const last=fwd?p417():null;
 const B=bigBook(D,fwd?{L:p416(),R:last}:{L:page({seed:35,side:-1,blur:5}),R:page({seed:34,side:1})});const V24=B.R,n=T.length,V_=T.map((_,i)=>K.leaf(B,page({seed:80+i,side:1,px:900}),page({seed:90+i,side:-1,px:900}),{}));if(!fwd)V_[n-1].f.map=page({seed:36,side:1,blur:5});else V_[n-1].b.map=K.tex(K.mirrored(c416()));
 const L=oldLight(D,[-.10,.34,-.32],[.26,0,.04],.42,{a:1.15}),bl=K.fill(D);const cold=K.lamp(D,[.45,.5,-.5],[.25,0,0],0,{shadow:0,c:"#8EA6C8"});const HD=bareHand(D,thumbHold,fwd?1:-1);const mo=K.motes(D,60,[0,.02,-.15,.5,.25,.18],{a:.35});
 // sand: a teaspoon of it in the fold; it slides to the foot of the book and over the edge
 let sand=null;if(!fwd){const N=2600,R=rng(9),A=Array.from({length:N},()=>[R(),(R()+R()+R()-1.5)/1.5,R(),R(),R()]);sand=sandGrains(D,N,.42);const y0=B.y0-B.T*.66;sand.run=t=>{const T0=HIT["115 sand runs out of the book"],J=sand.J;for(let i=0;i<N;i++){const[a,q,c,d,e]=A[i],st=T0+a*.75+(1-c)*.10,go=e<.62?clamp((t-st)/.55):clamp((t-st)/.8)*.35;const z0=-.115+.215*(1-a)*(.75+.25*c)+ .01,run=go*(1.6-.6*go)*.12,z=z0+run*1.0,wd=.0120*(1-.40*go),x=BX+q*wd;let y=B.surf(q*wd,0)[1]+.0006+d*.0032*(1-Math.abs(q)),Z=z;const over=z-.151;if(over>0){const f=over*3.2;Z=.151+over*.55+d*.018*Math.min(1,over*40);y=Math.max(.0008+d*.0060*Math.exp(-(q*q)*2)*Math.min(1,over*24),y0-f*f*4-over*.6);}J.position.set(x+(over>0?(q*.02+(d-.5)*.02)*Math.min(1,over*30):0),y,Z);const r=(.00050+.00055*e)*sm(716.42+.2*c,716.70+.2*c,t);J.scale.setScalar(Math.max(1e-6,r));J.rotation.set(a*9+go*7,q*9,c*9);J.updateMatrix();sand.setMatrixAt(i,J.matrix);}sand.instanceMatrix.needsUpdate=true;};}
 const E=T.map(([a,d])=>[a,a+d]);const uu_=u=>{u=clamp(u);return u*u*(3-2*u)*.30+.70*u;},endOf=i=>{const[a,b]=E[i],nx=i+1<n?E[i+1][0]:1e9;return a+(b-a)*(i===n-1?.86:Math.min(.46,(nx-a)/(b-a)*.55));};
 // where the corner of each leaf is when he takes it, and when he lets it go
 B.updateMatrixWorld(true);const pos=(i,u)=>{V_[i].set(fwd?u:1-u,{back:!fwd,off:0});V_[i].position.y=0;V_[i].updateMatrixWorld(true);const c=V_[i].at(.985,.90);return[c.x,c.y,c.z];},LET=T.map((_,i)=>pos(i,uu_((endOf(i)-E[i][0])/(E[i][1]-E[i][0])))),TAKE=T.map((_,i)=>pos(i,0));
 return{scene:D,draw(s){const t=s.t;const U=E.map(([a,b])=>uu_((t-a)/(b-a)));V_.forEach((q,i)=>{const u=U[i],w=fwd?u:1-u;const oR=(fwd?n-i:i+1)*.00028,oL=(fwd?i+1:n-i)*.00028;q.set(w,{back:!fwd,off:0});q.position.y=lerp(oR,oL,w);});
  B.updateMatrixWorld(true);L.intensity=1.05*flick(t);
  // the hand: takes the corner of each leaf, goes with it a third of the way, comes back for the next; with the last one it goes all the way and smooths the fold
  const sg=fwd?1:-1,home=TAKE[0];let p=home,k=0,rl=0;for(let i=0;i<n;i++){const[a,b]=E[i],nx=i+1<n?E[i+1][0]:1e9,lastOne=i===n-1,u=U[i];if(t<a-.0)break;const c=V_[i].at(.985,.90),q=[c.x,c.y,c.z],end=endOf(i);if(t<=end){p=q;k=1;}else{const ce=LET[i];const r=sm(end,lastOne?end+.35:Math.min(nx,end+.45),t);p=lastOne?lp(ce,fwd?[BX-.03,.040,.10]:[BX+.05,.05,.12],r):lp(ce,home,r);p[1]+=lastOne?0:.03*Math.sin(PI*r);k=0;rl=r;}}
  let dir=[-.62*sg,-.05,-.78],bk=[.12*sg,.93,-.05],off=[sg*.028+.0,.018,.098];const lst=E[n-1],s1=fwd?sm(698.75,699.1,t):0,s2=fwd?sm(699.15,699.75,t):0,s3=fwd?sm(699.95,700.7,t):sm(lst[1]+.0,lst[1]+.45,t);if(fwd&&s1>0){p=lp(p,[BX+.012,.030,lerp(.07,.10,0)-.12*0],s1);p=lp(p,[BX+.012,.028,.135],s2);dir=lp(dir,[-.30,-.10,-.95],s1);}if(s3>0){p=lp(p,[BX+sg*.36,.16,.42],s3);}
  HD.visible=fwd?t<700.75:t<lst[1]+.5;HD.to(fwd&&s1>0?K.blendPose(thumbHold,K.POSE.flat,s1*.8):k?thumbHold:K.blendPose(thumbHold,K.POSE.rest,.35*Math.sin(PI*clamp(rl))));HD.set(p.map((v,i)=>v+off[i]),dir,bk);
  sand?.run(t);cold.intensity=fwd?0:.9*sm(717.5,718.6,t);if(!fwd)L.intensity*=1-.45*sm(717.6,719,t);mo.at(t);let f;
  if(fwd){const u=sm(698.3,701.1,t),c=lp([BX+.03,.01,.02],[BX+.118,.018,.052],u);f=aim(orbit(c,lerp(.62,.40,u),lerp(52,62,u),lerp(-4,0,u)),c,28,t);V24.lit(.16*sm(700.2,701.0,t)*flick(t),.5,1-K.lineV(23.3),.30,.006,.20,.040);}else{const u=sm(717.7,719.37,t),c=lp([BX+.0,.01,.03],[BX+.0,.010,.085],u);f=aim(orbit(c,lerp(.64,.36,u),lerp(52,46,u),lerp(5,0,u)),c,28,t);}
  return{focus:f,ap:fwd?8:7,ao:fwd?.6:.15,aoR:.012,ex:1.05,vig:.85,bloom:.22,grain:.035,shutter:0};}};};}
// ------------------------------------------------------------------ one line in the dark: 113, 114, 122, 124
const Z25=-.15+.30*K.lineV(24);      // where "to pass. An Arab then entered with a candle," lies on page 417; the title stands in its place
function sentence(o={}){const sg=o.left?-1:1;return async env=>{const D=K.world(env,{env:.02}),B=bigBook(D,{L:o.left?K.tex(K.realPage({side:-1,px:2400,a:.8,...o.left}),{an:16}):p416(),R:o.left?page({seed:o.seed,side:1}):p417({cut:1})});const L=oldLight(D,o.lp||[sg>0?-.10:-.32,.30,-.32+(o.cz??0)],[BX+sg*.10,0,o.cz??.0],o.I||.10);K.fill(D,"#5A6E8C","#3A2A1C",.02);const lf=K.leaf(B,B.R.map,page({seed:44,side:-1,px:600}),{});lf.visible=false;
 let sand=null;if(o.sand){const N=2200,R=rng(19);sand=sandGrains(D,N+3,.065);const A=Array.from({length:N},()=>[R(),(R()+R()+R()-1.5)/1.5,R(),R()]),y0=B.y0-B.T*.66;A.forEach(([a,q,c,d],i)=>{const J=sand.J;{const X=q*.0115*(.6+.5*Math.sin(a*9+1)**2);J.position.set(BX+X,B.surf(X,0)[1]+.0004+d*.0030*(1-Math.abs(q)),lerp(-.13,.14,a));}J.scale.setScalar(.0005+.0006*c);J.rotation.set(a*9,q*9,c*9);J.updateMatrix();sand.setMatrixAt(i,J.matrix);});
  sand.fall=t=>{["122 a grain of sand 1","122 a grain of sand 2","122 a grain of sand 3"].forEach((k,i)=>{const T0=HIT[k],u=clamp((t-T0+.35)/.9),J=sand.J,x=sg*lerp(.004,.022+.016*i,u*(2-u)),p=B.surf(x,0);J.position.set(BX+x,p[1]+.0010+.004*Math.abs(Math.sin(u*9))*(1-u)**2,.012+.028*i+.02*u);J.scale.setScalar(.0013);J.rotation.set(u*14,i,u*9);J.updateMatrix();sand.setMatrixAt(N+i,J.matrix);});sand.instanceMatrix.needsUpdate=true;};}
 return{scene:D,draw(s){const t=s.t;const k=o.k?o.k(t):1;L.intensity=(o.I||.10)*flick(t)*k;sand?.fall(t);const c=[BX+sg*(o.cx??.118),.018,o.cz??-.012],d=(o.d||.305)+(o.dd?o.dd(t):0);const f=aim(orbit(c,d,o.tilt||66),c,22,t,.0006);return{focus:f,ap:4,ao:o.sand?.1:.4,aoR:.01,ex:1.0,vig:1,bloom:.2,grain:.035,at:o.at};}};};}
// ------------------------------------------------------------------ 74: the light closes on one line
async function oneLine(env){const D=K.world(env,{env:.03});const B=bigBook(D,{L:page({seed:51,side:-1,blur:3.0,a:.92}),R:page({seed:52,side:1,blur:3.0,a:.92})});B.position.x=0;const L=oldLight(D,[-.50,.36,-.26],[0,0,.0],.62);K.fill(D,"#5A6E8C","#3A2A1C",.03);const lf=K.leaf(B,B.R.map,page({seed:53,side:-1,px:700}),{glow:.6});const T0=HIT["74 a page lies down"];
 const v=1-(.115+(.77/28)*(10+.5));return{scene:D,draw(s){const t=s.t,u=sm(430.35,431.62,t);L.intensity=.62*flick(t)*lerp(1,.075,u);lf.lift(.020*(1-sm(426,T0+.12,t))+.010*sm(T0+.2,T0+1.1,t)*(1-sm(T0+1.1,T0+2.0,t)));B.L.lit(.62*sm(430.3,431.5,t)*flick(t),.5,v,lerp(.46,.37,u),lerp(.30,.0110,u),lerp(.3,.02,u),lerp(.3,.010,u));
  const w=clamp((t-430.03)/3.75),d=.72+.15*w,c=[-.045,0,-.005];const f=aim(orbit(c,d,60),c,30,t);return{focus:f,ap:5,ao:.6,aoR:.012,ex:1.05,vig:.9,bloom:.2,grain:.035};}};}
// ------------------------------------------------------------------ 149: two books that make one page
async function join(env){const D=K.world(env,{env:.03}),B=bigBook(D,{L:p416(),R:p417({cut:1})});B.position.x=0;const L=oldLight(D,[-.16,.40,-.36],[.20,0,0],.16,{a:1.2});K.fill(D,"#5A6E8C","#3A2A1C",.03);
 const A=K.tome(D,{w:.14,h:.22,T:.012,cover:"#3E4A3C",crough:.8,L:page({seed:62,side:-1,ar:.636,n:25,c:"#E2D8C2",px:1200}),R:page({seed:63,side:1,ar:.636,n:25,c:"#E2D8C2",px:1200})});
 const TT=HIT["149 they touch"],TF=HIT["149 the flame catches"],X0=.250+.150,x=track([[HIT["149 the small book comes"],.225],[949.70,.145],[950.20,.145],[950.60,.060],[950.75,.060],[TT,0,"hit"]]);const fl=K.flame(D,{fh:.036,k:3.6}),pl=new THREE.PointLight("#FFCE9A",0,2,1.6);pl.castShadow=false;pl.shadow.mapSize.set(1024,1024);pl.shadow.bias=-.0006;pl.shadow.radius=4;pl.shadow.camera.near=.01;D.add(pl);const lf=K.leaf(B,B.R.map,page({seed:64,side:-1,px:700}),{glow:.8});lf.visible=false;
 const X=.2505;return{scene:D,draw(s){const t=s.t,e=sm(TF,TF+.3,t);L.intensity=(.20+.55*sm(946.9,949,t))*flick(t)*(1-.62*e);A.position.set(X0+x(t),0,.02);A.rotation.y=.02*clamp(x(t)*4);fl.visible=e>.01;const w=lerp(.15,1,e)*(1+.05*Math.sin(t*19)+.03*Math.sin(t*31));fl.scale.set(w,w*(1+.12*Math.sin(clamp((t-TF)/.45)*PI)),w);fl.position.set(X+.001,.0190,.02);fl.rotation.z=.05*Math.sin(t*2.3);pl.position.set(X+.001,.058,.02);pl.intensity=.135*e*flick(t);
  const u=sm(946.85,949.0,t),c=lp([.1335,.018,Z25-.012],[X+.004,.0,.018],u);const f=aim(orbit(c,lerp(.345,.62,u),lerp(66,44,u)),c,24,t);return{focus:f-.0*u,ap:lerp(4,6,u),ao:.7,aoR:.02,ex:1.05,vig:.9,bloom:.35,grain:.035,at:{line144:(q=>[q[0]+6,q[1]+6])(px([.1385,.018,Z25]))},fade:1-sm(952.42,952.57,t)};}};}
export const SHOTS={"74":oneLine,"109":copy,"110":copy,"111":names,"112":turning(true),"115":turning(false),
 "113a":sentence({I:.09,d:.283,cx:.1335,cz:Z25-.0012,k:t=>1+.8*sm(704.75,705.0,t)*(1+.12*Math.sin(t*23)*(1-sm(705.2,705.5,t)))}),"114":sentence({I:.09,cx:.1335,cz:Z25-.0012,d:.283,dd:t=>.010*sm(707.1,709.5,t)}),
 // page 328 and page 316, both left-hand pages. Nobody noted how far down these lines stand, so they stand in the middle; the line that is lit lies between its neighbours
 "122":sentence({I:.22,at:{wesoon:[765,461]},sand:1,d:.33,cx:.095,seed:36,cz:-.012,left:{seed:45,lines:{10:"would not do. ",12:["wider, and entered the finest and most exten-",.42,1],13:"sive excavation in Nubia "},gap:[11]}}),
 "124a":sentence({I:.14,at:{mahomed:[960,461]},cx:.118,cz:-.012,seed:47,left:{seed:48,lines:{9:"Irby and Mangles, Mr. Beechey, and myself ;",10:["two servants, and Mahomed, a soldier sent to",0,.41]},gap:[11,12]}}),"149":join};
