// The camera's glass and the lab: depth of field, bloom, film curve, grade, vignette, grain.
import {THREE,clamp} from "/kit.js";
const Q=`varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}`;
export function stage(w,h){
 const r=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true,powerPreference:"high-performance"});r.setPixelRatio(1);r.setSize(w,h,false);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;r.toneMapping=THREE.NoToneMapping;
 const A=new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType,samples:4,depthTexture:new THREE.DepthTexture(w,h,THREE.UnsignedIntType)});
 const small=()=>new THREE.WebGLRenderTarget(w>>2,h>>2,{type:THREE.HalfFloatType,depthBuffer:false}),B=small(),C=small();
 const D=new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType,depthBuffer:false});
 const qs=new THREE.Scene(),qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1),qm=new THREE.Mesh(new THREE.PlaneGeometry(2,2));qm.frustumCulled=false;qs.add(qm);
 const M=(f,u)=>new THREE.ShaderMaterial({vertexShader:Q,fragmentShader:f,uniforms:u,depthTest:false,depthWrite:false});
 const px=new THREE.Vector2(1/w,1/h);
 // golden-angle gather. Radius from the thin-lens circle of confusion, in pixels.
 const dof=M(`uniform sampler2D t,z;uniform vec2 px;uniform float n,f,fd,ap,mx;varying vec2 v;float L(vec2 p){float d=texture2D(z,p).x;return n*f/(f-d*(f-n));}float coc(float d){return clamp(ap*abs(d-fd)/max(d,.01),0.,mx);}
 void main(){vec4 c=texture2D(t,v);float d0=L(v),r0=coc(d0),s=1.;vec3 a=min(c.rgb,12.);float an=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))*6.283;
 for(int i=0;i<26;i++){float k=sqrt((float(i)+.5)/26.)*mx,g=float(i)*2.39996+an;vec2 p=v+vec2(cos(g),sin(g))*k*px;float d=L(p),r=coc(d);if(d>d0+.02)r=min(r,r0*1.3);float w=smoothstep(k-1.2,k+1.2,r);a+=min(texture2D(t,p).rgb,12.)*w;s+=w;}gl_FragColor=vec4(a/s,1.);}`,{t:{value:A.texture},z:{value:A.depthTexture},px:{value:px},n:{value:.05},f:{value:900},fd:{value:3},ap:{value:0},mx:{value:14}});
 const bright=M(`uniform sampler2D t;uniform vec2 px;uniform float th;varying vec2 v;void main(){vec3 c=vec3(0);for(int i=0;i<4;i++){vec2 o=vec2(i<2?-1.:1.,(i==0||i==2)?-1.:1.);c+=min(texture2D(t,v+o*px*1.).rgb,8.);}c*=.25;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(th,th*2.2,l),1.);}`,{t:{value:null},px:{value:px},th:{value:1}});
 const blur=M(`uniform sampler2D t;uniform vec2 d;varying vec2 v;void main(){vec3 c=vec3(0);float s=0.;for(int i=-8;i<=8;i++){float w=exp(-float(i*i)/26.);c+=texture2D(t,v+d*float(i)).rgb*w;s+=w;}gl_FragColor=vec4(c/s,1.);}`,{t:{value:null},d:{value:new THREE.Vector2()}});
 const lab=M(`uniform sampler2D t,b;uniform float ex,bl,vg,time,gr,sat,fade;uniform vec3 lift,tint;varying vec2 v;
 vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+time*37.7)*43758.5453);}
 void main(){vec3 c=texture2D(t,v).rgb+texture2D(b,v).rgb*bl;c*=ex;vec2 q=(v-.5)*vec2(1.,.86);c*=mix(1.,smoothstep(.80,.18,length(q)),vg);c=aces(c*.86);c=pow(c,vec3(1./2.2));float l=dot(c,vec3(.3,.6,.1));c=mix(vec3(l),c,sat);c=mix(c+lift*(1.-l)*(1.-l),c*tint,smoothstep(.0,1.,l));c=mix(c,c*c*(3.-2.*c),.28);c+=(h(gl_FragCoord.xy)-.5)*gr*(1.-.5*l);gl_FragColor=vec4(c*fade,1.);}`,
 {t:{value:null},b:{value:C.texture},ex:{value:1},bl:{value:.55},vg:{value:.75},time:{value:0},gr:{value:.045},sat:{value:1},fade:{value:1},lift:{value:new THREE.Vector3(0,.006,.018)},tint:{value:new THREE.Vector3(1.02,1,.965)}});
 const pass=(m,to)=>{qm.material=m;r.setRenderTarget(to);r.render(qs,qc);};
 return{r,canvas:r.domElement,draw(scene,cam,o={}){r.setRenderTarget(A);r.clear();r.render(scene,cam);let src=A.texture;const ap=o.ap??0;
  if(ap>0){const u=dof.uniforms;u.n.value=cam.near;u.f.value=cam.far;u.fd.value=o.focus??3;u.ap.value=ap*w/1600;u.mx.value=(o.maxBlur??15)*w/1600;pass(dof,D);src=D.texture;}
  bright.uniforms.t.value=src;bright.uniforms.th.value=o.th??1.1;pass(bright,B);blur.uniforms.t.value=B.texture;blur.uniforms.d.value.set(4/w*1.5,0);pass(blur,C);blur.uniforms.t.value=C.texture;blur.uniforms.d.value.set(0,4/h*1.5);pass(blur,B);
  const u=lab.uniforms;u.t.value=src;u.b.value=B.texture;u.ex.value=o.ex??1;u.bl.value=o.bloom??.55;u.vg.value=o.vig??.75;u.time.value=(o.t??0)%7;u.gr.value=o.grain??.045;u.sat.value=o.sat??1;u.fade.value=o.fade??1;pass(lab,null);}};}
