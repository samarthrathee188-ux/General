// The people. Faceless figures, solved with two-bone IK so feet stay planted and hands reach.
import {THREE,PI,TAU,clamp,lerp,ease,V,noise,mat,mesh,group,loft,gentleman} from "/kit.js";
const HEAD=[[-.132,0,0,.055],[-.126,.045,.046,.055],[-.105,.07,.068,.045],[-.065,.1,.086,.02],[-.012,.116,.1,.007],[.04,.122,.104,0],[.08,.115,.1,-.004],[.117,.093,.086,-.006],[.15,.03,.03,-.008],[.153,0,0,-.008]];
const rowAt=y=>{for(let i=1;i<HEAD.length;i++)if(y<=HEAD[i][0]){const a=HEAD[i-1],b=HEAD[i],k=(y-a[0])/(b[0]-a[0]);return[lerp(a[1],b[1],k),lerp(a[2],b[2],k),lerp(a[3],b[3],k)];}return[0,0,0];};
// hair and beards are a second skin over the skull, raised only where hair grows
export function shell(head,m,y0,y1,grow){const n=48,rows=34,p=[],ix=[];for(let j=0;j<=rows;j++){const y=lerp(y0,y1,j/rows),[rx,rz,ox]=rowAt(y);for(let i=0;i<n;i++){const a=TAU*i/n,c=Math.cos(a),s=Math.sin(a),g=grow(c,s,y),k=lerp(.93,1.0,clamp(g*3))+g*.17+ (g>0?noise(c*9,s*9,y*60)*.018:0);p.push(ox+rx*c*k,y+(g<0?0:0)+(y<-.07?-g*.26*S(-.07,-.125,y):0)+(y>.13?g*.014:0),rz*s*k);if(j){const o=(j-1)*n+i,q=(j-1)*n+(i+1)%n;ix.push(o,o+n,q,q,o+n,q+n);}}}const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(p,3));g.setIndex(ix);g.computeVertexNormals();return mesh(head,g,m);}
const S=(a,b,x)=>{const u=clamp((x-a)/(b-a));return u*u*(3-2*u);};
export const LOOK={
 king:{coat:"#4A3A2C",vest:"#7A3B2E",trouser:"#3A3733",hair:"#8A6A42",beard:1,hat:1},
 lent:{coat:"#26302C",vest:"#6E5A34",trouser:"#2A2C2E",hair:"#8E8A84",beard:0,side:1},
 roberts:{coat:"#5A4632",vest:"#3C4A44",trouser:"#33302C",hair:"#3A2A1E",beard:.8},
 harpending:{coat:"#1E2230",vest:"#8E1A20",trouser:"#22242C",hair:"#17120F",beard:0},
 dodge:{coat:"#1E2B40",vest:"#28344A",trouser:"#20242E",hair:"#5A4632",beard:0,tache:1,brass:1},
 tiffany:{coat:"#141416",vest:"#1E1E22",trouser:"#1A1A1C",hair:"#8F8A82",beard:1},
 duncan:{coat:"#33302E",vest:"#5C2A24",trouser:"#2A2826",hair:"#6E6258",bald:1,side:1},
 barlow:{coat:"#2C2430",vest:"#3E3A34",trouser:"#242226",hair:"#4A3828",beard:0,tache:1},
 belmont:{coat:"#1C2420",vest:"#7A6A44",trouser:"#20221F",hair:"#2A201A",side:1},
 seligman:{coat:"#3A2E26",vest:"#2E3630",trouser:"#2A2622",hair:"#7C746A",beard:.9},
 ralston:{coat:"#17191F",vest:"#4A3E2C",trouser:"#1A1B20",hair:"#5E3E22",beard:1},
 arnold:{coat:"#6A4E30",vest:"#3A3028",trouser:"#40382E",hair:"#2E2018",tache:1,beard:.35,hat:1,hatC:"#4E3A26",band:"#1A1512"},
 slack:{coat:"#3E4A54",vest:"#4A4034",trouser:"#383430",hair:"#5A5048",beard:1,hat:1,hatC:"#2E2A26",band:"#4A4238"},
 janin:{coat:"#3E3428",vest:"#54603E",trouser:"#33302A",hair:"#1E1712",tache:1,beard:.0},
 reid:{coat:"#4C4A48",vest:"#22201E",trouser:"#2E2C2A",hair:"#74685A",bald:1,specs:1},
 colton:{coat:"#38403A",vest:"#6A4A2C",trouser:"#34322E",hair:"#6E4628",beard:1,hat:1,hatC:"#3A342C"},
 cooper:{coat:"#5E5648",vest:"#2A2A2C",trouser:"#3A3632",hair:"#3C2C20",specs:1,side:1},
 sailor:{coat:"#1C2C48",vest:"#D9CFBB",trouser:"#22304A",hair:"#6A4A2C",beard:.7,cap:1},
 sailor2:{coat:"#22344E",vest:"#B9C4CC",trouser:"#1E2A40",hair:"#2A1E16",beard:0,cap:1},
 man:{coat:"#2E2A28",vest:"#4A3E34",trouser:"#2A2826",hair:"#3A2E26",tache:1,hat:1},
 man2:{coat:"#3C3630",vest:"#5A2C26",trouser:"#302C2A",hair:"#5A4A3A",beard:.8,hat:1,hatC:"#1E1A18"},
 jeweller:{coat:"#2A2A30",vest:"#5A5044",trouser:"#26262A",hair:"#B4AA9C",bald:1,specs:1},
 blind:{coat:"#4E463A",vest:"#6A4A2C",trouser:"#3A362E",hair:"#4A3626",blind:1}};
