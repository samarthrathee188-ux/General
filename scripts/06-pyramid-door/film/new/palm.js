// A hand grown on its bones. Own frame, metres: wrist at 0, fingers along +y, back of the hand +z, thumb at -x*s (s=1 right, -1 left).
import {THREE,V,clamp,lerp,noise} from "/kit.js";
import {ell,cone,box,half,tube,curve,field,skinOf,lin,mix} from "/film/clay.js";
const MCP=[[-.0275,.091,.001],[-.0060,.0955,.003],[.0150,.0905,.002],[.0335,.080,-.001]],LEN=[[.042,.0255,.0185],[.0465,.030,.0195],[.0430,.028,.0195],[.0330,.0195,.0170]],RAD=[[.0102,.0091,.0079,.0066],[.0104,.0093,.0081,.0068],[.0098,.0088,.0077,.0064],[.0086,.0077,.0068,.0057]];
// p: {f:[[mcp,pip,dip]x4] radians, sp:[4] spread, th:[swing,lift,b1,b2] thumb: swing 0 beside the palm .. 1.2 across it, thin:1, press:{n,h}}
export function bones(p,s){const F=[0,1,2,3].map(i=>{const[a,b,c]=p.f[i],sp=(p.sp?.[i]??[-.10,-.02,.06,.16][i]);let q=[...MCP[i]],A=0;const J=[q],ax=Math.sin(sp),cy=Math.cos(sp);[a,b,c].forEach((e,k)=>{A+=e;const L=LEN[i][k]*(p.len||1),d=[ax*Math.cos(A)*.9,cy*Math.cos(A),-Math.sin(A)];q=[q[0]+d[0]*L,q[1]+d[1]*L,q[2]+d[2]*L];J.push(q);});return J;});
 const[sw,li,b1,b2]=p.th||[.35,.35,.15,.2];const c=[-.0215,.020,-.006],T=[c];let q=c;const dir=(sw,li)=>{const x=-Math.cos(li)*Math.sin(.95-sw*.55),y=Math.cos(li)*Math.cos(.95-sw*.55),z=-Math.sin(li);return[x,y,z];};
 let d=new THREE.Vector3(...dir(sw,li)),ax=new THREE.Vector3(.35,.25,-1).lerp(new THREE.Vector3(1,.2,-.25),sw).normalize().negate();[[.044,0],[.032,b1],[.0235,b2]].forEach(([L,a])=>{d.applyAxisAngle(ax,-a);q=[q[0]+d.x*L,q[1]+d.y*L,q[2]+d.z*L];T.push(q);});
 const m=v=>[v[0]*s,v[1],v[2]];return{F:F.map(J=>J.map(m)),T:T.map(m),s};}
const up=(a,b)=>{ // dorsal direction of a bone: perpendicular to it, away from the palm
 const d=new THREE.Vector3(b[0]-a[0],b[1]-a[1],b[2]-a[2]).normalize(),z=new THREE.Vector3(0,0,1),r=z.addScaledVector(d,-z.dot(d));if(r.lengthSq()<.02)r.set(0,1,0).addScaledVector(d,-d.y);return r.normalize();};
