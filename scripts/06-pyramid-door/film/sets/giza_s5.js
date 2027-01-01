// Shots 57 to 59: a word goes along the line; a traveller who is ready to go; a stone of another kind
import {THREE,V,clamp,lerp,noise,fbm,rng,mesh,group} from "/kit.js";
import {dolly,cam} from "/film/cams.js";
import {track,tracks,at,skin,on} from "/film/rig.js";
import {HIT,RUN} from "/film/hits.js";
import {earth,limestone,sandMat,worn,broken,many,pyramid,land,patch,sky,sun,haze,kite,cloud,sst,B2,H2,GP,B1,H1,TOP1} from "/film/giza_land.js";
import {crew,walk,sit,blow,plain,worker,whole,WB,COT,SKIN,hatchet,putTool,gripOn,toolQ,hatchetGeo,solve,vec,lp,POSE,blendPose,giant,BZ,BZFAR,plant,HEAD,LEG,ARM,dirOf} from "/film/giza_men.js";
import {northY,plainY,heapY,crest,stones,faceZ,site,backWall,TAL,HOLE,DOOR,FL,WZ} from "/film/giza_heap.js";
import {dust,haze3,flying} from "/film/giza_air.js";
import {ell,cone,box,half,tube,curve,field,skinOf,lin,mix} from "/film/clay.js";
import {day,lens,toe,wallAbove,HOUR} from "/film/giza_s2.js";
import {scr,ink,outE,walker,blendP,touch} from "/film/giza_kit.js";
export const S5={};
const FLOOR=()=>earth({c:"#C8B78F",top:1,s:[.5,4,60],a:[.2,.22,.2],b:[.004,.05,0],tk:.1,far:50});
// ---- 57. A word goes along the line, mouth to ear, towards us. Then a very large shadow, and everybody digs
S5.whisper=async()=>{const D=new THREE.Scene(),zt=toe(0);day(D,"morning",{dir:[-.34,.40,.85],c:"#FFE4BE",i:5.6,hemi:.62,at:[-3.2,1.2,118.9],box:9,map:4096,far:80,nb:.012,fd:.010,sk:{cl:.4}});
 const G=site(D,{at:-6,half:18,cell:.14,big:1.7,skip:(x,z,s)=>s>.34&&z>toe(x)-1.3-s*.6&&x>-9,chips:[[-1.5,zt+1.0,2.6,520,.07],[-5,zt+1,2.6,400,.08]]});wallAbove(D,{at:-20,w:62,y1:44,y0:3});
 land(D,{at:[2,zt+2],y:(x,z)=>plainY(x,z)-(x>-23.6&&x<11.6&&z<126.9&&z>98.4?.25:0)-(z<112?1:0),near:.3,far:700,mat:FLOOR()});
 const T0=HIT["57 the word starts far off"],SH=HIT["57 his shadow, both stop"],N=7,M=[];
 for(let i=0;i<N;i++){const h=[1.70,1.63,1.74,1.66,1.60,1.71,1.68][i],x=[.05,-1.06,-2.12,-3.24,-4.22,-5.38,-6.36][i],z=toe(x)+[.30,.16,.34,.20,.36,.18,.30][i],B=WB(h),k=h/1.68,g=group(D,x,G.top(x,z)-.015,z),T=[2.3,2.5,2.15,2.4,2.25,2.5,2.3][i];g.rotation.y=Math.PI+[.10,-.06,.08,-.05,.10,-.08,.05][i];
  const tell=T0+(N-1-i)*.42,hear=tell-.46,stop=hear-.35,f=blow(T,{k,step:.10,hy:.56,reach:0,lz:.10}),fb=blow(1.05,{k,step:.10,hy:.56,lz:.10}),go_=SH+.38+[.0,.05,.10,.03,.12,.07,.14][i]; // the hatchets go down together, much too busily
  // he digs until the word is near; then the hatchet rests against his thigh
  const rest={pel:[0,.895*k,0],rot:[0,.05,0],sp:[.16,0,0],hd:[0,.10,0],wR:[-.26*k,.86*k,.20*k],h:[.06,-.80,.60],wL:[.24*k,.84*k,.14*k],eR:[-1,-.2,-.6],eL:[1,-.2,-.6]};
  const pose=t=>{const ph=-T+.10+.9-(stop-t),q=t<go_?f(t<stop?ph-0:-T+1.0):fb(-1.05+.50+(t-go_)*1.0),a=sst(stop-.25,stop+.30,t)*(1-sst(go_-.16,go_+.12,t));let p=blendP(q,{pel:[q.pel[0],rest.pel[1],0],rot:rest.rot,sp:rest.sp,hd:rest.hd,wR:rest.wR,wL:rest.wL,eR:rest.eR,eL:rest.eL,br:0},a);
   // he leans to the left and gives his ear; then he turns to the right, a hand before his mouth; then his shoulders shake once
   const e=sst(hear-.16,hear+.18,t)*(1-sst(tell-.06,tell+.20,t)),w=sst(tell-.06,tell+.26,t)*(1-sst(tell+.52,tell+.86,t)),j=Math.exp(-(((t-tell-.98)/.20)**2))*Math.sin((t-tell)*26)*.012,ed=sst(tell+.5,tell+.9,t)*(1-sst(SH-.10,SH+.05,t)),fz=sst(SH-.05,SH+.10,t)*(1-sst(go_-.1,go_,t));
   if(a>0){p.sp=[p.sp[0]+.05*w+j*.8,p.sp[1]+.20*e-.36*w,p.sp[2]-.17*e+.15*w];p.hd=[p.hd[0]-.10*e-.78*w-(.10+.10*Math.sin(t*.9+i))*ed-.0*fz,p.hd[1]+.06*e+.02*w+.10*ed+.04*fz,p.hd[2]-.20*e+.16*w];p.shR=[j,0];p.shL=[j,0];
    // the left hand beside the mouth, its back to the sun
    p.wL=lp(p.wL,[-.02*k,1.395*k,.30*k],w);p.eL=lp(p.eL,[.7,-.9,.2],w);p.dL=lp([-.25,-.75,.60],[-.72,.66,-.10],w);p.bL=lp([.35,.55,.75],[.45,.35,.80],w);}
   const hd=vec.nrm(lp(q.tool.h,rest.h,a)),gr=gripOn(p.wR,vec.nrm(vec.sub(p.wR,[-.22*k,1.25*k,.1])),hd,"R",k);p.dR=gr.d;p.bR=gr.b;p.tool={at:gr.at,h:hd,e:vec.nrm(vec.crs([1,0,0],hd))};p.w_=0;return p;};
  const near=i<3,o={c:COT[(i*2+1)%7],skin:SKIN[i%5],beltc:["#7A3E30","#4A5A62","#8A7A5A","#5A4636"][i%4],wrap:i===1||i===5,dust:.38,beard:i%3?.8:.5,hem:.80+.04*(i%3)},P0=solve(B,pose(stop+.5)),W=(near?worker:plain)(g,P0,near?{...o,cell:.0088,hcell:.0044,acell:.0058,it:18,pL:POSE.flat,legs:1}:{...o,cell:.0122});M.push({W,B,pose,hx:hatchet(g),near,g,tell,i});}
 const R=rng(17),men=[];let x=-7.9;while(x>-22){const z=toe(x)+.1+R()*.5;men.push({act:"a",at:[x,G.top(x,z)-.02,z],yaw:Math.PI+(R()-.5)*.5,s:.94+R()*.1,T:2.0+R()*.6,ph:R()});x-=.95+R()*.6;}men.forEach(m=>m.go=t=>m.ph+(t<SH-.05?t-300:t<SH+.4?SH-.05-300:SH-.05-300+(t-SH-.4)*1.9)/m.T);const f1=blow(1.8,{}),go=crew(D,{a:{n:22,f:u=>f1(-1.8+u*1.8),tool:1,o:[{},{c:COT[1],skin:SKIN[2],wrap:1}]}},men);
 // whose shadow it is, everybody knows. He himself stays out of the picture, on the left, behind us
 const sh=plain(D,solve(BZ,{pel:[0,1.045,0],rot:[0,0,0],sp:[0,0,0],hd:[0,0,0]}),{...BZFAR,cell:.03});sh.material=new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false});sh.material.userData.plain=1;sh.receiveShadow=false;sh.userData.sh=1;
 const SX=track([[321.60,-9.4],[322.80,-3.05],[324.2,-2.95]]);
 const du=haze3(D,{t0:312,n:46,box:[-9,.2,117,2,2.0,121.5],size:1.2,a:.045,w:[.16,.02],c:"#FFF0D4",shade:"#CDBB98",from:[-.8,.5]}),ev=[];for(const m of M){for(let t=312;t<m.tell-.8;t+=2.3)ev.push({t:t+(m.i*.37)%1.4,p:[m.g.position.x-.1,.55,m.g.position.z-.62],n:8,r:.2,v:[.1,.7,.3],life:1.8,size:[.05,.35],a:.15,w:[.2,.03]});for(let k=0;k<3;k++)ev.push({t:SH+.42+.55+k*1.05,p:[m.g.position.x-.1,.55,m.g.position.z-.62],n:16,r:.24,v:[.1,.9,.3],life:1.8,size:[.05,.42],a:.22,w:[.2,.03]});}const d2=dust(D,ev,{c:"#F6E6C6",shade:"#BBA47E",from:[-.8,.6]});
 const FO=track([[312.4,7.0],[316.6,8.6],[T0,8.9],[319.5,3.5],[321.7,3.6],[322.5,4.6],[324,4.6]]);
 return{scene:D,draw(s){const t=s.t;for(const m of M){const P=solve(m.B,m.pose(t));m.W.pose(P,m.near?solve(m.B,m.pose(t-.05)):null,{L:blendPose(POSE.rest,POSE.flat,.8)});const q=m.pose(t).tool;putTool(m.hx,q,q.h,q.e);}go(t);du.go(t);d2.go(t);sh.visible=t>321.3;sh.position.set(SX(t),0,zt+3.1);sh.rotation.y=Math.PI-.45;
  const eye=[2.75,1.56,zt+2.35],tg=[-3.1,1.30,zt-.25];const f=dolly(eye,[eye[0]-.10,eye[1],eye[2]-.04],tg,tg,25,s,.0006);lens(.08,800);return{focus:FO(t),ap:7,maxBlur:11,ex:1.0,ao:.8,aoR:.08,bloom:.2,th:1.4,vig:.5,grain:.03,sat:.88,at:{magnoon:[1010,300]}};}};};