export function person(parent,name,x=0,z=0,ry=0,o={}){
  const L={...LOOK[name],...o},m=gentleman(parent,{coat:L.coat,vest:L.vest,trouser:L.trouser,hat:L.hatC,band:L.band});m.root.position.set(x,o.y||0,z);m.root.rotation.y=ry;m.name=name;m.L=L;
  m.hatGroup.visible=!!L.hat;const hm=mat(L.hair||"#3A2A1E",.95),skin=m.head.children[0].material;skin.color.set("#D9C9B2");skin.roughness=.62;
  // a nose and a brow, so light has something to land on
  const nose=mesh(m.head,new THREE.SphereGeometry(1,16,12),skin,.122,-.018,0);nose.scale.set(.020,.027,.015);nose.rotation.z=.25;
  const brow=mesh(m.head,new THREE.CapsuleGeometry(.010,.085,4,10),skin,.112,.028,0);brow.rotation.x=PI/2;
  if(L.nohair);else if(!L.bald)shell(m.head,hm,-.10,.153,(c,s,y)=>S(.045,.085,y+(-c)*.075+Math.abs(s)*.028)*(c>.55&&y<.075?0:1));
  else shell(m.head,hm,-.10,.06,(c,s,y)=>S(.15,-.25,c)*S(-.10,-.05,y)*S(.055,.02,y));
  if(L.beard)shell(m.head,hm,-.13,.045,(c,s,y)=>{const top=lerp(.035,-.068,S(.15,.80,c));return S(-.22,.10,c)*S(top,top-.030,y)*L.beard*(1.0+.5*S(-.06,-.12,y));});
  if(L.side)shell(m.head,hm,-.10,.03,(c,s,y)=>S(.62,.98,Math.abs(s))*S(-.115,-.06,y)*S(.03,.0,y)*.62);
  if(L.tache||L.beard>.5){for(const s of[-1,1]){const q=mesh(m.head,new THREE.CapsuleGeometry(.0115,.030,6,10),hm,.111,-.043,s*.019);q.rotation.set(PI/2+s*.20,0,0);const e=mesh(m.head,new THREE.CapsuleGeometry(.0075,.020,6,10),hm,.103,-.046,s*.046);e.rotation.set(PI/2-s*.30,0,0);}}
  if(L.specs){const w=mat("#C99A4B",.35,.8);for(const s of[-1,1]){const q=mesh(m.head,new THREE.TorusGeometry(.021,.0025,8,24),w,.132,.004,s*.030);q.rotation.y=PI/2;const t=mesh(m.head,new THREE.CylinderGeometry(.002,.002,.11,6),w,.080,.006,s*.082);t.rotation.set(0,s*.5,PI/2);}}
  if(L.cap){const c=mat("#141C2C",.9);mesh(m.head,loft([[.055,.128,.112],[.095,.130,.114],[.10,.155,.142],[.128,.158,.146],[.142,.12,.11],[.146,0,0]],36),c);mesh(m.head,loft([[.052,0,0,.09],[.050,.055,.085,.09],[.060,.055,.085,.09],[.062,0,0,.09]],24),mat("#0C0C0E",.35));}
  if(L.blind){const b=mat("#D8CDB8",.95);mesh(m.head,loft([[-.026,.112,.098,.008],[-.022,.124,.106,.010],[.024,.130,.111,.008],[.030,.118,.104,.006]],40),b);for(const s of[-1,1]){const t=mesh(m.head,new THREE.BoxGeometry(.012,.12,.03),b,-.135,-.05,s*.018);t.rotation.set(s*.18,0,-.25);}}
  // what he is made of: without this dress() gives a man the texture of rough stone
  m.hatGroup.traverse(q=>{if(q.isMesh&&q.material.metalness<.2)q.material.userData.kind="felt";});m.root.traverse(q=>{const k=q.material;if(!q.isMesh||!k?.isMeshStandardMaterial||k.userData.kind)return;k.userData.kind=k===skin?"skin":k===hm?"hair":k.metalness>=.2?"metal":k.roughness<.5?undefined:"cloth";if(k.roughness<.5&&k.metalness<.2)k.userData.plain=1;});
  stand(m,0);return m;}
