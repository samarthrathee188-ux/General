// Set `giza`: everything out of doors at Giza. A camera name is a shot; each lives in one of the giza_*.js files and builds only what its frame needs.
import {THREE} from "/kit.js";
import {S1} from "/film/giza_s1.js";
const ALL={...S1};
const kept=new Map();                 // shots that share one place keep it: 37a, b and c are one place
export async function make(env,b,J){const c=b.lines[0].cam,f=ALL[c];if(!f)throw new Error("giza has no camera "+c);const key=f.place||c;let o=kept.get(key);if(!o){const t0=performance.now();o=await f(env,b,J);kept.set(key,o);while(kept.size>2)kept.delete(kept.keys().next().value);console.warn("giza",c,"built in",(performance.now()-t0).toFixed(0),"ms");}return o;}
