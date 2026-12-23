// Everything that happens on the diamond field: who stands where, what they do, and where the camera is.
import {THREE,PI,TAU,clamp,lerp,ease,V,rng,noise,mat,mesh,group,scatter} from "/kit.js";
import {world,HX2,HZ2,TX,TZ,LIGHT,shovel,sieve,lantern,sack,twig,span,wpos} from "/film/desert.js";
import {rubyShape,diamondShape,gem} from "/film/gem.js";
import {person,stand,walk,crouch,hand,head,sit} from "/film/cast.js";
import {cam,dolly,arr,wp} from "/film/cams.js";
export const face=(x,z,tx,tz)=>Math.atan2(-(tz-z),tx-x);
const HOLE=V(HX2,.14,HZ2),KX=.98,KZ=.98;
const CAST={king:[["king",KX,KZ,HX2,HZ2]],none:[],
 party:[["arnold",-6.3,2.2,-7.6,2.6,"point"],["slack",-9.6,2.5,-8.4,3.2,"stand"],["janin",-7.2,3.1,-6.5,3.9,"pick"],["dodge",-8.4,4.2,-7.6,3.7,"pick"],["harpending",-5.6,4.0,-7.4,3.4,"stand"]],
 survey:[["king",-6.6,3.3,-6.0,4.0,"pick"],["man",-8.8,2.6,-8.0,3.3,"pick"],["man2",-8.9,4.4,-8.0,3.9,"stand"]],
 five:[["king",-6.6,3.2,-6.0,4.0,"stand"],["janin",-7.9,2.4,-7.3,3.1,"pick"],["colton",-5.5,2.3,-6.4,3.3,"stand"],["man",-9.1,3.6,-8.2,4.0,"pick"],["man2",-8.0,4.7,-7.3,4.3,"dig"]],
 meet:[["king",.9,2.1,3.0,2.3,"stand"],["man2",.1,2.9,3.0,2.5,"stand"],["blind",3.0,2.2,.9,2.1,"stand"],["man",3.7,2.9,.9,2.3,"stand"],["slack",3.9,1.5,.9,2.1,"stand"]],
 salter:[["man",KX,KZ,HX2,HZ2]],salters:[["man",-6.5,3.3,-5.6,4.3,"sow"],["man2",-8.7,2.7,-7.8,3.8,"sow"]]};
