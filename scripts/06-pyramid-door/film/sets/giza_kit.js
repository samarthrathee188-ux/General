// GIZA, small tools that several shots share: where a point of the world stands on the screen, a man who walks from footprint to footprint, lines of our own over the picture
import {THREE,V,clamp,lerp,noise,rng,mesh,group} from "/kit.js";
import {cam} from "/film/cams.js";
import {track} from "/film/rig.js";
import {earth,limestone,worn,broken,many,pyramid,sst,GP,B1,H1,TOP1} from "/film/giza_land.js";
import {ell,cone,box,half,tube,field,skinOf,lin,mix} from "/film/clay.js";
const pv=new THREE.Vector3();
// a point of the world in the 1920 by 1080 of the lettering. Ask after the camera stands
export const scr=p=>{pv.set(...p).project(cam);return[960+960*pv.x,540-540*pv.y];};
export const outE=u=>1-(1-clamp(u))**3;
// ---- lines of ours: white, thin, with a soft dark edge so that they show on pale stone
export function ink(x,w,c="#fff",sh=.55){x.strokeStyle=x.fillStyle=c;x.lineWidth=w;x.lineCap="round";x.shadowColor=`rgba(0,0,0,${sh})`;x.shadowBlur=9;}
// the plumb line: falls from a to b (screen), a small weight on it. t0 starts, t1 lands; the weight swings twice and hangs
export function plumb(x,a,b,t,t0,t1,o={}){const u=clamp((t-t0)/(t1-t0));if(u<=0)return 0;const e=u*u*(1.6-.6*u),y=lerp(a[1],b[1],e),sw=t>t1&&!o.gone?9*Math.exp(-(t-t1)*3.2)*Math.sin((t-t1)*11):0,X=lerp(a[0],b[0],e);x.save();ink(x,3.4);x.beginPath();x.moveTo(a[0],a[1]);x.quadraticCurveTo(lerp(a[0],X,.5),lerp(a[1],y,.5),X+sw,y);x.stroke();
 if(!(o.gone&&u>=1)){x.translate(X+sw,y);x.beginPath();x.moveTo(-3,-26);x.lineTo(3,-26);x.lineTo(9,-16);x.lineTo(8,-7);x.lineTo(0,9);x.lineTo(-8,-7);x.lineTo(-9,-16);x.closePath();x.fill();}x.restore();return u;}
