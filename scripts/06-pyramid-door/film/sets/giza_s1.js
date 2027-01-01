// Shots 5, 17, 18, 19, 23, 28, 30: the pyramid, and one man in front of it
import {THREE,V,clamp,lerp,noise,fbm,rng,mesh,group} from "/kit.js";
import {dolly,cam} from "/film/cams.js";
import {track} from "/film/rig.js";
import {HIT,RUN} from "/film/hits.js";
import {earth,limestone,sandMat,worn,broken,many,pyramid,land,sky,sun,haze,kite,cloud,sst,patch,B2,H2,GP,B1,H1,TOP1} from "/film/giza_land.js";
import {crew,walk,sit,blow,plain,worker,whole,WB,COT,SKIN,hatchet,putTool,gripOn,toolQ,solve,vec,lp,POSE,blendPose,giant,BZ,BZFAR,plant} from "/film/giza_men.js";
import {northY,plainY,heapY,crest,stones,faceZ} from "/film/giza_heap.js";
export const S1={};const Q=new URLSearchParams(location.search),qn=(k,d)=>+(Q.get(k)??d),CX=qn('cx',140),CZ=qn('cz',60),CS=qn('cs',900);
const IN=20.02;
const lens=(near,far)=>{cam.near=near;cam.far=far;cam.updateProjectionMatrix();};
// ---- 5. The cut. From eight kilometres, through a very long lens: the outline of the pile of people is the outline of the pyramid (tri.py: point 960,190, sides 1.243 down for 1).
// Seen 4.6 degrees from the west, so that beside the lit face a strip of the other one lies in shade; that also makes the slope fit
S1.match=async()=>{const D=new THREE.Scene(),ph=4.6*Math.PI/180,d=8000,eye=30,at=[Math.sin(ph)*d,eye,Math.cos(ph)*d],FOV=1.6566;haze(D,"#D3D3CA",.000045);
 sky(D,{zoom:26,cl:.80,h:"#E4DFD0",m:"#C4CCCD",u:"#8DA3B1",w:"#F3F0E6",sun:[-.8,.5,.3],gk:.03,band:[.16,.62],i:1.06});
 pyramid(D,{faces:"NW",cap:[.745,9.5],ch:.70,near:null});
 let gy;land(D,{at:[at[0],at[2]],dir:ph+Math.PI,half:.031,r:u=>1/lerp(1/2900,1/8300,u),rows:520,cols:420,y:gy=(x,z)=>(z>100&&z<420?-.35:lerp(-.35,plainY(x,z),sst(500,2200,z)))-5*sst(146,900,z)+(z>240?Math.min(5.5,.0015*Math.max(0,z-420))*(noise(x*.0062,z*.0013,3)+.6*noise(x*.017,z*.0042,7)+.30*noise(x*.05,z*.014)+.10*noise(x*.14,z*.05)):0),mat:sandMat({s:[9,60,420],a:[.12,.16,.20],b:[.10,.7,0],rip:null,far:90000,c:"#CDBB94"})});
 const farM=new THREE.MeshStandardMaterial({color:"#CDBB94",roughness:1});farM.userData.plain=1;land(D,{at:[at[0],at[2]],dir:ph+Math.PI,half:.03,r:u=>lerp(8240,26000,u),rows:60,cols:60,y:(x,z)=>-1.5+3*noise(x*.004,z*.002,5),mat:farM});
 // wind has laid a clean bank of sand against the heap: there a man of ten pixels can be seen
 const drift=(x,z)=>(5.6+.9*Math.sin(x*.21)+.6*Math.sin(x*.47+1))*Math.exp(-(((x+13)/15)**4))*sst(137.5,120,z)*sst(100,118,z)+.25*noise(x*.3,z*.3)*0;
 patch(D,{x:[-125,125],z:[B2/2-14,B2/2+34],nx:300,nz:70,y:(x,z)=>{const h=Math.max(heapY(x,z),drift(x,z));return h>.02?h:-.30-(z>B2/2+31?.6:0);},mat:earth({c:"#C4B490",top:1,s:[2,14,90],a:[.2,.3,.2],b:[.06,.3,0],far:90000})});
 stones(D,{n:900,seed:31,x:[-230,230],size:[.6,2.6],pw:4,z:(x,u)=>B2/2+33+u*u*60,y:()=>-.3,sink:.2,kinds:4,skip:x=>x>-34&&x<4});stones(D,{n:7600,x:[-114,114],size:[.7,3.8],pw:2.2,low:1.0,k:1.12,skip:(x,z,s)=>drift(x,z)>heapY(x,z)+.3*s});
 // he, large enough to be seen: he comes in from the right, his long shadow behind him, and walks to the foot of it. The very long lens makes him as tall as its lowest courses
 const SC=12.5,dd=5480,VW=1.70,wk=t=>{const u=lerp(61,27,clamp((t-17.2)/4.5)),c=Math.cos(ph),n=Math.sin(ph),X=at[0]-n*dd+c*u*1.0*2.0,Z=at[2]-c*dd-n*u*2.0;return[X,gy(X,Z)*0+GR,Z];},GR=gy(at[0]-Math.sin(ph)*dd+100*Math.cos(ph),at[2]-Math.cos(ph)*dd),sp=68/4.5,man=crew(D,{w:{B:WB(1.99),n:36,f:u=>walk(u,{k:1.12,L:.86,lean:.10,swing:.34}),o:{...BZFAR,cell:.011}}},[{act:"w",where:t=>({at:wk(t),yaw:-Math.PI/2+ph-.35}),s:SC,go:t=>.2+(t-17.2)*sp/(2*.86*1.12*SC)}],{cell:.03});
 // his shadow lies flat along the sand, away from the sun
 const shd=(()=>{const c=document.createElement("canvas");c.width=512;c.height=64;const x=c.getContext("2d"),g=x.createLinearGradient(0,0,512,0);g.addColorStop(0,"rgba(40,30,18,.78)");g.addColorStop(.6,"rgba(40,30,18,.60)");g.addColorStop(1,"rgba(40,30,18,0)");x.fillStyle=g;x.filter="blur(3px)";x.beginPath();x.moveTo(4,22);x.lineTo(250,16);x.quadraticCurveTo(330,10,400,16);x.lineTo(490,24);x.quadraticCurveTo(506,32,490,40);x.lineTo(400,48);x.quadraticCurveTo(330,54,250,48);x.lineTo(4,42);x.closePath();x.fill();const m=new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(c),transparent:true,depthWrite:false,depthTest:false});const o=mesh(D,new THREE.PlaneGeometry(1,1),m);o.castShadow=o.receiveShadow=false;o.renderOrder=2;return o;})();
 many(D,broken(5,18),earth({c:"#FFFFFF",local:1,s:[1,4,30],flat:1,far:90000}),[[1.4,5.4],[5.6,3.8],[-3.4,1.2]].map(([x,s],i)=>({p:[x,-.3+s*.28,z1+(i<2?2.4:-2.2)],r:[.2*i,1.3*i,.1],s,c:[.62,.52,.38]})));
 const su=sun(D,{dir:[-.86,.46,.17],i:7.4,box:135,boxY:110,at:[0,45,70],map:4096,far:900,hemi:.62,sky:"#B4CBE4",still:1,nb:.12,bias:-.0003});
 return{scene:D,draw(s){const t=s.t,k=sst(17.93,21.56,t);man(t);{const p=wk(t),L=56;shd.position.set(p[0]+Math.cos(ph)*L/2,p[1]+1.1,p[2]-Math.sin(ph)*L/2);shd.rotation.y=ph;shd.scale.set(L,3.2,1);}cloud.value.set(-t*12+CX,CZ,.62,CS);
  dolly(at,at,[0,68.5,0],[0,68.5,0],FOV*(1-.02*k),{...s,u:0},0);lens(1500,40000);return{ap:0,ex:.92,bloom:.12,th:1.25,grain:.03,vig:.32,ao:.5,aoR:6};}};};
