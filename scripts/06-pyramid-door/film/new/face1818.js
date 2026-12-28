// Heads of 1818, sculpted: skull, brow, sockets, lids, nose, lips, ears, one skin. Faces +x, y up, z to HIS LEFT (camera right when he looks at us). Metres, centre between the ears.
import {THREE,V,clamp,lerp,noise,rng,mat,mesh,group} from "/kit.js";
import {ell,cone,box,half,tube,curve,field,skinOf,flesh,lin,mix} from "/film/clay.js";
const S=(a,b,x)=>{const u=clamp((x-a)/(b-a));return u*u*(3-2*u);};
export const FACE={
 // heavy lids, straight long nose, broad cheekbones: the portrait in pages.md, 6
 belzoni:{skin:"#C98F6B",dark:"#5E2C1C",red:"#B0543C",stub:"#4A3428",hair:"#1D1511",iris:["#6A4A2C","#3E2816","#1A100A"],w:1.03,jaw:1.08,cheek:1.0,brow:1.15,nose:[1.06,1.02,1.05],lip:1.0,lid:.50,bag:.9,age:.5,chin:1.05},
 argian:{skin:"#7A4A30",dark:"#2A130C",red:"#7E3A26",stub:"#20140E",hair:"#120C0A",iris:["#4A2E1A","#2A180E","#120A06"],w:.88,jaw:.86,cheek:1.18,brow:.95,nose:[1.0,1.10,.96],lip:1.16,lid:.78,bag:.25,age:.15,chin:.95,hollow:1},
 athanasi:{skin:"#BE8660",dark:"#54281A",red:"#A5543C",stub:"#3A2820",hair:"#17100D",iris:["#5A4426","#33230F","#160E08"],w:.95,jaw:.90,cheek:.98,brow:1.0,nose:[1.12,.95,.92],lip:.95,lid:.84,bag:.2,age:.1,chin:.9},
 finati:{skin:"#A8704C",dark:"#421F14",red:"#8E452F",stub:"#33241C",hair:"#241A15",iris:["#5C4024","#35220F","#150D07"],w:.92,jaw:.94,cheek:1.15,brow:1.08,nose:[1.18,.96,.90],lip:.88,lid:.66,bag:.7,age:.9,chin:1.0,hollow:.7},
 salt:{skin:"#DDB295",dark:"#7A3E2E",red:"#C46E58",stub:"#8A7466",hair:"#5A4030",iris:["#8CA4A8","#526E74","#22302F"],w:.92,jaw:.88,cheek:.92,brow:.88,nose:[1.10,.90,.88],lip:.84,lid:.74,bag:.35,age:.35,chin:.88},
 deputy:{skin:"#B57E5A",dark:"#4C2417",red:"#A04E38",stub:"#4A382E",hair:"#3A302A",iris:["#4E3520","#2E1C0E","#130B06"],w:1.14,jaw:1.22,cheek:1.0,brow:1.1,nose:[1.0,1.18,1.18],lip:1.05,lid:.48,bag:1.1,age:.8,chin:1.1,jowl:1}};
