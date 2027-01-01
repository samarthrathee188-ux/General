// Shots 52 to 56: the door next door, the line down the middle, the same marks again, and a man who is pleased with himself
import {THREE,V,clamp,lerp,noise,fbm,rng,mesh,group} from "/kit.js";
import {dolly,cam} from "/film/cams.js";
import {track,tracks,at} from "/film/rig.js";
import {HIT,RUN} from "/film/hits.js";
import {earth,limestone,sandMat,worn,broken,many,pyramid,land,patch,sky,sun,haze,kite,cloud,sst,B2,H2,GP,B1,H1,TOP1} from "/film/giza_land.js";
import {crew,walk,sit,blow,plain,worker,whole,WB,COT,SKIN,hatchet,putTool,gripOn,toolQ,hatchetGeo,solve,vec,lp,POSE,blendPose,giant,BZ,BZFAR,plant} from "/film/giza_men.js";
import {northY,plainY,heapY,crest,stones,faceZ,site,backWall,TAL,HOLE,DOOR,FL,WZ} from "/film/giza_heap.js";
import {dust,haze3,flying} from "/film/giza_air.js";
import {ell,cone,box,half,tube,field,skinOf,lin,mix} from "/film/clay.js";
import {day,lens,toe,wallAbove,HOUR} from "/film/giza_s2.js";
import {hollow,HC} from "/film/giza_s3.js";
import {scr,ink,plumb,ring,outE,greatFace,GD,GTOP} from "/film/giza_kit.js";
export const S4={};
// ---- 53 and 54. One picture twice: the lens stands so that both points fall on the same spot of the screen
const EYE=.45,TILT=20*Math.PI/180,FV=62,D1=141.2,EL=(TOP1-EYE)/(D1-(GTOP[2]-GP[1])),D2=(H2-EYE)/EL;
const under=(cx,cz,d,s)=>{const e=[cx,EYE,cz+d];dolly(e,e,[cx,EYE+Math.sin(TILT)*10,cz+d-Math.cos(TILT)*10],[cx,EYE+Math.sin(TILT)*10,cz+d-Math.cos(TILT)*10],FV,{...s,u:0},0);lens(.3,900);};
const FLOOR=()=>earth({c:"#C8B78F",top:1,s:[.5,4,60],a:[.2,.22,.2],b:[.004,.05,0],tk:.1,far:50});
const MORN={dir:[-.82,.52,.20],i:6.0,fd:.0009,sk:{cl:.34,h:"#DCDBD0",m:"#B4C4CC",u:"#7E99AD",band:[.10,.62]}};
// broken stone at the foot of the great one, and the path that feet have worn up to the door
const screeY=(x,z)=>{const d=z-(GP[1]+B1/2);return d<-2?0:Math.max(0,(3.1+.9*noise(x*.09,2)+.5*noise(x*.31,z*.3))*Math.exp(-(((d+3)/9)**2)));};
function plumb1scene(D){const G=greatFace(D);const y=(x,z)=>.10*fbm(x*.09,z*.09,2,3)+screeY(x,z);
 land(D,{at:[GP[0],GP[1]+D1],y:(x,z)=>y(x,z)-(z<GP[1]+B1/2-3?2:0),near:.3,far:900,rows:240,cols:300,mat:FLOOR()});
 stones(D,{n:3600,seed:31,x:[GP[0]-90,GP[0]+90],size:[.16,1.5],pw:3.0,z:(x,u)=>GP[1]+B1/2-1+u*17,low:1.1,y,sink:.16,kinds:7,skip:(x,z,s)=>Math.abs(x-(GP[0]-5.2))<1.5&&s>.3});
 stones(D,{n:500,seed:33,x:[GP[0]-16,GP[0]+16],size:[.04,.32],pw:2.6,z:(x,u)=>GP[1]+B1/2+9+u*14,low:1,y,sink:.1,kinds:4});return{G,y};}
