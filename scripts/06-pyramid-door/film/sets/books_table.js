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
const front=()=>K.boardTex(.244,.308,[["G. BELZONI",30,118,.05],["1820",26,172,.10]],{c:"#5A3A26",seed:6});
// "you": a bare right hand, with its forearm
export const YOU={skin:"#B8886A",palm:"#CF9F84",crease:"#5A3222",tip:"#AE6E58",cell:.0017,wrist:.05};
const fore=(o={})=>[{k:.022,s:[(()=>{const c=K.cone([0,-.045,0],[0,-.34,.012],.0262,.046,{k:.02,sq:[0,0,1,.82]});c.bn="palm";return c;})()]}];
export const bareHand=(D,p,s=1,o={})=>K.skinHand(D,p,s,{...YOU,cut:fore(),...o});
// ------------------------------------------------------------------ 109 and 110: one picture
async function copy(env,b){const D=K.world(env,{env:.045}),S=await copySheet(D);const L=oldLight(D,[-.6,.36,-.34],[-.05,0,.02],.62);K.fill(D);
 const P=group(D,CX+.035,.0052,.066);const pn=K.pen(P,"reed");pn.rotation.z=PI/2;P.rotation.y=.16;
 const f=front(),B=bigBook(D,{front:f.map,frontM:f.metal}),two=b.shot!=="109";B.visible=two;const L5=[0,1,2,3].map(i=>K.leaf(B,page({seed:60+i,side:1,px:700}),page({seed:70+i,side:-1,px:700}),{}));const R=K.track||track;
 let H=null;if(two){H=bareHand(D,K.POSE.grip,1);}
 const T1=HIT["110 a heavy book"],mo=K.motes(D,70,[-.4,.02,-.25,.5,.30,.25],{a:.28});const y=track([[T1-.62,.24],[T1,0,"hit"]]),x_=track([[T1-.62,.10],[T1-.05,0]]);
 return{scene:D,draw(s){const t=s.t,n=sm(683.25,683.75,t);L.position.set(lerp(-.60,.015,n),lerp(.36,.29,n),lerp(-.34,-.26,n));L.intensity=lerp(.95,.98,n)*flick(t);
  const T0=HIT["109 the copy lifts and lies down"],br=t=>Math.max(0,Math.sin((t-T0)*PI))*Math.exp(-0*(t-T0));const lf=.009*(sm(T0-.45,T0,t)*(1-sm(T0,T0+.4,t)))+.004*(.5-.5*Math.cos((t-T0)*PI))*sm(T0+.4,T0+1,t)+.012*sm(T1,T1+.07,t)*(1-sm(T1+.07,T1+.45,t));S.lift(lf,1,1,.45);S.word(.42*sm(683.4,683.9,t)*flick(t));P.position.y=.0052+.0;
  if(two){const u=sm(687.28,688.0,t),sh=1-u;B.position.set(BX+x_(t),y(t),0);B.rotation.z=.10*Math.min(1,y(t)/.08);B.set(sh);L5.forEach((q,i)=>{const w=sm(687.52+i*.10,688.28+i*.11,t);q.visible=t>687.72+i*.06;q.set(w,{off:lerp((3-i)*.0003,i*.0003,w)});});
   // the hand: lets the book down by its right edge, then takes the board by the corner and goes with it
   const back=sm(T1+.04,T1+.30,t),tk=sm(T1+.30,687.28,t),go=clamp((u)/.62),aw=sm(687.72,688.25,t);const e0=[BX+x_(t)+.250,y(t)+.020,.055],a=-PI*(1-go*.62)+PI;const ang=PI*go*.62,c1=[BX+.243*Math.cos(ang),.020+.250*Math.sin(ang),.085];let p=lp(e0,[BX+.285,.030,.09],back);p=lp(p,c1,tk);const off=lp([.055,.010,.050],[.050,.022,.045],tk);p=p.map((v,i)=>v+off[i]);p=lp(p,[BX+.34,.20,.36],aw);
   H.visible=t<688.3;H.to(K.blendPose(K.POSE.grip,{f:[[.62,.60,.30],[.70,.66,.34],[.78,.7,.36],[.86,.7,.36]],th:[.75,.60,.15,.25],sp:[-.06,0,.04,.09]},.75+.25*back*(1-tk)));H.set(p,[-.88,-.10+.35*go,-.42],[.10+.5*go,.95,.10]);}
  const u=sm(685.95,687.05,t)*.9+.1*sm(686.5,689.6,t),c=[lerp(CX+.012,.118,u),0,lerp(.012,.018,u)],d=lerp(.60,.84,u);const f=aim(orbit(c,d,lerp(46,48,u)),c,28,t);mo.at(t,.3+.7*sm(T1,T1+.2,t)*(1-sm(T1+.8,T1+2,t)));
  return{focus:f,ap:7,ao:.7,aoR:.02,ex:1.05,vig:.85,bloom:.2,grain:.035};}};}
