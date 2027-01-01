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
import {scr,ink,plumb,ring,outE,greatFace,GD,GTOP,walker,blendP,touch,homeAt,into} from "/film/giza_kit.js";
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
  over(x,s){const t=s.t,a=scr(GTOP),b=scr([GP[0],.25,GP[1]+B1/2+2.5]),d=scr(G.door);plumb(x,a,b,t,T1-.55,T1);ring(x,d,74,(t-T1-.42)/.35,4);}};};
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
   const k=clamp((t-298.72)/.35),al=.95*(1-sst(300.45,300.85,t));ring(x,b,46,(t-T1-.08)/.3,4);ring(x,[GHOST[0],GHOST[1]],74,k,4,al);}};};
// the door of 53, as a place on the screen: worked out with the same lens
const GHOST=(()=>{const o=[GP[0]+GD.u,GD.y+GD.h*.64,GP[1]+B1/2*(1-GD.y/H1)-.7],X=o[0]-GP[0],Y=o[1]-EYE,Z=GP[1]+D1-o[2],c=Math.cos(TILT),n=Math.sin(TILT),dp=Z*c+Y*n,f=1/Math.tan(FV*Math.PI/360)*540;return[960+f*X/dp,540-f*(Y*c-Z*n)/dp];})();

// ---- 52. He goes to the neighbour's house. Eleven steps, a palm on the wall; he looks up, and there it is
S4.nextdoor=async()=>{const D=new THREE.Scene(),X0=GP[0]-2.1,Z0=GP[1]+B1/2;day(D,"morning",{...MORN,dir:[-.74,.50,.42],at:[X0,7,Z0-1],box:19,map:4096,far:160,nb:.03,still:0,sk:{...MORN.sk,cl:.5}});
 const GF=greatFace(D,{keep:(f,u,y)=>Math.abs(u-GD.u)<64,near:(f,u,y)=>y<34&&Math.abs(u-GD.u)<34});
 const y=(x,z)=>.05*fbm(x*.2,z*.2,2,3);land(D,{at:[X0+1,Z0+6],y:(x,z)=>y(x,z)-(z<Z0-1.5?1.5:0),near:.3,far:600,rows:220,cols:260,mat:FLOOR()});
 stones(D,{n:260,seed:36,x:[X0-14,X0+14],size:[.05,.5],pw:2.6,z:(x,u)=>Z0+.3+u*u*9,low:1,y,sink:.14,kinds:5,skip:(x,z,s)=>{const d=z-Z0;return d>.1&&Math.abs(x-(X0+.16*d+1.0))<.9+s;}});
 const ST=RUN["52 eleven steps, every step"],PA=HIT["52 his palm on the wall"],n=ST.length,L=.74,len=(n-2)*L;
 // along the foot of the wall from the right; the last three steps turn him to face it, half to the left, where the door is
 const cv=new THREE.CatmullRomCurve3([V(X0+6.9,0,Z0+2.25),V(X0+4.0,0,Z0+2.10),V(X0+1.4,0,Z0+1.90),V(X0-.15,0,Z0+1.55),V(X0-.85,0,Z0+1.06),V(X0-1.35,0,Z0+.35)]),pts=cv.getSpacedPoints(400),cl=cv.getLength(),stop=cl-.86,path=s=>{const u=clamp((stop-len+s)/cl,0,1)*400,i=Math.min(399,Math.floor(u)),a=pts[i],b=pts[i+1];return[lerp(a.x,b.x,u-i),lerp(a.z,b.z,u-i)];},go=walker(BZ,ST,path,{s:ST.map((_,i)=>Math.min(i,n-2)*L),first:"R",y,lean:.05,look:.10});
 const gE=go(296),hw=gE.W(.50,1.72,.1),hit=touch(GF.py,hw,gE.U([.10,0,1]),3),PM=hit?vec.add(hit.p,gE.U([0,0,-.035])):gE.W(.5,1.7,.7);console.warn("palm",JSON.stringify(PM),hit?.d);
 const HM=homeAt(D,[X0,0,Z0]),B=giant(HM,solve(BZ,into(HM,go(292.2).p)),{cell:.0095,head:{cell:.0032},hand:{cell:.0024}}),ks=kite(D,{at:[X0-16,62,Z0+2],r:9,s:1.5,v:.25});
 const K=tracks({h:[[PA-.62,0],[PA,1,"hit"],[297,1]],up:[[293.55,0],[294.45,1],[297,1.0]]});
 const pose=t=>{const g=go(t),m=at(K,t),p=blendP(g.p,{wL:vec.add(PM,gE.U([0,-.10,-.02])),dL:gE.U([.14,1,.10]),bL:gE.U([-.06,.10,-1]),eL:gE.U([1,-.7,-.1])},m.h);p.hd=[lerp(lerp(.30,.45,sst(292.6,293.5,t)),.34,m.up),lerp(p.hd[1]-.22,-.60,m.up),0];p.sp=[p.sp[0]-.14*m.up+.05*m.h*(1-m.up),p.sp[1]-.10*m.h,0];return p;};
 // a swallow goes in at the open door
 const sw=new THREE.Group();D.add(sw);{const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute([0,0,-.09,.22,.03,.02,0,0,.06,-.22,.03,.02,.03,0,.15,-.03,0,.15],3));g.setIndex([0,2,1,0,3,2,2,4,5]);mesh(sw,g,new THREE.MeshBasicMaterial({color:"#1C1A1C",side:THREE.DoubleSide})).castShadow=false;}
 const dr=[GP[0]+GD.u,GD.y+.9,GP[1]+B1/2*(1-GD.y/H1)-1.0];
 return{scene:D,draw(s){const t=s.t,P=solve(BZ,into(HM,pose(t))),Pl=solve(BZ,into(HM,pose(t-.05)));B.pose(P,Pl,{L:blendPose(POSE.rest,POSE.flat,at(K,t).h),R:POSE.rest});ks.go(t);const u=(t-291.55)/.95;sw.visible=u>0&&u<1;if(sw.visible){const e=u;sw.position.set(lerp(dr[0]+9,dr[0],e),lerp(dr[1]+7,dr[1],e*e*(3-2*e))+.5*Math.sin(u*9)*(1-u),lerp(dr[2]+12,dr[2]+.3,e));sw.rotation.set(-.3,-.6,.9*Math.sin(t*34));}
  const e=sst(290.3,294.6,t),eye=[X0-.9,.60,Z0+6.0-.35*e],tg=[lerp(X0-2.0,X0-2.1,e),lerp(4.55,4.75,e),Z0-3.5];const f=dolly(eye,eye,tg,tg,52,{...s,u:0},0);lens(.1,900);return{focus:7,ap:0,ex:1.0,ao:.7,aoR:.35,bloom:.15,th:1.4,vig:.42,grain:.03,sat:.9};}};};

