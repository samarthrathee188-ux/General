// Shot 8. He has backed out and sits against the wall. We see no higher than his chest: two very large, dusty hands on his knees. On "left" they turn over, and there is nothing in them.
// The next picture (shot 9) has the same hands, in the same place on the screen and just as big, flat on a newspaper: HANDS holds camera and wrists for it.
import {THREE,V,clamp,lerp,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {clothMat} from "/film/folk1818.js";
import {track,solve,floor} from "/film/rig.js";
import {granite,oilLamp} from "/film/granite.js";
import {BZ,belzoni} from "/film/people.js";
import {hisHand,lookAt} from "/film/crew.js";
import {POSE,blendPose} from "/film/fingers.js";
import {motes} from "/film/levering.js";
export const HANDS={cam:[0,1.13,.52],look:[0,.655,-.085],fov:30,R:[-.165,.668,-.215],L:[.165,.668,-.215],d:[.12,.02,1]};
const io=u=>{u=clamp(u);return u*u*(3-2*u);},LEFT=44.78; // the word
const turnR=track([[44.22,0],[44.34,-.05],[44.98,1.02],[45.16,1]]),turnL=track([[44.34,0],[44.46,-.05],[45.10,1.02],[45.28,1]]),openR=track([[44.30,0],[44.70,.55],[45.05,.62],[45.60,1]]),openL=track([[44.42,0],[44.82,.55],[45.17,.62],[45.75,1]]);
const br=track([[40.4,.004],[41.3,.012],[42.7,-.002],[43.9,.010],[45.4,-.006],[46.3,.004]]);
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.05;D.background=new THREE.Color("#040405");const t0=performance.now();
 // the wall behind him: two great blocks with a joint a knife would not enter; the floor
 for(const[x,w,k]of[[-1.02,2.1,1],[1.10,2.1,.92]]){const m=granite("#4A4541",.42,{specularIntensity:.5,clearcoat:.12});m.color.multiplyScalar(k);mesh(D,new THREE.BoxGeometry(w-.003,1.4,.3),m,x,.7,-.98);}
 {const q=granite('#6A645C',.7);mesh(D,new THREE.BoxGeometry(.62,.21,.42),q,0,.105,-.60);} // one of the stones that they pulled out: he sits on it
 mesh(D,new THREE.BoxGeometry(4,.2,3),granite("#4A4541",.42,{specularIntensity:.4,clearcoat:.05}),0,-.1,.6);
 const B0=t=>{const b=br(t)*.25;return{pel:[0,.33,-.47],rot:[0,-.16,0],sp:[.16,0,0],hd:[0,.2,0],shR:[.01+b,-.01],shL:[.01+b,-.01],br:br(t),aR:[-.175,.10,.16],aL:[.175,.10,.16],kR:[-.16,1,.3],kL:[.16,1,.3],tR:[-.15,-.25,1],tL:[.15,-.25,1],wR:[...HANDS.R],wL:[...HANDS.L],eR:[-1,.10,-.25],eL:[1,.10,-.25],dR:[...HANDS.d],dL:[-HANDS.d[0],HANDS.d[1],HANDS.d[2]],bR:[0,1,.1],bL:[0,1,.1]};};
 const P0=solve(BZ,B0(43)),B=belzoni(D,P0,{hit:[floor(0)],coat:{mat:clothMat({sheen:.2})},dust:.40,trouC:"#443F38",cuff:1.05,trou:{mat:clothMat({kind:"felt",sheen:.05})},cell:.0072,head:{cell:.02,beard:{n:10},turban:{w:.150,h:.145,n:3,color:"#C6BAA2",cell:.02}},hand:{cell:.006}});B.head.visible=false;B.hR.visible=B.hL.visible=false;
 const O={dirt:"#978C7A",dirtK:.62,nail:"#CDB09A"},R=hisHand(D,POSE.rest,1,O),L=hisHand(D,POSE.rest,-1,O);
 // the lamp stands on the floor at his right side, at the left of the picture: every line of the palms has its shadow
 const LP=[-.52,.0,.36],oil=oilLamp(D,...LP);oil.rotation.y=2.4;const key=new THREE.SpotLight("#FFDDB8",3.0,5,1.15,.5,1.3);key.position.set(-.66,.95,.22);key.target.position.set(.08,.50,-.05);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0005;key.shadow.normalBias=.0022;key.shadow.radius=5;key.shadow.camera.near=.08;D.add(key,key.target);
 const low=new THREE.PointLight("#FFC890",.5,2,1.6);low.position.set(-.46,.16,.42);D.add(low);const cool=new THREE.DirectionalLight("#9DB4CC",.22);cool.position.set(.9,.8,1.2);D.add(cool);
 const mo=motes(D,130,[0,.62,.25],[.55,.35,.35],{size:.0014,a:.5,v:[0,-.05,.004]});
 console.warn("knees built",(performance.now()-t0).toFixed(0),"ms");
 const curl=blendPose(POSE.rest,POSE.grip,.32),wide={...blendPose(POSE.offer,POSE.flat,.35),cup:.5},onk={...blendPose(POSE.rest,POSE.flat,.25),cup:.3};
 return{scene:D,draw(s){const t=s.t,P=solve(BZ,B0(t));const lay=(H,S,tu,op,sg)=>{const k=tu(t),o=op(t),a=k*3.05,ls=Math.sin(Math.PI*clamp(k)),wr=[HANDS[S][0]-sg*.018*ls,HANDS[S][1]+.030*ls+.070*clamp(k)+br(t)*.22,HANDS[S][2]-.012*k];const d=[HANDS.d[0]*sg*lerp(1,1.6,clamp(k)),HANDS.d[1]-.26*clamp(k),HANDS.d[2]],b=[-sg*Math.sin(a),Math.cos(a)+.0,.08];
   const p=o<.55?blendPose(onk,curl,io(o/.55)):blendPose(curl,wide,io((o-.55)/.45));H.to(p);H.set(wr,d,b);return[wr,d,b];};
  const r=lay(R,"R",turnR,openR,1),l=lay(L,"L",turnL,openL,-1);
  const p=B0(t);p.wR=r[0];p.wL=l[0];const Q=solve(BZ,p);B.pose(Q,Q,{});mo(t);
  const fl=1+.05*Math.sin(9*t)+.03*Math.sin(23*t);key.intensity=3.2*(1+.03*Math.sin(9*t)+.02*Math.sin(23*t));low.intensity=.5*fl;oil.flame.scale.set(1,.93+.07*Math.sin(17*t)*Math.sin(5*t),1);
  const f=dolly(HANDS.cam,HANDS.cam,HANDS.look,HANDS.look,HANDS.fov,s,.0015);return{focus:f-.05,ap:5,ex:1.5,grain:.03,vig:.45,bloom:.3,th:1.3,ao:.8,aoR:.03};}};}