const EX=.0748,EY=.012,EZ=.0325,ER=.0125;
// state e: lid (1 wide .. 0 shut, per eye), yaw, pitch, brow mm, tilt, jaw 0..1, smile -1..1
export function headField(L,e={}){const w=L.w,G=[],s0=[],P=e;const lid=(P.lid??L.lid);
 // skull and face masses
 s0.push(ell([-.022,.055,0],[.098,.078,.076*lerp(1,w,.6)],{k:.02}),ell([.020,.050,0],[.066,.062,.063*w],{k:.03}),ell([.018,-.030,0],[.062,.070,.054*w],{k:.035}));
 s0.push(box([.038,-.074,0],[.020,.012,.017*L.jaw],.017,{k:.034,rot:[0,0,.10]}),ell([.066,-.092,0],[.0165*L.chin,.0150,.0190*L.jaw],{k:.022}));
 for(const s of[-1,1]){const jz=.050*lerp(1,L.jaw,.8);s0.push(cone([-.020,-.045,s*jz],[.048,-.088,s*.021*L.jaw],.0165,.0145,{k:.030}),ell([.052,-.014,s*.0465*w],[.0185,.0135,.0165],{k:.022}),cone([.050,-.014,s*.049*w],[.002,-.010,s*.063*w],.0085*L.cheek,.0060,{k:.026}));
  s0.push(ell([.060,-.040,s*.031*w],[.0165,.0195,.0165],{k:.020})); // cheek flesh
  if(L.hollow)s0.push(ell([.046,-.052,s*.060*w],[.022,.022,.013],{op:-1,k:.026}));if(L.jowl)s0.push(ell([.030,-.082,s*.046],[.030,.022,.018],{k:.03}));}
 s0.push(ell([.060,-.066,0],[.028,.020,.026],{k:.020})); // muzzle
 // brow ridge and temples
 const br=(P.brow||0)*.001;for(const s of[-1,1]){const t=(P.tilt||0)*.006;s0.push(tube(curve([[.0885,.0290+br*.5-t*.9,s*.010],[.0900,.0345+br,s*.026],[.0790,.0335+br+t*.4,s*.045],[.0600,.0270+br*.6,s*.0565*w]],8),[.0070,.0080,.0085,.0080,.0078,.0075,.0070,.0065,.0060].map(v=>v*L.brow),{k:.013}));s0.push(ell([.046,.040,s*.080],[.036,.034,.016],{op:-1,k:.030}));}
 // eye sockets
 for(const s of[-1,1])s0.push(ell([.0925,.0135,s*.0325],[.0140,.0115,.0190],{op:-1,k:.018,rot:[0,-s*.22,0]}),ell([.0925,.010,s*.0150],[.0080,.0110,.0065],{op:-1,k:.012}));
 G.push({k:.01,s:s0});
 // nose
 const[nl,nw,nh]=L.nose,ny=-.030*nl,nx=.1080+.004*(nh-1)*10*.4;G.push({k:.0115,s:[...[-1,1].map(s=>cone([.0830,.0060,s*.0040],[.0905,ny+.004,s*.0110*nw],.0060,.0085,{k:.010})),tube(curve([[.0840,.0230,0],[.0945,.0060,0],[.1035,-.0130*nl,0],[nx-.001,ny+.004,0]],8),[.0062,.0058,.0056,.0060,.0066,.0072,.0078,.0084,.0090].map(v=>v*lerp(1,nw,.8)),{k:.008}),ell([nx-.0005,ny,0],[.0098*nh,.0088,.0102*nw],{k:.009}),...[-1,1].flatMap(s=>[ell([nx-.0125,ny-.0022,s*.0120*nw],[.0102,.0078,.0066],{k:.0068,rot:[0,s*.30,0]}),ell([nx-.0070,ny-.0095,s*.0062*nw],[.0052,.0036,.0030],{op:-1,k:.0022,rot:[0,s*.35,0]})]),tube([[nx-.010,ny-.0065,0],[nx-.016,ny-.0110,0]],.0030,{k:.004})]});
 // folds beside the nose, the groove under it
 const jw=P.jaw||0,sm=P.smile||0;const fold=[-1,1].map(s=>tube(curve([[.0880,-.0225,s*.0185],[.0850,-.0385,s*.0270],[.0760,-.0590-.004*jw,s*.0330+s*sm*.003]],8),.0016,{op:-1,k:.0075*(.6+L.age)}));
 G[0].s.push(...fold,tube([[.0935,-.0440,0],[.0935,-.0500,0]],.0026,{op:-1,k:.004}),ell([.0900,-.0795-.010*jw,0],[.0050,.0040,.0120],{op:-1,k:.012}));
 // lips
 const mx=.0915,my=-.0585,hw=.0255*lerp(1,L.lip,.5)+sm*.003,up=sm*.004,o1=jw*.0035,o2=-jw*.0120,ul=L.lip;
 G.push({k:.0035,s:[tube(curve([[mx-.0145,my+up,-hw],[mx-.0035,my+.0022+o1,-hw*.55],[mx+.0008,my+.0042+o1,-.0050],[mx+.0004,my+.0032+o1,0],[mx+.0008,my+.0042+o1,.0050],[mx-.0035,my+.0022+o1,hw*.55],[mx-.0145,my+up,hw]],12),[.0012,.0024,.0031,.0036,.0039,.0040,.0038,.0040,.0039,.0036,.0031,.0024,.0012].map(v=>v*ul),{k:.003})]});
 G.push({k:.0030,s:[tube(curve([[mx-.0145,my+up,-hw],[mx-.0045,my-.0042+o2*.8,-hw*.58],[mx+.0005,my-.0058+o2,0],[mx-.0045,my-.0042+o2*.8,hw*.58],[mx-.0145,my+up,hw]],12),[.0012,.0028,.0040,.0046,.0049,.0050,.0050,.0050,.0049,.0046,.0040,.0028,.0012].map(v=>v*ul),{k:.003})]});
 G[G.length-1].s.push();G.push({k:.0016,op:-1,s:[tube(curve([[mx-.013,my+up,-hw*.98],[mx+.001,my-.0002+o1*.5,-hw*.5],[mx+.0040,my-.0008+o1*.5,0],[mx+.001,my-.0002+o1*.5,hw*.5],[mx-.013,my+up,hw*.98]],10),.0007+jw*.0010,{k:.001}),...(jw>.03?[ell([mx-.004,my-.0045*jw-.0005,0],[.016,.0012+.0070*jw,hw*.72],{k:.002})]:[])]});
 // ears
 for(const s of[-1,1]){const c=[-.012,-.004,s*.0735*lerp(1,w,.75)],f=(x,y,z)=>[c[0]+x,c[1]+y,c[2]+s*z];G.push({k:.006,s:[ell(f(-.004,.002,.0015),[.0140,.0260,.0040],{rot:[0,s*.42,.18],k:.004}),tube(curve([f(.010,.010,.002),f(.006,.028,.007),f(-.010,.031,.011),f(-.021,.016,.013),f(-.017,-.006,.010),f(-.008,-.022,.005)],14),.0028,{k:.003}),ell(f(-.003,-.025,.003),[.0072,.0080,.0038],{k:.004}),tube(curve([f(.002,.016,.005),f(-.010,.014,.0085),f(-.010,-.004,.0075),f(-.003,-.014,.005)],8),.0022,{k:.003}),ell(f(.001,-.001,.0055),[.0062,.0100,.0040],{op:-1,k:.003})]});}
 // neck
 G.push({k:.026,s:[cone([-.030,-.040,0],[-.040,-.190,0],.050*lerp(1,w,.6),.056*lerp(1,w,.6)),...[-1,1].map(s=>cone([-.030,-.030,s*.050],[.004,-.185,s*.016],.010,.010,{k:.016})),ell([.018,-.125,0],[.013,.014,.010],{k:.014})]});
 // lids: a shell over the ball, cut open; under it a bag
 const eyes=[-1,1].map(s=>{const c=[EX,EY,s*EZ],lv=Array.isArray(lid)?lid[s<0?0:1]:lid,ry=-s*.20;return{s,c,lv,ry};});
 for(const q of eyes){const{s,c,lv}=q,sh=.0022,m=new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(0,q.ry,0)),T=(x,y,z)=>{const v=new THREE.Vector3(x,y,z).applyMatrix4(m);return[c[0]+v.x,c[1]+v.y,c[2]+v.z];};
  // rim of the upper and lower lid as curves round the ball
  const rim=(a,w0,drop)=>{const P=[];for(let i=0;i<=10;i++){const u=-1+2*i/10,z=u*.0150,arch=(1-Math.abs(u)**2.3),el=a*arch+(u*s<0?-.0010:.0006)*(Math.abs(u))+drop,R=ER+.0011,x=Math.sqrt(Math.max(1e-6,R*R-Math.min(z*z,R*R*.92)-el*el));P.push(T(x+(Math.abs(u)>.86?-.001:0),el,z));}return P;};
  const hi=lerp(-.0046,.0074,lv),lo=lerp(-.0050,-.0066,clamp(lv*1.1));q.hi=hi;q.lo=lo;
  G.push({k:.0035,s:[tube(rim(hi,1,0),[.0008,.0013,.0017,.0019,.0020,.0020,.0020,.0019,.0017,.0013,.0008],{k:.001})]});G.push({k:.0090,s:[tube(rim(lerp(hi,.0098,.45),1,.0).map(p=>[p[0]-.0006,p[1],p[2]]),.0024,{k:.004}),tube(rim(lerp(hi,.0110,.85),1,.0010).map(p=>[p[0]-.0020,p[1],p[2]]),.0026,{k:.006})]});
  G.push({k:.0035,s:[tube(rim(lo,1,0),[.0006,.0010,.0013,.0015,.0016,.0016,.0016,.0015,.0013,.0010,.0006],{k:.001})]});G.push({k:.0100,s:[tube(rim(lerp(lo,-.0105,.5),1,-.0004).map(p=>[p[0]-.0006,p[1],p[2]]),.0024,{k:.004}),tube(rim(lerp(lo,-.0115,.95),1,-.0012).map(p=>[p[0]-.0020,p[1],p[2]]),.0024+.0010*L.bag,{k:.006})]});
  // crease above the lid, and the opening itself
  const cr=rim(lerp(hi,.0110,.62),1,.0006);G.push({k:.0022,op:-1,s:[tube(cr.map(p=>[p[0]+.0022,p[1],p[2]]),.0007,{k:.001})]});
  if(L.bag>.4)G.push({k:.004*L.bag,op:-1,s:[tube(rim(-.0118,1,-.0052).map(p=>[p[0]+.0005,p[1],p[2]]),.0007,{k:.001})]});
  if(lv>.06){const hh=(hi-lo)/2-.0012,mid=(hi+lo)/2,O=[];for(let i=0;i<=12;i++){const u=-1+i/6,z=u*.0138,a=(1-Math.abs(u)**2.1),R=ER+.0036;O.push([T(Math.sqrt(R*R-z*z-mid*mid),mid*a+(u*s<0?-.0009:.0005)*Math.abs(u),z),Math.max(.0002,hh*a)]);}
   for(let i=1;i<O.length;i++)G.push({k:.0009,op:-1,s:[cone(O[i-1][0],O[i][0],O[i-1][1],O[i][1],{k:.0004}),cone(O[i-1][0].map((v,j)=>v-(j?0:.0032)),O[i][0].map((v,j)=>v-(j?0:.0032)),O[i-1][1],O[i][1],{k:.0004})]});}
  G.push({k:.0008,op:-1,s:[ell(c,[ER+.0001,ER+.0001,ER+.0001],{k:.0005})]});}
 // age: lines across the forehead, crow's feet
 const A=L.age;const disp=(x,y,z,d)=>{if(d>.004||d<-.004)return 0;let v=.00016*noise(x*420,y*420,z*420)+.00045*noise(x*70,y*70,z*70);if(x>.04&&y>.046&&y<.10){const f=Math.sin((y+.004*noise(z*40,3))*430+br*400);v-=A*(.0004+Math.max(0,br)*.18)*Math.max(0,f)**6*S(.046,.055,y)*S(.10,.085,y);}const az=Math.abs(z);if(az>.046&&az<.066&&y>-.012&&y<.034&&x>.03){const a=Math.atan2(y-.010,az-.040);v-=A*.0006*Math.max(0,Math.sin(a*13+1))**4*S(.046,.050,az);}return v;};
 return{F:field(G,disp),eyes,L,br};}
