// The gap under the slab, seen from our side: he lies in front of it, and he does not fit. cam gap: shot 7, and again in 71 (then it is dark on the far side).
// The picture is the still that was approved: film/rough/gap-second-try.jpg. gapAt is the one number for the slab.
import {THREE,V,clamp,lerp,noise,rng,mat,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {candle,clothMat,handFrame,POSE,blendPose} from "/film/folk1818.js";
import {track,tracks,at,sprung,solve,floor,block} from "/film/rig.js";
import {HIT,RUN} from "/film/hits.js";
import {passage,slab,chock,granite,W,H,T} from "/film/granite.js";
import {BZ as BZ0,belzoni} from "/film/people.js";
import {WM,workman,gripBar,lookAt,crawl,mixPose} from "/film/crew.js";
import {gap6,motes,grit,puff} from "/film/levering.js";
export const gapAt=gap6;
const BZ={...BZ0,n2h:[0,.182,.052]}; // he lifts his head as high as his neck allows
const PI=Math.PI,IN=HIT["7 his shoulder goes in"],STOP=HIT["7 his shoulder stops dead"],BREATH=HIT["7 he breathes"],AWAY=HIT["8 the other man goes away"],DRAG=RUN["8 his drags, the light sways at each"];
const DT=HIT["71 the same stop"]-STOP; // the second time, 377 seconds later, he does exactly the same
const G=.36,io=u=>{u=clamp(u);return u*u*(3-2*u);};
// ---- he lies along the left wall, his head up against the stone, his right arm in under it. d: how far he still has to go
const LIE={rot:[PI-.532,1.699,0],sp:[-.444,.367,-1.041],shR:[.05,.05],shL:[.01,.0],eR:[-.4,-1,.1],eL:[-1,.35,.5],dR:[.22,.40,-1],bR:[.30,1,.45],dL:[-.10,.02,-1],bL:[0,1,0],kR:[.35,-1,-.1],kL:[-.35,-1,-.1],tR:[.14,-.30,1],tL:[-.14,-.30,1]};
const go=track([[28.4,-.235],[IN,-.230],[IN+.24,-.115],[IN+.38,-.105],[STOP,0,"hit"],[STOP+.55,.014],[BREATH,.014],[41,.014]]),roll=track([[28.4,0],[IN+.05,0],[IN+.30,.15],[STOP,-.05,"hit"],[STOP+.6,.0]]);
const BR=track([[28.4,0],[IN-.05,.012],[IN+.1,.013],[STOP,.006,"hit"],[BREATH-.02,.007],[BREATH+.10,.012],[BREATH+.62,-.004],[31.9,.012],[33.1,0],[34.4,.009],[35.8,0],[37.2,.009],[38.7,0],[40.0,.009],[41,0]]);
const lookK=track([[AWAY-.1,0],[AWAY+1.2,1],[36,1.35]]),head=track([[STOP,0],[STOP+.10,.10],[STOP+.5,0],[31.0,0],[31.7,-.06],[34,-.06],[38,.05]]);
const poseAt=t=>{const d=go(t),r=roll(t),h=head(t),k=lookK(t);const p={...LIE,pel:[-.147,.171,.960-d],rot:[LIE.rot[0],LIE.rot[1],r*.5],sp:[LIE.sp[0]+r*.3,LIE.sp[1]+r*.6,LIE.sp[2]],
  wR:[.128+.010*clamp(d/-.11),.068,-.170-d],wL:[-.37,.052,.40],aR:[.02,.085,1.90-d*.8],aL:[-.30,.085,1.92-d*.55],br:BR(t)};p.hd=lookAt(BZ,p,[.72-.10*k,-.26+h,-.64-.12*k],[.10,.90,-.40]);return p;};
const FL=blendPose(POSE.flat,POSE.rest,.35),RE=blendPose(POSE.flat,POSE.rest,.42),SPREAD={...blendPose(POSE.flat,POSE.rest,.16),sp:[-.22,-.06,.11,.28]};
// the fingers open when the light starts to go, and lie down one after another
const reachK=track([[AWAY-.04,0],[AWAY+.32,1],[AWAY+1.1,1],[AWAY+2.2,0]]);
// ---- the man on the far side. He kneels against the right-hand wall and holds the candle down to the floor, so that the light comes to us under the stone; then he turns, takes it with him and goes on, on hands and knees
const MB=WM(1.88,{sw:.165}),MK=MB.k,SIT={pel:[.33,.205,-1.40],rot:[-PI/2+.42,.80,-.34],sp:[.36,.10,-.22],hd:[0,.1,0],shR:[0,.03],shL:[.02,.06],aR:[.455,.06,-1.50],aL:[.450,.06,-1.30],kR:[-1,.1,-.25],kL:[-1,.1,.25],tR:[.5,-.3,-.15],tL:[.5,-.3,.10],wR:[-.06,.045,-1.56],wL:[.29,.05,-.66],eR:[.2,.6,-1],eL:[.6,.5,.3],dR:[-1,-.05,-.2],bR:[0,1,0],dL:[-.8,0,.6],bL:[.6,0,.8]};
const ZS=[1.50,1.80,2.2,2.65,3.15,3.7,4.4,5.2,6.0,6.8,7.6,8.4],walk=crawl(DRAG.map((d,i)=>[d,-ZS[i]]),{x:.315,k:MK*.97,legs:.085,hands:.13,carry:"L",from:-1.42,first:1,dur:.46}),turn=track([[AWAY-.05,0],[AWAY+.80,1]]);
// where the candle stands: brought from behind him, set down on this side, taken along on his left, beside him, so that its light still comes back to us along the floor
const cand=track([[30.05,[-.12,.10,-1.95]],[30.50,[-.06,.085,-1.55]],[31.10,[.25,.03,-.72]],[31.30,[.29,.002,-.66]],[AWAY,[.29,.002,-.66]],[AWAY+.36,[.20,.045,-.95]],[AWAY+.80,[.03,.04,-1.55]],...DRAG.slice(1).map((d,i)=>[d+.40,[-.04,.040,-ZS[i+1]-.42]])]);
const swayAt=t=>{let s=0,h=0;DRAG.forEach((d,i)=>{const u=t-d;if(u<0||u>.75)return;const k=Math.sin(PI*Math.min(1,u/.55))*Math.exp(-u*1.4);s+=(i%2?-1:1)*k;h+=k;});return[s,h];};
const manAt=t=>{const k=io(turn(t)),p=mixPose(SIT,walk(t),k),c=cand(t),h=[c[0],c[1]+.052,c[2]];p.rot[0]=lerp(SIT.rot[0],-PI,k);if(k<1&&k>0)p.pel[1]+=.05*Math.sin(PI*k);p.eL=[lerp(1,-.8,k),lerp(-.55,.3,k),lerp(.1,.6,k)];return gripBar(MB,p,{L:[h,[0,-1,0]]},.98*MK/.95,.0135);};
const DBG=new URLSearchParams(location.search).get("dbg");
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.035;D.background=new THREE.Color("#040405");const t0=performance.now();
 passage(D,{right:.30,rr:.55});const SL=group(D);slab(SL,0);SL.position.y=G;chock(D,-.50,.06,G,3);chock(D,.50,-.02,G,8);chock(D,.485,.11,G*.55,5);
 // beyond the stone: the candle
 const c=group(D);candle(c,{h:.165,r:.0135,seed:6,fh:.044,k:3.0});const cl=new THREE.PointLight("#FFCE9A",2,9,1.5);cl.castShadow=true;cl.shadow.mapSize.set(1024,1024);cl.shadow.bias=-.0006;cl.shadow.normalBias=.004;cl.shadow.radius=4;cl.shadow.camera.near=.03;cl.shadow.camera.far=7;cl.position.set(-.012,.202,.030);c.add(cl);
 const hit=[floor(0),p=>block([0,G+.6,0],[.8,.6,T/2])(p)];
 const P0=solve(BZ,poseAt(BREATH)),B=belzoni(D,P0,{hit,coat:{sheen:.35,sheenC:"#7A8296",mat:clothMat({sheen:.35})},dust:.34,head:{cell:.0030,beard:{n:4200},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F",cell:.0030}},hand:{cell:.0021,wrist:.022},loose:(x,y,z)=>.75*clamp((y-.20)/.12)*clamp((z-.45)/.3)});
 const m0=manAt(BREATH+.9),MAN=workman(D,solve(MB,m0),{hit:[floor(0)],cell:.0085,skin:"#5A3B2A",c:"#5C5444",cap:"cap",hc:.0021,foot:.0040,hcell:.005,head:0,thick:.90,girth:.88});
 // only the hand that holds the candle throws a shadow: his knees would put the light out and on again at every step
 MAN.K.forEach(k=>{if(k!=="aL")MAN[k].castShadow=false;});MAN.hR.m.castShadow=false;
 // his own lamp, held behind us on the left by somebody: it shows his back, his turban and the stone
 const lamp=new THREE.PointLight("#FFD3A4",3.1,4.5,1.6);lamp.position.set(-.22,.84,2.15);lamp.castShadow=true;lamp.shadow.mapSize.set(1024,1024);lamp.shadow.bias=-.001;lamp.shadow.normalBias=.006;lamp.shadow.radius=4;lamp.shadow.autoUpdate=false;D.add(lamp);
 const bo=new THREE.PointLight("#FFC892",.10,1.2,1.4);bo.position.set(.36,.30,.60);D.add(bo);const day=new THREE.DirectionalLight("#9DB4CC",.16);day.position.set(.15,.75,3);D.add(day);
 const gr=grit(D,()=>G,[[STOP,150,-.30,.20]]),pf=puff(D,()=>G,[[STOP,160,-.28,.20]],{k:.010,size:24}),mo=motes(D,120,[0,.19,.1],[.5,.17,.75],{size:.0015,a:.45,v:[0,0,.02]});
 console.warn("gap built",(performance.now()-t0).toFixed(0),"ms; he has",B.cells(),"points");let still=0;if(DBG){D.environmentIntensity=.8;D.add(new THREE.HemisphereLight("#fff","#888",1.5));}
 return{scene:D,draw(s){const again=s.t>300,t=again?s.t-DT:s.t;
  const P=solve(BZ,poseAt(t)),M_={go,x:t=>0};
  // cloth and turban go on for a fifth of a second when the shoulder has stopped
  const late=t>STOP&&t<STOP+1.2?.020*Math.exp(-(t-STOP)*7)*Math.sin((t-STOP)*15):0,p2=poseAt(t);p2.pel=[p2.pel[0],p2.pel[1]-late*.5,p2.pel[2]-late];const Pl=solve(BZ,p2);
  B.pose(P,Pl,{R:again?RE:blendPose(RE,SPREAD,reachK(t)),L:FL});gr(t);pf(t);mo(s.t);
  const fl=1+.05*Math.sin(9*t)+.03*Math.sin(23*t);lamp.intensity=3.1*(1+.02*Math.sin(5.3*t));lamp.shadow.needsUpdate=t<BREATH||still<2;if(t>=BREATH)still++;else still=0;
  const on_=!again&&t>30.05&&t<40.62;c.visible=on_;MAN.show(on_);const sw=swayAt(t),cp=cand(t);c.position.set(cp[0]+.02*sw[0]*io(turn(t)),cp[1],cp[2]);c.rotation.z=-.08*sw[0]*io(turn(t));if(on_){const p=manAt(t),Q=solve(MB,p);MAN.pose(Q,Q,{L:POSE.grip,R:FL});}
  bo.intensity=lerp(.42,.10,clamp((t-30.4)/.8));cl.intensity=2.0*(1+.05*Math.sin(9*t+1)+.03*Math.sin(23*t))*clamp((t-30.3)/.8)*(1-clamp((t-38.6)/1.9));
  if(DBG){SL.visible=false;const f=dolly([-.35,.75,.1],[-.35,.75,.1],[.2,.25,-1.4],[.2,.25,-1.4],62,s,0);return{ex:1.2,ap:0};}
  const u=clamp((t-28.7)/12),f=dolly([.30,.50,1.76],[.30,.50,1.70],[.06,.345,0],[.06,.345,0],40,{...s,u},.002);
  return{focus:f-.25,ap:3,ex:1.6,grain:.03,vig:.45,bloom:.42,th:1.3,ao:.9,aoR:.10};}};}