// ------------------------------------------------------------------ 111: two names, two owners
async function names(env){const D=K.world(env,{env:.04}),S=await copySheet(D),B=bigBook(D,{L:page({seed:21,side:-1,blur:4.4,a:.8}),R:page({seed:22,side:1,blur:4.4,a:.8})});const L=oldLight(D,[-.30,.30,-.30],[.2,0,.02],.30);K.fill(D,"#5A6E8C","#3A2A1C",.10);const T1=HIT["111 Pieri lights up"],T2=HIT["111 Frediani lights up"];
 const l1=K.lamp(D,[.12,.13,-.02],[-.13,.07,.05],0,{shadow:0,a:1.2,c:"#FFF0D4",decay:1.4}),l2=K.lamp(D,[.40,.16,-.02],[.70,.12,.02],0,{shadow:0,a:1.2,c:"#FFF0D4",decay:1.4});
 // the dusty arm of the clerk, a bone in its fist
 const AG=group(D),h=K.skinHand(AG,K.blendPose(K.POSE.grip,K.POSE.fist,.25),1,{skin:"#A8704C",palm:"#C08E6C",crease:"#4A2A1A",tip:"#96583E",dirt:"#1E1812",dirtK:.75,cell:.0017,wrist:.05});K.sleeve(AG,{c:"#8C8066",dark:"#1C1610",l:.34,r:.047,s0:.085,dust:.5,amp:.008});const bo=K.bone(AG,0,{cell:.0012});bo.scale.setScalar(1.25);bo.position.set(.000,.074,-.036);bo.rotation.set(0,0,.10);
 const G=bag(D);G.position.set(.735,0,.045);G.rotation.y=-.22;const mo=K.motes(D,60,[-.3,.02,-.2,.8,.3,.2],{a:.3});
 const up=track([[690.35,0],[690.72,1.04],[690.85,1]]),wv=track([[691.72,0],[691.90,.34],[692.10,-.26],[692.30,.12],[692.5,0]]),by=track([[694.45,.34],[T2-.22,0,"hit"]]);
 return{scene:D,draw(s){const t=s.t,a=up(t),k1=sm(T1-.05,T1+.25,t)*(1-.75*sm(693.6,694.6,t)),k2=sm(T2-.05,T2+.25,t);L.intensity=.27*flick(t);l1.intensity=.55*k1;l2.intensity=.95*k2;
  AG.visible=t>690.3&&t<695;h.set([-.165,lerp(-.20,.045,a),.165-.02*a],[.10+wv(t)*.9,.86,-.42],[-.55,.25,.80]);AG.position.set(0,0,0);
  const q=clamp((t-T2+.22)/.4);G.visible=t>694.4;G.position.y=by(t);G.sink(t<T2-.22?0:1-.45*Math.exp(-q*5)*Math.cos(q*9));
  B.L.lit(.30*k1,.5,.53,.36,.02,.16,.06);B.R.lit(.30*k2,.5,.53,.36,.02,.16,.06);
  const u=sm(692.7,T2+.05,t),c=[lerp(.115,.445,u),0,.0];const f=aim(orbit(c,.77,47),c,30,t);mo.at(t);const n1=px([BX-.125,.02,-.01]),n2=px([BX+.10,.02,-.01]);
  return{focus:f,ap:6,ao:.7,aoR:.03,ex:1.05,vig:.8,bloom:.25,grain:.035,at:{pieri:[n1[0],n1[1]+20],frediani:[Math.max(660,n2[0]),n2[1]+20]}};}};}
