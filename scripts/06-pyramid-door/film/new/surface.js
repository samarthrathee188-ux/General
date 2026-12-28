// Real surfaces are never one colour. One tiling texture, laid on every solid thing from three sides, gives steel its scratches,
// cloth its weave, skin its pores and sand its grain. Nothing is downloaded: the tile is drawn here, so nothing needs a licence.
import {THREE,rng,clamp,TAU} from "/kit.js";
let T=null;
export function tile(){if(T)return T;const n=512,d=new Uint8Array(n*n*4),r=rng(90210),L=new Float32Array(256*256);for(let i=0;i<L.length;i++)L[i]=r();
 const vn=(x,y,p)=>{const X=x*p,Y=y*p,i=Math.floor(X),j=Math.floor(Y),f=X-i,g=Y-j,u=f*f*(3-2*f),v=g*g*(3-2*g),q=(a,b)=>L[(((b%p)+p)%p)*256+(((a%p)+p)%p)];return(q(i,j)*(1-u)+q(i+1,j)*u)*(1-v)+(q(i,j+1)*(1-u)+q(i+1,j+1)*u)*v;};
 const c=document.createElement("canvas");c.width=c.height=n;const x=c.getContext("2d");x.fillStyle="#808080";x.fillRect(0,0,n,n);const at=(f)=>{for(const a of[-n,0,n])for(const b of[-n,0,n]){x.save();x.translate(a,b);f();x.restore();}};
 for(let i=0;i<190;i++){const X=r()*n,Y=r()*n,a=r()<.7?(r()-.5)*.5:r()*TAU,l=20+r()*r()*190,w=.5+r()*1.3,v=r()<.55?255:0,o=.10+.38*r(),k=(r()-.5)*24;at(()=>{x.strokeStyle=`rgba(${v},${v},${v},${o})`;x.lineWidth=w;x.beginPath();x.moveTo(X,Y);x.quadraticCurveTo(X+Math.cos(a)*l*.5+k,Y+Math.sin(a)*l*.5+k,X+Math.cos(a)*l,Y+Math.sin(a)*l);x.stroke();});}
 for(let i=0;i<520;i++){const X=r()*n,Y=r()*n,s=.6+r()*r()*5,o=.12+.4*r();at(()=>{x.fillStyle=`rgba(0,0,0,${o})`;x.beginPath();x.ellipse(X,Y,s,s*(.5+.5*r()),r()*3,0,TAU);x.fill();});}
 const sc=x.getImageData(0,0,n,n).data;
 for(let j=0;j<n;j++)for(let i=0;i<n;i++){const u=i/n,v=j/n,k=(j*n+i)*4;let a=0,g=.5;for(const p of[4,8,16,32,64]){a+=g*vn(u,v,p);g*=.5;}a=clamp((a/.97-.5)*1.9+.5);const gr=.45*vn(u,v,128)+.35*vn(u,v,256)+.20*r();
  const P=48,tw=Math.sin((u+v)*P*TAU*.5),wv=.5+.32*Math.sin(u*P*TAU)*Math.sin(v*P*TAU)+.18*tw*Math.sin((u-v)*P*TAU*.5)+.22*(gr-.5);
  d[k]=a*255;d[k+1]=clamp((gr-.5)*1.7+.5)*255;d[k+2]=clamp(wv)*255;d[k+3]=sc[k];}
 T=new THREE.DataTexture(d,n,n,THREE.RGBAFormat);T.wrapS=T.wrapT=THREE.RepeatWrapping;T.generateMipmaps=true;T.minFilter=THREE.LinearMipmapLinearFilter;T.magFilter=THREE.LinearFilter;T.anisotropy=1;T.needsUpdate=true;return T;}
