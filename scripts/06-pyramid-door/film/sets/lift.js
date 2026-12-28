// Shot 6. cam way: a slab of granite closes the passage from wall to wall. cam lift: two iron bars under it, the stone goes up twice, and the dark under it grows until a man could crawl in.
import {THREE,V,clamp,lerp,noise,rng,mat,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {POSE,blendPose} from "/film/folk1818.js";
import {track,tracks,at} from "/film/rig.js";
import {HIT} from "/film/hits.js";
import {oilLamp,passage,slab,W,H,T} from "/film/granite.js";
import {gap6,ironBar,lay,wedge,rest,grit,puff,motes,RB,STEP} from "/film/levering.js";
import {arms,fistAt} from "/film/crew.js";
const LEAN=HIT["6 he leans on the wall"],H1=HIT["6 first heave"],H2=HIT["6 second heave"],TAP=HIT["6 stone tapped in"];
const lp=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k)),io=u=>{u=clamp(u);return u*u*(3-2*u);};
// the bars. z of the shelves, their heights, and how high the hands are while nobody presses
const LO=.235,HI=.322,ZR=.44,ZH=1.02;
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.05;D.background=new THREE.Color("#040405");const t0=performance.now();
 passage(D);const SL=group(D);slab(SL,0);const lift=group(D);
 const WR=wedge(lift,.452,3),WL=wedge(lift,-.458,9);
 // the bars: left Belzoni's, right the workman's
 const B=[{x0:-.175,x1:-.215,xe:-.20,s:-1,b:ironBar(lift,1.22)},{x0:.205,x1:.245,xe:.23,s:1,b:ironBar(lift,1.22)}];for(const q of B)rest(lift,q.x0+q.s*.034,ZR,LO,HI,q.s>0?5:12,q.s);
 const grp=blendPose(POSE.grip,POSE.fist,.35);
 const big=arms(lift,{sR:[-.06,.80,1.62],sL:[-.50,.78,1.58],wR:[-.18,.50,1.05],wL:[-.24,.50,1.20],eR:[.9,.2,.3],eL:[-1,.2,.3],dR:[0,-1,0],bR:[1,0,0],dL:[0,-1,0],bL:[-1,0,0]},{wool:1,grip:grp});
 const man=arms(lift,{sR:[.50,.74,1.60],sL:[.17,.76,1.62],wR:[.28,.50,1.20],wL:[.22,.50,1.05],eR:[1,.1,.3],eL:[-.9,.2,.3],dR:[0,-1,0],bR:[1,0,0],dL:[0,-1,0],bL:[-1,0,0]},{ua:.29,fa:.255,grip:grp,c:"#B9AE98"});
 const low=arms(lift,{sR:[.47,.30,1.55],wR:[.46,.14,.60],eR:[.4,1,.3],dR:[0,0,-1],bR:[.2,1,0]},{only:"R",ua:.30,fa:.27,grip:blendPose(POSE.grip,POSE.fist,.6),skin:"#6E442C",c:"#8E8470"});
 // light: a lamp held behind us, high on the right: it shows the slab and the hands and leaves the slit black. A small oil lamp stands by the left wall, where we can point at it
 const key=new THREE.SpotLight("#FFD9B0",9,7,1.0,.6,1.5);key.position.set(.30,1.10,2.15);key.target.position.set(-.05,.30,.1);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0006;key.shadow.normalBias=.004;key.shadow.radius=5;key.shadow.camera.near=.2;D.add(key,key.target);
 const LP=[-.40,0,.72],oil=oilLamp(lift,...LP);oil.rotation.y=Math.PI*.75;const ol=new THREE.PointLight("#FFC890",.55,2.4,1.7);ol.position.set(-.34,.13,.70);lift.add(ol);
 const day=new THREE.DirectionalLight("#9DB4CC",.12);day.position.set(-.6,.9,3);D.add(day);
 const gr=grit(lift,gap6,[[H1+.05,120,-.5,.5],[H2+.06,120,-.5,.5],[TAP,60,-.5,.5]]),pf=puff(lift,gap6,[[H1+.05,260,-.5,.5],[H2+.06,260,-.5,.5],[TAP,120,-.5,.5]],{k:.030}),mo=motes(lift,90,[0,.5,.9],[.5,.4,.7]);
 // ---- how the bars move. h: the height of the hands on the bar when it is free; on: 0 free, 1 the bar stands between the shelf and the edge
 const free=track([[H1+.52,0],[H1+.80,.065],[H1+1.05,.065],[H1+1.28,0]]),hop=track([[H1+.70,0],[H1+1.05,1]]),pull=track([[TAP+.08,0],[TAP+.75,1]]);
 const push=track([[H1+.02,0],[H1+.27,0],[H1+.50,1,"hit"],[H2+.18,1],[TAP-.10,1.80],[TAP,2.0,"hit"]]);
 console.warn("lift built",(performance.now()-t0).toFixed(0),"ms");
 return{scene:D,draw(s){const t=s.t,g=gap6(t);SL.position.y=g;for(const w of[WR,WL])w.position.z=.19+STEP*.5+.005-push(t)*STEP;
  const hu=hop(t),fr=free(t),pl=pull(t),yB=lerp(LO,HI,hu)+RB,out_=pl*pl*(3-2*pl);
  const H_=[];for(const q of B){const xB=lerp(q.x0,q.x0+q.s*.072,hu),yA=g-RB-.0005-fr*.10-out_*.05,dz=ZR-.19,yb=yB+fr*.55+out_*.03;lay(q.b,q.xe-(q.xe-q.x0)*.3,yA,.19,xB,yb,ZR,.10);if(out_>0)q.b.position.addScaledVector(q.b.dir,out_*.42);H_.push(q.b);}
  const k=.10+(ZH-.19),press=clamp((lerp(.45,.30,hu)-H_[0].at_(k)[1])/.25);
  const h0=H_[0],h1=H_[1],nR=[.92,.30,.1],nL=[-.92,.30,.1],dR=[-.30,-.80,-.42],dL=[.30,-.80,-.42];
  const wBR=fistAt(h0.at_(k),dR,nR,1.13),wBL=fistAt(h0.at_(k+.150),dL,nL,1.13),wMR=fistAt(h1.at_(k+.135),dR,nR,1.03),wML=fistAt(h1.at_(k),dL,nL,1.03);
  // the shoulders come down over the bar when it is pressed
  const sk=track([[24.6,0],[H1-.30,.35],[H1-.02,.45],[H1+.34,-1],[H1+.60,-.8],[H1+1.1,.2],[H2-.25,.5],[H2,.5],[H2+.38,-1],[TAP-.05,-.9],[TAP+.4,0]])(t),up=.075*sk;
  big.pose({sR:[-.06,.80+up,1.60+.02*sk],sL:[-.50,.78+up,1.56+.02*sk],wR:wBR,wL:wBL,eR:[.8,.55,.5],eL:[-1,.35,.4],dR,bR:nR,dL,bL:nL});man.pose({sR:[.52,.74+up,1.55],sL:[.20,.76+up,1.60],wR:wMR,wL:wML,eR:[1,.4,.4],eL:[-.8,.5,.5],dR,bR:nR,dL,bL:nL});
  // the third arm: its fist lies against the stone and shoves it home
  const wz=WR.position.z+.258,back=track([[TAP+.10,0],[TAP+.9,.8]])(t);low.pose({sR:[.47,.36,wz+.60+back],wR:[.452,.150,wz+.093*1.03+back],eR:[.5,1,.2],dR:[-.02,-.05,-1],bR:[.25,1,0]});
  gr(t);pf(t);mo(t);const fl=1+.05*Math.sin(9*t)+.03*Math.sin(23*t);key.intensity=9*(1+.02*Math.sin(5*t));ol.intensity=.55*fl;oil.flame.scale.set(1,.93+.07*Math.sin(17*t)*Math.sin(5*t),1);
  const e=io((t-24.7)/3.9),f=dolly([.11,.56,1.62],[.11,.52,1.52],[.02,.27,.19],[.03,.245,.19],[47,45],{...s,u:e},.002);
  return{focus:f-.05,ap:2.6,ex:1.9,grain:.03,vig:.42,bloom:.30,th:1.4,ao:.9,aoR:.10};}};}
