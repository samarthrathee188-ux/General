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
 pyramid(D,{B:B1,H:H1,top:TOP1,at:GP,faces:o.faces||"N",ch:1.02,c:"#C6B594",seed:8,miss:.035,wide:1.1,rough:.85,joint:.012,keep:(f,u,y)=>!(f==="N"&&inR(u,y))&&(o.keep?o.keep(f,u,y):true),near:o.near||((f,u,y)=>y<30&&Math.abs(u)<36)});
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
 G.door=[GP[0]+GD.u,GD.y+GD.h/2*Z,GP[1]+z0+.6*Z];return G;}
// where the top of the great one is for somebody who stands to the north: the near edge of the little platform
export const GTOP=[GP[0],TOP1,GP[1]+gz(TOP1)];
