// The foot of the slab, near. cam stones: shot 66 (and again at 113, the same picture): a lamp goes down to the floor, a big hand goes in under a wall that was the end of everything, three small stones hold it all up.
// cam back: shot 73, the light comes back under the stone, a thin hand sets the candle down on the sill, and a big face bends down into its light to hear.
import {THREE,V,clamp,lerp,noise,rng,mesh,group} from "/kit.js";
import {dolly,cam as CAM_} from "/film/cams.js";
import {candle,cloth,POSE,blendPose} from "/film/folk1818.js";
import {track,solve,floor} from "/film/rig.js";
import {HIT} from "/film/hits.js";
import {passage,slab,oilLamp,W,H,T} from "/film/granite.js";
import {BZ,belzoni} from "/film/people.js";
import {arms,hisHand,WM,gripBar,lookAt,fistAt} from "/film/crew.js";
import {cone,box,ell,field,skinOf,lin,mix} from "/film/clay.js";
import {liveHead} from "/film/live.js";
import {rocks,motes,ironBar,grit} from "/film/levering.js";
const PI=Math.PI,G=.20,io=u=>{u=clamp(u);return u*u*(3-2*u);};
const DOWN=HIT["66 the lamp goes down"],UNDER=HIT["66 his hand goes under"],NAIL=HIT["66 his nails on the underside"],COME=HIT["73 he comes back"],SET=HIT["73 the candle is set down"];
const lp=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.04;D.background=new THREE.Color("#030303");const t0=performance.now(),burn=b.lines[0].cam==="burn",back=burn||b.lines[0].cam==="back",g=back?.36:G;
 passage(D,{right:.42,rr:.55,left:.55});const SL=group(D);slab(SL,0);SL.position.y=g;
 const mo=motes(D,back?70:110,[.05,.16,.35],[.45,.15,.30],{size:.0011,a:.5,v:[0,.004,.05]});
 if(!back){
  // three small stones, one leaning on the next, two of them wedged with a flake: somebody put them there
  rocks(D,[[.315,.10,.200,.055,.048,.2,3],[.425,.06,.200,.046,.060,-.3,8],[.232,.155,.128,.040,.036,.5,5]],1);rocks(D,[[.312,.172,.030,.040,.016,.4,21],[.415,.146,.026,.030,.014,-.2,22]],2);
  const pose=t=>{const go=track([[UNDER-.95,[-.20,.09,1.12]],[UNDER-.10,[-.120,.075,.40]],[UNDER,[-.115,.075,.345]],[UNDER+.55,[-.095,.078,.150]],[NAIL-.12,[-.093,.076,.135]],[NAIL,[-.092,.086,.130],"hit"],[NAIL+.55,[-.066,.086,.126]],[377.4,[-.062,.085,.126]]])(t),tu=track([[UNDER+.40,0],[NAIL-.05,1]])(t);return{w:go,d:[.05,lerp(-.02,.10,tu)+lerp(.25,0,io((t-UNDER+.6)/.5))*-1,-1],b:[Math.sin(tu*PI),Math.cos(tu*PI),.05],tu};};
  // his hand in one skin, a blue sleeve, a cuff
  const A=arms(D,{sL:[-.33,.30,.90],wL:[-.11,.075,.33],eL:[-.1,-1,.2],dL:[0,0,-1],bL:[0,1,0]},{only:"L",wool:1,cell:.0048,grip:POSE.flat});A.hL.visible=false;const H_=hisHand(D,blendPose(POSE.flat,POSE.rest,.4),-1,{dirt:"#978C7A",dirtK:.55,wrist:.03});
  const LX=b.lines[0].t0>500?0:.44,LZ=.22,lampX=track([[371.3,LX-.13],[DOWN,LX]]),lampY=track([[371.3,.42],[DOWN-.12,.17],[DOWN,0,"hit"]]),oil=group(D),ol=oilLamp(oil,0,0,0);ol.rotation.y=LX?.18:.5;if(LX)ol.children[0].material.color.setRGB(1.25,1.25,1.2);const L=new THREE.SpotLight("#FFD3A0",2.4,4,1.35,.5,1.25);L.castShadow=true;L.shadow.mapSize.set(2048,2048);L.shadow.bias=-.0005;L.shadow.normalBias=.003;L.shadow.radius=4;L.shadow.camera.near=.04;D.add(L,L.target);const wl=new THREE.PointLight("#FFC890",.22,1.6,1.4);D.add(wl);const cool=new THREE.DirectionalLight("#9DB4CC",.16);cool.position.set(.6,.9,2);D.add(cool);
  // the other hand sets the lamp down and goes
  const A2=arms(D,{sR:[.55,.70,1.10],wR:[.46,.20,.62],eR:[1,.2,.4],dR:[0,0,-1],bR:[0,1,0]},{only:"R",wool:1,cell:.0060,grip:blendPose(POSE.rest,POSE.grip,.5)});
  // air comes out from under there: grains of dust run over the sill towards us
  const dust=(()=>{const R=rng(5),n=240,q=Array.from({length:n},()=>[lerp(-.5,.5,R()),R(),R(),R()]),m=new THREE.MeshStandardMaterial({color:"#A89C8A",roughness:.9});m.userData.plain=1;const I=new THREE.InstancedMesh(new THREE.DodecahedronGeometry(1,0),m,n),o=new THREE.Object3D();I.frustumCulled=false;I.castShadow=false;D.add(I);return t=>{q.forEach((p,i)=>{const u=((p[1]+t*(.05+.03*p[2])/.55)%1),z=-.12+u*.62;o.position.set(p[0]+.012*Math.sin(z*30+p[3]*6),.0012+.002*Math.max(0,Math.sin(t*9+p[3]*40))*p[2],z);o.scale.setScalar((.0006+.0016*p[3]*p[3])*Math.min(1,u*8,(1-u)*6));o.rotation.set(t*6+p[3]*9,p[2]*6,0);o.updateMatrix();I.setMatrixAt(i,o.matrix);});I.instanceMatrix.needsUpdate=true;};})();
  console.warn("foot built",(performance.now()-t0).toFixed(0),"ms");const v=V();
  // 113, 543.49 to 548.61: the last frame of this picture, without him. Nothing is different; the lamp stands a little further off, and burns down
  const again=b.lines[0].t0>500,HITE=546.1;if(again){H_.visible=false;A.show(false);A2.show(false);}
  return{scene:D,draw(s){if(again){const t=s.t;mo(t);dust(t);const sk=1-.24*io((t-544.4)/3.8),fl=(1+.05*Math.sin(9*t)+.03*Math.sin(23*t))*sk;oil.position.set(-.16,0,.50);L.position.set(-.10,.115,.47);L.target.position.set(.34,.08,-.02);L.intensity=1.35*fl;wl.position.set(-.10,.14,.50);wl.intensity=.12*fl;ol.flame.scale.set(1,(.93+.07*Math.sin(17*t)*Math.sin(5*t))*lerp(1,.88,io((t-544.4)/3.8)),1);
    const e=io((t-543.5)/(HITE+.15-543.5)),f=dolly([lerp(.26,.30,e),lerp(.150,.155,e),lerp(.86,.66,e)],[lerp(.26,.30,e),lerp(.150,.155,e),lerp(.86,.66,e)],[lerp(.24,.305,e),lerp(.115,.118,e),0],[lerp(.24,.305,e),lerp(.115,.118,e),0],32,{...s,u:0},.001);return{focus:f-.16,ap:4,ex:1.85,grain:.03,vig:.42,bloom:.32,th:1.3,ao:1,aoR:.04};}
   const t=s.t,p=pose(t),fl=1+.05*Math.sin(9*t)+.03*Math.sin(23*t);mo(t);dust(t);const y=lampY(t);const lx=lampX(t);oil.position.set(lx,y,LZ);L.position.set(lx-.075,y+.115,LZ+.05);L.target.position.set(.02,lerp(.03,.02,1)+y*.6,-.05);L.intensity=2.4*fl;wl.position.set(lx-.06,y+.14,LZ+.14);wl.intensity=.22*fl;ol.flame.scale.set(1,.93+.07*Math.sin(17*t)*Math.sin(5*t),1);
   const br=.003*Math.sin(t*2.1),w=[p.w[0],p.w[1]+br*.3,p.w[2]];H_.to(blendPose(blendPose(POSE.flat,POSE.rest,.45),blendPose(POSE.flat,POSE.rest,.75),p.tu));H_.set(w,p.d,p.b);A.pose({sL:[-.33,.30,w[2]+.57],wL:w,eL:[-.1,-1,.2],dL:p.d,bL:p.b});
   /* he holds it by its ear, so that lamp and flame are seen whole */const o2=track([[DOWN+.10,0],[DOWN+.75,1]])(t),lw=[lx+.080,y+.046,LZ-.012],hp=lp(lw,[.62,.34,1.10],o2);A2.pose({sR:[hp[0]+.24,hp[1]+.13,hp[2]+.50],wR:hp,eR:[1,.3,.4],dR:[-.15,-.35,-1],bR:[.2,1,-.2]},{},{R:[hp,[0,-1,0],.010]});
   const k=io((t-371.35)/1.1),m=io((t-374.3)/1.6),f=dolly([lerp(.05,.22,k)+.06*m,lerp(.62,.150,k),lerp(1.16,.86,k)],[lerp(.05,.22,k)+.06*m,lerp(.62,.150,k),lerp(1.16,.86,k)],[lerp(.12,.185,k)+.08*m,lerp(.16,.115,k),0],[lerp(.12,.185,k)+.08*m,lerp(.16,.115,k),0],[32,32],{...s,u:0},.001);
   v.set(lerp(.10,.20,m),.215,.19).project(CAM_);
   return{focus:f-lerp(.35,.17,k)-.03*m,ap:4,ex:1.75,grain:.03,vig:.42,bloom:.32,th:1.3,ao:1,aoR:.04,at:{eight:[(v.x*.5+.5)*1920-60,(.5-v.y*.5)*1080-34,1]}};}};}
 if(burn)return burning(env,b,D,SL,mo);
 // ---- 73
 const cd=group(D);candle(cd,{h:.150,r:.0118,seed:11,fh:.040,k:2.6});const cl=new THREE.PointLight("#FFCE9A",1.5,5,1.7);cl.castShadow=true;cl.shadow.mapSize.set(1024,1024);cl.shadow.bias=-.0006;cl.shadow.normalBias=.003;cl.shadow.radius=4;cl.shadow.camera.near=.03;D.add(cl);
 const th=arms(D,{sR:[-.10,.10,-.62],wR:[.05,.06,.0],eR:[-.6,-.1,-.2],dR:[0,0,1],bR:[0,1,0]},{only:"R",roll:0,ua:.345,fa:.318,t:.86,skin:"#6A4632",cell:.0040,hs:.98,grip:POSE.grip,hand:{thin:.86,cell:.0014,wrist:.018,palm:"#8E6A54",veins:1}});
 const HD=liveHead(D,"belzoni",{lid:.50},{scale:1.10,talk:0,cell:.0019,beard:{n:7000},tache:{},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F",cell:.0028},dust:"#A89C88",dustK:.25});
 cloth(HD,[{k:.03,s:[cone([-.050,-.125,0],[-.075,-.19,0],.075,.115,{k:.04}),cone([-.075,-.19,.17],[-.075,-.19,-.17],.080,.080,{k:.08}),cone([-.08,-.20,0],[-.16,-.50,0],.17,.20,{k:.08})]}],{c:"#26324A",dark:"#04050A",dust:"#A39A88",dustK:.30,cell:.006,folds:[{a:[-.03,-.17,.14],b:[-.12,-.45,.02],R:.2,n:22,amp:.010},{a:[-.03,-.17,-.14],b:[-.12,-.45,-.02],R:.2,n:22,amp:.010,ph:4}]});
 const B0=t=>({pel:[-.46,.42,1.25],rot:[PI-.5,1.2,0],sp:[0,0,0],hd:[0,0,0]});
 const lampL=new THREE.PointLight("#FFD3A4",.35,3,1.6);lampL.position.set(-.3,.8,1.6);D.add(lampL);const cool=new THREE.DirectionalLight("#9DB4CC",.22);cool.position.set(-.8,1.1,1.4);D.add(cool);
 console.warn("back built",(performance.now()-t0).toFixed(0),"ms");
 const cz=track([[COME-.1,[.10,.02,-2.5]],[COME+.42,[.10,.02,-1.25]],[COME+.62,[.10,.022,-1.10]],[SET-.22,[.105,.045,-.06]],[SET,[.11,.0,.03],"hit"]]);
 return{scene:D,draw(s){const t=s.t,c=cz(t),f_=1+.05*Math.sin(9*t)+.03*Math.sin(23*t);mo(t);cd.position.set(...c);const ln=.10*Math.exp(-Math.max(0,t-SET)*6)*Math.sin((t-SET)*20)*(t>SET?1:0);cd.rotation.z=ln*.4;cl.position.set(c[0]-.004,c[1]+.185,c[2]+.012);cl.intensity=1.5*f_;
  const h=[c[0],c[1]+.050,c[2]],up=track([[428.62,0],[428.80,1],[429.4,.25]])(t),gp={...POSE.grip,f:POSE.grip.f.map((q,i)=>i===0?q.map((v,j)=>v-[.42,.36,.2][j]*up):q)};th.pose({sR:[c[0]-.16,.13,c[2]-.60],eR:[-.7,.2,-.2]},{R:gp},{R:[h,[0,-1,0],.0125]});
  const e=io((t-427.15)/.9),wide=track([[428.55,.50],[428.78,.72],[429.6,.62]])(t),nod=.010*io((t-428.9)/.25)*(1-io((t-429.2)/.4));
  // he comes down sideways from above, on the near side, until the flame lights him from below
  const pos=[lerp(-.42,-.255,e),lerp(.60,.225,e)-nod,lerp(.62,.44,e)],look=V(c[0]+.02-pos[0],.10-pos[1]+.03,-.10-pos[2]).normalize(),u=V(lerp(-.2,-.72,e),1,.10),x=look.clone(),y=u.addScaledVector(x,-u.dot(x)).normalize();HD.position.set(...pos);HD.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x,y,x.clone().cross(y)));HD.set({lid:wide,yaw:.05,pitch:-.04,browL:1.5*(wide-.5)*4,browR:1.5*(wide-.5)*4});
  const f=dolly([.36,.15,1.00],[.36,.15,.985],[-.03,.155,.12],[-.03,.155,.12],35,s,.001);return{focus:f-.02,ap:4,ex:1.6,grain:.03,vig:.45,bloom:.38,th:1.3,ao:1,aoR:.05};}};}

