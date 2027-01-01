// Men who walk bent double, because the roof is 1.22 m high. walk(T,Z,o): T the seconds at which a foot comes down (the sound has them), Z where; returns pose(t) for solve(). A foot that stands stays where it stands.
import {THREE,V,clamp,lerp} from "/kit.js";
import {track} from "/film/rig.js";
import {WM} from "/film/crew.js";
const io=u=>{u=clamp(u);return u*u*(3-2*u);},PI=Math.PI;
// the long thin one: two metres, narrow, long shins and forearms (the numbers of AR in people.js), as a workman() so that he has legs and soles
export const LONG=WM(2.0,{sw:.178,hw:.088,ua:.345,fa:.318,th:.50,sn:.49});
// o: dir -1 goes away (-z) +1 comes; x the line he walks on; y height of the hips; lean how far he is folded (radians); sw how long a foot is in the air; first 0 right foot first, 1 left; foot: height of the ankle when the sole is flat; w half the width of his track
export function walk(T,Z,o={}){const dir=o.dir||-1,B=o.B||LONG,k=B.k,X=o.x||0,h0=o.y??.72,lean=o.lean??1.22,SW=o.sw||.40,fy=o.foot??.086,w=o.w??.085,yaw=dir<0?PI:0,sg=dir<0?1:-1,st=Math.abs(Z[1]-Z[0]);
 const F={R:[],L:[]};T.forEach((t,i)=>F[(i+(o.first||0))%2?"L":"R"].push([t,Z[i]]));const a0=F[(o.first||0)%2?"L":"R"],b0=F[(o.first||0)%2?"R":"L"];a0.unshift([T[0]-2*(T[1]-T[0]),Z[0]-dir*2*st]);b0.unshift([T[0]-(T[1]-T[0]),Z[0]-dir*st]);
 const pz=track([[T[0]-(T[1]-T[0]),Z[0]-dir*st*1.5],...T.map((t,i)=>[t,(Z[i]+(i?Z[i-1]:Z[0]-dir*st))/2])]);
 const foot=(S,t)=>{const L=F[S];let i=0;while(i<L.length-1&&t>=L[i+1][0])i++;const[ta,za]=L[i],n=L[i+1];let z=za,y=fy,p=0;const u0=(t-ta)/.10;if(u0<1&&u0>=0)p=.34*(1-io(u0));if(n){const tb=n[0]-SW,hr=(t-(tb-.13))/.13;if(t>=tb){const u=(t-tb)/SW;z=lerp(za,n[1],u*u*(3-2*u)*.7+u*.3);y=fy+.075*k*Math.sin(PI*Math.pow(u,.8))+.055*(1-u);p=lerp(-.85,.34,io(u));}else if(hr>0){const e=io(hr);p=-.85*e;y=fy+.055*e;z=za+dir*.022*e;}}return{z,y,p};};
 return t=>{const z=pz(t),r=foot("R",t),l=foot("L",t),sR=r.y-l.y,sway=.018*clamp(-sR*14,-1,1)*sg,x=(typeof X==="function"?X(t):X),yy=(typeof h0==="function"?h0(t):h0),le=typeof lean==="function"?lean(t):lean;const tp=(f,e)=>[e*.10,Math.sin(f.p)-.02,dir*Math.cos(f.p)];
  return{pel:[x+sway,yy+.012*Math.cos((r.z-l.z)/st*PI),z],rot:[yaw+.09*clamp((r.z-l.z)/st,-1,1)*sg*-dir,le,-sway*1.2],sp:[.10,-.10*clamp((r.z-l.z)/st,-1,1)*sg*-dir,0],hd:[0,-.55,0],shR:[0,.03],shL:[0,.03],
   aR:[x+sg*w,r.y,r.z],aL:[x-sg*w,l.y,l.z],kR:[sg*.28,.15,dir],kL:[-sg*.28,.15,dir],tR:tp(r,sg),tL:tp(l,-sg),
   wR:[x+sg*.20,.42,z+dir*.62],wL:[x-sg*.20,.42,z+dir*.62],eR:[sg*.8,-.5,-dir*.6],eL:[-sg*.8,-.5,-dir*.6],dR:[0,-.3,dir],bR:[sg*.4,1,0],dL:[0,-.3,dir],bL:[-sg*.4,1,0]};};}
