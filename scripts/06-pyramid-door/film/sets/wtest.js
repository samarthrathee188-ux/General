import {THREE,V,lerp} from "/kit.js";
import {dolly} from "/film/cams.js";
import {solve} from "/film/rig.js";
import {WM,workman} from "/film/crew.js";
import {POSE} from "/film/folk1818.js";
export async function make(env){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.3;D.background=new THREE.Color("#556");
 const B=WM(1.66),pose=(x)=>({pel:[x,.42,0],rot:[Math.PI,.5,0],sp:[.4,0,0],hd:[0,-.2,0],shR:[0,.02],shL:[0,.02],wR:[x+.2,.35,-.62],wL:[x-.15,.35,-.62],eR:[.8,-.5,.3],eL:[-.8,-.5,.3],aR:[x+.10,.08,.36],aL:[x-.10,.08,.36],kR:[.2,-.4,-1],kL:[-.2,-.4,-1],tR:[.05,-.55,.35],tL:[-.05,-.55,.35],dR:[0,-.3,-1],bR:[.4,1,0],dL:[0,-.3,-1],bL:[-.4,1,0]});
 const t0=performance.now();for(const[x,o]of[[-.55,{}],[.55,{bare:1,cap:"n",capC:"#7A2E28"}]]){const P=solve(B,pose(x));workman(D,P,o).pose(P,P);}console.warn("two men",(performance.now()-t0).toFixed(0));
 const g=new THREE.Mesh(new THREE.PlaneGeometry(9,9),new THREE.MeshStandardMaterial({color:"#776"}));g.rotation.x=-Math.PI/2;g.receiveShadow=true;D.add(g);const l=new THREE.DirectionalLight("#fff",3);l.position.set(2,3,3);l.castShadow=true;const c=l.shadow.camera;c.left=c.bottom=-2;c.right=c.top=2;l.shadow.mapSize.set(2048,2048);l.shadow.normalBias=.01;D.add(l);
 return{scene:D,norecon:1,draw(s){const a=[[0,.9,2.4],[2.3,.8,.3],[-1.6,.6,-1.9],[0,.35,1.3]][Math.floor(s.t)]||[0,1,2.4],f=dolly(a,a,[0,.4,-.1],[0,.4,-.1],45,s,0);return{ex:1,ap:0,ao:.8,aoR:.1};}};}