// two-bone solver in the parent's frame. sgn +1 elbows, -1 knees
function ik(root,child,L1,L2,T,pole,sgn){const Sx=root.position,d=T.clone().sub(Sx),M_=L1+L2-.002,l_=d.length(),D=sgn<0&&l_>M_-.02?M_-.02*Math.exp(-(l_-M_+.02)/.02):clamp(l_,.06,M_),u=d.normalize(),a=(L1*L1-L2*L2+D*D)/(2*D),h=Math.sqrt(Math.max(0,L1*L1-a*a));
  const pv=pole.clone().addScaledVector(u,-pole.dot(u)).normalize(),E=Sx.clone().addScaledVector(u,a).addScaledVector(pv,h),y=Sx.clone().sub(E).normalize(),W=Sx.clone().addScaledVector(u,D),f=W.sub(E).normalize();
  let X=f.clone().addScaledVector(y,-f.dot(y));if(X.lengthSq()<1e-6)X=pv.clone().negate();X.normalize().multiplyScalar(sgn);const Z=X.clone().cross(y);root.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X,y,Z));child.rotation.set(0,0,sgn*Math.acos(clamp(-f.dot(y),-1,1)));}
const Q=new THREE.Quaternion();
export function leg(m,l,x,y,z,pitch=0){const T=V(x,y+.085,z).sub(m.hips.position);T.applyQuaternion(Q.copy(m.hips.quaternion).invert());ik(l.hip,l.knee,.43,.415,T,V(1,.05,l.s*.12),-1);Q.copy(m.hips.quaternion).multiply(l.hip.quaternion).multiply(l.knee.quaternion).invert();l.foot.quaternion.copy(Q).multiply(new THREE.Quaternion().setFromAxisAngle(V(0,0,1),pitch));}
// hand target in the figure's own frame (metres, +x is in front of him)
export function hand(m,l,x,y,z,out=.35){m.root.updateMatrixWorld(true);const T=m.root.localToWorld(V(x,y,z));m.spine.worldToLocal(T);ik(l.arm,l.elbow,.30,.33,T,V(-.55,-.75,l.s*out),1);}
export function stand(m,t=0,o={}){const s=(m.root.position.x*7+m.root.position.z*3)%6,b=Math.sin(t*1.5+s);m.hips.position.set(.012*Math.sin(t*.4+s),(o.y??.925)+.003*b,.012*Math.sin(t*.31+s));m.hips.rotation.set(0,0,0);m.spine.rotation.set(o.sway||0,o.twist||0,-(o.lean||0)-.012-.008*b);
  leg(m,m.left,.03,0,-.12);leg(m,m.right,-.05,0,.12);
  if(o.arms!==0){m.left.arm.rotation.set(.10,0,.06+.02*b);m.left.elbow.rotation.set(0,0,.28);m.right.arm.rotation.set(-.10,0,.02-.02*b);m.right.elbow.rotation.set(0,0,.34);}
  head(m,(o.look||0)+.05*Math.sin(t*.5+s),(o.nod||0)+.02*Math.sin(t*.8+s));}
