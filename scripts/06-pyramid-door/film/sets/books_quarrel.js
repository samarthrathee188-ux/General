// The quarrel of the books: big book left, small book right, one candle between. Shots 136, 140, 141 (second half), 143, 145 (the page), 146
import {THREE,PI,clamp,lerp,V,rng,noise,mesh,group} from "/kit.js";
import {track} from "/film/rig.js";
import {HIT} from "/film/hits.js";
import * as K from "/film/books_kit.js";
import {gapDrawing,noonCard} from "/film/books_things.js";
import {bareHand} from "/film/books_table.js";
const {sm,eo,lp,aim,orbit,px,flick}=K;
const page=o=>K.tex(K.pageTex(o)),SMALL={seed:0,ar:.636,n:25,c:"#E2D8C2",px:1200};
const X1=-.205,X2=.275;               // the spine of the big book; the middle of the small one
const big=(D,o={})=>{const b=K.tome(D,{w:.24,h:.30,T:.018,cover:"#5A3A26",L:o.L||page({seed:11,side:-1}),R:o.R||page({seed:12,side:1}),...o});b.position.set(X1,0,0);return b;};
const small=(D,o={})=>{const t=K.boardTex(.144,.228,[["GIOVANNI",14.5,62,.06],["D\u2019ATHANASI",14.8,87,.03],["LONDON",10.5,166,.10],["1836",15,188,.08]],{c:"#4A5A46",cloth:1,seed:8,gold:"#F0D494",px:6000});const b=K.tome(D,{w:.14,h:.22,T:.011,cover:"#3E4A3C",crough:.8,front:t.map,frontM:t.metal,L:o.L||page({...SMALL,seed:62,side:-1}),R:o.R||page({...SMALL,seed:63,side:1})});return b;};
// the candle between them, in a brass foot; its light goes where it goes
function lit(D,I=1.0,o={}){const G=group(D),c=K.candleOn(G,[0,0,0],{h:.075});const L=K.lamp(D,[0,.12,0],[0,0,.1],I,{a:1.32,soft:6});const near=new THREE.PointLight("#FFCE9A",.02,.6,1.8);G.add(near);near.position.set(0,.125,.0);return{G,c,L,at(t,p,k=1){G.position.set(...p);c.sway(t);L.position.set(p[0],p[1]+.24,p[2]-.03);L.target.position.set(p[0]*.6,0,.10);L.intensity=I*k*flick(t);near.intensity=.02*k*flick(t);}};}
const CP=[.105,0,-.235];
function table2(env){const D=K.world(env,{env:.05,tb:{w:2.6,h:2.0}});K.fill(D,"#5A6E8C","#3A2A1C",.10);return D;}
const eye=(t,c=[.0,0,.0],d=.92,tilt=43)=>aim(orbit(c,d,tilt),c,30,t);
const LOOK={ap:5,ao:.7,aoR:.03,ex:1.05,vig:.8,bloom:.28,grain:.035};
// ------------------------------------------------------------------ 136
async function second(env){const D=table2(env),B=big(D),A=small(D),C=lit(D,1.35);A.set(1);const T1=HIT["136 the second book"],T2=HIT["136 the candle is moved"];const H=bareHand(D,K.POSE.grip,1),lf=K.leaf(B,B.R.map,page({seed:64,side:-1,px:700}),{glow:.7});
 const y=track([[T1-.80,.42],[T1,0,"hit"]]),x_=track([[T1-.80,.34],[T1-.04,.020],[T1+.35,.020],[T1+.72,0]]),r_=track([[T1-.8,.5],[T1,-.13],[T1+.35,-.13],[T1+.72,0]]);const mo=K.motes(D,70,[-.4,.02,-.25,.5,.3,.25],{a:.3});
 return{scene:D,draw(s){const t=s.t,q=sm(T2-.02,T2+.60,t);C.at(t,[lerp(CP[0],.62,q),CP[1]+.012*Math.sin(PI*q),lerp(CP[2],-.18,q)],1);A.position.set(X2+x_(t)-.070,y(t),.01);A.rotation.set(0,r_(t),0);A.visible=t>T1-.82;lf.lift(.0+.016*sm(849.7,849.95,t)*(1-sm(849.95,850.55,t)));
  // the hand sets the book down, pushes it straight with two fingers, goes; at 849 it is there again and takes the candle away
  const G=K.POSE.grip,F=K.blendPose(K.POSE.flat,K.POSE.rest,.5);if(t<846){const e=[X2+x_(t)+.105,y(t)+.018,.055],push=sm(T1+.05,T1+.30,t),aw=sm(T1+.85,T1+1.35,t);let p=lp(e,[X2+x_(t)+.135,.022,.075],push);p=lp(p,[X2+.36,.16,.40],aw);H.visible=t>T1-.82&&t<T1+1.4;H.to(K.blendPose(G,F,push*.8));H.set(p,lp([-.90,-.05,-.36],[-.92,-.06,-.32],push),[.12,.95,.12]);}
  else{const h=C.G.position,go=sm(T2+.05,T2+.75,t);H.visible=t>848.9&&t<T2+1.2;H.to(K.blendPose(G,K.POSE.fist,.15));const c=[h.x,h.y+.052,h.z];H.set([c[0]+.074,c[1]-.018,c[2]+.050],[-.86,.10,-.50],[.45,.42,.80]);}
  const u=sm(843.6,846.6,t),c=lp([.255,.0,.012],[0,0,.0],u);const f=eye(t,c,lerp(.60,.92,u),lerp(50,43,u));mo.at(t);return{focus:f,...LOOK};}};}
