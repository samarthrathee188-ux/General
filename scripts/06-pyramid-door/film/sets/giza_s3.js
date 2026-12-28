// Shots 38, 40, 47, 48, 50, 51: the wrong hole, and what comes of it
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
import {oilLamp} from "/film/granite.js";
import {candleLight} from "/film/folk1818.js";
export const S3={};
// ---- the wrong hole. HC its middle; .9 m wide and nowhere round; every mark of the pick points inward
export const HC=[HOLE,FL+.98,WZ+.12];
const rim=a=>.45*(1+.16*noise(Math.cos(a)*1.3+5,Math.sin(a)*1.3)+.10*noise(Math.cos(a)*3.1,Math.sin(a)*3.1,7));
export const inHole=(x,y,s=0)=>Math.hypot((x-HC[0])/1.06,(y-HC[1])/.92)<rim(Math.atan2(y-HC[1],x-HC[0]))+s;
// the ring of broken stone round it and the first metres of what is behind, one surface. deep: how far in
export function hackedHole(D,o={}){const R=rng(33),d=o.deep||3.2,S=[box([HC[0],HC[1]+.05,HC[2]-d/2],[1.15,.98,d/2],.05,{k:.02})],F=[];for(let i=0;i<40;i++){const a=R()*6.283,r=.58+R()*.42;const q=box([HC[0]+Math.cos(a)*r*1.05,HC[1]+Math.sin(a)*r*.92,HC[2]-.13+R()*.17],[.10+R()*.19,.08+R()*.14,.16],.010,{k:.008,rot:[(R()-.5)*.6,(R()-.5)*.6,(R()-.5)*1.1]});S.push(q);F.push(field([{k:.001,s:[q]}]));}
 // the way in: it bends and dips, and rubble lies along its sides
 const ax=z=>[HC[0]+.10*noise(z*.8,3),HC[1]-.02+.08*noise(z*.7,9)],T=[];for(let i=0;i<=16;i++){const z=.16-i*d/14,[x,y]=ax(z);T.push(ell([x,y,HC[2]+z],[rim(i*1.3)*1.10,rim(i*2.1+2)*.96,.22],{op:1,k:.05,rot:[0,0,noise(i,2)*.4]}));}
 for(let i=0;i<17;i++){const a=i/17*6.283+R()*.2,r=rim(a);T.push(box([HC[0]+Math.cos(a)*r*1.06*.76,HC[1]+Math.sin(a)*r*.92*.76,HC[2]+.02],[.11+.08*R(),.07+.07*R(),.24],.004,{op:1,k:.006,rot:[(R()-.5)*.5,(R()-.5)*.5,a+(R()-.5)*1.6]}));}
 // the marks: 8 to 20 cm long, 3 cm deep, from the edge inward
 const mk=[];for(let i=0;i<30;i++){const a=i/30*6.283+R()*.18,r=rim(a),l=.10+R()*.14,x0=HC[0]+Math.cos(a)*r*1.12,y0=HC[1]+Math.sin(a)*r*.98;mk.push(cone([x0,y0,HC[2]+.06-R()*.05],[HC[0]+Math.cos(a)*(r-.03)*1.06,HC[1]+Math.sin(a)*(r-.03)*.92,HC[2]-.04-l],.024,.008,{op:1,k:.006}));}
 const mk2=[];for(let i=0;i<46;i++){const a=R()*6.283,z=-.25-R()*(d-.8),[x,y]=ax(z),r=rim(a);mk2.push(cone([x+Math.cos(a)*r*1.12,y+Math.sin(a)*r*.98,HC[2]+z],[x+Math.cos(a)*r*1.02,y+Math.sin(a)*r*.90,HC[2]+z-.20-R()*.12],.022,.007,{op:1,k:.006}));}
 const E=field([{k:.05,s:T}]);
 const g=skinOf(field([{k:.012,s:S},{k:.02,op:-1,s:T},{k:.006,op:-1,s:[...mk,...mk2]},{k:.02,s:Array.from({length:26},()=>{const z=-.3-R()*(d-.6),[x,y]=ax(z),e=R()<.5?-1:1,s=.05+R()*.09;return box([x+e*(.26+R()*.16),y-.36+R()*.08,HC[2]+z],[s,s*.7,s*.9],.01,{k:.01,rot:[R(),R()*3,R()]});})}],(x,y,z,q)=>Math.abs(q)>.05?0:.012*noise(x*5,y*5,z*5)+.006*noise(x*13,y*13,z*13)+.0022*noise(x*36,y*36,z*36)),{cell:o.cell||.0135,pad:.02,box:[[HC[0]-1.2,HC[1]-1.0,HC[2]-d],[HC[0]+1.2,HC[1]+1.1,HC[2]+.34]],ao:[.02,.05,.12],paint:(x,y,z,a,b,c,oc)=>{const n=noise(x*3,y*3,z*3),e=E.at(x,y,z),q=mix(lin("#9A8E76"),lin("#C2B596"),clamp(.35+n*.6-(e<.03?.15:0)));return q.map(v=>v*(.35+.65*clamp(oc*1.12))*(1+.10*noise(x*22,y*22,z*22)));}});
 const m=mesh(D,g,earth({c:"#FFFFFF",vc:1,local:1,s:[.40,1.7,24],a:[.34,.32,.10],b:[.005,.018,0],tint:"#7E6E52",tk:.35,sk:.15,far:25}));m.E=E;return m;}
