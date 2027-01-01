// GIZA, the land: limestone, sand, sky, sun and air, and the two pyramids. Real courses, every block its own tone; nothing downloaded.
// The place, in metres, the same for every shot: the second pyramid stands on 0,0. NORTH is +z, EAST is -x (so from the north side east is on the LEFT, law 7),
// the Great Pyramid stands at GP, north-east of it. y is up, the rock is y 0.
import {THREE,V,clamp,lerp,noise,fbm,rng,mesh,group} from "/kit.js";
import {tile} from "/film/surface.js";
import {ConvexGeometry} from "three/addons/geometries/ConvexGeometry.js";
export const B2=215.25,H2=143.5,GP=[-328,344],B1=230.4,H1=146.6,TOP1=138.6;
export const sst=(a,b,x)=>{const u=clamp((x-a)/(b-a));return u*u*(3-2*u);};
const C=h=>new THREE.Color(h);
// ---- the shadow of a cloud: offset x,z in metres, how dark, how large. One for the whole scene
export const cloud={value:new THREE.Vector4(0,0,0,700)};
// ---- one material for everything that is stone or sand. The tile of surface.js at three sizes: grain, hand-size, and the stains that run over many blocks.
// c colour, s [m a tile], a how far each size moves the tone, b its height in metres, tint/tk stains, sand/sk what lies on every ledge, rip wind ripples,
// local: the pattern sits on the stone (a stone that rolls), box: flat faces (a third of the cost)
export function earth(o={}){const m=new THREE.MeshStandardMaterial({color:o.c||"#CDBFA0",roughness:o.r??.96,vertexColors:!!o.vc,flatShading:!!o.flat});m.userData.plain=1;
 const s=o.s||[.55,5,46],U={uDt:{value:tile()},uS:{value:new THREE.Vector3(...s.map(v=>1/v))},uA:{value:new THREE.Vector3(...(o.a||[.30,.30,.34]))},uB:{value:new THREE.Vector3(...(o.b||[.006,.03,0]))},uTi:{value:C(o.tint||"#9C8560")},uTk:{value:o.tk??.35},uSa:{value:C(o.sand||"#CDB98F")},uSk:{value:o.sk??0},uRi:{value:new THREE.Vector4(...(o.rip||[0,1,0,1]))},uCl:cloud,uBf:{value:o.far||60}};m.userData.U=U;
 const D=[o.local?"LOC":"",o.box?"BOX":"",o.top?"TOPM":"",o.rip?"RIP":""].filter(Boolean).map(k=>"#define "+k+"\n").join("");
 m.onBeforeCompile=S=>{Object.assign(S.uniforms,U);
  S.vertexShader=D+"varying vec3 vWp,vWn,vWo;varying float vId;\n"+S.vertexShader.replace("#include <begin_vertex>",`#include <begin_vertex>
vec4 wq=vec4(transformed,1.);vec3 wn=normal;vId=0.;
#ifdef USE_INSTANCING
vec3 sc=vec3(length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz),length(instanceMatrix[2].xyz));wq=instanceMatrix*wq;wn=mat3(instanceMatrix)*(normal/(sc*sc));vId=fract(sin(dot(floor(instanceMatrix[3].xyz*8.),vec3(12.9898,78.233,37.719)))*43758.5453);
#else
vec3 sc=vec3(length(modelMatrix[0].xyz),length(modelMatrix[1].xyz),length(modelMatrix[2].xyz));
#endif
wq=modelMatrix*wq;vWo=wq.xyz;vWn=normalize(mat3(modelMatrix)*wn);
#ifdef LOC
vWp=position*sc;
#else
vWp=wq.xyz;
#endif
`);
  S.fragmentShader=D+`uniform sampler2D uDt;uniform vec3 uS,uA,uB,uTi,uSa;uniform float uTk,uSk,uBf;uniform vec4 uCl,uRi;varying vec3 vWp,vWn,vWo;varying float vId;float gH;
vec4 smp(vec3 p,vec3 w){
#ifdef TOPM
return texture2D(uDt,p.xz)-.5;
#else
#ifdef BOX
return texture2D(uDt,w.y>max(w.x,w.z)?p.xz:w.x>w.z?p.zy:p.xy)-.5;
#else
return texture2D(uDt,p.zy)*w.x+texture2D(uDt,p.xz)*w.y+texture2D(uDt,p.xy)*w.z-.5;
#endif
#endif
}
`+S.fragmentShader.replace("#include <color_fragment>",`#include <color_fragment>
{vec3 w=abs(normalize(vWn));w*=w;w*=w;w/=(w.x+w.y+w.z);vec3 q=vWp+vId*vec3(37.,71.,53.);vec4 a=smp(q*uS.x,w),b=smp(q*uS.y+.31,w),c=smp(vWo*uS.z+.67,w);float fd=1./(1.+pow(vViewPosition.z/uBf,2.));
float fi=a.g*.7+a.r*.5+a.a*.8,mi=b.r+.5*b.a,la=c.r;float rp=0.;
#ifdef RIP
{float d=dot(vWo.xz,uRi.xy)/uRi.w,e=dot(vWo.xz,vec2(-uRi.y,uRi.x))/uRi.w;float ph=d*6.2832+7.*texture2D(uDt,vec2(d,e)*.021).r+2.2*texture2D(uDt,vec2(d,e)*.093).g;float sw=sin(ph)+.35*sin(ph*2.+.9);float ms=smoothstep(.42,.66,texture2D(uDt,vec2(d,e)*.0085+.4).r)*(.5+.7*texture2D(uDt,vec2(d,e)*.045).r);rp=sw*uRi.z*ms/(1.+pow(vViewPosition.z/(uRi.w*60.),2.5));}
#endif
diffuseColor.rgb*=max(.12,1.+2.*(uA.x*fi+uA.y*mi+uA.z*la));diffuseColor.rgb=mix(diffuseColor.rgb,uTi*(1.+.8*fi),clamp(smoothstep(.05,.30,la+mi*.35)*uTk,0.,1.));
float up=smoothstep(.45,.92,normalize(vWn).y)*smoothstep(-.12,.10,b.r+la*.5+(uSk-.5)*.6)*clamp(uSk*1.6,0.,1.);diffuseColor.rgb=mix(diffuseColor.rgb,uSa*(1.+.6*fi+.4*mi),up);
diffuseColor.rgb*=1.+rp*6.;gH=(uB.x*(a.r*1.3+a.a*.35)*(1.-.7*up)+uB.y*b.r)*fd+rp;}`)
  .replace("#include <normal_fragment_maps>",`#include <normal_fragment_maps>
{vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition),R1=cross(sy,normal),R2=cross(normal,sx);float dt=dot(sx,R1)*faceDirection;vec3 gg=sign(dt)*(dFdx(gH)*R1+dFdy(gH)*R2),nn=abs(dt)*normal-gg;float n2=dot(nn,nn);if(n2>1e-24)normal=nn/sqrt(n2);}`)
  .replace("#include <lights_fragment_end>",`#include <lights_fragment_end>
if(uCl.z>0.){float k=texture2D(uDt,(vWo.xz+uCl.xy)/uCl.w).r*.7+texture2D(uDt,(vWo.xz+uCl.xy)/uCl.w*.43+.2).r*.3;float q=1.-uCl.z*smoothstep(.50,.62,k);reflectedLight.directDiffuse*=q;reflectedLight.directSpecular*=q;}`);};
 m.customProgramCacheKey=()=>"earth"+D+(o.flat?1:0);return m;}