// ------------------------------------------------------------------ pages that turn: 112 and 115
const slot=(x,w,H,{mx,lh,top})=>{const y=top+lh*12.6,X=mx+w*.02,L=w*.66;x.save();x.fillStyle="#120C08";x.beginPath();x.moveTo(X,y-lh*.46);x.quadraticCurveTo(X+L*.5,y-lh*.62,X+L,y-lh*.44);x.lineTo(X+L,y+lh*.42);x.quadraticCurveTo(X+L*.5,y+lh*.52,X,y+lh*.44);x.closePath();x.fill();x.fillStyle="#8E7A5C";for(const[a,r]of[[.10,.40],[.17,.30],[.80,.42],[.90,.32]]){x.beginPath();x.ellipse(X+L*a,y+lh*(.42-r*.8),lh*r*1.2,lh*r*.95,0,0,7);x.fill();}x.strokeStyle="#241A10";x.lineWidth=3;x.strokeRect(X-6,y-lh*.52,L+12,lh*1.02);x.restore();};
const thumbHold={f:[[.42,.50,.25],[.52,.58,.30],[.62,.62,.32],[.70,.62,.32]],th:[.80,.75,.10,.20],sp:[-.05,0,.05,.12]};
function sandGrains(D,n){const g=new THREE.IcosahedronGeometry(1,0),m=new THREE.MeshStandardMaterial({color:"#C6B38A",roughness:1});m.userData.plain=1;const I=new THREE.InstancedMesh(g,m,n);I.castShadow=I.receiveShadow=true;I.frustumCulled=false;D.add(I);const c=new THREE.Color(),R=rng(5);for(let i=0;i<n;i++)I.setColorAt(i,c.set("#C6B38A").multiplyScalar(.7+.5*R()));I.J=new THREE.Object3D();return I;}
function turning(fwd){return async env=>{const D=K.world(env,{env:.045}),S=await copySheet(D);const T=fwd?[[HIT["112 one leaf"],1.0],[HIT["112 another"],.98],[HIT["112 the last leaf, down on slab"],698.49-HIT["112 the last leaf, down on slab"]]]:[0,.3,.6,.9,1.25,1.7,2.2,2.8].map((a,i)=>[HIT["115 the pages go back"]+a,[.55,.55,.55,.58,.62,.68,.75,.85][i]]).concat([[716.55,1.02]]);
 const last=page({seed:31,side:1,blur:3,skip:i=>i>=11&&i<=13,draw:slot}),slope=(x,w,H,{mx,top,lh})=>{x.save();x.filter="blur(2.5px)";x.strokeStyle="#3A2A1C";x.lineWidth=5;const y=H*.62;x.strokeRect(w*.42,y-150,130,150);for(let i=0;i<46;i++){x.globalAlpha=.6;x.beginPath();x.moveTo(mx+i*w*.0155,y+90-i*4.4);x.lineTo(mx+i*w*.0155+46,y+150-i*4.0);x.stroke();}x.restore();};
 const B=bigBook(D,fwd?{L:page({seed:33,side:-1}),R:last}:{L:page({seed:35,side:-1,blur:3.2}),R:page({seed:34,side:1})});const n=T.length,V_=T.map((_,i)=>K.leaf(B,page({seed:80+i,side:1,px:900}),page({seed:90+i,side:-1,px:900}),{}));if(!fwd)V_[n-1].f.map=page({seed:36,side:1,blur:3.2,skip:i=>i>13&&i<23,draw:slope});
 const L=oldLight(D,[-.22,.27,-.30],[.26,0,.04],.42),bl=K.fill(D);const cold=K.lamp(D,[.45,.5,-.5],[.25,0,0],0,{shadow:0,c:"#8EA6C8"});const HD=bareHand(D,thumbHold,fwd?1:-1);const mo=K.motes(D,60,[0,.02,-.15,.5,.25,.18],{a:.35});
 // sand: a teaspoon of it in the fold; it slides to the foot of the book and over the edge
 let sand=null;if(!fwd){const N=1500,R=rng(9),A=Array.from({length:N},()=>[R(),(R()+R()+R()-1.5)/1.5,R(),R(),R()]);sand=sandGrains(D,N);const y0=B.y0-B.T*.66;sand.run=t=>{const T0=HIT["115 sand runs out of the book"],J=sand.J;for(let i=0;i<N;i++){const[a,q,c,d,e]=A[i],st=T0+a*.75+(1-c)*.10,go=e<.62?clamp((t-st)/.55):clamp((t-st)/.8)*.35;const z0=-.115+.215*(1-a)*(.75+.25*c)+ .01,run=go*(1.6-.6*go)*.12,z=z0+run*1.0,wd=.0062*(1-.35*go),x=BX+q*wd;let y=y0+.0012+Math.abs(q)*.0036+d*.0022*(1-Math.abs(q)),Z=z;const over=z-.151;if(over>0){const f=over*3.2;Z=.151+over*.55+d*.018*Math.min(1,over*40);y=Math.max(.0006+d*.0014*(over*20>1?1:0),y0-f*f*4-over*.6);}J.position.set(x+(over>0?(q*.02+(d-.5)*.02)*Math.min(1,over*30):0),y,Z);const r=(.00042+.00042*e)*(t>T0-.7||1?1:1);J.scale.setScalar(r);J.rotation.set(a*9+go*7,q*9,c*9);J.updateMatrix();sand.setMatrixAt(i,J.matrix);}sand.instanceMatrix.needsUpdate=true;};}
 const E=T.map(([a,d])=>[a,a+d]);
 return{scene:D,draw(s){const t=s.t;const U=E.map(([a,b])=>{const u=clamp((t-a)/(b-a));return u*u*(3-2*u)*.6+.4*(1-(1-u)**2.2)*1;});V_.forEach((q,i)=>{const u=U[i],w=fwd?u:1-u;const oR=(fwd?n-i:i+1)*.00028,oL=(fwd?i+1:n-i)*.00028;q.set(w,{back:!fwd,off:0});q.position.y=lerp(oR,oL,w);});
  B.updateMatrixWorld(true);L.intensity=.42*flick(t);
  // the hand: takes the corner of each leaf, goes with it a third of the way, comes back for the next; with the last one it goes all the way and smooths the fold
  const sg=fwd?1:-1,home=[BX+sg*.243,.026,.128];let p=home,k=0,rl=0;for(let i=0;i<n;i++){const[a,b]=E[i],nx=i+1<n?E[i+1][0]:1e9,lastOne=i===n-1,u=U[i];if(t<a-.0)break;const c=V_[i].at(.985,.90),q=[c.x,c.y,c.z],end=a+(b-a)*(lastOne?.86:Math.min(.46,(nx-a)/(b-a)*.55));if(t<=end){p=q;k=1;}else{const ce=(()=>{const uu=clamp((end-a)/(b-a)),w=uu*uu*(3-2*uu)*.6+.4*(1-(1-uu)**2.2),x=Math.cos(PI*w)*.2;return[BX+sg*x*1.0,.02+.21*Math.sin(PI*Math.min(1,w*1.05)),.12];})();const r=sm(end,lastOne?end+.35:Math.min(nx,end+.45),t);p=lastOne?lp(ce,fwd?[BX-.03,.040,.10]:[BX+.05,.05,.12],r):lp(ce,home,r);p[1]+=lastOne?0:.03*Math.sin(PI*r);k=0;rl=r;}}
  let dir=[-.62*sg,-.05,-.78],bk=[.12*sg,.93,-.05],off=[sg*.028+.0,.018,.098];const lst=E[n-1],s1=fwd?sm(698.75,699.1,t):0,s2=fwd?sm(699.15,699.75,t):0,s3=fwd?sm(699.95,700.7,t):sm(lst[1]+.0,lst[1]+.45,t);if(fwd&&s1>0){p=lp(p,[BX+.012,.030,lerp(.07,.10,0)-.12*0],s1);p=lp(p,[BX+.012,.028,.135],s2);dir=lp(dir,[-.30,-.10,-.95],s1);}if(s3>0){p=lp(p,[BX+sg*.36,.16,.42],s3);}
  HD.visible=fwd?t<700.75:t<lst[1]+.5;HD.to(fwd&&s1>0?K.blendPose(thumbHold,K.POSE.flat,s1*.8):k?thumbHold:K.blendPose(thumbHold,K.POSE.rest,.35*Math.sin(PI*clamp(rl))));HD.set(p.map((v,i)=>v+off[i]),dir,bk);
  sand?.run(t);cold.intensity=fwd?0:.9*sm(717.5,718.6,t);if(!fwd)L.intensity*=1-.45*sm(717.6,719,t);mo.at(t);let f;
  if(fwd){const u=sm(698.3,701.1,t),c=lp([BX+.03,.01,.02],[BX+.115,.018,.004],u);f=aim(orbit(c,lerp(.62,.47,u),lerp(52,60,u),lerp(-4,0,u)),c,28,t);}else{const u=sm(717.7,719.37,t),c=lp([BX+.0,.01,.03],[BX+.0,.010,.085],u);f=aim(orbit(c,lerp(.64,.36,u),lerp(52,46,u),lerp(5,0,u)),c,28,t);}
  return{focus:f,ap:fwd?8:7,ao:.6,aoR:.012,ex:1.05,vig:.85,bloom:.22,grain:.035,shutter:0};}};};}