// f tiles a metre; how far mottling, grain, weave and scratches move the colour (a), the shine (r) and the height in metres (b)
const K={
 skin: {f:6.5,a:[.09,.05,0,0],r:[.16,.20,0,0],b:[.0005,.00016,0,0]},
 cloth:{f:5.0,a:[.20,.08,.26,0],r:[0,0,.10,0],b:[.004,0,.0032,0]},
 wool: {f:15,a:[.10,.05,.20,0],r:[0,0,.08,0],b:[.0012,0,.0007,0]},  // cloth for the camera at arm's length
 felt: {f:9,a:[.14,.12,0,0],r:[0,.05,0,0],b:[.0005,.00012,0,0]},   // hats, and anything lit from behind: a deep weave sparkles there
 hair: {f:4.0,a:[.20,.26,0,.40],r:[0,.20,0,0],b:[0,.0014,0,.003]},
 metal:{f:1.7,a:[.26,.05,0,.34],r:[.30,.05,0,-.45],b:[.003,.0004,0,.0022]},
 hull: {f:.42,a:[.34,.10,0,.42],r:[.20,.05,0,.10],b:[.010,.002,0,.006]},
 rough:{f:1.9,a:[.20,.14,0,.10],r:[.06,.08,0,0],b:[.003,.0024,0,.0010]},
 wood: {f:1.3,a:[.24,.10,0,.45],r:[.10,0,0,.10],b:[.002,.001,0,.003]},
 granite:{f:2.1,a:[.26,.40,0,.05],r:[.10,.10,0,0],b:[0,0,0,0]},
 lime: {f:1.1,a:[.22,.18,0,.05],r:[.03,.03,0,0],b:[.006,.0016,0,.0012]},
 sand: {f:1.5,a:[.18,.22,0,.08],r:[0,0,0,0],b:[.012,.0016,0,.0010]},
 fish: {f:9,a:[.12,.12,.05,0],r:[-.20,.18,0,0],b:[.0010,.0003,.0003,0]},
 paper:{f:2.4,a:[.05,.06,0,.04],r:[0,0,0,0],b:[.0008,.0010,0,0]}};
export function detail(m,kind){const k=K[kind];if(!k||m.userData.dt)return m;m.userData.dt=kind;const was=m.onBeforeCompile,U={uDt:{value:tile()},uF:{value:k.f},uA:{value:new THREE.Vector4(...k.a)},uR:{value:new THREE.Vector4(...k.r)},uB:{value:new THREE.Vector4(...k.b)}};
 m.onBeforeCompile=(s,r)=>{was?.call(m,s,r);Object.assign(s.uniforms,U);
  s.vertexShader="varying vec3 vOp,vOn;\n"+s.vertexShader.replace("#include <begin_vertex>","#include <begin_vertex>\nvec3 dS=vec3(length(modelMatrix[0].xyz),length(modelMatrix[1].xyz),length(modelMatrix[2].xyz));vOp=position*dS;vOn=normal/dS;");
  s.fragmentShader="uniform sampler2D uDt;uniform float uF;uniform vec4 uA,uR,uB;varying vec3 vOp,vOn;vec4 gD;\n"+s.fragmentShader
   .replace("#include <color_fragment>","#include <color_fragment>\n{vec3 w=abs(normalize(vOn));w*=w;w*=w;w/=(w.x+w.y+w.z);vec3 p=vOp*uF;gD=texture2D(uDt,p.zy)*w.x+texture2D(uDt,p.xz+.37)*w.y+texture2D(uDt,p.xy+.71)*w.z-.5;gD+=(texture2D(uDt,p.xz*.19+.13)-.5)*w.y*vec4(1.1,.0,.0,.5);gD*=vec4(mix(1.,.72,w.y),1.,1.,mix(1.,.72,w.y));diffuseColor.rgb*=max(.12,1.+2.*dot(gD,uA));}")
   .replace("#include <roughnessmap_fragment>","#include <roughnessmap_fragment>\nroughnessFactor=clamp(roughnessFactor+dot(gD,uR),.05,1.);")
   .replace("#include <normal_fragment_maps>","#include <normal_fragment_maps>\n{float h=dot(gD,uB);vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition),R1=cross(sy,normal),R2=cross(normal,sx);float dt=dot(sx,R1)*faceDirection;vec3 gg=sign(dt)*(dFdx(h)*R1+dFdy(h)*R2);normal=normalize(abs(dt)*normal-gg);}");};
 const key=m.customProgramCacheKey?.bind(m);m.customProgramCacheKey=()=>(key?key():"")+"|dt";m.needsUpdate=true;return m;}
// after a set is built: everything that has not said what it is made of gets a sensible answer
export function dress(scene){scene.traverse(o=>{if(!o.isMesh||o.isInstancedMesh)return;for(const m of[].concat(o.material)){if(!m?.isMeshStandardMaterial||m.userData.dt||m.userData.plain||(m.emissiveMap&&!m.userData.kind))continue;if(m.transparent&&m.opacity<.6)continue;if(m.clearcoat>=.9&&m.roughness<.16)continue;
 detail(m,m.userData.kind||(m.map?"paper":m.metalness>=.2?"metal":"rough"));}});}