export function handField(p,s=1,o={}){const B=bones(p,s),t=o.thin??1,G=[],nails=[];const m=v=>[v[0]*s,v[1],v[2]];
 const dors=(J,i)=>{const a=new THREE.Vector3(...J[i]),b=new THREE.Vector3(...J[i+1]),d=b.clone().sub(a).normalize();let x=new THREE.Vector3(1,0,0);x.addScaledVector(d,-x.dot(d)).normalize();const z=x.clone().cross(d).normalize();return{d,x,z};};
 B.F.forEach((J,i)=>{const r=RAD[i].map(v=>v*lerp(1,t,.9)),S=[];for(let k=0;k<3;k++)S.push(cone(J[k],J[k+1],r[k],r[k+1],{k:.0035}));
  for(let k=1;k<3;k++){const f=dors(J,k-1),g=dors(J,k),z=f.z.clone().add(g.z).normalize(),c=J[k];S.push(ell([c[0]+z.x*r[k]*.16,c[1]+z.y*r[k]*.16,c[2]+z.z*r[k]*.16],[r[k]*1.10,r[k]*1.15,r[k]*1.02],{k:.004,m:new THREE.Matrix4().makeBasis(g.x,g.d,g.z)}));
   const e=[c[0]-z.x*r[k]*1.04,c[1]-z.y*r[k]*1.04,c[2]-z.z*r[k]*1.04];S.push(tube([[e[0]-g.x.x*.009,e[1]-g.x.y*.009,e[2]-g.x.z*.009],[e[0]+g.x.x*.009,e[1]+g.x.y*.009,e[2]+g.x.z*.009]],.0007,{op:-1,k:.0022}));}
  // pads on the palm side of each bone, fuller at the tip
  for(let k=0;k<3;k++){const f=dors(J,k),a=J[k],b=J[k+1],u=k===2?.72:.52,q=r[k+1]*(k===2?.34:.22);S.push(ell([lerp(a[0],b[0],u)-f.z.x*q,lerp(a[1],b[1],u)-f.z.y*q,lerp(a[2],b[2],u)-f.z.z*q],[r[k]*.90,LEN[i][k]*(k===2?.52:.40),r[k]*.86],{k:.004,m:new THREE.Matrix4().makeBasis(f.x,f.d,f.z)}));}
  const f=dors(J,2),b=J[3],a=J[2],w=r[3];const nc=[lerp(a[0],b[0],.90)+f.z.x*w*.80,lerp(a[1],b[1],.90)+f.z.y*w*.80,lerp(a[2],b[2],.90)+f.z.z*w*.80];nails.push([nc,f,w]);S.push(ell(nc,[w*.80,w*1.12,w*.36],{k:.0006,m:new THREE.Matrix4().makeBasis(f.x,f.d,f.z.clone().addScaledVector(f.d,.05).normalize())}));
  G.push({k:.0012,s:S});});
 // thumb
 {const J=B.T,r=[.0145,.0122,.0104,.0080].map(v=>v*lerp(1,t,.8)),S=[cone(J[0],J[1],r[0],r[1],{k:.004}),cone(J[1],J[2],r[1]*.96,r[2],{k:.004}),cone(J[2],J[3],r[2],r[3],{k:.004})];const f=dors(J,2),d=f.d;let z=new THREE.Vector3(-.55*s,.1,.75);z.addScaledVector(d,-z.dot(d)).normalize();if(p.nail)z=new THREE.Vector3(...p.nail).addScaledVector(d,-new THREE.Vector3(...p.nail).dot(d)).normalize();const x=d.clone().cross(z).normalize();S.push(ell(J[2],[r[2]*1.12,r[2]*1.12,r[2]*1.12],{k:.004}));const pc=J[2].map((v,i)=>lerp(v,J[3][i],.62)-[z.x,z.y,z.z][i]*r[3]*.35);S.push(ell(pc,[r[2]*.98,.0145,r[2]*.80],{k:.004,m:new THREE.Matrix4().makeBasis(x,d,z)}));const nc=J[2].map((v,i)=>lerp(v,J[3][i],.86)+[z.x,z.y,z.z][i]*r[3]*.86);nails.push([nc,{x,d,z},r[3]*1.1]);S.push(ell(nc,[r[3]*.86,r[3]*1.12,r[3]*.32],{k:.0006,m:new THREE.Matrix4().makeBasis(x,d,z)}));G.push({k:.0016,s:S});}
 // palm, heel, the two pads, the hollow, knuckles, tendons, wrist
 const cup=p.cup||0,S=[box(m([.002,.050,.001]),[.0275,.034,.0025],.0085,{k:.006}),cone(m([-.022,.078,0]),m([.029,.070,-.002]),.0112,.0098,{k:.008}),ell(m([-.0205,.040,-.0095-.004*cup]),[.0165,.0285,.0130],{k:.010,rot:[0,0,-.32*-s]}),ell(m([.0235,.036,-.0085-.003*cup]),[.0125,.0310,.0115],{k:.010,rot:[0,0,.10*s]}),
  cone(B.T[0],B.T[1],.0140,.0115,{k:.014}),ell(m([.002,.058,-.0235]),[.0165,.0235,.0125],{op:-1,k:.012})];
 MCP.forEach((q,i)=>{const M=m(q);S.push(ell([M[0],M[1]-.003,M[2]-.0085],[.0100,.0100,.0070],{k:.007}));S.push(ell([M[0],M[1]-.002,M[2]+.0045],[.0078,.0090,.0072],{k:.007}));S.push(cone(M,B.F[i][1],RAD[i][0],RAD[i][1],{k:.010}));S.push(tube(curve([m([lerp(-.006,.010,i/3),.004,.0100]),m([q[0]*.62,.046,.0112]),[M[0],M[1]-.010,M[2]+.0088]],8),.0014+.0006*(o.old||0),{k:.0065}));});
 for(const c of(o.veins===0?[]:[[[.010,-.02,.0125],[.014,.02,.0125],[.022,.048,.0118],[.0245,.070,.0100]],[[-.014,.012,.0118],[-.012,.036,.0122],[.002,.058,.0122],[.0045,.080,.0115]]]))S.push(tube(curve(c.map(m),10),.0010,{k:.0042}));
 // creases of the palm, drawn from above so that they always lie on the skin
 const CR=[[[-.034,.072],[-.014,.064],[-.0045,.042],[-.006,.014]],[[-.034,.073],[-.008,.066],[.012,.056],[.027,.043]],[[.038,.064],[.018,.073],[-.002,.081],[-.012,.092]]].map(c=>curve(c.map(q=>m([q[0],q[1],0])),9));
 const wr=o.wrist??.06;S.push(cone(m([.001,.030,.000]),m([0,-.018,0]),.0290,.0245,{k:.016,sq:[0,0,1,.66]}));S.push(cone(m([0,-.012,0]),[0,-wr,0],.0245,.0265,{k:.014,sq:[0,0,1,.74]}));S.push(ell(m([.0155,-.020,.0085]),[.0080,.0140,.0070],{k:.018}));for(const x of[-.004,.004])S.push(cone(m([x,.018,-.013]),m([x*.8,-wr,-.0185]),.0028,.0030,{k:.009}));
 G.push({k:.0085,s:S});
 for(const q of o.cut||[])G.push(q);
 const seg=(P,x,y)=>{let D=1;for(let i=1;i<P.length;i++){const A=P[i-1],C=P[i],bx=C[0]-A[0],by=C[1]-A[1],L=bx*bx+by*by,t=clamp(((x-A[0])*bx+(y-A[1])*by)/L);D=Math.min(D,Math.hypot(x-A[0]-bx*t,y-A[1]-by*t));}return D;};
 const crease=(x,y,z)=>{if(z>-.004||y<.008||y>.098||(p.f[0][0]+p.f[1][0]>1.6))return 0;let d=1;for(const c of CR)d=Math.min(d,seg(c,x,y));return clamp(1-d/.0032)**2;};
 return{F:field(G,(x,y,z,d)=>{if(d>.004||d<-.004)return 0;const c=crease(x,y,z);return-.0013*c+.00022*noise(x*300,y*300,z*300);}),B,nails,crease};}
