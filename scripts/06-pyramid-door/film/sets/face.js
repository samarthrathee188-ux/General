// The end of the passage. cam face: shot 65, the last stone is rolled away and there is one flat stone from wall to wall; his lamp comes up to it and that is all there is. cam look: shot 68, the strongest man there is looks at his own arm.
// cam straw and cut: shot 67, a straw goes in above the slab, and in, and in; then the wall opened from the side: the empty slot, and the slab can go up into it.
import {THREE,V,clamp,lerp,noise,rng,mesh,group} from "/kit.js";
import {dolly,cam as CAM_} from "/film/cams.js";
import {cloth,POSE,blendPose} from "/film/folk1818.js";
import {ell,cone,box,field,skinOf,lin,mix} from "/film/clay.js";
import {track} from "/film/rig.js";
import {HIT} from "/film/hits.js";
import {passage,slab,granite,oilLamp,W,H,T} from "/film/granite.js";
import {arms,hisHand,fistAt} from "/film/crew.js";
import {skinHand,pinch} from "/film/fingers.js";
import {rocks,motes,puff,passageCut} from "/film/levering.js";
const PI=Math.PI,io=u=>{u=clamp(u);return u*u*(3-2*u);},lp=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));
const LAST=HIT["65 the last stone goes"],MIST=HIT["65 his breath on the slab"],PU=[1,2,3,4].map(i=>HIT["67 the straw, push "+i]),END=HIT["67 the straw touches the end"],UP=HIT["67 the slab slides up"],DN=HIT["67 and comes down"];
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.04;D.background=new THREE.Color("#030303");const t0=performance.now(),cam=b.lines[0].cam;
 if(cam==="straw"||cam==="cut")return straw(D,env,b);
 passage(D,{right:.60,rr:.5,left:.60});const SL=group(D);slab(SL,0);SL.position.y=.20;rocks(D,[[.44,.06,.200,.05,.06,.2,3],[-.45,.04,.200,.05,.06,-.3,8]],1);
 // pale stones that do not belong in here: the last of them is dragged off to the right by two hands
 const pale=(h,w,d,sd)=>{const S=[box([0,h/2,0],[w-.02,h/2-.02,d-.02],.018,{k:.004})],R=rng(sd);for(let i=0;i<14;i++){const a=R()*6.283,r=.3+R()*.3,ex=Math.cos(a),ez=Math.sin(a),m=1/Math.max(Math.abs(ex)/w,Math.abs(ez)/d),bt=R()*R()*.05;S.push(ell([ex*(m+r-bt),h*(.15+.8*R()),ez*(m+r-bt)],[r,r,r],{op:-1,k:.004}));}
  const g=skinOf(field([{k:.001,s:S}],(X,Y,Z,q)=>Math.abs(q)>.02?0:.008*noise(X*9+sd,Y*9,Z*9)+.003*noise(X*40,Y*40+sd,Z*40)),{cell:.0075,pad:.02,ao:[.01,.03,.06],paint:(X,Y,Z,a,b_,c,oc)=>{const n=.5+.5*noise(X*20+sd,Y*20,Z*20);return mix(lin("#8E8064"),lin("#CDBFA0"),n*.6+.3).map(v=>v*(.3+.7*oc));}}),m=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.95});m.userData.kind="lime";return mesh(D,g,m);};
 const isL=cam==="look",S1=isL?null:pale(.60,.31,.24,4),S2=isL?null:pale(.36,.20,.2,9);
 const HL=isL?null:arms(D,{sR:[.52,.7,1.5],sL:[.10,.8,1.7],wR:[.45,.5,.9],wL:[.0,.6,.9],eR:[1,.3,.3],eL:[-.4,.5,1],dR:[-.4,0,-1],bR:[1,.2,0],dL:[.4,-.1,-1],bL:[-1,.2,0]},{skin:"#6A4632",ua:.29,fa:.26,cell:.006,grip:blendPose(POSE.flat,POSE.rest,.5),c:"#9A8F79"});
 // his lamp in his hand comes up from behind us on the left
 const LG=group(D),ol=oilLamp(LG,0,0,0);ol.rotation.y=2.2;const A=arms(D,{sL:[-.62,.45,1.5],wL:[-.3,.4,1.0],eL:[-1,-.4,.2],dL:[0,0,-1],bL:[0,-1,0]},{only:"L",wool:1,cell:.0055,grip:POSE.offer});A.hL.visible=false;const H_=hisHand(D,blendPose(POSE.offer,POSE.flat,.3),-1,{dirt:"#978C7A",dirtK:.5});
 const L=new THREE.PointLight("#FFD3A0",1.6,6,1.4);L.castShadow=true;L.shadow.mapSize.set(1024,1024);L.shadow.bias=-.0008;L.shadow.normalBias=.005;L.shadow.radius=4;L.shadow.camera.near=.05;D.add(L);const back=new THREE.PointLight("#FFC890",.5,5,1.4);back.position.set(.2,.95,2.6);D.add(back);
 // his breath on the cold stone: a dull patch that shrinks
 const fog=new THREE.Mesh(new THREE.PlaneGeometry(.42,.34),new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{k:{value:0}},vertexShader:"varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",fragmentShader:"uniform float k;varying vec2 u;void main(){float r=length(u);float a=smoothstep(k,k*.45,r)*step(.01,k);gl_FragColor=vec4(vec3(.52,.47,.40)*.32,a*.42);}"}));fog.position.set(.03,.66,T/2+.003);D.add(fog);
 const mo=motes(D,120,[0,.55,.8],[.5,.5,.7],{size:.0016,a:.4,v:[0,-.03,0]}),pf=isL?null:puff(D,()=>.3,[[361.4,120,.1,.5,.7],[LAST,160,-.3,.5,.5]],{k:.010,size:40});
 console.warn("face built",(performance.now()-t0).toFixed(0),"ms");
 const s1=track([[LAST-.75,[-.02,.44,0]],[LAST-.10,[.0,.44,-.05]],[LAST+1.35,[.78,.95,-.9]]]),s2=track([[360.4,[.26,.90,.2]],[360.95,[.26,.92,.2]],[362.2,[.9,1.5,-.6]]]);
 const lamp=track([[360.3,[-.34,.42,1.35]],[364.2,[-.33,.42,1.30]],[365.6,[-.26,.46,1.02]],[366.36,[-.24,.48,.94]],[367.25,[-.20,.72,.64]],[371.5,[-.20,.72,.64]]]),shake=t=>[.0022*noise(t*3.1,1),.0018*noise(t*3.7,5),0];
 return{scene:D,draw(s){const t=s.t,fl=1+.05*Math.sin(9*t)+.03*Math.sin(23*t);mo(t);
  if(isL){LG.position.set(-.27,.50,.72);}
  else{pf(t);const a=s1(t),c=s2(t);S1.position.set(a[0],0,a[1]);S1.rotation.y=a[2];S1.visible=t<LAST+1.36;S2.position.set(c[0],0,c[1]);S2.rotation.y=c[2];S2.visible=t<362.2;
   const on_=t<LAST+1.36;HL.show(on_);if(on_){const u=io((t-(LAST-1.2))/.9),wR=lp([.62,.45,1.30],[a[0]+.24,.44,a[1]+.33],u),wL=lp([.40,.60,1.40],[a[0]-.10,.52,a[1]+.36],u);HL.pose({sR:[a[0]+.45,.72,a[1]+.86],sL:[a[0]+.10,.80,a[1]+.90],wR,wL,eR:[1,.2,.3],eL:[-.5,.8,.6],dR:[-.55,-.05,-1],bR:[1,.25,-.4],dL:[.25,.10,-1],bL:[-.5,1,.1]});}
   const l=lamp(t),q=shake(t);LG.position.set(l[0]+q[0],l[1]+q[1],l[2]);}
  const p=LG.position,wr=[p.x-.02,p.y-.050,p.z+.115];H_.set(wr,[.12,.10,-1],[0,-1,.05]);H_.to(blendPose(POSE.offer,POSE.flat,.3));A.pose({sL:[p.x-.30,p.y-.02,p.z+.70],wL:wr,eL:[-.5,-1,.2],dL:[.12,.1,-1],bL:[0,-1,.05]});
  ol.flame.scale.set(1,.93+.07*Math.sin(17*t)*Math.sin(5*t),1);L.position.set(p.x+.05,p.y+.13,p.z+.03);L.intensity=1.6*fl;fog.material.uniforms.k.value=t<MIST?0:.9*Math.min(1,(t-MIST)/.18)*(1-io((t-MIST-.25)/1.0));
  const k=io((t-360.6)/6.6),c0=[.05,.70,3.05],c1=[.04,.66,1.42],P=isL?[.03,.66,1.42]:lp(c0,c1,k),f=dolly(P,P,[.0,lerp(.50,.66,k),0],[.0,lerp(.50,.66,k),0],isL?36:lerp(38,36,k),{...s,u:0},.002);
  return{focus:f-.15,ap:2.4,ex:1.6,grain:.03,vig:.45,bloom:.32,th:1.3,ao:.9,aoR:.08};}};}
