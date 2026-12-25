// The milk: mud in the water with a lamp above it. Folds that roll, light that catches their tops, and now and then a shape.
import {THREE,PI,TAU,clamp,lerp,V} from "/kit.js";
import {tile} from "/film/surface.js";
const FR=`uniform sampler2D T;uniform float t,k,sp,gh,dim,sz;uniform vec3 g;uniform vec2 lamp;varying vec2 v;
 float F(vec2 p){return texture2D(T,p*.115).r*.58+texture2D(T,p*.29+.3).r*.29+texture2D(T,p*.71+.6).r*.13;}
 float fish(vec2 q){float b=length(q*vec2(1.,2.15))-.150;vec2 e=q-vec2(-.215,0.);float w=max(abs(e.y)-.028-.30*clamp(-e.x,0.,.2),abs(e.x)-.075);return min(b,w);}
 void main(){vec2 p=(v-.5)*vec2(1.7778,1.)*sz;
  vec2 q=vec2(F(p*1.5+t*vec2(.045,-.10)),F(p*1.5+vec2(3.7,1.3)+t*vec2(-.06,-.08)))-.5;
  vec2 a=p*1.9+q*2.6+t*vec2(.05,-.22);float d=F(a),u=F(a+(lamp-p)*.20),n=F(p*.9+q*1.7+t*vec2(-.13,-.40));
  float sh=clamp(.50+(d-u)*4.2,0.,1.),body=smoothstep(.22,.80,d);
  vec3 c=mix(vec3(.25,.205,.145),vec3(.93,.87,.76),clamp(.04+.70*sh+.36*body,0.,1.));c=mix(c,vec3(.97,.94,.88),smoothstep(.60,.88,n)*.40);
  float r=length((p-lamp)*vec2(.8,1.));c*=.70+.36*exp(-r*r*2.4)*(1.+.10*sin(t*1.7)+.06*sin(t*4.3));c+=vec3(.30,.15,.02)*exp(-r*r*9.)*.40;
  vec2 f=p-g.xy;float cs=cos(g.z),sn=sin(g.z);f=mat2(cs,sn,-sn,cs)*f;f.y+=.030*sin(f.x*13.+t*6.);float m=1.-smoothstep(-.075,.055,fish(f)+.10*(d-.5));c*=1.-gh*m*(.42+.38*body);
  float w=F(p*1.3+q*1.5+t*vec2(.03,-.12)),rise=smoothstep(-.10,.22,k*1.75-v.y*.72-.62*w),al=mix(rise,smoothstep(.46,.60,v.x+.34*(w-.5)+.035*sin(v.y*7.+t*.8)),sp);
  c=pow(max(c,0.),vec3(2.2))*1.25*dim;gl_FragColor=vec4(c,al);}`;
export function murk(o={}){return new THREE.ShaderMaterial({transparent:o.solid?false:true,depthTest:!!o.solid,depthWrite:!!o.solid,side:THREE.DoubleSide,uniforms:{T:{value:tile()},t:{value:0},k:{value:1},sp:{value:o.split?1:0},gh:{value:0},dim:{value:o.dim??1},sz:{value:o.sz||1},g:{value:V(0,0,0)},lamp:{value:new THREE.Vector2(...(o.lamp||[0,.34]))}},
 vertexShader:o.solid?"varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}":"varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy*2.,0.,1.);}",fragmentShader:o.solid?FR.replace("gl_FragColor=vec4(c,al)","gl_FragColor=vec4(c,1.)"):FR});}
export function veil(D,o={}){const m=murk(o),q=new THREE.Mesh(new THREE.PlaneGeometry(1,1),m);q.frustumCulled=false;q.renderOrder=99;q.castShadow=false;D.add(q);return{m,q,u:m.uniforms};}
