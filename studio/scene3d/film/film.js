// Plays timing.json: beat -> set, line -> shot, then type on top. Every frame is a pure function of t.
import {THREE,PI,clamp,lerp,ease,environment} from "/kit.js";
import {stage} from "/film/stage.js";
import {cam} from "/film/cams.js";
import {overlay} from "/film/type.js";
import {dress} from "/film/surface.js";
const c=document.getElementById("c"),x=c.getContext("2d"),q=new URLSearchParams(location.search),W=+(q.get("w")||1920),HH=W*9/16,RW=+(q.get("rw")||1600),RH=RW*9/16;c.width=W;c.height=HH;
const J=await(await fetch("/data/timing.json")).json();
const MOD={thumb:"thumb",tnt:"blast",facetest:"facetest",handtest:"handtest",deck:"sea",yard:"yard",cradle:"yard",dent:"modern",cameron:"modern",jamieson:"modern",cukes:"modern",house60:"rooms60",hotel60:"rooms60",tank:"props",scale:"props",sputnik:"props",chart:"props",quote:"props",gaugewrong:"props",endcard:"props",radio:"sea",voice:"sea",ball:"ball",floor:"floor",specimen:"floor",tunnel:"floor",desert:"field",bore:"bore",office:"rooms",parlour:"rooms",billiard:"rooms",hotel:"rooms",cafe:"rooms",house:"rooms",board:"rooms",vault:"rooms",jeweller:"rooms",court:"rooms",family:"rooms",hold:"rooms",paper:"desk",photo:"desk",portrait:"desk",wire:"desk",map:"desk",price:"desk",press:"desk",campfire:"places",camp:"places",blindfold:"places",walkaway:"places",street:"places",train:"places",duo:"things",stat:"things",warn:"things",tally:"things",chain:"things",money:"things",settle:"things",ratio:"things",mix:"things",word:"things",drill:"things",crash:"things",montage:"things",title:"things",end:"things"};
const seen={};J.beats.forEach((b,i)=>{b.i=i;let run=null;const cnt={};b.lines.forEach((l,k)=>{l.k=k;const key=l.cam||l.cut||"x";if(run&&run.key===key&&!l.cut){run.t1=l.t1;run.lines.push(l);}else{run={key,t0:l.t0,t1:l.t1,n:cnt[key]||0,lines:[l]};cnt[key]=(cnt[key]||0)+1;const g=[b.set,b.city,b.cast,b.room,key,b.a,b.n].join();run.rep=seen[g]||0;seen[g]=run.rep+1;}l.run=run;});});
const S=stage(RW,RH),env=environment(S.r);const live=new Map();
const dispose=o=>o.scene.traverse(m=>{m.geometry?.dispose();for(const k of[].concat(m.material||[])){for(const v of Object.values(k))if(v?.isTexture&&v!==env&&!v.userData?.keep)v.dispose();k.dispose();}m.shadow?.map?.dispose();m.dispose?.();});
async function get(b){if(live.has(b.i))return live.get(b.i);const m=await import(`/film/${MOD[b.set]||b.set}.js`);const o=await m.make(env,b,J);if(q.get("plain")!=="1")dress(o.scene);live.set(b.i,o);while(live.size>3){const[k,v]=live.entries().next().value;if(k===b.i)break;dispose(v);live.delete(k);}return o;}
window.DUR=J.dur;window.BEATS=J.beats.map(b=>[b.t0,b.t1,b.set,b.chapter]);
const frame=async(t,only)=>{let b=J.beats.find(b=>t>=b.t0&&t<b.t1)||J.beats.at(-1),l=b.lines.find(l=>t<l.t1)||b.lines.at(-1),o=await get(b);
 const r=l.run,at=t=>({t,bt:t-b.t0,beat:b,line:l,k:l.k,cam:l.cam||l.cut||"x",run:r,n:r.n,rep:r.rep,u:clamp((t-r.t0)/(r.t1-r.t0)),rt:t-r.t0,rd:r.t1-r.t0,lt:t-l.a,lu:clamp((t-l.a)/Math.max(.1,l.b-l.a)),J}),s=at(t);
 // the look words of a beat or a line, "@ street ao=.8 shutter=.5", win over what the set asks for
 const look={};for(const k of["ao","aoR","shutter","subs","bloom","ap","ex","sat","vig","grain"]){const v=l[k]??b[k]??q.get(k);if(v!=null&&v!=="")look[k]=+v;}
 cam.near=.05;cam.far=900;let g=o.draw(s)||{};if(only)return{o,s,g};
 const sh=look.shutter??g.shutter??0;if(sh>0){const n=look.subs??g.subs??8;for(let i=0;i<n;i++){o.draw(at(Math.min(r.t1-1e-4,Math.max(r.t0,t+((i+.5)/n-.5)*sh/24))));S.sub(o.scene,o.cam||cam,1/n,i===0);}g={...o.draw(s),acc:true};}g={...g,...look};
 const PU={chain:.08,settle:.09,map:.05}[b.set];if(PU&&g.focus){const d=g.focus*PU*(t-b.t0)/(b.t1-b.t0);cam.translateZ(-d);cam.updateMatrixWorld(true);g.focus-=d;}  // nothing in this film stands still
 const nb=J.beats[b.i+1],first=b.i===0||J.beats[b.i-1].chapter!==b.chapter,last=!nb||nb.chapter!==b.chapter;let f=1;if(first&&b.in!=="0")f=ease(b.t0-.02,b.t0+(b.i?.45:.9),t);if(last&&nb?.in!=="0")f*=1-ease(b.t1-.32,b.t1-.02,t);
 if(g.black)x.fillStyle="#000",x.fillRect(0,0,W,HH);else{S.draw(o.scene,o.cam||cam,{...g,t,fade:f*(g.fade??1)});x.imageSmoothingQuality="high";x.drawImage(S.canvas,0,0,W,HH);}
 x.save();x.scale(W/1920,W/1920);x.globalAlpha=1;o.over?.(x,s,g);overlay(x,s,g,o);x.restore();return true;};