// ------------------------------------------------------------------ 140: the little picture of noon, and two words
async function knock(env){const D=table2(env),skip=i=>i>=10&&i<=13,B=big(D,{L:page({seed:14,side:-1,skip}),R:page({seed:15,side:1})}),A=small(D),C=lit(D,1.35);A.set(1);A.position.set(X2-.070,0,.01);const T1=HIT["140 the picture of noon"],T2=HIT["140 first knock"];const N=K.sheet(D,K.tex(noonCard()),.150,.086,{x:.122,z:.060,ry:-.03,curl:.0014,glow:.15,b:.4}),H=bareHand(D,K.POSE.rest,1),mo=K.motes(D,50,[-.4,.02,-.25,.4,.3,.25],{a:.3});
 const lf=K.leaf(B,page({seed:16,side:1,px:900}),page({seed:14,side:-1,skip}),{glow:.7});lf.visible=true;
 return{scene:D,draw(s){const t=s.t,br=sm(870.3,871.1,t),k=sm(T2-.10,T2+.18,t);C.at(t,[lerp(.20,.03,br),0,CP[2]],1);
  const d=sm(T1-.45,T1,t);N.position.set(.122+.10*(1-d),.0+.10*(1-d)+.0014*Math.max(0,Math.sin(clamp((t-T2)/.16)*PI)),.060+.10*(1-d));N.rotation.y=-.03+.35*(1-d);N.visible=t>868.9;const turn=sm(869.75,870.55,t);lf.set(turn,{});
  B.L.lit(0,.5,.5,.1,.1);lf.b.lit(.10*k*flick(t),.5,1-(.115+.77/28*12.2),.30,.034,.10,.02);
  // one hand: lays the picture down, turns the leaf, knocks beside the words
  const p0=[.122+.10*(1-d)+.082,.030+.10*(1-d),.130+.10*(1-d)],cr=lf.at(.98,.90),p1=[cr.x+.030,cr.y+.018,cr.z+.095],p2=[X1+.055,.085,.150],kb=[X1+.030,.0660,.110];const a=sm(T1+.10,869.78,t),b=sm(870.50,870.95,t),ap=sm(870.95,T2-.16,t);let p=lp(p0,p1,a);p=lp(p,p2,b);p=lp(p,kb,ap);p[1]+=.030*sm(T2-.20,T2-.07,t)*(1-sm(T2-.07,T2,t))+.012*sm(T2,T2+.10,t);const aw=sm(872.0,873.2,t);p=lp(p,[X1+.36,.20,.46],aw);const fs=sm(870.55,871.0,t);H.visible=t<873.3;H.to(K.blendPose(K.blendPose(K.POSE.flat,K.POSE.rest,.8),K.blendPose(K.POSE.fist,K.POSE.rest,.12),fs));H.set(p,lp([-.70,-.08,-.70],[-.55,-.50,-.62],fs),lp([.05,.95,-.10],[-.10,.90,-.48],fs));
  const u=sm(869.7,871.6,t),c=lp([.0,0,.0],[X1+.02,.01,.004],u*.62);const f=eye(t,c,lerp(.92,.70,u),lerp(43,48,u));mo.at(t);const w=px([X1-.120,.024,-.010]);return{focus:f,...LOOK,ap:6,at:{atcairo:[w[0],w[1]+16,1.12]}};}};}
