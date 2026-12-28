// The slab from the side, our wall taken away. cam levers: shot 70 (the bars, the stone goes up twice), 71 (nobody knows where to look). cam take and under: shot 72. The place between the second man and the third stays empty; in line 163 somebody stands in it.
import {THREE,V,clamp,lerp,rng,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {clothMat,POSE,blendPose} from "/film/folk1818.js";
import {track,solve,floor,block} from "/film/rig.js";
import {HIT} from "/film/hits.js";
import {slab,oilLamp,W,H,T} from "/film/granite.js";
import {BZ,belzoni} from "/film/people.js";
import {WM,workman,gripBar,lookAt,mixPose} from "/film/crew.js";
import {gap70,passageCut,ironBar,lay,wedge,rest,grit,puff,motes,RB,STEP} from "/film/levering.js";
const PI=Math.PI,G1=HIT["70 heave"],G2=HIT["70 heave again"],P1=HIT["70 a stone tapped in"],P2=HIT["70 another stone"];
const io=u=>{u=clamp(u);return u*u*(3-2*u);},FLAT=blendPose(POSE.flat,POSE.rest,.35);
export const CAM=[2.66,.62,2.66],LOOK=[.02,.43,.98],FOV=39;
const LONG={x:.235,zr:.62,lo:.267,hi:.350,L:2.12},SHORT={x:-.215,zr:.42,lo:.262,hi:.345,L:1.22};
// how hard they lean on the iron: 0 waiting, up before the push, down with it
const press=d=>track([[398,0],[G1-.40+d,0],[G1-.02+d,-.35],[G1+.42+d,1],[P1-.02,.95],[P1+.10+d,.80],[P1+.42+d,-.15],[G2-.05+d,-.35],[G2+.42+d,1],[P2-.02,.95],[P2+.2+d,.8],[P2+1.1+d,.10],[P2+2.6,.05]]);
const hop=track([[P1+.08,0],[P1+.42,1]]),lift_=track([[P1+.03,0],[P1+.22,1],[P1+.38,1],[P1+.56,0]]),rel=track([[P2+.15,0],[P2+1.0,1]]);
const push=track([[G1,0],[G1+.55,.0],[P1-.02,.92],[P1+.02,1,"hit"],[G2+.55,1],[P2-.02,1.92],[P2+.02,2,"hit"]]);
const barAt=(q,b,t)=>{const h=hop(t),f=lift_(t),r=rel(t),g=gap70(t),yB=lerp(q.lo,q.hi,h)+RB+f*.03+.0;lay(b,q.x,g-RB-.0005-f*.05-r*.035,.19,q.x+(q.x>0?.03:-.03)*h,yB+f*.03,q.zr,.10);b.position.addScaledVector(b.dir,r*.10);return b;};
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.05;D.background=new THREE.Color("#040405");const t0=performance.now();
 passageCut(D);const SL=group(D);slab(SL,0);const cams=new Set(b.lines.map(l=>l.cam));
 const WR=wedge(D,.42,3),WL=wedge(D,-.45,9);rest(D,LONG.x+.02,LONG.zr,LONG.lo,LONG.hi,5,1);rest(D,SHORT.x-.02,SHORT.zr,SHORT.lo,SHORT.hi,12,-1);const BA=ironBar(D,LONG.L),BB=ironBar(D,SHORT.L);
 const hit=[floor(0),block([-W/2-.2,.6,0],[.2,.8,6]),block([0,H+.2,0],[1,.2,6])];
 // ---- who is where. z: hips; hands: where on the iron
 const kneel=(x,z,k,o={})=>({pel:[x,lerp(.40,.335,k)*(o.s||1),z-.05*k],rot:[PI+(o.yaw||0),lerp(.42,.80,k),o.roll||0],sp:[lerp(.22,.44,k),o.tw||0,0],hd:[o.hy??.55,lerp(-.10,-.42,k)+(o.hp||0),0],shR:[.0,.04],shL:[0,.04],aR:[x+.11,.075,z+.40],aL:[x-.11,.075,z+.36],kR:[.2,-.5,-1],kL:[-.2,-.5,-1],tR:[.04,-.55,.35],tL:[-.04,-.55,.35],eR:[.8,.25,.5],eL:[-.8,.25,.5],wR:[x+.2,.4,z-.4],wL:[x-.2,.4,z-.4],dR:[0,-.3,-1],bR:[.4,1,0],dL:[0,-.3,-1],bL:[-.4,1,0]});
 const BW=WM(1.66),BV=WM(1.60,{sw:.160}),pr=[0,.05,.02,.08].map(press);
 const br=(t,i)=>.006*Math.sin(t*(2.1+i*.23)+i*1.7)*(1+1.2*clamp((t-P2)/1.2)*Math.exp(-(t-P2)*.4));
 const POSES=[
  t=>{const k=pr[0](t),p=kneel(.10,2.40,k,{s:1.12,hy:.35});p.br=br(t,0);return gripBar(BZ,p,{R:[BA.at_(1.98),[BA.dir.x,BA.dir.y,BA.dir.z]],L:[BA.at_(1.80),[BA.dir.x,BA.dir.y,BA.dir.z]]},1.13);},
  t=>{const k=pr[1](t),p=kneel(.0,1.93,k,{hy:.75});p.br=br(t,1);return gripBar(BW,p,{R:[BA.at_(1.62),[BA.dir.x,BA.dir.y,BA.dir.z]],L:[BA.at_(1.47),[BA.dir.x,BA.dir.y,BA.dir.z]]},1.0);},
  t=>{const k=pr[2](t),p=kneel(-.235,1.36,k,{hy:.65});p.br=br(t,2);return gripBar(BW,p,{R:[BB.at_(1.13),[BB.dir.x,BB.dir.y,BB.dir.z]],L:[BB.at_(.99),[BB.dir.x,BB.dir.y,BB.dir.z]]},1.0);},
  // the small one: his left hand on the iron, his right hand on the stone. He pushes it home when the slab is up
  t=>{const k=pr[3](t),zs=.19+STEP*.5+.005-push(t)*STEP+.262,go=io((t-P2-.35)/.7),p=kneel(.03,.99,lerp(k,.3,go),{hy:.95,hp:-.1,s:.97,tw:-.20,roll:.05});p.br=br(t,3);gripBar(BV,p,{L:[BB.at_(.76),[BB.dir.x,BB.dir.y,BB.dir.z]]},.96);const w=[.41,.165,zs+.085],w2=[.24,.36,.68];p.wR=w.map((v,i)=>lerp(v,w2[i],go));p.dR=[-.05,lerp(.05,-.3,go),-1];p.bR=[.35,1,0];p.eR=[1,.35,.4];return p;}];
 const P=(i,t)=>POSES[i](t);barAt(LONG,BA,G1-.5);barAt(SHORT,BB,G1-.5);const c=.0105;
 const men=[belzoni(D,solve(BZ,P(0,G1-.2)),{hit,cell:.0105,coat:{mat:clothMat({sheen:.12})},dust:.36,head:{cell:.0045,beard:{n:1500,w:.0008},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F",cell:.0040}},hand:{cell:.0030,wrist:.022}}),
  workman(D,solve(BW,P(1,G1-.2)),{hit,cell:c,skin:"#6F4B38",c:"#7E745F",hcell:.0045,hc:.0030}),workman(D,solve(BW,P(2,G1-.2)),{hit,cell:c,skin:"#5E3E2D",c:"#736A56",bare:1,hcell:.0045,hc:.0030,capC:"#8C826E",face:"finati"}),workman(D,solve(BV,P(3,G1-.2)),{hit,cell:c,skin:"#7A5540",c:"#837963",hcell:.0045,hc:.0030,capC:"#6A7078",face:"finati"})];
 // ---- one lamp on the floor in front of the slab, on our side: it stands their shadows on the far wall
 const LP=[.40,0,.86],oil=oilLamp(D,...LP);oil.rotation.y=.4;const key=new THREE.SpotLight("#FFD6A6",3.2,7,1.35,.4,1.05);key.position.set(.72,.20,.52);key.target.position.set(-.55,.50,1.75);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0006;key.shadow.normalBias=.006;key.shadow.radius=6;key.shadow.camera.near=.08;D.add(key,key.target);
 const near=new THREE.PointLight("#FFC890",.55,2.2,1.5);near.position.set(.34,.14,.80);D.add(near);const sl=new THREE.PointLight("#FFD0A0",2.0,2.4,1.1);sl.position.set(.55,.72,1.0);D.add(sl);const cool=new THREE.DirectionalLight("#9DB4CC",.35);cool.position.set(1.4,2,2.4);D.add(cool);
 const gr=grit(D,gap70,[[G1+.05,150,-.5,.72],[G2+.06,150,-.5,.72],[P2,50,-.5,.7]]),pf=puff(D,gap70,[[G1+.05,240,-.5,.7],[G2+.06,240,-.5,.7]],{k:.010,size:46}),mo=motes(D,140,[0,.6,1.3],[.55,.5,1.6],{size:.0026,a:.4});
 console.warn("levers built",(performance.now()-t0).toFixed(0),"ms",men.reduce((a,m)=>a+m.cells(),0),"points");let ms=0,nf=0;
 return{scene:D,draw(s){const t=s.t,T0=performance.now(),g=gap70(t);SL.position.y=g;for(const w of[WR,WL])w.position.z=.19+STEP*.5+.005-push(t)*STEP;barAt(LONG,BA,t);barAt(SHORT,BB,t);
  const fl=1+.05*Math.sin(9*t)+.03*Math.sin(23*t);key.intensity=3.2*(1+.03*Math.sin(9*t)+.02*Math.sin(23*t));near.intensity=.55*fl;oil.flame.scale.set(1,.93+.07*Math.sin(17*t)*Math.sin(5*t),1);
  men.forEach((m,i)=>{const p=P(i,t),Q=solve([BZ,BW,BW,BV][i],p);m.pose(Q,Q,i===3?{R:POSE.fist}:i===0?{R:POSE.grip,L:POSE.grip}:{});});gr(t);pf(t);mo(t);ms+=performance.now()-T0;if(nf++%16===2)console.warn("carry",(ms/nf).toFixed(0));
  const f=dolly(CAM,CAM,LOOK,LOOK,FOV,s,.0012);return{focus:f-.1,ap:2,ex:1.6,grain:.03,vig:.45,bloom:.3,th:1.3,ao:.95,aoR:.08};}};}