export function facePaint(H,o={}){const L=H.L,b=lin(L.skin),dk=lin(L.dark),rd=lin(L.red),st=lin(L.stub),hr=lin(L.hair),lip=mix(lin(L.red),lin(L.dark),.28);const mx=.0915,my=-.0585;
 return(x,y,z,a,q,c,oc)=>{const n=noise(x*90,y*90,z*90),m=noise(x*330,y*330,z*330),az=Math.abs(z);let k=b;
  const g=(cx,cy,cz,r)=>{const d=Math.hypot(x-cx,y-cy,az-cz)/r;return d<1?(1-d*d)*(1-d*d):0;};
  k=mix(k,rd,clamp(.50*g(.070,-.022,.040,.034)+.55*g(.108,-.030,.004,.020)+.45*g(-.015,-.004,.078,.034)+.25*g(.085,-.09,0,.03)));
  k=mix(k,mix(b,dk,.55),clamp(.75*g(.080,.012,.032,.024)));   // the hollow round the eye
  const beard=S(-.030,-.052,y)*S(-.02,.015,x)*(1-.8*g(mx,my,0,.022))*(y>-.112?1:.4);k=mix(k,st,beard*(o.stubble??.38)*(.85+.4*m));
  const lp=(1-S(.0265,.0285,az))*(1-S(.0100,.0118,Math.abs(y-(my-.0005))*lerp(1,1.9,S(0,.026,az))))*S(.070,.078,x);k=mix(k,lip,lp*.50);
  const br=H.br;for(const s of[1]){}
  k=mix(k,dk,.13*clamp(n)+.05*m);const A=clamp(oc*1.15);k=mix(mix(k,dk,.75),k,.12+.88*A);return[k[0],k[1],k[2]];};}