// one solid stone: flat struck faces, no deep bites, so that nothing in it can throw a hole on itself. Foot at 0, h high, w d half its width and depth; top and bottom stay flat, because something lies on them
function solid(D,h,w,d,ry,seed,bites=9){const R=rng(seed),S=[box([0,h/2,0],[w-.012,h/2-.007,d-.012],.008,{k:.003,rot:[0,ry,0]})],cs=Math.cos(ry),sn=Math.sin(ry);for(let i=0;i<bites;i++){const a=(i+R()*.7)/bites*6.283,q=.45+R()*.5,y=h*(.12+.76*R()),bite=.003+.011*R(),ex=Math.cos(a),ez=Math.sin(a),m=1/Math.max(Math.abs(ex)/w,Math.abs(ez)/d),X=ex*m,Z=ez*m,t=(R()-.5)*.30,g=q*Math.cos(t)-bite;S.push(ell([cs*(X+ex*g)+sn*(Z+ez*g),y+Math.sin(t)*q,-sn*(X+ex*g)+cs*(Z+ez*g)],[q,q,q],{op:-1,k:.003}));}
 const g=skinOf(field([{k:.001,s:S}],(X,Y,Z,e)=>Math.abs(e)>.010?0:.0030*noise(X*17+seed,Y*17,Z*17)+.0005*noise(X*70,Y*70+seed,Z*70)),{cell:.0036,pad:.01,ao:[.006,.014,.03],paint:(X,Y,Z,a,b,c,oc)=>{const n=.5+.5*noise(X*50+seed,Y*50,Z*50),f=.5+.5*noise(X*7+seed,Y*9,Z*7),q=mix(mix(lin("#4A433D"),lin("#6A5F56"),n*.6+.2),lin("#7E7468"),.35*f);return q.map(v=>v*(.45+.55*oc));}});const m=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.9});m.userData.kind="lime";const q=mesh(group(D),g,m);q.userData.stone=1;return q.parent;}
