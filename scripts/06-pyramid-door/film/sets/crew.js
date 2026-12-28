// Arms and bodies of the men at the slab. arms(): two arms in sleeves, or bare, that work while the rest of the man is out of the picture. workman(): a whole man in a cotton tunic, from behind.
import {THREE,V,clamp,lerp,noise,rng,mesh,group} from "/kit.js";
import {ell,cone,box,half,tube,curve,field,lin,mix,flesh} from "/film/clay.js";
import {hand,handFrame,headOf,skullcap,hairCap,clothMat,clothPaint,POSE,blendPose} from "/film/folk1818.js";
import {FACE} from "/film/face1818.js";
import {build,solve,skin,on,ik} from "/film/rig.js";
import {liveHand,wear} from "/film/people.js";
const lp=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k)),ID=new THREE.Quaternion();
export const WOOL=clothPaint({c:"#26344F",dark:"#04050A",dust:"#A39A88",dustK:.30});
const BN={che:[],uaR:["che","sR","eR"],faR:["uaR","eR","wR"],uaL:["che","sL","eL"],faL:["uaL","eL","wL"]};
// a: {sR,sL,wR,wL,eR,eL (where the elbow points),dR,bR,dL,bL (fingers, back of the hand)}
export const reach=(a,ua=.34,fa=.30)=>{const J={che:[0,0,0],sR:a.sR,sL:a.sL};for(const S of["R","L"])if(a["s"+S])[J["e"+S],J["w"+S]]=ik(a["s"+S],a["w"+S],ua,fa,a["e"+S]);return{J,Q:{che:ID},p:a};};
const frameOf=(P,S)=>{const J=P.J,e=J["e"+S],w=J["w"+S],f=V(...w).sub(V(...e)).normalize(),u=V(...P.p["b"+S]);u.addScaledVector(f,-u.dot(f)).normalize();return{f,u,sd:f.clone().cross(u)};};
// a bare arm: the swell of the forearm, two bones at the wrist, a little muscle. t: how thick
export const bareArm=(S,t=1)=>P=>{const J=P.J,s=J["s"+S],e=J["e"+S],w=J["w"+S],{u,sd}=frameOf(P,S),e_=S==="R"?1:-1,q=(p,a,b)=>[p[0]+u.x*a*t+sd.x*b*t,p[1]+u.y*a*t+sd.y*b*t,p[2]+u.z*a*t+sd.z*b*t],m=k=>lp(e,w,k),r=a=>a.map(v=>v*t);
 return[{k:.012,s:[on("ua"+S,tube([s,lp(s,e,.35),lp(s,e,.7),lp(s,e,.92),e],r([.052,.050,.042,.037,.035]),{k:.02})),on("ua"+S,ell(lp(e,s,-.02),r([.034,.035,.034]),{k:.02})),on("fa"+S,tube([e,m(.14),m(.30),m(.50),m(.70),m(.88),lp(e,w,1.01)],r([.035,.041,.042,.036,.029,.0255,.0245]),{k:.02})),
  on("fa"+S,tube([q(m(.12),.018,.014*e_),q(m(.32),.020,.012*e_),q(m(.60),.010,.008*e_)],r([.018,.020,.010]),{k:.02})),
  on("fa"+S,tube([q(m(.45),.010,.010*e_),q(m(.75),.009,.009*e_),q(m(.97),.007,.009*e_)],.0085*t,{k:.012})),on("fa"+S,ell(q(m(.955),.012,.013*e_),[.0095,.0095,.0095],{k:.012})),on("fa"+S,tube([q(m(.55),-.012,-.004*e_),q(m(.97),-.012,-.002*e_)],.0035*t,{k:.010}))]}];};
