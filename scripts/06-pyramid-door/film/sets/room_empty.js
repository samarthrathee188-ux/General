// The great room before anybody knows what is in it. 77: he comes out into the dark and stands still; 78: where the coffin ought to be there is nothing; 79: it is in the floor; 80: sixty years later, measured: too wide by less than an inch.
import {THREE,PI,V,clamp,lerp,noise,rng,mesh,group,cam,sm,flick,aim,px,COF,room,coffin,rubbish,bundle,block,L,HZ,cnv} from "/film/room_kit.js";
import {track,solve} from "/film/rig.js";
import {HIT} from "/film/hits.js";
import {BZ,belzoni} from "/film/people.js";
import {arms,gripBar,lookAt,hisHand} from "/film/crew.js";
import {POSE,blendPose,clothPaint} from "/film/folk1818.js";
import {motes} from "/film/levering.js";
import {world,stand,REST} from "/film/room_wall.js";
import {spot} from "/film/room_names.js";
import {walker,gent,GB} from "/film/room_men.js";
const FLAT=blendPose(POSE.flat,POSE.rest,.35);
export async function make(env,b){const S=b.shot,D=world(env,{env:S==="80"?.05:.025});if(S==="77")return enter(D);if(S==="78")return nothing(D);if(S==="79")return sunk(D);if(S==="80")return wide(D);throw new Error("no shot "+S);}
const K0={k:260,west:"bare",south:"none",pulled:1};
// ---- 77
async function enter(D){await room(D,{...K0,hole:0});const H1=HIT["77 first pace"],H2=HIT["77 second"],H3=HIT["77 third"],ST=HIT["77 he stands still"];
 const go=walker([13.1,0],[-1,0],[[447.45,"L",.55],[H1,"R",1.25],[H2,"L",1.95],[H3+.05,"R",2.55],[ST,"L",2.62]],{start:{R:-.1,L:-.3},dur:.42,bend:.04});
 const cd=t=>{const p=go(t);return[p.pel[0]-.50,1.36+.012*Math.sin(t*6)*(1-sm(H3,ST+.4,t)),p.pel[2]+.13+.02*Math.exp(-Math.max(0,t-ST)*3)*Math.sin((t-ST)*8)];};
 const pose=t=>{const p=go(t),c=cd(t);p.br=.007*Math.sin(t*1.8);p.hd=[.0,-.02-.22*sm(450.1,451.4,t),0];p.hd[0]=.35*(sm(451.0,451.5,t)-2*sm(451.6,452.5,t)*.6);gripBar(BZ,p,{L:[[c[0],c[1]+.01,c[2]],[0,-1,0]]},1.13,.020);return p;};
 const P0=solve(BZ,pose(448.9)),B=belzoni(D,P0,{cell:.0095,head:{cell:.004,beard:{n:2500}}}),c=bundle(D,4,{I:3.4,decay:1.25,d:22,map:1024});
 // the end of the passage he comes out of: two edges and a lintel, black against the light
 const dk=new THREE.MeshStandardMaterial({color:"#4A4541",roughness:.7});dk.userData.kind="granite";
 const jm=group(D);for(const s of[-1,1])mesh(jm,new THREE.BoxGeometry(.5,3.4,1.6),dk,13.55,1.7,s*1.52);mesh(jm,new THREE.BoxGeometry(.5,1.4,4),dk,13.55,2.95,0);
 // what our eyes find when he has stood there for a second: from left to right
 const e1=new THREE.PointLight("#FFD9B0",0,20,.9),e2=new THREE.PointLight("#FFD9B0",0,20,.9);e1.position.set(6.5,1.9,1.0);e2.position.set(5.5,1.9,-1.0);D.add(e1,e2);const mo=motes(D,90,[9.0,1.6,0],[2.4,1.4,1.8],{size:.0032,a:.32,v:[-.01,-.004,.003]});
 const back=track([[446.7,0],[451.1,0],[452.7,1]]);
 return{scene:D,draw(s){const t=s.t,P=solve(BZ,pose(t)),w=cd(t),h=P.J.pel,k=back(t);B.pose(P,P,{L:POSE.grip,R:REST});c.position.set(w[0],w[1]-.075,w[2]);c.go(t,1,.25*clamp((ST-t)/.3)*sm(447,447.4,t));
  const o1=sm(450.95,451.9,t),o2=sm(451.5,452.55,t);e1.intensity=.95*o1*flick(t,1);e2.intensity=.95*o2*flick(t,2);mo(t);const x=Math.max(h[0],10.45)+lerp(2.05,3.0,k)+(h[0]-10.45)*.55*(h[0]>10.45?1:0),d=aim([x,lerp(1.5,1.42,k),lerp(.30,.45,k)],[h[0]-1.5,lerp(1.42,1.80,k),0],lerp(38,46,k),t);
  return{focus:d-1.4,ap:3,ao:.8,aoR:.15,ex:lerp(1.1,1.65,sm(450.6,452.5,t)),grain:.035,vig:.6,bloom:.42,th:1.2};}};}