export function ring(x,c,r,k,w=3,a=1,ry=1){if(k<=0||a<=0)return;x.save();x.globalAlpha=a;ink(x,w);x.beginPath();x.ellipse(c[0],c[1],r,r*ry,0,-Math.PI/2,-Math.PI/2+6.2832*outE(k));x.stroke();x.restore();}
// ---- the door of the Great Pyramid, from outside: the recess that was torn into the face, two pairs of leaning blocks, one over the other, and the opening under them.
// Real place: 7.3 m EAST of the middle (left for us), 16.8 m up. Returns keep() for pyramid() and its own stones
export const GD={u:-7.3,y:16.6,w:1.10,h:1.22};
const gz=y=>B1/2*(1-y/H1);                                     // how far the plain of the face stands from the middle of the pyramid at height y
export function greatFace(D,o={}){const Z=o.k||1.5,inR=(u,y)=>{const a=Math.abs(u-GD.u);return (y>GD.y-.45||(a<1.15*Z&&y>GD.y-2.2))&&y<GD.y+(6.6-.8*Math.max(0,a/Z-2.0))*Z&&a<3.5*Z;};
 const py=pyramid(D,{wear:{edge:.05,amp:.013,cuts:3},B:B1,H:H1,top:TOP1,at:GP,faces:o.faces||"N",ch:1.02,c:"#C6B594",seed:8,miss:.035,wide:1.1,rough:.85,joint:.012,keep:(f,u,y)=>!(f==="N"&&inR(u,y))&&(o.keep?o.keep(f,u,y):true),near:o.near||((f,u,y)=>y<30&&Math.abs(u)<36)});
 // measured from the middle of the sill, on the plane of the back wall; drawn Z times too large, so that a phone shows it
 const z0=gz(GD.y)-1.5,G=group(D,GP[0]+GD.u,GD.y,GP[1]+z0),R=rng(4),st=limestone({s:[.9,5,40],tk:.25,sk:.2}),L=[[],[],[]];G.scale.setScalar(Z);const c=(m=1)=>{const k=m*(.80+.20*R());return[.60*k,.52*k,.385*k];},fz=y=>(gz(GD.y+y*Z)-gz(GD.y)+1.5)/Z; // the plain of the face, in these measures
 for(let j=0,y=-.9;j<7;j++){const h=j===0?.9:[1.24,.95,1.2,1.1,1.25,1.1][j-1];let x=-4.2;while(x<4.2){const w=Math.min(4.2-x,1.3+R()*1.2),a=x,b=x+w;x=b;const z=-.6+Math.min(0,fz(y+h)-.35);if(j===1&&b>-GD.w/2&&a<GD.w/2){for(const[p,q]of[[a,-GD.w/2],[GD.w/2,b]])if(q-p>.15)L[0].push({p:[(p+q)/2,y+h/2,z+R()*.05],s:[q-p-.02,h-.02,1.4],c:c(.62)});continue;}L[Math.floor(R()*3)].push({p:[(a+b)/2,y+h/2,z+(R()-.5)*.14],s:[w-.02,h-.02,1.4],c:c(.62)});}y+=h;}
 // the sides of the recess: torn blocks, stepping out to the plain of the face
 for(const s of[-1,1])for(let y=-.6;y<5.4;){const h=.8+R()*.35,f=fz(y+h);for(let k=0;k<2;k++){const z=f-.5-k*.9;if(z<-.9)break;L[Math.floor(R()*3)].push({p:[s*(3.05+.30*R()-.25*k+(y>2.2?-.30*(y-2.2):0)),y+h/2,z+(R()-.5)*.1],r:[0,(R()-.5)*.14,0],s:[1.35+R()*.4,h-.02,1.0],c:c()});}y+=h;}
 for(let i=-3;i<=3;i++)L[i&1?1:0].push({p:[i*1.02,-.50+(R()-.5)*.06,.10+R()*.15],s:[1.0,.86,1.5],c:c()});for(let i=-2;i<=2;i++)L[2].push({p:[i*.95,-1.35+(R()-.5)*.06,.55+R()*.1],s:[.93,.84,1.4],c:c(.92)});
 // two pairs of leaning blocks, meeting over the middle; the upper pair stands a little further out
 const gb=(dy,z,len,th,k)=>{for(const s of[-1,1]){const an=.66;L[2].push({p:[s*(Math.cos(an)*len/2-.02),dy-Math.sin(an)*len/2,z],r:[0,0,-s*an],s:[len,th,1.25],c:[.70*k,.61*k,.455*k]});}};gb(3.65,.18,2.70,.86,1.06);gb(4.75,.22,3.10,.92,1.12);
 L[0].push({p:[0,GD.h+.34,.10],s:[2.3,.66,1.1],c:[.64,.555,.41]});for(const s of[-1,1])L[1].push({p:[s*.87,.61,.10],s:[.62,1.22,1.1],c:[.58,.50,.37]});
 L.forEach((q,i)=>many(G,worn(51+i,{edge:.045,amp:.016,cuts:3,back:1}),st,q));
 const bk=mesh(G,new THREE.BoxGeometry(GD.w+.16,GD.h+.1,.1),new THREE.MeshBasicMaterial({color:"#040302"}),0,GD.h/2,.50);bk.castShadow=false;
 G.py=py;G.door=[GP[0]+GD.u,GD.y+GD.h/2*Z,GP[1]+z0+.6*Z];return G;}