// ------------------------------------------------------------------ one line in the dark: 113, 114, 122, 124
const hole=i=>i>=11&&i<=13;
function sentence(o={}){return async env=>{const D=K.world(env,{env:.02}),B=bigBook(D,{L:page({seed:41,side:-1}),R:page({seed:o.seed||42,side:1,skip:o.skip||hole,blur:4.6,px:2000,a:.8})});const L=oldLight(D,o.lp||[-.10,.30,-.32],[BX+.10,0,.0],o.I||.10);K.fill(D,"#5A6E8C","#3A2A1C",.02);const lf=K.leaf(B,B.R.map,page({seed:44,side:-1,px:600}),{});lf.visible=false;
 let sand=null;if(o.sand){const N=900,R=rng(19);sand=sandGrains(D,N+3);const A=Array.from({length:N},()=>[R(),(R()+R()+R()-1.5)/1.5,R(),R()]),y0=B.y0-B.T*.66;A.forEach(([a,q,c,d],i)=>{const J=sand.J;J.position.set(BX+q*.0058,y0+.0010+Math.abs(q)*.0034+d*.0024*(1-Math.abs(q)),lerp(-.13,.14,a));J.scale.setScalar(.0004+.0005*c);J.rotation.set(a*9,q*9,c*9);J.updateMatrix();sand.setMatrixAt(i,J.matrix);});
  sand.fall=t=>{["122 a grain of sand 1","122 a grain of sand 2","122 a grain of sand 3"].forEach((k,i)=>{const T0=HIT[k],u=clamp((t-T0+.35)/.9),J=sand.J,x=lerp(.004,.022+.016*i,u*(2-u)),p=B.surf(x,0);J.position.set(BX+x,p[1]+.0010+.004*Math.abs(Math.sin(u*9))*(1-u)**2,.012+.028*i+.02*u);J.scale.setScalar(.00095);J.rotation.set(u*14,i,u*9);J.updateMatrix();sand.setMatrixAt(N+i,J.matrix);});sand.instanceMatrix.needsUpdate=true;};}
 return{scene:D,draw(s){const t=s.t;const k=o.k?o.k(t):1;L.intensity=(o.I||.10)*flick(t)*k;sand?.fall(t);const c=[BX+(o.cx??.118),.018,o.cz??-.012],d=(o.d||.305)+(o.dd?o.dd(t):0);const f=aim(orbit(c,d,o.tilt||66),c,22,t,.0006);return{focus:f,ap:4,ao:.4,aoR:.01,ex:1.0,vig:1,bloom:.2,grain:.035};}};};}
