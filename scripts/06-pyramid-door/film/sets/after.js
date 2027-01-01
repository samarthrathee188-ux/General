// The same place, afterwards. cam still: 71, he comes back out and sits down on his heels, and nobody knows where to look. cam take: 72, a thin hand takes the candle out of his. cam under: two soles go in under the stone,
// the light moves away under it, the shadows go along the wall, one man breathes. Who goes in has no face, and nobody looks at him.
import {THREE,V,clamp,lerp,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {candle,clothMat,handFrame,POSE,blendPose} from "/film/folk1818.js";
import {track,solve,floor,block} from "/film/rig.js";
import {HIT,RUN} from "/film/hits.js";
import {slab,oilLamp,W,H,T} from "/film/granite.js";
import {BZ,belzoni} from "/film/people.js";
import {WM,workman,gripBar,lookAt,mixPose,crawl,arms,fistAt} from "/film/crew.js";
import {passageCut,ironBar,wedge,motes,STEP} from "/film/levering.js";
import {CAM,LOOK,FOV} from "/film/levers.js";
const PI=Math.PI,G=.36,io=u=>{u=clamp(u);return u*u*(3-2*u);},DR=RUN["72 his drags, the light and the four shadows sway at each"];
const FLAT=blendPose(POSE.flat,POSE.rest,.35),REST=blendPose(POSE.rest,POSE.flat,.2);
// ---- Belzoni: under the edge as in the gap picture, back on hands and knees, and down on his heels
const LYING={pel:[-.02,.171,1.02],rot:[PI-.25,1.62,0],sp:[-.30,.2,-.55],hd:[0,-.7,0],shR:[.05,.05],shL:[.01,0],wR:[.20,.068,-.08],wL:[-.30,.052,.50],eR:[-.4,-1,.1],eL:[-1,.35,.5],aR:[.13,.085,1.96],aL:[-.16,.085,1.98],kR:[.35,-1,-.1],kL:[-.35,-1,-.1],tR:[.14,-.30,1],tL:[-.14,-.30,1],dR:[.1,.1,-1],bR:[.2,1,.2],dL:[-.1,.02,-1],bL:[0,1,0]};
const FOURS={pel:[-.02,.44,1.46],rot:[PI-.1,1.20,0],sp:[.05,0,-.1],hd:[0,-.45,0],shR:[.02,.04],shL:[.02,.04],wR:[.22,.052,.62],wL:[-.24,.052,.66],eR:[1,.1,.6],eL:[-1,.1,.6],aR:[.13,.09,1.84],aL:[-.15,.09,1.86],kR:[.15,-1,-.4],kL:[-.15,-1,-.4],tR:[.1,-.2,1],tL:[-.1,-.2,1],dR:[0,0,-1],bR:[0,1,0],dL:[0,0,-1],bL:[0,1,0]};
const HEELS={pel:[-.02,.285,1.50],rot:[PI-.12,.34,0],sp:[.52,0,0],hd:[.12,.10,0],shR:[-.02,.05],shL:[-.02,.05],wR:[.19,.40,1.08],wL:[-.21,.40,1.08],eR:[.7,-.3,.6],eL:[-.7,-.3,.6],aR:[.14,.09,1.66],aL:[-.17,.09,1.66],kR:[.30,.3,-1],kL:[-.30,.3,-1],tR:[.12,-.12,1],tL:[-.12,-.12,1],dR:[.1,-.45,-1],bR:[.35,1,-.4],dL:[-.1,-.45,-1],bL:[-.35,1,-.4]};
const k1=track([[409.75,0],[410.75,1]]),k2=track([[410.70,0],[411.75,1]]);
const bz=t=>{const a=k1(t),b=k2(t),p=b>0?mixPose(FOURS,HEELS,b):mixPose(LYING,FOURS,a);p.br=.006*Math.sin(t*1.9)*(1-.4*b);const h=b*(io((t-412.2)/1.2)*.16);p.hd=[p.hd[0],p.hd[1]+h,p.hd[2]];return p;};
// he holds the candle out, low, at arm's length; when it is taken his hand stays a moment, open, and goes down
const TAKE=419.62,LET=419.83,HOLD=[.150,.425,.70],bzT=track([[418,[0]],[LET+.05,[0]],[LET+.9,[1]]]);
const bzHold=t=>{const p={...HEELS,rot:[PI-.05,.46,0],sp:[.58,.16,0],hd:[-.1,.05,0],shR:[-.02,.08],eR:[.5,-1,.3]},g=bzT(t)[0],c=[HOLD[0],HOLD[1]+.004*Math.sin(t*2),HOLD[2]];p.br=.005*Math.sin(t*1.9);gripBar(BZ,p,{R:[c,[0,-1,0]]},1.13,.0125);if(g>0){p.wR=p.wR.map((v,i)=>lerp(v,HEELS.wR[i],g));p.dR=p.dR.map((v,i)=>lerp(v,HEELS.dR[i],g));p.bR=p.bR.map((v,i)=>lerp(v,HEELS.bR[i],g));}return p;};
const sit=(x,z,yaw,o={})=>{const c=Math.cos(yaw-PI),s=Math.sin(yaw-PI),r=(a,b)=>[x+a*c+b*s,z-a*s+b*c],[ax,az]=r(.10,.16),[bx,bz_]=r(-.12,.16),[wx,wz]=r(.12,-.27),[vx,vz]=r(-.12,-.27),d=[Math.sin(yaw),-.25,Math.cos(yaw)],R=[c,0,-s];return{pel:[x,.235,z],rot:[yaw,o.p??.36,0],sp:[o.s??.50,o.tw||0,0],hd:[o.hy||0,o.hp??.30,0],shR:[-.02,.05],shL:[-.02,.05],aR:[ax,.075,az],aL:[bx,.075,bz_],kR:[d[0]+R[0]*.3,.35,d[2]+R[2]*.3],kL:[d[0]-R[0]*.3,.35,d[2]-R[2]*.3],tR:[-d[0],-.12,-d[2]],tL:[-d[0],-.12,-d[2]],wR:[wx,.330,wz],wL:[vx,.330,vz],eR:[R[0],-.2,R[2]],eL:[-R[0],-.2,-R[2]],dR:[d[0],-.4,d[2]],bR:[.2*R[0],1,.2*R[2]],dL:[d[0],-.4,d[2]],bL:[-.2*R[0],1,-.2*R[2]]};};
// ---- the thin one, flat on his belly under the stone, the candle in front of him
const ZH=[-.16,-.56,-.84,-1.10,-1.36,-1.62,-1.88,-2.14,-2.40,-2.66],MB=WM(1.88,{sw:.165}),go=crawl(DR.map((t,i)=>[t,ZH[i]]),{x:-.10,low:1,k:MB.k,carry:"R",from:.24,dur:.50,first:0,legs:.10}),TN=t=>{const p=go(t);p.pel[1]+=.02;return p;};
// the ribs go by the breath that is heard
const HB=HIT,rib=track([[418,.004],[419.4,.010],[HB["72 he breathes out, 1"],.011],[HB["72 he breathes out, 1"]+1.05,-.003],[HB["72 he breathes in, 2"],-.003],[HB["72 he breathes in, 2"]+.85,.011],[HB["72 he breathes out, 3"],.011],[HB["72 he breathes out, 3"]+1.05,-.003],[HB["72 he breathes in, 4"],-.003],[427,.004]]);
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.045;D.background=new THREE.Color("#040405");const t0=performance.now(),cam=b.lines[0].cam,B72=cam!=="still";
 passageCut(D);const SL=group(D);slab(SL,0);SL.position.y=G;for(const[x,sd]of[[.42,3],[-.45,9]])wedge(D,x,sd).position.z=.19+STEP*.5+.005-2*STEP;
 // beyond the stone the wall on our side is there: what happens in there we see only as light under the edge
 if(B72){const q=mesh(D,new THREE.BoxGeometry(.14,1.7,5).translate(.72,.75,-T/2-2.5),new THREE.MeshStandardMaterial({color:"#24201C",roughness:1}));q.material.userData.kind="lime";}
 const hit=[floor(0),block([-W/2-.2,.6,0],[.2,.8,6]),block([0,H+.2,0],[1,.2,6]),p=>block([0,G+.6,0],[.9,.6,T/2])(p)],BW=WM(1.66),BV=WM(1.60,{sw:.160}),c=B72?.0085:.0105;
 // the bars are out. The long one lies along the wall; the short one lies across one man's knees
 const BL=ironBar(D,2.12);BL.position.set(-.44,.016,.62);BL.rotation.x=PI/2;const BS=ironBar(D,1.22);
 const P3={still:sit(-.10,2.36,PI-.2,{hy:.30,hp:.42}),x:sit(.27,2.34,PI+.10,{p:.30,s:.52,hy:.45,hp:.34})};
 const who=[
  {B:BZ,p:B72?bzHold:bz},
  {B:BW,p:t=>{const p=sit(B72?-.20:.12,B72?2.82:2.72,PI+.05,{hy:.35,hp:.36});if(!B72){const w=.075*Math.sin((t-412)*4.2*Math.exp(-(t-412)*.32))*clamp((t-411.8)*4)*(1-io((t-413.2)/.7));p.wR=[.20+w*.9,.425,2.38];p.dR=[-.55,-.3,-.7];}p.br=.005*Math.sin(t*2.3+1);return p;}},
  {B:BW,p:t=>{const p=B72?{...P3.x}:{...P3.still};p.br=B72?rib(t):.006*Math.sin(t*2.0+2);return p;}},
  {B:BV,p:t=>{const a=B72?0:io((t-417.0)/.35)*(1-io((t-417.75)/.35)),q=B72?0:io((t-417.75)/.40),p=sit(-.345,.80,PI-.42,{p:.34,s:.42,hy:lerp(.62,.05,a)-.5*q,hp:lerp(lerp(.42,.10,a),.70,q)});p.br=.005*Math.sin(t*2.6+.4);return p;}}];
 const T1=b.lines[0].t0,P0=i=>solve(who[i].B,who[i].p(i===0&&!B72?410.9:T1+.5));
 const men=[belzoni(D,P0(0),{hit,cell:c,coat:{mat:clothMat({sheen:.14})},dust:.36,cuff:B72?.98:0,head:{cell:B72?.0034:.0045,beard:{n:B72?3600:1500,w:B72?.0005:.0008},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F",cell:.0038}},hand:{cell:B72?.0021:.0030,wrist:.022}}),
  workman(D,P0(1),{hit,cell:c,skin:"#6F4B38",c:"#7E745F",hcell:.0045,hc:.0030,pose:REST}),workman(D,P0(2),{hit,cell:c*.9,skin:"#5E3E2D",c:"#736A56",bare:1,hcell:.0040,hc:.0030,capC:"#8C826E",face:"finati",pose:REST,rough:.42}),workman(D,P0(3),{hit,cell:c,skin:"#7A5540",c:"#837963",hcell:.0045,hc:.0030,capC:"#6A7078",face:"finati",pose:REST})];
 // ---- lights. The lamp on the floor; in 72 it burns low, and the candle is the light
 const LP=[.40,0,.86],oil=oilLamp(D,...LP);oil.rotation.y=.4;const key=new THREE.SpotLight("#FFD6A6",3.2,7,1.35,.4,1.05);key.position.set(.72,.20,.52);key.target.position.set(-.55,.50,1.75);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0006;key.shadow.normalBias=.006;key.shadow.radius=6;key.shadow.camera.near=.08;D.add(key,key.target);
 const near=new THREE.PointLight("#FFC890",.55,2.2,1.5);near.position.set(.34,.14,.80);D.add(near);const sl=new THREE.PointLight("#FFD0A0",2.0,2.4,1.1);sl.position.set(.55,.72,1.0);D.add(sl);const cool=new THREE.DirectionalLight("#9DB4CC",.35);cool.position.set(1.4,2,2.4);D.add(cool);
 let cd=null,cl=null,cb=null,cv=null,thin=null,arm=null;if(B72){cd=group(D);candle(cd,{h:.19,r:.0118,seed:11,fh:.038,k:2.6,foot:0});cl=new THREE.SpotLight("#FFCE9A",1,8,1.15,.6,1.4);cl.castShadow=true;cl.shadow.mapSize.set(2048,2048);cl.shadow.bias=-.0006;cl.shadow.normalBias=.005;cl.shadow.radius=5;cl.shadow.camera.near=.04;D.add(cl,cl.target);cb=new THREE.PointLight("#FFCE9A",.5,3,1.6);D.add(cb);
  // what comes out under the edge: one low light in the slit that goes along it as he goes away. It stands the men's shadows on the wall and moves them
  cv=new THREE.SpotLight("#FFCE9A",0,6,1.48,1,1.0);cv.castShadow=true;cv.shadow.mapSize.set(2048,2048);cv.shadow.bias=-.0008;cv.shadow.normalBias=.006;cv.shadow.radius=6;cv.shadow.camera.near=.10;D.add(cv,cv.target);
  arm=arms(D,{sR:[.66,.50,.24],wR:[.24,.33,.62],eR:[.2,-1,.2],dR:[0,0,-1],bR:[.4,1,0]},{only:"R",roll:0,ua:.345,fa:.318,t:.88,skin:"#6A4632",cell:.0045,c:"#8C816C",hs:.98,grip:blendPose(POSE.offer,POSE.grip,.4),hand:{thin:.86,cell:.0016,wrist:.020,palm:"#8E6A54",veins:1}});
  thin=workman(D,solve(MB,TN(421)),{hit,cell:.0080,skin:"#6A4632",c:"#8C816C",thick:.90,girth:.86,head:0,foot:.0032});}
 if(thin){thin.K.forEach(k=>{thin[k].castShadow=false;});thin.hL.m.castShadow=thin.hR.m.castShadow=false;}
 const mo=motes(D,140,[0,.6,1.3],[.55,.5,1.6],{size:B72?.0017:.0026,a:.4});
 console.warn("after built",(performance.now()-t0).toFixed(0),"ms",men.reduce((a,m)=>a+m.cells(),0),"points");const kk=[];
 const sway=t=>{let s=0;DR.forEach((d,i)=>{const u=t-d;if(u<0||u>.75)return;s+=(i%2?-1:1)*Math.sin(PI*Math.min(1,u/.55))*Math.exp(-u*1.4);});return s;};
 // the candle: in his hand, in both hands for .2 s, then in the thin one, and away to the right, low
 const path=track([[418,HOLD],[LET,HOLD],[LET+.12,[.165,.415,.685]],[420.45,[.36,.22,.44]]]);
 return{scene:D,draw(s){const t=s.t,un=s.cam==="under",tk=s.cam==="take",fl=1+.05*Math.sin(9*t)+.03*Math.sin(23*t);mo(t);
  men.forEach((m,i)=>{const p=who[i].p(t),key_=JSON.stringify(p);if(kk[i]===key_)return;kk[i]=key_;const Q=solve(who[i].B,p);m.pose(Q,Q,i===0?(B72?{R:blendPose(POSE.grip,REST,io((t-LET+.02)/.28)),L:REST}:{R:FLAT,L:FLAT}):{});});
  BS.visible=!B72;BS.position.set(-.44,.445,2.36);BS.rotation.set(0,0,-PI/2);
  oil.flame.scale.set(1,.93+.07*Math.sin(17*t)*Math.sin(5*t),1);key.intensity=3.2*(1+.03*Math.sin(9*t)+.02*Math.sin(23*t));near.intensity=.55*fl;
  if(B72){const lo=tk?.42:lerp(lerp(.42,.16,io((t-420.3)/1.6)),.085,io((t-422.5)/4.2));key.intensity*=lo;near.intensity*=lo;sl.intensity=2.0*lerp(tk?.30:.5,.12,un?io((t-420.3)/1.6):0);cool.intensity=.22;arm.show(tk);men.slice(1).forEach(m=>m.show(!tk));oil.position.set(...(tk?[-.30,0,.52]:[-.40,0,1.24]));thin.K.forEach(k=>thin[k].visible=un);thin.hR.visible=thin.hL.visible=un;
   const f_=1+.05*Math.sin(9*t+1)+.03*Math.sin(23*t);let cp;
   if(tk){cp=path(t);const cl_=track([[TAKE-.34,0],[TAKE,1]])(t),r=track([[418.3,[.46,.25,.50]],[418.92,[.26,.345,.635]],[TAKE-.02,[HOLD[0],HOLD[1]-.062,HOLD[2]]],[LET,[HOLD[0],HOLD[1]-.062,HOLD[2]]]])(t),h=t>=LET?[cp[0],cp[1]-.062,cp[2]]:r;
    // palm open and up while it comes, then round the wax, under his fingers
    arm.pose({sR:[.66,.50,.24],eR:[.15,-1,.3],wR:h,dR:[-.7,.1,-.8],bR:[.3,-1,.1]},{R:blendPose(POSE.offer,POSE.grip,cl_)},{R:[h,[0,-1,0],.0125]});}
   else{const p=TN(t),z=p.pel[2];cp=[.255+.022*sway(t),.028+.006*Math.sin(t*3),z-.72];}
   const lean=tk?-.35*io((t-LET-.05)/.2):-.10*sway(t);cd.position.set(cp[0],cp[1]-(tk?.125:0),cp[2]);cd.rotation.z=tk?0:lean;const ly=cd.position.y+.215;cl.position.set(cp[0],ly,cp[2]+.012);cb.position.set(cp[0]+.02,ly,cp[2]+.02);
   if(tk){cv.intensity=0;cl.target.position.set(cp[0]-.75,cp[1]-.12,cp[2]+.55);cl.intensity=1.0*f_;cb.intensity=.22*f_;}else{cl.target.position.set(cp[0]-.35,ly+.05,cp[2]+2);cl.intensity=2.6*f_*Math.pow(Math.max(.6,1-cp[2]),.9)*lerp(1,.55,io((t-422)/4.7));{const k=clamp((t-420.45)/6.4),q=sway(t);cv.position.set(lerp(.46,-.05,k)+.035*q,lerp(.19,.225,k)+.008*Math.abs(q),lerp(.235,-.14,io(k*1.05)));cv.target.position.set(-.42,lerp(.62,.40,k),lerp(1.3,2.0,k));cv.intensity=lerp(10,1.9,Math.pow(k,.8))*f_*io((t-420.35)/.5);};cb.intensity=.45*f_;}
   if(un){const p=TN(t),h=[cp[0],cp[1]+.052,cp[2]];p.eR=[1,.25,-.2];gripBar(MB,p,{R:[h,[0,-1,0]]},.98,.0125);const Q=solve(MB,p);thin.pose(Q,Q,{R:POSE.grip,L:FLAT});}}
  if(tk){const f=dolly([.98,.58,1.30],[.97,.57,1.29],[.12,.405,.70],[.16,.375,.66],31,s,.0012);return{focus:f-.05,ap:4,ex:1.6,grain:.03,vig:.5,bloom:.35,th:1.3,ao:.95,aoR:.06};}
  if(un){const f=dolly([2.12,.52,2.42],[2.12,.52,2.42],[.02,.40,1.02],[.02,.40,1.02],37,s,.0008);return{focus:f-.1,ap:3,ex:lerp(1.7,2.0,io((t-420.6)/2)),grain:.03,vig:.45,bloom:.35,th:1.3,ao:.95,aoR:.08};}
  const f=dolly(CAM,CAM,LOOK,LOOK,FOV,s,.0012);return{focus:f-.1,ap:2,ex:1.6,grain:.03,vig:.45,bloom:.3,th:1.3,ao:.95,aoR:.08};}};}