export const limestone=(o={})=>earth({c:"#FFFFFF",vc:false,box:1,s:[.8,7,60],a:[.20,.22,.16],b:[.010,.05,0],tint:"#8E7853",tk:.30,sk:.25,far:120,...o});
export const sandMat=(o={})=>earth({c:"#CDBB94",top:1,s:[.42,7.5,120],a:[.10,.10,.16],b:[.0022,.035,0],tk:.0,rip:[.83,.55,.0075,.15],far:40,...o});
// ---- a block with worn edges: edge how much is worn off, amp how far the faces are out of true. Faces that nobody sees (the back) are left out
export function worn(seed=1,o={}){const R=rng(seed),k=o.c||[-.5,-.45,-.22,.02,.26,.45,.5],n=k.length-1,g=new THREE.BoxGeometry(1,1,1,n,n,n),p=g.attributes.position,e=o.edge??.05,A=o.amp??.03,sx=R()*50,M=new Map(),P=[],id=[];const at=v=>k[Math.round((v+.5)*n)];
 const cut=Array.from({length:o.cuts??5},()=>{const a=[R()<.5?-1:1,R()<.5?-1:1,R()<.75?1:-1].map(v=>v*(.5+R())),l=Math.hypot(...a);return{n:a.map(v=>v/l),d:.66+R()*.16};});
 for(let i=0;i<p.count;i++){let x=at(p.getX(i)),y=at(p.getY(i)),z=at(p.getZ(i));const key=[x,y,z].join();if(!M.has(key)){let q=[x,y,z];const out=q.map(v=>Math.abs(v)>.499?1:0),c=out[0]+out[1]+out[2];if(c>1){const w=e*(c>2?1.0:.55)*(.5+R());q=q.map((v,j)=>out[j]?v*(1-w*1.1):v);}
   for(const u of cut){const h=q[0]*u.n[0]+q[1]*u.n[1]+q[2]*u.n[2]-u.d;if(h>0)q=q.map((v,j)=>v-u.n[j]*h);}
   const f=A*noise(x*3.1+sx,y*3.1+sx,z*3.1)+A*.5*noise(x*8+sx,y*8,z*8+sx);const l=Math.hypot(x,y,z)||1;q=q.map((v,j)=>v+(out[j]?Math.sign([x,y,z][j])*f:0));M.set(key,P.length/3);P.push(...q);}id.push(M.get(key));}
 const ix=[];for(let i=0;i<g.index.count;i+=3){const a=[0,1,2].map(j=>id[g.index.getX(i+j)]);if(!o.back&&a.every(v=>P[v*3+2]<-.40))continue;ix.push(...a);}const h=new THREE.BufferGeometry();h.setAttribute("position",new THREE.Float32BufferAttribute(P,3));h.setIndex(ix);h.computeVertexNormals();return h;}