export function irisTex(col,seed=3){const N=512,c=document.createElement("canvas");c.width=c.height=N;const x=c.getContext("2d"),r=rng(seed),C=N/2;x.fillStyle="#E4D8C8";x.fillRect(0,0,N,N);const v=x.createRadialGradient(C,C,N*.2,C,C,N*.5);v.addColorStop(0,"rgba(180,90,70,0)");v.addColorStop(1,"rgba(170,80,60,.55)");x.fillStyle=v;x.fillRect(0,0,N,N);
 for(let i=0;i<26;i++){const a=r()*6.283;x.strokeStyle=`rgba(160,50,40,${.10+.16*r()})`;x.lineWidth=.8+r();x.beginPath();x.moveTo(C+Math.cos(a)*N*.5,C+Math.sin(a)*N*.5);x.quadraticCurveTo(C+Math.cos(a+.1)*N*.4,C+Math.sin(a+.1)*N*.4,C+Math.cos(a+.15*r())*N*.27,C+Math.sin(a+.15*r())*N*.27);x.stroke();}
 const R=N*.235,g=x.createRadialGradient(C,C,R*.3,C,C,R);g.addColorStop(0,col[0]);g.addColorStop(.6,col[1]);g.addColorStop(.9,col[2]);g.addColorStop(1,"rgba(20,14,10,0)");x.fillStyle=g;x.beginPath();x.arc(C,C,R,0,7);x.fill();
 for(let i=0;i<150;i++){const a=r()*6.283,p=R*.42,q=R*(.6+.32*r());x.strokeStyle=r()<.5?"rgba(12,8,5,.28)":"rgba(255,225,180,.20)";x.lineWidth=1+r()*1.4;x.beginPath();x.moveTo(C+Math.cos(a)*p,C+Math.sin(a)*p);x.lineTo(C+Math.cos(a+.05)*q,C+Math.sin(a+.05)*q);x.stroke();}
 x.fillStyle="#050302";x.beginPath();x.arc(C,C,R*(.46),0,7);x.fill();const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return t;}