// Poses a, then b, and leaves the figure k of the way between them, so a walk can settle into a stand without a snap.
export function blend(m,k,a,b){a();if(k<=0)return;const S=[];m.root.traverse(o=>{if(o!==m.root)S.push([o,o.position.clone(),o.quaternion.clone()]);});b();if(k>=1)return;for(const[o,p,q]of S){o.position.lerpVectors(p,o.position.clone(),k);o.quaternion.copy(q.clone().slerp(o.quaternion,k));}}
export function head(m,yaw,nod,tilt=0){m.head.rotation.set(tilt,yaw,-nod);}
export function sit(m,t=0,o={}){const s=(m.root.position.x*5+m.root.position.z*9)%6,b=Math.sin(t*1.4+s);m.hips.position.set(0,(o.seat??.47)+.06,0);m.hips.rotation.set(0,0,0);m.spine.rotation.set(0,o.twist||0,-(o.lean??.10)-.01*b);leg(m,m.left,.44,0,-.13);leg(m,m.right,.40,0,.14);
  if(o.arms!==0){const y=(o.table??.76)+.05;hand(m,m.left,.40,y,-.17);hand(m,m.right,.38,y,.16);}head(m,(o.look||0)+.07*Math.sin(t*.45+s),(o.nod??.12)+.02*b);}
// planted-foot walk: v metres per second along +x of the figure
export function walk(m,t,v=1.15,o={}){const T=o.T||1.12,st=.6,L=v*T*st,ph=t/T;const f=(l,k)=>{const p=((ph+k)%1+1)%1;if(p<st){const u=p/st;leg(m,l,L*(.5-u),u>.8?.05*((u-.8)/.2):0,l.s*.075,u>.8?-.5*((u-.8)/.2):0);}else{const u=(p-st)/(1-st),e=u*u*(3-2*u);leg(m,l,L*(-.5+e),.05*(1-u)+.09*Math.sin(PI*u),l.s*.075,-.5*(1-u)*(1-u)+.22*Math.sin(PI*u)*u);}};
  m.hips.position.set(0,.895+.018*Math.cos(4*PI*ph+.6),.018*Math.sin(TAU*ph));m.hips.rotation.set(0,.07*Math.sin(TAU*ph),0);m.spine.rotation.set(0,-.10*Math.sin(TAU*ph),-(o.lean??.07));f(m.left,0);f(m.right,.5);
  const a=.42*Math.min(1,v);m.left.arm.rotation.set(.08,0,-a*Math.cos(TAU*ph+.2));m.left.elbow.rotation.set(0,0,.35+.15*Math.cos(TAU*ph));m.right.arm.rotation.set(-.08,0,a*Math.cos(TAU*ph+.2));m.right.elbow.rotation.set(0,0,.35-.15*Math.cos(TAU*ph));head(m,o.look||0,o.nod??.05);}
// k 0 standing .. 1 down on his haunches, looking at the ground in front
export function crouch(m,k,t=0,o={}){const b=Math.sin(t*1.5);m.hips.position.set(lerp(0,-.10,k),lerp(.925,.40,k)+.003*b,0);m.hips.rotation.set(0,0,0);m.spine.rotation.set(0,o.twist||0,-lerp(.03,o.lean??.62,k)-.01*b);leg(m,m.left,lerp(.03,.20,k),0,-.13);const h=lerp(0,.10,k);leg(m,m.right,lerp(-.05,-.20,k),h,.15,-.75*k);
  if(o.arms!==0){hand(m,m.left,lerp(.12,.36,k),lerp(.62,.50,k),-.20);hand(m,m.right,lerp(.10,.42,k),lerp(.62,.42,k),.17);}head(m,o.look||0,lerp(.05,o.nod??.18,k));}
