// 111b. The Italian who came in behind Belzoni: the same great room, seen from the passage. The traveller with the straw hat and the bag (giza_s5.js) walks in past us, stands still beside the light and looks round; Belzoni, already inside, looks over his shoulder. No face of the Italian: nobody drew him
import {THREE,PI,V,clamp,lerp,mesh,group,sm,flick,aim,room,bundle} from "/film/room_kit.js";
import {track,solve} from "/film/rig.js";
import {HIT} from "/film/hits.js";
import {BZ,belzoni} from "/film/people.js";
import {gripBar} from "/film/crew.js";
import {POSE} from "/film/folk1818.js";
import {motes} from "/film/levering.js";
import {world,stand,REST} from "/film/room_wall.js";
import {walker} from "/film/room_men.js";
import {TB,traveller,bag} from "/film/giza_s5.js";
export async function make(env,b){if(b.shot!=="111b")throw new Error("no shot "+b.shot);const D=world(env,{env:.03});await room(D,{k:260,west:"bare",south:"none",pulled:1,hole:0});
 const ST=HIT["111 Frediani lights up"]??695.12;
 // the end of the passage, as in 77: two edges and a lintel
 const dk=new THREE.MeshStandardMaterial({color:"#5A5049",roughness:.7});dk.userData.kind="granite";for(const s of[-1,1])mesh(D,new THREE.BoxGeometry(.5,3.4,1.9),dk,13.55,1.7,s*1.67);mesh(D,new THREE.BoxGeometry(.5,1.4,5),dk,13.55,2.95,0);mesh(D,new THREE.BoxGeometry(6,.1,3),dk,16.5,-.052,0);
 const z0=.10,go=walker([15.15,z0],[-1,0],[[692.52,"L",.30],[693.06,"R",.90],[693.60,"L",1.48],[694.14,"R",2.04],[694.66,"L",2.50],[ST,"R",2.56]],{start:{R:.0,L:-.30},dur:.42,dy:-.165,w:.085,up:.06,bend:.05});
 const look=track([[692,.0],[694.9,.0],[695.55,.52],[696.0,.52],[696.9,-.30]]),nod=track([[692,.10],[694.9,.10],[695.5,-.20],[697,-.26]]);
 const pose=t=>{const p=go(t),[x,,z]=p.pel,sw=.035*Math.sin((t-692.52)*PI/.54)*(1-sm(694.7,695.2,t));p.shR=[-.03,0];p.hd=[look(t),nod(t),0];p.br=.0045*Math.sin(t*1.9);
  p.wR=[x-.02+sw,.765,z-.315];p.eR=[.55,-.2,-.8];p.dR=[-.05,-1,-.04];p.bR=[0,.05,-1];
  p.wL=[x-.40,1.12+.008*Math.sin(t*6),z+.20];p.eL=[.35,-1,.35];p.dL=[-.9,.1,-.25];p.bL=[.1,.05,1];return p;};
 const P0=(()=>{const p=pose(690);const[x,,z]=p.pel;p.wR=[x-.05,.98,z-.52];p.eR=[.5,.1,-1];p.wL=[x-.05,.98,z+.52];p.eL=[.5,.1,1];p.hd=[0,0,0];return solve(TB,p);})();
 const T=traveller(D,P0,{cell:.0078}),BG=(T.hat.children.slice(-2).forEach(q=>{q.visible=false;}),bag(D)),c1=bundle(D,1,{I:.85,decay:1.3,d:12,map:1024,h:.13});
 // Belzoni: a few steps ahead, his candles held up before him; he hears the feet and looks round
 const turn=track([[690,0],[694.15,0],[694.7,1],[698,1]]),by=t=>{const k=turn(t),p=stand(10.1,-1.20,-PI/2+.30+.42*k,{br:.007*Math.sin(t*1.7)});p.sp=[.04,.30*k,0];p.hd=[1.0*k,.05-.02*k,0];gripBar(BZ,p,{L:[[9.55,1.55+.01*Math.sin(t*2.2),-.72],[0,-1,0]]},1.13,.020);return p;};
 const B=belzoni(D,solve(BZ,by(692)),{cell:.0095,head:{cell:.004,beard:{n:2500}}}),c=bundle(D,4,{I:3.2,decay:1.2,d:22,map:1024});
 // what our own lamp would do, a step behind him: just enough for straw and wool
 const fl=new THREE.PointLight("#FFCE9A",3,9,1.3);D.add(fl);const fr=new THREE.PointLight("#FFD9B0",.8,16,.9);fr.position.set(6.2,1.9,.6);D.add(fr);
 const mo=motes(D,80,[11.6,1.5,0],[2.2,1.2,1.6],{size:.0030,a:.32,v:[-.01,-.004,.003]}),cx=track([[692.4,17.55],[695.4,15.65],[697,15.45]]);
 return{scene:D,draw(s){const t=s.t,P=solve(TB,pose(t)),Pl=solve(TB,pose(t-.07));T.pose(P,Pl);T.hatOn(P);
  const w=P.J.wR,h=[w[0]+.006,w[1]-.066,w[2]];BG.position.set(h[0],h[1]-.345,h[2]);BG.rotation.set(0,PI/2,.07*Math.sin((t-692.6)*PI/.54)*(1-sm(694.8,695.5,t)));BG.sink(0);
  const q=P.J.wL;c1.position.set(q[0]-.075,q[1]-.01,q[2]-.02);c1.go(t,1,.22*(1-sm(694.7,695.1,t)));
  const Pb=solve(BZ,by(t));B.pose(Pb,Pb,{L:POSE.grip,R:REST});const a=by(t).wL;c.position.set(9.55,1.475+.01*Math.sin(t*2.2),-.72);c.go(t,1,0);
  const x=cx(t);fl.position.set(P.J.hd[0]+1.7,2.15,1.0);fl.intensity=3.0*flick(t,3);fr.intensity=.8*flick(t,1);mo(t);
  const d=aim([x,1.42,.42],[x-3.2,lerp(1.22,1.30,sm(694,696,t)),lerp(-.02,-.14,sm(694,695.5,t))],36,t);
  return{focus:P.J.hd[0]>0?Math.abs(x-P.J.hd[0]):d,ap:2,ao:.8,aoR:.06,ex:1.4,grain:.035,vig:.55,bloom:.42,th:1.2};}};}
