import {THREE,V,mat,mesh,group} from "/kit.js";import {dolly} from "/film/cams.js";import {headOf,skullcap} from "/film/folk1818.js";import {shortBeard} from "/film/face1818.js";
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.12;D.background=new THREE.Color("#1A1714");
 const A=[["argian",{pitch:-.18,yaw:.12,lid:.62},{stubble:.5},.0],["argian",{lid:.66},{stubble:.5},.75],["belzoni",{lid:.5},{},.0],["athanasi",{},{},-.3]];
 A.forEach(([n,e,o,ry],i)=>{const h=headOf(D,n,e,{...o,cell:.0015});h.position.x=(i-1.5)*.21;h.rotation.y=-Math.PI/2+ry;if(n==="argian"){mesh(h,shortBeard(h.H,h.g),h.hm);skullcap(h,h.H,{});}});
 const k=new THREE.SpotLight("#FFD9B0",3.2,4,.9,.8,1.4);k.position.set(-.8,.35,1.0);k.castShadow=true;k.shadow.mapSize.set(2048,2048);k.shadow.bias=-.0003;k.shadow.normalBias=.0025;D.add(k,k.target);const f=new THREE.PointLight("#8FA8C0",.5,3,1.4);f.position.set(.8,.2,.8);D.add(f);
 return{scene:D,norecon:1,draw(s){dolly([0,0,1.35],[0,0,1.35],[0,0,0],[0,0,0],21,{...s,u:0},0);return{focus:1.35,ap:0,ex:1.15,nocap:1,vig:.2,ao:.5,aoR:.02,grain:.02};}};}