// tone: skin colour as light brown to dark; the palm is paler and pinker, joints and creases darker, tips warm
export function handPaint(H,o={}){const base=lin(o.skin||"#C08E68"),pal=lin(o.palm||"#D9A98A"),dark=lin(o.crease||"#5A2E1C"),nail=lin(o.nail||"#D8AE97"),warm=lin(o.tip||"#B8674C"),dirt=o.dirt?lin(o.dirt):null;const J=[];H.B.F.forEach(f=>{J.push(f[1],f[2]);});J.push(H.B.T[2]);const T=[...H.B.F.map(f=>f[3]),H.B.T[3]];
 return(x,y,z,a,b,c,oc)=>{const n=noise(x*160,y*160,z*160)*.5+noise(x*420+3,y*420,z*420)*.5;let q=mix(base,pal,clamp(.5-c*1.1-(y<0?.3:0))*.85);let j=0;for(const p of J){const d=Math.hypot(x-p[0],y-p[1],z-p[2]);j=Math.max(j,clamp(1-(d-.006)/.008));}q=mix(q,dark,j*.16*clamp(.5+c));let t=0;for(const p of T){const d=Math.hypot(x-p[0],y-p[1],z-p[2]);t=Math.max(t,clamp(1-d/.017));}q=mix(q,warm,t*.30);
  {const cr=c<0?H.crease(x,y,z):0;q=mix(q,dark,cr*.42);}
  let nn=0;for(const[p,f,w]of H.nails){const dx=x-p[0],dy=y-p[1],dz=z-p[2],u=(dx*f.x.x+dy*f.x.y+dz*f.x.z)/(w*.80),v=(dx*f.d.x+dy*f.d.y+dz*f.d.z)/(w*1.12),h=dx*f.z.x+dy*f.z.y+dz*f.z.z,r=u*u+v*v;if(h>-w*.1&&r<1.25){const e=clamp((1.02-r)*7);if(r>.86&&r<1.25)q=mix(q,dark,.38);nn=Math.max(nn,e);if(e>0)q=mix(q,v>.70?lin("#E6D2BC"):nail,e*.8);}}
  const k=1+.10*n;q=[q[0]*k,q[1]*k,q[2]*k];const A=clamp(oc*1.12);q=mix(mix(q,dark,.62),q,.15+.85*A);if(dirt){const g=clamp(noise(x*60,y*60,z*60)*1.2+.25+(1-A)*1.0);q=mix(q,dirt,g*(o.dirtK??.35)*(1-nn*.5));}return q;};}
