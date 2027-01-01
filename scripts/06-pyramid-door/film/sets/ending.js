// The end of the film. cam gapin: shot 152, the picture of the first minute turned round: he lies under the edge of the stone in the light of a candle that belongs to another man; a long hand closes round it, lifts it, shields it, and the light leaves his face.
// cam away: shot 153, two bare feet and a small light go down a long low passage, until it is a point and goes out. We never get any nearer to him.
import {THREE,V,clamp,lerp,noise,rng,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {cone,box,tube} from "/film/clay.js";
import {cloth,hand,headFrame,handFrame,candle,POSE,blendPose} from "/film/folk1818.js";
import {liveHead} from "/film/live.js";
import {track,solve,floor,block} from "/film/rig.js";
import {HIT,RUN} from "/film/hits.js";
import {passage,slab,chock,W,H,T} from "/film/granite.js";
import {arms,workman,gripBar} from "/film/crew.js";
import {motes} from "/film/levering.js";
import {LONG,walk} from "/film/walkers.js";
const PI=Math.PI,io=u=>{u=clamp(u);return u*u*(3-2*u);},LIFT=HIT["152 the candle is lifted"],STEPS=RUN["153 bare feet, every step"],OUT=HIT["153 the light goes out"],BRE=HIT["152 his breath, from the other side"];
const GAP=.36;
export async function make(env,b){return b.lines[0].cam==="away"?away(env,b):gapin(env,b);}
function gapin(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.030;D.background=new THREE.Color("#040405");const t0=performance.now();
 passage(D);slab(D,GAP);chock(D,-.50,.06,GAP,3);chock(D,.50,-.02,GAP,8);chock(D,.485,.11,GAP*.55,5);
 // he lies on his front, his cheek nearly on the floor, and looks at the flame: the second picture of film/new/gapA.js
 const B=group(D),sq=[0,1,0,.72],K={pel:[-.05,.17,1.75],che:[-.13,.22,.98],nk:[-.17,.24,.56],sR:[.16,.20,.62],sL:[-.42,.19,.66],eR:[.27,.10,.30],wR:[.10,.045,.115],eL:[-.45,.07,.42],wL:[-.42,.04,.20]};
 cloth(B,[{k:.02,s:[cone(K.pel,K.che,.205,.225,{k:.05,sq}),cone(K.che,K.nk,.215,.10,{k:.06,sq:[0,1,0,.85]}),cone(K.sL,K.sR,.10,.105,{k:.08}),cone(K.sR,K.eR,.098,.074,{k:.045}),cone(K.eR,K.wR,.076,.058,{k:.03}),cone(K.sL,K.eL,.095,.072,{k:.045}),cone(K.eL,K.wL,.074,.058,{k:.03})]},{k:.010,op:-1,s:[cone([.155,.052,.17],[.07,.042,.085],.043,.043)]}],{c:"#1E2840",dark:"#030304",dust:"#8E8678",dustK:.24,cell:.0062,folds:[{a:K.sR,b:K.eR,R:.15,n:30,amp:.010,ph:1},{a:[.26,.12,.36],b:[.22,.08,.22],R:.12,n:30,amp:.012,x:1,ph:3},{a:[.15,.3,.62],b:[-.2,.36,1.1],R:.28,n:18,amp:.014,ph:2},{a:K.sL,b:K.eL,R:.15,n:30,amp:.010,ph:8}]});
 const hb=hand(D,blendPose(POSE.flat,POSE.rest,.30),1,{skin:"#C08A66",palm:"#D9A98A",scale:1.13,dirt:"#8F846F",dirtK:.40,cell:.0017,wrist:.10});handFrame(hb,[.105,.032,.12],[-.52,-.04,-.86],[.04,1,-.05]);
 cloth(D,[{k:.004,s:[cone([.125,.045,.14],[.095,.040,.105],.044,.041,{k:.01})]},{k:.003,op:-1,s:[cone([.14,.047,.16],[.07,.037,.08],.036,.036)]}],{c:"#C9BEA6",dark:"#3A2E22",cell:.0035});
 const HD=liveHead(D,"belzoni",{lid:.60,tilt:.25},{talk:0,beard:{n:8200},tache:{},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F"},scale:1.10,cell:.0017,dust:"#A89C88",dustK:.30});
 // ---- the other man: two long hands and no face. He sits against the wall on our left. His right hand has the candle, his left comes round in front of the flame, so that it does not blow out. That hand is what takes the light from the giant
 const HC={thin:.86,cell:.0015,wrist:.020,palm:"#8E6A54",veins:1},AO={roll:0,ua:.345,fa:.318,t:.86,skin:"#6A4632",cell:.0042,hs:1.04,hand:HC};
 const arC=arms(D,{sR:[.46,.44,-1.20],wR:[.33,.07,-.72],eR:[1,-.2,-.2],dR:[-.4,0,.9],bR:[.9,0,.4]},{...AO,only:"R",grip:POSE.grip});
 const arS=arms(D,{sL:[.47,.42,-.90],wL:[.34,.14,-.52],eL:[.5,-1,.2],dL:[-.9,.15,-.4],bL:[-.4,0,.9]},{...AO,only:"L",grip:blendPose(POSE.flat,POSE.rest,.55)});
 // so near the flame skin would burn white: these two are made of darker stuff than they look
 for(const[A,k,c]of[[arC,"R",.24],[arS,"L",.050]])for(const m of[A["h"+k].m,A["a"+k]])m.material.color.setRGB(c,c*.80,c*.62);
 const cg=group(D),cd=candle(cg,{h:.155,r:.0130,seed:6,fh:.042,k:3.4,foot:0});
 const cl=new THREE.PointLight("#FFCE9A",1.7,7,2);cl.castShadow=true;cl.shadow.mapSize.set(512,512);cl.shadow.bias=-.0008;cl.shadow.normalBias=.005;cl.shadow.radius=5;cl.shadow.camera.near=.025;cl.shadow.camera.far=7;D.add(cl);
 const wax=new THREE.PointLight("#FFB478",.02,.34,1.5),am=new THREE.PointLight("#FFCE9A",.10,1.6,1.5);D.add(wax,am);
 // what the cupped hand throws on him: a plain card in the hand, whose upper edge is where we want the shadow's edge on his face
 const card=mesh(D,new THREE.BoxGeometry(.17,.30,.004).translate(0,-.15,0),new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false}));card.receiveShadow=false;
 const lamp=new THREE.PointLight("#FFD3A4",.9,4.5,1.6);lamp.position.set(-.22,.84,2.15);D.add(lamp);const day=new THREE.DirectionalLight("#9DB4CC",.07);day.position.set(.15,.75,3);D.add(day);
 const mo=motes(D,90,[.02,.19,-.35],[.5,.17,.6],{size:.0012,a:.45,v:[0,.004,.012]});
 console.warn("gapin built",(performance.now()-t0).toFixed(0),"ms");
 // ---- the candle's foot. It stands; he lifts it at 972.9 and takes it back past us, out of the picture to the left
 // repair 1: it stands alone beside his face; the other man's hand comes in for it after "the name", closes, and takes it away
 const S0=[.165,0,-.34],near_=track([[968,.50],[LIFT,.50],[LIFT+.46,1],[977,1]]),come=track([[968,0],[LIFT-1.25,0],[LIFT-.34,1],[977,1]]),P=track([[968,S0],[LIFT,S0],[LIFT+.14,[.172,.030,-.37]],[LIFT+.50,[.285,.056,-.665]],[973.95,[.283,.060,-.675]],[974.75,[.300,.075,-.735]],[975.25,[.360,.105,-.86]],[975.75,[.47,.17,-1.15]],[976.2,[.52,.22,-1.5]]]);
 const hold=track([[968,.0],[LIFT-.36,.0],[LIFT-.04,1]]),cup=track([[LIFT-.02,0],[LIFT+.46,1]]),edge=track([[LIFT+.05,-.16],[973.42,.055],[974.0,.120],[974.52,.172],[975.08,.215],[975.42,.33],[975.7,.60]]),dim=track([[974.9,1],[975.75,.20],[976.1,.10]]);
 const LID=track([[968,.60],[970.25,.60],[970.48,.74],[971.72,.72],[971.80,.05],[971.84,.05],[971.96,.60],[972.95,.60],[973.25,.70],[974.82,.62],[974.90,.0],[974.95,.0],[975.10,.60],[976.1,.56]]),UP_=track([[970.28,0],[970.50,1],[971.75,1],[971.98,0]]),br=t=>{const u=(t-BRE)/3.4;return u<0?0:.5-.5*Math.cos(u*2*PI);};
 const e1=V(),inv=new THREE.Quaternion(),FL=blendPose(POSE.flat,POSE.rest,.55),OPENL=blendPose(POSE.grip,POSE.rest,.45);
 return{scene:D,draw(s){const t=s.t,c=P(t),f_=1+.05*Math.sin(9*t)+.03*Math.sin(23*t),st=STEPS.findIndex((d,i)=>t>=d&&t<(STEPS[i+1]??1e9)),sw=st>=0?Math.sin(PI*clamp((t-STEPS[st])/.5))*(st%2?-1:1):0;mo(t);
  const q=[c[0]+.004*sw,c[1]+.003*Math.abs(sw),c[2]],v=P(t+.04).map((a,i)=>(a-P(t-.04)[i])/.08);cg.position.set(...q);cg.rotation.set(0,0,.02*sw);
  cd.flame.rotation.set(clamp(-v[2]*.5,-.5,.5)+.03*Math.sin(7*t),0,clamp(v[0]*.5,-.5,.5)+.03*Math.sin(5.3*t));cd.flame.scale.y=1+.06*Math.sin(17*t)*Math.sin(5*t);
  const F=[q[0],q[1]+.185,q[2]];cl.position.set(...F);cl.intensity=1.75*f_*dim(t)*near_(t);wax.position.set(q[0]-.004,q[1]+.10,q[2]-.03);wax.intensity=.020*f_*Math.max(.3,dim(t));am.position.set(F[0]-.05,F[1]+.02,F[2]-.05);am.intensity=.12*f_*dim(t);lamp.intensity=.9-.45*io((t-973)/2.5);
  // the hand with the candle: lies round the foot of the wax from the start, closes, lifts
  const cm=come(t),h=[q[0]+.50*(1-cm),q[1]+.050+.05*(1-cm)+.05*Math.sin(PI*cm),q[2]-.36*(1-cm)];arC.show(cm>.001);arC.pose({sR:[h[0]+.15+.12*(t<LIFT?1:1-clamp((t-LIFT)/.5)),.42,h[2]-.52],eR:[1,.05,-.1]},{R:blendPose(OPENL,POSE.grip,hold(t))},{R:[h,[0,-1,0],.0135]});
  // the other: from the left, between the flame and the giant
  const k=cup(t),hp=[-.135,0,.10],dx=hp[0]-F[0],dz=hp[2]-F[2],L=Math.hypot(dx,dz),ux=dx/L,uz=dz/L,d1=.085,top=F[1]+(edge(t)-F[1])*d1/L;card.position.set(F[0]+ux*d1,top-.24*(1-io(k/.7)),F[2]+uz*d1);card.rotation.y=Math.atan2(ux,uz);card.visible=t>LIFT;
  const pc=[F[0]+ux*(d1+.010),Math.max(F[1]-.085,top-.045),F[2]+uz*(d1+.010)],dL=[-uz*.96,.16,ux*.96],wr=[pc[0]-dL[0]*.085,pc[1]-.016,pc[2]-dL[2]*.085],w=wr.map((a,i)=>lerp([.84,.12,-.66][i],a,k));arS.show(t>LIFT&&t<976);arS.K.forEach(n=>arS[n].castShadow=false);arS.hL.m.castShadow=false;
  arS.pose({sL:[w[0]+.16,.42,w[2]-.38],wL:w,eL:[.6,-1,.1],dL,bL:[ux,.05,uz]},{L:FL});
  mo.mat.opacity=mo.a*lerp(.10,1,clamp(dim(t)));
  // he: breath, eyes, lids. "One book's got the candle": he looks at it. "The other one's got the name": his eyes go up to the man whose hand it is, and come back
  const bb=br(t);B.scale.y=1+.022*bb;headFrame(HD,[-.135,.215+.0035*bb,.13],[.44,-.02+.004*bb+.05*UP_(t),-.86],[-.52,.80,-.02]);HD.updateMatrixWorld(true);inv.copy(HD.quaternion).invert();const up_=UP_(t);e1.set(lerp(F[0],.40,up_)+.135,lerp(F[1]-.245,.52,up_),lerp(F[2],-1.0,up_)-.20).normalize().applyQuaternion(inv);
  HD.set({lid:LID(t),yaw:clamp(Math.atan2(-e1.z,e1.x),-.55,.55),pitch:clamp(Math.asin(e1.y),-.30,.30),browL:.8+.5*io((t-973)/.5),browR:.8+.5*io((t-973)/.5)});
  const f=dolly([-.18,.16,-1.55],[-.18,.16,-1.545],[.02,.24,.2],[.02,.24,.2],34,s,.001);return{focus:f-.1,ap:3,ex:1.2,grain:.03,vig:.55,bloom:.42,th:1.3,ao:.9,aoR:.06};}};}
function away(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.010;D.background=new THREE.Color("#020203");const t0=performance.now();
 passage(D,{far:15});
 const ST=STEPS.filter(t=>t>975.3),n=ST.length,Z=ST.map((t,i)=>-2.05-i*.93),go=walk(ST,Z,{B:LONG,y:.74,lean:1.20,x:0,w:.10}),B=LONG;
 const pose=t=>{const p=go(t),z=p.pel[2];p.hd=[0,-.62,0];return p;},hnd=t=>{const p=go(t);return[-.315+.010*Math.sin(t*5.6),.42,p.pel[2]-.60];};
 const full=t=>{const p=pose(t),h=hnd(t);p.eL=[-.9,-.6,.3];p.wR=[.30,.30,p.pel[2]-.40];p.dR=[.1,-.6,-1];p.bR=[.6,.8,0];return gripBar(B,p,{L:[h,[0,-1,0]]},1.0,.0125);};
 const MAN=workman(D,solve(B,full(ST[1]+.2)),{hit:[floor(0),p=>{if(p[1]>H-.004)p[1]=H-.004;}],cell:.0085,skin:"#6A4632",c:"#8C816C",long:.92,gown:.42,thick:.90,girth:.84,foot:.0036,hc:.003,hcell:.005,dustK:.34,capC:"#A79C86"});
 const cg=group(D),cd=candle(cg,{h:.150,r:.0125,seed:9,fh:.040,k:3.2,foot:0});
 const L=new THREE.PointLight("#FFCE9A",3.2,14,1.3);L.castShadow=true;L.shadow.mapSize.set(512,512);L.shadow.bias=-.001;L.shadow.normalBias=.006;L.shadow.radius=5;L.shadow.camera.near=.04;L.shadow.camera.far=14;D.add(L);
 // sleeves and fingers would tear the edge of his shadow on the walls: a plain long shape throws it
 MAN.K.forEach(k=>{MAN[k].castShadow=MAN[k].receiveShadow=false;});MAN.hL.m.receiveShadow=MAN.hR.m.receiveShadow=false;MAN.hR.m.castShadow=MAN.hL.m.castShadow=false;MAN.head.traverse(o=>{o.castShadow=false;});const SH=new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false}),sb=mesh(D,new THREE.SphereGeometry(1,24,16),SH),sl=[mesh(D,new THREE.SphereGeometry(1,24,16),SH)];[sb,...sl].forEach(o=>o.receiveShadow=false);const up=V(0,1,0);
 // he lights the stone ahead of him and behind: a little of it comes back to us along the walls
 const back=new THREE.PointLight("#FFCE9A",.5,5,1.4);D.add(back);
 // what is left when he is gone: the line of a lamp on the far side of the slab, behind us, on the nearest stones
 const rest=new THREE.PointLight("#FFC98E",.34,3.0,1.6);rest.position.set(.25,.20,-1.0);D.add(rest);const track_=track([[976,3.4],[977.2,3.0],[978.4,1.7],[979.4,.62],[980.1,.16],[980.6,.05]]);
 const mo=motes(D,60,[0,.3,-2.6],[.45,.28,.9],{size:.0012,a:.35,v:[0,-.004,-.03]});
 const spark=(()=>{const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute([0,0,0],3));const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{k:{value:0},z:{value:1}},vertexShader:"uniform float z;void main(){vec4 m=modelViewMatrix*vec4(position,1.);gl_PointSize=z*projectionMatrix[1][1]/1.9*26./1.;gl_Position=projectionMatrix*m;}",fragmentShader:"uniform float k;void main(){vec2 q=gl_PointCoord-.5;float r=length(q)*2.;if(r>1.)discard;float c=smoothstep(.22,.05,r)*2.2+.30*pow(1.-r,2.5);gl_FragColor=vec4(vec3(1.,.72,.38)*c*k,1.);}"});const p=new THREE.Points(g,m);p.frustumCulled=false;D.add(p);return p;})(),RWk=(+(new URLSearchParams(location.search).get("rw")||1600))/1600;
 console.warn("away built",(performance.now()-t0).toFixed(0),"ms; he has",MAN.cells(),"points");
 return{scene:D,draw(s){const t=s.t,on=t<OUT?1:Math.exp(-(t-OUT)*26),p=full(t),Q=solve(B,p);MAN.pose(Q,Q,{L:POSE.grip,R:POSE.rest});mo(t);{const a=V(...Q.J.pel),c=V(...Q.J.nk);sb.position.copy(a).lerp(c,.5);sb.quaternion.setFromUnitVectors(up,c.clone().sub(a).normalize());sb.scale.set(.19,a.distanceTo(c)*.5+.16,.15);sl[0].position.set(a.x,.36,a.z-.02);sl[0].scale.set(.17,.42,.20);}const h=hnd(t),f_=1+.05*Math.sin(9*t)+.03*Math.sin(23*t),k=clamp((t-976.1)/(OUT-976.1));
  cg.position.set(h[0],h[1]-.050,h[2]);cd.flame.scale.set(Math.max(.001,on),Math.max(.001,on)*(1+.06*Math.sin(17*t)*Math.sin(5*t)),Math.max(.001,on));cd.flame.rotation.x=-.25;cd.wax.visible=on>.02;mo.mat.opacity=mo.a*(.15+.85*clamp(track_(t)/3));spark.position.set(h[0],h[1]+.118,h[2]+.02);spark.material.uniforms.z.value=RWk;spark.material.uniforms.k.value=io((t-977.6)/2.0)*on*(.92+.08*Math.sin(23*t));
  L.position.set(h[0],h[1]+.125,h[2]-.01);L.intensity=track_(t)*f_*on;back.position.set(.0,1.0,p.pel[2]-.9);back.intensity=.16*track_(t)*f_*on;
  const f=dolly([0,.16,-1.05],[0,.16,-1.05],[0,.335,-6],[0,.335,-6],34,s,.0006);return{focus:clamp(-p.pel[2]-1.2,1.0,7),ap:1.2,ex:1.6,grain:.045,vig:.5,bloom:.45,th:1.2,ao:.8,aoR:.1};}};}