// ---- a stone broken out of the rock: the hull of a few points on a blunt box, so its faces are flat and its edges hard, as limestone breaks
export function broken(seed=1,n=16,o={}){const R=rng(seed),P=[],q=o.sq||3.2,s=[1,.62+R()*.3,.70+R()*.3];for(let i=0;i<n;i++){const v=[R()*2-1,R()*2-1,R()*2-1],l=Math.pow(Math.abs(v[0])**q+Math.abs(v[1])**q+Math.abs(v[2])**q,1/q),r=.5*(.86+.14*R());P.push(V(...v.map((a,j)=>a/l*r*s[j])));}return new ConvexGeometry(P);}
// many of one thing: items [{p:[x,y,z],r:[x,y,z]|q:Quaternion,s:number|[x,y,z],c:colour or [r,g,b]}]
export function many(D,geo,m,L,o={}){if(!L.length)return null;const im=new THREE.InstancedMesh(geo,m,L.length),j=new THREE.Object3D(),c=new THREE.Color();L.forEach((q,i)=>{j.position.set(...q.p);q.q?j.quaternion.copy(q.q):j.rotation.set(...(q.r||[0,0,0]));Array.isArray(q.s)?j.scale.set(...q.s):j.scale.setScalar(q.s??1);j.updateMatrix();im.setMatrixAt(i,j.matrix);if(q.c)im.setColorAt(i,Array.isArray(q.c)?c.setRGB(...q.c):c.set(q.c));});im.castShadow=o.cast??true;im.receiveShadow=true;im.frustumCulled=false;D.add(im);return im;}
// ---- a pyramid, course by course. o: B base, H height it once had, top where it ends now, ch height of a course, faces "NESW", cap [from, how ragged] smooth casing above, at [x,z],
// near(face,u,y): true where a block is close to us and gets worn edges; keep(face,u,y): false leaves it out
const DIR={N:[0,1,1,0],S:[0,-1,-1,0],E:[-1,0,0,1],W:[1,0,0,-1]};   // outward normal x,z; along x,z (u runs to the right of somebody who looks at the face)
export function pyramid(D,o={}){const B=o.B||B2,H=o.H||H2,top=o.top||H,G=group(D,...(o.at?[o.at[0],0,o.at[1]]:[0,0,0])),R=rng(o.seed||3),sl=H/(B/2),bl=[],cs=[],hero=[[],[],[]],base=new THREE.Color(o.c||"#CDBFA0"),cc=new THREE.Color(o.cc||"#D8CDB2"),q=new THREE.Quaternion(),q1=new THREE.Quaternion(),X=V(1,0,0),an=Math.PI/2-Math.atan(sl);
 for(const f of o.faces||"N"){const[nx,nz,ux,uz]=DIR[f],yaw=Math.atan2(nx,nz),fs=f.charCodeAt(0)*13;q.setFromAxisAngle(V(0,1,0),yaw);const place=(u,y,d)=>[nx*d+ux*u,y,nz*d+uz*u];
  let y=0,j=0;while(y<top-.05){const h=Math.min(top-y,(o.ch||.70)*(1+.6*noise(j*.73+7,fs))*(y<2.2&&!o.even?1.5:1)),L=B/2*(1-y/H),L1=B/2*(1-(y+h)/H);let u=-L;const capY=u=>o.cap?H*o.cap[0]+o.cap[1]*(noise(u*.045+fs,2.2)+.45*noise(u*.19,fs)+.22*noise(u*.6,fs+3)):1e9;
   while(u<L-.05){let w=h*(.9+R()*R()*2.3)*(o.wide||1);if(y+h>capY(u))w*=1.35;w=Math.min(w,L-u);if(L-u-w<.5)w=L-u;const m=u+w/2,isCap=y+h*.5>capY(m);
    if(!o.keep||o.keep(f,m,y)){const t=[.80+.24*R(),0];const big=noise(m*.028+fs,y*.045,1),str=noise(m*.16+fs,y*.012,5);
     if(isCap){const k=clamp(.98+.10*(R()-.5)+.16*noise(m*.09,y*.05,fs)+.10*str),e=(R()-.5)*.10+.05*noise(m*.3,y*.3,fs);cs.push({p:place(m,y+h/2,(L+L1)/2+(o.proud??1.1)+e-.55),q:q.clone().multiply(q1.setFromAxisAngle(X,-an)),s:[w-.025,h/Math.cos(an)-.02,1.1],c:[cc.r*k,cc.g*k*(1-.03*big),cc.b*k*(1-.07*big)]});}
     else{const loose=R(),gap=noise(m*.11+fs,y*.17,9)+.55*noise(m*.5,y*.6,fs);const gr_=1.3*Math.max(0,noise(m*.035,y*.05,fs+2)+.15)+.8*Math.max(0,noise(m*.13,y*.16,fs+6));let d=.05+gr_*.75+.34*R()*R();if(gap>.50)d+=h*.8*(gap-.35)*2.4;if(loose<(o.miss??.045))d+=h*.6+R()*.7;d=Math.min(d,2.0)*(o.rough??1);const k=(.76+.34*R()+.20*big+.16*str)*(1-.10*sst(0,.7,d-.6));const de=3.4;
      const it={p:place(m,y+h/2,L-d-de/2+.1),q:q.clone().multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler((R()-.5)*.05,(R()-.5)*.07,(R()-.5)*.025))),s:[w+(o.joint??.02)*(R()-1.4),h*(R()<.2?.86+.12*R():1),de],c:[base.r*k,base.g*k*(1-.02*big),base.b*k*(1-.06*big+.03*R())]};(o.near?.(f,m,y)?hero[Math.floor(R()*3)]:bl).push(it);}}
    u+=w;}
   y+=h;j++;}}
 const st=o.mat||limestone(),im=[];im.push(many(G,o.geo||worn(5,{c:[-.5,-.42,.42,.5],edge:.10,amp:.02,cuts:3}),st,bl),many(G,new THREE.BoxGeometry(1,1,1),o.capMat||limestone({s:[1.6,14,40],a:[.14,.20,.22],b:[.02,.10,0],tint:"#A58A62",tk:.45,sk:0}),cs));hero.forEach((L,i)=>im.push(many(G,worn(20+i,o.wear||{edge:.07,amp:.035,cuts:6}),st,L)));
 // what is behind the outer blocks: dark, so that a joint is a joint
 const co=new THREE.Mesh(new THREE.CylinderGeometry(Math.max(.01,(B/2*(1-top/H)-4)*Math.SQRT2),(B/2-4)*Math.SQRT2,top-.2,4,1),new THREE.MeshStandardMaterial({color:"#7C6E56",roughness:1}));co.material.userData.plain=1;co.rotation.y=Math.PI/4;co.position.y=(top-.2)/2;co.castShadow=co.receiveShadow=true;G.add(co);G.count=bl.length+cs.length+hero.reduce((a,b)=>a+b.length,0);G.im=im;return G;}
