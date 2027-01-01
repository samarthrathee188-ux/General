// The same place, afterwards. cam still: 71, he comes back out and sits down on his heels, and nobody knows where to look. cam take: 72, a thin hand takes the candle out of his. cam under: two soles go in under the stone,
// the light moves away under it, the shadows go along the wall, one man breathes. Who goes in has no face, and nobody looks at him.
import {THREE,V,clamp,lerp,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {candle,clothMat,handFrame,POSE,blendPose} from "/film/folk1818.js";
import {lin} from "/film/clay.js";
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
// (repair 3) 71b: on "bulk" he tries the gap once more: down on his hands, head turned and right shoulder in under the edge, it meets granite on the word, he strains, twists, and comes out backwards; and ends as shot 72 finds him
const BULK=415.90,TRY={pel:[-.02,.355,.93],rot:[PI-.06,1.80,.05],sp:[.0,.16,-.10],hd:[.45,-.22,0],shR:[.05,.10],shL:[.02,.02],wR:[.10,.055,-.10],wL:[-.34,.052,.36],eR:[.5,-.2,1],eL:[-1,.35,.5],aR:[.13,.09,1.62],aL:[-.15,.09,1.64],kR:[.15,-1,-.4],kL:[-.15,-1,-.4],tR:[.1,-.2,1],tL:[-.1,-.2,1],dR:[0,0,-1],bR:[0,1,0],dL:[-.1,.02,-1],bL:[0,1,0]};
const END={...HEELS,rot:[PI-.05,.46,0],sp:[.58,-.10,0],hd:[-.1,.05,0],shL:[-.02,.08],eL:[-.5,-1,.3],wR:[.16,.33,1.16]};
const kd=track([[413.55,0],[414.60,1]]),kt=track([[414.55,0],[BULK,1,"hit"],[416.75,1],[417.35,0]]),ke=track([[417.15,0],[418.15,1]]),kh=track([[BULK,0],[BULK+.10,1],[BULK+.55,.55],[BULK+.80,.90],[417.20,0]]);
const bz=t=>{if(t<=413.5)return bz0(t);if(t>=417.35){const k=ke(t),p=mixPose(FOURS,END,k);p.br=.005*Math.sin(t*1.9);const r=io((t-417.95)/.75);p.wL=p.wL.map((v,i)=>lerp(v,[.10,.36,.80][i],r));return p;}
 const d=kd(t),g=kt(t),h=kh(t),p=g>0?mixPose(FOURS,TRY,g):mixPose(bz0(t),FOURS,d);if(ke(t)>0)return mixPose(p,END,ke(t));p.pel=[p.pel[0]+.012*h,p.pel[1]+.012*h,p.pel[2]-.045*h];p.rot=[p.rot[0]+.07*h,p.rot[1],p.rot[2]-.10*h];p.hd=[p.hd[0]-.22*h,p.hd[1]+.05*h,p.hd[2]];p.br=.006*Math.sin(t*(h>.1?34:1.9));return p;};
// the two behind him lift their heads when he goes down, lean in to see, give a start as he sticks, and sink back
const kw=track([[413.9,0],[414.9,.55],[415.75,1],[416.05,.72],[416.8,.85],[418.2,0]]);
const lean=(p,t,a,h)=>{const k=kw(t);p.rot=[p.rot[0],p.rot[1]+a*k,p.rot[2]];p.sp=[p.sp[0]-.4*a*k,(p.sp[1]||0)+.10*k,p.sp[2]];p.hd=[p.hd[0]*(1-.5*k),p.hd[1]+h*k,p.hd[2]];};
const bz0=t=>{const a=k1(t),b=k2(t),p=b>0?mixPose(FOURS,HEELS,b):mixPose(LYING,FOURS,a);p.br=.006*Math.sin(t*1.9)*(1-.4*b);const h=b*(io((t-412.2)/1.2)*.16);p.hd=[p.hd[0],p.hd[1]+h,p.hd[2]];return p;};
// he holds the candle out in his LEFT hand, low on its shaft; we look into both hands. The thin one closes on the wax above his fist, both hold it, his fingers open, his hand stays a moment and goes down
const TOUCH=419.14,SHUT=419.36,OPEN=419.70,FREE=419.90,CH=.265,LOWG=.050,HIGHG=.166,HOLD=[.150,.330,.70],bzT=track([[418,[0]],[FREE-.02,[0]],[FREE+.85,[1]]]);
const bzHold=t=>{const p={...HEELS,rot:[PI-.05,.46,0],sp:[.58,-.10,0],hd:[-.1,.05,0],shL:[-.02,.08],eL:[-.5,-1,.3],wR:[.16,.33,1.16]},g=bzT(t)[0],c=[HOLD[0],HOLD[1]+LOWG+.003*Math.sin(t*2)*(1-io((t-TOUCH)/.2)),HOLD[2]];p.br=.005*Math.sin(t*1.9);gripBar(BZ,p,{L:[c,[0,-1,0]]},1.13,.0125);if(g>0)for(const k of["wL","dL","bL"]){const q=k==="wL"?g:io((t-FREE-.40)/.5);p[k]=p[k].map((v,i)=>lerp(v,HEELS[k][i],q));}return p;};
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
  {B:BW,p:t=>{const p=sit(B72?-.20:.12,B72?2.82:2.72,PI+.05,{hy:.35,hp:.36});if(!B72){const w=.075*Math.sin((t-412)*4.2*Math.exp(-(t-412)*.32))*clamp((t-411.8)*4)*(1-io((t-413.2)/.7));p.wR=[.20+w*.9,.425,2.38];p.dR=[-.55,-.3,-.7];lean(p,t-.10,.13,-.34);}p.br=.005*Math.sin(t*2.3+1);return p;}},
  {B:BW,p:t=>{const p=B72?{...P3.x}:{...P3.still};p.br=B72?rib(t):.006*Math.sin(t*2.0+2);if(!B72)lean(p,t+.12,.11,-.28);return p;}},
  {B:BV,p:t=>{const a=B72?0:io((t-417.0)/.35)*(1-io((t-417.75)/.35)),q=B72?0:io((t-417.75)/.40),p=sit(-.345,.80,PI-.42,{p:.34,s:.42,hy:lerp(.62,.05,a)-.5*q,hp:lerp(lerp(.42,.10,a),.70,q)});if(!B72){const k=io((t-414.5)/.8)*(1-io((t-417.0)/.9));p.rot=[p.rot[0],p.rot[1]-.20*k,p.rot[2]];p.sp=[p.sp[0]-.16*k,p.sp[1]-.14*k,p.sp[2]];p.hd=[p.hd[0]-.10*k,p.hd[1]+.12*k,p.hd[2]];}p.br=.005*Math.sin(t*2.6+.4);return p;}}];
 const T1=b.lines[0].t0,P0=i=>solve(who[i].B,who[i].p(i===0&&!B72?410.9:T1+.5));
 const men=[belzoni(D,P0(0),{hit,cell:c,coat:{mat:clothMat({sheen:.14})},dust:.36,cuff:B72?.98:0,head:{cell:B72?.0034:.0045,beard:{n:B72?3600:1500,w:B72?.0005:.0008},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F",cell:.0038}},hand:{cell:B72?.0021:.0030,wrist:.022}}),
  workman(D,P0(1),{hit,cell:c,skin:"#6F4B38",c:"#7E745F",hcell:.0045,hc:.0030,pose:REST}),workman(D,P0(2),{hit,cell:c*.9,skin:"#5E3E2D",c:"#736A56",bare:1,hcell:.0040,hc:.0030,capC:"#8C826E",face:"finati",pose:REST,rough:.42}),workman(D,P0(3),{hit,cell:c,skin:"#7A5540",c:"#837963",hcell:.0045,hc:.0030,capC:"#6A7078",face:"finati",pose:REST})];
 // ---- lights. The lamp on the floor; in 72 it burns low, and the candle is the light
 const LP=[.40,0,.86],oil=oilLamp(D,...LP);oil.rotation.y=.4;const key=new THREE.SpotLight("#FFD6A6",3.2,7,1.35,.4,1.05);key.position.set(.72,.20,.52);key.target.position.set(-.55,.50,1.75);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0006;key.shadow.normalBias=.006;key.shadow.radius=6;key.shadow.camera.near=.08;D.add(key,key.target);
 const near=new THREE.PointLight("#FFC890",.55,2.2,1.5);near.position.set(.34,.14,.80);D.add(near);const sl=new THREE.PointLight("#FFD0A0",2.0,2.4,1.1);sl.position.set(.55,.72,1.0);D.add(sl);const cool=new THREE.DirectionalLight("#9DB4CC",.35);cool.position.set(1.4,2,2.4);D.add(cool);
 let cd=null,cT=null,ch=null,cl=null,cb=null,cv=null,thin=null,arm=null;if(B72){cd=group(D);candle(cd,{h:.19,r:.0118,seed:11,fh:.038,k:2.6,foot:0});cT=group(D);candle(cT,{h:CH,r:.0118,seed:11,fh:.038,k:2.6,foot:0});
  // what the flame gives the two hands: a light a hand's breadth on our side of it, that does not fall off so fast that the nearest skin burns out
  ch=new THREE.SpotLight("#FFCE9A",1,1.2,1.25,.7,.7);ch.castShadow=true;ch.shadow.mapSize.set(2048,2048);ch.shadow.bias=-.0006;ch.shadow.normalBias=.002;ch.shadow.radius=5;ch.shadow.camera.near=.02;D.add(ch,ch.target);
  cl=new THREE.SpotLight("#FFCE9A",1,8,1.15,.6,1.4);cl.castShadow=true;cl.shadow.mapSize.set(2048,2048);cl.shadow.bias=-.0006;cl.shadow.normalBias=.005;cl.shadow.radius=5;cl.shadow.camera.near=.04;D.add(cl,cl.target);cb=new THREE.PointLight("#FFCE9A",.5,3,1.6);D.add(cb);
  // what comes out under the edge: one low light in the slit that goes along it as he goes away. It stands the men's shadows on the wall and moves them
  cv=new THREE.SpotLight("#FFCE9A",0,6,1.48,1,1.0);cv.castShadow=true;cv.shadow.mapSize.set(2048,2048);cv.shadow.bias=-.0008;cv.shadow.normalBias=.006;cv.shadow.radius=6;cv.shadow.camera.near=.10;D.add(cv,cv.target);
  arm=arms(D,{sR:[.66,.50,.24],wR:[.24,.33,.62],eR:[.2,-1,.2],dR:[0,0,-1],bR:[.4,1,0]},{only:"R",roll:0,ua:.345,fa:.318,t:.88,skin:"#6A4632",cell:.0045,c:"#8C816C",hs:.98,grip:blendPose(POSE.offer,POSE.grip,.4),hand:{thin:.86,cell:.0016,wrist:.020,palm:"#8E6A54",veins:1}});
  // the palm goes over into the colour of the forearm before the wrist, so that no glove ends there
  {const g=arm.hR.m.geometry,q=g.attributes.position.array,k=g.attributes.color.array,to=lin("#6A4632").map(v=>v*.86);for(let i=0;i<q.length;i+=3){const u=io((.046-q[i+1])/.040);for(let j=0;j<3;j++)k[i+j]=lerp(k[i+j],to[j],u);}g.attributes.color.needsUpdate=true;}
  thin=workman(D,solve(MB,TN(421)),{hit,cell:.0080,skin:"#6A4632",c:"#8C816C",thick:.90,girth:.86,head:0,foot:.0032});}
 if(thin){thin.K.forEach(k=>{thin[k].castShadow=false;});thin.hL.m.castShadow=thin.hR.m.castShadow=false;}
 const mo=motes(D,140,[0,.6,1.3],[.55,.5,1.6],{size:B72?.0017:.0026,a:.4});
 console.warn("after built",(performance.now()-t0).toFixed(0),"ms",men.reduce((a,m)=>a+m.cells(),0),"points");const kk=[];
 const sway=t=>{let s=0;DR.forEach((d,i)=>{const u=t-d;if(u<0||u>.75)return;s+=(i%2?-1:1)*Math.sin(PI*Math.min(1,u/.55))*Math.exp(-u*1.4);});return s;};
 // the candle's foot: still while his hand has it and while both have it, then with the thin hand, up a little out of his fingers and away to the right, low
 const path=track([[418,HOLD],[FREE-.02,HOLD],[FREE+.15,[.166,.350,.742]],[420.50,[.37,.20,.44]]]);
 return{scene:D,draw(s){const t=s.t,un=s.cam==="under",tk=s.cam==="take",fl=1+.05*Math.sin(9*t)+.03*Math.sin(23*t);mo(t);
  men.forEach((m,i)=>{const p=who[i].p(t),key_=JSON.stringify(p);if(kk[i]===key_)return;kk[i]=key_;const Q=solve(who[i].B,p);m.pose(Q,Q,i===0?(B72?{L:blendPose(POSE.grip,REST,io((t-OPEN)/(FREE-OPEN))),R:REST}:{R:FLAT,L:FLAT}):{});});
  BS.visible=!B72;BS.position.set(-.44,.445,2.36);BS.rotation.set(0,0,-PI/2);
  oil.flame.scale.set(1,.93+.07*Math.sin(17*t)*Math.sin(5*t),1);key.intensity=3.2*(1+.03*Math.sin(9*t)+.02*Math.sin(23*t));near.intensity=.55*fl;
  if(B72){const lo=tk?.42:lerp(lerp(.42,.16,io((t-420.3)/1.6)),.085,io((t-422.5)/4.2));key.intensity*=lo;near.intensity*=lo;sl.intensity=2.0*lerp(tk?.30:.5,.12,un?io((t-420.3)/1.6):0);cool.intensity=.22;arm.show(tk);men.slice(1).forEach(m=>m.show(!tk));oil.position.set(...([-.40,0,1.24]));thin.K.forEach(k=>thin[k].visible=un);thin.hR.visible=thin.hL.visible=un;
   const f_=1+.05*Math.sin(9*t+1)+.03*Math.sin(23*t);let cp;
   if(tk){cp=path(t);cp=[cp[0],cp[1]+.003*Math.sin(t*2)*(1-io((t-TOUCH)/.2)),cp[2]];const cl_=track([[TOUCH-.06,0],[SHUT,1]])(t),G_=[HOLD[0],HOLD[1]+HIGHG,HOLD[2]],r=track([[418.25,[.45,.34,.50]],[418.85,[.225,.452,.655]],[TOUCH,G_]])(t),h=t>=TOUCH?[cp[0],cp[1]+HIGHG,cp[2]]:r;
    // palm open while it comes, then round the wax above his fist
    arm.pose({sR:[.66,.50,.24],eR:[.15,-1,.3],wR:h,dR:[-.7,.1,-.8],bR:[.3,-1,.1]},{R:blendPose(POSE.offer,POSE.grip,cl_)},{R:[h,[0,-1,0],.0125]});}
   else{const p=TN(t),z=p.pel[2];cp=[.255+.022*sway(t),.028+.006*Math.sin(t*3),z-.72];}
   cT.visible=tk;cd.visible=un;ch.intensity=0;cb.decay=1.6;
   if(tk){cT.position.set(...cp);const fy=cp[1]+CH+.025;cv.intensity=0;cl.position.set(cp[0],fy,cp[2]+.012);cl.target.position.set(cp[0]-.75,fy-.35,cp[2]+.55);cl.intensity=1.0*f_;cb.decay=.9;cb.position.set(cp[0]+.05,fy+.05,cp[2]+.06);cb.intensity=.05*f_;ch.position.set(cp[0]+.10,fy+.03,cp[2]+.09);ch.target.position.set(cp[0],cp[1]+.08,cp[2]);ch.intensity=.39*f_;}
   else{const lean=-.10*sway(t);cd.position.set(...cp);cd.rotation.z=lean;const ly=cp[1]+.215;cl.position.set(cp[0],ly,cp[2]+.012);cb.position.set(cp[0]+.02,ly,cp[2]+.02);cl.target.position.set(cp[0]-.35,ly+.05,cp[2]+2);cl.intensity=2.6*f_*Math.pow(Math.max(.6,1-cp[2]),.9)*lerp(1,.55,io((t-422)/4.7));{const k=clamp((t-420.45)/6.4),q=sway(t);cv.position.set(lerp(.46,-.05,k)+.035*q,lerp(.19,.225,k)+.008*Math.abs(q),lerp(.235,-.14,io(k*1.05)));cv.target.position.set(-.42,lerp(.62,.40,k),lerp(1.3,2.0,k));cv.intensity=lerp(10,1.9,Math.pow(k,.8))*f_*io((t-420.35)/.5);};cb.intensity=.45*f_;}
   if(un){const p=TN(t),h=[cp[0],cp[1]+.052,cp[2]];p.eR=[1,.25,-.2];gripBar(MB,p,{R:[h,[0,-1,0]]},.98,.0125);const Q=solve(MB,p);thin.pose(Q,Q,{R:POSE.grip,L:FLAT});}}
  if(tk){const f=dolly([1.02,.60,1.10],[1.01,.59,1.09],[.13,.468,.70],[.18,.458,.66],26.5,s,.0012);return{focus:f-.05,ap:4,ex:1.6,grain:.03,vig:.5,bloom:.35,th:1.3,ao:.95,aoR:.06};}
  if(un){const f=dolly([2.12,.52,2.42],[2.12,.52,2.42],[.02,.40,1.02],[.02,.40,1.02],37,s,.0008);return{focus:f-.1,ap:3,ex:lerp(1.7,2.0,io((t-420.6)/2)),grain:.03,vig:.45,bloom:.35,th:1.3,ao:.95,aoR:.08};}
  const f=dolly(CAM,CAM,LOOK,LOOK,FOV,s,.0012);return{focus:f-.1,ap:2,ex:1.6,grain:.03,vig:.45,bloom:.3,th:1.3,ao:.95,aoR:.08};}};}