// eyeball: iris map laid on the front half; the wet film over it is a clear coat
export function eyeball(parent,H,q,tex,e={}){const g=group(parent,...q.c);g.rotation.order="YZX";g.rotation.set(0,(e.yaw||0),(e.pitch||0));const geo=new THREE.SphereGeometry(ER,48,32),p=geo.attributes.position,u=geo.attributes.uv;for(let i=0;i<p.count;i++){const X=p.getX(i),Y=p.getY(i),Z=p.getZ(i);u.setXY(i,.5-Z/ER*.5*.98,.5+Y/ER*.5*.98);if(X>ER*.90){const k=1+.045*S(.90,1,X/ER);p.setXYZ(i,X*k,Y,Z);}}geo.computeVertexNormals();
 const m=new THREE.MeshPhysicalMaterial({map:tex,color:"#D8CCC0",roughness:.16,clearcoat:1,clearcoatRoughness:.03,specularIntensity:.7});m.userData.plain=1;m.userData.kind=undefined;const b=mesh(g,geo,m);b.castShadow=false;
 const oc=mesh(parent,new THREE.SphereGeometry(ER*1.012,32,20),new THREE.MeshBasicMaterial({transparent:true,depthWrite:false,alphaMap:lidShade(q),color:"#120804"}),...q.c);oc.rotation.y=q.ry;oc.castShadow=oc.receiveShadow=false;{const G=oc.geometry,P=G.attributes.position,U=G.attributes.uv;for(let i=0;i<P.count;i++)U.setXY(i,.5-P.getZ(i)/ER*.5,.5+P.getY(i)/ER*.5);}return g;}