// ------------------------------------------------------------------ 141, second half: Salt's paper over Athanasi's
// Athanasi's sheet, his words still wet on it (141a); Salt's own sheet from shot 96, in the hand and the blue sleeve of shot 96, comes down on top of them
import {script} from "/film/books_script.js";
const written=(D,w,h,o,lines,hnd)=>{const S=2200/w,[c,x]=K.paperTex(2200,Math.round(2200*h/w),o);K.strokes(script(K.cr,lines,hnd)).ink(x,S,9);return K.sheet(D,K.tex(c,{an:16}),w,h,{curl:.003,seed:o.seed,glow:.1});};
async function covered(env){const D=table2(env),B=big(D),A=small(D),C=lit(D,1.35);A.set(1);A.position.set(X2+.02,0,-.06);B.position.z=-.075;const L=(s,x,y)=>({s,x,y});
 const S1=written(D,.32,.21,{seed:23,c:"#DCCFB2",fox:10},[L("the consul dug at the pyramids and",.024,.032),L("he was only",.024,.060),L("the servant of",.030,.112),L("Mr. Salt",.096,.166)].slice(2),{z:.0125,pw:.0021,press:1});
 const S2=written(D,.34,.26,{seed:19,c:"#F0E8D4",fox:4},[L("The direct manner in which he dug",.045,.036),L("down upon the door affords, however,",.029,.056),L("the most incontestible proof that",.029,.076)],{z:.0066,pw:.0012,press:1});
 const S3=(()=>{const S=2200/.34,[q,x]=K.cnv(2200,Math.round(2200*.26/.34));const m=S2.mat.map;x.drawImage(m.image,0,0);K.strokes(script(K.cr,[L("chance had nothing",.026,.124),L("to do with the",.026,.170),L("discovery",.100,.216)],{z:.0122,pw:.0021,press:1})).ink(x,S,9);m.image=q;m.needsUpdate=true;return S2;})();
 const G=group(D),H=K.skinHand(G,K.POSE.flat,1,{skin:"#DDB295",palm:"#E2BBA0",crease:"#7A4636",tip:"#C98270",veins:0,cell:.0017,wrist:.05});K.sleeve(G,{c:"#2E3E58",dark:"#080C14",r:.040,l:.34,s0:.075,linen:"#ECE6D8",cuff:"#ECE6D8",sheen:.3});
 const T1=HIT["141 Salt's paper comes over it"],T2=HIT["141 second knock"],Z=.205;
 return{scene:D,draw(s){const t=s.t;C.at(t,[.075,0,-.10],1.0);S1.position.set(-.012,.0,Z-.012);S1.rotation.y=.05;
  const v=clamp((t-T1+.52)/.52),e=1-(1-v)**2.2,fall=v*v*(3-2*v);S2.position.set(lerp(.50,.010,e),.0032+.150*(1-fall),lerp(Z+.24,Z+.008,e));S2.rotation.y=lerp(.30,-.035,e);S2.visible=t>T1-.55;S2.lift(.022*(1-v)+.007*(1-sm(T2-.06,T2,t)),0,0,.5);
  const dn=sm(T2-.13,T2,t)*(1-sm(T2+.10,T2+.3,t)),up=sm(T1+.15,T2-.2,t)*(1-dn),aw=sm(T2+.40,T2+1.05,t);let p=[S2.position.x+.196,S2.position.y+.020+.022*up,S2.position.z+.100];p=lp(p,[.50,.15,.50],aw);G.visible=S2.visible;H.to(K.blendPose(K.POSE.flat,K.POSE.rest,.20+.25*up));K.place(G,p,[-.80,-.06-.10*up,-.58],[.02,.97,-.12]);
  const c=[.03,0,Z-.005];const f=eye(t,c,.66,50);return{focus:f,...LOOK,at:{servant:[960,232]}};}};}
