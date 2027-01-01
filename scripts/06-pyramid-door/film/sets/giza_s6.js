// Shots 60 to 62, 98, 137 and 144: three blocks, the door at noon, and the same noon with one man missing
import {THREE,V,clamp,lerp,noise,fbm,rng,mesh,group} from "/kit.js";
import {dolly,cam} from "/film/cams.js";
import {track,tracks,at} from "/film/rig.js";
import {HIT,RUN} from "/film/hits.js";
import {earth,limestone,sandMat,worn,broken,many,pyramid,land,patch,sky,sun,haze,kite,cloud,sst,B2,H2,GP,B1,H1,TOP1} from "/film/giza_land.js";
import {crew,walk,sit,blow,plain,worker,whole,WB,COT,SKIN,hatchet,putTool,gripOn,toolQ,hatchetGeo,solve,vec,lp,POSE,blendPose,giant,BZ,BZFAR,plant} from "/film/giza_men.js";
import {northY,plainY,heapY,crest,stones,faceZ,site,backWall,TAL,HOLE,DOOR,FL,WZ} from "/film/giza_heap.js";
import {dust,haze3,flying} from "/film/giza_air.js";
import {ell,cone,box,half,tube,curve,field,skinOf,lin,mix} from "/film/clay.js";
import {day,lens,toe,wallAbove,HOUR} from "/film/giza_s2.js";
import {scr,ink,outE,ring,blendP,homeAt,into} from "/film/giza_kit.js";
import {graniteBlock,traveller,bag,TB} from "/film/giza_s5.js";
export const S6={};
// ---- the door: two jambs, one across, all of granite, set back into the hill. Opening 1.07 wide, 1.22 high. Everything here is measured from the middle of the sill
export const DW=1.07,DH=1.22,LENS={eye:[1.30,1.52,7.0],tgt:[.62,1.10,0],fov:34};
const XC=DOOR,ZC=WZ+.25,YC=FL+.06;
// the ground round it: a level floor, banks on both sides that men stand on, and the hill behind
const gY=(x,z)=>{const a=x-XC,e=Math.abs(a+.18*noise(z*.8,2)),b=Math.max(0,e-2.55-.3*noise(z*.7,x*.2))*.62,bk=Math.max(0,ZC-.55-z+.20*noise(x*.9,5))*3.2,wall=z<ZC-.1?Math.max(b,bk):b*sst(ZC+6.2,ZC+1.5,z)+.12*sst(3,8,e);return Math.min(FL+wall+.035*noise(x*1.9,z*1.9,4),Math.max(FL,heapY(x,z))+.5);};
function place(D,o={}){const rub=earth({c:"#C6B795",top:0,s:[.6,3.6,40],a:[.26,.30,.16],b:[.006,.045,0],tint:"#97805A",tk:.3,far:50}),top=(x,z)=>gY(x,z)+.03*noise(x*4,z*4)+.012*noise(x*11,z*11);
 const inMouth=(x,y,z)=>Math.abs(x-XC)<1.02&&z<ZC+.30&&z>ZC-3.4&&y<YC+2.1;
 {const x0=XC-13,x1=XC+13,z0=100,z1=ZC+11,nx=230,nz=230,P=new Float32Array((nx+1)*(nz+1)*3),ix=[];let k=0;const w=q=>.5+.5*Math.sign(q)*Math.pow(Math.abs(q),1.45);for(let j=0;j<=nz;j++)for(let i=0;i<=nx;i++){const x=lerp(x0,x1,w(i/nx*2-1)),z=lerp(z0,z1,w(j/nz*2-1));P[k++]=x;P[k++]=top(x,z);P[k++]=z;}for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i,b=a+1,c=a+nx+1,d=c+1;if(inMouth(P[a*3],P[a*3+1],P[a*3+2])&&P[a*3+2]<ZC-.05)continue;ix.push(a,c,b,b,c,d);}const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.BufferAttribute(P,3));g.setIndex(ix);g.computeVertexNormals();mesh(D,g,rub).frustumCulled=false;}
 const mat=earth({c:"#FFFFFF",local:1,s:[.5,2.4,24],a:[.26,.28,.12],b:[.008,.028,0],tint:"#8E7753",tk:.3,sk:.3,flat:1,far:40}),R=rng(25),L=[[],[],[],[],[]],put=(x,y,z,s,k)=>L[R()*5|0].push({p:[x,y,z],r:[(R()-.5)*1.2,R()*6.28,(R()-.5)*1.2],s,c:[.62*k,.525*k,.385*k]});
 for(let i=0;i<5200;i++){const x=XC+(R()*2-1)*12.5,z=lerp(101,ZC+9,R()),e=Math.abs(x-XC),s=.05+Math.pow(R(),3)*(z<ZC-1?1.5:.55);if(z>ZC-.2&&e<2.5&&s>.07)continue;if(z>ZC+1.2&&e<4.8&&s>.20)continue;if(e<1.25&&z<ZC&&z>ZC-3)continue;put(x,gY(x,z)+s*.14,z,s,.80+.36*R());}
 // the wall of the cut: broken stone round the granite, half sunk, big ones first
 const pl=[];for(const[n,s0,s1]of[[30,.55,1.0],[110,.28,.55],[320,.12,.28]])for(let k=0;k<n*8;k++){const s=lerp(s0,s1,R()),x=XC+(R()*2-1)*3.3,y=YC-.15+R()*3.3;if(Math.abs(x-XC)<1.12+s*.42&&y<YC+1.86+s*.36)continue;if(pl.some(q=>Math.hypot(q[0]-x,(q[1]-y)*1.15)<(q[2]+s)*.40))continue;pl.push([x,y,s]);put(x,y,ZC-.28-(y-YC)*.30-s*.10+R()*.08,s,.86+.28*R());}
 L.forEach((q,i)=>many(D,broken(410+i,15+i*3,i>2?{sq:4.6}:{}),mat,q));
 wallAbove(D,{at:XC,w:44,y1:60,y0:6});stones(D,{n:900,seed:79,x:[XC-26,XC+26],size:[.3,1.9],pw:2.4,z:(x,u)=>lerp(99,108,u),y:heapY});patch(D,{x:[XC-30,XC+30],z:[97,102],nx:120,nz:24,y:(x,z)=>heapY(x,z)-.05,mat:rub});
 land(D,{at:[XC+1,ZC+7],y:(x,z)=>FL-.02+.10*fbm(x*.09,z*.09,2,3)-(Math.abs(x-XC)<12.6&&z<ZC+10.6&&z>100?.4:0)-(z<108?2:0),near:.3,far:600,rows:180,cols:220,mat:rub});
 // the granite. Its face leans back a little, as the face of the pyramid does
 const G=group(D,XC,YC,ZC);G.rotation.x=-.10;const gr={c1:"#6E6864",c2:"#7C6A62",cell:.016},st=(s,x,y,z,ry,rz,seed)=>{const b=graniteBlock(G,{size:s,seed,...gr});b.position.set(x,y,z);b.rotation.set(0,ry,rz);return b;};
 st([.58,1.98,1.5],-(DW/2+.285),.86,-.72,.03,.018,11);st([.60,1.94,1.5],DW/2+.295,.85,-.70,-.02,-.022,12);const lt=st([2.42,.62,1.35],.04,DH+.32,-.58,.015,.020,13);st([1.9,.5,1.7],0,-.27,-.55,0,0,14);
 // behind it nothing: a passage that goes down into the dark
 const bk=new THREE.MeshBasicMaterial({color:"#030202",fog:false});for(const[x,y,z,w,h,d]of[[0,.2,-3.2,2,3.6,.1],[-DW/2-.05,.2,-2.3,.06,3,1.8],[DW/2+.05,.2,-2.3,.06,3,1.8],[0,DH+.02,-2.3,1.3,.06,1.8]])mesh(G,new THREE.BoxGeometry(w,h,d),bk,x,y,z).castShadow=false;
 G.lintel=lt;G.top=top;return G;}