export const skinPaint=(sk="#7A4A30",ds="#26150E",dust="#9A8E7A",K=.25)=>{const a=lin(ds),b=lin(sk),u=lin(dust);return(x,y,z,nx,ny,nz,oc)=>{const n=noise(x*30,y*30,z*30),f=noise(x*130,y*130,z*130);let q=mix(a,mix(b,a,.10+.10*n),clamp(.1+oc));q=mix(q,u,clamp(ny*.6+.25+.5*n+.2*f)*K*clamp(oc));return q;};};
export function arms(D,a0,o={}){const P0=reach(a0,o.ua,o.fa),X={P0},Ss=o.only?[o.only]:["R","L"],c=o.cell||.0055,J=P0.J,K=[];
 if(o.wool){const sl=P=>Ss.map((S,i)=>({k:.004,s:[on("ua"+S,cone(P.J["s"+S],P.J["e"+S],.094,.070,{k:.05})),on("fa"+S,cone(P.J["e"+S],lp(P.J["e"+S],P.J["w"+S],.82),.070,.053,{k:.03}))]}));
  X.sl=skin(D,P0,sl,{paint:o.paint||WOOL,cell:c,bones:BN,sheen:.15,sheenC:"#6A7690",sig:.024,folds:Ss.flatMap((S,i)=>[{a:J["s"+S],b:J["e"+S],R:.15,n:24,amp:.011,ph:1+i*3},{a:J["e"+S],b:J["w"+S],R:.12,n:28,amp:.008,ph:2+i*3},{a:lp(J["e"+S],J["s"+S],.36),b:lp(J["e"+S],J["w"+S],.40),R:.12,n:26,amp:.013,x:1,ph:11+i}]),wr:{cell:.015,slack:.14,out:.032,in:.008,it:32,bend:.28}});
  X.cf=skin(D,P0,P=>Ss.map(S=>({k:.003,s:[on("fa"+S,cone(lp(P.J["e"+S],P.J["w"+S],.74),lp(P.J["e"+S],P.J["w"+S],.93),.047,.039,{k:.01}))]})),{c:"#CFC4AC",dark:"#3A2E22",cell:.0035,bones:BN,folds:Ss.map(S=>({a:lp(J["e"+S],J["w"+S],.9),b:J["w"+S],R:.06,n:44,amp:.002,x:1}))});K.push("sl","cf");}
 else{for(const S of Ss){X["a"+S]=skin(D,P0,bareArm(S,o.t||1),{paint:skinPaint(o.skin,undefined,undefined,.30),bones:BN,cell:c*.9,mat:flesh({vc:true,rough:.52,w:[.17,.12,.08]}),sig:.012,ao:[.008,.02,.045],pad:.01});K.push("a"+S);
   if(o.roll!==0){const rl=P=>[{k:.012,s:[on("ua"+S,cone(P.J["s"+S],lp(P.J["s"+S],P.J["e"+S],.62),.085,.070,{k:.03})),on("ua"+S,cone(lp(P.J["s"+S],P.J["e"+S],.56),lp(P.J["s"+S],P.J["e"+S],.66),.071,.068,{k:.012}))]}];X["r"+S]=skin(D,P0,rl,{c:o.c||"#B9AE98",dark:"#3A2E22",dust:"#9A8E7A",dustK:.25,bones:BN,cell:c,folds:[{a:J["s"+S],b:lp(J["s"+S],J["e"+S],.7),R:.12,n:26,amp:.009,ph:3},{a:lp(J["s"+S],J["e"+S],.5),b:lp(J["s"+S],J["e"+S],.7),R:.10,n:50,amp:.005,x:1}]});K.push("r"+S);}}}
 const HC=o.wool?{skin:"#C08A66",palm:"#D9A98A",scale:1.13,dirt:"#8F846F",dirtK:.40,cell:.0019,old:.4,...o.hand}:{skin:o.skin||"#7A4A30",palm:"#94664A",crease:"#2C160C",nail:"#A88672",tip:"#7E4C36",scale:o.hs||1.03,cell:.0020,dirt:"#9A8E7A",dirtK:.35,w:[.17,.12,.08],old:.5,...o.hand};
 for(const S of Ss){X["h"+S]=liveHand(D,o.grip||POSE.grip,S==="R"?1:-1,HC);}
 X.pose=(a,h={})=>{const P=reach(a,o.ua,o.fa);for(const k of K)X[k].pose(P);for(const S of Ss){if(h[S])X["h"+S].to(h[S]);X["h"+S].set(P.J["w"+S],a["d"+S],a["b"+S]);}X.P=P;return X;};
 X.show=v=>{for(const k of K)X[k].visible=v;for(const S of Ss)X["h"+S].visible=v;};return X;}
// the wrist of a fist that holds a round thing (axis through c): d fingers, n back of the hand, s its scale
export const fistAt=(c,d,n,s=1,r=.014)=>{const D_=V(...d).normalize(),N=V(...n);N.addScaledVector(D_,-N.dot(D_)).normalize();const u=.074*s,h=(.0235+r)*s;return[c[0]-D_.x*u+N.x*h,c[1]-D_.y*u+N.y*h,c[2]-D_.z*u+N.z*h];};
