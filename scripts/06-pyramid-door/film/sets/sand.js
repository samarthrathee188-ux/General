// Abu Simbel, the summer before. 116 the slope; 117 the hole; 118 the crew; 119 the shouting; 120 he goes in; 121 in the dark; 123 the hole at dawn.
import {make as wide} from "/film/sand_wide.js";import {make as hole} from "/film/sand_hole.js";import {make as men} from "/film/sand_men.js";
export async function make(env,b){const t0=performance.now(),S=b.shot,r=await(S==="116"?wide(env,b):S==="118a"||S==="119"||S==="121"?men(env,b):hole(env,b));console.warn(S,"built",(performance.now()-t0).toFixed(0),"ms");return r;}