window.seekTo=t=>frame(t);
// A snap is one frame of movement with stillness on both sides. Follows every part and the camera on screen, without drawing.
window.probe=async(a,z,fps)=>{const out=[],P=new THREE.Vector3();let run=null,H=new Map(),V=new Map();
 for(let f=Math.round(a*fps);f<Math.round(z*fps);f++){const t=f/fps,{o,s}=await frame(t,true),C=o.cam||cam;o.scene.updateMatrixWorld(true);C.updateMatrixWorld(true);if(s.run!==run){run=s.run;H=new Map();V=new Map();}
  let n=0;const say=(k,m,d)=>{let q=m;const N=[];while(q&&q!==o.scene){if(q.name)N.push(q.name);q=q.parent;}out.push([k,+t.toFixed(3),+d.toFixed(3),s.beat.i,s.beat.set,s.cam,N.join("<")||m.type]);};
  o.scene.traverse(m=>{if(m.isLight||m.isInstancedMesh||m.isPoints||n++>1500)return;let vis=true;for(let q=m;q;q=q.parent)vis&&=q.visible;const p=V.get(m);V.set(m,vis);
   const e=[];let inn=false;for(const v of[[0,0,0],[.12,.08,.05]]){P.set(...v).applyMatrix4(m.matrixWorld).project(C);inn||=P.z<1&&Math.abs(P.x)<1&&Math.abs(P.y)<1;e.push(P.x,P.y*9/16);}
   if(m.isMesh&&p!==undefined&&p!==vis){m.geometry.boundingSphere||m.geometry.computeBoundingSphere();const b=m.geometry.boundingSphere,q=P.copy(b.center).applyMatrix4(m.matrixWorld).applyMatrix4(C.matrixWorldInverse),r=b.radius*m.matrixWorld.getMaxScaleOnAxis(),h=Math.tan(C.fov*Math.PI/360)*Math.max(.05,-q.z);inn=q.z<r&&Math.abs(q.x)<h*16/9+r&&Math.abs(q.y)<h+r;}
   if(p!==undefined&&p!==vis&&inn&&m.isMesh)say(vis?"appears":"vanishes",m,0);if(!vis){H.delete(m);return;}
   const h=H.get(m)||{e:null,d:[]};if(h.e){const d=Math.max(Math.hypot(e[0]-h.e[0],e[1]-h.e[1]),Math.hypot(e[2]-h.e[2],e[3]-h.e[3]));h.d.push(d);if(h.d.length>3)h.d.shift();if(h.d.length===3&&h.in&&h.d[1]>.012&&h.d[0]<.3*h.d[1]&&h.d[2]<.3*h.d[1])say("snap",m,h.d[1]);}h.e=e;h.in=inn;H.set(m,h);});}
 return out;};
await document.fonts.ready;await Promise.all(["900 80px 'Inter Display'","600 40px Inter","700 40px Inter","400 40px Inter"].map(f=>document.fonts.load(f)));window.READY=true;
