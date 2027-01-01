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
import {gap6,motes,grit,puff,ironBar} from "/film/levering.js";
import {AT,athanasi} from "/film/athan.js";
import {cloth,hand,headFrame} from "/film/folk1818.js";
import {liveHead} from "/film/live.js";
import {ell,cone} from "/film/clay.js";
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
// ---- repair 1, shot 7: until the light comes we are on the other side of the stone, low and close. His head and his hand are through; the shoulders come up against the back edge of the stone and stop. He tries again, turned on the other shoulder, and it is the same
const CUT=30.56,shove=track([[28.4,.155],[IN,.150],[IN+.24,.050],[IN+.40,.040],[STOP,0,"hit"],[STOP+.14,.002],[29.86,.052],[29.98,.054],[30.22,0,"hit"],[30.7,.002]]),twist=track([[28.4,.03],[IN,.03],[STOP,-.02,"hit"],[29.90,-.13],[30.02,-.13],[30.22,-.085],[30.7,-.080]]);
function jam(D){const G_=group(D),B=group(G_),sq=[0,1,0,.80],K={pel:[.0,.20,1.45],che:[-.08,.235,.72],nk:[-.11,.235,.24],sR:[.19,.275,.335],sL:[-.39,.275,.35],eR:[.29,.105,.04],wR:[.165,.050,-.215],eL:[-.47,.11,.62],wL:[-.40,.05,.86]};
 cloth(B,[{k:.02,s:[cone(K.pel,K.che,.205,.225,{k:.05,sq}),cone(K.che,K.nk,.215,.10,{k:.06,sq:[0,1,0,.85]}),cone(K.sL,K.sR,.118,.118,{k:.07}),cone(K.sR,K.eR,.112,.078,{k:.045}),cone(K.eR,K.wR,.078,.058,{k:.03}),cone(K.sL,K.eL,.110,.074,{k:.045}),cone(K.eL,K.wL,.074,.058,{k:.03})]},{k:.010,op:-1,s:[cone([.205,.056,-.15],[.13,.045,-.245],.043,.043)]}],{c:"#26344F",dark:"#05060A",dust:"#9A917F",dustK:.62,cell:.0062,folds:[{a:K.sR,b:K.eR,R:.15,n:30,amp:.012,ph:1},{a:[.27,.11,-.02],b:[.20,.07,-.16],R:.12,n:30,amp:.012,x:1,ph:3},{a:K.sL,b:K.sR,R:.17,n:26,amp:.013,ph:2},{a:K.sL,b:K.eL,R:.15,n:30,amp:.010,ph:8}]});
 const hb=hand(B,blendPose(POSE.flat,POSE.rest,.30),1,{skin:"#C08A66",palm:"#D9A98A",scale:1.13,dirt:"#8F846F",dirtK:.40,cell:.0019,wrist:.10});handFrame(hb,[.165,.036,-.21],[-.30,-.04,-.95],[.04,1,-.05]);
 cloth(B,[{k:.004,s:[cone([.19,.050,-.185],[.158,.043,-.228],.044,.041,{k:.01})]},{k:.003,op:-1,s:[cone([.205,.052,-.165],[.135,.040,-.25],.036,.036)]}],{c:"#C9BEA6",dark:"#3A2E22",cell:.0035});
 const HD=liveHead(B,"belzoni",{lid:.60,tilt:.25},{talk:0,beard:{n:8200},tache:{},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F"},scale:1.10,cell:.0019,dust:"#A89C88",dustK:.30});
 return{G:G_,pose(t){const d=shove(t),w=twist(t),e=clamp((t-28.7)/.3)*(1-.55*clamp((t-30.28)/.25))*(t>STOP&&t<29.9?.6:1),q=t>STOP&&t<29.8?.006*Math.exp(-(t-STOP)*9)*Math.sin((t-STOP)*40):0;B.position.set(-.030*(w/.13),0,d+q);B.rotation.z=w;
  headFrame(HD,[-.10,.205,-.035+q],[.34,-.02-.10*(1-e),-.90],[-.44,.85,-.02]);HD.set({lid:lerp(.62,.34,e),yaw:.10,pitch:.10,browL:.8-.7*e,browR:.8-.7*e});}};}
const DBG=new URLSearchParams(location.search).get("dbg");
export async function make(env,b){const cm=b.lines[0].cam;if(cm==="empty"||cm==="waits")return empty(env,b);if(cm==="passby")return passby(env,b);if(cm==="through")return through(env,b);const first_=b.t0<300;const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.035;D.background=new THREE.Color("#040405");const t0=performance.now();
 passage(D,{right:.30,rr:.55});const SL=group(D);slab(SL,0);SL.position.y=G;chock(D,-.50,.06,G,3);chock(D,.50,-.02,G,8);chock(D,.485,.11,G*.55,5);
 // beyond the stone: the candle
 const c=group(D);candle(c,{h:.165,r:.0135,seed:6,fh:.044,k:3.0});const cl=new THREE.PointLight("#FFCE9A",2,9,1.5);cl.castShadow=true;cl.shadow.mapSize.set(1024,1024);cl.shadow.bias=-.0006;cl.shadow.normalBias=.004;cl.shadow.radius=4;cl.shadow.camera.near=.03;cl.shadow.camera.far=7;cl.position.set(-.012,.206,.045);c.add(cl);
 const hit=[floor(0),p=>block([0,G+.6,0],[.8,.6,T/2])(p)];
 const P0=solve(BZ,poseAt(BREATH)),GB=group(D),B=belzoni(GB,P0,{hit,coat:{sheen:.35,sheenC:"#7A8296",mat:clothMat({sheen:.35})},dust:.34,head:{cell:.0030,beard:{n:4200},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F",cell:.0030}},hand:{cell:.0021,wrist:.022},loose:(x,y,z)=>.75*clamp((y-.20)/.12)*clamp((z-.45)/.3)});
 const m0=manAt(BREATH+.9),MAN=workman(D,solve(MB,m0),{hit:[floor(0)],cell:.0085,skin:"#5A3B2A",c:"#5C5444",cap:"cap",hc:.0021,foot:.0040,hcell:.005,head:0,thick:.90,girth:.88});
 // only the hand that holds the candle throws a shadow: his knees would put the light out and on again at every step
 MAN.K.forEach(k=>{MAN[k].castShadow=false;});MAN.hR.m.castShadow=false;
 // his own lamp, held behind us on the left by somebody: it shows his back, his turban and the stone
 const lamp=new THREE.PointLight("#FFD3A4",3.1,4.5,1.6);lamp.position.set(-.22,.84,2.15);lamp.castShadow=true;lamp.shadow.mapSize.set(1024,1024);lamp.shadow.bias=-.001;lamp.shadow.normalBias=.006;lamp.shadow.radius=4;lamp.shadow.autoUpdate=false;D.add(lamp);
 const bo=new THREE.PointLight("#FFC892",.10,1.2,1.4);bo.position.set(.36,.30,.60);D.add(bo);const day=new THREE.DirectionalLight("#9DB4CC",.16);day.position.set(.15,.75,3);D.add(day);
 const J=first_?jam(D):null,key=new THREE.PointLight("#FFCE9A",0,4,1.5);key.position.set(.46,.20,-.74);key.castShadow=true;key.shadow.mapSize.set(1024,1024);key.shadow.bias=-.0008;key.shadow.normalBias=.005;key.shadow.radius=5;key.shadow.camera.near=.05;key.shadow.camera.far=6;D.add(key);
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
  const fr=J&&t<CUT;GB.visible=!fr;if(J)J.G.visible=fr;key.intensity=0;day.intensity=fr?0:.16;if(fr)bo.position.set(.05,.13,-.03);else bo.position.set(.36,.30,.60);if(fr){bo.intensity=.055;J.pose(t);key.intensity=1.5*(1+.04*Math.sin(9*t)+.03*Math.sin(23*t));cl.intensity=0;c.visible=false;MAN.show(false);lamp.shadow.needsUpdate=true;
   const f=dolly([.06,.17,-1.08],[.06,.17,-1.05],[-.05,.235,.2],[-.05,.235,.2],36,{...s,u:clamp((t-28.7)/1.9)},.001);return{focus:f-.14,ap:3,ex:1.35,grain:.03,vig:.5,bloom:.42,th:1.3,ao:.9,aoR:.08};}
  if(DBG){SL.visible=false;const f=dolly([-.35,.75,.1],[-.35,.75,.1],[.2,.25,-1.4],[.2,.25,-1.4],62,s,0);return{ex:1.2,ap:0};}
  const u=clamp((t-28.7)/12),f=dolly([.30,.50,1.76],[.30,.50,1.70],[.06,.345,0],[.06,.345,0],40,{...s,u},.002);
  return{focus:f-.25,ap:3,ex:1.6,grain:.03,vig:.45,bloom:.42,th:1.3,ao:.9,aoR:.10};}};}

// ---- shots 128 and 147: the picture of the first minute with nobody in front of it. The light stands on the far side, and waits
function stage_(env,G=.36){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.035;D.background=new THREE.Color("#040405");passage(D,{right:.30,rr:.55});const SL=group(D);slab(SL,0);SL.position.y=G;chock(D,-.50,.06,G,3);chock(D,.50,-.02,G,8);chock(D,.485,.11,G*.55,5);return D;}
const candleAt=(D,o)=>{const c=group(D),cd=candle(c,{r:.0135,seed:6,fh:.044,k:3.0,...o}),cl=new THREE.PointLight("#FFCE9A",2,9,1.5);cl.castShadow=true;cl.shadow.mapSize.set(1024,1024);cl.shadow.bias=-.0006;cl.shadow.normalBias=.004;cl.shadow.radius=4;cl.shadow.camera.near=.03;cl.shadow.camera.far=7;cl.position.set(-.012,o.h+.041,.045);c.add(cl);c.cl=cl;c.fl=cd.flame;return c;};
function empty(env,b){const t0=performance.now(),D=stage_(env),last=b.lines[0].cam==="waits",H_=last?.070:.165,c=candleAt(D,{h:H_}),T0=b.t0;
 const MAN=workman(D,solve(MB,manAt(BREATH+.9)),{hit:[floor(0)],cell:.0085,skin:"#5A3B2A",c:"#5C5444",hc:.0019,foot:.0040,head:0,thick:.90,girth:.88});MAN.K.forEach(k=>{MAN[k].castShadow=false;});MAN.hR.m.castShadow=false;
 const bo=new THREE.PointLight("#FFC892",.24,1.2,1.4);bo.position.set(.36,.30,.60);D.add(bo);const day=new THREE.DirectionalLight("#9DB4CC",.17);day.position.set(.15,.75,3);D.add(day);const gr=grit(D,()=>G,last?[[933.0,2,.05,.12]]:[[797.2,3,-.05,.20]]),mo=motes(D,90,[0,.19,.1],[.5,.17,.75],{size:.0013,a:.40,v:[0,0,.02]});
 // 797.9: it is moved a hand's breadth to the right, as if it had heard. 934.4: it is lifted, and held there
 const mv=last?track([[930,[0,0,0]],[HIT["147 cloth on stone, once"],[0,0,0]],[HIT["147 cloth on stone, once"]+.32,[-.008,.026,.01]],[940,[-.010,.026,.01]]]):track([[796,[0,0,0]],[797.84,[0,0,0]],[798.24,[.036,.0,.012]],[800,[.036,0,.012]]]);console.warn("empty built",(performance.now()-t0).toFixed(0),"ms");
 return{scene:D,draw(s){const t=s.t,q=mv(t),v=mv(t+.04).map((a,i)=>(a-mv(t-.04)[i])/.08),at_=[.29+q[0],.002+q[1],-.66+q[2]],p={...SIT};p.wL=[...SIT.wL];p.br=.005*Math.sin(t*2.2);const h=[at_[0],at_[1]+(last?.030:.052),at_[2]];p.eL=[1,-.55,.1];const P=solve(MB,gripBar(MB,p,{L:[h,[0,-1,0]]},.98*MK/.95,.0135));MAN.pose(P,P,{L:POSE.grip,R:FL});gr(t);mo(t);c.position.set(...at_);
  c.fl.rotation.z=clamp(v[0]*2.5,-.5,.5)+(last?.05*Math.sin(t*6.1)*Math.sin(t*2.3):.02*Math.sin(t*5));c.fl.scale.y=1+.06*Math.sin(17*t)*Math.sin(5*t)+(last?.05*Math.sin(11*t):0);c.cl.intensity=(last?1.75:2.0)*(1+(last?.07:.05)*Math.sin(9*t+1)+.03*Math.sin(23*t));
  const f=dolly([.30,.50,1.70],[.30,.50,last?1.62:1.66],[.06,.345,0],[.06,.345,0],40,s,.002);return{focus:f-.25,ap:3,ex:1.6,grain:.03,vig:.45,bloom:.42,th:1.3,ao:.9,aoR:.10};}};}
// ---- shot 138: he is stuck, and past him along the floor comes the small one, out of his shirt, and under the stone, which takes some skin and lets him through
function passby(env,b){const t0=performance.now(),D=stage_(env),SHIRT=HIT["138 his shirt on the lever"],SK_=HIT["138 the stone takes skin"],IN_=HIT["138 he is through"];
 const c=candleAt(D,{h:.13});const hit=[floor(0),p=>block([0,G+.6,0],[.8,.6,T/2])(p)];
 const B=belzoni(D,solve(BZ,poseAt(BREATH)),{hit,coat:{sheen:.35,sheenC:"#7A8296",mat:clothMat({sheen:.35})},dust:.34,head:{cell:.0032,beard:{n:3600},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F",cell:.0030}},hand:{cell:.0021,wrist:.022}});
 const lamp=new THREE.PointLight("#FFD3A4",3.1,4.5,1.6);lamp.position.set(-.22,.84,2.15);lamp.castShadow=true;lamp.shadow.mapSize.set(1024,1024);lamp.shadow.bias=-.001;lamp.shadow.normalBias=.006;lamp.shadow.radius=4;D.add(lamp);const bo=new THREE.PointLight("#FFC892",.35,1.4,1.4);bo.position.set(.40,.55,1.25);D.add(bo);const day=new THREE.DirectionalLight("#9DB4CC",.16);day.position.set(.15,.75,3);D.add(day);
 // he comes in under our chin: hips, step by step; sticks when the stone has his back; and then two long pulls
 const go_=crawl([[860.24,2.02],[860.60,1.66],[860.96,1.34],[861.32,1.05],[861.70,.79],[862.06,.60],[862.62,.42],[862.90,.12],[863.12,-.26],[863.34,-.70],[863.62,-1.05],[863.95,-1.45],[864.4,-1.85],[864.9,-2.3]],{x:t=>.325,low:1,k:AT.k,dur:.30,from:2.40,legs:.085,hands:.10});
 const arch=track([[861.95,0],[862.30,1],[862.56,1],[862.80,0]]),shake=t=>t>862.28&&t<862.60?.006*Math.sin((t-862.28)*55):0;
 const pa=t=>{const p=go_(t),a=arch(t);p.pel=[p.pel[0]+shake(t),p.pel[1]+.035*a,p.pel[2]];p.sp=[p.sp[0]-.16*a,p.sp[1],0];p.hd=[-.95*io((t-861.2)/.5),p.hd[1]+.15,0];p.eL=[-.22,.05,1];p.eR=[.22,.05,1];return p;};
 const A=athanasi(D,solve(AT,pa(861.6)),{hit,cell:.0080,hc:.0024,foot:.0032,hcell:.0028});
 // the long bar leans in the corner; his shirt flies on to it and swings
 const BL=ironBar(D,1.05);BL.position.set(.495,.0,.56);BL.quaternion.setFromUnitVectors(V(0,1,0),V(.018,1,-.12).normalize());const SC={c:"#D8D2C4",dark:"#8A7E68",dustK:.12},HK=[.485,.80,.475];
 const hung=group(D,...HK);hung.scale.setScalar(.86);cloth(hung,[{k:.03,s:[ell([0,.0,0],[.05,.035,.06],{k:.03}),cone([0,.0,.0],[-.01,-.16,.035],.045,.085,{k:.05,sq:[.25,0,.97,.42]}),cone([-.01,-.16,.035],[.0,-.36,.045],.085,.105,{k:.05,sq:[.25,0,.97,.34]}),cone([-.05,-.04,.03],[-.115,-.27,.055],.036,.034,{k:.03}),cone([.045,-.04,.02],[.075,-.25,.05],.034,.032,{k:.03})]}],{...SC,cell:.0065,folds:[{a:[0,.0,.02],b:[-.02,-.38,.05],R:.20,n:26,amp:.014},{a:[-.05,-.05,.03],b:[-.12,-.28,.06],R:.08,n:34,amp:.007}]});
 const fly=track([[861.02,[.60,.18,1.62]],[861.28,[.50,.74,.96]],[SHIRT,HK]]),turn_=track([[861.02,0],[SHIRT,1]]);const gr=grit(D,()=>G,[[SK_,60,.20,.45],[IN_,20,.2,.45]]),pf=puff(D,()=>G,[[SK_,60,.20,.45]],{k:.010,size:22}),mo=motes(D,120,[0,.19,.1],[.5,.17,.75],{size:.0015,a:.45,v:[0,0,.02]});
 // the light beyond belongs to the first man: he is further in, and holds it up while the second comes through
 const cp=track([[857.5,[.20,.06,-1.55]],[860.8,[.20,.06,-1.55]],[862.0,[.10,.10,-1.45]],[863.2,[.02,.12,-1.75]],[866.2,[-.06,.12,-2.15]]]);console.warn("passby built",(performance.now()-t0).toFixed(0),"ms");
 const lk=track([[860.5,0],[861.3,1],[863.2,1],[864.2,.6]]);
 return{scene:D,draw(s){const t=s.t,p=poseAt(31.5),b_=.5+.5*Math.sin(t*2.0),q=lk(t);p.br=lerp(-.002,.010,b_)*(t>862.2&&t<863.3?.2:1);p.hd=lookAt(BZ,p,[.72+.12*q,-.26-.10*q,-.64+.10*q],[.10,.90,-.40]);const P=solve(BZ,p);B.pose(P,P,{R:RE,L:FL});
  const on=t>860.0;A.show(on);if(on){const Q=solve(AT,pa(t));A.pose(Q,Q,{L:FL,R:FL},{lid:t>862.3&&t<862.75?.06:.6});A.graze(io((t-SK_)/.18));}
  const f1=t<SHIRT,w=t-SHIRT,sw=f1?0:.42*Math.exp(-w*1.7)*Math.sin(w*2*PI/.5+.2)+.02*Math.sin(t*1.7);const u=turn_(t),p_=fly(t);hung.visible=t>861.02;hung.position.set(...p_);hung.rotation.set(lerp(-1.9,sw*.5,u),lerp(1.1,-.35,u),lerp(1.6,sw,u));
  const k=cp(t),f_=1+.05*Math.sin(9*t+1)+.03*Math.sin(23*t);c.position.set(...k);c.cl.intensity=2.2*f_*lerp(1,.75,io((t-863.4)/2));lamp.intensity=3.1*(1+.02*Math.sin(5.3*t));lamp.shadow.autoUpdate=t<866;gr(t);pf(t);mo(t);
  const f=dolly([.30,.53,2.02],[.30,.53,2.00],[.07,.345,0],[.07,.345,0],40,s,.0015);return{focus:f-.45,ap:3,ex:1.6,grain:.03,vig:.45,bloom:.40,th:1.3,ao:.9,aoR:.10,at:{two:[1010,330]}};}};}

// ---- shot 75, the second picture: the stone that stopped him twice is a hand higher now. Turban, one shoulder, stuck; the other shoulder with a jerk; and the boots
function through(env,b){const t0=performance.now(),G2=.47,D=stage_(env,G2),INN=HIT["75 his shoulders in the gap"],JERK=HIT["75 the jerk, a seam rips"],GONE=HIT["75 his boots are through"];
 const c=candleAt(D,{h:.080}),hit=[floor(0),p=>block([0,G2+.6,0],[.8,.6,T/2])(p)];
 const pz=track([[436.5,1.06],[437.02,1.03],[INN,.94],[INN+.38,.63,"hit"],[JERK-.10,.615],[JERK-.02,.64],[JERK+.10,.40],[JERK+.34,.26],[JERK+.62,-.18],[GONE,-1.02],[439.5,-1.55]]),rl=track([[436.9,0],[INN,.10],[INN+.38,.34,"hit"],[JERK-.02,.38],[JERK+.10,-.22],[JERK+.5,0]]),arm=track([[436.9,0],[INN+.2,1],[JERK,1.2],[JERK+.5,0],[GONE,1]]),kick=track([[JERK+.3,0],[JERK+.45,1],[JERK+.62,0],[JERK+.78,-1],[GONE,0]]);
 const P_=t=>{const z=pz(t),r=rl(t),a=arm(t),k=kick(t),stuck=t>INN+.38&&t<JERK-.02?Math.sin((t-INN)*40)*.004:0;return{pel:[-.055+.02*r+stuck,.172+.02*Math.abs(r),z],rot:[PI-.04,1.50,r*.55],sp:[-.10,.10*r,r*.5],hd:[.10*r,-.42,0],shR:[.03,.05+.05*a],shL:[.03,.08-.04*a],wR:[.20,.060,z-1.02-.10*a],wL:[-.30,.055,z-.96+.12*a],eR:[1,.4,.2],eL:[-1,.4,.2],aR:[.10+.05*Math.max(0,k),.088,z+.93-.20*Math.max(0,k)],aL:[-.18-.05*Math.max(0,-k),.088,z+.94-.20*Math.max(0,-k)],kR:[.6,-1,-.1],kL:[-.6,-1,-.1],tR:[.16,-.30,1],tL:[-.16,-.30,1],dR:[0,-.05,-1],bR:[.1,1,0],dL:[0,-.05,-1],bL:[-.1,1,0],br:.004};};
 const B=belzoni(D,solve(BZ,P_(INN+.3)),{hit,coat:{sheen:.35,sheenC:"#7A8296",mat:clothMat({sheen:.35})},dust:.44,head:{cell:.0032,beard:{n:3600},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F",cell:.0030}},hand:{cell:.0024,wrist:.022}});
 const lamp=new THREE.PointLight("#FFD3A4",3.1,4.5,1.6);lamp.position.set(-.22,.84,2.15);lamp.castShadow=true;lamp.shadow.mapSize.set(1024,1024);lamp.shadow.bias=-.001;lamp.shadow.normalBias=.006;lamp.shadow.radius=4;D.add(lamp);const bo=new THREE.PointLight("#FFC892",.30,1.4,1.4);bo.position.set(.40,.40,1.0);D.add(bo);const day=new THREE.DirectionalLight("#9DB4CC",.16);day.position.set(.15,.75,3);D.add(day);
 const gr=grit(D,()=>G2,[[INN+.36,50,-.3,.25],[JERK,160,-.35,.35]]),pf=puff(D,()=>G2-.1,[[JERK,150,-.3,.3]],{k:.010,size:24}),mo=motes(D,110,[0,.2,.1],[.5,.18,.75],{size:.0015,a:.45,v:[0,0,.02]});c.position.set(.36,.002,-.80);console.warn("through built",(performance.now()-t0).toFixed(0),"ms");
 return{scene:D,draw(s){const t=s.t,late=t>JERK&&t<JERK+.9?.018*Math.exp(-(t-JERK)*6)*Math.sin((t-JERK)*16):0,P=solve(BZ,P_(t)),q=P_(t);q.pel=[q.pel[0],q.pel[1],q.pel[2]+late];B.pose(P,solve(BZ,q),{R:FL,L:FL});gr(t);pf(t);mo(t);const f_=1+.05*Math.sin(9*t+1)+.03*Math.sin(23*t);c.cl.intensity=1.9*f_;lamp.intensity=3.1*(1+.02*Math.sin(5.3*t));
  const f=dolly([.30,.50,1.76],[.30,.50,1.72],[.06,.345,0],[.06,.345,0],40,s,.002);return{focus:f-.30,ap:3,ex:1.6,grain:.03,vig:.45,bloom:.42,th:1.3,ao:.9,aoR:.10};}};}