// where the top of the great one is for somebody who stands to the north: the near edge of the little platform
export const GTOP=[GP[0],TOP1,GP[1]+gz(TOP1)];
// ---- a man who walks from footprint to footprint. Every foot stays where it came down until it lifts again; the contacts are the sound's own times.
// T: when each foot comes down; path(s) -> [x,z] after s metres; o.s: where each step lands along the path (or o.L, the length of a step); o.first: "R"|"L"; y(x,z): the ground.
// go(t) -> {p: a pose for solve(), yaw, a: how much he is walking 0..1, U(v): a direction of his own in the world, W(x,h,z): a place beside him}
export function walker(B,T,path,o={}){const k=B.k,n=T.length,L=o.L||.72*k,S=o.s||T.map((_,i)=>i*L),y=o.y||(()=>0),wd=o.w??.085*k,d0=T[1]-T[0],TT=[T[0]-2*d0,T[0]-d0,...T],SS=[S[0]-2*(S[1]-S[0]),S[0]-(S[1]-S[0]),...S],N=TT.length,side=i=>((i%2===0)===((o.first||"R")==="R"))?-1:1;
 const dir=s=>{const a=path(s-.05),b=path(s+.05),l=Math.hypot(b[0]-a[0],b[1]-a[1])||1;return[(b[0]-a[0])/l,(b[1]-a[1])/l];};
 const at_=i=>{const c=path(SS[i]),d=dir(SS[i]),e=side(i);return{x:c[0]+d[1]*wd*e,z:c[1]-d[0]*wd*e,d};},F=TT.map((_,i)=>at_(i)); // his left is +x when he looks along +z
 const body=track([[TT[0],(SS[0]*1.5-SS[1]*.5)],...TT.slice(1).map((t,i)=>[t,(SS[i]+SS[i+1])/2]),[TT[N-1]+(o.end??.35),(SS[N-1]*(o.close??.5)+SS[N-2]*(1-(o.close??.5)))]]),ph=track(TT.map((t,i)=>[t,i]));
 const hip=B.an+.03*k+(B.th+B.sn),lin_=t=>{let i=0;while(i<N-1&&t>=TT[i+1])i++;return i>=N-1?N-1:i+clamp((t-TT[i])/(TT[i+1]-TT[i]));};
 const go=t=>{const s=body(t),c=path(s),d=dir(s+(o.look??.15)),yaw=Math.atan2(d[0],d[1]),ca=Math.cos(yaw),sa=Math.sin(yaw),W=(x,h,z)=>[c[0]+x*ca+z*sa,h,c[1]-x*sa+z*ca],U=v=>[v[0]*ca+v[2]*sa,v[1],-v[0]*sa+v[2]*ca],q=lin_(t),a=sst(TT[0],T[0]-.01,t)*(1-sst(TT[N-1]-.25,TT[N-1]+.35,t)),f=Math.cos(Math.PI*q)*((o.first||"R")==="R"?1:-1);
  const foot=e=>{let i=-1;for(let j=0;j<N;j++)if(side(j)===e&&TT[j]<=t)i=j;if(i<0)i=side(0)===e?0:1;const j=i+2,A=F[i],z0=y(A.x,A.z);if(j<N){const sw=.62*(TT[j]-TT[j-1])+.12*(TT[j]-TT[j-2]),u=clamp((t-(TT[j]-sw))/sw);if(u>0){const C=F[j],m=u*u*(3-2*u),x=lerp(A.x,C.x,m),z=lerp(A.z,C.z,m),y1=y(C.x,C.z),far=Math.hypot(C.x-A.x,C.z-A.z);return{a:[x,lerp(z0,y1,m)+B.an+.012+(o.lift||.085)*k*Math.min(1,far/.5+.25)*Math.sin(Math.PI*Math.min(1,u*1.02)),z],p:lerp(-1.1,.10,sst(0,.85,u))*Math.min(1,far/.4)+lerp(-.2,0,1-Math.min(1,far/.4)),d:[lerp(A.d[0],C.d[0],m),lerp(A.d[1],C.d[1],m)]};}}
    const nx=j<N?clamp((t-(TT[j]-.62*(TT[j]-TT[j-1])-.12*(TT[j]-TT[j-2])-.13))/.13):0;return{a:[A.x,z0+B.an+.012+.028*nx,A.z],p:lerp(-.18,-.75,nx),d:A.d};};
  const R=foot(-1),Lf=foot(1),reach=v=>{const h=Math.hypot(v.a[0]-c[0],v.a[2]-c[1]);return v.a[1]-B.an+B.an+.03*k+Math.sqrt(Math.max(.1,((B.th+B.sn)*.992)**2-Math.max(0,h-.02)**2));};const g=y(c[0],c[1]),top=g+hip*(o.hy||.962)-a*.022*k+a*.014*k*Math.cos(2*Math.PI*q);const pel=[c[0]+sa*0-ca*.018*k*a*Math.sin(Math.PI*q)*0,Math.min(top,Math.max(reach(R),reach(Lf))-.004,Math.min(reach(R),reach(Lf))+.05*k),c[1]],le=(o.lean??.07)*a;
  const hand=(e,w)=>W(e*.245*k,pel[1]-.10*k+.02*Math.abs(w),.03+(o.swing??.20)*k*w),tr=v=>{const m=Math.hypot(...v.d)||1,e=v===R?-1:1;return[v.d[0]/m+e*.16*v.d[1]/m,v.p,v.d[1]/m-e*.16*v.d[0]/m];};
  return{yaw,a,U,W,q,p:{pel,rot:[yaw+.07*f*a,le*.5,.016*a*Math.sin(Math.PI*q)],sp:[le+.02,-.13*f*a,0],hd:[0,-le*.9,0],aR:R.a,aL:Lf.a,tR:tr(R),tL:tr(Lf),kR:U([-.10,0,1]),kL:U([.10,0,1]),wR:hand(-1,-f*a),wL:hand(1,f*a),eR:U([-.5,-.2,-1]),eL:U([.5,-.2,-1]),dR:U([.05,-1,.16-.25*f*a]),dL:U([-.05,-1,.16+.25*f*a]),bR:U([-1,.05,.2]),bL:U([1,.05,.2])}};};
 go.F=F;go.T=TT;return go;}