// the upper lid throws a soft shadow on the ball: without it an eye looks painted on
function lidShade(q){const N=128,c=document.createElement("canvas");c.width=c.height=N;const x=c.getContext("2d");x.fillStyle="#000";x.fillRect(0,0,N,N);const Y=N/2-(q.hi/ER)*N/2;const g=x.createLinearGradient(0,Y-2,0,Y+N*.17);g.addColorStop(0,"#D0D0D0");g.addColorStop(.35,"#707070");g.addColorStop(1,"#000");x.fillStyle=g;x.fillRect(0,0,N,Y+N*.17);const e=x.createLinearGradient(0,0,N,0);e.addColorStop(.04,"rgba(190,190,190,1)");e.addColorStop(.26,"rgba(0,0,0,0)");e.addColorStop(.74,"rgba(0,0,0,0)");e.addColorStop(.96,"rgba(190,190,190,1)");x.fillStyle=e;x.fillRect(0,0,N,N);const t=new THREE.CanvasTexture(c);return t;}
// ---- hair: every hair is a thin tapering ribbon with a round normal, grown from the skin, pulled by weight, clumped
export function hairs(roots,o={}){const n=roots.length,SG=o.seg||6,P=[],N=[],C=[],ix=[],r=rng(o.seed||5),c0=lin(o.color||"#1D1511"),c1=lin(o.tip||o.color||"#1D1511");for(let i=0;i<n;i++){const q=roots[i],L=q.L*(.75+.5*r()),w=(o.w||.00055)*(.7+.6*r()),v=new THREE.Vector3(...q.p),d=new THREE.Vector3(...q.d).normalize(),cl=q.c,ph=r()*6.28,cu=(o.curl||0)*(.6+.8*r()),st=P.length/3,sh=.65+.7*r();for(let k=0;k<=SG;k++){const u=k/SG;const side=new THREE.Vector3(d.y,-d.x,0).cross(d).normalize();if(side.lengthSq()<.1)side.set(0,0,1);const nn=new THREE.Vector3(...q.n),W=w*(1-u*u*.9);const col=mix(c0,c1,u);const sd=d.clone().cross(nn).normalize();for(const e of[-1,1]){P.push(v.x+sd.x*W*e,v.y+sd.y*W*e,v.z+sd.z*W*e);const N_=nn.clone().addScaledVector(sd,e*.75).normalize();N.push(N_.x,N_.y,N_.z);const f=sh*lerp(.35,1,Math.min(1,u*2.2));C.push(col[0]*f,col[1]*f,col[2]*f);}
   if(k<SG){const h=L/SG;d.y-=(o.fall||1.2)*h*8*(q.g??1);d.x+=cu*Math.cos(ph+u*(o.freq||7))*.5;d.z+=cu*Math.sin(ph+u*(o.freq||7))*.5;if(cl){d.x+=(cl[0]-v.x)*(o.clump||0)*u;d.z+=(cl[2]-v.z)*(o.clump||0)*u;}d.normalize();v.addScaledVector(d,h);if(o.keep)o.keep(v,d,u);const a=st+k*2;ix.push(a,a+1,a+2,a+1,a+3,a+2);}}}
 const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(P,3));g.setAttribute("normal",new THREE.Float32BufferAttribute(N,3));g.setAttribute("color",new THREE.Float32BufferAttribute(C,3));g.setIndex(ix);return g;}
