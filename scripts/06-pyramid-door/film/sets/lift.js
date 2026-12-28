// Shot 6. cam way: a slab of granite closes the passage from wall to wall. cam lift: two iron bars under it, the stone goes up twice, and the dark under it grows until a man could crawl in.
import {THREE,V,clamp,lerp,noise,rng,mat,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {POSE,blendPose} from "/film/folk1818.js";
import {track,tracks,at} from "/film/rig.js";
import {HIT} from "/film/hits.js";
import {oilLamp,passage,slab,W,H,T} from "/film/granite.js";
import {gap6,ironBar,lay,wedge,rest,grit,puff,motes,RB,STEP} from "/film/levering.js";
import {arms,fistAt} from "/film/crew.js";
import {BZ,belzoni} from "/film/people.js";
import {solve,sprung,floor,block} from "/film/rig.js";
import {chock} from "/film/granite.js";
import {clothMat} from "/film/folk1818.js";
const LEAN=HIT["6 he leans on the wall"],H1=HIT["6 first heave"],H2=HIT["6 second heave"],TAP=HIT["6 stone tapped in"];
const lp=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k)),io=u=>{u=clamp(u);return u*u*(3-2*u);};
// ---- the first picture: he fills the passage; he leans aside on "slab", his palm lands on it, and there it is, from wall to wall
const L=LEAN,M=tracks({
 pel:[[21.4,[-.04,.315,1.22]],[21.72,[-.05,.325,1.22]],[L,[-.225,.300,1.25],"hit"],[L+.75,[-.250,.285,1.25]],[24.8,[-.250,.285,1.24]]],
 rot:[[21.4,[Math.PI,.34,0]],[21.72,[Math.PI,.30,0]],[L,[Math.PI-.10,.70,-.10],"hit"],[L+.75,[Math.PI-.12,.86,-.10]],[24.8,[Math.PI-.12,.88,-.10]]],
 sp:[[21.4,[.30,0,0]],[21.72,[.26,0,0]],[L,[.30,-.06,-.12],"hit"],[L+.75,[.36,-.10,-.16]],[24.8,[.38,-.10,-.16]]],
 hd:[[21.4,[-.10,-.30,0]],[21.8,[-.05,-.26,0]],[L,[-.12,-.46,.02]],[L+.85,[-.10,-.52,.06]],[24.0,[-.04,-.50,.08]],[24.8,[-.12,-.62,.06]]],
 shR:[[21.4,[.0,.02]],[L,[.05,.05],"hit"],[24.8,[.03,.05]]],shL:[[21.4,[.02,.02]]],
 wR:[[21.4,[.20,.36,.92]],[21.80,[.20,.42,.86]],[L,[.15,.63,.235],"hit"],[L+.7,[.15,.63,.235]],[24.8,[.15,.63,.235]]],
 eR:[[21.4,[.7,-.7,.4]],[L,[.8,-.7,.2]]],
 wL:[[21.4,[-.495,.62,.74]],[21.80,[-.495,.62,.74]],[L,[-.495,.56,.72]],[24.8,[-.495,.55,.72]]],eL:[[21.4,[-.3,-1,.4]]],
 aR:[[21.4,[.08,.09,1.40]],[L,[-.05,.09,1.44]],[24.8,[-.05,.09,1.44]]],aL:[[21.4,[-.20,.09,1.40]],[L,[-.42,.09,1.42]],[24.8,[-.42,.09,1.42]]],
 kR:[[21.4,[.35,.25,-1]]],kL:[[21.4,[-.35,.25,-1]]],tR:[[21.4,[.12,-.15,1]]],tL:[[21.4,[-.12,-.15,1]]],
 dR:[[21.4,[-.2,-.5,-.8]],[21.85,[0,.3,-.9]],[L-.12,[.02,.75,-.62]],[L,[.03,1,-.04],"hit"]],bR:[[21.4,[.3,.8,-.4]],[21.85,[0,.9,.4]],[L-.12,[0,.5,.75]],[L,[0,.04,1],"hit"]],
 dL:[[21.4,[.02,.55,-.85]]],bL:[[21.4,[1,0,0]]]});
