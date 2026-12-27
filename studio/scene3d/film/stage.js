// The camera's glass and the lab: depth of field, bloom, film curve, grade, vignette, grain.
// Four more, asked for by name and off unless a shot asks (see studio/visual_words.json):
//   ao:.9            ambient occlusion: soft dark where things meet, in corners and folds. aoR is how far it reaches, in metres (.35)
//   rays:{at:[x,y,z],k:.8}   light shafts from ONE bright thing inside the picture, cut by whatever stands before it. k .3 to 1; above 1.5 it washes dark coats out
//   shutter:.5       motion blur. The shutter is open for this part of a frame; the shot is drawn 8 times (subs:n) and averaged
//   front:scene      thin, very bright things (sparks, rain in a beam) drawn after the lens blur, which would smear them. Their materials need depthTest:false
//   wet() in wet.js  a floor that reflects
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
 const H=()=>new THREE.WebGLRenderTarget(w>>1,h>>1,{type:THREE.HalfFloatType,depthBuffer:false});let X=null,XB=null,G=null,ACC=null;
 // where nearby surfaces hide the sky from this point: spiral of 14 looks at the depth around it (after McGuire's scalable ambient obscurance)
 const aoM=M(`uniform sampler2D z;uniform mat4 iP;uniform vec2 px;uniform float R,k,pj;varying vec2 v;vec3 P(vec2 u){vec4 c=iP*vec4(u*2.-1.,texture2D(z,u).x*2.-1.,1.);return c.xyz/c.w;}
 void main(){if(texture2D(z,v).x>.99999){gl_FragColor=vec4(1.);return;}vec3 p=P(v),r=P(v+vec2(px.x,0.))-p,l=p-P(v-vec2(px.x,0.)),u=P(v+vec2(0.,px.y))-p,d=p-P(v-vec2(0.,px.y));vec3 n=normalize(cross(abs(r.z)<abs(l.z)?r:l,abs(u.z)<abs(d.z)?u:d));
 float rad=clamp(R*pj/-p.z,3.,90.),a0=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))*6.283,s=0.;for(int i=0;i<14;i++){float a=(float(i)+.5)/14.,g=a*31.4+a0;vec3 q=P(v+vec2(cos(g),sin(g))*a*rad*px)-p;float vv=dot(q,q),vn=dot(q,n),f=max(R*R-vv,0.);s+=f*f*f*max((vn-.012*-p.z*.12-.004)/(.0002+vv),0.);}
 gl_FragColor=vec4(pow(max(0.,1.-s*8./(R*R*R*R*R*R*14.)*R),1.5));}`,{z:{value:A.depthTexture},iP:{value:new THREE.Matrix4()},px:{value:px},R:{value:.35},k:{value:1},pj:{value:1}});
 const aoB=M(`uniform sampler2D t,z;uniform vec2 px;uniform float n,f;varying vec2 v;float L(vec2 p){float d=texture2D(z,p).x;return n*f/(f-d*(f-n));}void main(){float d0=L(v),s=0.,w=0.;for(int i=-2;i<=2;i++)for(int j=-2;j<=2;j++){vec2 p=v+vec2(i,j)*px*2.;float k=max(.001,1.-abs(L(p)-d0)/(d0*.03+.01));s+=texture2D(t,p).x*k;w+=k;}gl_FragColor=vec4(s/w);}`,{t:{value:null},z:{value:A.depthTexture},px:{value:px},n:{value:.05},f:{value:900}});
 const aoC=M(`uniform sampler2D t,a;uniform float k;varying vec2 v;void main(){vec4 c=texture2D(t,v);float o=texture2D(a,v).x,l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c.rgb*mix(vec3(1.),vec3(o,o*.985+.015*o*o,o*.97+.03*o*o),k*(1.-.55*smoothstep(.6,2.5,l))),c.a);}`,{t:{value:null},a:{value:null},k:{value:1}});
 // march from every pixel toward the light and gather what gets through
 const rayM=M(`uniform sampler2D t;uniform vec2 L;uniform float th,rr;varying vec2 v;void main(){vec2 d=(L-v)/44.,p=v;vec3 s=vec3(0.);float k=1.,j=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))));p+=d*j;for(int i=0;i<44;i++){if(p.x>0.&&p.x<1.&&p.y>0.&&p.y<1.){vec3 c=min(texture2D(t,p).rgb,6.);s+=c*smoothstep(th,th*2.,max(c.r,max(c.g,c.b)))*k*(1.-smoothstep(rr*.6,rr,length((p-L)*vec2(1.78,1.))));}k*=.985;p+=d;}gl_FragColor=vec4(s/44.,1.);}`,{t:{value:null},L:{value:new THREE.Vector2()},th:{value:.9},rr:{value:.3}});let R1=null,R2=null;
 const addM=M(`uniform sampler2D t;uniform float k;varying vec2 v;void main(){gl_FragColor=vec4(texture2D(t,v).rgb*k,1.);}`,{t:{value:null},k:{value:1}});addM.blending=THREE.AdditiveBlending;addM.transparent=true;const lv=new THREE.Vector3();
 const pass=(m,to)=>{qm.material=m;r.setRenderTarget(to);r.render(qs,qc);};
 return{r,canvas:r.domElement,
 // one of the n drawings of a moving shot. k is its share of the light
 sub(scene,cam,k,first){ACC??=new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType,depthBuffer:false});r.setRenderTarget(A);r.clear();r.render(scene,cam);r.setRenderTarget(ACC);if(first)r.clear();r.autoClear=false;addM.uniforms.t.value=A.texture;addM.uniforms.k.value=k;pass(addM,ACC);r.autoClear=true;},
 draw(scene,cam,o={}){r.setRenderTarget(A);r.clear();r.render(scene,cam);let src=o.acc?ACC.texture:A.texture;const ap=o.ap??0;
  if(o.ao>0){X??=H();XB??=H();G??=new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType,depthBuffer:false});const u=aoM.uniforms;u.iP.value.copy(cam.projectionMatrixInverse);u.R.value=o.aoR??.35;u.pj.value=h/(2*Math.tan(cam.fov*Math.PI/360));pass(aoM,X);aoB.uniforms.t.value=X.texture;aoB.uniforms.n.value=cam.near;aoB.uniforms.f.value=cam.far;pass(aoB,XB);aoC.uniforms.t.value=src;aoC.uniforms.a.value=XB.texture;aoC.uniforms.k.value=o.ao;pass(aoC,G);src=G.texture;}
  if(ap>0){const u=dof.uniforms;u.n.value=cam.near;u.f.value=cam.far;u.fd.value=o.focus??3;u.ap.value=ap*w/1600;u.mx.value=(o.maxBlur??15)*w/1600;pass(dof,D);src=D.texture;}
  if(o.front){r.setRenderTarget(ap>0?D:o.ao>0?G:o.acc?ACC:A);r.autoClear=false;r.render(o.front,cam);r.autoClear=true;}
  bright.uniforms.t.value=src;bright.uniforms.th.value=o.th??1.1;pass(bright,B);blur.uniforms.t.value=B.texture;blur.uniforms.d.value.set(4/w*1.5,0);pass(blur,C);blur.uniforms.t.value=C.texture;blur.uniforms.d.value.set(0,4/h*1.5);pass(blur,B);
  if(o.rays?.k>0){const p=o.rays.at;lv.set(p.x??p[0],p.y??p[1],p.z??p[2]).project(cam);if(lv.z<1&&Math.abs(lv.x)<1.6&&Math.abs(lv.y)<1.6){rayM.uniforms.t.value=src;rayM.uniforms.L.value.set(lv.x*.5+.5,lv.y*.5+.5);rayM.uniforms.th.value=o.rays.th??.9;rayM.uniforms.rr.value=o.rays.r??.3;R1??=small();R2??=small();pass(rayM,R1);blur.uniforms.t.value=R1.texture;blur.uniforms.d.value.set(4/w*.7,0);pass(blur,R2);blur.uniforms.t.value=R2.texture;blur.uniforms.d.value.set(0,4/h*.7);pass(blur,R1);r.autoClear=false;addM.uniforms.t.value=R1.texture;addM.uniforms.k.value=o.rays.k*3/Math.max(.2,o.bloom??.55);pass(addM,B);r.autoClear=true;}}
  const u=lab.uniforms;u.t.value=src;u.b.value=B.texture;u.ex.value=o.ex??1;u.bl.value=o.bloom??.55;u.vg.value=o.vig??.75;u.time.value=(o.t??0)%7;u.gr.value=o.grain??.045;u.sat.value=o.sat??1;u.fade.value=o.fade??1;pass(lab,null);}};}
