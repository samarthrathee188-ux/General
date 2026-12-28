// what stands before and after the shots of a proof: nothing
import {THREE} from "/kit.js";
export async function make(){return{scene:new THREE.Scene(),norecon:1,draw(){return{black:1,nocap:1};}};}