// one thing in the place of another: poses blend number by number. k 0..1, keys: which numbers
export function blendP(p,q,k,keys){if(k<=0)return p;const r={...p};for(const n of keys||Object.keys(q)){if(q[n]===undefined)continue;const a=p[n],b=q[n];r[n]=a===undefined?b:Array.isArray(a)?a.map((v,i)=>lerp(v,b[i],k)):lerp(a,b,k);}return r;}
// where a straight line from `a` along `d` first meets one of these things: for a hand that has to lie on a stone. things: meshes or groups
export function touch(things,a,d,far=6){const r=new THREE.Raycaster(new THREE.Vector3(...a),new THREE.Vector3(...d).normalize(),0,far);for(const q of[].concat(things)){q.updateMatrixWorld(true);}const h=r.intersectObjects([].concat(things),true)[0];return h?{p:[h.point.x,h.point.y,h.point.z],d:h.distance}:null;}
// A skin that is found hundreds of metres from the middle of the world tears: its points are not exact enough. So a man is found in a group of his own, near its middle,
// and a pose that was thought out in the world is moved into that group. G: a group that is moved but not turned
export const homeAt=(D,p)=>group(D,...p);
export function into(G,p){const o=[G.position.x,G.position.y,G.position.z],r={...p};for(const k of["pel","wR","wL","aR","aL"])if(r[k])r[k]=r[k].map((v,i)=>v-o[i]);return r;}
