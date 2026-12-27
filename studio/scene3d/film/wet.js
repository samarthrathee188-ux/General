// A floor that reflects: rain on a street, a scrubbed deck, a polished table. The set is drawn a second time from under the floor,
// blurred by how rough the wet is, and shown more the flatter you look at it (the Fresnel effect).
//   const w=wet({y:0,at:[0,0],size:[14,20],rough:.35,puddles:.5,k:1}); scene.add(w)
import {THREE,PI} from "/kit.js";
import {Reflector} from "three/addons/objects/Reflector.js";
const shader={name:"wet",uniforms:{color:{value:null},tDiffuse:{value:null},textureMatrix:{value:null},rg:{value:.35},pd:{value:.5},k:{value:1},tm:{value:0}},
 vertexShader:`uniform mat4 textureMatrix;varying vec4 u;varying vec3 w;void main(){u=textureMatrix*vec4(position,1.);vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,
 fragmentShader:`uniform sampler2D tDiffuse;uniform float rg,pd,k,tm;varying vec4 u;varying vec3 w;float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
 void main(){vec2 q=w.xz;float m=n(q*.9)*.55+n(q*2.3)*.3+n(q*6.1)*.15,pool=smoothstep(1.-pd-.12,1.-pd+.12,m),film=mix(.32,1.,pool),r=mix(rg*2.4,rg*.35,pool);
 vec2 c=u.xy/u.w+(vec2(n(q*7.+tm*.6),n(q*7.+9.-tm*.5))-.5)*.012*(1.-.5*pool);float a0=h(gl_FragCoord.xy)*6.283;vec3 s=vec3(0.);float t=0.;for(int i=0;i<14;i++){float a=(float(i)+.5)/14.,g=float(i)*2.39996+a0;vec2 o=vec2(cos(g)*.35,sin(g))*sqrt(a)*r*.09;s+=min(texture2D(tDiffuse,c+o).rgb,10.);t+=1.;}
 vec3 e=normalize(cameraPosition-w);float f=.03+.97*pow(1.-clamp(e.y,0.,1.),4.);gl_FragColor=vec4(s/t,clamp(f*film*k*1.6,0.,.92));}`};
export function wet({y=0,at=[0,0],size=[12,12],rough=.35,puddles=.5,k=1,res=1024}={}){const m=new Reflector(new THREE.PlaneGeometry(...size),{shader,textureWidth:res,textureHeight:Math.round(res*9/16),clipBias:.003,multisample:0});
 m.rotation.x=-PI/2;m.position.set(at[0],y+.004,at[1]);const u=m.material.uniforms;u.rg.value=rough;u.pd.value=puddles;u.k.value=k;m.material.transparent=true;m.material.depthWrite=false;m.material.polygonOffset=true;m.material.polygonOffsetFactor=-2;m.renderOrder=2;m.flow=t=>{u.tm.value=t;};return m;}
