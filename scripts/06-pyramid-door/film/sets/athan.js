// Giovanni d'Athanasi with his shirt off: 1.60 m, a red felt cap, black hair in the neck. One man, the same in 129, 135, 138 and wherever we see his bare back
import {clamp,lerp,THREE,V} from "/kit.js";
import {cone} from "/film/clay.js";
import {feltCap,hairCap} from "/film/folk1818.js";
import {liveHead} from "/film/live.js";
import {solve,skin,on} from "/film/rig.js";
import {wear} from "/film/people.js";
import {WM,workman,skinPaint} from "/film/crew.js";
export const AT=WM(1.60,{sw:.152,n2h:[0,.160,.028]});
export function athanasi(D,P0,o={}){const SK="#B07A56",X=workman(D,P0,{bare:1,front:1,skin:SK,c:"#8A7B62",cell:.0085,head:0,rough:.46,dustK:.16,...o}),hd=liveHead(D,"athanasi",{lid:.62},{talk:0,cell:o.hcell||.0030,scale:.97,hairline:{},stubble:.30,tache:{L:.012,n:500},...o.headO});hairCap(hd,{L:.020,front:.14,top:.066,n:6000});feltCap(hd,{c:"#7A2E28"});
 const nk=skin(D,P0,P=>[{k:.02,s:[on(["che","nk"],cone(P.at("che",[0,.15,-.01]),P.at("nk",[0,.02,.0]),.060,.051,{k:.04})),on("nk",cone(P.at("nk",[0,.0,.0]),P.at("nk",[0,.095,.020]),.051,.048,{k:.03}))]}],{paint:skinPaint(SK),cell:.0055,pad:.01,hit:o.hit}),p0=X.pose,s0=X.show;
 X.hd=hd;X.pose=(P,Pl,h={},face={})=>{p0(P,Pl,h);nk.pose(P);wear(hd,P);const q=P.p.hd||[0,0,0];hd.set({...face,neck:[q[0]*.55,-q[1]*.5,q[2]*.5]});return X;};X.show=v=>{s0(v);hd.visible=v;nk.visible=v;};X.nk=nk;
 // the scrape that the stone leaves on his back: .09 m long beside the spine. k 0 to 1
 const B=X.back;if(B){const g=B.geometry,p=g.attributes.position.array,c=g.attributes.color.array,inv=P0.Q.che.clone().invert(),L=[];for(let i=0;i<p.length;i+=3){const v=V(p[i]-P0.J.che[0],p[i+1]-P0.J.che[1],p[i+2]-P0.J.che[2]).applyQuaternion(inv);if(v.z>-.05)continue;const d=Math.abs(v.x+.052+.10*(v.y-.05)),e=Math.abs(v.y-.05);if(d<.026&&e<.05){const s=.5+.5*Math.sin(v.x*900+Math.sin(v.y*60)*2);L.push([i,clamp((.026-d)/.012)*clamp((.05-e)/.012)*(.45+.55*s)]);}}const c0=L.map(([i])=>[c[i],c[i+1],c[i+2]]);let last=0;
  X.graze=k=>{if(k===last)return;last=k;L.forEach(([i,w],n)=>{const a=w*k,q=c0[n];c[i]=lerp(q[0],.36,a);c[i+1]=lerp(q[1],.035,a);c[i+2]=lerp(q[2],.022,a);});g.attributes.color.needsUpdate=true;};}
 return X;}