// ---- 78. The room next door is not shown: what he expects is a drawing of ours, a stone box that stands on the floor, and it goes out when his light gets there
export function lineBox(D,w,h,l,o={}){const G=group(D),m=new THREE.MeshBasicMaterial({color:new THREE.Color("#FFFFFF").multiplyScalar(o.k||1),transparent:true,opacity:1,depthTest:o.over?false:true,depthWrite:false}),r=o.r||.007,E=(a,b)=>{const A=V(...a),B=V(...b),q=mesh(G,new THREE.CylinderGeometry(r,r,A.distanceTo(B)+r,8),m);q.position.copy(A).add(B).multiplyScalar(.5);q.quaternion.setFromUnitVectors(V(0,1,0),B.sub(A).normalize());q.castShadow=q.receiveShadow=false;q.renderOrder=8;};const X=w/2,Z=l/2;for(const y of[0,h])for(const s of[-1,1]){E([s*X,y,-Z],[s*X,y,Z]);E([-X,y,s*Z],[X,y,s*Z]);}for(const a of[-1,1])for(const b of[-1,1])E([a*X,0,b*Z],[a*X,h,b*Z]);if(o.wall){const e=o.wall;for(const s of[-1,1]){E([s*(X-e),h,-Z+e],[s*(X-e),h,Z-e]);E([-X+e,h,s*(Z-e)],[X-e,h,s*(Z-e)]);}}G.m=m;return G;}
async function nothing(D){await room(D,{...K0,k:340,hole:0});const T=457.5,bx=group(D,1.75,0,-.30),lb=lineBox(bx,1.05,1.0,2.35,{r:.0095,k:1.25,wall:.14});
 const a0={sR:[.55,-.30,.55],wR:[.1,0,0],eR:[.3,-1,-.1],dR:[-1,0,0],bR:[0,1,0]},G=group(D),A=arms(D,{sR:[11.2,1.05,-.95],wR:[10.2,1.3,-.5],eR:[.2,-1,-.3],dR:[-1,0,.2],bR:[0,1,0]},{only:"R",wool:1}),c=bundle(D,4,{I:1.5,decay:1.3,d:16});
 const up=track([[452,0],[456.65,0],[457.2,1],[460,1]]),run=track([[452,8.6],[456.75,8.6],[T-.02,1.2],[458.0,-.4],[460,-.5]]),sp=spot(D,"#FFDDB6",0,.30,{decay:.35,d:20}),wl=spot(D,"#FFDDB6",0,.42,{decay:.35,d:20}),fl=new THREE.PointLight("#FFCE9A",.0,14,1.0);fl.position.set(3,1.9,0);D.add(fl);const mo=motes(D,80,[7.5,1.5,0],[2.6,1.2,1.8],{size:.0034,a:.3});
 return{scene:D,draw(s){const t=s.t,u=up(t),h=[10.02+.01*Math.sin(t*1.7),1.12+.40*u+.008*Math.sin(t*2.1),-.40];A.pose({sR:[h[0]+.44,h[1]-.26-.05*u,h[2]-.30],wR:h,eR:[.2,-1,-.4],dR:[-1,0,.2],bR:[0,1,0]},{R:POSE.grip},{R:[[h[0],h[1]+.01,h[2]],[0,-1,0],.020]});c.position.set(h[0],h[1]-.075,h[2]);c.go(t,1,-.3*Math.sin(PI*clamp((t-456.65)/.7)));
  const x=run(t);sp.at([10.1,2.3,-.1],[x,0,0]);sp.angle=lerp(.24,.36,sm(456.8,T,t));sp.intensity=(1.5+1.0*sm(456.7,456.9,t))*flick(t);wl.at([9.5,1.9,0],[0,1.5,0]);wl.intensity=2.4*sm(T-.18,T+.25,t)*flick(t,1);fl.intensity=.30+.34*sm(T-.3,T+.2,t);
  const on=sm(454.05,454.65,t)*(1-sm(456.95,T+.02,t));lb.m.opacity=.80*on;lb.visible=on>.003;bx.scale.y=lerp(.6,1,sm(454.05,454.7,t));mo(t);const d=aim([11,1.6,0],[0,1.35,0],36,t);return{focus:d,ap:1,ao:.8,aoR:.2,ex:1.55,grain:.03,vig:.55,bloom:.42,th:1.2};}};}
