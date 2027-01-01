// Shot 14: the newspaper comes down, and for the first time the giant has a face. Somebody has written him down. Then his eyes go to the man who pays.
import * as K from "/film/books_kit.js";
import {THREE,PI,V,clamp,lerp,noise,rng,mesh,group,POSE,blendPose,io,latticeSun,motes,wall,lattice} from "/film/cairo_kit.js";
import {tracks,at,solve} from "/film/rig.js";
import {BZ,belzoni} from "/film/people.js";
import {sheet} from "/film/cairo_day.js";
export async function make(env,b){const D=new THREE.Scene(),t0=performance.now();D.environment=env;D.environmentIntensity=.16;D.background=new THREE.Color("#2A2218");
 const w=wall(D,6,4,[0,1.6,-1.75],0,"#B9AC92");const LT=lattice(D,1.05,1.35,{s:.062,k:.62,sky:"#F0E6CC"});LT.position.set(-.86,1.66,-1.68);K.fill(D,"#D4D6D8","#9A7C58",1.0);
 // ---- he sits and reads; the lids come up when the paper has gone
 const M=tracks({dn:[[69.45,0],[69.58,0],[70.55,.43],[70.9,.44],[75,.445]],hd:[[69.4,[0,.16,0]],[69.9,[0,.12,0]],[70.45,[0,-.02,0]],[72.66,[.02,-.01,0]],[73.35,[.30,.02,.02]],[74.5,[.33,.03,.02]]],lid:[[69.4,.20],[69.75,.20],[70.2,.68],[71.36,.62],[71.43,.02],[71.47,.02],[71.60,.62],[72.5,.60],[73.0,.50],[75,.46]],yaw:[[69.4,0],[72.56,0],[72.70,.34],[73.3,.16],[75,.18]],pitch:[[69.4,-.28],[70.0,-.22],[70.26,.05],[75,.04]],br:[[69.4,.2],[70.3,1.4],[71.0,.6],[72.6,.4],[73.2,1.0],[75,.9]],brR:[[69.4,.2],[70.3,.9],[71.0,.3],[72.7,.1],[73.2,-.4],[75,-.4]],br_:[[69.4,0],[70.7,.010],[72,0],[73.4,.008],[75,.0]]});
 const YC=1.43,ps=t=>{const k=at(M,t),y=YC-k.dn;return{pel:[0,.70,-.02],rot:[0,.02,0],sp:[.06,0,0],hd:k.hd,br:k.br_,shR:[.004,.02],shL:[.004,.02],wR:[-.345,y-.125,.385],wL:[.345,y-.14,.385],eR:[-1,-.55,-.2],eL:[1,-.55,-.2],dR:[.60,.80,.04],dL:[-.60,.80,.04],bR:[-.05,.05,1],bL:[.05,.05,1]};};
 const B=belzoni(D,solve(BZ,ps(70.2)),{talk:1,hand:{cell:.0017,dirtK:.10},cell:.0078,dust:.06,head:{cell:.0016,dust:"#A08A6A",dustK:.10}});B.coat.material.color.setRGB(1.25,1.2,1.1);B.coat.material.sheen=.25;
 // a striped band in the turban
 B.cuf.visible=false;const hold={...blendPose(POSE.flat,POSE.rest,.50),th:[.35,.9,.10,.15],sp:[-.10,-.02,.05,.14]};
 const P=sheet(D);P.position.set(0,0,0);P.rotation.set(0,0,0);P.mat.L.uGl.value=.85;
 const key=new THREE.SpotLight("#FFEBCB",9,6,.42,.7,1.3);key.position.set(1.35,2.35,1.75);key.target.position.set(0,1.42,0);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0005;key.shadow.normalBias=.003;key.shadow.radius=5;key.shadow.camera.near=.2;D.add(key,key.target);
 const sun=latticeSun(D,[1.9,2.75,1.25],[0,1.44,0],20,{a:.20,n:16,rot:.2,soft:2,nb:.003});const rim=new THREE.DirectionalLight("#FFF2DA",1.1);rim.position.set(-1.6,1.4,-1.6);D.add(rim);const bo=new THREE.PointLight("#F0DDB8",1.0,2.4,1.3);bo.position.set(.05,.98,.75);D.add(bo);const mo=motes(D,90,[.25,1.5,.4],[.7,.4,.5],{size:.0022,a:.45});console.warn("14 built",(performance.now()-t0).toFixed(0),"ms");
 return{scene:D,draw(s){const t=s.t,k=at(M,t),p=ps(t),Q=solve(BZ,p),Ql=solve(BZ,ps(t-.10)),y=YC-k.dn;
  const sag=clamp((t-69.6)/.9),wob=.006*Math.exp(-Math.max(0,t-70.5)*5)*Math.sin((t-70.5)*19)*(t>70.5?1:0);
  P.set((x,z,f)=>{const u=x/.30,cr=-.008*Math.exp(-Math.abs(z-.045-x*.17)/.012),bow=.050*(1-u*u)+.014*Math.cos(u*PI*2)+.006*noise(x*8,z*6+3)+f*2+cr;return[x*.985,y-z*(1-.02*u*u)-.010*(1-u*u)*sag,.335+bow+(z>0?z*z*.25:z*z*.5)+wob*(z+.2)*3];});
  B.pose(Q,Ql,{R:hold,L:hold},{yaw:k.yaw,pitch:k.pitch,lid:k.lid,browL:k.br,browR:k.brR,smile:.0});
  // the sun finds first the turban, then the eyes, then the beard
  const e=clamp((t-69.65)/1.0);key.target.position.set(0,lerp(1.90,1.45,io(e)),0);key.intensity=lerp(3,9,io(e));sun.intensity=lerp(3,7,io(e));sun.tex.offset.set(.01*(t-69.5),.004*(t-69.5));mo(t);
  const a=io((t-72.75)/1.6),f=K.aim([.02,1.47,1.62],[.02+.075*a,1.475,0],26,t,.0007);return{focus:f-.13,ap:6,ex:1.05,ao:.7,aoR:.04,vig:.45,bloom:.25,th:1.3,grain:.03};}};}