// ------------------------------------------------------------------ 143: one drawing, twice
async function twice(env){const D=table2(env),B=big(D),A=small(D),C=lit(D,1.4);A.position.set(X2,0,.0);const gd=K.tex(gapDrawing()),g2=K.tex(gapDrawing({seed:9})),S1=K.sheet(D,gd,.212,.139,{curl:.0010,glow:.2,b:.4}),S2=K.sheet(D,g2,.212,.139,{curl:.0010,glow:.2,b:.4,seed:3});const T1=HIT["143 one drawing slides over the other"],T2=HIT["143 they fit"],b1=[X1+.124,.0258,.012],b2=[X2+.0,.0172,.012];const x=track([[T1,b2[0]],[T1+.10,b2[0]+.006],[T2,b1[0],"hit"]]);const lf=K.leaf(B,B.R.map,page({seed:65,side:-1,px:700}),{});lf.visible=false;
 const H=bareHand(D,K.POSE.flat,1),mo=K.motes(D,50,[-.4,.02,-.25,.4,.3,.25],{a:.3});
 return{scene:D,draw(s){const t=s.t;C.at(t,[(b1[0]+b2[0])/2-.02,0,-.235],1);const pop=(S,T0,b,dx)=>{const u=sm(T0-.62,T0,t);S.visible=t>T0-.62;S.position.set(b[0]+dx*(1-u),b[1]+.16*(1-u),b[2]+.56*(1-u));S.rotation.y=.4*(1-u)*Math.sign(dx);S.rotation.x=0;};pop(S1,902.0,b1,.18);pop(S2,903.6,b2,.22);
  if(t>T1){const v=x(t),k=clamp((b2[0]-v)/(b2[0]-b1[0]));S2.position.set(v,lerp(b2[1],b1[1]+.0016,sm(0,.35,k))+.010*Math.sin(PI*k),b2[2]);S2.rotation.y=.05*Math.sin(PI*k)+0;}
  // a hand lays each of them down and later draws the right one across
  const F=K.blendPose(K.POSE.flat,K.POSE.rest,.45),slide=t>T1-.5;let p,vis=true;if(t<902.75){const u=sm(902.05,902.7,t);p=lp([S1.position.x+.115,S1.position.y+.022,S1.position.z+.085],[.30,.20,.45],u);}else if(t<905){const u=sm(903.65,904.4,t),i=sm(902.7,902.98,t);p=lp([S2.position.x+.115,S2.position.y+.022,S2.position.z+.085],[.42,.20,.45],u);if(t<902.98)p=lp([.30,.20,.45],p,i);vis=t<904.45;}else{const i=sm(T1-.55,T1-.05,t),o=sm(T2+.18,T2+.85,t);p=[S2.position.x+.118,S2.position.y+.020,S2.position.z+.082];p=lp([.46,.20,.45],p,i);p=lp(p,[.52,.26,.80],o);vis=t>T1-.55&&t<T2+.9;}H.visible=vis;H.to(F);H.set(p,[-.80,-.08,-.58],[.05,.96,-.10]);
  const f=eye(t,[-.005,0,.0],.83,47);mo.at(t);return{focus:f,...LOOK};}};}
