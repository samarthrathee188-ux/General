// a bench to look at one workman, not part of the film
import {THREE,V,clamp,lerp,noise,rng,mesh,group} from "/kit.js";
import {dolly,cam} from "/film/cams.js";
import {earth,sandMat,land,sky,sun,haze} from "/film/giza_land.js";
import {crew,walk,sit,blow,plain,worker,whole,WB,COT,SKIN,hatchet,putTool,solve} from "/film/giza_men.js";
export const ST={test:async()=>{const D=new THREE.Scene(),Q=new URLSearchParams(location.search),q=(k,d)=>+(Q.get(k)??d);D.background=new THREE.Color("#C8CCCB");land(D,{at:[0,3],y:()=>0,far:40,rows:60,cols:60});sun(D,{dir:[-.8,.6,.45],i:5,box:4,hemi:.7});
 const T=1.8,f=blow(T,{}),B=WB(1.68),P0=solve(B,f(-1.35)),W=worker(D,P0,{face:Q.get('face')||0}),hx=hatchet(D),f2=blow(T,{two:1}),W2=plain(D,solve(WB(1.7),f2(-1.35)),{c:COT[1],skin:SKIN[2]}),g2=group(D,1.5,0,0);g2.add(W2);const h2=hatchet(g2);
 const go=crew(D,{w:{B:WB(1.68),n:24,f:u=>walk(u),o:[{},{c:COT[2]}]},b:{n:20,f:u=>f(-T+u*T),o:{},tool:1},s:{n:4,f:u=>sit(.4)}},[{act:"w",at:[-1.4,0,0],yaw:q('yaw',0),go:t=>t*.9},{act:"b",at:[-2.6,0,0],yaw:q('yaw',0),go:t=>t/T},{act:"s",at:[2.8,0,0],yaw:q('yaw',0)}]);
 const r=group(D);r.add(W.tunic,W.belt,...Object.values(W.parts),hx);if(W.head)r.add(W.head);r.add(W.hR,W.hL);r.rotation.y=q('yaw',0);g2.rotation.y=q('yaw',0);
 return{scene:D,draw(s){const t=s.t,u=q('u',9)<9?q('u',9):t-169,p=f(u),P=solve(B,p);W.pose(P,solve(B,f(u-.05)));putTool(hx,p.tool,p.tool.h,p.tool.e);const p2=f2(u),P2=solve(WB(1.7),p2);W2.pose(P2);putTool(h2,p2.tool,p2.tool.h,p2.tool.e);go(t);
  const fc=dolly([q('x',0),1.2,q('z',4.6)],[q('x',0),1.2,q('z',4.6)],[q('x',0),.95,0],[q('x',0),.95,0],q('fov',42),{...s,u:0},0);return{focus:fc,ap:0,ex:1,ao:.8,aoR:.1,vig:.2,clean:1,nocap:1};}};}};