// ---- the ground as somebody at `at` sees it: rows further and further apart, so that a pebble field and a horizon cost the same
export function land(D,o){const[x0,z0]=o.at,rows=o.rows||230,cols=o.cols||300,h=o.half??Math.PI,n0=o.near||.3,n1=o.far||6000,P=new Float32Array((rows+1)*(cols+1)*3),ix=[],a0=o.dir||0;const rr=o.r||(u=>n0*Math.pow(n1/n0,u));let k=0;for(let i=0;i<=rows;i++){const r=rr(i/rows);for(let j=0;j<=cols;j++){const a=a0+(j/cols*2-1)*h,x=x0+Math.sin(a)*r,z=z0+Math.cos(a)*r;P[k++]=x;P[k++]=o.y(x,z,r);P[k++]=z;}}
 for(let i=0;i<rows;i++)for(let j=0;j<cols;j++){const a=i*(cols+1)+j,b=a+1,c=a+cols+1,d=c+1;ix.push(a,b,d,a,d,c);}const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.BufferAttribute(P,3));g.setIndex(ix);g.computeVertexNormals();if(g.attributes.normal.getY(5)<0){for(let i=0;i<ix.length;i+=3)[ix[i],ix[i+1]]=[ix[i+1],ix[i]];g.setIndex(ix);g.computeVertexNormals();}
 const m=mesh(D,g,o.mat||sandMat());m.frustumCulled=false;m.castShadow=!!o.cast;return m;}