// ------------------------------------------------------------------ 74: the light closes on one line
async function oneLine(env){const D=K.world(env,{env:.03});const B=bigBook(D,{L:page({seed:51,side:-1,blur:3.0,a:.92}),R:page({seed:52,side:1,blur:3.0,a:.92})});B.position.x=0;const L=oldLight(D,[-.50,.36,-.26],[0,0,.0],.62);K.fill(D,"#5A6E8C","#3A2A1C",.03);const lf=K.leaf(B,B.R.map,page({seed:53,side:-1,px:700}),{glow:.6});const T0=HIT["74 a page lies down"];
 const v=1-(.115+(.77/28)*(10+.5));return{scene:D,draw(s){const t=s.t,u=sm(430.35,431.62,t);L.intensity=.62*flick(t)*lerp(1,.045,u);lf.lift(.020*(1-sm(426,T0+.12,t))+.010*sm(T0+.2,T0+1.1,t)*(1-sm(T0+1.1,T0+2.0,t)));B.L.lit(1.25*sm(430.3,431.5,t)*flick(t),.5,v,lerp(.46,.37,u),lerp(.30,.0085,u),lerp(.3,.02,u),lerp(.3,.010,u));
  const w=clamp((t-430.03)/3.75),d=.72+.15*w,c=[-.045,0,-.005];const f=aim(orbit(c,d,60),c,30,t);return{focus:f,ap:5,ao:.6,aoR:.012,ex:1.05,vig:.9,bloom:.2,grain:.035};}};}