const NOON={dir:[.20,.80,-.42],c:"#FFF2DA",i:6.6,hemi:.98,sky:"#BFD0E0",ground:"#DCC698",at:[XC+.4,1.6,ZC+2.2],box:7.5,map:4096,far:70,nb:.008,fd:.0035,soft:2,sk:{cl:.3}};
const loc=(x,z)=>[XC+x,ZC+z];
// ---- 60. Three blocks. The last sand runs off the one on top, and everybody sees what it looks like
S6.three=async()=>{const D=new THREE.Scene();day(D,"morning",{dir:[-.74,.50,.46],i:5.8,hemi:.66,at:[XC,1.5,ZC+1.8],box:6.5,map:4096,far:60,nb:.007,fd:.0035,sk:{cl:.4}});const G=place(D);const T=HIT["60 the last sand runs off"];
 // the mouth is still full
 {const R=rng(7),q=[],m=earth({c:"#FFFFFF",local:1,s:[.5,2.4,24],a:[.26,.28,.12],b:[.008,.028,0],tint:"#8E7753",tk:.3,sk:.3,flat:1,far:40});for(let i=0;i<70;i++){const x=(R()-.5)*DW*.94,y=.06+R()*1.06,s=.16+R()*.30;q.push({p:[x,y,-.30-R()*.16+s*.05],r:[R()*3,R()*6,R()*3],s,c:[.66*(.8+.3*R()),.56*(.8+.3*R()),.41*(.8+.3*R())]});}many(G,broken(430,18,{sq:4}),m,q);mesh(G,new THREE.BoxGeometry(DW,DH,.3),earth({c:"#9C8A68",local:1}),0,DH/2,-.55);}
 // sand on the lintel, and the last of it slides off to the left
 const sg=new THREE.PlaneGeometry(2.3,1.1,60,26);sg.rotateX(-Math.PI/2);const sb=sg.attributes.position.array.slice(),sm=mesh(G.lintel,sg,earth({c:"#CBBB96",top:0,local:1,s:[.5,3,30],a:[.2,.2,.1],b:[.004,.02,0]}),0,.31,0);
 const sand=t=>{const u=sst(T-.62,T+.10,t),P=sg.attributes.position.array;for(let i=0;i<P.length;i+=3){const x=sb[i],z=sb[i+2],e=sst(1.15,.85,Math.abs(x))*sst(.55,.34,Math.abs(z)),front=lerp(1.4,-1.5,u)+.18*noise(z*5,3);const h=(.11+.05*noise(x*4,z*4))*sst(front+.1,front-.35,x);P[i+1]=-.05+(h+.05)*e*(1-u*.0);}sg.attributes.position.needsUpdate=true;sg.computeVertexNormals();};
 const ev=[];for(let i=0;i<46;i++){const k=i/46,x=lerp(.9,-1.25,k);ev.push({t:T-.58+k*.62,p:[XC+x,YC+DH+.60,ZC+.10],n:12,r:.06,v:[-.35,.0,.32],d:.5,g:7,life:.62,size:[.012,.030],a:.8,w:[0,0],over:.06,in:.01,box:[.10,.02,.05]});}for(let i=0;i<8;i++)ev.push({t:T-.35+i*.08,p:[XC+lerp(.6,-1.3,i/7),YC+.10,ZC+.35],n:8,r:.2,v:[-.1,.25,.2],life:1.8,size:[.05,.40],a:.13,w:[.10,.05]});const du=dust(D,ev,{c:"#EBDAB4",shade:"#A8946C",from:[-.9,.4]});
 // the ring of men, from behind, and the big one among them a little apart
 const men=[[-2.55,2.9,2.70,1.70],[-1.35,3.6,2.95,1.63],[-.15,4.3,3.12,1.74],[1.25,4.2,-3.0,1.66],[2.25,3.3,-2.75,1.71],[3.05,2.3,-2.3,1.64],[3.5,1.2,-1.95,1.68]].map(([x,z,yaw,h],i)=>{const B=WB(h),[X,Z]=loc(x,z),g=group(D,X,gY(X,Z)-.01,Z),bt=[T+.42,T+.24,T+.10,T+.02,T+.30,T+.15,T+.5][i],stp=i%2?0:.16;g.rotation.y=yaw;const k=h/1.68;
  const pose=t=>{const e=sst(bt,bt+.42,t),l1=sst(bt,bt+.24,t),l2=sst(bt+.20,bt+.44,t),b=.006*Math.sin(t*1.9+i);return{pel:[0,.898*k,-stp*e],rot:[.05*Math.sin(i*3),.02,0],sp:[lerp(.14,.0,e)+b,0,0],hd:[.06*Math.sin(t*.8+i),lerp(.10,-.02,e),0],aR:[-.11,.074+.05*Math.sin(Math.PI*l1),.05-stp*l1],aL:[.11,.074+.04*Math.sin(Math.PI*l2),-.06-stp*l2],tR:[-.25,-.05,1],tL:[.25,-.05,1],kR:[-.12,0,1],kL:[.12,0,1],wR:[-.27*k,.80*k,.06-stp*e],wL:[.26*k,.80*k,.05-stp*e],eR:[-1,-.2,-.5],eL:[1,-.2,-.5],dR:[.04,-1,.12],dL:[-.04,-1,.12],bR:[-1,.05,.1],bL:[1,.05,.1]};};
  const nr=i>=1&&i<=3,W=(nr?worker:plain)(g,solve(B,pose(T)),{c:COT[(i*2+1)%7],skin:SKIN[i%5],beltc:["#7A3E30","#4A5A62","#8A7A5A","#5A4636"][i%4],wrap:i===1||i===5,cell:nr?.0092:.0125,it:16,hcell:.005,dust:.5,dirt:.5,beard:.7,hem:.82+.04*(i%3)});let hx=null;if(i%2===0)hx=hatchet(g);return{g,B,pose,W,hx,nr,k};});
 const [bx,bz]=loc(-2.05,1.15),HM=homeAt(D,[bx,gY(bx,bz),bz]);HM.rotation.y=2.0;const bp=t=>{const b=.006*Math.sin(t*1.7),e=sst(T-.1,T+.5,t);return{pel:[0,1.045,0],rot:[0,.02,0],sp:[lerp(.16,.06,e)+b,0,0],hd:[.10,lerp(.30,.12,e),0],aR:[-.16,.105,.05],aL:[.17,.105,-.08],tR:[-.3,-.04,1],tL:[.3,-.04,1],kR:[-.1,0,1],kL:[.1,0,1],wR:[-.35,.90,.06],wL:[.34,.90,.05],dR:[.05,-1,.15],dL:[-.05,-1,.15],bR:[-1,.05,.2],bL:[1,.05,.2],eR:[-.8,-.3,-1],eL:[.8,-.3,-1],br:b};};const BEL=giant(HM,solve(BZ,bp(T)),{cell:.0105,head:{cell:.0036},hand:{cell:.0030}});
 return{scene:D,draw(s){const t=s.t;sand(t);du.go(t);for(const m of men){const p=m.pose(t),P=solve(m.B,p);m.W.pose(P,m.nr?solve(m.B,m.pose(t-.05)):null,{R:m.hx?POSE.grip:POSE.rest,L:POSE.rest});if(m.hx){const h=vec.nrm([.05,-.96,.28]),q=gripOn(p.wR,[0,-1,.1],h,"R",m.k);putTool(m.hx,{at:q.at},h,vec.crs([1,0,0],h));}}BEL.pose(solve(BZ,bp(t)),solve(BZ,bp(t-.06)),{R:POSE.rest,L:POSE.rest});
  const E=[XC+LENS.eye[0],YC+LENS.eye[1],ZC+LENS.eye[2]],g=[XC+LENS.tgt[0],YC+LENS.tgt[1],ZC+LENS.tgt[2]];const f=dolly(E,E,g,g,LENS.fov,{...s,u:0},0);lens(.1,700);return{focus:f-.2,ap:2.2,maxBlur:5,ex:1.0,ao:.8,aoR:.12,bloom:.2,th:1.4,vig:.48,grain:.03,sat:.88};}};};
