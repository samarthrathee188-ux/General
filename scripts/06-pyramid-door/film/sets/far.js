// Shot 150: the far side of the slab. A long thin hand sets a candle on the floor, takes it up again, and its light climbs to a face.
import {THREE,V,clamp,lerp,noise,rng,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {candle,POSE,blendPose} from "/film/folk1818.js";
import {track,tracks,at,sprung,solve,floor,block} from "/film/rig.js";
import {passage,slab,chock,H} from "/film/granite.js";
import {HIT} from "/film/hits.js";
const DOWN=HIT["150 a candle is set down"],LIFT=HIT["150 he lifts the candle"],PALM=HIT["150 his palm on the wall"];
import {AR,argian,lp} from "/film/people.js";
const Z=1.02,z=v=>[v[0],v[1],v[2]+Z];
const S=v=>v.map(k=>[k[0],z(k[1]),...k.slice(2)]);
// the foot of the candle: down on the stone at 952.90, up again from 954.0; at 954.8 the flame is level with his chin
const C=track(S([[952.4,[.200,.105,.60]],[DOWN,[.175,.0,.640],"hit"],[LIFT-.02,[.175,.0,.640]],[954.36,[.255,.30,.585]],[954.86,[.338,.716,.500]],[956.7,[.345,.722,.500]],[957.1,[.355,.73,.58]],[957.9,[.40,.72,1.16]]]));
const HL=tracks({d:[[952,[-.62,-.06,.78]],[953.9,[-.62,-.06,.78]],[954.8,[-.60,.03,.80]]],n:[[952,[.78,.10,.62]],[953.9,[.78,.10,.62]],[954.8,[.80,0,.60]]],off:[[953.0,0],[953.35,.022],[953.6,.022],[953.86,0]]});
const nrm=v=>{const l=Math.hypot(...v);return v.map(x=>x/l);};
const M=tracks({
 pel:S([[952.4,[0,.250,.02]],[953.95,[0,.250,.02]],[954.8,[0,.252,0]],[956.78,[0,.250,0]],[957.02,[-.01,.262,.05]],[957.45,[-.02,.40,.30]],[957.90,[-.02,.50,.66]]]),
 rot:[[952.4,[0,.60,0]],[952.90,[0,.64,0]],[953.86,[0,.64,0]],[954.86,[0,.17,0]],[956.7,[0,.16,0]],[957.0,[0,.34,-.05]],[957.45,[0,.60,-.05]],[957.90,[0,.72,0]]],
 sp:[[952.4,[.40,.10,.0]],[953.90,[.40,.10,.0]],[954.95,[.12,.03,0]],[956.7,[.12,0,0]],[957.62,[.16,0,0]]],
 hd:[[952.4,[.10,.05,0]],[953.8,[.10,.05,0]],[954.4,[.42,.20,.03]],[954.90,[.36,.10,.05]],[955.42,[.36,.10,.05]],[955.98,[-.06,-.05,-.02]],[956.7,[-.08,-.04,-.02]],[957.1,[-.10,-.20,0]],[957.5,[-.05,-.42,0]],[957.9,[0,-.50,0]]],
 shR:[[952,[0,0]],[956.7,[0,0]],[957.1,[.035,.01]]],shL:[[952,[0,.03]],[954.8,[0,0]]],
 wR:S([[952,[-.165,.262,.235]],[954.9,[-.160,.275,.225]],[956.40,[-.160,.275,.225]],[956.66,[-.36,.55,.42]],[PALM,[-.500,.775,.40],"hit"],[957.42,[-.500,.775,.40]],[957.9,[-.495,.74,.90]]]),
 eR:[[952,[-1,-.2,-.4]],[956.4,[-1,-.2,-.4]],[956.9,[-.6,-1,-.1]]],eL:[[952,[1,-.1,-.5]],[954.8,[.8,-1,.1]]],
 dR:[[952,[.06,-.26,1]],[956.40,[.06,-.24,1]],[956.66,[-.35,.55,.75]],[956.88,[.05,.90,.42]]],bR:[[952,[-.12,1,.25]],[956.40,[-.12,1,.25]],[956.88,[1,.02,-.12]]],
 aR:S([[952,[-.13,.06,-.02]],[956.95,[-.13,.06,-.02]],[957.9,[-.14,.09,.30]]]),aL:S([[952,[.13,.06,-.02]],[956.95,[.13,.06,-.02]],[957.42,[.16,.10,.62]],[957.7,[.17,.08,.86]]]),
 kR:[[952,[-.28,.25,1]]],kL:[[952,[.28,.25,1]],[957,[.28,.25,1]],[957.5,[.2,.8,.6]]],tR:[[952,[0,-.2,-1]]],tL:[[952,[0,-.2,-1]]],
 br:[[952.4,.004],[953.4,0],[954.6,.007],[955.8,0],[956.72,.009],[957.6,.002]]});
// where he looks: down at the wick, up with it, and then, before his head turns, into the room
const EYE=tracks({yaw:[[952,.05],[954.1,.05],[954.5,.26],[955.32,.26],[955.46,-.34],[955.98,-.06],[956.6,-.02]],pitch:[[952,-.28],[954.1,-.28],[954.6,-.20],[955.32,-.16],[955.46,.0],[956,.02]]});
const LID=track([[952,.40],[954.2,.42],[954.8,.58],[955.30,.58],[955.38,.10],[955.50,.64],[956.22,.64],[956.30,.0],[956.36,.0],[956.50,.64],[957.2,.55]]);
const FIST=blendPose(POSE.grip,POSE.fist,.12),OPEN=blendPose(POSE.grip,POSE.rest,.55),FLAT=blendPose(POSE.flat,POSE.rest,.16),LAP=blendPose(POSE.flat,POSE.rest,.45);
const hold=track([[952.95,1],[953.3,0],[953.62,0],[953.9,1]]),wall=track([[956.45,0],[956.8,1]]);
const cl=t=>{const p=at(M,t),c=C(t),h=at(HL,t),d=nrm(h.d),n=nrm(h.n),q=.078*1.08;p.dL=d;p.bL=n;p.wL=[c[0]-d[0]*q+n[0]*.039+n[0]*h.off,c[1]+.052-d[1]*q+n[1]*.039+h.off*.4,c[2]-d[2]*q+n[2]*.039];return p;};
const REST={pel:z([0,.27,0]),rot:[0,.34,0],sp:[.20,0,0],hd:[.1,.05,0],wR:z([-.34,.45,.42]),eR:[-.8,-.6,-.3],wL:z([.30,.45,.52]),eL:[.8,-.6,-.2],aR:z([-.13,.06,-.02]),aL:z([.13,.06,-.02]),kR:[-.28,.25,1],kL:[.28,.25,1],tR:[0,-.2,-1],tL:[0,-.2,-1],dR:[0,.3,1],bR:[-.5,1,0],dL:[-.6,0,.8],bL:[.8,0,.6]};
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.03;D.background=new THREE.Color("#040405");const t0=performance.now();passage(D);slab(D,.36);chock(D,-.50,.06,.36,3);chock(D,.50,-.02,.36,8);
 const P0=solve(AR,REST),A=argian(D,P0,{pit:0, /* the pit of the throat was a black hole when he rose */hit:[floor(0),p=>{if(p[1]>H-.004)p[1]=H-.004;}],loose:(x,y,zz)=>.5*clamp((.55-y)/.3)*clamp((zz-Z)/.4)});
 const cg=group(D),cd=candle(cg,{h:.150,r:.0125,seed:9,fh:.036,k:3.2,foot:0});
 // the flame lights him: one light with shadows that looks towards him, one without for the walls round it, one that shines through the wax into his fingers
 const li=new THREE.SpotLight("#FFD2A2",1,6,1.22,.5,1.35);li.castShadow=true;li.shadow.mapSize.set(1024,1024);li.shadow.bias=-.0007;li.shadow.normalBias=.008;li.shadow.radius=5;li.shadow.camera.near=.045;D.add(li,li.target);
 const am=new THREE.PointLight("#FFCE9A",.15,4,1.5),wax=new THREE.PointLight("#FFB478",.030,.30,1.5);D.add(am,wax);
 // Belzoni's lamp on the other side of the slab: a line of light on the floor behind him
 {const m=new THREE.Mesh(new THREE.PlaneGeometry(1.0,.34),new THREE.MeshBasicMaterial({color:new THREE.Color("#FFC98E").multiplyScalar(.020)}));m.position.set(0,.17,-.22);D.add(m);const q=new THREE.PointLight("#FFC98E",.10,1.1,1.6);q.position.set(0,.12,.30);D.add(q);}
 if(new URLSearchParams(location.search).get("lit")){D.environmentIntensity=.5;const q=new THREE.DirectionalLight("#fff",2);q.position.set(1.5,1.6,4);D.add(q);}
 console.warn("far built",(performance.now()-t0).toFixed(0),"ms; he has",A.cells(),"points");let ms=0,nf=0;
 // the camera follows the flame up from the floor and rests on his face; when he rises it gives way before him, so that his face stays in the picture and his throat never fills it
 const LK=track([[952.59,[.150,.225,1.70]],[954.02,[.150,.235,1.70]],[954.95,[-.040,.850,1.27]],[956.85,[-.045,.857,1.27]],[957.45,[-.03,.80,1.50]],[957.98,[0,.72,1.80]]]),CP=track([[952.59,[.10,.56,2.50]],[954.0,[.10,.56,2.485]],[954.95,[.07,.78,2.50]],[956.80,[.07,.78,2.494]],[957.40,[.09,.77,3.02]],[957.98,[.12,.74,3.60]]]);
 return{scene:D,draw(s){const t=s.t,P=solve(AR,cl(t)),Pl=solve(AR,cl(t-.07));
  const T0=performance.now();A.pose(P,Pl,{L:blendPose(OPEN,FIST,hold(t)),R:blendPose(LAP,FLAT,wall(t))},{lid:LID(t),yaw:EYE.yaw(t),pitch:EYE.pitch(t),browL:.6,browR:.6});ms+=performance.now()-T0;if(nf++%24===2)console.warn("carry ms",(ms/nf).toFixed(0));
  const c=C(t),v=C(t+.04).map((q,i)=>(q-C(t-.04)[i])/.08);cg.position.set(...c);cg.rotation.set(.02,0,.045*clamp((c[1]-.05)/.3));
  // a flame that is carried leans back and burns longer
  const fl=cd.flame;fl.rotation.set(clamp(-v[2]*.45,-.6,.6)+.03*Math.sin(7*t),0,clamp(v[0]*.45,-.6,.6)+.03*Math.sin(5.3*t));fl.scale.y=1+.06*Math.sin(17*t)*Math.sin(5*t)+clamp(Math.hypot(...v)*.10,0,.22);
  const f=1+.05*Math.sin(9*t)+.03*Math.sin(23*t),y=c[1]+.172;li.position.set(c[0]-.004,y,c[2]);const h=P.J.hd;li.target.position.set(lerp(h[0],-.10,.3),lerp(h[1],y-.12,.45),h[2]-.05);am.position.set(c[0]-.02,y+.02,c[2]+.03);wax.position.set(c[0]+.006,c[1]+.105,c[2]+.018);li.intensity=1.30*f;am.intensity=.15*f;wax.intensity=.024*f;
  const p=CP(t),l=LK(t),d=dolly(p,p,l,l,32.5,s,.002),hd=V(...P.at("hd",[0,.01,.09])),fc=hd.distanceTo(V(...p));return{focus:lerp(V(...c).distanceTo(V(...p)),fc,clamp((t-954.1)/.6)),ap:6,ex:1.35,vig:.5,grain:.03,bloom:.26,th:1.5,ao:.7,aoR:.05};}};}
