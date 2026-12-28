// The west wall of the great room and what stands on it. Shots 87, 88, 89a: his light finds the Arabic, his shadow comes up beside it, his arm sinks, our light lifts three words.
import {THREE,PI,V,clamp,lerp,noise,rng,mesh,group,cam,sm,flick,aim,px,AR,LN,room,bundle,wordLight,WORD} from "/film/room_kit.js";
import {track,solve} from "/film/rig.js";
import {HIT,RUN} from "/film/hits.js";
import {BZ,belzoni} from "/film/people.js";
import {gripBar,lookAt} from "/film/crew.js";
import {POSE,blendPose} from "/film/folk1818.js";
import {motes} from "/film/levering.js";
export const world=(env,o={})=>{const D=new THREE.Scene();D.environment=env;D.environmentIntensity=o.env??.03;D.background=new THREE.Color("#030303");return D;};
export const REST=blendPose(POSE.flat,POSE.rest,.55);
// a man who stands: x z his place, yaw where his hips look, c where the candles are (his left hand)
export const stand=(x,z,yaw,o={})=>{const c=Math.cos(yaw),s=Math.sin(yaw),r=(a,b)=>[x+a*c+b*s,z-a*s+b*c],[ax,az]=r(-.13,.02),[bx,bz]=r(.14,.10),y=1.062+(o.dy||0),f=[s,-.12,c];return{pel:[x,y,z],rot:[yaw,.02,o.lean||0],sp:[o.bend??.05,o.tw||0,-(o.lean||0)],hd:o.hd||[0,0,0],shR:[0,.01],shL:[.03,.04],aR:[ax,.09,az],aL:[bx,.09,bz],kR:[s,0,c],kL:[s,0,c],tR:[f[0]-.15*c,-.1,f[2]+.15*s],tL:[f[0]+.18*c,-.1,f[2]-.18*s],wR:(()=>{const[a,b]=r(-.30,.06);return[a,.98,b];})(),eR:[-c*.6-s*.6,-.2,s*.6-c*.6],eL:[c*.7-s*.2,-1,-s*.7-c*.2],dR:[s*.2,-1,c*.2],bR:[-c,0,s],dL:[s*.2,-1,c*.2],bL:[c,0,-s],br:o.br||0};};
export async function make(env,b){const S=b.shot,D=world(env);if(S==="87"||S==="88"||S==="89a")return arabic(D,S);throw new Error("no shot "+S);}
async function arabic(D,S){const R0=await room(D,{west:"arabic",south:"none",far:0,k:S==="87"?620:760}),near=S!=="87";
 const w1=await wordLight(D,WORD.mohammed),w2=await wordLight(D,WORD.cutter),w3=await wordLight(D,WORD.othman);
 const T0=RUN["87 two steps, every step"],SINK=527.8;
 // where he is, and where his candles are
 const bx=near?.98:1.0,bz=track(near?[[520,-.16]]:[[518.6,-1.95],[T0[0],-1.95],[T0[0]+.5,-1.62],[T0[1],-1.62],[T0[1]+.55,-1.30],[522.7,-1.30],[523.4,-.80]]);
 const hand=track(near?[[525,[.66,1.42,.215]],[SINK-.05,[.66,1.42,.215]],[SINK+1.1,[.67,1.31,.205]]]:[[518.6,[.95,1.00,-1.35]],[519.25,[.95,1.02,-.95]],[520.2,[.90,1.50,-.52]],[522.7,[.90,1.50,-.52]],[523.45,[.88,1.46,-.30]]]);
 const face=track([[525,[-.42,-.10,1]],[SINK,[-.42,-.10,1]],[SINK+1.2,[-.46,-.26,1]]]);
 const pose=t=>{const z=bz(t),yaw=near?-PI/2+.42:-PI/2+.20,p=stand(bx,z,yaw,{br:.006*Math.sin(t*1.7),bend:.06});const c=hand(t);gripBar(BZ,p,{L:[[c[0],c[1]+.01,c[2]],[0,-1,0]]},1.13,.020);p.hd=lookAt(BZ,p,near?face(t):[-1,-.1,.9]);return p;};
 const B=belzoni(D,solve(BZ,pose(near?526:522)),{cell:near?.0085:.011,talk:near,head:near?{cell:.0026}:{cell:.004,beard:{n:2500}}});
 const c=bundle(D,4,{I:near?2.3:1.25,h:.17,map:1024}),sp=new THREE.SpotLight("#FFDDB6",0,9,near?.95:.80,1,1.2);sp.position.set(1.2,1.5,-.2);D.add(sp,sp.target);
 // another candle, held by the men behind him: it throws his shadow on the wall
 const bk=new THREE.SpotLight("#FFC68C",near?.9:0,9,.75,.8,1.1);bk.position.set(3.3,1.55,-1.95);bk.target.position.set(0,1.6,.1);bk.castShadow=true;bk.shadow.mapSize.set(1024,1024);bk.shadow.radius=7;bk.shadow.bias=-.001;bk.shadow.normalBias=.01;bk.shadow.camera.near=.5;D.add(bk,bk.target);
 const mo=motes(D,70,[1.2,1.5,.6],[1,.6,1.2],{size:.003,a:.35,v:[0,-.006,.004]});
 const eye=near?[2.74,1.72,.70]:[3.05,1.70,.73],lk=[0,near?1.79:1.72,near?.70:.73],fov=near?30:34;
 const spZ=track([[518.6,-1.5],[519.5,-1.15],[519.75,-.9],[521.1,.95],[534,1.0]]),spK=track([[519.2,0],[519.9,1],[534,1]]),dim=track([[525,1],[SINK,1],[SINK+1.1,.0]]);
 return{scene:D,draw(s){const t=s.t;const P=solve(BZ,pose(t));let f=near?{lid:t<SINK?.62:lerp(.62,.40,sm(SINK,SINK+.9,t)),yaw:.05,pitch:-.08}:null;if(f){const u=t-530.4;f.jaw=0;f.press=u>0&&u<.5?.5*Math.sin(PI*u/.5):0;f.browL=f.browR=.12;}
  B.pose(P,P,{L:POSE.grip,R:REST},f);
  const h=hand(t),st=near?0:Math.sin(clamp((t-522.7)/.7)*PI)*.02;c.position.set(h[0],h[1]-.075-st,h[2]);c.go(t,near?lerp(.34,1,dim(t)):1,near?0:-.25*Math.sin(clamp((t-522.7)/.8)*PI));
  const fl=flick(t,1);sp.position.set(h[0]+.35,h[1]+.12,h[2]);sp.target.position.set(0,near?1.62:lerp(1.35,1.58,spK(t)),near?1.0:spZ(t));sp.intensity=(near?lerp(5.3,5.9,dim(t))*(1-.16*sm(532.35,532.9,t)):6.6*spK(t))*fl;
  bk.intensity=near?.55*fl:3.2*sm(522.3,523.0,t)*flick(t,3);
  w1.material.opacity=.46*sm(532.35,532.75,t);w2.material.opacity=.30*sm(532.85,533.2,t);w3.material.opacity=.30*sm(539.18,539.55,t);
  mo(t);const d=aim(eye,lk,fov,t);return{focus:d,ap:near?3:2,ao:.6,aoR:.03,ex:1.45,grain:.03,vig:.5,bloom:.4,th:1.3,at:{wall:[96,130]}};}};}