// ---- 55. Along his own heap. Here the loose stones and his hole; hard ones; and there, thirty feet on, the same loose stones again
S4.marks=async()=>{const D=new THREE.Scene();day(D,"morning",{dir:[-.80,.46,.36],i:6.0,at:[-4,2,116],box:17,map:4096,far:140,fd:.004,nb:.02,sk:{cl:.4}});
 // where nobody has ever tied the stones down: loose, pale, small. soft(x,z) 0..1
 const soft=(x,z)=>Math.max(Math.exp(-(((x-DOOR)/2.5)**4)),Math.exp(-((x/3.6)**4)))*sst(106,109,z);
 const SL=HIT["55 the same stones run, over here"],G=hollow(D,{deep:4.6,cell:.016,site:{at:-4,half:22,cell:.16,skip:(x,z,s)=>Math.abs(x)<2.9&&z>WZ-.6&&s>.22||(Math.exp(-(((x-DOOR)/2.2)**4))>.35&&s>.20&&z>107.5)}});wallAbove(D,{at:-4,w:70,y1:48,y0:3});
 land(D,{at:[-3,127],y:(x,z)=>plainY(x,z)-(x>-25.6&&x<17.6&&z<126.9&&z>98.4?.25:0)-(z<112?1:0),near:.3,far:500,mat:FLOOR()});
 const pale=(x0,w,n,seed)=>{const R=rng(seed),L=[[],[],[],[]];for(let i=0;i<n;i++){const x=x0+(x0?(R()+R()-1)*w*1.25:(R()*2-1)*w),h=crest(x),z=lerp(x0?108.2:106.5,faceZ(h)+h/TAL+1.2,Math.pow(R(),.8));if(!x0&&(Math.abs(x)<2.3&&z>WZ-.9||Math.abs(x)>w*(.72+.28*R())))continue;const s=.06+R()*R()*.26,k=.95+.35*R();L[i&3].push({p:[x,G.top(x,z)+s*.14,z],r:[R()*3,R()*6,R()*3],s,c:x0?[1.02*k,.95*k,.80*k]:[.92*k,.85*k,.70*k]});}L.forEach((q,i)=>many(D,broken(210+seed*4+i,12+i),earth({c:"#FFFFFF",local:1,s:[.5,2,20],a:[.22,.2,.1],b:[.005,.016,0],sk:.1,flat:1,far:40}),q));};
 // rubble leans against the cut stone on every side, so that the hole lies in a wall and not in a slab
 {const R=rng(77),q=[];for(let i=0;i<54;i++){const u=i/54*3.9-1,a=u<0?[-1.22,u]:u<2.0?[-1.22+u*1.22,1.06]:[1.22,1.06-(u-2.0)*1.06],s=.20+R()*.30;q.push({p:[HC[0]+a[0]*(1.0+.14*R()),HC[1]+a[1]*(1.0+.16*R()),HC[2]+.24+R()*.22],r:[R()*3,R()*6,R()*3],s,c:[.84,.77,.61].map(v=>v*(.86+.24*R()))});}many(D,broken(431,16),earth({c:"#FFFFFF",local:1,s:[.5,2,20],a:[.22,.2,.1],b:[.005,.016,0],sk:.1,flat:1,far:40}),q);}
 pale(DOOR,2.0,2100,1);pale(0,5.0,6400,2);
 // clean sand that the wind has laid between them
 const R=rng(9),fl=[];for(let i=0;i<30;i++){const x=DOOR+(R()-.5)*1.7,z=115.2+(R()-.5)*1.5,s=i<7?.20+R()*.14:.05+R()*.10;fl.push({t:SL+i*.022+R()*.08,p:[x,G.top(x,z)+s*.34,z],v:[(R()-.5)*.25,.05,.5+R()*.5],s,floor:(a,b)=>G.top(a,b),b:.12,f:.985,roll:.990,max:1.9,spin:3,c:[.88,.80,.64]});}
 const ch=flying(D,fl),du=dust(D,[{t:SL,p:[DOOR,G.top(DOOR,115.2)+.1,115.3],n:34,r:.55,v:[.1,.45,.8],life:2.2,size:[.08,.75],a:.20,w:[.25,.1],over:.3}],{c:"#F1E6CE",from:[-.9,.5]});
 // he: his back, his turban, near us on the right. The eyes go first, then the head, then the shoulders
 const px=1.55,pz=122.2,gy=G.top(px,pz),pose=t=>{const h=sst(301.15,301.75,t),b=sst(301.5,302.3,t),q=.006*Math.sin(t*2.0)*(1-sst(305.6,305.8,t)*(1-sst(306.6,307,t))),W=(x,h_,z)=>[px-x,gy+h_,pz-z],U=v=>[-v[0],v[1],-v[2]];return{pel:W(0,1.045,0),rot:[Math.PI+.10*b,.02,0],sp:[.03+q,.34*b,0],hd:[.52*h-.12*b,.06,-.04*h],aR:W(-.16,.105,-.04),aL:W(.17,.105,.06),tR:U([-.3,-.04,1]),tL:U([.3,-.04,1]),kR:U([-.1,0,1]),kL:U([.1,0,1]),wR:W(-.36,.90,.02),wL:W(.36,.90,.05),dR:U([.05,-1,.15]),dL:U([-.05,-1,.15]),bR:U([-1,.05,.2]),bL:U([1,.05,.2]),eR:U([-.8,-.3,-1]),eL:U([.8,-.3,-1]),br:q}};
 const HM=homeAt(D,[px,gy,pz]),B=giant(HM,solve(BZ,into(HM,pose(301))),{cell:.0095,head:{cell:.0030},hand:{cell:.0030}});
 return{scene:D,draw(s){const t=s.t;B.pose(solve(BZ,into(HM,pose(t))),solve(BZ,into(HM,pose(t-.06))),{R:POSE.rest,L:POSE.rest});ch.go(t);du.go(t);
  const u=clamp((t-301.5)/(305.4-301.5)),e=u*u*u*(u*(u*6-15)+10);const eye=[lerp(.35,-5.2,e),lerp(1.95,2.45,e),lerp(124.6,128.9,e)],tg=[lerp(.35,-5.2,e),lerp(1.75,1.85,e),113.5];const f=dolly(eye,eye,tg,tg,lerp(38,42,e),{...s,u:0},0);lens(.1,700);const m=scr([DOOR/2,.35,119.9]);
  return{focus:lerp(10.5,15,e),ap:lerp(3,1.2,e),maxBlur:8,ex:1.0,ao:.8,aoR:.2,bloom:.15,th:1.4,vig:.45,grain:.03,sat:.9,at:{feet30:[m[0],m[1]-26]}};},
  over(x,s){const k=outE((s.t-302.85)/.7);if(k<=0)return;const P=q=>scr([lerp(-.2,DOOR,q),.35,119.9]);x.save();ink(x,5);x.beginPath();for(let i=0;i<=40;i++){const p=P(i/40*k);x[i?"lineTo":"moveTo"](p[0],p[1]);}x.stroke();for(const q of k>.98?[0,1]:[0]){const p=P(q);x.beginPath();x.moveTo(p[0],p[1]-20);x.lineTo(p[0],p[1]+20);x.stroke();}x.restore();}};};
