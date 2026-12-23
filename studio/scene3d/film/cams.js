import {THREE,V,lerp,ease,noise} from "/kit.js";
export const cam=new THREE.PerspectiveCamera(35,16/9,.05,900);
const a=V(),b=V();
// every shot is a move: from -> to over u, with a breath of handheld
export function dolly(p0,p1,l0,l1,fov=35,s={},shake=.006){const u=s.u??0,e=.5*u+.5*(u*u*(3-2*u)),t=s.t||0;a.set(...p0).lerp(b.set(...p1),e);const P=a.clone();a.set(...l0).lerp(b.set(...l1),e);const L=a.clone(),d=P.distanceTo(L);
 P.x+=noise(t*.35,3)*shake*d;P.y+=noise(t*.31,7)*shake*d;L.x+=noise(t*.4,11)*shake*d*.8;L.y+=noise(t*.37,13)*shake*d*.8;cam.position.copy(P);cam.up.set(0,1,0);cam.fov=Array.isArray(fov)?lerp(fov[0],fov[1],e):fov;cam.lookAt(L);cam.updateProjectionMatrix();cam.updateMatrixWorld();return P.distanceTo(L);}
export const arr=v=>[v.x,v.y,v.z];
export const wp=o=>{const v=V();o.updateWorldMatrix(true,false);o.getWorldPosition(v);return v;};