// ---- 79. From the floor, at the far end of the coffin; he comes towards us along it
async function sunk(D){await room(D,{...K0,west:null,pulled:0});const C=coffin(D);rubbish(C,{y:-.45,n:20,bone:0});const HA=HIT["79 the last step stops half-way"],DR=HIT["79 wax drips"],X1=COF.x+COF.w/2;
 // dust of ages on the rim. A red line of light runs along it when his candles come down
 const rimR=X1,dir=[-1,0],from=[7.5,-.42],go=walker(from,dir,[[459.75,"R",.62],[460.28,"L",1.30],[460.82,"R",1.98],[461.36,"L",2.62]],{start:{R:-.1,L:.1},dur:.42,bend:.05}),io=u=>{u=clamp(u);return u*u*(3-2*u);};
 // the last step: the boot goes out over the edge, hangs there for half a second, is put back; then he goes down on one knee
 const hang=track([[HA-.42,1.98],[HA,3.62],[HA+.50,3.58],[HA+.92,2.78]]),hy=track([[HA-.42,.09],[HA-.15,.24],[HA,.20],[HA+.50,.19],[HA+.72,.17],[HA+.92,.09]]),kn=track([[462.6,0],[463.42,1]]),hip=track([[461.36,2.32],[HA,2.92],[HA+.50,2.86],[HA+1.0,2.62],[463.42,2.62],[463.8,2.62],[464.7,2.84]]),palm=track([[463.9,0],[464.62,.92],[464.8,1,"hit"],[466.2,1]]),wipe=track([[464.8,0],[465.05,0],[466.0,1]]);
 const c0=(t,p)=>{const k=kn(t);return[lerp(p.pel[0]-.50,X1+.20,k),lerp(1.22,.46,k)+.01*Math.sin(t*5),lerp(-.10,.14,k)];};
 const pose=t=>{let p;if(t<461.40)p=go(t);else{const h=hip(t),k=kn(t),x=from[0]-h;p=stand(x,from[1],-PI/2,{bend:.05+.42*k+.68*io((t-463.7)/1.0)});p.pel[1]=lerp(1.05,.56,k);p.rot[1]=lerp(.02,.30,k);p.aL=[from[0]-2.62+.10*k*0,.09,from[1]+.105];p.aR=[from[0]-hang(t),hy(t),from[1]-.105];p.kR=[-1,.25,-.18];p.kL=[-1,-.2,.15];p.tR=[-1,-.10+.25*io((t-HA+.3)/.3)*(1-io((t-HA-.5)/.4)),-.1];p.tL=[-1,-.1,.1];
   // left knee to the floor
   const kk=k;p.aL=[lerp(p.aL[0],p.aL[0]+.42,kk),lerp(.09,.13,kk),p.aL[2]];p.tL=[-1,lerp(-.1,-1.4,kk),.1];p.kL=[-1,lerp(-.2,-.9,kk),.15];}
  const c=c0(t,p),a=palm(t),w=wipe(t);gripBar(BZ,p,{L:[[c[0],c[1]+.01,c[2]],[0,-1,0]]},1.13,.020);if(t>463.4){const r0=p.wR,tp=[X1+.050-.02*w,.046,-.56-.26*w];p.wR=r0.map((v,i)=>lerp(v,tp[i],a)+(i===1?.10*Math.sin(PI*a):0));const m=io((t-463.4)/.7),L_=(u,v,k)=>u.map((q,i)=>lerp(q,v[i],k));p.dR=L_(p.dR,[-1,-.12,-.35],a);p.bR=L_(p.bR,[-.12,1,0],a);p.eR=L_(p.eR,[.7,.2,-.8],m);}
  p.hd=lookAt(BZ,p,[-1,lerp(-.25,-1.05,io((t-HA+.1)/.5)),.02+.12*kn(t)]);p.br=.006*Math.sin(t*2);return p;};
 const B=belzoni(D,solve(BZ,pose(462.9)),{cell:.0095,head:{cell:.0034,beard:{n:3600}}}),c=bundle(D,4,{I:1.8,decay:1.25,d:14,map:1024});const amb=new THREE.PointLight("#FFD9B0",.10,16,.9);amb.position.set(8,2.5,1);D.add(amb);
 // the line of light: brighter grains along three sides
 const gl=new THREE.PointLight("#FFD0A0",0,2.2,1.3);D.add(gl);const gx=track([[463.2,[X1-.02,.30,-1.7]],[463.75,[X1-.05,.26,-.4]],[464.2,[X1-.4,.24,.55]],[464.7,[COF.x-.35,.24,.62]],[466,[COF.x-.4,.26,.3]]]);
 // on "floor" its four sides light up one after another
 const rim=[[X1+.16,-.55,463.15,463.42],[COF.x+.1,COF.z-COF.l/2-.12,463.35,463.75],[COF.x-COF.w/2-.14,-.75,463.6,464.05],[COF.x,COF.z+COF.l/2+.14,463.9,464.4]].map(([x,z,a,b_])=>{const q=new THREE.PointLight("#FFC9A0",0,1.5,1.2);q.position.set(x,.34,z);D.add(q);return[q,a,b_];});
 const mo=motes(D,70,[5.2,.5,-.3],[1.8,.45,1],{size:.0018,a:.4,v:[-.02,-.004,.01]});
 return{scene:D,draw(s){const t=s.t,p=pose(t),P=solve(BZ,p),w=c0(t,p);B.pose(P,P,{L:POSE.grip,R:t>463.6?blendPose(REST,FLAT,palm(t)):REST});c.position.set(w[0],w[1]-.075,w[2]);c.go(t,1);gl.position.set(...gx(t));gl.intensity=.55*sm(463.15,463.5,t)*flick(t,2);mo(t);
  // repair 1: we rise with the light while he sinks, and look down into it: a box, and not a strip of red floor
  const up=sm(462.35,463.75,t),d=aim([COF.x-COF.w/2-lerp(.62,.95,up),lerp(.185,1.62,up),lerp(.98,1.42,up)],[lerp(X1+.75,COF.x+.42,up),lerp(.98,.02,up),lerp(-.36,-.46,up)],lerp(47,45,up),t);rim.forEach(([q,a,b_],i)=>{q.intensity=1.15*sm(a,b_,t)*flick(t,i+3);});return{focus:d-.55*(1-up),ap:4,ao:.9,aoR:.06,ex:1.5,grain:.03,vig:.55,bloom:.42,th:1.25};}};}