export function make(env,beat){
 const light=beat.light||"day",D=world(env,light),U=D.userData,H=U.H,P={},list=CAST[beat.cast]||[],night=light==="night",snow=light==="snow";
 for(const[n,x,z,tx,tz,pose]of list){const m=person(D,n,x,z,face(x,z,tx,tz),{y:H(x,z),...(night||beat.cast==="meet"&&(n==="blind"||n==="slack")?{blind:0,hat:1}:{})});m.pose=pose||"stand";m.home=[x,z];P[n]=m;m.root.visible=true;}
 const all=Object.values(P),A=all[0],r=rng(9);
 const has=c=>beat.lines.some(l=>l.cam===c),key=V(...LIGHT[light].sd),go={key,keyColor:LIGHT[light].sun,keyPower:9,skyPower:night?.15:.9,groundPower:night?.1:.6};
 let SH,SV,LA,SK,TW,HG,DP,F,FG;
 if(has("dig")){SH=shovel(D);DP=[];for(let i=0;i<240;i++)DP.push([(r()-.5)*.16,r(),(r()-.5)*.16,lerp(.006,.022,r()*r())]);F=new THREE.InstancedMesh(U.rock,mat(snow?"#8E8680":"#8A5636",1),240);F.frustumCulled=false;D.add(F);}
 if(has("sieve")||has("sieveclose"))SV=sieve(D);
 if(night){LA=lantern(D,6);SK=sack(D,.8,"#5E5038");}
 if(has("salt")){TW=twig(D);}
 if(has("pick")||has("plant")||has("find")||night)HG=gem(D,has("pick")?"diamond":"ruby",has("pick")?diamondShape(4):rubyShape(5),.017,{...go,keyPower:12});
 if(has("scatter")||has("salt2")){FG=[0,1].map(k=>{const m=new THREE.InstancedMesh(k?diamondShape(4):rubyShape(5),gem(new THREE.Group(),k?"diamond":"ruby",k?diamondShape(4):rubyShape(5),1,{...go,keyPower:7}).material,60);m.frustumCulled=false;D.add(m);return m;});}
 if(has("pits")){U.pit=[];const dm=mat("#6E432C",1);[[-3.6,5.6],[-2.2,6.9],[-.6,8.1],[1.2,9.2]].forEach(([x,z],i)=>{const y=H(x,z);const h=mesh(D,new THREE.CylinderGeometry(.62,.42,.9,40,1,true),new THREE.MeshStandardMaterial({color:"#4A2A1A",roughness:1,side:THREE.DoubleSide}),x,y+.10,z);h.castShadow=false;const c=mesh(D,new THREE.CircleGeometry(.62,40),new THREE.MeshBasicMaterial({color:"#0C0604"}),x,y+.09,z);c.rotation.x=-PI/2;c.castShadow=false;h.visible=false;const S=[];for(let k=0;k<900;k++){const a=r()*TAU,d=lerp(.60,1.25,Math.pow(r(),1.3)),q=lerp(.02,.075,r()*r());const hh=.30*Math.sin(clamp((d-.6)/.65)*PI);S.push({x:x+Math.cos(a)*d,z:z+Math.sin(a)*d,y:y+hh*(.5+.5*r()),s:q,rx:r()*6,ry:r()*6,c:["#7D5239","#8A5636","#6E432C"][k%3]});}scatter(D,U.rock,dm.clone(),S);U.pit.push(V(x,y,z));});for(const m of all){}}
 const J=new THREE.Object3D();
 const anim=(m,s)=>{const t=s.t,p=m.pose,L=m.name;
  if(p==="pick"){const c=(t*.23+m.home[0])%1,k=1;crouch(m,k,t,{lean:.72});const g=ease(0,.3,c)-ease(.62,.95,c);hand(m,m.right,lerp(.52,.40,g),lerp(.05,.62,g),lerp(.10,.03,g));head(m,.1*Math.sin(t*.5),lerp(.35,.18,g));m.g=g;}
  else if(p==="sow"){stand(m,t,{lean:.16});const c=(t*.45+m.home[0]*.3)%1,w=ease(.0,.35,c)-ease(.45,.8,c);hand(m,m.right,lerp(.18,.58,w),lerp(.88,1.02,w),lerp(-.05,.42,w));hand(m,m.left,.18,.95,-.20);head(m,.2,.3);m.g=c;}
  else if(p==="dig"){digPose(m,t);}
  else if(p==="point"){stand(m,t,{});hand(m,m.right,.55,1.12,.18);head(m,-.2+.1*Math.sin(t),.25);}
  else stand(m,t,{look:.25*Math.sin(t*.35+m.home[0]),nod:.12});};
 function digPose(m,t){const c=(t*.42)%1,d=ease(0,.28,c)-ease(.42,.62,c),up=ease(.42,.70,c)-ease(.86,1,c);m.hips.rotation.set(0,0,0);stand(m,t,{lean:.42+.22*d-.20*up,twist:-.35*up,y:.90-.05*d});hand(m,m.left,.46,lerp(.62,.50,d)+.25*up,-.05-.2*up);hand(m,m.right,.22,lerp(1.00,.86,d)+.05*up,.16);head(m,0,.45-.2*up);if(SH){const a=wpos(m.right.hand),b=wpos(m.left.hand),dir=b.clone().sub(a).normalize();span(SH,a.clone().addScaledVector(dir,-.12),a.clone().addScaledVector(dir,1.1),.5);SH.up_=up;SH.c=c;SH.tip=a.clone().addScaledVector(dir,1.28);}}
 const sv=(m,t)=>{stand(m,t,{lean:.14});const x=.44+.03*Math.sin(t*9),z=.05*Math.sin(t*9+1.4),y=.98+.008*Math.sin(t*18);hand(m,m.left,x-.02,y,-.24+z);hand(m,m.right,x-.02,y,.24+z);head(m,0,.5);m.root.updateMatrixWorld(true);SV.position.copy(m.root.localToWorld(V(x+.06,y+.02,z)));SV.rotation.set(.05*Math.sin(t*9),t*.05,.05*Math.cos(t*9));};
 const near=(m,ang,d,h,lk=1.62)=>{const y=m.root.position.y,a=-m.root.rotation.y+ang;return[[m.root.position.x+Math.cos(a)*d,y+h,m.root.position.z+Math.sin(a)*d],[m.root.position.x,y+lk,m.root.position.z]];};
 return{scene:D,draw(s){
  const t=s.t,c=s.cam,u=s.u,n=s.n;U.aim(0,.5);let cx=0,cz=0,o={ap:14,ex:1,vig:.7};
  for(const m of all){m.root.visible=true;anim(m,s);}
  if(SH)SH.visible=c==="dig";if(F)F.visible=c==="dig";if(SV)SV.visible=c==="sieve"||c==="sieveclose";if(HG)HG.visible=false;if(FG)FG.forEach(m=>m.visible=false);if(TW)TW.visible=c==="salt";
  const K=P.king;
  if(beat.cast==="king"){ // King's whole performance: arrive, get down, look, get up
   const w=beat.lines.find(l=>l.cam==="walk");
   if(c==="walk"){const v=1.12,left=Math.max(0,(w.t1-t))*v+.25,a=K.root.rotation.y;K.root.position.set(KX-Math.cos(a)*left,0,KZ+Math.sin(a)*left);K.root.position.y=H(K.root.position.x,K.root.position.z);walk(K,t+.3,v,{nod:.22,look:.05*Math.sin(t)});}
   else{K.root.position.set(KX,H(KX,KZ),KZ);const k=beat.pose==="stand"?0:w?ease(s.run.t0-.1,s.run.t0+1.7,c==="crouch"?t:1e9):1;
    if(k>0){crouch(K,k,t,{lean:.66});const reach=(c==="hole"||c==="holeclose")?ease(s.run.t0+.6,s.run.t0+1.8,t):0;hand(K,K.right,lerp(.42,.66,reach),lerp(lerp(.75,.40,k),.30,reach),lerp(.17,.06,reach));const lk=c==="crouch"?.45*ease(s.run.t0+1.9,s.run.t0+2.9,t)-.35*ease(s.run.t0+3.1,s.run.t0+4.1,t):.10*Math.sin(t*.6);head(K,lk,lerp(.1,.32,k));}
    else{const lk=c==="prints"?-.7*ease(s.run.t0+.3,s.run.t0+1.6,t):.18*Math.sin(t*.4);stand(K,t,{twist:lk*.35});head(K,lk,c==="prints"?.38:.10);}}
  }
  let f;
  switch(c){
  case"walk":f=dolly([-2.35,.50,2.9],[-1.75,.55,2.6],[1.5,.92,1.2],[.85,.80,.85],[40,38],s);f=cam.position.distanceTo(K.root.position);o.ap=7;break;
  case"crouch":f=n?dolly([-.95,.55,1.55],[-.80,.62,1.38],[.75,.72,.80],[.70,.76,.80],36,s):(()=>{const k=ease(s.run.t0+.05,s.run.t0+1.55,t),q=lerp(-.75,-.45,u);return dolly([q,lerp(1.02,.56,k),lerp(2.0,1.60,k)],[0,0,0],[lerp(.80,.71,k),lerp(1.36,.83,k),.79],[0,0,0],36,{...s,u:0});})();o.ap=16;break;
  case"gems":f=dolly([-.55,.085,1.85],[.15,.10,1.55],[-.15,.02,1.15],[.40,.03,.95],34,s,.003);f=.72;o={...o,ap:26,maxBlur:18,bloom:.9};break;
  case"hole":f=dolly([-.40,.52,1.42],[-.22,.42,1.18],[.18,.26,.42],[.12,.18,.38],[36,32],s);f=1.0;o.ap=12;break;
  case"holeclose":f=dolly([-.08+.05*n,.33,.92],[.06,.24,.62],[.09,.13,.36],[HX2,.125,HZ2],[30,26],s,.003);o.ap=12;break;
  case"prints":f=K?dolly([2.35,.55,3.1],[2.05,.48,2.75],[1.05,.55,1.05],[1.0,.50,1.0],38,s):dolly([3.6,.30,3.9],[2.7,.26,3.2],[1.6,.0,2.0],[1.0,.05,1.3],36,s);f=1.5;o.ap=10;break;
  case"printsback":f=dolly([1.55,1.05,1.75],[2.35,1.35,2.45],[1.25,0,1.45],[1.75,0,2.05],38,s);o.ap=8;break;
  case"farmound":f=dolly([6.9,.55,-1.9],[6.4,.42,-2.3],[5.2,.15,-3.4],[5.2,.15,-3.4],36,s);cx=5;cz=-3.4;U.aim(5,-3);o.ap=8;for(const m of all)m.root.visible=false;break;
  case"high":{const h=lerp(3.2,8.5,u);f=dolly([1.9,3.0,3.8],[3.4,8.4,5.6],[.4,0,.6],[.9,0,1.0],[40,34],s,.002);o.ap=0;o.vig=.95;break;}
  case"king":if(beat.cast==="king"){f=n?0:0;f=dolly([2.55,1.35,-.75],[2.05,1.45,-.35],[.95,1.45,.95],[.95,1.50,.95],[34,30],s);o.ap=16;}else{const[p,l]=near(K,.55,2.0,1.15,.95);f=dolly(p,[lerp(p[0],l[0],.18),p[1]+.05,lerp(p[2],l[2],.18)],l,l,34,s);o.ap=18;U.aim(TX,TZ);cx=TX;cz=TZ;}break;
  case"mesa":f=dolly([-2.4,.95,9.4],[-3.6,1.15,8.0],[-7.6,1.5,2.8],[-7.6,1.2,3.2],[40,36],s);o.ap=5;U.aim(TX,TZ);cx=-5;cz=6;break;
  case"wide":f=beat.cast==="blindwalk"?1:dolly([-3.4,1.5,8.6],[-4.3,1.35,7.7],[-7.4,.95,3.2],[-7.4,.95,3.2],38,s);o.ap=6;U.aim(TX,TZ);cx=-5;cz=6;break;
  case"party":f=n?dolly([-10.9,1.7,6.8],[-10.2,1.5,6.2],[-7.2,.9,3.2],[-7.2,1.0,3.2],36,s):dolly([-4.0,1.25,6.7],[-4.9,1.35,6.4],[-7.5,.85,3.1],[-7.5,.9,3.1],38,s);o.ap=9;U.aim(TX,TZ);cx=-7;cz=5;break;
  case"gemsparty":f=dolly([-5.0,.62,5.4],[-5.6,.60,5.0],[-7.2,.52,3.6],[-7.4,.56,3.4],36,s,.003);f=1.05;o={...o,ap:20,bloom:.8};U.aim(TX,TZ);cx=TX;cz=TZ;break;
  case"surface":f=dolly([-7.9,.72,4.55],[-7.0,.70,4.45],[-7.7,.46,3.75],[-6.9,.46,3.65],36,s,.003);f=.8;o={...o,ap:18,bloom:.85};for(const m of all)m.root.visible=false;U.aim(TX,TZ);cx=TX;cz=TZ;break;
  case"pick":{const m=K||P.janin;const a=m.root;crouch(m,1,t,{lean:.72});const g=ease(s.run.t0+.35,s.run.t0+1.5,t);hand(m,m.right,lerp(.50,.42,g),lerp(.05,.60,g),lerp(.08,.02,g));head(m,0,lerp(.4,.22,g));const h=wpos(m.right.hand),tip=m.right.hand.localToWorld(V(.022,-.125,0));HG.visible=true;HG.position.copy(tip);HG.rotation.set(t*.8,t*1.1,.3);HG.scale.setScalar(.022);const[p]=near(m,.75,1.35,.62);f=dolly(p,[lerp(p[0],tip.x,.25),p[1],lerp(p[2],tip.z,.25)],[tip.x,tip.y-.05,tip.z],arr(tip),[34,28],s);f=cam.position.distanceTo(tip);o.ap=20;U.aim(TX,TZ);cx=TX;cz=TZ;break;}
  case"dig":{const m=K&&beat.cast==="survey"?K:P.man2;if(beat.cast==="survey"){m.root.position.set(-4.0,H(-4.0,4.9),4.9);m.root.rotation.y=face(-4,4.9,-3.3,5.5);}digPose(m,t);const[p,l]=near(m,.95,2.7,.95,.75);f=dolly(p,[lerp(p[0],l[0],.14),p[1]+.1,lerp(p[2],l[2],.14)],l,l,38,s);o.ap=12;U.aim(m.root.position.x,m.root.position.z);cx=p[0];cz=p[2];const q=SH.tip,c0=SH.c;for(let i=0;i<240;i++){const d=DP[i],fl=clamp((c0-.52-d[1]*.10)/.42),on=c0>.32;const fx=Math.cos(-m.root.rotation.y),fz=Math.sin(-m.root.rotation.y);let x=q.x+d[0],y=q.y+.05+d[1]*.04,z=q.z+d[2];if(fl>0){x+=fz*fl*1.0+fx*fl*.25+d[0]*fl*2;y+=fl*1.1-fl*fl*2.4;z+=-fx*fl*1.0+fz*fl*.25+d[2]*fl*2;}J.position.set(x,Math.max(y,H(x,z)+.01),z);J.rotation.set(i,i*2+fl*6,0);J.scale.setScalar(on?d[3]:0);J.updateMatrix();F.setMatrixAt(i,J.matrix);}F.instanceMatrix.needsUpdate=true;break;}
  case"sieve":case"sieveclose":{const m=beat.cast==="five"?P.janin:K;if(beat.cast==="survey"){m.root.position.set(-4.0,H(-4.0,4.9),4.9);m.root.rotation.y=face(-4,4.9,-3.0,5.6);}sv(m,t);const q=SV.position;U.aim(q.x,q.z);cx=q.x;cz=q.z;if(c==="sieve"){const[p,l]=near(m,.7,2.1,1.35,1.12);f=dolly(p,[lerp(p[0],l[0],.2),p[1],lerp(p[2],l[2],.2)],l,l,34,s);o.ap=16;}else{const[p]=near(m,.5+n*.5,.98,1.62);f=dolly(p,[lerp(p[0],q.x,.22),p[1]-.08,lerp(p[2],q.z,.22)],arr(q),arr(q),[34,30],s,.003);o.ap=10;}break;}
  case"pits":f=dolly([-5.6,1.5,4.2],[-4.7,2.0,4.6],[-1.6,0,7.2],[-1.0,0,7.6],42,s);o.ap=4;U.aim(-2,7);cx=-3;cz=6;for(const m of all)m.root.visible=m===K;if(K){K.root.position.set(-2.9,H(-2.9,7.3),7.3);K.root.rotation.y=face(-2.9,7.3,-2.2,6.9);stand(K,t,{lean:.1});head(K,0,.45);}break;
  case"salt":case"scatter":case"salt2":{const near0=beat.cast==="salter"&&c==="salt",m=A;
   if(beat.cast==="salter"){m.root.position.set(KX,H(KX,KZ),KZ);m.root.rotation.y=face(KX,KZ,HX2,HZ2);crouch(m,1,t,{lean:.70});LA.position.set(-.55,H(-.55,1.05)+.02,1.05);SK.position.set(1.35,H(1.35,.55),.55);
    if(c==="salt"){const k=(t-s.run.t0)*.5,pu=ease(.12,.55,k%1)*(1-ease(.68,.99,k%1)),tip=V(HX2,.125,HZ2).lerp(V(HX2+.16,.24,HZ2+.22),1-pu),gr=V(.52,.42,.70).addScaledVector(V(HX2,.125,HZ2).sub(V(.52,.42,.70)).normalize(),-.0+pu*.10);m.root.updateMatrixWorld(true);const lg=m.root.worldToLocal(gr.clone());hand(m,m.right,lg.x,lg.y+.06,lg.z);head(m,0,.35);const g2=wpos(m.right.hand);TW.position.copy(g2);TW.quaternion.setFromUnitVectors(V(0,-1,0),tip.clone().sub(g2).normalize());f=dolly([-.62,.40,1.62],[-.42,.36,1.36],[.45,.42,.62],[.36,.34,.52],[38,34],s);f=1.25;o.ap=12;}
    else{const g=ease(s.run.t0+.2,s.run.t0+1.3,t);hand(m,m.right,lerp(.34,.62,g),lerp(.45,.30,g),.0);const tip=m.right.hand.localToWorld(V(.02,-.13,0));HG.visible=true;const fall=ease(s.run.t0+1.7,s.run.t0+2.2,t);HG.position.copy(tip);HG.position.y=lerp(tip.y,.09,fall*fall);HG.scale.setScalar(.024);HG.rotation.set(t,t*.7,0);f=dolly([-.35,.30,1.50],[-.20,.28,1.30],arr(tip),[tip.x,tip.y-.08,tip.z],[32,27],s);f=cam.position.distanceTo(tip);o.ap=18;}}
   else{LA.position.set(-7.4,H(-7.4,4.6)+.02,4.6);SK.position.set(-7.0,H(-7,4.9),4.9);f=c==="salt"?dolly([-5.0,1.1,7.4],[-5.4,1.15,6.8],[-7.3,1.0,3.3],[-7.3,.95,3.4],38,s):dolly([-6.0,.62,5.8],[-6.4,.60,5.4],[-6.9,.75,3.6],[-7.0,.70,3.6],36,s);f=c==="salt"?3.6:2.4;o.ap=12;cx=TX;cz=TZ;
    if(FG){[A,all[1]].forEach((m,k)=>{const M=FG[k];M.visible=true;const hp=wpos(m.right.hand),a=-m.root.rotation.y,fx=Math.cos(a),fz=Math.sin(a),c0=m.g;for(let i=0;i<60;i++){const h1=(i*.618)%1,h2=(i*.381+.2)%1,fl=clamp((c0-.24-h1*.16)*2.6);const vx=fx*(.9+h2)+(-fz)*(h1-.5)*1.4,vz=fz*(.9+h2)+fx*(h1-.5)*1.4;let x=hp.x+vx*fl*.8,z=hp.z+vz*fl*.8,y=hp.y+.55*fl-2.6*fl*fl;y=Math.max(y,H(x,z)+.012);J.position.set(x,y,z);J.rotation.set(i+fl*9,i*2,fl*7);J.scale.setScalar(fl>0?.014+.008*h2:0);J.updateMatrix();M.setMatrixAt(i,J.matrix);}M.instanceMatrix.needsUpdate=true;});}}
   LA.userData.light.intensity=6*(1+.12*noise(t*7,1)+.08*noise(t*17,5));o.ex=1.25;o.bloom=.9;o.vig=.9;break;}
  case"meet":f=n||s.rep?dolly([1.6,1.35,5.2],[1.9,1.45,4.6],[2.2,1.15,2.2],[2.3,1.2,2.2],36,s):dolly([-.7,1.5,3.9],[-.3,1.5,3.6],[2.8,1.3,2.1],[2.8,1.35,2.1],36,s);o.ap=9;U.aim(2,2);cx=2;cz=2;o.ex=1.1;break;
  case"colton":{for(const q of all)if(q.pose==="dig")digPose(q,.80+.05*Math.sin(t*.7));const m=P.colton,q=n?-.5:.5;const[p,l]=near(m,q,1.75,1.55,1.50);for(const w of all)if(w!==m&&Math.hypot(w.root.position.x-p[0],w.root.position.z-p[2])<1.5)w.root.visible=false;stand(m,t);if(!n){hand(m,m.right,.32,1.12,.10);HG.visible=true;HG.position.copy(m.right.hand.localToWorld(V(.03,-.06,0)));HG.scale.setScalar(.016);HG.rotation.set(t,t,0);}head(m,.1,n?.05:.35);f=dolly(p,[lerp(p[0],l[0],.15),p[1],lerp(p[2],l[2],.15)],l,l,[32,29],s);o.ap=20;U.aim(TX,TZ);cx=p[0];cz=p[2];break;}
  case"plant":{const m=P.colton,z0=4.35,x0=-7.0;m.root.position.set(x0,H(x0,z0),z0);m.root.rotation.y=face(x0,z0,-7.6,4.4);crouch(m,1,t,{lean:.6});hand(m,m.right,.52,.32,.05);const tip=m.right.hand.localToWorld(V(.02,-.125,0)),gy=H(tip.x,tip.z)+.02,fl=ease(s.run.t0+.9,s.run.t0+1.35,t);HG.visible=true;HG.position.set(tip.x,lerp(tip.y,gy,fl*fl),tip.z);HG.scale.setScalar(.02);HG.rotation.set(fl*5+.4,t*.4,0);f=dolly([tip.x+.25,tip.y+.42,tip.z+.85],[tip.x+.15,tip.y+.18,tip.z+.62],[tip.x,tip.y-.02,tip.z],[tip.x,gy+.06,tip.z],[34,28],s,.003);o.ap=14;U.aim(TX,TZ);cx=TX;cz=TZ;break;}
  case"find":{const m=P.man;stand(m,t);const g=ease(s.run.t0+.1,s.run.t0+1.0,t);hand(m,m.right,lerp(.35,.40,g),lerp(.9,1.50,g),.02);head(m,.05,-.02);const tip=m.right.hand.localToWorld(V(.02,-.125,0));HG.visible=true;HG.position.copy(tip);HG.scale.setScalar(.021);HG.rotation.set(t*.6,t,0);const[p]=near(m,.42,1.35,1.55);f=dolly(p,[lerp(p[0],tip.x,.2),p[1],lerp(p[2],tip.z,.2)],arr(tip),arr(tip),[34,30],s);f=cam.position.distanceTo(tip);o.ap=16;U.aim(TX,TZ);cx=TX;cz=TZ;break;}
  default:f=dolly([3,1.5,5],[2.6,1.5,4.6],[0,.6,0],[0,.6,0],36,s);}
  U.dust(t,cx,cz);if(o.focus==null)o.focus=f;if(c==="high"||beat.light==="dusk"&&(c==="prints"||c==="printsback"))o.ex=(o.ex||1)*(beat.light==="dusk"?1.9:1.5);if(night)o.ex=(o.ex||1)*1.1;return o;}};}