// ---- 433.73: the same candle on the same sill. Two hours go by in half a second: it burns down by half, the stone goes up a hand, and on each of the two stones under it two flat ones more are pushed, each while the bars hold the slab clear of it
function burning(env,b,D,SL,mo){const MELT=HIT["75 two hours of levers"],ME=MELT+.52,gapT=track([[433,.36],[MELT,.36],[MELT+.09,.405],[MELT+.15,.392,"hit"],[MELT+.27,.445],[MELT+.33,.430,"hit"],[MELT+.45,.485],[ME,.470,"hit"],[438,.470]]),mlt=track([[433,0],[MELT,0],[ME+.05,1]]);
 const cd=group(D,.11,0,.03);candle(cd,{h:.150,r:.0118,seed:11,fh:.040,k:2.6});const wax=cd.children[0].wax,fl=cd.children[0].flame,G0=cd.children[0];
 // the wax that ran: a pool on the sill that was not there, and runs down what is left
 const pm=new THREE.MeshPhysicalMaterial({color:"#C9B386",roughness:.42,clearcoat:.3,clearcoatRoughness:.3,emissive:"#C8743A",emissiveIntensity:.05});pm.userData.plain=1;const R=rng(5),pool=group(D,.11,0,.03);for(let i=0;i<9;i++){const a=R()*6.28,r=.012+R()*.016;mesh(pool,new THREE.SphereGeometry(1,20,12).scale(.014+R()*.012,.0045+R()*.003,.012+R()*.010),pm,Math.cos(a)*r,.002,Math.sin(a)*r+.006);}mesh(pool,new THREE.SphereGeometry(1,20,12).scale(.007,.004,.030),pm,-.012,.001,.040);
 // a heave, a flat stone pushed in, the slab let down on it: .36, then .430, then .470, the numbers of gapT
 const PX=[[.440,.085,-.86,31,1],[-.440,.075,.84,47,-1]].map(([x,z,ry,sd,sg],i)=>{const a=solid(D,.36,.074,.074,ry,sd),b=solid(D,.070,.071,.072,ry+.16*sg,sd+1,7),c=solid(D,.040,.070,.066,ry-.12*sg,sd+2,7);a.position.set(x,0,z);return{b,c,x,z,sg,ib:track([[MELT+.14+.03*i,0],[MELT+.29+.03*i,1,"hit"]]),ic:track([[MELT+.34+.03*i,0],[MELT+.46+.03*i,1,"hit"]])};});
 const b1=ironBar(D,1.2),b2=ironBar(D,1.2),pr=t=>Math.abs(Math.sin(clamp((t-MELT)/.52)*PI*3))*(t>MELT&&t<ME?1:0);const bar=(q,x,z0,t,ph)=>{const g=gapT(t),k=pr(t+ph),a=V(x,g-.020,.15),e=V(x+.10,g+.36-.30*k,1.25);q.position.copy(a).addScaledVector(e.clone().sub(a).normalize(),-.06);q.quaternion.setFromUnitVectors(V(0,1,0),e.sub(a).normalize());};
 const cl=new THREE.PointLight("#FFCE9A",1.6,5,1.6);cl.castShadow=true;cl.shadow.mapSize.set(1024,1024);cl.shadow.bias=-.0006;cl.shadow.normalBias=.003;cl.shadow.radius=4;cl.shadow.camera.near=.03;D.add(cl);const lp_=new THREE.PointLight("#FFD3A4",.55,3,1.5);lp_.position.set(-.3,.8,1.6);D.add(lp_);const cool=new THREE.DirectionalLight("#9DB4CC",.18);cool.position.set(-.8,1.1,1.4);D.add(cool);const gr=grit(D,()=>.44,[[MELT+.05,90,-.45,.45],[MELT+.25,90,-.45,.45],[ME-.06,90,-.45,.45]]);
 console.warn("burn built");
 return{scene:D,draw(s){const t=s.t,m=mlt(t),q=t>MELT&&t<ME?1:0,f_=1+(.05+.10*q)*Math.sin((9+50*q)*t)+(.03+.08*q)*Math.sin((23+40*q)*t);mo(t);gr(t);SL.position.y=gapT(t);wax.scale.y=lerp(1,.50,m);fl.position.y=(.150*lerp(1,.50,m)+.004);fl.scale.set(1,(1+.06*Math.sin(17*t)*Math.sin(5*t))*(1+.35*q*Math.sin(t*61)),1);fl.rotation.z=.05*Math.sin(t*5.1)+.25*q*Math.sin(t*47);pool.visible=m>.02;pool.scale.set(lerp(.5,1,m),lerp(.2,1,m),lerp(.5,1,m));G0.children.forEach(o=>{if(o!==wax&&o!==fl)o.position.y=.150*lerp(1,.5,m)+.003;});
  cl.position.set(.106,.150*lerp(1,.5,m)+.035,.045);cl.intensity=1.6*f_;for(const p of PX)for(const[o,k,y]of[[p.b,p.ib(t),.36],[p.c,p.ic(t),.430]]){o.visible=k>0;o.position.set(p.x+p.sg*.34*(1-k),y+.003*(1-k),p.z+.30*(1-k));}bar(b1,.24,.15,t,0);bar(b2,-.24,.15,t,.06);
  const e=io((t-433.7)/1.7),f=dolly([.30,.17,1.10],[.28,.17,lerp(1.10,1.02,e)],[-.01,.185,.10],[-.01,.185,.10],36,{...s,u:1},.001);return{focus:f-.02,ap:3,ex:1.6,grain:.03,vig:.45,bloom:.38,th:1.3,ao:1,aoR:.06};}};}