// a piece of ground in even squares, for what is nearer or finer than the rows of `land`
export function patch(D,o){const[x0,x1]=o.x,[z0,z1]=o.z,nx=o.nx||200,nz=o.nz||80,P=new Float32Array((nx+1)*(nz+1)*3),ix=[];let k=0;for(let j=0;j<=nz;j++)for(let i=0;i<=nx;i++){const x=lerp(x0,x1,i/nx),z=lerp(z0,z1,j/nz);P[k++]=x;P[k++]=o.y(x,z);P[k++]=z;}for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i,b=a+1,c=a+nx+1,d=c+1;ix.push(a,c,b,b,c,d);}const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.BufferAttribute(P,3));g.setIndex(ix);g.computeVertexNormals();const m=mesh(D,g,o.mat||sandMat());m.frustumCulled=false;return m;}
// ---- the sky of a winter day in Egypt: pale at the edge, a little blue above, thin high cloud drawn out by the wind
export function sky(D,o={}){const m=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:{t:{value:tile()},H:{value:C(o.h||"#D9D8CE")},M:{value:C(o.m||"#C3CCCE")},U:{value:C(o.u||"#9FB2BD")},S:{value:V(...(o.sun||[-1,.5,.3])).normalize()},G:{value:C(o.glow||"#FFF1D6").multiplyScalar(o.gk??.35)},W:{value:C(o.w||"#F1EFE6")},k:{value:new THREE.Vector4(o.zoom||1,o.cl??.5,0,o.y0||0)},I:{value:o.i??1},b:{value:new THREE.Vector2(...(o.band||[.10,.55]))}},
 vertexShader:"varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*mat4(mat3(modelViewMatrix))*vec4(position,1.);gl_Position.z=gl_Position.w*.99999;}",
 fragmentShader:`uniform sampler2D t;uniform vec3 H,M,U,S,G,W;uniform vec4 k;uniform vec2 b;uniform float I;varying vec3 d;void main(){vec3 v=normalize(d);float y=(v.y-k.w)*k.x;vec3 c=mix(H,M,smoothstep(-.01,b.x,y));c=mix(c,U,smoothstep(b.x*.6,b.y,y));
 vec2 q=k.x>2.?vec2(atan(v.x,-v.z)*k.x,y*2.4):v.xz/(abs(v.y)+.22);q=q*vec2(.30,.52)+vec2(q.y*.22,0.)+k.z;float n=texture2D(t,q*.45).r*.55+texture2D(t,q*vec2(1.1,1.9)+.3).r*.30+texture2D(t,q*vec2(2.6,5.1)+.6).r*.15;float cl=smoothstep(.40,.72,n)*k.y*smoothstep(-.02,.14,y);c=mix(c,W,cl);
 float s=max(dot(v,S),0.);c+=G*(pow(s,4.)*.5+pow(s,40.)*.9);c+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.98,78.2)))*43758.5)-.5)*.006;gl_FragColor=vec4(c*I,1.);}`});
 const s=new THREE.Mesh(new THREE.SphereGeometry(10,40,24),m);s.frustumCulled=false;s.renderOrder=-10;s.castShadow=s.receiveShadow=false;D.add(s);s.u=m.uniforms;return s;}
