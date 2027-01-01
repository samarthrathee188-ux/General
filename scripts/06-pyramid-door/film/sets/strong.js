// Shot 68. Repair 1: first the stage in London, eleven people on his iron frame (stage11.js); the drum rolls while he rises, stops when he stands, and all of them throw up an arm. Then, at CUT, alone with the slab: both hands under the edge, he strains, and nothing moves.
import {THREE,V,clamp,lerp,noise,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {clothMat,POSE,blendPose} from "/film/folk1818.js";
import {track,tracks,at,solve,floor,block} from "/film/rig.js";
import {HIT} from "/film/hits.js";
import {slab,oilLamp,W,H,T} from "/film/granite.js";
import {BZ,belzoni} from "/film/people.js";
import {lookAt} from "/film/crew.js";
import {stage} from "/film/stage11.js";
import {passageCut,motes,grit,rocks} from "/film/levering.js";
const PI=Math.PI,G=.20,io=u=>{u=clamp(u);return u*u*(3-2*u);},ROLL=HIT["68 a drum roll"],OFF=HIT["68 it breaks off"];
const M=tracks({pel:[[389,[.0,.375,1.02]],[390.9,[.0,.375,1.02]],[ROLL-.05,[.0,.345,.93]],[ROLL+.25,[.0,.385,.90]],[OFF,[.0,.415,.885]],[OFF+.45,[.0,.335,1.02]],[394.3,[.0,.325,1.03]]],
 rot:[[389,[PI+.10,.22,0]],[390.9,[PI+.08,.24,0]],[ROLL-.05,[PI,.86,0]],[ROLL+.25,[PI,.70,0]],[OFF,[PI,.60,0]],[OFF+.45,[PI+.06,.30,0]],[394.3,[PI+.08,.26,0]]],
 sp:[[389,[.22,-.10,0]],[390.9,[.24,-.10,0]],[ROLL-.05,[.38,0,0]],[OFF,[.16,0,0]],[OFF+.5,[.52,0,0]],[394.3,[.46,0,0]]],
 wR:[[389,[.30,.46,.66]],[389.35,[.30,.48,.66]],[389.95,[.27,.80,.60],"hit"],[390.55,[.27,.80,.60]],[ROLL-.18,[.21,.150,.27]],[ROLL,[.21,.178,.205],"hit"],[OFF+.02,[.21,.178,.205]],[OFF+.45,[.22,.38,.62]],[394.3,[.22,.37,.64]]],
 wL:[[389,[-.24,.42,.66]],[390.5,[-.24,.42,.66]],[ROLL-.16,[-.23,.150,.27]],[ROLL+.02,[-.23,.178,.205],"hit"],[OFF+.02,[-.23,.178,.205]],[OFF+.50,[-.22,.37,.62]],[394.3,[-.22,.36,.64]]],
 dR:[[389,[.1,-.3,-1]],[389.35,[.1,-.2,-1]],[389.95,[-.15,1,-.25]],[390.55,[-.15,1,-.25]],[ROLL-.15,[0,.05,-1]],[OFF+.02,[0,.05,-1]],[OFF+.45,[-.25,.10,-1]]],bR:[[389,[.3,1,-.2]],[389.35,[.3,1,-.2]],[389.95,[.35,-.2,-1]],[390.55,[.35,-.2,-1]],[ROLL-.15,[0,-1,-.05]],[OFF+.02,[0,-1,-.05]],[OFF+.45,[0,-1,-.1]]],
 dL:[[389,[-.1,-.3,-1]],[390.5,[-.1,-.3,-1]],[ROLL-.15,[0,.05,-1]],[OFF+.02,[0,.05,-1]],[OFF+.5,[.25,.10,-1]]],bL:[[389,[-.3,1,-.2]],[390.5,[-.3,1,-.2]],[ROLL-.15,[0,-1,-.05]],[OFF+.02,[0,-1,-.05]],[OFF+.5,[0,-1,-.1]]],
 eR:[[389,[1,-.3,.6]],[389.95,[1,-.6,.1]],[390.55,[1,-.6,.1]],[ROLL,[.9,.1,.5]],[OFF+.5,[1,-.3,.6]]],eL:[[389,[-1,-.3,.6]],[ROLL,[-.9,.1,.5]],[OFF+.5,[-1,-.3,.6]]],
 lk:[[389,[.3,-.35,-1]],[389.45,[.30,-.10,-1]],[390.5,[.30,-.06,-1]],[ROLL-.1,[0,-.75,-1]],[ROLL+.3,[0,-.35,-1]],[OFF,[0,-.18,-1]],[OFF+.12,[0,-.25,-1]],[OFF+.7,[.02,-1.25,-1]],[394.3,[.02,-1.3,-1]]],
 fist:[[389.4,0],[389.9,1],[390.5,1],[390.95,0]],strain:[[ROLL-.05,0],[ROLL+.35,.7],[OFF,1,"hit"],[OFF+.06,0]],br:[[389,.004],[390.2,-.002],[ROLL-.2,.014],[OFF,.012],[OFF+.35,-.008],[393.4,.010],[394.2,-.004]]});
// "eleven peo|ple": the second half of the word falls on the slab. TS: how far the slab's own clock is behind the film's
const CUT=393.22,TS=.84;
export async function make(env,b){const SC=new THREE.Scene();SC.environment=env;SC.environmentIntensity=.05;SC.background=new THREE.Color("#050302");const ST=stage(SC);const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.045;D.background=new THREE.Color("#040405");const t0=performance.now();passageCut(D);const SL=group(D);slab(SL,0);SL.position.y=G;rocks(D,[[.44,.05,.200,.05,.07,.2,3],[-.45,.04,.200,.05,.06,-.3,8]],1);
 const pose=t=>{const p=at(M,t),j=p.strain*.0028,q=[j*Math.sin(t*71),j*Math.sin(t*83+1),j*Math.sin(t*67+2)];p.pel=p.pel.map((v,i)=>v+q[i]);p.sp=[p.sp[0]+q[0]*2,p.sp[1],q[1]*2];p.shR=[.045*p.strain,.05];p.shL=[.045*p.strain,.05];const z=1.02;p.aR=[.16,.090,z+.42];p.aL=[-.14,.090,z+.38];p.kR=[.45,-.3,-1];p.kL=[-.45,-.3,-1];p.tR=[.06,-.55,.35];p.tL=[-.06,-.55,.35];p.hd=lookAt(BZ,p,p.lk);return p;};
 const hit=[floor(0),block([-W/2-.2,.6,0],[.2,.8,6]),block([0,H+.2,0],[1,.2,6]),p=>block([0,G+.6,0],[.9,.6,T/2])(p)],B=belzoni(D,solve(BZ,pose(390)),{hit,cell:.0084,coat:{mat:clothMat({sheen:.16})},dust:.36,talk:1,head:{cell:.0024,talk:0,beard:{n:4200,w:.0005},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F",cell:.0032}},hand:{cell:.0020,wrist:.022}});
 const LP=[.40,0,.52],oil=oilLamp(D,...LP);oil.rotation.y=.4;const key=new THREE.SpotLight("#FFD6A6",3.0,7,1.35,.4,1.05);key.position.set(.72,.24,.36);key.target.position.set(-.35,.58,1.05);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0006;key.shadow.normalBias=.006;key.shadow.radius=6;key.shadow.camera.near=.08;D.add(key,key.target);const near=new THREE.PointLight("#FFC890",.45,2.2,1.5);near.position.set(.34,.14,.46);D.add(near);const sl=new THREE.PointLight("#FFD0A0",1.1,2.4,1.1);sl.position.set(.60,.80,.62);D.add(sl);const cool=new THREE.DirectionalLight("#AEB8C4",.28);cool.position.set(1.6,1.8,2.2);D.add(cool);
 const gr=grit(D,()=>G,[[ROLL+.3,26,-.4,.4],[ROLL+.9,26,-.4,.4]]),mo=motes(D,110,[0,.6,.9],[.5,.5,1.0],{size:.0020,a:.4});console.warn("strong built",(performance.now()-t0).toFixed(0),"ms",B.cells());
 const RET={scene:D,draw(s){if(s.t<CUT){RET.scene=SC;ST(s.t);const f=dolly([7.2,1.05,.35],[6.95,1.05,.30],[0,1.80,0],[0,1.80,0],35.5,s,.0006);return{focus:f,ap:1.2,ex:1.35,grain:.03,vig:.5,bloom:.4,th:1.15,ao:.7,aoR:.12};}RET.scene=D;const t=s.t-TS,p=pose(t),Q=solve(BZ,p),f_=1+.05*Math.sin(9*t)+.03*Math.sin(23*t);gr(t);mo(t);const under=io((t-390.9)/.3)*(1-io((t-OFF-.04)/.25)),f0=blendPose(POSE.rest,POSE.fist,p.fist),u=blendPose(POSE.offer,POSE.rest,.5),op=blendPose(POSE.offer,POSE.rest,.35*(1-io((t-OFF-.3)/.5)));B.pose(Q,Q,{R:t>OFF?blendPose(u,op,io((t-OFF)/.4)):blendPose(f0,u,under),L:t>OFF?blendPose(u,op,io((t-OFF)/.4)):blendPose(POSE.rest,u,under)},{lid:lerp(.60,.28,p.strain),yaw:0,pitch:-.05,browL:-1.0*p.strain+1.4*io((t-OFF-.1)/.3),browR:-1.0*p.strain+1.4*io((t-OFF-.1)/.3)});
  oil.flame.scale.set(1,.93+.07*Math.sin(17*t)*Math.sin(5*t),1);key.intensity=3.0*(1+.03*Math.sin(9*t)+.02*Math.sin(23*t));near.intensity=.45*f_;const j=p.strain*.0016;
  const f=dolly([2.05,.66+j*Math.sin(t*61),1.72],[1.98,.64+j*Math.sin(t*61),1.62],[.0,.50,.66],[.0,.50,.64],38,s,.0012);return{focus:f-.12,ap:3,ex:1.6,grain:.03,vig:.45,bloom:.30,th:1.3,ao:.95,aoR:.07};}};return RET;}
