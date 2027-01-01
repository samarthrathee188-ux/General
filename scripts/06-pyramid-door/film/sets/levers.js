// The slab from the side, our wall taken away. cam levers: shot 70 (the bars, the stone goes up twice), 71 (nobody knows where to look). cam take and under: shot 72. The place between the second man and the third stays empty; in line 163 somebody stands in it.
import {THREE,V,clamp,lerp,rng,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {clothMat,POSE,blendPose} from "/film/folk1818.js";
import {track,solve,floor,block} from "/film/rig.js";
import {HIT} from "/film/hits.js";
import {slab,oilLamp,W,H,T} from "/film/granite.js";
import {BZ,belzoni} from "/film/people.js";
import {WM,workman,gripBar,lookAt,mixPose} from "/film/crew.js";
import {AT,athanasi} from "/film/athan.js";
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
 const turn=b.lines[0].cam==="turn",sink=t=>io((t-(404.4+(836.8-833.1)*.35))/.12);
 const POSES=[
  t=>{const k=pr[0](t),p=kneel(.10,2.40,k,{s:1.12,hy:.35});p.br=br(t,0);if(turn){const q=sink(t);p.shR=[-.012*q,.04];p.shL=[-.012*q,.04];p.sp=[p.sp[0]+.03*q,p.sp[1],0];p.hd=[p.hd[0],p.hd[1]+.10*q,0];}return gripBar(BZ,p,{R:[BA.at_(1.98),[BA.dir.x,BA.dir.y,BA.dir.z]],L:[BA.at_(1.80),[BA.dir.x,BA.dir.y,BA.dir.z]]},1.13);},
  t=>{const k=pr[1](t),p=kneel(.0,1.93,k,{hy:.75});p.br=br(t,1);return gripBar(BW,p,{R:[BA.at_(1.62),[BA.dir.x,BA.dir.y,BA.dir.z]],L:[BA.at_(1.47),[BA.dir.x,BA.dir.y,BA.dir.z]]},1.0);},
  t=>{const k=pr[2](t),p=kneel(-.235,1.36,k,{hy:.65});p.br=br(t,2);return gripBar(BW,p,{R:[BB.at_(1.13),[BB.dir.x,BB.dir.y,BB.dir.z]],L:[BB.at_(.99),[BB.dir.x,BB.dir.y,BB.dir.z]]},1.0);},
  // the small one: his left hand on the iron, his right hand on the stone. He pushes it home when the slab is up
  t=>{const k=pr[3](t),zs=.19+STEP*.5+.005-push(t)*STEP+.262,go=io((t-P2-.35)/.7),p=kneel(.03,.99,lerp(k,.3,go),{hy:.95,hp:-.1,s:.97,tw:-.20,roll:.05});p.br=br(t,3);gripBar(BV,p,{L:[BB.at_(.76),[BB.dir.x,BB.dir.y,BB.dir.z]]},.96);const w=[.41,.165,zs+.085],w2=[.24,.36,.68];p.wR=w.map((v,i)=>lerp(v,w2[i],go));p.dR=[-.05,lerp(.05,-.3,go),-1];p.bR=[.35,1,0];p.eR=[1,.35,.4];return p;}];
 const P=(i,t)=>POSES[i](t);barAt(LONG,BA,G1-.5);barAt(SHORT,BB,G1-.5);const c=.0105;
 const men=[belzoni(D,solve(BZ,P(0,G1-.2)),{hit,cell:.0105,coat:{mat:clothMat({sheen:.12})},dust:.36,head:{cell:.0045,beard:{n:1500,w:.0008},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F",cell:.0040}},hand:{cell:.0030,wrist:.022}}),
  workman(D,solve(BW,P(1,G1-.2)),{hit,cell:c,skin:"#6F4B38",c:"#7E745F",hcell:.0045,hc:.0030}),workman(D,solve(BW,P(2,G1-.2)),{hit,cell:c,skin:"#5E3E2D",c:"#736A56",bare:1,hcell:.0045,hc:.0030,capC:"#8C826E",face:"finati"}),workman(D,solve(BV,P(3,G1-.2)),{hit,cell:c,skin:"#7A5540",c:"#837963",hcell:.0045,hc:.0030,capC:"#6A7078",face:"finati"})];
 // ---- 129 and 135, the same picture again with one man more: he stands in the place that was empty. In 129 it is the second lift of shot 70, frame for frame; in 135 the stone is up, and he turns round
 const cm=b.lines[0].cam,five=cm==="five",IN=801.30,CL=t=>five?Math.min(t,IN)-HIT["129 the same heave, one chest more"]+G2:turn?404.4+(t-833.1)*.35:t,TU=HIT["135 he turns round"];
 const hipY=track([[TU+.20,0],[TU+1.05,1]]),cheY=track([[TU+.10,0],[TU+.80,1]]),hdY=track([[TU,0],[TU+.62,1]]),p5=press(.04);
 const PX=[.435,1.69],A5=t=>{const c=CL(t),k=five?p5(c):.05,h=turn?hipY(t):0,ch=turn?cheY(t):0,yaw=PI-.10-1.75*h,c_=Math.cos(yaw-PI),s_=Math.sin(yaw-PI),r=(a,q)=>[PX[0]+a*c_+q*s_,PX[1]-a*s_+q*c_],q1=r(.10,.38),q2=r(-.10,.34),fw=[Math.sin(yaw),Math.cos(yaw)],p={pel:[PX[0],lerp(.395,.335,k)*.97,PX[1]-.04*k*(1-h)],rot:[yaw,lerp(lerp(.40,.78,k),.10,h),0],sp:[lerp(lerp(.20,.42,k),.06,h),-.62*Math.max(0,ch-h)-.30*h,0],hd:[lerp(.30,0,ch),lerp(-.05,-.36,k),0],shR:[five?.016:0,.04],shL:[0,.04],br:.006*Math.sin(t*2.5+.8)*(1+.3*Math.sin(t*.9)),aR:[q1[0],.075,q1[1]],aL:[q2[0],.075,q2[1]],kR:[fw[0]+.2*c_,-.5,fw[1]-.2*s_],kL:[fw[0]-.2*c_,-.5,fw[1]+.2*s_],tR:[-fw[0]*.35,-.55,-fw[1]*.35],tL:[-fw[0]*.35,-.55,-fw[1]*.35],eR:[.8,.1,.5],eL:[-.8,.1,.5],wR:[PX[0]+.2,.4,PX[1]-.4],wL:[PX[0]-.2,.4,PX[1]-.4],dR:[0,-.3,-1],bR:[.4,1,0],dL:[0,-.3,-1],bL:[-.4,1,0]};
  const g=gripBar(AT,{...p,sp:[...p.sp]},{R:[BA.at_(1.30),[BA.dir.x,BA.dir.y,BA.dir.z]],L:[BA.at_(1.15),[BA.dir.x,BA.dir.y,BA.dir.z]]},.94);if(!turn)return g;
  // he lets go of the iron, and his hands come to rest on his thighs
  const u=io((t-TU-.02)/.55),P_=solve(AT,{...p,wR:undefined,wL:undefined}),f=V(fw[0],0,fw[1]),sd=V(c_,0,-s_),at_=(S,a,y,z)=>{const q=V(...P_.J.pel).addScaledVector(sd,a).addScaledVector(f,z);return[q.x,q.y+y,q.z];},wr=at_("R",.15,.03,.22),wl=at_("L",-.15,.03,.22),mix_=(a,c)=>a.map((v,i)=>lerp(v,c[i],u));
  p.wR=mix_(g.wR,wr);p.wL=mix_(g.wL,wl);p.dR=mix_(g.dR,[f.x-.25*sd.x,-.45,f.z-.25*sd.z]);p.dL=mix_(g.dL,[f.x+.25*sd.x,-.45,f.z+.25*sd.z]);p.bR=mix_(g.bR,[.3*sd.x,1,.3*sd.z]);p.bL=mix_(g.bL,[-.3*sd.x,1,-.3*sd.z]);p.eR=mix_(g.eR,[sd.x-f.x*.5,-.2,sd.z-f.z*.5]);p.eL=mix_(g.eL,[-sd.x-f.x*.5,-.2,-sd.z-f.z*.5]);
  // the head goes first and ends at the big man's face: past us, up, and down again
  const H0=solve(AT,p).J.hd,to=V(.10-H0[0],1.02-H0[1],2.36-H0[2]).normalize(),from=V(.10,-.18,-1).normalize(),k_=hdY(t),an=lerp(Math.atan2(from.x,from.z),.62,k_),el=lerp(-.18,to.y*.5,k_)+.10*io((t-836.5)/.2)*(1-io((t-836.85)/.25))-.16*io((t-836.85)/.3);
  p.hd=lookAt(AT,p,[Math.sin(an)*Math.cos(el),Math.sin(el),Math.cos(an)*Math.cos(el)]);return p;};
 const face=new THREE.PointLight("#FFD0A0",0,2.6,1.3);face.position.set(1.05,.42,1.95);if(turn)D.add(face);
 const NEW=five||turn?athanasi(D,solve(AT,A5(five?801.0:TU+.5)),{hit,cell:.0085,hc:.0026,hcell:.0026}):null;
 // ---- one lamp on the floor in front of the slab, on our side: it stands their shadows on the far wall
 const LP=[.40,0,.86],oil=oilLamp(D,...LP);oil.rotation.y=.4;const key=new THREE.SpotLight("#FFD6A6",3.2,7,1.35,.4,1.05);key.position.set(.72,.20,.52);key.target.position.set(-.55,.50,1.75);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0006;key.shadow.normalBias=.006;key.shadow.radius=6;key.shadow.camera.near=.08;D.add(key,key.target);
 const near=new THREE.PointLight("#FFC890",.55,2.2,1.5);near.position.set(.34,.14,.80);D.add(near);const sl=new THREE.PointLight("#FFD0A0",2.0,2.4,1.1);sl.position.set(.55,.72,1.0);D.add(sl);const cool=new THREE.DirectionalLight("#9DB4CC",.35);cool.position.set(1.4,2,2.4);D.add(cool);
 const gr=grit(D,gap70,[[G1+.05,150,-.5,.72],[G2+.06,150,-.5,.72],[P2,50,-.5,.7]]),pf=puff(D,gap70,[[G1+.05,240,-.5,.7],[G2+.06,240,-.5,.7]],{k:.010,size:46}),mo=motes(D,140,[0,.6,1.3],[.55,.5,1.6],{size:.0026,a:.4});
 console.warn("levers built",(performance.now()-t0).toFixed(0),"ms",men.reduce((a,m)=>a+m.cells(),0),"points");let ms=0,nf=0;
 // repair 1, shot 129: the heave stops dead, the four we know go dark, and one light comes up on the one we left out. He is the only thing that still moves
 const own=new Set(),dim=[];if(five){const tag=o=>{if(!o||typeof o!=="object"||own.has(o))return;if(o.isObject3D)o.traverse(q=>q.material&&own.add(q.material));};Object.values(NEW).forEach(tag);D.traverse(o=>{const m=o.material;if(m&&m.color&&!own.has(m)&&!dim.some(d=>d[0]===m))dim.push([m,m.color.clone()]);});}
 const him=new THREE.SpotLight("#FFDDB4",0,4,.34,.7,1.0);him.position.set(1.75,1.05,1.15);him.target.position.set(.42,.50,1.52);him.castShadow=true;him.shadow.mapSize.set(1024,1024);him.shadow.bias=-.0006;him.shadow.normalBias=.006;him.shadow.radius=4;if(five)D.add(him,him.target);
 return{scene:D,draw(s){const rt=s.t,t=CL(rt),T0=performance.now(),g=gap70(t),dk=five?1-.84*io((rt-801.06)/.24):1;if(five){for(const[m,c]of dim)m.color.copy(c).multiplyScalar(dk);him.intensity=9*io((rt-801.36)/.30);}SL.position.y=g;for(const w of[WR,WL])w.position.z=.19+STEP*.5+.005-push(t)*STEP;barAt(LONG,BA,t);barAt(SHORT,BB,t);
  const fl=1+.05*Math.sin(9*t)+.03*Math.sin(23*t);sl.intensity=2.0*(.25+.75*dk);cool.intensity=.35*dk;key.intensity=3.2*(.45+.55*dk)*(1+.03*Math.sin(9*t)+.02*Math.sin(23*t));near.intensity=.55*fl;oil.flame.scale.set(1,.93+.07*Math.sin(17*t)*Math.sin(5*t),1);
  men.forEach((m,i)=>{const p=P(i,t),Q=solve([BZ,BW,BW,BV][i],p);m.pose(Q,Q,i===3?{R:POSE.fist}:i===0?{R:POSE.grip,L:POSE.grip}:{});});if(NEW){const on_=turn||rt>=IN;NEW.show(on_);if(on_){face.intensity=turn?.62*io((rt-TU)/.6):0;const Q=solve(AT,A5(rt));NEW.pose(Q,Q,turn?{R:blendPose(POSE.grip,FLAT,io((rt-TU-.02)/.3)),L:blendPose(POSE.grip,FLAT,io((rt-TU-.02)/.3))}:{},turn?{lid:rt>834.9&&rt<835.02?.02:.64,yaw:track([[TU-.1,0],[TU+.05,-.35],[835.5,0],[836.3,0],[836.45,-.40],[837.4,-.34]])(rt),pitch:track([[836.5,0],[836.62,.28],[836.8,.28],[836.95,-.22],[837.4,-.10]])(rt),browL:.6+1.6*io((rt-836.5)/.12)*(1-io((rt-837.0)/.2)),browR:.6,smile:.25}:{lid:.6});}}gr(t);pf(five&&rt>801.06?t+(rt-801.06)*9:t);mo(t);ms+=performance.now()-T0;if(nf++%16===2)console.warn("carry",(ms/nf).toFixed(0));
  const f=dolly(CAM,CAM,LOOK,LOOK,FOV,s,.0012);return{focus:f-.1,ap:2,ex:1.6,grain:.03,vig:.45,bloom:.3,th:1.3,ao:.95,aoR:.08};}};}