S4.plumb1=async()=>{const D=new THREE.Scene();day(D,"morning",{...MORN,at:[GP[0],44,GP[1]+70],box:110,boxY:88,map:4096,far:700,nb:.10,still:1});const{G}=plumb1scene(D);const T1=HIT["53 the line lands beside the door"],ks=kite(D,{at:[GP[0]+60,118,GP[1]+90],r:14,s:1.5,v:.2});
 return{scene:D,draw(s){ks.go(s.t);under(GP[0],GP[1],D1,s);return{focus:50,ap:0,ex:1.0,ao:.6,aoR:.5,bloom:.15,th:1.4,vig:.42,grain:.03,sat:.9,at:{middle:[990,430]}};},
  over(x,s){const t=s.t,a=scr(GTOP),b=scr([GP[0],.25,GP[1]+B1/2+2.5]),d=scr(G.door);plumb(x,a,b,t,T1-.55,T1);ring(x,d,62,(t-T1-.42)/.35,4);}};};
S4.plumb2=async()=>{const D=new THREE.Scene();day(D,"morning",{...MORN,at:[0,44,70],box:110,boxY:88,map:4096,far:700,nb:.10,still:1});
 pyramid(D,{faces:"N",cap:[.745,9.5],near:(f,u,y)=>y<34&&y>6&&Math.abs(u)<30});hollow(D,{deep:4.6,cell:.02,site:{half:26,cell:.20,dens:1.0}});
 stones(D,{n:420,seed:35,x:[-24,24],size:[.05,.55],pw:2.8,z:(x,u)=>122+u*12,low:1,y:plainY,sink:.14,kinds:5,skip:(x,z)=>Math.abs(x)<1.6});
 stones(D,{n:3600,x:[-112,112],size:[.4,2.6],pw:2.4,low:1.0,k:1.05,skip:x=>Math.abs(x)<25.5});for(const s of[-1,1])patch(D,{x:s<0?[-114,-25.9]:[25.9,114],z:[98,129],nx:150,nz:50,y:(x,z)=>heapY(x,z)-.05});
 land(D,{at:[0,D2],y:(x,z)=>plainY(x,z)-(Math.abs(x)<114&&z<126.6&&z>98?.3:0)-(z<112?1:0),near:.3,far:900,rows:240,cols:300,mat:FLOOR()});
 // seen from here the way in is one black mouth
 {const R=rng(8),sh=new THREE.Shape();for(let i=0;i<22;i++){const a=i/22*6.283,r=.72*(.82+.36*R());sh[i?"lineTo":"moveTo"](Math.cos(a)*r*1.1,Math.sin(a)*r);}const m=mesh(D,new THREE.ShapeGeometry(sh),new THREE.MeshBasicMaterial({color:"#060504"}),HC[0],HC[1],HC[2]+.30);m.castShadow=false;}
 const T1=HIT["54 the line goes into his hole"],du=dust(D,[{t:T1,p:[HC[0],HC[1]-.75,HC[2]+.5],n:22,r:.22,v:[.5,-.25,1.1],life:1.6,size:[.06,.42],a:.22,w:[.2,.1]}],{c:"#EFE4CC",from:[-.8,.6]});
 return{scene:D,draw(s){du.go(s.t);under(0,0,D2,s);return{focus:40,ap:0,ex:1.0,ao:.6,aoR:.5,bloom:.15,th:1.4,vig:.42,grain:.03,sat:.9,at:{middle:[990,430],east:[706,508]}};},
  over(x,s){const t=s.t,a=scr([0,H2-.2,0]),b=scr([HC[0],HC[1],HC[2]]);plumb(x,a,b,t,T1-.70,T1,{gone:1});
   const k=clamp((t-298.72)/.35),al=.95*(1-sst(300.45,300.85,t));ring(x,b,46,(t-T1-.08)/.3,4);ring(x,[GHOST[0],GHOST[1]],62,k,4,al);}};};
// the door of 53, as a place on the screen: worked out with the same lens
const GHOST=(()=>{const o=[GP[0]+GD.u,GD.y+GD.h*.64,GP[1]+B1/2*(1-GD.y/H1)-.7],X=o[0]-GP[0],Y=o[1]-EYE,Z=GP[1]+D1-o[2],c=Math.cos(TILT),n=Math.sin(TILT),dp=Z*c+Y*n,f=1/Math.tan(FV*Math.PI/360)*540;return[960+f*X/dp,540-f*(Y*c-Z*n)/dp];})();