export function hairMat(o={}){const m=new THREE.MeshStandardMaterial({vertexColors:true,roughness:o.rough??.55,side:THREE.DoubleSide});m.userData.plain=1;return m;}
// roots on the skin where a mask says that hair grows
export function rootsOn(g,mask,n,dir,seed=9){const p=g.attributes.position,N=g.attributes.normal,ix=g.index.array,r=rng(seed),out=[],T=ix.length/3;const cum=new Float32Array(T);let A=0;const a=V(),b=V(),c=V();for(let i=0;i<T;i++){a.fromBufferAttribute(p,ix[i*3]);b.fromBufferAttribute(p,ix[i*3+1]);c.fromBufferAttribute(p,ix[i*3+2]);const m=mask((a.x+b.x+c.x)/3,(a.y+b.y+c.y)/3,(a.z+b.z+c.z)/3);if(m>0){const ab=b.sub(a),ac=c.sub(a);A+=ab.cross(ac).length()*m;}cum[i]=A;}
 if(A===0)return out;for(let i=0;i<n;i++){const t=r()*A;let lo=0,hi=T-1;while(lo<hi){const m=(lo+hi)>>1;if(cum[m]<t)lo=m+1;else hi=m;}let u=r(),v=r();if(u+v>1){u=1-u;v=1-v;}const q=[0,1,2].map(k=>ix[lo*3+k]),W=[1-u-v,u,v],P=[0,0,0],M=[0,0,0];for(let k=0;k<3;k++){P[0]+=p.getX(q[k])*W[k];P[1]+=p.getY(q[k])*W[k];P[2]+=p.getZ(q[k])*W[k];M[0]+=N.getX(q[k])*W[k];M[1]+=N.getY(q[k])*W[k];M[2]+=N.getZ(q[k])*W[k];}out.push(dir(P,M,r));}return out;}
export function brows(H,g,o={}){const br=H.br,w=H.L.w;const line=az=>{const u=clamp((az-.010)/.046);return .0300+br+.0050*Math.sin(u*2.1)-.0065*u*u-(H.tilt||0)*(1-u)*.004;};
 const mask=(x,y,z)=>{const az=Math.abs(z);if(x<.05||az<.009||az>.056)return 0;const d=Math.abs(y-line(az))/lerp(.0050,.0022,clamp((az-.018)/.034))*(az<.016?.7:1)*(H.L.thick||1);return d<1?1-d*.6:0;};
 return hairs(rootsOn(g,mask,o.n||560,(p,n,r)=>({p,n,d:[n[0]*.20+(r()-.5)*.2,.75-1.0*clamp((Math.abs(p[2])-.012)/.022)+(r()-.5)*.35,Math.sign(p[2])*(1.0)],L:.0080,g:.1})),{seg:3,w:.00030,color:H.L.hair,fall:.3,seed:3});}