// ---- shot 67
function straw(D,env,b){const t0=performance.now(),cut=b.lines[0].cam==="cut";
 const strawG=L=>{const S=[cone([0,0,0],[L,0,0],.00165,.00150,{k:.001})];for(const x of[.31,.67])S.push(ell([L*x,0,0],[.0045,.0024,.0024],{k:.003}));const g=skinOf(field([{k:.001,s:S}],(X,Y,Z,d)=>Math.abs(d)>.004?0:.00012*noise(X*8,Y*2600,Z*2600)),{cell:.00085,pad:.003,paint:(X,Y,Z,a,b_,c,oc)=>{const n=.5+.5*noise(X*14,Y*1400,Z*1400);return mix(lin("#B8903C"),lin("#EBCB78"),n);}}),m=new THREE.MeshPhysicalMaterial({vertexColors:true,roughness:.42,clearcoat:.25,clearcoatRoughness:.3});m.userData.plain=1;return mesh(D,g,m);};
 if(cut){passageCut(D);const SL=group(D);slab(SL,0);rocks(D,[[.44,.02,.200,.05,.08,.2,3],[-.45,.02,.200,.05,.06,-.3,8]],1);
  // the block above, cut open: the slot in it is empty, 1.83 m high. Our white strokes say that this is a drawing
  const st=x=>{const m=granite("#6A645C",.6);m.color.multiplyScalar(x);return m;};for(const s of[-1,1])mesh(D,new THREE.BoxGeometry(1.3,2.6,2.4).translate(-.0,1.22+1.3,s*(T/2+.03+1.2)),st(s>0?.9:.8));mesh(D,new THREE.BoxGeometry(1.3,.8,T+.06).translate(0,1.22+1.83+.4,0),st(.8));mesh(D,new THREE.BoxGeometry(.05,2.0,T+.06).translate(-.62,1.22+.95,0),st(.35));
  {const n=64,P=[];for(const s of[-1,1])for(let i=0;i<n;i++){const z=s*(T/2+.05+i*.075),y0=1.26;P.push(.655,y0,z,.655,y0+1.9,z+1.0*1);}const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(P,3));const l=new THREE.LineSegments(g,new THREE.LineBasicMaterial({color:"#D8D0C0",transparent:true,opacity:.16}));D.add(l);
   const o=new THREE.BufferGeometry();const e=T/2+.03;o.setAttribute("position",new THREE.Float32BufferAttribute([.657,1.22,-e,.657,3.05,-e,.657,3.05,-e,.657,3.05,e,.657,3.05,e,.657,1.22,e],3));D.add(new THREE.LineSegments(o,new THREE.LineBasicMaterial({color:"#F4EDDC",transparent:true,opacity:.75})));}
  const sw=strawG(1.05);sw.rotation.z=PI/2;sw.position.set(.30,1.225,.10);sw.scale.setScalar(1.6);const gapT=track([[UP-.02,.20],[UP+.60,1.10],[DN-.40,1.10],[DN,.20,"hit"]]);
  const L=new THREE.SpotLight("#FFD6A6",4.2,7,1.2,.5,.9);L.position.set(2.0,.42,1.5);L.target.position.set(0,1.2,-.1);L.castShadow=true;L.shadow.mapSize.set(2048,2048);L.shadow.normalBias=.006;L.shadow.bias=-.0006;D.add(L,L.target);const sl=new THREE.PointLight("#FFCE9A",1.2,3,1.3);sl.position.set(.2,.9,.55);D.add(sl);const oil=oilLamp(D,.2,0,.78);oil.rotation.y=.4;
  const pf=puff(D,()=>.25,[[UP,160,-.4,.6,.0],[DN,260,-.5,.7,.16]],{k:.016,size:46}),mo=motes(D,120,[0,1.3,.2],[.6,1.1,1.2],{size:.003,a:.4});console.warn("cut built",(performance.now()-t0).toFixed(0));
  return{scene:D,draw(s){const t=s.t;pf(t);mo(t);SL.position.y=gapT(t);sw.position.y=1.225;sw.visible=t<UP-.05;const sh=t>DN?.006*Math.exp(-(t-DN)*9)*Math.sin((t-DN)*70):0,f=dolly([3.6,1.22+sh,2.0],[3.5,1.24+sh,1.9],[0,1.34+sh,.02],[0,1.36+sh,.0],40,s,.0015);oil.flame.scale.set(1,.93+.07*Math.sin(17*t)*Math.sin(5*t),1);return{focus:f-.1,ap:1.6,ex:1.5,grain:.03,vig:.42,bloom:.3,th:1.3,ao:.9,aoR:.08};}};}
 // macro: the tiny gap runs across the top of the slab under the roof; the straw goes in from the left of the picture to the right
 const wallM=granite("#6A645C",.5,{specularIntensity:.45}),X0=.0;const slabF=(()=>{const R=rng(4),S=[box([.26,-.16,0],[.24,.155,.30],.004,{k:.001})];for(let i=0;i<9;i++)S.push(ell([.02+R()*.012,-.0+R()*.004-.002,-.2+R()*.4],[.006+R()*.008,.004+R()*.004,.006+R()*.012],{op:-1,k:.002}));return skinOf(field([{k:.001,s:S}],(X,Y,Z,d)=>Math.abs(d)>.004?0:.0006*noise(X*90,Y*90,Z*90)),{cell:.0036,pad:.006,paint:(X,Y,Z,a,b_,c,oc)=>{const n=.5+.5*noise(X*300,Y*300,Z*300),m=noise(X*120,Y*120,Z*120);let q=mix(lin("#4A4744"),lin("#8E7C72"),n*.55);if(m>.45)q=mix(q,lin("#1C1A18"),.7);if(m<-.5)q=mix(q,lin("#A8887A"),.5);return q.map(v=>v*(.35+.65*oc));}});})();
 const gm=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.52});gm.userData.kind="granite";mesh(D,slabF,gm,X0+.0,-.0045,0);const top=mesh(D,slabF.clone(),gm,X0+.004,.0065,0);top.rotation.x=PI;top.position.y=.0055;
 const dk=mesh(D,new THREE.BoxGeometry(.3,.02,.5),new THREE.MeshBasicMaterial({color:"#020202"}),X0+.30,.0,0);dk.castShadow=false;
 const L0=1.05,sw=strawG(L0),PN=pinch(.0032/1.17,1),H_=skinHand(D,{...PN},1,{skin:"#C2957A",palm:"#D3A78C",crease:"#5A3024",tip:"#B87058",scale:1.17,cell:.0013,wrist:.03,old:.5,dirt:"#978C7A",dirtK:.45}),A=arms(D,{sR:[-.45,.42,.30],wR:[-.12,.05,.05],eR:[-.3,-1,.2],dR:[1,0,0],bR:[0,1,0]},{only:"R",wool:1,cell:.0050,grip:POSE.rest});A.hR.visible=false;
 // four pushes; between them the fingers go back along the straw. at: how much of it is inside; fx: where the fingers are, left of the hole
 const ins=track([[PU[0]-.02,.03],[PU[0]+.50,.28],[PU[1],.28],[PU[1]+.50,.53],[PU[2],.53],[PU[2]+.50,.78],[PU[3],.78],[END,1.025,"hit"]]),near=-.022,far=-.272;
 const fx=track([[380.3,far-.06],[PU[0]-.25,far],[PU[0]-.02,far],[PU[0]+.50,near],[PU[0]+.54,near],[PU[1]-.03,far],[PU[1],far],[PU[1]+.50,near],[PU[1]+.54,near],[PU[2]-.03,far],[PU[2],far],[PU[2]+.50,near],[PU[2]+.54,near],[PU[3]-.03,far+.003],[PU[3],far+.003],[END,near,"hit"],[385.8,near]]);
 const grab=track([[PU[0]-.40,1],[PU[0]+.50,1],[PU[0]+.545,0],[PU[1]-.055,0],[PU[1]-.01,1],[PU[1]+.50,1],[PU[1]+.545,0],[PU[2]-.055,0],[PU[2]-.01,1],[PU[2]+.50,1],[PU[2]+.545,0],[PU[3]-.055,0],[PU[3]-.01,1]]);
 const OPN={f:PN.f.map((q,i)=>q.map((v,j)=>v-(i===0?[.10,.09,.05][j]:0))),th:[PN.th[0],PN.th[1]-.10,PN.th[2]*.8,PN.th[3]*.8],sp:PN.sp,nail:PN.nail},Fw=V(...PN.fwd),Nn=V(...PN.n),At=V(...PN.at);
 const q0=(()=>{const fwd=V(.93,-.18,-.10).normalize(),n=V(.05,.55,.85);n.addScaledVector(fwd,-n.dot(fwd)).normalize();const m1=new THREE.Matrix4().makeBasis(Fw.clone(),Nn.clone(),Fw.clone().cross(Nn)),m2=new THREE.Matrix4().makeBasis(fwd,n,fwd.clone().cross(n));return new THREE.Quaternion().setFromRotationMatrix(m2.multiply(m1.transpose()));})();
 const key=new THREE.SpotLight("#FFD9B0",2.6,3,.9,.6,1.2);key.position.set(-.35,-.10,.75);key.target.position.set(-.06,0,0);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0004;key.shadow.normalBias=.0014;key.shadow.radius=5;key.shadow.camera.near=.08;D.add(key,key.target);const rm=new THREE.PointLight("#FFC890",.10,1.2,1.4);rm.position.set(-.10,.22,-.22);D.add(rm);const co=new THREE.DirectionalLight("#9DB4CC",.25);co.position.set(.3,1,.8);D.add(co);
 const mo=motes(D,40,[-.08,.02,.05],[.2,.12,.12],{size:.0006,a:.5,v:[0,-.006,0]});console.warn("straw built",(performance.now()-t0).toFixed(0),"ms; pinch",PN.cost.toFixed(3));const v=V();
 return{scene:D,draw(s){const t=s.t;mo(t);const show=t>380.35,i=ins(t),x=fx(t),come=io((t-380.4)/.8),lift=(1-come)*.10,g=grab(t);sw.visible=show;sw.position.set(i-L0,-.0+lift*.55,0);sw.rotation.z=lift*-.35;
  const yy=lift*.55+(x-(i-L0))*Math.sin(lift*-.35)*0;H_.visible=show;A.show(show);A.hR.visible=false;if(show){const side=(1-g)*.0016;H_.quaternion.copy(q0);const at=At.clone().multiplyScalar(1.17).applyQuaternion(q0);H_.position.set(x-at.x,yy-at.y,side-at.z);H_.to(blendPose(OPN,{...PN},g));
   const d=V(0,1,0).applyQuaternion(q0),w=[H_.position.x,H_.position.y,H_.position.z];A.pose({sR:[w[0]-.46,w[1]+.16,w[2]+.26],wR:w,eR:[-.2,-1,.3],dR:[d.x,d.y,d.z],bR:[0,1,0]});A.hR.visible=false;}
  key.intensity=2.6*(1+.03*Math.sin(9*t)+.02*Math.sin(23*t));const f=dolly([-.075,.060,.62],[-.070,.058,.60],[-.075,.002,0],[-.070,.002,0],24,s,.001);v.set(-.10,.052,0).project(CAM_);
  return{focus:f-.01,ap:6,ex:1.45,grain:.03,vig:.42,bloom:.3,th:1.4,ao:.8,aoR:.012,at:{three:[(v.x*.5+.5)*1920,(.5-v.y*.5)*1080,1]}};}};}
