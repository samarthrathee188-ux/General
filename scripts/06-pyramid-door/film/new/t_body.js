// what a person costs: every part, found again, timed. Prints to the console
import {THREE,V,clamp,lerp,noise,rng,mat,mesh,group} from "/kit.js";import {dolly} from "/film/cams.js";
import {ell,cone,box,half,tube,skinOf} from "/film/clay.js";import {cloth,hand,headOf,headFrame,handFrame,skinPart,POSE,blendPose} from "/film/folk1818.js";
import {FACE,headField,facePaint,lids,brows,beard,turban} from "/film/face1818.js";import {handField,handPaint} from "/film/palm.js";import {flesh} from "/film/clay.js";
const J={pel:[0,.98,0],che:[0,1.36,0],nk:[0,1.56,0],sR:[0,1.50,.21],sL:[0,1.50,-.21],eR:[.05,1.20,.28],eL:[.05,1.20,-.28],wR:[.25,1.05,.20],wL:[.25,1.05,-.20]};
const robe=k=>[{k:.03,s:[cone(J.pel,J.che,.19,.18,{k:.05}),cone(J.che,J.nk,.17,.08,{k:.05}),cone(J.sR,J.sL,.085,.085,{k:.05}),cone(J.sR,[.05,1.20+k*.01,.28],.08,.065,{k:.03}),cone([.05,1.20+k*.01,.28],J.wR,.066,.052,{k:.02}),cone(J.sL,J.eL,.08,.065,{k:.03}),cone(J.eL,J.wL,.066,.052,{k:.02}),cone([0,1.0,0],[0,.20,0],.20,.26,{k:.06})]}];
const F=[{a:J.che,b:J.pel,R:.3,n:18,amp:.012},{a:J.sR,b:J.eR,R:.13,n:30,amp:.009},{a:J.sL,b:J.eL,R:.13,n:30,amp:.009},{a:[0,1,0],b:[0,.2,0],R:.35,n:14,amp:.02}];
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.3;D.background=new THREE.Color("#4A4640");const T=(n,f)=>{const v=[];for(let i=0;i<5;i++){const t=performance.now();const g=group(D);f(g,i);v.push(performance.now()-t);if(i<4)D.remove(g);}console.warn("COST",n,"first",v[0].toFixed(0),"then",(v.slice(2).reduce((a,b)=>a+b)/3).toFixed(0),"ms");};
 for(const[n,h,b,f]of[["near",.0016,.0055,.0018],["medium",.0024,.009,.0028],["full",.004,.014,.005]]){
  T(n+" hand "+h,(g,i)=>{const H=handField(blendPose(POSE.flat,POSE.fist,i*.2),1);skinOf(H.F,{cell:h,paint:handPaint(H),ao:[.003,.008,.018]});});
  T(n+" face "+f,(g,i)=>{const H=headField(FACE.belzoni,{jaw:i*.1});skinOf(H.F,{cell:f,paint:facePaint(H),ao:[.004,.010,.024],pad:.012});});
  T(n+" robe "+b,(g,i)=>cloth(g,robe(i),{c:"#555",cell:b,folds:F}));}
 T("lids only",(g,i)=>{const H=headField(FACE.belzoni,{lid:i*.2});lids(g,H,facePaint(H),flesh({vc:true,kind:null}));});
 T("beard 7000 hairs",(()=>{const H=headField(FACE.belzoni,{}),q=skinOf(H.F,{cell:.0028,paint:facePaint(H),pad:.012});return(g,i)=>beard(H,q,{});})());
 T("turban .0026",(g,i)=>turban(g,{}));
 const P=[];for(let i=0;i<5;i++){const G=group(D,0,0,(i-2)*.85);const c=cloth(G,robe(0),{c:["#3A4A5C","#6E5A44","#5A3A3A","#4A5A44","#B4A88F"][i],cell:.009,folds:F});const H=headOf(G,["belzoni","argian","athanasi","finati","salt"][i],{},{cell:.0028,beard:i===0?{}:null,turban:i%3===0?{}:null});headFrame(H,[.02,1.72,0],[1,0,0]);for(const[s,w]of[[1,J.wR],[-1,J.wL]])handFrame(hand(G,POSE.rest,s,{cell:.0024}),w,[.8,-.5,0],[.5,.8,s*.2]);P.push(G);}
 const k=new THREE.SpotLight("#FFE0B8",60,12,.7,.8,1.6);k.position.set(4,4,3);k.castShadow=true;k.shadow.mapSize.set(2048,2048);k.shadow.normalBias=.01;D.add(k,k.target);
 return{scene:D,draw(s){const n=s.t<140?1:s.t<145?2:5;P.forEach((g,i)=>g.visible=n===5||(n===1?i===2:i===1||i===2));dolly([5.2,1.45,0],[5.2,1.45,0],[0,1.1,0],[0,1.1,0],34,s,.001);return{focus:5,ap:2,ex:1,ao:.8,aoR:.15};}};}
