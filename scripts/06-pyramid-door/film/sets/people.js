// The people of this film as bodies that move (rig.js): what each of them is made of. One place, so that a man is the same man in every shot.
import {THREE,V,clamp,lerp,noise,rng,mesh,group} from "/kit.js";
import {ell,cone,box,half,tube,curve,field,lin,mix,bind,carry,flesh} from "/film/clay.js";
import {hand,headOf,handFrame,clothMat,clothPaint,skullcap,POSE,blendPose} from "/film/folk1818.js";
import {liveHead} from "/film/live.js";
import {handBones} from "/film/palm.js";
import {build,solve,skin,on,track} from "/film/rig.js";
export const lp=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));
const dirOf=(P,k,v)=>{const w=new THREE.Vector3(...v).applyQuaternion(P.Q[k]);return[w.x,w.y,w.z];};
const ring=(P,k,c,r,rz,n=17,wob=0)=>Array.from({length:n},(_,i)=>{const a=i/(n-1)*6.28319;return P.at(k,[c[0]+Math.cos(a)*r,c[1]+wob*Math.sin(a*2+1),c[2]+Math.sin(a)*rz]);});
// a head from face1818.js looks along +x; the rig's head looks along +z with its left at +x
const HQ=new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(V(0,0,1),V(0,1,0),V(-1,0,0)));
export function wear(g,P,off=[0,0,0]){g.quaternion.copy(P.Q.hd).multiply(HQ);const p=P.at("hd",off);g.position.set(...p);return g;}
// a hand that changes its pose without being found again
export function liveHand(parent,p0,s,o={}){const h=hand(parent,p0,s,o);const g=h.m.geometry;bind(g,handBones(p0,s),o.sig||.006);h.m.frustumCulled=false;h.to=p=>{carry(g,handBones(p,s));return h;};h.set=(w,d,b)=>handFrame(h,w,d,b);return h;}
// ---- Giovanni Belzoni in Egypt: 1.99 m, blue-black wool coat to the middle of the thigh, a sash, wide trousers, boots .34 m, a huge pale turban
export const BZ=build(1.99,{sw:.212,hw:.108});
export function belzoni(D,P0,o={}){const c=o.cell||.0085,X={P0};
 // the sash lies ON the coat and is one surface with it, so that the coat can never come through
 const sash=(P,x)=>{const f=dirOf(P,"wst",[0,0,1]);return[on("pel",cone(P.at("pel",[0,.052,0]),P.at("pel",[0,.10,0]),.209+x,.210+x,{k:.02,sq:[...f,.83]})),on("wst",cone(P.at("wst",[0,-.03,0]),P.at("wst",[0,.012,0]),.210+x,.208+x,{k:.03,sq:[...f,.83]}))];};
 const coat=P=>{const J=P.J,br=P.p.br||0,f=dirOf(P,"wst",[0,0,1]),sq=[...f,.80],fc=dirOf(P,"che",[0,0,1]);const th=(S,e)=>[on("th"+S,cone(J["h"+S],lp(J["h"+S],J["k"+S],.60),.142,.150,{k:.06})),on("th"+S,cone(lp(J["h"+S],J["k"+S],.3),lp(J["h"+S],J["k"+S],.72),.146,.142,{k:.05}))];
  return[{k:.02,s:[on(["pel","wst","che"],cone(P.at("pel",[0,.03,0]),P.at("che",[0,-.02,0]),.196+br*.4,.206+br,{k:.05,sq})),on("che",cone(P.at("che",[0,-.02,-.005]),P.at("che",[0,.14,-.01]),.206+br,.190+br*.8,{k:.05,sq:[...fc,.78]})),on(["che","nk"],cone(P.at("che",[0,.10,-.02]),P.at("nk",[0,-.01,0]),.150,.082,{k:.07})),
    on("che",ell(P.at("che",[-.095,.115,-.085]),[.105,.13,.060],{k:.05,m:P.m("che")})),on("che",ell(P.at("che",[.095,.115,-.085]),[.105,.13,.060],{k:.05,m:P.m("che")})),
    on(["shR","che","shL"],cone(J.sR,J.sL,.094,.094,{k:.08})),on("uaR",cone(J.sR,J.eR,.092,.069,{k:.05})),on("faR",cone(J.eR,lp(J.eR,J.wR,.80),.069,.052,{k:.03})),on("uaL",cone(J.sL,J.eL,.092,.069,{k:.05})),on("faL",cone(J.eL,lp(J.eL,J.wL,.80),.069,.052,{k:.03})),
    on("pel",ell(P.at("pel",[0,-.03,-.030]),[.195,.150,.165],{k:.06,m:P.m("pel")})),...th("R"),...th("L")]},{k:.004,s:sash(P,0)}];};
 const J=P0.J,F=[{a:J.sR,b:J.eR,R:.15,n:24,amp:.011,ph:1},{a:J.sL,b:J.eL,R:.15,n:24,amp:.011,ph:4},{a:J.eR,b:J.wR,R:.12,n:28,amp:.007,ph:2},{a:J.eL,b:J.wL,R:.12,n:28,amp:.007,ph:5},
  // from the armpits to the small of the back, and down the back: cloth hangs from the shoulders
  {a:P0.at("che",[-.19,.12,-.10]),b:P0.at("wst",[-.03,-.05,-.17]),R:.20,n:15,amp:.016,ph:3},{a:P0.at("che",[.19,.12,-.10]),b:P0.at("wst",[.03,-.05,-.17]),R:.20,n:15,amp:.016,ph:8},{a:P0.at("nk",[0,-.05,-.07]),b:P0.at("wst",[0,0,-.18]),R:.13,n:18,amp:.010,ph:6},
  {a:P0.at("pel",[-.10,.02,-.17]),b:lp(J.hR,J.kR,.7),R:.24,n:15,amp:.014,ph:9},{a:P0.at("pel",[.10,.02,-.17]),b:lp(J.hL,J.kL,.7),R:.24,n:15,amp:.014,ph:7},
  // crushed cloth in the bend of a joint: deep when it is bent, gone when it is straight
  ...["R","L"].flatMap((S,i)=>[{a:lp(J["e"+S],J["s"+S],.38),b:lp(J["e"+S],J["w"+S],.40),R:.12,n:26,amp:.013,x:1,ph:11+i,g:"e"+S},{a:P0.at("che",[(i?1:-1)*.20,.20,.02]),b:lp(J["s"+S],J["e"+S],.45),R:.15,n:22,amp:.012,x:1,ph:14+i,g:"s"+S}]),
  {a:P0.at("pel",[0,.02,-.14]),b:P0.at("che",[0,.0,-.16]),R:.26,n:17,amp:.011,x:1,ph:17,g:"w"}];
 const cs=(a,b,c)=>{const u=V(...a).sub(V(...b)).normalize(),v=V(...c).sub(V(...b)).normalize();return u.dot(v);};const gain=P=>{const J=P.J,r={};for(const S of["R","L"]){r["e"+S]=clamp(.55+.75*cs(J["s"+S],J["e"+S],J["w"+S]),0,1.25);r["s"+S]=clamp(.5+.6*cs(J.pel,J["s"+S],J["e"+S])*-1,.1,1.1);}r.w=clamp(.75-1.1*((P.p.sp?.[0])||0),.12,1.1);return r;};
 const sA=V(...P0.at("pel",[0,0,0])),sU=V(0,1,0).applyQuaternion(P0.Q.pel),inS=(x,y,z)=>{const a=x-sA.x,b=y-sA.y,d=z-sA.z,u=a*sU.x+b*sU.y+d*sU.z,r=Math.hypot(a-u*sU.x,b-u*sU.y,d-u*sU.z);return r>.27?0:clamp((u-.040)/.006)*clamp((.158-u)/.006);},wool=clothPaint({c:"#26324A",dark:"#04050A",dust:"#A39A88",dustK:o.dust??.34}),red=clothPaint({c:"#4E3226",dark:"#0E0604",dust:"#8E8678",dustK:.10});
 F.push({a:P0.at("pel",[-.3,.05,-.16]),b:P0.at("pel",[.3,.11,-.16]),R:.12,n:46,amp:.011,ph:3},{a:P0.at("pel",[-.3,.10,.14]),b:P0.at("pel",[.3,.05,.14]),R:.12,n:46,amp:.009,ph:5});
 X.coat=skin(D,P0,coat,{paint:(x,y,z,a,b,d,oc)=>{const k=inS(x,y,z);return k<=0?wool(x,y,z,a,b,d,oc):k>=1?red(x,y,z,a,b,d,oc):mix(wool(x,y,z,a,b,d,oc),red(x,y,z,a,b,d,oc),k);},cell:c,sheen:.12,sheenC:"#6A7690",folds:F,gain,loose:o.loose,hit:o.hit,sig:.024,wr:{cell:.017,slack:(x,y,z)=>lerp(.15,.03,inS(x,y,z)),out:.045,in:.010,it:40,bend:.25},...o.coat});
 const trou=P=>{const J=P.J,L=S=>[on("th"+S,cone(lp(J["h"+S],J["k"+S],.35),J["k"+S],.118,.098,{k:.04})),on("sn"+S,cone(J["k"+S],lp(J["k"+S],J["a"+S],.62),.100,.088,{k:.05}))];return[{k:.02,s:[...L("R")]},{k:.004,s:L("L")}];};
 X.trou=skin(D,P0,trou,{c:o.trouC||"#6E6656",dark:"#1C1710",dustK:.2,cell:c*1.1,folds:["R","L"].flatMap((S,i)=>[{a:lp(J["h"+S],J["k"+S],.4),b:J["k"+S],R:.17,n:20,amp:.012,ph:i*3},{a:J["k"+S],b:J["a"+S],R:.15,n:24,amp:.010,x:1,ph:4+i}]),hit:o.hit,wr:{cell:.018,slack:.16,out:.04,it:36,bend:.25},...o.trou});
 const boot=P=>{const J=P.J,B=S=>{const a=J["a"+S],t=J["t"+S],k=J["k"+S],d=V(...t).sub(V(...a)).normalize(),u=V(...k).sub(V(...a)).normalize(),dn=u.clone().addScaledVector(d,-u.dot(d)).normalize().negate(),p=(f,h)=>[a[0]+d.x*f+dn.x*h,a[1]+d.y*f+dn.y*h,a[2]+d.z*f+dn.z*h];return[on("sn"+S,cone(lp(a,k,.55),lp(a,k,.05),.080,.060,{k:.03})),on("ft"+S,cone(p(-.035,.025),p(.13,.030),.046,.047,{k:.04})),on("ft"+S,cone(p(.10,.035),p(.215,.045),.049,.040,{k:.03,sq:[dn.x,dn.y,dn.z,.80]})),on("ft"+S,box(p(.085,.082),[.036,.150,.004],.008,{k:.006,m:new THREE.Matrix4().makeBasis(d.clone().cross(dn).normalize(),d,dn.clone().cross(d).cross(d).normalize().negate())})),on("ft"+S,box(p(-.045,.094),[.030,.030,.010],.006,{k:.004,m:new THREE.Matrix4().makeBasis(d.clone().cross(dn).normalize(),d,dn.clone().cross(d).cross(d).normalize().negate())}))];};return[{k:.004,s:B("R")},{k:.004,s:B("L")}];};
 X.boot=skin(D,P0,boot,{c:"#33251A",dark:"#0A0604",dust:"#A3957C",dustK:.5,cell:c*.75,mat:clothMat({rough:.62,kind:"felt",sheen:0}),folds:["R","L"].map((S,i)=>({a:lp(J["a"+S],J["k"+S],.5),b:J["a"+S],R:.10,n:30,amp:.005,x:1,ph:i})),sig:.014});
 // shirt collar and neckcloth: they go with the neck and hide where it turns
 const col=P=>[{k:.012,s:[on("nk",tube(ring(P,"nk",[0,.018,.012],.078,.080,17,.004),.022,{k:.01})),on(["che","nk"],tube(ring(P,"nk",[0,-.012,.004],.094,.090),.018,{k:.02}))]}];
 X.col=skin(D,P0,col,{c:"#1E2840",dark:"#030304",dustK:.2,cell:c*.6});const lin_=P=>[{k:.008,s:[on("nk",tube(ring(P,"nk",[0,.045,.016],.069,.073),.010,{k:.01}))]}];X.lin=skin(D,P0,lin_,{c:"#CFC4AC",dark:"#4A3A2A",dustK:.3,cell:c*.5});
 // shirt cuffs
 const cuf=P=>["R","L"].map(S=>({k:.003,s:[on("fa"+S,cone(lp(P.J["e"+S],P.J["w"+S],.74),lp(P.J["e"+S],P.J["w"+S],o.cuff||.93),.046,o.cuff?.040:.037,{k:.01}))]}));X.cuf=skin(D,P0,cuf,{c:"#C9BEA6",dark:"#3A2E22",cell:c*.55,folds:["R","L"].map(S=>({a:lp(J["e"+S],J["w"+S],.9),b:J["w"+S],R:.06,n:44,amp:.002,x:1}))});
 X.head=(o.talk?liveHead:headOf)(D,"belzoni",{lid:.62,yaw:.2,...o.eyes},{talk:1,beard:{n:5200},tache:{},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F"},scale:1.10,...o.head});
 const HC={skin:"#C08A66",palm:"#D9A98A",scale:1.13,dirt:"#8F846F",dirtK:.35,cell:.0021,...o.hand};X.hR=liveHand(D,blendPose(POSE.flat,POSE.rest,.5),1,HC);X.hL=liveHand(D,blendPose(POSE.flat,POSE.rest,.5),-1,HC);
 X.pose=(P,Pl,h={},face)=>{for(const k of["coat","trou","boot","col","lin","cuf"])X[k].pose(P,Pl);wear(X.head,P,[0,0,0]);if(face){const q=P.p.hd;X.head.set({...face,neck:[q[0]*.55,-q[1]*.5,q[2]*.5]});}if(Pl)X.head.quaternion.slerp(Pl.Q.hd.clone().multiply(HQ),.6);for(const S of["R","L"]){const H=X["h"+S],p=P.p;if(h[S])H.to(h[S]);H.set(P.J["w"+S],p["d"+S],p["b"+S]);}return X;};
 X.ms=()=>["coat","trou","boot","col","lin","cuf"].reduce((a,k)=>a+X[k].ms,0);X.cells=()=>["coat","trou","boot","col","lin","cuf"].reduce((a,k)=>a+X[k].userData.cells,0);return X;}
// ---- Argian: very tall, very thin, about thirty; one long shirt of washed cotton, collarbones in the neck of it, long bare forearms
export const AR=build(2.0,{sw:.182,hw:.10,ua:.345,fa:.318,th:.50,sn:.49});
export function argian(D,P0,o={}){const X={P0},c=o.cell||.0072,sk="#6C4C39",ds="#26150E",WR=[.15,.11,.08];
 // places on the chest, measured from between the shoulders in the drawing of him that was approved (film/rough/argian-second-try.jpg), which leans .31
 const ch=(P,v)=>{const dy=v[1]-.79,dz=v[2]-.14;return P.at("che",[v[0],AR.su+dy*.952+dz*.305,dz*.952-dy*.305]);};
 const shirt=P=>{const J=P.J,f=dirOf(P,"wst",[0,0,1]),fc=dirOf(P,"che",[0,0,1]),br=P.p.br||0;const sl=S=>[on("ua"+S,cone(J["s"+S],lp(J["s"+S],J["e"+S],.5),.062,.066,{k:.045})),on("ua"+S,cone(lp(J["s"+S],J["e"+S],.5),lp(J["s"+S],J["e"+S],.92),.066,.070,{k:.03}))];
  return[{k:.03,s:[on(["pel","wst","che"],cone(J.pel,P.at("che",[0,.02,0]),.172,.144+br*.5,{k:.06,sq:[...f,.84]})),on("che",cone(P.at("che",[0,.02,0]),P.at("che",[0,.165,.0]),.144+br,.120,{k:.06,sq:[...fc,.80]})),on(["shR","che","shL"],cone(J.sR,J.sL,.058,.058,{k:.06})),on("che",cone(ch(P,[-.066,.845,.165]),J.sR,.040,.050,{k:.05})),on("che",cone(ch(P,[.066,.845,.168]),J.sL,.040,.050,{k:.05})),...sl("R"),...sl("L"),
    on("thR",cone(J.hR,lp(J.hR,J.kR,1.0),.130,.098,{k:.07})),on("thL",cone(J.hL,lp(J.hL,J.kL,1.0),.130,.098,{k:.07})),...[[.30,.080,.02],[.62,.074,.02],[.92,.060,.03]].map(([u,r,dn])=>{const a=lp(J.hR,J.kR,u),b=lp(J.hL,J.kL,u);a[1]=Math.max(r*.8,a[1]-dn);b[1]=Math.max(r*.8,b[1]-dn);return on(["thR","thL"],cone(a,b,r,r,{k:.09}));}), // the cloth hangs from one thigh to the other
    on("pel",ell([J.pel[0],Math.max(.050,J.pel[1]-.20),J.pel[2]+.14],[.27,.050,.33],{k:.06}))]},
   {k:.007,op:-1,s:["R","L"].map(S=>on("ua"+S,cone(lp(J["s"+S],J["e"+S],.66),lp(J["s"+S],J["e"+S],1.30),.044,.060,{k:.006})))},
   {k:.008,op:-1,s:[on("che",cone(ch(P,[0,.812,.205]),ch(P,[0,.96,.24]),.058,.105,{k:.02})),on("che",cone(ch(P,[.004,.835,.262]),ch(P,[.006,.705,.262]),.020,.006,{k:.018}))]}];};
 // the edges of cloth lie quiet: folds fade towards the sleeve ends, the neck and the floor
 const cut=field(shirt(P0).slice(1).map(g=>({k:g.k,s:g.s.map(q=>({...q,op:1}))}))),quiet=(x,y,z)=>clamp(cut.at(x,y,z)/.055)*clamp((y-.03)/.06);
 const J=P0.J,F=[{a:ch(P0,[-.10,.76,.22]),b:P0.at("wst",[.02,-.02,.15]),R:.18,n:19,amp:.008,ph:2},{a:ch(P0,[.11,.77,.23]),b:P0.at("wst",[.02,-.04,.15]),R:.18,n:18,amp:.008,ph:8},{a:J.sR,b:J.eR,R:.12,n:21,amp:.007,ph:4},{a:J.sL,b:J.eL,R:.12,n:21,amp:.007,ph:7},{a:J.hR,b:J.kR,R:.17,n:20,amp:.010,ph:3},{a:J.hL,b:J.kL,R:.17,n:20,amp:.010,ph:9}];
 X.shirt=skin(D,P0,shirt,{c:"#8C816C",dark:"#2A1F15",dust:"#9A8E7A",dustK:.18,cell:c,sheen:0,folds:F,hit:o.hit,sig:.022,loose:o.loose,wr:{cell:.0145,slack:(x,y,z)=>.09*quiet(x,y,z),out:(x,y,z)=>.0015+.026*quiet(x,y,z),in:.007,it:36,bend:.32,sag:.005},...o.shirt});
 // neck and collarbones: they turn a little with the head
 const nk=P=>{const cl=s=>[on("che",tube(curve([[s*.013,.828,.240],[s*.040,.835,.232],[s*.066,.831,.210],[s*.088,.814,.175]].map(v=>ch(P,v)),8),[.0066,.0070,.0068,.0062,.0058,.0054,.0050,.0044,.0038],{k:.017})),on("che",cone(ch(P,[s*.030,.925,.190]),ch(P,[s*.140,.812,.135]),.030,.020,{k:.035})),on(["nk","che"],cone(P.at("nk",[s*.036,.085,.028]),ch(P,[s*.012,.836,.243]),.0085,.0080,{k:.014}))];return[{k:.02,s:[on("che",ell(ch(P,[0,.762,.148]),[.105,.080,.082],{k:.03,m:P.m("che")})),...cl(-1),...cl(1),on(["nk","che"],cone(P.at("nk",[0,.095,.022]),ch(P,[0,.815,.185]),.049,.060,{k:.03})),on("che",ell(ch(P,[0,.838,.262]),[.0105,.012,.012],{op:-1,k:.014,m:P.m("che")}))]}];};
 const skp=(x,y,z,a,b,d,oc)=>{const n=noise(x*30,y*30,z*30),A=lin(ds),Q=lin(sk);return mix(A,mix(Q,A,.10+.10*n),clamp(.1+oc));},fl=()=>flesh({vc:true,rough:.5,w:WR});
 X.nk=skin(D,P0,nk,{paint:skp,cell:.0050,mat:fl(),sig:.014,ao:[.008,.02,.045],pad:.01});
 // arms: the swell of the forearm near the elbow, then thin and flat to the wrist, with its two bones. The bones turn with the hand
 const arm=S=>P=>{const J=P.J,s=J["s"+S],e=J["e"+S],w=J["w"+S],f=V(...w).sub(V(...e)).normalize(),u=V(...P.p["b"+S]);u.addScaledVector(f,-u.dot(f)).normalize();const sd=f.clone().cross(u),q=(p,a,b)=>[p[0]+u.x*a+sd.x*b,p[1]+u.y*a+sd.y*b,p[2]+u.z*a+sd.z*b],m=k=>lp(e,w,k),e_=S==="R"?1:-1;
  return[{k:.012,s:[on("ua"+S,tube([s,lp(s,e,.35),lp(s,e,.7),lp(s,e,.92),e],[.041,.039,.034,.031,.0300],{k:.02})),on("ua"+S,ell(lp(e,s,-.02),[.0295,.0305,.0300],{k:.02})),on("fa"+S,tube([e,m(.14),m(.30),m(.50),m(.70),m(.88),lp(e,w,1.01)],[.0300,.0345,.0350,.0300,.0250,.0225,.0215],{k:.02})),
   on("fa"+S,tube([q(m(.45),.010,.010*e_),q(m(.75),.009,.009*e_),q(m(.97),.007,.009*e_)],.0085,{k:.012})),on("fa"+S,ell(q(m(.955),.012,.013*e_),[.0090,.0090,.0090],{k:.012})),on("fa"+S,tube([q(m(.55),-.012,-.004*e_),q(m(.97),-.012,-.002*e_)],.0035,{k:.010}))]}];};
 X.aR=skin(D,P0,arm("R"),{paint:skp,cell:.0050,mat:fl(),sig:.012,ao:[.008,.02,.045],pad:.01});X.aL=skin(D,P0,arm("L"),{paint:skp,cell:.0050,mat:fl(),sig:.012,ao:[.008,.02,.045],pad:.01});
 const HC={skin:"#6A4632",palm:"#9A7058",crease:"#24130C",nail:"#A88672",tip:"#85503C",thin:.88,old:.4,w:WR,cell:.0019,rough:.60,scale:1.08,wrist:.012,dirt:"#9A8E7A",dirtK:.22};
 X.hR=liveHand(D,blendPose(POSE.flat,POSE.rest,.3),1,HC);X.hL=liveHand(D,POSE.grip,-1,HC);
 X.head=liveHead(D,"argian",{neck:.17,lid:.62},{scale:1.03,cell:.0017,stubble:.42,dust:"#A89C88",dustK:.30,short:{n:5600,L:.0075},...o.head});X.cap=skullcap(X.head,X.head.H,{c:"#A79C86",low:.006,crumple:.75});
 const K=["shirt","nk","aR","aL"];X.pose=(P,Pl,h={},face={})=>{for(const k of K)X[k].pose(P,Pl);wear(X.head,P);const q=P.p.hd;X.head.set({...face,neck:[q[0]*.55,-q[1]*.5,q[2]*.5]});for(const S of["R","L"]){const H=X["h"+S];if(h[S])H.to(h[S]);H.set(P.J["w"+S],P.p["d"+S],P.p["b"+S]);}return X;};
 X.ms=()=>K.reduce((a,k)=>a+X[k].ms,0);X.cells=()=>K.reduce((a,k)=>a+X[k].userData.cells,0);return X;}

// ---- the mouth of somebody who says what the narrator says: MOUTH[line] from film/mouth.py. Returns what liveHead.set wants
export function speaker(K){const T=track(K.map(k=>[k[0],k.slice(1)])),lp_=.0056*1000;return t=>{const[a,w,r,p,b,u]=T(t);return{jaw:Math.max(0,a*.62/14.3),shut:clamp(1-a*.38/lp_,0,1)+.06*p,wide:w,round:r,press:p*.8,bite:b,up:u};};}
// ---- a head and shoulders in a coat, for the men who sit or stand close to the lens. B: build; o: c colour, w how broad
export function shoulders(D,P0,o={}){const c=o.cell||.0075,w=o.w||1,body=P=>{const J=P.J,f=dirOf(P,"che",[0,0,1]);return[{k:.03,s:[on(["pel","wst","che"],cone(P.at("pel",[0,.05,0]),P.at("che",[0,0,0]),.150*w,.165*w,{k:.05,sq:[...f,.8]})),on("che",cone(P.at("che",[0,0,0]),P.at("che",[0,.13,0]),.165*w,.140*w,{k:.05,sq:[...f,.8]})),on(["che","nk"],cone(P.at("che",[0,.10,-.01]),P.at("nk",[0,-.005,0]),.120*w,.066,{k:.06})),on(["shR","che","shL"],cone(J.sR,J.sL,.068*w,.068*w,{k:.06})),...["R","L"].flatMap(S=>[on("ua"+S,cone(J["s"+S],J["e"+S],.068*w,.056*w,{k:.04})),on("fa"+S,cone(J["e"+S],lp(J["e"+S],J["w"+S],.85),.056*w,.044*w,{k:.03}))])]}];},J=P0.J;
 const X={coat:skin(D,P0,body,{c:o.c||"#2F4A5E",dark:"#06080A",dustK:.08,cell:c,sheen:.15,folds:[{a:P0.at("nk",[.05,-.04,.06]),b:P0.at("che",[.03,-.12,.14]),R:.16,n:18,amp:.008},{a:P0.at("nk",[-.05,-.04,.06]),b:P0.at("che",[-.03,-.12,.14]),R:.16,n:18,amp:.008,ph:4},{a:J.sR,b:J.eR,R:.12,n:24,amp:.007,ph:2},{a:J.sL,b:J.eL,R:.12,n:24,amp:.007,ph:5}],wr:{cell:.016,slack:.10,out:.026,in:.007,it:30,bend:.3}})};
 X.band=skin(D,P0,P=>[{k:.010,s:[on("nk",tube(ring(P,"nk",[0,.030,.012],.062,.066,17,.004),.016,{k:.01})),on(["che","nk"],tube(ring(P,"nk",[0,.004,.006],.070,.072),.014,{k:.012}))]}],{c:o.collar||"#CFC6B0",dark:"#5A5044",dustK:0,cell:.0042,folds:[{a:P0.at("nk",[-.07,.02,.05]),b:P0.at("nk",[.07,.02,.05]),R:.10,n:60,amp:.004}]});
 X.pose=(P,Pl)=>{X.coat.pose(P,Pl);X.band.pose(P);return X;};return X;}
