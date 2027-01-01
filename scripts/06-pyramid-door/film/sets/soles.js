// From behind, near the floor: whoever goes under the slab is the soles of his feet. cam one, two, three: shot 139, 1, 2, 3, the third ones are enormous and stick. cam row: shot 147, all three side by side; two go dark, and the bare first pair stays in the light.
import {THREE,V,clamp,lerp,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {clothMat} from "/film/folk1818.js";
import {track,solve,floor,block} from "/film/rig.js";
import {HIT} from "/film/hits.js";
import {passage,slab,W,H,T} from "/film/granite.js";
import {BZ,belzoni} from "/film/people.js";
import {WM,workman} from "/film/crew.js";
import {AT} from "/film/athan.js";
import {rocks,motes,puff} from "/film/levering.js";
const PI=Math.PI,G=.36,io=u=>{u=clamp(u);return u*u*(3-2*u);};
const ONE=WM(1.88,{sw:.165}),T1=HIT["139 first pair"],T2=HIT["139 second pair"],T3=HIT["139 the third sticks"],KICK=HIT["139 a kick, and he is in"];
// flat on his belly, toes dug in, so that the soles look at us. z: where his hips are; x; k: how far the right toe has pushed off; sp: how wide his feet are apart
const lie=(B,x,z,o={})=>{const k=B.k,w=o.w??.085,y=o.y??(B===BZ?.150:.186)*k,kk=o.k||0;return{pel:[x,.135*k+(o.up||0),z],rot:[PI+(o.yaw||0),1.52,0],sp:[-.08,0,0],hd:[0,-.2,0],shR:[0,.03],shL:[0,.03],aR:[x+w,y+(o.yR||0),z+(.84-.16*Math.max(0,kk))*k],aL:[x-w,y+(o.yL||0),z+(.84-.16*Math.max(0,-kk))*k],kR:[.5,-1,-.2],kL:[-.5,-1,-.2],tR:[.16,-1,o.t??.30],tL:[-.16,-1,o.t??.30],wR:[x+.25,.05,z-.6*k],wL:[x-.25,.05,z-.6*k],eR:[1,.2,1],eL:[-1,.2,1],dR:[0,0,-1],bR:[0,1,0],dL:[0,0,-1],bL:[0,1,0]};};
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.04;D.background=new THREE.Color("#030303");const t0=performance.now(),cam=b.lines[0].cam,row=cam==="row";
 passage(D,{right:.5,rr:.55,left:.5});const SL=group(D);slab(SL,0);SL.position.y=G;rocks(D,[[-.475,.05,.36,.050,.07,.2,3],[.478,.02,.36,.046,.07,-.3,8]],1);
 const hit=[floor(0),p=>block([0,G+.6,0],[.8,.6,T/2])(p)],oM={hit,arms:0,hands:0,head:0,cell:.0078,foot:.0026,dustK:.34};
 // where each of them is at the time t
 const P1=row?t=>lie(ONE,-.315,-.50):t=>{const z=track([[866.0,-.42],[T1-.06,-.46],[T1+.16,-.62],[T1+.20,-.63],[T1+.46,-1.42]])(t);return lie(ONE,.0,z,{k:track([[866.1,0],[T1+.10,1],[T1+.24,-.6],[T1+.45,.6]])(t)});};
 const P2=row?t=>lie(AT,-.015,-.36,{w:.075}):t=>{const z=track([[866.6,-.30],[T2-.04,-.34],[T2+.14,-.50],[T2+.17,-.51],[T2+.42,-1.30]])(t);return lie(AT,.0,z,{w:.075,k:track([[866.6,0],[T2+.08,-1],[T2+.22,.6],[T2+.4,-.6]])(t)});};
 const P3=row?t=>lie(BZ,.305,-.60,{w:.10}):t=>{const z=track([[867.1,-.50],[T3-.02,-.66,"hit"],[T3+.10,-.655],[KICK-.10,-.655],[KICK+.02,-.72],[KICK+.50,-1.75]])(t),j=t>T3&&t<KICK?1:0,w=j*Math.sin((t-T3)*21)*Math.exp(-(t-T3)*1.2),kc=io((t-KICK+.16)/.10)*(1-io((t-KICK-.02)/.06));return lie(BZ,.0,z,{w:.10,yaw:.03*w,k:.35*w,yR:.10*kc,t:.30+.9*kc,up:.02*j});};
 const men=[],add=(f,B,mk)=>{const P0=solve(B,f(row?936:b.t0+.2));men.push({f,B,m:mk(P0)});};
 if(row||cam==="one")add(P1,ONE,P0=>workman(D,P0,{...oM,sole:"#C2906E",skin:"#6A4632",c:"#8C816C",gown:.30,long:.9,thick:.9,girth:.86}));
 if(row||cam==="two")add(P2,AT,P0=>workman(D,P0,{...oM,sole:"#DDB092",skin:"#B07A56",c:"#8A7B62",bare:1,foot:.0024}));
 if(row||cam==="three")add(P3,BZ,P0=>belzoni(D,P0,{hit,cell:.0085,coat:{mat:clothMat({sheen:.2})},dust:.34,head:{cell:.008,beard:{n:50},turban:{w:.150,h:.145,n:5,cell:.008}},hand:{cell:.005}}));
 // nails in the soles of the big boots, and one is missing: they ride on the feet
 const big=men.find(q=>q.B===BZ),nails=[];if(big){big.m.head.visible=false;const nm=new THREE.MeshStandardMaterial({color:"#8C8880",roughness:.35,metalness:.9});nm.userData.plain=1;const g=new THREE.SphereGeometry(.0042,8,6).scale(1,1,.5);for(const S of["R","L"]){const q=group(D);[[-.045,0],[-.055,.016],[-.055,-.016],[-.030,.020],[-.030,-.020],[.045,.026],[.045,-.026],[.085,.030],[.085,-.030],[.125,.028],[.125,-.028],[.160,.014],[.160,-.014],[.085,0],[.125,0]].forEach(([f,s],i)=>{if(S==="R"&&i===9)return;mesh(q,g,nm,s,f,f<0?.1120:.0945).castShadow=false;});nails.push([S,q]);}}
 // the light is beyond, low: it comes to us between their feet
 const cl=new THREE.PointLight("#FFCE9A",2.2,6,1.5);cl.castShadow=true;cl.shadow.mapSize.set(1024,1024);cl.shadow.bias=-.0008;cl.shadow.normalBias=.005;cl.shadow.radius=5;cl.shadow.camera.near=.04;D.add(cl);
 const front=(x,z,i)=>{const l=new THREE.SpotLight("#FFD6A8",i,2.6,row?.19:.62,.55,1.2);l.position.set(x*1.0,.44,1.52);l.target.position.set(x,.10,z);D.add(l,l.target);return l;},fr=row?[front(-.315,.30,3.2),front(-.015,.30,2.3),front(.305,.30,3.6)]:[front(0,.30,cam==="three"?4.2:1.15)];const amb=new THREE.DirectionalLight("#9DB4CC",.10);amb.position.set(0,.6,2);D.add(amb);
 const edge=new THREE.PointLight("#FFCE9A",.5,1.2,1.5);D.add(edge);
 const mo=motes(D,80,[0,.15,.35],[.5,.14,.35],{size:.0011,a:.45,v:[0,.003,.02]}),pf=row?null:puff(D,()=>.05,[[cam==="one"?T1+.05:cam==="two"?T2+.05:KICK-.05,90,-.15,.15,.30]],{k:.010,size:18});
 console.warn("soles built",(performance.now()-t0).toFixed(0),"ms");
 const out=track([[938.25,1],[938.95,.02]]),out2=track([[938.45,1],[939.1,.02]]);
 return{scene:D,draw(s){const t=s.t,f_=1+.05*Math.sin(9*t)+.03*Math.sin(23*t);mo(t);pf?.(t);for(const q of men){const p=q.f(t);p.br=.004*Math.sin(t*2);const Q=solve(q.B,p);q.Q=Q;q.m.pose(Q,Q,{});}
  for(const[S,g]of nails){const J=big.Q.J,a=V(...J["a"+S]),d=V(...J["t"+S]).sub(a).normalize(),u=V(...J["k"+S]).sub(a).normalize(),dn=u.addScaledVector(d,-u.dot(d)).normalize().negate();g.position.copy(a);g.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(d.clone().cross(dn),d,dn));}
  cl.position.set(row?-.16:.455,row?.17:.115,row?-.72:-1.25);cl.intensity=(row?1.5:2.2)*f_;edge.position.set(row?-.315:0,.22,row?.02:-.02);edge.intensity=(row?.25:.30)*f_;
  if(row){fr[1].intensity=2.3*out2(t);fr[2].intensity=6.0*out(t);fr[0].intensity=3.2*(1+.25*io((t-938.4)/.7));cl.intensity*=lerp(1,.45,io((t-938.3)/.8));amb.intensity=lerp(.10,.012,io((t-938.3)/.8));}
  const f=row?dolly([.0,.20,1.46],[.0,.20,1.42],[.0,.135,.20],[.0,.135,.20],34,s,.0008):dolly([.0,.17,1.18],[.0,.17,1.17],[.0,.150,.20],[.0,.150,.20],32,s,.0008);
  return{focus:f-.05,ap:3,ex:1.6,grain:.03,vig:.45,bloom:.32,th:1.3,ao:1,aoR:.05,at:{n1:[96,806],n2:[196,806],n3:[296,806]}};}};}
