// The gap under the slab, seen from both sides. One number for the gap at any time: gapAt(t).
// cam gap: shots 6 and 7. Belzoni kneels in front of the stone, leans aside, heaves, goes down on his chest, and does not fit.
import {THREE,V,clamp,lerp,noise,rng,mat,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {candle,cloth,clothMat,handFrame,hand,POSE,blendPose} from "/film/folk1818.js";
import {cone} from "/film/clay.js";
import {track,tracks,warp,at,sprung,solve,floor,block} from "/film/rig.js";
import {HIT,RUN} from "/film/hits.js";
import {oilLamp,passage,slab,chock,granite,W,H,T} from "/film/granite.js";
import {BZ,belzoni,liveHand,lp} from "/film/people.js";
const PI=Math.PI;
const LEAN=HIT["6 he leans on the wall"],H1=HIT["6 first heave"],H2=HIT["6 second heave"],TAP=HIT["6 stone tapped in"],IN=HIT["7 his shoulder goes in"],STOP=HIT["7 his shoulder stops dead"],BREATH=HIT["7 he breathes"],AWAY=HIT["8 the other man goes away"],DRAG=RUN["8 his drags, the light sways at each"];
// .20 m when he finds it, .36 m for the workman. Two heaves; at the end of the second he holds it up until the stones are under, and it comes down on them
export const gapAt=track([[H1+.02,.20],[H1+.34,.292],[H1+.52,.280,"hit"],[H2+.02,.280],[H2+.38,.374],[TAP-.07,.372],[TAP,.360,"hit"]]);
// the keys below were set by eye; these are the moments that the sound list gives them
const Wp=warp([[21.5,21.5],[22.36,LEAN-.66],[23.05,LEAN],[24.75,H1-.30],[25.08,H1],[25.46,H1+.36],[26.45,H2-.42],[26.90,H2],[27.30,H2+.38],[27.52,TAP+.02],[28.05,TAP+.50],[28.62,IN-.33],[28.98,IN],[29.52,STOP],[40,40+STOP-29.52]]);
// ---- what he does, in seconds of the film
const M=tracks(Wp.all({
 pel:[[21.5,[-.03,.335,1.24]],[22.36,[-.02,.340,1.24]],[23.05,[-.235,.350,1.25]],[24.75,[-.235,.36,1.26]],[25.05,[-.225,.42,1.25]],[25.46,[-.225,.33,1.19]],[26.45,[-.225,.35,1.22]],[26.86,[-.225,.42,1.24]],[27.30,[-.225,.325,1.17]],[27.62,[-.225,.36,1.18]],[28.05,[-.225,.47,1.08]],[28.62,[-.220,.255,1.10]],[28.98,[-.215,.185,1.175]],[29.52,[-.205,.172,1.035],"hit"],[30.6,[-.205,.172,1.050]]],

 rot:[[21.5,[PI,.72,0]],[22.36,[PI,.72,0]],[23.05,[PI-.05,.70,-.16]],[24.75,[PI-.04,.66,-.12]],[25.05,[PI-.04,.58,-.08]],[25.46,[PI-.04,.86,-.05]],[26.45,[PI-.04,.70,-.08]],[26.86,[PI-.04,.60,-.08]],[27.30,[PI-.04,.90,-.05]],[27.62,[PI-.03,.95,0]],[28.05,[PI,1.30,0]],[28.62,[PI+.03,1.50,.02]],[28.98,[PI+.05,1.54,.02]],[29.52,[PI+.06,1.54,.02],"hit"]],
 sp:[[21.5,[.30,0,0]],[22.36,[.30,0,0]],[23.05,[.36,.12,-.10]],[24.75,[.32,.05,-.06]],[25.05,[.22,0,-.03]],[25.46,[.46,0,0]],[26.45,[.34,.04,-.04]],[26.86,[.22,0,-.03]],[27.30,[.48,0,0]],[27.62,[.35,0,0]],[28.05,[.10,.05,-.05]],[28.62,[-.12,.12,-.24]],[28.98,[-.10,.16,-.38]],[29.52,[-.08,.18,-.46],"hit"]],
 hd:[[21.5,[-.05,-.55,0]],[22.36,[-.10,-.62,0]],[23.05,[-.28,-.55,-.05]],[24.75,[-.15,-.45,0]],[25.46,[-.10,-.62,0]],[26.45,[-.18,-.50,0]],[27.30,[-.10,-.66,0]],[28.05,[-.15,-.75,0]],[28.62,[-.30,-.62,.10]],[28.98,[-.42,-.56,.20]],[29.52,[-.46,-.60,.26]],[30.3,[-.46,-.56,.28]],[31.1,[-.56,-.60,.32]],[34.4,[-.56,-.60,.32]],[36.2,[-.52,-.50,.34]]],
 shR:[[21.5,[.02,.03]],[22.36,[.02,.03]],[23.05,[0,0]],[27.6,[0,0]],[28.05,[.02,.02]],[28.98,[.05,.02]],[29.52,[.065,.02],"hit"]],shL:[[21.5,[0,0]],[28.05,[.02,0]],[28.98,[.0,0]]],
 // right hand: flat on the stone; down to the bar; both heaves; to the floor; in under the slab
 wR:[[21.5,[.27,.655,.235]],[22.45,[.27,.655,.235]],[22.95,[.02,.60,.36]],[23.9,[-.09,.55,.76]],[24.75,[-.09,.575,.76]],[25.08,[-.09,.58,.76]],[25.46,[-.09,.305,.76]],[26.5,[-.09,.39,.76]],[26.90,[-.09,.58,.76]],[27.30,[-.09,.29,.76]],[27.52,[-.02,.24,.70]],[27.92,[.10,.050,.50]],[28.55,[.10,.050,.50]],[28.72,[.13,.085,.26]],[28.98,[.150,.058,.03]],[29.52,[.170,.052,-.175],"hit"]],
 eR:[[21.5,[.9,-.5,.2]],[23.05,[.8,-.3,.5]],[27.5,[.8,-.2,.6]],[28.05,[1,.1,.5]],[28.7,[1,.1,.3]],[29.1,[.8,-.5,.1]]],
 wL:[[21.5,[-.235,.30,.86]],[22.36,[-.235,.30,.86]],[23.05,[-.36,.36,.80]],[23.7,[-.25,.46,.62]],[24.75,[-.25,.485,.62]],[25.08,[-.25,.49,.62]],[25.46,[-.25,.285,.62]],[26.5,[-.25,.345,.62]],[26.90,[-.25,.49,.62]],[27.30,[-.25,.275,.62]],[27.52,[-.34,.20,.58]],[27.98,[-.40,.050,.46]],[31,[-.40,.050,.46]]],
 eL:[[21.5,[-.7,-.1,.7]],[23.2,[-.8,-.2,.6]],[27.5,[-.8,-.2,.6]],[28.05,[-1,.1,.5]],[28.98,[-1,.4,.5]]],
 aR:[[21.5,[.10,.10,1.33]],[22.36,[.10,.10,1.33]],[23.05,[-.09,.10,1.36]],[27.75,[-.09,.10,1.36]],[28.15,[-.06,.13,1.52]],[28.65,[.0,.085,1.98]],[29.0,[.0,.085,2.00]],[29.52,[.0,.085,1.955]]],
 aL:[[21.5,[-.17,.10,1.33]],[22.36,[-.17,.10,1.33]],[23.05,[-.37,.10,1.36]],[27.95,[-.37,.10,1.36]],[28.35,[-.38,.13,1.60]],[28.85,[-.38,.085,2.02]],[29.52,[-.38,.085,1.96]]],
 kR:[[21.5,[.30,.3,-1]],[27.9,[.30,.3,-1]],[28.4,[.6,-.5,-.6]],[28.7,[.3,-1,-.1]]],kL:[[21.5,[-.30,.3,-1]],[28.1,[-.30,.3,-1]],[28.6,[-.6,-.5,-.6]],[28.9,[-.3,-1,-.1]]],
 tR:[[21.5,[.12,-.25,1]],[31,[.15,-.25,1]]],tL:[[21.5,[-.12,-.25,1]],[31,[-.15,-.25,1]]],
 dR:[[21.5,[-.10,1,-.05]],[22.42,[-.10,1,-.05]],[22.95,[-.3,.4,-1]],[24.0,[-1,.15,-.35]],[27.30,[-1,.15,-.35]],[27.6,[-.4,-.5,-1]],[27.92,[.10,.02,-1]],[28.98,[.05,.08,-1]],[29.52,[.16,.05,-1]]],
 bR:[[21.5,[0,.05,1]],[22.42,[0,.05,1]],[22.95,[0,1,.4]],[24.0,[-.1,1,.3]],[27.30,[-.1,1,.3]],[27.92,[.1,1,0]],[29.52,[.18,1,.1]]],
 dL:[[21.5,[.35,-.35,-.8]],[23.05,[.5,-.3,-.7]],[24.0,[1,.15,-.35]],[27.30,[1,.15,-.35]],[27.6,[.3,-.4,-1]],[27.98,[-.15,.02,-1]]],bL:[[21.5,[.3,1,.2]],[24.0,[.1,1,.3]],[27.30,[.1,1,.3]],[27.98,[0,1,0]]],
}));
// where the stones are, and how far the fist is from the one on the right
const PUSH=track([[H2-1.25,[.375,1.75]],[H2-.10,[.375,0]],[H2+.40,[.375,0]],[TAP-.10,[.045,0]],[TAP+.10,[.045,0]],[TAP+1.15,[.045,1.75]]]);
// how far the candle is on the other side. It is carried nearer; from "somebody" it goes away and does not stop
// each drag is a knee put forward: the light goes on by a jerk, dips and swings to one side, and rests
const candleZ=track([[30.10,-3.6],[31.38,-.66],[AWAY,-.66],...DRAG.slice(1).flatMap((d,i)=>{const z=-.66-[.16,.36,.70,1.25,1.95,2.75,3.6,4.5,5.4,6.3,7.2][i];return[[DRAG[i]+.40,z],[d,z]];}),[40.7,-8.6]]),sway=t=>{let s=0,h=0;DRAG.forEach((d,i)=>{const u=t-d;if(u<0||u>.75)return;const k=Math.sin(Math.PI*Math.min(1,u/.55))*Math.exp(-u*1.4);s+=(i%2?-1:1)*k;h+=k;});return[s,h];};
// closed on the bar, flat on stone
const BR=track([[21.5,0],[LEAN,.006],[H1-.5,0],[H1-.06,.012],[H1+.15,.010],[H1+.55,-.004],[H2-.4,0],[H2-.05,.012],[TAP-.05,.011],[TAP+.12,-.004],[IN-.5,.004],[IN-.05,.013],[BREATH,.012],[BREATH+.42,-.003],[31.7,.012],[32.9,0],[34.2,.009],[35.6,0],[37.0,.009],[38.5,0],[39.8,.009],[41,0]]);
const poseAt=t=>{const p=at(M,t);p.br=BR(t);return p;};
const FIST=blendPose(POSE.grip,POSE.fist,.25),FL=blendPose(POSE.flat,POSE.rest,.35),RE=blendPose(POSE.flat,POSE.rest,.18);
const SPREAD={...RE,sp:[-.20,-.05,.10,.26],f:RE.f.map(q=>q.map(v=>v*.35))};const reachK=track([[AWAY-.04,0],[AWAY+.32,1],[AWAY+.95,1],[AWAY+1.8,0]]);
const gripR=track(Wp.keys([[22.9,0],[23.2,.15],[24.2,.15],[24.6,1],[27.34,1],[27.6,0]])),gripL=track(Wp.keys([[23.6,.2],[24.1,1],[27.34,1],[27.62,0]]));
const REST={pel:[-.2,.46,1.15],rot:[PI,1.15,0],sp:[.10,0,0],hd:[-.1,-.55,0],shR:[.02,.01],shL:[.02,.01],wR:[.06,.16,.40],eR:[1,-.1,.5],wL:[-.44,.16,.42],eL:[-1,-.1,.5],aR:[-.04,.10,1.62],aL:[-.36,.10,1.62],kR:[.3,-.6,-1],kL:[-.3,-.6,-1],tR:[.12,-.25,1],tL:[-.12,-.25,1],dR:[0,0,-1],bR:[0,1,0],dL:[0,0,-1],bL:[0,1,0]};
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.035;D.background=new THREE.Color("#040405");const t0=performance.now();
 passage(D);const SL=group(D);slab(SL,0);for(const[x,z,h,s]of[[-.49,.05,.20,3],[.49,-.03,.20,8]])chock(D,x,z,h,s);
 const C2=chock(D,.50,.02,.36,8),C1=chock(D,-.50,.02,.36,3);
 // beyond the stone: a candle in a thin hand. It comes, and it goes away, and it takes the light with it
 const c=group(D),cd=candle(c,{h:.165,r:.0135,seed:6,fh:.040,k:3.2,foot:0}),cl=new THREE.SpotLight("#FFCE9A",1,8,.84,.75,2);cl.castShadow=true;cl.shadow.mapSize.set(1024,1024);cl.shadow.bias=-.0008;cl.shadow.normalBias=.004;cl.shadow.radius=4;cl.shadow.camera.near=.06;cl.position.set(0,.200,.0);cl.target.position.set(-.28,.10,1);c.add(cl,cl.target);const cb=new THREE.PointLight("#FFCE9A",.3,3,2);cb.position.set(0,.21,-.02);c.add(cb);
 const HN={skin:"#6A4632",palm:"#8A6048",crease:"#24130C",nail:"#A88672",tip:"#7A4A38",thin:.86,cell:.0027,wrist:.42,w:[.20,.13,.09]},th=hand(c,POSE.grip,-1,HN);handFrame(th,[.075*.80+.035*.60,.052,-.075*.60+.035*.80],[-.80,0,.60],[.60,0,.80]);
 // his iron bar: its foot under the edge of the stone, its head in his fists
 const bar=mesh(D,new THREE.CapsuleGeometry(.014,1.05,6,14),mat("#3A3836",.45,.9));bar.geometry.translate(0,.525,0);
 // the man beside us, of whom we see an arm
 const shove=hand(D,FIST,1,{skin:"#7A4A30",palm:"#94664A",crease:"#2C160C",nail:"#A88672",tip:"#7E4C36",scale:1.03,cell:.0025,wrist:.46,dirt:"#9A8E7A",dirtK:.3,w:[.16,.11,.08]});cloth(shove,[{k:.01,s:[cone([0,-.235,0],[0,-.60,.01],.050,.060,{k:.02}),cone([0,-.60,.01],[0,-1.35,.03],.060,.085,{k:.03})]},{k:.004,op:-1,s:[cone([0,-.15,0],[0,-.30,0],.040,.040)]}],{c:"#A89C84",dark:"#2A2118",dustK:.2,cell:.007,folds:[{a:[0,-.22,0],b:[0,-1.2,.02],R:.12,n:24,amp:.008,x:1}]});
 let gap=.2;const P0=solve(BZ,REST),hit=[floor(0),p=>block([0,gap+.6,0],[.8,.6,T/2])(p)];
 // nobody sees his face from here: a coarse head and a third of the beard
 const B=belzoni(D,P0,{hit,coat:{sheen:0,mat:clothMat({sheen:0})},head:{cell:.0040,beard:{n:1700,w:.0007},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F",cell:.0036}},hand:{cell:.0027},loose:(x,y,z)=>.75*clamp((y-.45)/.18)*clamp((z-.55)/.25)});
 B.head.traverse(o=>{if(o.isMesh&&o.geometry===B.head.g)o.castShadow=false;});
 // the lamp stands on the floor by the right-hand wall, between us and the stone: we can point at it. It shows the slab, and it draws his right side and leaves his back to the dark
 const LP=[.43,.0,1.12],oil=oilLamp(D,...LP),lamp=new THREE.SpotLight("#FFD8B0",1,6,1.28,.55,1.35);lamp.position.set(LP[0]-.012,.150,LP[2]);lamp.target.position.set(-.35,.34,.55);lamp.castShadow=true;lamp.shadow.mapSize.set(1024,1024);lamp.shadow.bias=-.0008;lamp.shadow.normalBias=.005;lamp.shadow.radius=5;lamp.shadow.camera.near=.05;lamp.shadow.autoUpdate=false;D.add(lamp,lamp.target);
 const near=new THREE.PointLight("#FFCE9A",.05,1.1,1.6);near.position.set(LP[0]-.05,.22,LP[2]+.05);D.add(near);
 const day=new THREE.DirectionalLight("#9DB4CC",.16);day.position.set(-.9,.9,3);D.add(day);
 // a second lamp behind us on the left, out of the picture: an edge down his left side, and the wall behind him
 const rim=new THREE.PointLight("#FFC890",.55,3.2,1.5);rim.position.set(-.46,.62,2.05);D.add(rim);
 if(new URLSearchParams(location.search).get("lit")){D.environmentIntensity=.5;const q=new THREE.DirectionalLight("#fff",2.2);q.position.set(1.5,1.6,2);D.add(q);D.traverse(o=>{if(o.isMesh&&o.geometry.type==="BoxGeometry"&&o.position.y>1)o.visible=false;});}
 console.warn("slab built",(performance.now()-t0).toFixed(0),"ms; he has",B.cells(),"points");
 const grit=(()=>{const R=rng(77),n=260,q=[],g=new THREE.InstancedMesh(new THREE.DodecahedronGeometry(1,0),mat("#8E867C",.9),n),o=new THREE.Object3D();g.frustumCulled=false;g.castShadow=false;D.add(g);for(const[t0,k,x0,x1]of[[H1+.05,70,-.5,.5],[H2+.06,70,-.5,.5],[TAP,40,-.5,.5],[STOP,120,-.30,.18]])for(let i=0;i<k;i++)q.push({t:t0+R()*R()*.35,x:lerp(x0,x1,R()),z:.19+R()*.012,vx:(R()-.5)*.25,vz:.05+R()*.30,s:.0009+R()*R()*.0030,r:R()*6});return t=>{q.forEach((p,i)=>{const u=t-p.t,h=gapAt(p.t);if(u<0){o.scale.setScalar(1e-5);o.position.set(0,-1,0);}else{const T1=Math.sqrt(2*h/9.8),f=Math.min(u,T1),b=clamp((u-T1)/.16),hop=.020*4*b*(1-b)*(p.s>.002?1:.4);o.position.set(p.x+p.vx*(f+.3*b*.16),Math.max(p.s*.6,h-4.9*f*f+hop),p.z+p.vz*(f+.35*b*.16));o.rotation.set(p.r+u*9*(b<1?1:0),p.r,0);o.scale.setScalar(p.s);}o.updateMatrix();g.setMatrixAt(i,o.matrix);});g.instanceMatrix.needsUpdate=true;};})();
 let ms=0,nf=0;
 return{scene:D,draw(s){const t=s.t;lamp.shadow.needsUpdate=t<30.7||!lamp.shadow.map; // once he lies still, the shadow of the resting lamp is drawn no more
  gap=gapAt(t);SL.position.y=gap;// the tall stones stand ready in front of the grooves, and a fist shoves each of them under while the slab is up. It was .20 m, it is .36 m
  {const q=PUSH(t);C1.position.z=C2.position.z=q[0];handFrame(shove,[.478,.175,q[0]+.168+q[1]],[-.03,-.02,-1],[.30,1,.05]);shove.visible=q[1]<1.74;}
  {const m=at(M,Math.min(t,TAP-.02)),lay=clamp((t-TAP-.02)/.28)**2,h=V(lerp(-.17,-.34,lay),lerp((m.wR[1]-.032),.022,lay),.76),f=V(lerp(-.17,-.30,lay),lerp(gap-.016,.02,lay),.16);bar.position.copy(f);bar.quaternion.setFromUnitVectors(V(0,1,0),h.sub(f).normalize());}
  const P=solve(BZ,poseAt(t)),Pl=solve(BZ,{...sprung(M,t,2.4,.32),br:BR(t)});grit(t);B.pose(P,Pl,{R:t>28?blendPose(RE,SPREAD,reachK(t)):blendPose(RE,FIST,gripR(t)),L:blendPose(FL,FIST,gripL(t))});ms+=B.ms();nf++;if(nf%8===1)console.warn("carry ms",(ms/nf).toFixed(0));
  const fl=1+.05*Math.sin(9*t)+.03*Math.sin(23*t),dn=lerp(1,.40,clamp((t-28.7)/1.3));lamp.intensity=1.5*fl*dn;near.intensity=.07*fl*dn;rim.intensity=.55*lerp(1,.45,clamp((t-28.7)/1.3));oil.flame.scale.set(1,(.93+.07*Math.sin(17*t)*Math.sin(5*t))*lerp(1,.6,1-dn),1);
  const zc=candleZ(t),on_=t>30.10&&t<40.63;c.visible=on_;const sw=sway(t);c.position.set(.29+.026*sw[0],.008-.012*sw[1]+.004,zc);c.rotation.z=-.10*sw[0];const cf=(1+.05*Math.sin(9*t+1)+.03*Math.sin(23*t))*clamp((t-30.35)/.7)*(1-clamp((t-38.6)/1.9));cl.intensity=1.8*cf;cb.intensity=.30*cf;
  const f=(()=>{const q=clamp((t-23.6)/5.2),e=q*q*(3-2*q);return dolly([.30,lerp(.62,.50,e),lerp(2.50,1.74,e)],[.30,lerp(.62,.50,e),lerp(2.48,1.68,e)],[lerp(.0,.06,e),lerp(.44,.345,e),0],[lerp(.0,.06,e),lerp(.44,.345,e),0],40,{...s,u:clamp((t-21.56)/19)},.002);})();return{focus:f-.25,ap:3,ex:lerp(2.35,2.05,clamp((t-28.7)/1.5)),grain:.03,vig:.45,bloom:.35,th:1.4,ao:.9,aoR:.10};}};}