export function beard(H,g,o={}){const mu=(x,y,z)=>{const az=Math.abs(z);let m=0;const lip=Math.hypot((y+.0600)*1.35,az*.60);if(x>-.026&&y<lerp(-.046,-.004,S(.028,.064,az))+.004*noise(z*90,x*90)&&y>-.128)m=1;if(lip<.0135)m=0;if(y>-.0540&&az<.030)m=0;return m;};
 const lk=o.locks||46,R=rootsOn(g,mu,o.n||7000,(p,n,r)=>{const az=Math.abs(p[2]),chin=S(-.045,-.092,p[1]),side=S(.030,.060,az);const cz=(Math.round(p[2]*lk+noise(p[1]*50,7)*.6)/lk)*.72,cx=Math.round(p[0]*34)/34;return{p,n,d:[n[0]*.55+.25*(1-side),-.75,n[2]*.45],L:(o.L||.085)*lerp(.30,1.25,chin)*lerp(1,.62,side)*(.8+.4*noise(p[2]*60,p[0]*60)),c:[cx+.012,0,cz],g:.9};});
 return hairs(R,{seg:8,w:o.w||.00042,color:H.L.hair,tip:o.tip||"#4A3424",curl:o.curl??.42,freq:11,fall:o.fall??1.0,clump:o.clump??9,seed:8,keep:o.keep});}
// a thin moustache, combed to the sides, its ends turned out and up
export function tache(H,g,o={}){const mu=(x,y,z)=>{const az=Math.abs(z);return x>.07&&az>.0015&&az<.026&&y<-.0445&&y>-.0530-.10*0+(-az*.10)?1:0;};
 const R=rootsOn(g,mu,o.n||900,(p,n,r)=>({p,n,d:[.35,-.42,Math.sign(p[2])*1.0],L:(o.L||.030)*(.6+.5*clamp(Math.abs(p[2])/.02)),g:-.35,c:null}));return hairs(R,{seg:6,w:.00036,color:H.L.hair,tip:o.tip||"#3A281C",curl:.05,fall:.8,seed:4});}
// a cloth wound round and round a head: every turn is one soft roll with creases that run along it
export function turban(parent,o={}){const n=o.n||9,W=o.w||.150,Hh=o.h||.150,G=[],T=[];G.push({k:.01,s:[ell([-.020,.090,0],[.100,.075,.088],{k:.01})]});for(let i=0;i<n;i++){const u=i/(n-1),t=(i%2?1:-1)*(.30-.14*u),yy=lerp(.052,.052+Hh*.72,u),R=W*Math.sqrt(Math.max(.10,1-(u*.90)**2.4))*(1+.05*Math.sin(i*2.7)),q=[];for(let j=0;j<=22;j++){const a=j/22*Math.PI*2;q.push([-.018+Math.cos(a)*R*(i<2?.80:.90),yy+Math.sin(a+.25*(i%3))*Math.sin(t)*R*.36+Math.cos(a)*.010*(1-u),Math.sin(a)*R*.94]);}T.push(q);G.push({k:.0045,s:[tube(q,lerp(.0245,.0215,u)*(o.r||1),{k:.004})]});}
 G.push({k:.012,s:[ell([-.020,.050+Hh*.86,0],[W*.50,.030,W*.48],{k:.01})]});if(o.tail)G.push({k:.006,s:[tube(curve(o.tail,14),o.tr||.012,{k:.004})]});
 const disp=(x,y,z,d)=>{if(d>.006||d<-.006)return 0;const a=Math.atan2(z,x+.018),r=Math.hypot(z,x+.018);const v=y*1+.018*Math.sin(a*2+1)+.012*Math.sin(a*3);const f=noise(a*2.2,v*150,r*40)+.55*noise(a*4+9,v*330,r*60);return.0034*(1-Math.abs(f))**2*(f>-.9?1:0)-.0018+.0005*noise(x*500,y*500,z*500);};
 const g=skinOf(field(G,disp),{cell:o.cell||.0026,pad:.008,ao:[.006,.014,.03],paint:(x,y,z,a,b,c,oc)=>{const c0=lin(o.color||"#CFC4AE"),c1=lin(o.dark||"#6E5C44"),k=clamp(oc*1.1),n=.5+.5*noise(x*40,y*40,z*40);let q=mix(mix(c1,c0,.12+.88*k),c1,.12*n);if(o.dust)q=mix(q,lin(o.dust),.35*n);return q;}});
 const m=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.92});m.userData.kind="wool";const q=mesh(parent,g,m);return q;}
