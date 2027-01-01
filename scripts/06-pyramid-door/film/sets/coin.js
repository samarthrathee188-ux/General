// Shot 2: a sixpence is laid into a very big palm, and the palm shuts on it.
import {THREE,V,clamp,lerp,noise,rng,mat,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {cone,lin,mix} from "/film/clay.js";
import {cloth} from "/film/folk1818.js";
import {track} from "/film/rig.js";
import {HIT} from "/film/hits.js";
const DT=HIT["2 sixpence touches his palm"]-5.80; // the movement below is written for a touch at 5.80; the sound list says when it is
import {skinHand,pinch,POSE,blendPose} from "/film/fingers.js";
// a worn coin: a rim, and a head in low relief as a height map. No letters
export function coin(parent,o={}){const N=512,c=document.createElement("canvas");c.width=c.height=N;const x=c.getContext("2d");x.fillStyle="#6a6a6a";x.fillRect(0,0,N,N);x.strokeStyle="#c8c8c8";x.lineWidth=20;x.beginPath();x.arc(256,256,240,0,7);x.stroke();
 if(o.head!==0){x.filter="blur(5px)";x.fillStyle="#d8d8d8";x.beginPath();x.moveTo(214,430);x.quadraticCurveTo(250,404,246,372);x.quadraticCurveTo(196,372,192,344);x.quadraticCurveTo(196,334,190,322);x.quadraticCurveTo(182,318,190,306);x.quadraticCurveTo(178,298,176,288);x.quadraticCurveTo(186,262,186,246);x.quadraticCurveTo(176,196,222,158);x.quadraticCurveTo(286,112,342,160);x.quadraticCurveTo(384,208,360,276);x.quadraticCurveTo(344,322,344,366);x.quadraticCurveTo(352,410,392,430);x.closePath();x.fill();x.filter="blur(3px)";x.strokeStyle="#9a9a9a";x.lineWidth=7;for(let i=0;i<9;i++){x.beginPath();x.moveTo(226+i*13,166+Math.abs(i-4)*5);x.quadraticCurveTo(262+i*12,200+i*6,268+i*10,262+i*4);x.stroke();}x.strokeStyle="#f4f4f4";x.lineWidth=9;x.beginPath();x.moveTo(192,232);x.quadraticCurveTo(270,186,358,214);x.stroke();x.fillStyle="#8a8a8a";x.beginPath();x.ellipse(214,262,9,6,0,0,7);x.fill();x.beginPath();x.ellipse(296,276,12,17,.2,0,7);x.fill();x.filter="none";}
 else{x.filter="blur(3px)";x.strokeStyle="#a8a8a8";x.lineWidth=9;const R=rng(3);for(let i=0;i<7;i++){x.beginPath();x.moveTo(140+i*34,220+R()*60);x.bezierCurveTo(150+i*34,160+R()*60,180+i*34,320,196+i*30,240+R()*80);x.stroke();}x.filter="none";}
 const R=rng(8);for(let i=0;i<70;i++){x.strokeStyle=`rgba(${R()<.5?40:220},${R()<.5?40:220},200,.12)`;x.lineWidth=1+R();x.beginPath();const a=R()*N,b=R()*N;x.moveTo(a,b);x.lineTo(a+R()*90-45,b+R()*90-45);x.stroke();}
 const t=new THREE.CanvasTexture(c);t.anisotropy=8;
 // two centuries of thumbs: dark in the hollows, bright on what stands out, so that the head is seen even when the coin is as small as a button
 const c2=document.createElement("canvas");c2.width=c2.height=N;const y=c2.getContext("2d");y.fillStyle="#A8A59C";y.fillRect(0,0,N,N);y.globalAlpha=.9;y.filter="contrast(1.3) brightness(1.42)";y.drawImage(c,0,0);y.filter="none";y.globalAlpha=1;const t2=new THREE.CanvasTexture(c2);t2.colorSpace=THREE.SRGBColorSpace;t2.anisotropy=8;const sm=new THREE.MeshPhysicalMaterial({map:t2,color:o.c||"#ECEAE4",metalness:.42,roughness:o.r??.32,bumpMap:t,bumpScale:o.b||5,clearcoat:.5,clearcoatRoughness:.2,envMapIntensity:2});sm.userData.plain=1;const r=o.d?o.d/2:.0095,h=.0011,G=group(parent);const e=new THREE.MeshPhysicalMaterial({color:o.c||"#D9D6CE",metalness:1,roughness:.34,envMapIntensity:3});e.userData.plain=1;const m=mesh(G,new THREE.CylinderGeometry(r,r,h,72),[e,sm,sm]);return G;}
function silverEnv(){const c=document.createElement("canvas");c.width=512;c.height=256;const x=c.getContext("2d");const g=x.createLinearGradient(0,0,0,256);g.addColorStop(0,"#FFF6E2");g.addColorStop(.42,"#D8CBB0");g.addColorStop(.60,"#6A5A46");g.addColorStop(1,"#3A2C1E");x.fillStyle=g;x.fillRect(0,0,512,256);x.fillStyle="#2A2420";x.fillRect(300,0,70,120);x.fillStyle="#FFFFFF";x.fillRect(60,0,190,96);const t=new THREE.CanvasTexture(c);t.mapping=THREE.EquirectangularReflectionMapping;t.colorSpace=THREE.SRGBColorSpace;return t;}
const nrm=v=>{const l=Math.hypot(...v);return v.map(x=>x/l);};
// ---- his hand, in its own measure (metres before it is made 1.17 times as big)
const BIG=1.17,SHUT={...blendPose(POSE.grip,POSE.fist,.95),th:[1.16,.66,.60,.90]};
// the fingers shut from the little one to the first, .06 s apart, the thumb last
const shut=t=>{const p=blendPose(POSE.offer,POSE.offer,0),e=u=>{u=clamp(u);return u*u*(3-2*u);};
 // before that they give a little as the coin comes down, and cup it
 const cup=e((t-5.82)/.10)*.05-e((t-5.95)/.25)*.03+e((t-6.15)/.4)*.09;
 for(let i=0;i<4;i++){const u=e((t-6.66-(3-i)*.06)/.40),k=clamp(cup*(1-.12*i)+u);for(let j=0;j<3;j++)p.f[i][j]=lerp(POSE.offer.f[i][j],SHUT.f[i][j],j===0?e(k*1.02):k);p.sp[i]=lerp(p.sp[i],SHUT.sp[i],u);}
 const u=e((t-6.86)/.42),v=e((t-6.70)/.3)*(1-u);p.th=p.th.map((q,i)=>lerp(q,SHUT.th[i],u)+(i===1?-.10*v:0));return p;};
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.42;D.background=new THREE.Color("#2A1D12");const t0=performance.now();
 // boards of the stage: pine, hobnail dents, sawdust in the joints
 {const R=rng(3),c=document.createElement("canvas");c.width=1024;c.height=1024;const x=c.getContext("2d");x.fillStyle="#6A5742";x.fillRect(0,0,1024,1024);for(let i=0;i<8;i++){const y=i*128;x.fillStyle=`rgba(${52+R()*30},${38+R()*24},${26+R()*16},.42)`;x.fillRect(0,y,1024,128);for(let k=0;k<70;k++){x.strokeStyle=`rgba(${R()<.6?"40,22,10":"170,146,114"},${.05+.12*R()})`;x.lineWidth=.6+R()*2;const Y=y+R()*128;x.beginPath();x.moveTo(0,Y);x.bezierCurveTo(300,Y+R()*10-5,700,Y+R()*10-5,1024,Y+R()*8-4);x.stroke();}x.fillStyle="rgba(10,5,2,.9)";x.fillRect(0,y,1024,4);x.fillStyle="rgba(224,190,140,.35)";for(let k=0;k<160;k++)x.fillRect(R()*1024,y+3+R()*R()*16,1+R()*5,1+R()*1.6);}for(let i=0;i<120;i++){x.fillStyle="rgba(20,10,4,.5)";x.beginPath();x.arc(R()*1024,R()*1024,1.6+R()*1.6,0,7);x.fill();}
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;const m=new THREE.MeshStandardMaterial({map:t,roughness:.8});m.userData.kind="wood";const q=mesh(D,new THREE.PlaneGeometry(1.25,1.25),m,0,-.44,0);q.rotation.x=-Math.PI/2;q.rotation.z=.02;}
 const HG=group(D),big=skinHand(HG,POSE.offer,1,{skin:"#C2957A",palm:"#D3A78C",crease:"#5A3024",tip:"#B87058",scale:BIG,cell:.0014,wrist:.05,old:.5});big.set([-.115,0,.035],[1,.10,-.16],[.06,-1,.12]);
 // a white scar at the foot of the thumb: his mark
 {const g=big.m.geometry,p=g.attributes.position.array,c=g.attributes.color.array,A=[-.024,.030],B=[-.013,.0385];for(let i=0;i<p.length;i+=3){if(p[i+2]>-.006)continue;const ux=B[0]-A[0],uy=B[1]-A[1],L=ux*ux+uy*uy,q=clamp(((p[i]-A[0])*ux+(p[i+1]-A[1])*uy)/L),d=Math.hypot(p[i]-A[0]-ux*q,p[i+1]-A[1]-uy*q+.0012*Math.sin(q*3.1)),k=clamp(1-(d-.0005)/.0011);if(k>0){const s=[.74,.56,.46];for(let j=0;j<3;j++)c[i+j]=lerp(c[i+j],s[j],k*.75);}}g.attributes.color.needsUpdate=true;}
 cloth(HG,[{k:.01,s:[cone([-.36,-.045,.075],[-.155,-.006,.041],.064,.058,{k:.01})]},{k:.004,op:-1,s:[cone([-.25,-.02,.057],[-.12,.0,.035],.049,.050)]}],{c:"#4A2438",dark:"#12060C",cell:.0028,dustK:.08,sheen:.9,sheenC:"#A8708A",folds:[{a:[-.34,-.04,.07],b:[-.15,0,.04],R:.10,n:36,amp:.006,x:1}]});
 // where the coin lies: walk in from outside the palm until the skin is met
 const F=big.H.F,lay=(x,y)=>{let z=-.06;while(F.at(x,y,z)>.0002&&z<0)z+=.0004;return z;},cx=.002,cy=.0625,e=.007,cn=nrm([lay(cx+e,cy)-lay(cx-e,cy),lay(cx,cy+e)-lay(cx,cy-e),-2*e]),r=.0095/BIG,h=.0011/BIG;
 // the flesh gives: the under side of the coin ends up 1.3 mm under where the skin was
 const cz=Math.min(lay(cx,cy),lay(cx+r*.8,cy),lay(cx-r*.8,cy),lay(cx,cy+r*.8),lay(cx,cy-r*.8)),bed=[cx,cy,cz].map((v,i)=>v-cn[i]*.0004);
 const co=coin(D,{b:3}),E=silverEnv();co.traverse(o=>{if(o.isMesh)for(const m of[].concat(o.material)){m.envMap=E;m.envMapIntensity=1.6;m.metalness=1;m.roughness=.20;m.color.set("#F2F0EA");m.clearcoat=0;m.needsUpdate=true;}});
 // ---- her hand: thumb and first finger hold the coin by its two faces, and most of it stands out below them
 const PN=pinch(.0011/.86,1),OP={f:PN.f.map((q,i)=>q.map((v,j)=>v-(i===0?[.26,.22,.10][j]:[.10,.06,.03][j]))),th:[PN.th[0]-.05,PN.th[1]-.20,PN.th[2]*.45,PN.th[3]*.5],sp:PN.sp,nail:PN.nail};
 const mixP=k=>({...blendPose(PN,OP,k),nail:PN.nail}),HER=group(D),her=skinHand(HER,{...OP,nail:PN.nail},1,{skin:"#D6AC92",palm:"#E2BBA4",crease:"#6A3A2C",tip:"#C07A66",nail:"#E2C2B0",scale:.86,thin:.88,cell:.0014,wrist:.06,veins:0});
 // her hand's own axes: fingers along +y. A frame in which the coin hangs from her fingers with its edge down
 const Fw=V(...PN.fwd),Nn=V(...PN.n),Cc=V(...PN.at).addScaledVector(Fw,.0048);
 const her0=new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(...(()=>{const d=V(-.80,-.32,-.50).normalize(),n=V(-.30,.70,-.66);n.addScaledVector(d,-n.dot(d)).normalize();return[d.clone().cross(n),d,n];})()));
 // sleeve of striped cotton; it goes where the wrist goes
 const mix2=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));const slv=cloth(HER,[{k:.01,s:[cone([0,-.20,-.004],[0,-.052,0],.044,.033,{k:.01})]},{k:.004,op:-1,s:[cone([0,-.10,0],[0,-.01,0],.026,.027)]}],{c:"#8A6E78",dark:"#2A1C20",cell:.0025,dustK:.05,folds:[{a:[0,-.20,0],b:[0,-.05,0],R:.07,n:36,amp:.004,x:1}],band:(x,y,z,q)=>{const k=Math.abs(((x*30)%1+1)%1)<.28?1:0;return k?mix2(q,[.62,.55,.48],.7):q;}});
 const key=new THREE.SpotLight("#FFEBC8",5.5,4,.8,1,1.3);key.position.set(-.55,.95,-.55);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.radius=7;key.shadow.bias=-.0004;key.shadow.normalBias=.0015;D.add(key,key.target);const fl=new THREE.PointLight("#C89A6A",.35,2,1.4);fl.position.set(.3,-.25,.4);D.add(fl);
 // ---- the movement. touch: 5.80, with the lower edge first; let go: 5.90; flat: 6.10
 const W=(v)=>{HG.updateMatrixWorld(true);return V(...v).applyMatrix4(big.matrixWorld);},Wn=v=>V(...v).transformDirection(big.matrixWorld);
 const reach=track([[5.28,0],[5.80,1,"hit"],[5.93,1],[6.62,2]]),open=track([[5.86,0],[6.02,1]]),dip=track([[5.78,0],[5.87,1],[6.22,0]]);
 // before the coin: the big hand turns up and opens, and asks for it with two fingers; she comes from the right. After it: he weighs the fist, twice, and takes it away with him
 const come=track([[4.20,1],[5.30,0]]),opn=track([[3.10,.72],[3.28,.72],[3.92,0]]),beck=track([[4.06,0],[4.26,1],[4.48,.0],[4.66,.8],[4.92,0]]),bob=track([[7.42,0],[7.58,1],[7.72,-.35],[7.88,.8],[8.02,-.2],[8.12,0]]),off=track([[8.06,0],[8.62,1]]);
 const before=t=>{const o=opn(t),q=beck(t);if(o<=0&&q<=0)return null;const p=blendPose(POSE.offer,SHUT,o);for(let i=0;i<4;i++)for(let j=0;j<3;j++)p.f[i][j]+=q*[.34,.42,.20][j]*(i<2?1:.45);return p;};
 const qC=new THREE.Quaternion(),q0=new THREE.Quaternion(),up=V(0,1,0);console.warn("coin built",(performance.now()-t0).toFixed(0)+" ms; pinch",PN.cost.toFixed(3),"points",big.m.userData.cells,her.m.userData.cells);let ms=0,nf=0;
 return{scene:D,draw(s){const t=s.t<6.4?s.t-DT:s.t<6.6?s.t-DT*(6.6-s.t)/.2:s.t,T0=performance.now();HG.position.y=-.0032*dip(t)-.0008*Math.sin(t*1.7);{const o=opn(t),b_=bob(t),f_=off(t);HG.rotation.z=.0015*Math.sin(t*1.3)+.05*b_;HG.position.y+=.016*b_+.20*f_*f_;HG.position.x=-.05*o-.16*f_*f_;HG.position.z=.05*f_;HG.rotation.x=-.9*o*o+.25*f_;}HG.updateMatrixWorld(true);
  // the coin at rest in the palm: slides 3 mm towards the hollow while the hand cups
  const sl=clamp((t-6.12)/.35),se=sl*sl*(3-2*sl),nW=Wn(cn),rest=bed.map((v,i)=>v+cn[i]*h/2+[.0012,-.0026,0][i]*se),pW=W(rest);
  // her hand as it stands when the coin's edge meets the skin: the edge is 1 mm in, the coin leans 68 degrees
  const u=reach(t),nH=Nn.clone().applyQuaternion(her0),fH=Fw.clone().applyQuaternion(her0),edge=W(bed.map((v,i)=>v+[r*.62,0,0][i])).addScaledVector(nW,-.0006),cT=edge.clone().addScaledVector(fH,-.0095),wT=cT.clone().sub(Cc.clone().multiplyScalar(.86).applyQuaternion(her0));
  const w=wT.clone();{const c_=come(t);if(c_>0)w.add(V(.30,.045,.115).multiplyScalar(c_)).add(V(0,.006*Math.sin(t*5),0));}if(u<1)w.add(V(.125,.030,.070).multiplyScalar(1-u)).add(V(0,.012*Math.sin(Math.PI*u),0));else if(u>1){const k=u-1;w.add(V(.255,.035,.130).multiplyScalar(k*k*(3-2*k)*.5+k*.5)).add(V(0,.010*Math.sin(Math.PI*k),0));}
  HER.position.copy(w);HER.quaternion.copy(her0);
  HER.visible=t<6.75&&t>4.20;if(HER.visible)her.to(mixP(open(t)));
  // the coin: in her fingers, then on its edge for a moment, then over and flat, one small rattle, still
  const lean=clamp((t-5.90)/.19),a=lean*lean,wob=t>6.09?.10*Math.exp(-(t-6.09)*16)*Math.cos((t-6.09)*70):0;q0.setFromUnitVectors(up,nH.dot(nW)<0?nH.clone().negate():nH);qC.setFromUnitVectors(up,nW);
  if(t<5.90){const c=Cc.clone().multiplyScalar(.86).applyQuaternion(her0).add(w);co.position.copy(c);co.quaternion.copy(q0);}
  else{co.quaternion.copy(q0).slerp(qC,a);if(wob)co.quaternion.premultiply(new THREE.Quaternion().setFromAxisAngle(fH.clone().cross(nW).normalize(),wob*(1-se)));
   // it turns about the edge that touches, and the edge slides to where the coin will lie
   const n=up.clone().applyQuaternion(co.quaternion),dn=fH.clone().addScaledVector(n,-fH.dot(n));if(dn.lengthSq()>1e-6)dn.normalize();const e1=edge.clone().addScaledVector(dn,-.0095).addScaledVector(n,.0004),k=a*a*(3-2*a);co.position.copy(e1).lerp(pW,k);}
  co.rotateY(1.9);
  // the skin under it
  const pr=[];if(t>5.79){const k=clamp((t-5.79)/.05),n=[...cn];if(t<6.02)pr.push({c:bed.map((v,i)=>v+[r*.62,0,0][i]-cn[i]*.0011*k*(1-lean)),n,r:.0012,k:42,up:.0003});if(lean>.6)pr.push({c:rest.map((v,i)=>v-cn[i]*(h*.5+.0002-.0016*(1-a))),n,r:r*1.02,k:75,up:.0005});}
  big.to(t<5.2?before(t)||shut(t):shut(t),pr);ms+=performance.now()-T0;if(nf++%24===2)console.warn("carry ms",(ms/nf).toFixed(0));
  const L=.013*clamp((t-5.4)/.6),f=dolly([-.01,.47-L,.33-L*.7],[-.01,.47-L,.33-L*.7],[-.012,0,-.002],[-.012,0,-.002],24,s,.001);return{focus:f-.01,ap:7,ex:1.05,vig:.5,grain:.03,bloom:.3,th:1.4,ao:.8,aoR:.018};}};}
