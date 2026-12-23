// Real gem optics: each crystal is a convex solid, and the shader traces light through it.
// Refraction in, up to five internal bounces with total internal reflection, colour from the
// path length inside (Beer-Lambert), a small spread of refractive index for fire.
import {THREE,V,rng,TAU} from "/kit.js";
import {ConvexGeometry} from "three/addons/geometries/ConvexGeometry.js";
const N=26;
export function crystal(points){
  const g=new ConvexGeometry(points),p=g.attributes.position,planes=[];
  for(let i=0;i<p.count;i+=3){const a=V().fromBufferAttribute(p,i),b=V().fromBufferAttribute(p,i+1),c=V().fromBufferAttribute(p,i+2),n=b.clone().sub(a).cross(c.clone().sub(a)).normalize(),d=n.dot(a);if(!planes.some(q=>q.x*n.x+q.y*n.y+q.z*n.z>.9995&&Math.abs(q.w-d)<1e-3))planes.push(new THREE.Vector4(n.x,n.y,n.z,d));}
  g.userData.planes=planes.slice(0,N);return g;}
// ruby habit: a stubby six-sided prism with worn, uneven ends
export const rubyShape=(seed=1,h=.62)=>{const r=rng(seed),P=[];for(let i=0;i<6;i++){const a=TAU*i/6+.1*(r()-.5),R=.80+.14*r();P.push(V(Math.cos(a)*R,h*(.55+.25*r()),Math.sin(a)*R),V(Math.cos(a)*R*1.04,-h*(.6+.25*r()),Math.sin(a)*R*1.04));if(i%2)P.push(V(Math.cos(a)*R*.5,h*(1.05+.15*r()),Math.sin(a)*R*.5));else P.push(V(Math.cos(a)*R*.55,-h*(1.02+.12*r()),Math.sin(a)*R*.55));}return crystal(P);};
export const diamondShape=(seed=1)=>{const r=rng(seed),P=[],k=.16;for(const[x,y,z]of[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]]){const s=.92+.16*r(),a=V(x,y,z);for(const[u,v]of[[k,0],[0,k]]){const p=a.clone().multiplyScalar(s);const o=x?V(0,u,v):y?V(u,0,v):V(u,v,0);P.push(p.clone().add(o),p.clone().sub(o));}}return crystal(P);};
export const pebbleShape=(seed=1)=>{const r=rng(seed),P=[];for(let i=0;i<13;i++){const y=1-2*(i+.5)/13,a=i*2.4,q=Math.sqrt(1-y*y),s=.72+.3*r();P.push(V(Math.cos(a)*q*s,y*s*.8,Math.sin(a)*q*s));}return crystal(P);};
export const STONE={ruby:{absorb:[.16,4.6,3.4],ior:1.77,fire:.012},garnet:{absorb:[.55,3.4,3.6],ior:1.74,fire:.01},diamond:{absorb:[.10,.05,.03],ior:2.42,fire:.044},sapphire:{absorb:[2.6,1.5,.10],ior:1.77,fire:.012},emerald:{absorb:[2.7,.22,1.6],ior:1.58,fire:.01},amethyst:{absorb:[.75,2.1,.34],ior:1.55,fire:.01},crystal:{absorb:[.16,.13,.10],ior:1.55,fire:.004}};
export function gemMaterial(kind,geo,o={}){
  const s=STONE[kind],pl=geo.userData.planes,arr=[];for(let i=0;i<N;i++)arr.push(pl[i]||new THREE.Vector4(0,0,0,1e3));
  return new THREE.ShaderMaterial({fog:false,uniforms:{P:{value:arr},ab:{value:new THREE.Vector3(...s.absorb).multiplyScalar(o.depth??1)},ior:{value:s.ior},fire:{value:s.fire},key:{value:(o.key||V(-.8,.42,-.3)).clone().normalize()},keyC:{value:new THREE.Color(o.keyColor||"#FFC890").multiplyScalar(o.keyPower??9)},sky:{value:new THREE.Color(o.sky||"#5D748F").multiplyScalar(o.skyPower??1)},gnd:{value:new THREE.Color(o.ground||"#7A4A2C").multiplyScalar(o.groundPower??.55)},gain:{value:o.gain??1},rough:{value:o.rough??.045},glow:{value:o.glow??0},soft:{value:o.soft??1}},
  defines:{NP:Math.max(4,pl.length)},
  vertexShader:`varying vec3 lp;flat varying vec3 lc;flat varying mat3 m3;void main(){
#ifdef USE_INSTANCING
mat4 M=modelMatrix*instanceMatrix;
#else
mat4 M=modelMatrix;
#endif
lp=position;lc=(inverse(M)*vec4(cameraPosition,1.)).xyz;mat3 q=mat3(M);m3=mat3(normalize(q[0]),normalize(q[1]),normalize(q[2]));gl_Position=projectionMatrix*viewMatrix*M*vec4(position,1.);}`,
  fragmentShader:`uniform vec4 P[${N}];uniform vec3 ab,key,keyC,sky,gnd;uniform float ior,fire,gain,rough,glow,soft;varying vec3 lp;flat varying vec3 lc;flat varying mat3 m3;
float h3(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
vec3 wob(vec3 p,vec3 n){vec3 q=p*5.;return normalize(n+rough*(vec3(n3(q),n3(q+17.),n3(q+31.))-.5)*2.);}
vec3 env(vec3 l){vec3 d=normalize(m3*l);float k=max(dot(d,key),0.);vec3 c=mix(gnd,sky,smoothstep(-.25,.45,d.y));c+=keyC*(pow(k,60.)*1.0+pow(k,7.)*.10);
 float b=smoothstep(.90,.97,dot(d,normalize(vec3(.55,.75,.45))));c+=vec3(1.,.96,.9)*b*4.2*soft;b=smoothstep(.95,.985,dot(d,normalize(vec3(-.25,.55,.85))));c+=vec3(.75,.88,1.)*b*3.*soft;c*=mix(.35,1.35,smoothstep(.25,.75,n3(d*2.6+3.)));return c;}
float inside(vec3 o,vec3 d,out vec3 n){float t=1e9;n=vec3(0,1,0);for(int i=0;i<NP;i++){float k=dot(P[i].xyz,d);if(k>1e-5){float s=(P[i].w-dot(P[i].xyz,o))/k;if(s<t){t=s;n=P[i].xyz;}}}return max(t,0.);}
float fres(float c,float r){float f=(r-1.)/(r+1.);f*=f;return f+(1.-f)*pow(1.-clamp(c,0.,1.),5.);}
vec3 trace(vec3 o,vec3 d,float r){vec3 thr=vec3(1),c=vec3(0);for(int i=0;i<5;i++){vec3 n;float t=inside(o,d,n);o+=d*t;float haze=n3(o*3.1);thr*=exp(-ab*t*(.75+.6*haze));n=wob(o,n);vec3 q=refract(d,-n,r);if(dot(q,q)>1e-6){float f=fres(dot(q,n),r);c+=thr*(1.-f)*env(q);thr*=f;if(max(thr.r,max(thr.g,thr.b))<.02)break;}d=reflect(d,-n);o+=d*1e-3;}return c+thr*env(d)*.35;}
void main(){vec3 d=normalize(lp-lc),n=vec3(0,1,0);float m=1e9;for(int i=0;i<NP;i++){float e=abs(dot(P[i].xyz,lp)-P[i].w);if(e<m){m=e;n=P[i].xyz;}}n=wob(lp,n);float f=fres(dot(-d,n),ior);vec3 o=lp+d*1e-3,c;
 if(fire>.02){c=vec3(trace(o,refract(d,n,1./(ior-fire)),ior-fire).r,trace(o,refract(d,n,1./ior),ior).g,trace(o,refract(d,n,1./(ior+fire)),ior+fire).b);}else c=trace(o,refract(d,n,1./ior),ior);
 c=c*(1.-f)+env(reflect(d,n))*f;c+=glow*exp(-ab*.55)*(.55+.45*n3(lp*4.));gl_FragColor=vec4(c*gain,1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`});}
export function gem(parent,kind,geo,s=1,o={}){const m=new THREE.Mesh(geo,gemMaterial(kind,geo,o));m.castShadow=true;m.scale.setScalar(s);parent.add(m);return m;}
export function gems(parent,kind,geo,items,o={}){const m=new THREE.InstancedMesh(geo,gemMaterial(kind,geo,o),items.length);m.castShadow=true;m.frustumCulled=false;parent.add(m);m.userData.items=items;place(m,items);return m;}
const J=new THREE.Object3D();
export function place(m,items){items.forEach((q,i)=>{J.position.set(q.x,q.y,q.z);J.rotation.set(q.rx||0,q.ry||0,q.rz||0);J.scale.setScalar(q.s);J.updateMatrix();m.setMatrixAt(i,J.matrix);});m.instanceMatrix.needsUpdate=true;}
