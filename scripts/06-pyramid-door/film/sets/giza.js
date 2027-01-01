// Set `giza`: everything out of doors at Giza. A camera name is a shot; each lives in one of the giza_*.js files and builds only what its frame needs.
import {THREE} from "/kit.js";
import {cam} from "/film/cams.js";
import {S1} from "/film/giza_s1.js";
import {S2} from "/film/giza_s2.js";
import {S3} from "/film/giza_s3.js";
import {S4} from "/film/giza_s4.js";
import {S5} from "/film/giza_s5.js";
import {S6} from "/film/giza_s6.js";
import {S7} from "/film/giza_s7.js";
import {ST} from "/film/giza_test.js";
const ALL={...S1,...S2,...S3,...S4,...S5,...S6,...S7,...ST};
const kept=new Map();                 // shots that share one place keep it: 37a, b and c are one place
// --look "eye=x,y,z,tx,ty,tz,fov": look at a shot from somewhere else, to see whether a foot stands on the ground
const eye=new URLSearchParams(location.search).get("eye")?.split(",").map(Number);
export async function make(env,b,J){const c=b.lines[0].cam,f=ALL[c];if(!f)throw new Error("giza has no camera "+c);const key=f.place||c;let o=kept.get(key);if(!o){const t0=performance.now();o=await f(env,b,J);if(eye){const d=o.draw;o.draw=s=>{const g=d(s);cam.position.set(eye[0],eye[1],eye[2]);cam.fov=eye[6]||40;cam.near=.05;cam.far=2000;cam.lookAt(eye[3],eye[4],eye[5]);cam.updateProjectionMatrix();cam.updateMatrixWorld();return{...g,ap:0};};}kept.set(key,o);while(kept.size>2)kept.delete(kept.keys().next().value);console.warn("giza",c,"built in",(performance.now()-t0).toFixed(0),"ms");}return o;}