const BR=track([[21.4,0],[L-.15,.009],[L+.5,0],[24.0,.008],[24.8,.002]]);
// the bars. z of the shelves, their heights, and how high the hands are while nobody presses
const LO=.270,HI=.352,ZR=.44,ZH=1.02;
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.05;D.background=new THREE.Color("#040405");const t0=performance.now();
 passage(D);const SL=group(D);slab(SL,0);const lift=group(D);
 const WR=wedge(lift,.452,3),WL=wedge(lift,-.458,9);
 // the bars: left Belzoni's, right the workman's
 const B=[{s:-1,b:ironBar(lift,1.22)},{s:1,b:ironBar(lift,1.22)}];for(const q of B)rest(lift,q.s*.258,ZR,LO,HI,q.s>0?5:12,q.s);
 const grp=blendPose(POSE.grip,POSE.fist,.12);
 const big=arms(lift,{sR:[-.06,.80,1.62],sL:[-.50,.78,1.58],wR:[-.18,.50,1.05],wL:[-.24,.50,1.20],eR:[.9,.2,.3],eL:[-1,.2,.3],dR:[0,-1,0],bR:[1,0,0],dL:[0,-1,0],bL:[-1,0,0]},{wool:1,grip:grp});
 const man=arms(lift,{sR:[.50,.74,1.60],sL:[.17,.76,1.62],wR:[.28,.50,1.20],wL:[.22,.50,1.05],eR:[1,.1,.3],eL:[-.9,.2,.3],dR:[0,-1,0],bR:[1,0,0],dL:[0,-1,0],bL:[-1,0,0]},{ua:.29,fa:.255,grip:grp,c:"#B9AE98"});
 const low=arms(lift,{sR:[.47,.30,1.55],wR:[.46,.14,.60],eR:[.4,1,.3],dR:[0,0,-1],bR:[.2,1,0]},{only:"R",ua:.30,fa:.27,grip:blendPose(POSE.grip,POSE.fist,.6),skin:"#654331",c:"#8E8470"});
 // light: a lamp held behind us, high on the right: it shows the slab and the hands and leaves the slit black. A small oil lamp stands by the left wall, where we can point at it
 // what lies beyond the stone is black, whatever lamp we hold: nobody has been in there
 {const q=mesh(lift,new THREE.BoxGeometry(1.3,.42,.01),new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false}),0,.245,.10);q.receiveShadow=false;}
 const key=new THREE.SpotLight("#FFD9B0",4.4,7,1.0,.6,.7);key.position.set(.26,1.00,2.10);key.target.position.set(-.05,.30,.1);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0006;key.shadow.normalBias=.004;key.shadow.radius=5;key.shadow.camera.near=.2;D.add(key,key.target);
 const LP=[-.40,0,.72],oil=oilLamp(lift,...LP);oil.rotation.y=2.9;const ol=new THREE.PointLight("#FFC890",.55,2.4,1.7);ol.position.set(-.34,.13,.70);lift.add(ol);
 // and it runs along both walls, so that we feel the passage
 const wl=new THREE.PointLight("#FFC890",.30,3,1.2);wl.position.set(-.40,.95,1.9);D.add(wl);
 const day=new THREE.DirectionalLight("#9DB4CC",.12);day.position.set(-.6,.9,3);D.add(day);
 const gr=grit(lift,gap6,[[H1+.05,120,-.5,.5],[H2+.06,120,-.5,.5],[TAP,60,-.5,.5]]),pf=puff(lift,gap6,[[H1+.05,260,-.5,.5],[H2+.06,260,-.5,.5],[TAP,120,-.5,.5]],{k:.007,size:22}),mo=motes(lift,90,[0,.5,.9],[.5,.4,.7]);
 // ---- how the bars move. h: the height of the hands on the bar when it is free; on: 0 free, 1 the bar stands between the shelf and the edge
 const free=track([[H1+.52,0],[H1+.80,.065],[H1+1.05,.065],[H1+1.28,0]]),hop=track([[H1+.70,0],[H1+1.05,1]]),pull=track([[TAP+.08,0],[TAP+.75,1]]);
 const push=track([[H1+.02,0],[H1+.27,0],[H1+.50,1,"hit"],[H2+.18,1],[TAP-.10,1.80],[TAP,2.0,"hit"]]);
 const way=group(D);chock(way,-.455,.05,.20,3);chock(way,.455,-.03,.20,8);const P0=solve(BZ,at(M,L+.4)),BE=belzoni(way,P0,{hit:[floor(0),block([-W/2-.2,.6,0],[.2,.8,6]),block([0,.8,0],[.8,.6,T/2])],coat:{sheen:0,mat:clothMat({sheen:.06})},head:{cell:.0040,beard:{n:1700,w:.0007},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F",cell:.0036}},hand:{cell:.0026,wrist:.022},loose:(x,y,z)=>.75*clamp((y-.45)/.2)});
 const LP2=[.415,0,.98],oil2=oilLamp(way,...LP2);oil2.rotation.y=-.6;
 console.warn("lift built",(performance.now()-t0).toFixed(0),"ms");
 return{scene:D,draw(s){const t=s.t,g=gap6(t);SL.position.y=g;way.visible=s.cam==="way";lift.visible=!way.visible;const fl=1+.05*Math.sin(9*t)+.03*Math.sin(23*t);
  if(way.visible){const p=at(M,t);p.br=BR(t);const P=solve(BZ,p),Pl=solve(BZ,{...sprung(M,t,2.4,.32),br:BR(t)});BE.pose(P,Pl,{});key.intensity=4.4*(1+.02*Math.sin(5*t));ol.position.set(LP2[0]-.05,.13,LP2[2]-.05);D.add(ol);ol.intensity=.7*fl;oil2.flame.scale.set(1,.93+.07*Math.sin(17*t)*Math.sin(5*t),1);const e=io((t-21.5)/3.3),f=dolly([.16,.70,2.95],[.13,.66,2.55],[.02,.52,.19],[.02,.49,.19],40,{...s,u:e},.002);return{focus:f-.3,ap:2.2,ex:1.9,grain:.03,vig:.42,bloom:.30,th:1.4,ao:.9,aoR:.10};}
  ol.position.set(-.34,.13,.70);for(const w of[WR,WL])w.position.z=.19+STEP*.5+.005-push(t)*STEP;
  const hu=hop(t),fr=free(t),pl=pull(t),yB=lerp(LO,HI,hu)+RB,out_=pl*pl*(3-2*pl);
  const H_=[];for(const q of B){const xB=q.s*lerp(.224,.296,hu),xA=q.s*lerp(.200,.252,hu),yA=g-RB-.0005-fr*.10-out_*.05,dz=ZR-.19,yb=yB+fr*.55+out_*.03;lay(q.b,xA,yA,.19,xB,yb,ZR,.10);if(out_>0)q.b.position.addScaledVector(q.b.dir,out_*.42);H_.push(q.b);}
  const k=.10+(ZH-.19);
  const h0=H_[0],h1=H_[1],ax=h=>[h.dir.x,h.dir.y,h.dir.z];
  // the shoulders come down over the bar when it is pressed
  const sk=track([[24.6,0],[H1-.30,.35],[H1-.02,.45],[H1+.34,-1],[H1+.60,-.8],[H1+1.1,.2],[H2-.25,.5],[H2,.5],[H2+.38,-1],[TAP-.05,-.9],[TAP+.4,0]])(t),up=.115*sk,dz=.06*sk;
  big.pose({sR:[-.40,.88+up,1.38+dz],sL:[-.60,.90+up,1.52+dz],eR:[-.8,.9,-.1],eL:[-1,.7,-.1]},{},{R:[h0.at_(k),ax(h0)],L:[h0.at_(k+.145),ax(h0)]});man.pose({sR:[.60,.84+up,1.44+dz],sL:[.43,.84+up,1.30+dz],eR:[1,.7,-.1],eL:[.8,.9,-.1]},{},{R:[h1.at_(k+.130),ax(h1)],L:[h1.at_(k),ax(h1)]});
  // the third arm: its fist lies against the stone and shoves it home
  const wz=WR.position.z+.258,back=track([[TAP+.10,0],[TAP+.9,.8]])(t);low.pose({sR:[.60,.24,wz+.66+back],wR:[.452,.150,wz+.093*1.03+back],eR:[1,.15,.1],dR:[-.02,-.05,-1],bR:[.25,1,0]});
  gr(t);pf(t);mo(t);key.intensity=4.4*(1+.02*Math.sin(5*t));ol.intensity=.55*fl;oil.flame.scale.set(1,.93+.07*Math.sin(17*t)*Math.sin(5*t),1);
  const e=io((t-24.7)/3.9),f=dolly([.06,.60,1.66],[.06,.56,1.58],[.01,.300,.19],[.01,.285,.19],[48,46],{...s,u:e},.002);
  return{focus:f-.05,ap:1.7,ex:1.85,grain:.03,vig:.42,bloom:.30,th:1.4,ao:.9,aoR:.10};}};}