// ---- 56. He tries not to look pleased with himself
S4.pleased=async env=>{const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.18;day(D,"morning",{dir:[-.72,.44,.54],i:4.6,at:[-6,1.6,122],box:5,map:2048,far:60,fd:.006,hemi:.95,ground:"#D8C194",sk:{cl:.4}});const G=site(D,{at:-4,half:16,cell:.2});wallAbove(D,{at:-4,w:60,y1:44,y0:3});land(D,{at:[-6,123],y:(x,z)=>plainY(x,z)-(z<127?.25:0)-(z<112?1:0),near:.3,far:400,rows:160,cols:200});
 const px=-6,pz=122.5,gy=plainY(px,pz),BR=HIT["56 one breath through his nose"],SM=HIT["56 the corner of his mouth"],yw=-.50,q=new THREE.Quaternion().setFromAxisAngle(V(0,1,0),yw),W=(x,h,z)=>{const v=V(x,0,z).applyQuaternion(q);return[px+v.x,gy+h,pz+v.z];},U=v=>{const w=V(...v).applyQuaternion(q);return[w.x,w.y,w.z];};
 const K=tracks({lid:[[307.8,.42],[308.05,.42],[308.35,.56],[309.55,.56],[309.62,.05],[309.70,.05],[309.84,.55],[SM+.1,.52],[SM+.5,.44],[313,.44]],sm:[[SM-.12,-.10],[SM+.28,1.5],[311.05,.9],[311.55,1.9],[313,1.9]],br:[[307.8,.2],[SM+.25,.2],[SM+.65,2.6],[313,2.2]],b2:[[307.8,.2],[SM+.35,.3],[SM+.8,.7],[313,.6]],nose:[[BR-.35,0],[BR,1],[BR+.55,0]],hy:[[307.8,.02],[SM,.03],[311.3,.14],[313,.16]],hp:[[307.8,.05],[308.6,-.02],[SM+.2,.0],[311.3,.06],[313,.05]],ey:[[307.8,-.10],[309.5,-.08],[309.7,.04],[311.0,.06],[311.15,.20],[313,.20]]});
 const pose=t=>{const m=at(K,t),b=.006*m.nose+.0025*Math.sin(t*1.8);return{pel:W(0,1.045,0),rot:[yw,.01,0],sp:[.04-b*1.2,0,0],hd:[m.hy,m.hp+.018*m.nose,-.02+.03*sst(SM,SM+.7,t)],br:b,aR:W(-.16,.105,0),aL:W(.17,.105,0),tR:U([-.3,-.04,1]),tL:U([.3,-.04,1]),kR:U([-.1,0,1]),kL:U([.1,0,1]),wR:W(-.35,.89,.03),wL:W(.35,.89,.03),dR:U([.05,-1,.15]),dL:U([-.05,-1,.15]),bR:U([-1,.05,.2]),bL:U([1,.05,.2]),eR:U([-.8,-.3,-1]),eL:U([.8,-.3,-1])};};
 const HM=homeAt(D,[px,gy,pz]),B=giant(HM,solve(BZ,into(HM,pose(308))),{talk:1,cell:.0075,hand:{cell:.005},head:{cell:.0016,beard:{n:7000}},eyes:{lid:.5}});
 return{scene:D,draw(s){const t=s.t,m=at(K,t),P=solve(BZ,into(HM,pose(t)));B.pose(P,solve(BZ,into(HM,pose(t-.06))),{R:POSE.rest,L:POSE.rest},{lid:m.lid,yaw:m.ey,pitch:0,browL:m.br,browR:m.b2,smile:m.sm,shut:1,press:.25*sst(308.6,309.4,t)*(1-sst(SM,SM+.3,t))});
  const c=vec.add(P.J.hd,[px,gy,pz]),e=clamp((t-307.83)/4.6),E=e*e*(3-2*e),d=1.20-.05*E,eye=[c[0]+.185,c[1]+.02,c[2]+d],tg=[c[0]+.222,c[1]+.005,c[2]];const f=dolly(eye,eye,tg,tg,24,{...s,u:0},0);lens(.05,600);return{focus:d-.10,ap:10,maxBlur:14,ex:1.0,ao:.7,aoR:.03,bloom:.15,th:1.4,vig:.45,grain:.03,sat:.9};}};};