// ---- the light of a day. dir: where the sun stands; box: half the width of what its shadow has to cover, at: round which point
export function sun(D,o={}){const l=new THREE.DirectionalLight(o.c||"#FFEBCB",o.i??4),d=V(...o.dir).normalize(),b=o.box||12,at=o.at||[0,0,0],far=o.far||b*8;l.position.set(at[0]+d.x*far/2,at[1]+d.y*far/2,at[2]+d.z*far/2);l.target.position.set(...at);l.castShadow=true;l.shadow.mapSize.set(o.map||2048,o.map||2048);Object.assign(l.shadow.camera,{left:-b,right:b,top:o.boxY||b,bottom:-(o.boxY||b),near:.1,far});const tx=2*b/(o.map||2048);l.shadow.bias=o.bias??-.0004;l.shadow.normalBias=o.nb??tx*1.6;l.shadow.radius=o.soft??2.5;D.add(l,l.target);if(o.still){l.shadow.autoUpdate=false;l.shadow.needsUpdate=true;}
 const h=new THREE.HemisphereLight(o.sky||"#BFD0E0",o.ground||"#B8A27C",o.hemi??.9);D.add(h);l.hemi=h;l.dir=d;
 // a shadow that closes in with the camera: the same map for a hundred metres and then for five
 l.fit=(b,at)=>{const f=b*8;Object.assign(l.shadow.camera,{left:-b,right:b,top:b,bottom:-b,far:f});l.shadow.camera.updateProjectionMatrix();l.position.set(at[0]+d.x*f/2,at[1]+d.y*f/2,at[2]+d.z*f/2);l.target.position.set(...at);l.target.updateMatrixWorld();l.shadow.normalBias=2*b/(o.map||2048)*1.6;l.shadow.needsUpdate=true;};return l;}
export const haze=(D,c="#D3D3CA",k=.0006)=>D.fog=new THREE.FogExp2(c,k);
// a bird of prey on the wind, far up: a bent wing and a forked tail, nothing more. go(t) lets it lean on the air
export function kite(D,o={}){const g=new THREE.BufferGeometry(),w=.85,P=[0,0,-.28, 0,.02,.10, .30,.07,-.16, .34,.075,.08, w,.02,.10, w-.12,.03,.20, 0,0,.42, .10,0,.50];const Q=[...P];for(let i=0;i<P.length;i+=3)Q.push(-P[i],P[i+1],P[i+2]);const T=[0,2,1,2,3,1,2,4,3,3,4,5,1,6,7],n=P.length/3;g.setAttribute("position",new THREE.Float32BufferAttribute(Q,3));g.setIndex([...T,...T.map(i=>i+n)]);g.computeVertexNormals();const m=new THREE.MeshBasicMaterial({color:o.c||"#4A4038",side:THREE.DoubleSide});const k=new THREE.Mesh(g,m);k.scale.setScalar(o.s||1);k.castShadow=false;D.add(k);const[cx,cy,cz]=o.at,r=o.r||12,ph=o.ph||0;k.go=t=>{const a=ph+t*(o.v||.28);k.position.set(cx+Math.cos(a)*r,cy+.8*Math.sin(t*.7+ph),cz+Math.sin(a)*r);k.rotation.set(.05*Math.sin(t*1.3),-a+Math.PI*.0,-.34+.10*Math.sin(t*.9+ph));};return k;}