// ---- 80
const IN=.0254,CW=42*IN,DW=41.3*IN,DX=6.45,DH=1.22;
async function wide(D){await room(D,{...K0,north:0,pulled:0});const C=coffin(D);rubbish(C,{y:-.40,n:30,bone:0});const RD=HIT["80 the rod along the coffin"],R2=HIT["80 the rod across the door"],GO=HIT["80 the outline goes"],TO=HIT["80 it touches: too wide"];
 // the north wall with the way out in it, 41.3 inches between two sides of granite
 const {plaster,plasterMat}=await import("/film/room_kit.js");const w1=DX-DW/2-.42,w2=L-(DX+DW/2+.42),put=(w,h,x,y,sd,k=200)=>{const q=mesh(D,new THREE.PlaneGeometry(w,h),plasterMat(plaster(w,h,k,{seed:sd})),x,y,-HZ);q.castShadow=false;};put(w1,5.2,w1/2,2.6,61);put(w2,5.2,L-w2/2,2.6,62);put(DW+.84,5.2-DH-.42,DX,DH+.42+(5.2-DH-.42)/2,63);
 const gm=()=>{const m=new THREE.MeshPhysicalMaterial({color:"#8C857C",roughness:.42,clearcoat:.1});m.userData.kind="granite";return m;};for(const s of[-1,1])mesh(D,block(.42,DH,1.6,.003),gm(),DX+s*(DW/2+.21),DH/2,-HZ-.79);mesh(D,block(DW+.84,.42,1.6,.003),gm(),DX,DH+.21,-HZ-.79);const fl=mesh(D,new THREE.BoxGeometry(DW,.1,1.6),gm(),DX,-.052,-HZ-.8);const bk=mesh(D,new THREE.PlaneGeometry(3,3),new THREE.MeshBasicMaterial({color:"#020202"}),DX,1,-HZ-1.62);bk.castShadow=false;
 // he kneels at the long side of the coffin, his back half to us
 const X=COF.x+COF.w/2+.42,yaw=-PI/2-.25,rodA=t=>[COF.x+COF.w/2-.10,.028,COF.z],pose=t=>{const k=sm(RD-.65,RD,t),up=sm(R2-.5,R2-.1,t),p={pel:[X+.06,.47,-.35],rot:[yaw,.42,0],sp:[.52-.10*up+.05*k,.0,0],hd:[-.1,.30,0],shR:[0,.05],shL:[0,.05],aR:[X+.42,.11,-.52],aL:[X+.02,.09,-.02],kR:[-.7,-.8,-.2],kL:[-1,.5,.3],tR:[-.35,-1,0],tL:[-1,-.1,-.1],br:.004*Math.sin(t*2),eR:[.6,.4,-.8],eL:[.5,.4,.9]};const y=lerp(.42,.055,k)+.20*up,q=X-.36;
  gripBar(GB,p,{R:[[q,y,-.80],[0,.02,-1]],L:[[q,y,.06],[0,.02,-1]]},.98,.013);p.rod=[q,y];return p;};
 const G_=gent(D,solve(GB,pose(470)),{shirt:"#D9D2C2",trou:"#5A5348",braces:1,face:"salt",headO:{cell:.0036},skin:"#C69A7C",pL:POSE.grip});
 const rod=mesh(D,(()=>{const g=new THREE.BoxGeometry(.022,.011,1.52);return g;})(),(()=>{const[c,x]=cnv(64,1520);x.fillStyle="#C4A878";x.fillRect(0,0,64,1520);x.fillStyle="#1E1610";for(let i=0;i<150;i++)x.fillRect(0,i*10.13,i%10?18:i%50?40:64,i%10?1.3:2.4);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return new THREE.MeshStandardMaterial({map:t,roughness:.5});})());const br=new THREE.MeshStandardMaterial({color:"#C09A50",metalness:1,roughness:.35});for(const s of[-1,1])mesh(rod,new THREE.BoxGeometry(.024,.013,.04),br,0,0,s*.75);
 const sp=spot(D,"#E8EEF2",7.5,.85,{shadow:1,decay:.9,d:16}).at([8.6,3.0,1.9],[4.6,.2,-1.0]),l2=spot(D,"#E8EEF2",3.4,.70,{decay:.9,d:16}).at([7.7,1.7,.9],[DX,.7,-2.5]),am=new THREE.PointLight("#C9D6E0",.45,18,.6);am.position.set(6,3,.5);D.add(am);
 const ob=group(D),lb=lineBox(ob,CW,.92,2.60,{r:.0060,k:1.5,wall:COF.wall});
 // up out of the floor, across the room, against the two sides of the door
 const pt=track([[471.0,[COF.x,-.90,COF.z]],[471.9,[COF.x,.10,COF.z]],[GO,[COF.x,.11,COF.z]],[472.9,[DX-.35,.12,-.55]],[473.35,[DX,.10,-.68]],[TO,[DX,.08,-2.5+1.305],"hit"],[478,[DX,.08,-2.5+1.305]]]);
 // the close view: how much of it is outside
 const TH={f:[[1.12,1.42,.75],[1.18,1.45,.75],[1.22,1.45,.75],[1.26,1.45,.75]],th:[.30,.55,.02,.02],sp:[0,0,.02,.04]},JX=DX+DW/2,ex=(CW-DW)/2,cg=group(D),thumb=arms(D,{sR:[7.6,.70,-1.6],wR:[7.25,.60,-2.2],eR:[.3,-1,.3],dR:[-1,0,-.2],bR:[0,1,0]},{only:"R",grip:TH,wool:1,paint:clothPaint({c:"#D9D2C2",dark:"#5A5040",dust:"#B8AC96",dustK:.2}),hand:{skin:"#C69A7C",palm:"#CFA284",scale:.98,dirtK:.1,cell:.0018}});
 // the piece that does not go in, white and flat on the granite
 const RED=new THREE.MeshBasicMaterial({color:new THREE.Color("#E01C08").multiplyScalar(1.15),transparent:true,opacity:0,depthWrite:false});
 const ov=mesh(D,new THREE.PlaneGeometry(ex*2,.92),RED,JX+ex,.08+.46,-HZ+.013);ov.castShadow=ov.receiveShadow=false;const near=474.8;
 // repair 1: the end of the box that has to go in is a pale pane, and what lies on the granite at both sides of the door lights up red when it stops
 const RED2=RED.clone();RED2.depthTest=false;const pane=mesh(ob,new THREE.PlaneGeometry(CW,.92),new THREE.MeshBasicMaterial({color:"#FFFFFF",transparent:true,opacity:0,depthWrite:false}),0,.46,-1.30),over=[-1,1].map(q=>mesh(D,new THREE.PlaneGeometry(ex+.006,.92),RED2,DX+q*(DW/2+ex/2+.003),.08+.46,-HZ+.012));[pane,...over].forEach(o=>{o.castShadow=o.receiveShadow=false;o.renderOrder=9;});over.forEach(o=>o.renderOrder=12);
 return{scene:D,draw(s){const t=s.t,cl=t>=near;G_.pose(solve(GB,pose(t)),{R:POSE.grip,L:POSE.grip});const p=pose(t);rod.position.set(p.rod[0],p.rod[1],-.38);rod.rotation.set(0,0,0);
  const o=pt(t),sh=t>TO?Math.exp(-(t-TO)*9)*Math.sin((t-TO)*60)*.004:0;ob.position.set(o[0]+(cl?ex:0),o[1],o[2]+sh);const rc=t>TO?.085*Math.sin(PI*clamp((t-TO)/.34))*(t<TO+.34?1:0)+.022*Math.sin(PI*clamp((t-TO-.34)/.18)):0;ob.position.z+=rc;const on=sm(470.95,471.2,t);pane.material.opacity=.16*on*sm(472.9,TO,t);over.forEach(o=>o.visible=!cl);lb.m.opacity=.95*on;lb.visible=on>.01;lb.m.depthTest=t>471.0;
  // close: the box stands with its left side against the left side of the door, so that all that is too much is on the right
  ov.visible=cl;RED.opacity=.92;RED2.opacity=t<TO?0:1;lb.m.opacity*=cl?0:lerp(1,.62,sm(472.6,473.7,t));thumb.show(cl&&t>475.2);if(cl){const k=sm(475.38,475.80,t),x=JX+ex+.0,w=[lerp(x+.40,x+.105,k),.475,-HZ+.075];thumb.pose({sR:[w[0]+.50,w[1]-.28,w[2]+.20],wR:w,eR:[.2,-1,.2],dR:[-1,.10,-.05],bR:[0,.05,-1]},{R:TH});}
  let d;if(cl)d=aim([JX+.16,.62,-HZ+.70],[JX+.045,.545,-HZ],24,t,.0004);else{const k=sm(471.9,473.5,t);const kk=t>TO?.006*Math.exp(-(t-TO)*10)*Math.sin((t-TO)*55):0;d=aim([lerp(8.5,DX+.10,k),lerp(1.85,1.72,k)+kk,lerp(1.85,1.15,k)],[lerp(4.35,DX,k),lerp(.35,.60,k)+kk,lerp(-1.0,-2.5,k)],lerp(40,32,k),t);}
  const q=cl?px([JX+.03,.74,-HZ]):[960,300];return{focus:d,ap:cl?3:1,ao:.7,aoR:.1,ex:1.3,grain:.025,vig:.5,bloom:.3,th:1.3,at:{inch:[1180,215,1]}};}};}
