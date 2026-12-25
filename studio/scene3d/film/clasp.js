// Two forearms and a handshake, built on their own so the grip is exact.
import {THREE,PI,clamp,lerp,V,mat,mesh,group,loft} from "/kit.js";
import {hand60,grip} from "/film/hands.js";
export function sleeve(p,m,cuff,r=.047){const g=group(p);mesh(g,loft([[.0,0,0],[.002,r,r*.92],[.03,r*1.06,r*.98],[.16,r*1.16,r*1.10],[.34,r*1.30,r*1.24],[.36,0,0]],30),m);if(cuff)mesh(g,loft([[-.014,r*.86,r*.80],[.006,r*.88,r*.82]],30),cuff);return g;}
export function shake(D,o={}){const root=group(D),A=[];for(const s of[-1,1]){const arm=group(root),w=group(arm),l={},sk=(s<0?o.matA:o.matB)||mat(s<0?(o.skinA||"#DDBE9E"):(o.skinB||"#E2BD9A"),.55),h=group(w);hand60(h,1,sk,l,{k:1.12});const sl=sleeve(w,mat(s<0?(o.coatA||"#2F3B4C"):(o.coatB||"#8F8158"),.95,0,{userData:{kind:"cloth"}}),s<0?null:mat("#E6E0D2",.9));sl.position.y=.022;A.push({s,arm,w,l,sl});}
 return{root,A,set(k,t){for(const a of A){const s=a.s; // both are right hands: palms face each other, thumbs up
   a.arm.position.set(s*lerp(.42,.0,k),lerp(-.16,0,k),0);a.arm.rotation.set(0,s<0?0:PI,0);a.w.position.set(-.075,-.012,.0135);a.w.rotation.set(0,0,0);a.w.rotation.order="YXZ";a.w.rotation.set(-PI/2+0,-PI/2,0);a.w.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(V(0,0,1),V(-1,0,0),V(0,-1,0)));grip(a.l,lerp(.12,.50,clamp(k*1.6-.6)),{th:lerp(.05,.38,clamp(k*1.6-.6)),fan:.04});}}};}
