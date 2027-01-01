// A thought that nobody says aloud, 966.74 to 968.24: the thin man of the fair on the giant's back, seen from behind (shot 3, second camera), long after the climb. The set is fair3.js; only the clock is another one.
import {make as fair} from "/film/fair3.js";
export async function make(env,b){const o=await fair(env,{...b,lines:[{...b.lines[0],cam:"behind"}]}),t0=b.t0;return{...o,draw(s){return o.draw({...s,t:14.28+(s.t-t0)*.38,cam:"behind"});}};}