// the cut as it was that evening: floor, banks, back wall, the hole; o.near etc. go to `site`
export function hollow(D,o={}){const st={hole:1,...o.st},G=site(D,{at:0,half:15,cell:.15,st,big:1.6,open:o.hole===0?null:(x,y,z)=>Math.abs(x-HC[0])<1.0&&z<WZ+.02&&z>WZ-4.8&&y<HC[1]+.95&&y>FL-.2||Math.abs(x-HC[0])<.8&&z<WZ-.35&&z>WZ-5,skip:(x,z,s)=>Math.abs(x)<2.9&&z>WZ-.6&&s>.22,...o.site});backWall(D,HOLE,{w:4.2,h:3.6,mouth:(x,y,s)=>Math.abs(x-HC[0])<1.0+s*.35&&y<HC[1]+.95+s*.2&&y>-1});if(o.hole!==0)hackedHole(D,o);return G;}
const ground=(D,at,o={})=>land(D,{at,y:(x,z)=>plainY(x,z)-(Math.abs(x)<(o.w||14.6)&&z<127.6&&z>98.4?.25:0)-(z<112?1:0),near:.3,far:600,...o});
// ---- 38. By evening it is open. A stone rolls away, a lamp comes, and it is not a doorway
S3.hole=async env=>{const D=new THREE.Scene();const su=day(D,"evening",{at:[0,1.2,115],box:5.5,map:2048,far:70,fd:.006,hemi:.50,i:4.6});const G=hollow(D,{deep:4.6,cell:.0125});wallAbove(D,{at:0,w:46,y1:34,y0:4});ground(D,[.4,116.4]);
 const RO=HIT["38 the stone rolls out"],TH=HIT["38 his thumb finds a mark"],W0=203.5287;
 // the stone that hid it: rolls on its corners down the floor of the cut to the right, rocks, lies. Path worked out by hand: angle and place go together
 const ang=track([[RO-.05,0],[RO+.12,.10],[RO+.55,1.35],[RO+.95,2.75],[RO+1.14,3.18],[RO+1.30,3.05],[RO+1.42,3.12],[213,3.12]]),rs=.36,qs=many(D,broken(410,34,{sq:4.2}),earth({c:"#FFFFFF",local:1,s:[.4,1.8,24],a:[.3,.3,.1],b:[.007,.022,0],flat:1,far:30}),[{p:[0,0,0],s:.80,c:[.56,.48,.36]}]),sm=new THREE.Matrix4(),sq=new THREE.Quaternion(),dir=[.80,0,.60],axs=V(dir[2],0,-dir[0]);
 const stone=t=>{const a=ang(t),l=a*rs*.92,x=HC[0]+.02+dir[0]*l,z=HC[2]+.36+dir[2]*l,y=Math.max(G.top(x,z),lerp(HC[1]-.10-rs,0,sst(.0,1.0,a)))+rs*(.92+.07*Math.abs(Math.sin(a*2)));qs.setMatrixAt(0,sm.compose(V(x,y,z),sq.setFromAxisAngle(axs,a),V(.98,.92,.86)));qs.instanceMatrix.needsUpdate=true;return[x,y,z];};
 // his two hands come in from the right: the left one with the lamp, the right one lies on the edge and feels it. He himself stays outside the light (law 1)
 const LP=tracks({p:[[207.0,[.85,-.62,.95]],[207.8,[.40,-.12,.42]],[208.25,[.26,.10,.28]],[208.75,[.10,.22,.18]],[209.25,[-.04,.10,.14]],[209.7,[.00,-.14,.12]],[210.4,[.06,-.12,.08]],[211.05,[.06,-.10,.0]],[212.3,[.02,-.10,-.75]],[213.6,[.0,-.10,-1.55]],[214.8,[.02,-.09,-2.15]],[216,[.02,-.09,-2.2]]]}),HR=tracks({p:[[205.2,[.62,-.85,.95]],[205.7,[.50,-.10,.40]],[206.0,[.455,.10,.115],"hit"],[207.4,[.455,.12,.110]],[208.3,[.44,.17,.095]],[TH-.02,[.41,.205,.075]],[209.6,[.41,.20,.075]],[210.0,[.42,.20,.12]],[210.5,[.60,-.05,.50]],[211.1,[.85,-.85,.95]]]});
 const L=oilLamp(D,0,0,0,{fh:.034}),pl=candleLight(D,0,{d:7,map:1024,soft:4});pl.shadow.normalBias=.012;
 const B=giant(D,solve(BZ,{pel:[1.0,1.0+FL,HC[2]+1.7],rot:[Math.PI+.35,.2,0],sp:[.1,0,0],hd:[0,0,0]}),{cell:.011,head:{cell:.004},hand:{cell:.0021}});
 const FEEL=blendPose(POSE.flat,POSE.rest,.35),pose=t=>{const l=LP.p(t),r=HR.p(t),b=[lerp(.98,.74,sst(205,206,t)),0,lerp(1.2,.78,sst(205,206,t))];const lw=[HC[0]+l[0]+.10,HC[1]+l[1]-.030,HC[2]+l[2]+.075],rw=[HC[0]+r[0]+.075,HC[1]+r[1]-.16,HC[2]+r[2]+.05];
  return{pel:[HC[0]+b[0],G.top(1,HC[2]+1.0)+.94,HC[2]+b[2]],rot:[Math.PI+.42,.30,0],sp:[.38,.10,0],hd:[.1,.05,0],aR:plant(G.top,HC[0]+1.0,HC[2]+1.0,[-.2,-1]).a,aL:plant(G.top,HC[0]+.66,HC[2]+.75,[-.3,-1]).a,tR:[-.2,-.1,-1],tL:[-.3,-.1,-1],kR:[.1,0,-1],kL:[-.3,0,-1],wL:lw,wR:rw,eL:[-.4,-1,.6],eR:[1,-.5,.5],dL:[-.80,.10,-.60],bL:[-.30,-.88,.36],dR:[-.42,.90,-.12],bR:[.40,.12,.90]};};
 const ev=[{t:RO,p:[HC[0],HC[1]-.3,HC[2]+.3],n:26,r:.35,v:[.4,.3,.5],life:2.6,size:[.08,.6],a:.16,w:[-.05,.10],over:.5},{t:RO+.95,p:[1.0,FL+.05,HC[2]+1.0],n:22,r:.25,v:[.2,.5,.2],life:2.4,size:[.05,.45],a:.18,w:[-.08,.08]}],fl=[],rr=rng(8);for(let i=0;i<22;i++)fl.push({t:RO+.05+rr()*.5,p:[HC[0]+(rr()-.5)*.7,HC[1]-.2-rr()*.25,HC[2]+.16+rr()*.12],v:[(rr()-.5)*.6,.1,.3+rr()*.6],s:.02+rr()*.06,floor:(x,z)=>G.top(x,z),max:1.6});
 const du=dust(D,ev,{c:"#F0CFA0",shade:"#8E7C66",from:[.9,.4]}),ch=flying(D,fl);
 return{scene:D,draw(s){const t=s.t;stone(t);du.go(t);ch.go(t);const p=pose(Math.min(t,211.2)),P=solve(BZ,p),l=LP.p(t),on=t>205.1&&t<211.35;for(const k of["coat","trou","boot","col","lin","cuf","head","hR","hL"])B[k].visible=on;
  if(on)B.pose(P,solve(BZ,pose(Math.max(205.1,t-.05))),{R:blendPose(FEEL,POSE.rest,.35*sst(209.6,210.2,t)),L:blendPose(POSE.offer,POSE.grip,.45)});
  const lit=sst(207.0,207.8,t),fl_=1+.05*Math.sin(9*t)+.03*Math.sin(23*t);L.position.set(HC[0]+l[0],HC[1]+l[1],HC[2]+l[2]);L.visible=t>206.9;L.rotation.y=-.6;pl.position.set(HC[0]+l[0]-.03,HC[1]+l[1]+.125,HC[2]+l[2]-.02);pl.intensity=.42*lit*fl_;
  su.intensity=lerp(4.6,1.7,sst(206.3,208,t));su.hemi.intensity=lerp(.50,.20,sst(206.3,208.2,t));
  const e=sst(204.9,208.2,t)*.35;const f=dolly([lerp(-.42,-.30,e),HC[1]+lerp(.10,.04,e),HC[2]+2.72-e*1.1],[lerp(-.42,-.30,e),HC[1]+lerp(.10,.04,e),HC[2]+2.72-e*1.1],[.10,HC[1]-.10+e*.2,HC[2]],[.10,HC[1]-.10+e*.2,HC[2]],34,{...s,u:0},0);lens(.05,700);return{focus:f-.05,ap:6,ex:lerp(1.0,1.22,sst(206.6,208.4,t)),ao:.9,aoR:.08,bloom:.35,th:1.3,vig:.6,grain:.035,sat:.80};}};};
