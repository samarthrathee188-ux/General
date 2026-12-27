// ROUGH, for blocking only: five men and a crowd (key shot 1). Nothing here is finished or part of the film. Run it like gap.js; cam=lit, dark, side.
import {THREE,PI,clamp,lerp,V,mat,mesh,group,loft,rng} from "/kit.js";
import {dolly} from "/film/cams.js";
import {person,hand,stand,sit,leg} from "/film/cast.js";
export function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.05;
 const bg=new THREE.Mesh(new THREE.PlaneGeometry(14,8),new THREE.MeshBasicMaterial({color:"#E3D3AE"}));bg.position.set(-3,3,0);bg.rotation.y=PI/2;D.add(bg);
 const G=person(D,"man",0,0,0,{coat:"#4A2C3A",trouser:"#D8CFBC",hat:0,beard:0});G.root.scale.setScalar(1.105);stand(G,0,{});
 const cap=group(G.head,0,.12,0),wh=mat("#F2EEE4",.9);mesh(cap,new THREE.CylinderGeometry(.13,.12,.09,30),mat("#7A2C2A",.9));for(const z of[-.06,0,.06]){const f=mesh(cap,new THREE.CapsuleGeometry(.022,.26,6,12),wh,-.02,.17,z);f.rotation.x=z*4;}
 const R=[];const rider=(z,y,ry,x)=>{const m=person(D,"man2",x||0,z,ry,{hat:0,coat:"#2E3A44",beard:0});m.root.position.y=y;m.root.scale.setScalar(.92);sit(m,0,{seat:.47,arms:0,lean:-.05});return m;};
 // hips land on his shoulders
 for(const s of[-1,1]){const m=rider(s*.40,1.60-.53*.92,s*-.35,-.05);leg(m,m.left,.30,.02,-.10);leg(m,m.right,.28,.02,.10);m.root.rotation.x=s*-.12;hand(m,s<0?m.right:m.left,.10,1.25,s<0?.30:-.30);R.push(m);}
 for(const l of[G.left,G.right])hand(G,l,.30,1.05,l.s*.34,.6);
 const c=person(D,"sailor",.36,-.72,0,{hat:0,cap:0,coat:"#5A4632",beard:0});c.root.scale.setScalar(.9);c.root.position.set(.36,1.02,.80);c.root.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(V(0,1,0),V(0,0,-1),V(-1,0,0)));c.spine.rotation.z=-.5;c.left.hip.rotation.z=.9;c.right.hip.rotation.z=.8;c.left.knee.rotation.z=-1.2;c.right.knee.rotation.z=-1.1;
 const t=person(D,"man",-.22,0,0,{hat:0,coat:"#1E1B19",beard:0});t.root.scale.set(.80,1.06,.80);t.root.position.set(-.24,1.36,0);sit(t,0,{seat:.47,arms:0,lean:.1});leg(t,t.left,.25,.05,-.42);leg(t,t.right,.25,.05,.42);for(const l of[t.left,t.right])hand(t,l,.34,.95,l.s*.12,.8);
 const r=rng(3),bk=mat("#0C0A09",1);for(let i=0;i<26;i++){const z=-2.4+4.8*(i+.5)/26+(r()-.5)*.1,k=1-Math.abs(z)/2.4,x=.9+r()*.8,g=group(D,x,.18+.95*k-(Math.abs(z)<.75?.35:0)+r()*.06,z);mesh(g,new THREE.SphereGeometry(.115,20,16),bk);const w=r();if(w<.5){const h=mesh(g,new THREE.CylinderGeometry(.10,.115,.17,20),bk,0,.13,0);mesh(g,new THREE.CylinderGeometry(.18,.18,.012,24),bk,0,.06,0);}else mesh(g,new THREE.SphereGeometry(.15,18,14),bk,-.02,.03,0);mesh(g,new THREE.CapsuleGeometry(.20,.5,6,14),bk,0,-.45,0);}
 const key=new THREE.DirectionalLight("#FFE6B8",1);key.position.set(3,4,2);D.add(key);const hem=new THREE.HemisphereLight("#FFE9C4","#5A4630",1);D.add(hem);
 return{scene:D,draw(s){const dark=s.cam==="dark";key.intensity=dark?0:1.6;hem.intensity=dark?.05:.9;D.environmentIntensity=dark?0:.2;bg.material.color.set("#E3D3AE").multiplyScalar(dark?1.7:.8);if(s.cam==="side"){const f=dolly([3.2,1.5,3.4],[3.2,1.5,3.4],[0,1.7,0],[0,1.7,0],38,s,.002);return{focus:f,ap:1,ex:1.1};}const f=dolly([6.2,.75,0],[6.2,.75,0],[0,1.42,0],[0,1.42,0],32,s,.001);return{focus:f,ap:1,ex:dark?.95:1.1,bloom:.3};}};}