export const POSE={flat:{f:[[.06,.08,.05],[.05,.08,.05],[.06,.10,.05],[.10,.12,.06]],th:[.25,.25,.10,.12]},
 rest:{f:[[.35,.45,.25],[.42,.52,.28],[.48,.55,.30],[.52,.55,.30]],th:[.45,.55,.25,.30],cup:.6},
 offer:{f:[[.18,.24,.14],[.20,.28,.16],[.26,.34,.18],[.32,.40,.20]],th:[.15,.55,.10,.15],sp:[-.16,-.03,.08,.22],cup:.8},
 fist:{f:[[1.35,1.60,1.0],[1.40,1.62,1.0],[1.42,1.62,1.0],[1.42,1.58,1.0]],th:[1.15,.75,.5,.85],sp:[-.02,0,.02,.04]},
 grip:{f:[[1.00,1.02,.62],[1.04,1.06,.62],[1.08,1.08,.62],[1.12,1.08,.6]],th:[1.0,.75,.25,.45],sp:[-.05,0,.03,.08]}};
export const blendPose=(a,b,k)=>({f:a.f.map((q,i)=>q.map((v,j)=>lerp(v,b.f[i][j],k))),th:(a.th).map((v,j)=>lerp(v,b.th[j],k)),sp:[0,1,2,3].map(i=>lerp(a.sp?.[i]??[-.10,-.02,.06,.16][i],b.sp?.[i]??[-.10,-.02,.06,.16][i],k)),cup:lerp(a.cup||0,b.cup||0,k)});
// the bones of a pose, for carrying a hand that has been found once (bind, carry in clay.js)
export function handBones(p,s=1){const B=bones(p,s),L=[{a:[0,-.06,0],b:[0,.030,0],r:.02,nb:[]}],P=[1,2,3,4].map((_,i)=>L.push({a:[0,.02,0],b:B.F[i][0],r:.010,nb:[]})-1);B.F.forEach((J,i)=>{const k=L.length;for(let j=0;j<3;j++)L.push({a:J[j],b:J[j+1],r:.008,nb:[]});L[k].nb=[P[i],k+1];L[k+1].nb=[k,k+2];L[k+2].nb=[k+1];L[P[i]].nb=[0,k,...P.filter(q=>Math.abs(q-P[i])===1)];});const t=L.length;for(let j=0;j<3;j++)L.push({a:B.T[j],b:B.T[j+1],r:.011,nb:[]});L[t].nb=[t+1,P[0],0];L[t+1].nb=[t,t+2];L[t+2].nb=[t+1];L[0].nb=[...P,t];return L;}