// ------------------------------------------------------------------ 149: two books that make one page
async function join(env){const D=K.world(env,{env:.03}),B=bigBook(D,{L:page({seed:41,side:-1}),R:page({seed:42,side:1,skip:hole,blur:4.6,px:2000,a:.8})});B.position.x=0;const L=oldLight(D,[-.32,.34,-.34],[.10,0,0],.16);K.fill(D,"#5A6E8C","#3A2A1C",.03);
 const A=K.tome(D,{w:.14,h:.22,T:.012,cover:"#3E4A3C",crough:.8,L:page({seed:62,side:-1,ar:.636,n:25,c:"#E2D8C2",px:1200}),R:page({seed:63,side:1,ar:.636,n:25,c:"#E2D8C2",px:1200})});
 const TT=HIT["149 they touch"],TF=HIT["149 the flame catches"],X0=.250+.150,x=track([[948.0,.62],[HIT["149 the small book comes"],.36],[949.62,.20],[949.95,.185],[950.55,.075],[950.72,.070],[TT,0,"hit"]]);const fl=K.flame(D,{fh:.026,k:3.6}),pl=new THREE.PointLight("#FFCE9A",0,2,1.6);pl.castShadow=true;pl.shadow.mapSize.set(1024,1024);pl.shadow.bias=-.0006;pl.shadow.radius=4;pl.shadow.camera.near=.01;D.add(pl);const lf=K.leaf(B,B.R.map,page({seed:64,side:-1,px:700}),{glow:.8});lf.visible=false;
 const X=.2475;return{scene:D,draw(s){const t=s.t,e=sm(TF,TF+.3,t);L.intensity=.16*flick(t)*(1-.55*e);A.position.set(X0+x(t),0,.02);A.rotation.y=.02*clamp(x(t)*4);fl.visible=e>.01;const w=lerp(.15,1,e)*(1+.05*Math.sin(t*19)+.03*Math.sin(t*31));fl.scale.set(w,w*(1+.12*Math.sin(clamp((t-TF)/.45)*PI)),w);fl.position.set(X+.001,.0205,.01);fl.rotation.z=.05*Math.sin(t*2.3);pl.position.set(X+.001,.044,.01);pl.intensity=.115*e*flick(t);
  const u=sm(946.85,950.95,t),c=lp([.118,.018,-.012],[X-.012,.0,.004],u);const f=aim(orbit(c,lerp(.40,.66,u),lerp(66,50,u)),c,24,t);return{focus:f-.0*u,ap:lerp(4,6,u),ao:.7,aoR:.02,ex:1.05,vig:.9,bloom:.35,grain:.035,fade:1-sm(952.42,952.57,t)};}};}
export const SHOTS={"74":oneLine,"109":copy,"110":copy,"111":names,"112":turning(true),"115":turning(false),
 "113a":sentence({I:.07,k:t=>1+.8*sm(704.75,705.0,t)*(1+.12*Math.sin(t*23)*(1-sm(705.2,705.5,t)))}),"114":sentence({I:.07,d:.305,dd:t=>.02*sm(707.1,709.5,t)}),"122":sentence({I:.13,sand:1,cx:.080,seed:36,skip:i=>i>=9&&i<=12,cz:-.012}),"124a":sentence({I:.10,cx:.10,seed:47}),"149":join};