// ------------------------------------------------------------------ 145, first half: Salt's page 205
const SP=["who have gone up.  Frediani, who was employed","by the Pasha, went mad at Sennaar, and",""," — no great loss to the world."];
async function saltpage(env){const D=K.world(env,{env:.03});const W=.14,H=.225,PX=2600,w=Math.round(PX*W/H),lh=PX*.0415,top=PX*.115,mx=w*.13;const c=K.pageTex({seed:71,px:PX,ar:W/H,n:20,c:"#E2D8C2",top:.115,bot:.115+20*.0415,blur:6.4,a:.85,skip:i=>i<5,draw:(x)=>{x.save();x.fillStyle="#1E1710";x.font=K.SERIF(lh*.70);K.soft(x,w,PX,12.5,y=>{y.fillStyle="#2A211A";let z0=lh*.70;y.font=K.SERIF(z0);z0*=(w-2*mx)/y.measureText(SP[0]).width;y.font=K.SERIF(z0);y.fillText(SP[0],mx,top+lh*.6);y.fillText(SP[1],mx,top+lh*1.6);y.fillText(SP[3],mx,top+lh*4.5);},.9);const z=lh*1.13;x.font=K.SERIF(z);const s="destroyed all his papers",q=x.measureText(s).width;x.textAlign="center";x.fillText(s,w/2,top+lh*3.15);x.restore();}});
 const m=K.tex(c,{an:16}),S=K.sheet(D,m,W,H,{curl:.003,seed:5,glow:.3});const L=K.lamp(D,[-.32,.20,-.16],[0,0,-.04],.36,{a:1.1});K.fill(D,"#5A6E8C","#3A2A1C",.05);const v=1-(top+lh*2.85)/PX,zz=(.5-v)*H;
 return{scene:D,draw(s){const t=s.t,u=sm(920.95,921.45,t);L.intensity=.36*flick(t)*lerp(1,.30,u);S.mat.lit(.50*u*flick(t),.5,v,lerp(.60,.40,u),lerp(.3,.020,u),.10,lerp(.2,.012,u));S.lift(.004*(.5+.5*Math.sin(t*2.1)),1,1,.5);const cc=[0,.002,zz+.004];const f=aim(orbit(cc,lerp(.29,.275,sm(918.8,921.7,t)),62,-5),cc,26,t);return{focus:f,ap:6,ao:.5,aoR:.006,ex:1.05,vig:.9,bloom:.2,grain:.035};}};}
// ------------------------------------------------------------------ 146: one shut book, and the flame where the flame of the gap stands (1159, 586)
async function alone(env){const D=K.world(env,{env:.04,tb:{w:3,h:2.2}});const A=small(D),C=lit(D,1.2);A.set(1);A.position.set(-.215,0,.035);A.rotation.y=.10;const T1=HIT["146 his book is shut"];K.fill(D,"#5A6E8C","#3A2A1C",.05);const mk=K.sheet(D,K.tex(K.paperTex(200,64,{seed:2,fox:0})[0]),.052,.016,{curl:0});mk.visible=false;
 const c=[-.045,.045,.0],pos=orbit(c,.62,38),mo=K.motes(D,60,[-.3,.01,-.1,.1,.12,.2],{a:.35});aim(pos,c,40,0,0);const HF=.098,r=V(1159/960-1,1-586/540,.5).unproject(K.camera).sub(K.camera.position).normalize(),k=(HF-pos[1])/r.y,F=[pos[0]+r.x*k,0,pos[2]+r.z*k];const lf=[0,1,2].map(i=>K.leaf(A,page({...SMALL,seed:66+i,side:1,px:500}),page({...SMALL,seed:69+i,side:-1,px:500}),{}));const TX=932.2062;
 return{scene:D,draw(s){const t=s.t,sh=clamp((t-T1+.16)/.30);A.set(sm(0,1,sh)*.72+.28);lf.forEach((q,i)=>{q.visible=false;});C.at(t,F,1);const e=1-sm(TX-.42,TX-.04,t);C.L.intensity*=e;D.environmentIntensity=.04*e;C.G.traverse(o=>{if(o.isMesh&&o!==C.c.flame&&o.material.isMeshStandardMaterial)o.material.color.setScalar?0:0;});const f=aim(pos,c,40,t,0);mo.at(t,.3+.7*sm(T1,T1+.15,t)*(1-sm(T1+.5,T1+1.8,t)));return{focus:Math.hypot(pos[0]+.14,pos[1],pos[2]-.035),ap:3,ao:.8,aoR:.03,ex:1.05,vig:.8,bloom:.3,grain:.035};}};}
export const SHOTS={"136":second,"140":knock,"141b":covered,"143":twice,"145a":saltpage,"146":alone};
