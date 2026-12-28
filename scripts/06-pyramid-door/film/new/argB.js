// KEY 5, second try. A tall thin man of about thirty in a passage that is too low for him, sitting on his heels, one hand on the wall, a candle in the other.
// He has just seen something, and he is thinking about it. What is special about him is in the long forearms, the collarbones and the way he folds himself; the face is a face.
import {THREE,V,clamp,lerp,noise,rng,mat,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {ell,cone,box,half,tube,curve,lin,mix} from "/film/clay.js";
import {cloth,hand,headOf,headFrame,handFrame,candle,candleLight,skullcap,skinPart,POSE,blendPose} from "/film/folk1818.js";
import {passage,slab,chock} from "/film/granite.js";
import {shortBeard} from "/film/face1818.js";
const lp=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.03;D.background=new THREE.Color("#040405");const t0=performance.now();passage(D);slab(D,.36);chock(D,-.50,.06,.36,3);chock(D,.50,-.02,.36,8);
 const P=group(D,0,0,1.02),sk="#6E4A35",ds="#26150E",WR=[.20,.13,.09];
 const J={pel:[0,.25,0],che:[.0,.61,.10],sR:[-.190,.790,.135],sL:[.190,.795,.145],eR:[-.375,.545,.215],wR:[-.513,.785,.385],eL:[.385,.560,.270],wL:[.330,.775,.475],kR:[-.155,.105,.50],kL:[.155,.105,.52]};
 // the shirt: one piece from the shoulders to the floor
 const sl=(s,e)=>[cone(s,lp(s,e,.5),.064,.074,{k:.045}),cone(lp(s,e,.5),lp(s,e,.92),.074,.080,{k:.03})];
 cloth(P,[{k:.03,s:[cone(J.pel,J.che,.175,.146,{k:.06,sq:[0,0,1,.86]}),cone(J.che,[0,.74,.145],.146,.118,{k:.06,sq:[0,0,1,.80]}),cone(J.sR,J.sL,.060,.060,{k:.06}),cone([-.07,.845,.165],J.sR,.042,.050,{k:.05}),cone([.07,.845,.170],J.sL,.042,.050,{k:.05}),...sl(J.sR,J.eR),...sl(J.sL,J.eL),
   cone(J.pel,J.kR,.135,.100,{k:.07}),cone(J.pel,J.kL,.135,.100,{k:.07}),ell([0,.12,.27],[.17,.085,.27],{k:.07}),ell([0,.05,.20],[.30,.06,.40],{k:.06}),half([0,1,0],.004,{op:-1,k:.004})]},
  {k:.007,op:-1,s:[cone(lp(J.sR,J.eR,.70),lp(J.sR,J.eR,1.25),.050,.082,{k:.01}),cone(lp(J.sL,J.eL,.70),lp(J.sL,J.eL,1.25),.050,.082,{k:.01})]},
  {k:.008,op:-1,s:[cone([0,.812,.205],[0,.96,.24],.060,.105,{k:.02}),cone([.004,.835,.262],[.006,.705,.262],.022,.006,{k:.018})]}],
  {c:"#8C816C",dark:"#2A1F15",dust:"#9A8E7A",dustK:.45,cell:.0062,sheen:.12,folds:[{a:[-.10,.76,.22],b:[.02,.40,.18],R:.20,n:19,amp:.0095,ph:2},{a:[.11,.77,.23],b:[.02,.38,.18],R:.20,n:18,amp:.0095,ph:8},{a:J.sR,b:J.eR,R:.12,n:21,amp:.0085,ph:4},{a:J.sL,b:J.eL,R:.12,n:21,amp:.0085,ph:7},{a:[-.14,.72,.13],b:[-.13,.60,.12],R:.10,n:20,amp:.006,x:1,ph:5},{a:[.14,.72,.14],b:[.13,.60,.12],R:.10,n:20,amp:.006,x:1,ph:6},{a:[-.16,.34,.06],b:[.16,.34,.08],R:.17,n:14,amp:.010,ph:1},{a:J.pel,b:J.kL,R:.17,n:22,amp:.010,ph:9},{a:J.pel,b:J.kR,R:.17,n:22,amp:.010,ph:3}]});
 // neck, shoulders and collarbones under it
 const cl=s=>[tube(curve([[s*.013,.830,.247],[s*.040,.838,.240],[s*.066,.834,.217],[s*.088,.816,.180]],8),[.0078,.0084,.0080,.0074,.0070,.0066,.0060,.0052,.0044],{k:.013}),cone([s*.030,.925,.190],[s*.140,.812,.135],.030,.020,{k:.035}),cone([s*.030,.93,.225],[s*.012,.836,.243],.0085,.0080,{k:.014})];
 skinPart(P,[{k:.02,s:[ell([0,.762,.148],[.105,.080,.082],{k:.03}),...cl(-1),...cl(1),cone([0,.95,.215],[0,.815,.185],.050,.060,{k:.03}),ell([0,.838,.262],[.0105,.012,.012],{op:-1,k:.014})]}],{skin:sk,dark:ds,cell:.0048,w:WR});
 // long arms: the swell of the forearm near the elbow, then thin and flat to the wrist, with its two bones
 const arm=(s,e,w,n)=>{const f=V(...w).sub(V(...e)).normalize(),u=V(...n).addScaledVector(f,-V(...n).dot(f)).normalize(),sd=f.clone().cross(u),o=(p,a,b)=>[p[0]+u.x*a+sd.x*b,p[1]+u.y*a+sd.y*b,p[2]+u.z*a+sd.z*b],m=k=>lp(e,w,k);
  skinPart(P,[{k:.012,s:[tube([s,lp(s,e,.35),lp(s,e,.7),lp(s,e,.92),e],[.041,.039,.034,.031,.0300],{k:.02}),ell(lp(e,s,-.02),[.0295,.0305,.0300],{k:.02}),tube([e,m(.14),m(.30),m(.50),m(.70),m(.88),w],[.0300,.0345,.0350,.0300,.0250,.0225,.0215],{k:.02}),
   tube([o(m(.45),.010,.010),o(m(.75),.009,.009),o(m(.97),.007,.009)],.0085,{k:.012}),ell(o(m(.955),.012,.013),[.0090,.0090,.0090],{k:.012}),tube([o(m(.55),-.012,-.004),o(m(.97),-.012,-.002)],.0035,{k:.010})]}],{skin:sk,dark:ds,cell:.0048,w:WR});};
 arm(J.sR,J.eR,J.wR,[1,0,.2]);arm(J.sL,J.eL,J.wL,[.8,.3,.5]);
 const HC={skin:"#6A4632",palm:"#9A7058",crease:"#24130C",nail:"#A88672",tip:"#85503C",thin:.88,old:.4,w:WR,cell:.0019,rough:.62,scale:1.08,wrist:.006,dirt:"#9A8E7A",dirtK:.28};
 const hR=hand(P,blendPose(POSE.flat,POSE.rest,.16),1,HC);handFrame(hR,[-.5125,.785,.385],[.05,.90,.42],[1,.02,-.12]);
 const hL=hand(P,POSE.grip,-1,{...HC,dirtK:.15,skin:"#5E3E2C",palm:"#7E5A46"}),d=V(-.60,.03,.80).normalize(),n=V(.80,0,.60).normalize();handFrame(hL,J.wL,[d.x,d.y,d.z],[n.x,n.y,n.z]);
 // the head, bent under the roof, a little to one side. He looks past the flame, at the room
 const H=headOf(P,"argian",{neck:.17,lid:.62,yaw:.10,pitch:-.13,brow:.6,tilt:.10},{scale:1.03,cell:.0017,stubble:.42,dust:"#A89C88",dustK:.34});headFrame(H,[.012,1.012,.285],[.34,-.20,1],[-.10,1,.16]);
 skullcap(H,H.H,{c:"#A79C86",low:.006,crumple:1.3});mesh(H,shortBeard(H.H,H.g,{n:5600,L:.0075}),H.hm);
 // the candle in his fist
 const g=V(...J.wL).addScaledVector(d,.078*1.08).addScaledVector(n,-.036*1.08),c=group(P,g.x,g.y-.052,g.z),cd=candle(c,{h:.150,r:.0125,seed:9,fh:.036,k:3.2,foot:0});c.rotation.z=.05;const l=candleLight(P,1.15,{d:6,decay:1.35,map:1024,soft:3});l.position.set(g.x-.006,g.y+.122,g.z);
 {const w=new THREE.PointLight('#FFB070',.020,.4,1.6);w.position.set(g.x+n.x*.012,g.y+.045,g.z+n.z*.012);P.add(w);const fl=new THREE.PointLight('#D8A070',.42,2.6,1.2);fl.position.set(.16,.36,1.10);P.add(fl);}
 // Belzoni's lamp on the other side of the slab: a thin line of light at the floor behind him
 {const m=new THREE.Mesh(new THREE.PlaneGeometry(1.0,.34),new THREE.MeshBasicMaterial({color:new THREE.Color("#FFC98E").multiplyScalar(.018)}));m.position.set(0,.17,-.22);D.add(m);const q=new THREE.PointLight("#FFC98E",.05,.7,1.6);q.position.set(0,.10,.30);D.add(q);}
 console.warn("argian 2 built",(performance.now()-t0).toFixed(0)+" ms");D.traverse(o=>{if(o.isLight&&o.castShadow){o.shadow.autoUpdate=false;o.shadow.needsUpdate=true;}});
 return{scene:D,draw(s){const w=s.cam==="argw",z=1.02;const f=w?dolly([.16,.42,z+2.45],[.16,.42,z+2.43],[.0,.60,z+.1],[.0,.60,z+.1],36,s,.002):dolly([.07,.80,z+1.50],[.07,.80,z+1.48],[-.060,.860,z+.25],[-.060,.860,z+.25],32.5,s,.002);return{focus:w?2.15:1.17,ap:w?3:6,ex:1.25,vig:.5,grain:.03,bloom:.24,th:1.5,ao:.7,aoR:.05};}};}
