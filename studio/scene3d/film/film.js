// Plays timing.json: beat -> set, line -> shot, then type on top. Every frame is a pure function of t.
import {THREE,PI,clamp,lerp,ease,environment} from "/kit.js";
import {stage} from "/film/stage.js";
import {cam} from "/film/cams.js";
import {overlay} from "/film/type.js";
const c=document.getElementById("c"),x=c.getContext("2d"),q=new URLSearchParams(location.search),W=+(q.get("w")||1920),HH=W*9/16,RW=+(q.get("rw")||1600),RH=RW*9/16;c.width=W;c.height=HH;
const J=await(await fetch("/data/timing.json")).json();
const MOD={thumb:"thumb",desert:"field",bore:"bore",office:"rooms",parlour:"rooms",billiard:"rooms",hotel:"rooms",cafe:"rooms",house:"rooms",board:"rooms",vault:"rooms",jeweller:"rooms",court:"rooms",family:"rooms",hold:"rooms",paper:"desk",photo:"desk",portrait:"desk",wire:"desk",map:"desk",quote:"desk",price:"desk",press:"desk",campfire:"places",camp:"places",blindfold:"places",walkaway:"places",street:"places",train:"places",duo:"things",stat:"things",warn:"things",tally:"things",chain:"things",money:"things",settle:"things",ratio:"things",mix:"things",word:"things",drill:"things",crash:"things",montage:"things",title:"things",end:"things"};
const seen={};J.beats.forEach((b,i)=>{b.i=i;let run=null;const cnt={};b.lines.forEach((l,k)=>{l.k=k;const key=l.cam||l.cut||"x";if(run&&run.key===key&&!l.cut){run.t1=l.t1;run.lines.push(l);}else{run={key,t0:l.t0,t1:l.t1,n:cnt[key]||0,lines:[l]};cnt[key]=(cnt[key]||0)+1;const g=[b.set,b.city,b.cast,b.room,key,b.a,b.n].join();run.rep=seen[g]||0;seen[g]=run.rep+1;}l.run=run;});});
const S=stage(RW,RH),env=environment(S.r);const live=new Map();
const dispose=o=>o.scene.traverse(m=>{m.geometry?.dispose();for(const k of[].concat(m.material||[])){for(const v of Object.values(k))if(v?.isTexture&&v!==env)v.dispose();k.dispose();}m.shadow?.map?.dispose();m.dispose?.();});
async function get(b){if(live.has(b.i))return live.get(b.i);const m=await import(`/film/${MOD[b.set]}.js`);const o=await m.make(env,b,J);live.set(b.i,o);while(live.size>3){const[k,v]=live.entries().next().value;if(k===b.i)break;dispose(v);live.delete(k);}return o;}
window.DUR=J.dur;window.BEATS=J.beats.map(b=>[b.t0,b.t1,b.set,b.chapter]);
window.seekTo=async t=>{let b=J.beats.find(b=>t>=b.t0&&t<b.t1)||J.beats.at(-1),l=b.lines.find(l=>t<l.t1)||b.lines.at(-1),o=await get(b);
 const r=l.run,s={t,bt:t-b.t0,beat:b,line:l,k:l.k,cam:l.cam||l.cut||"x",run:r,n:r.n,rep:r.rep,u:clamp((t-r.t0)/(r.t1-r.t0)),rt:t-r.t0,rd:r.t1-r.t0,lt:t-l.a,lu:clamp((t-l.a)/Math.max(.1,l.b-l.a)),J};
 cam.near=.05;cam.far=900;const g=o.draw(s)||{};
 const PU={chain:.08,settle:.09,map:.05}[b.set];if(PU&&g.focus){const d=g.focus*PU*(t-b.t0)/(b.t1-b.t0);cam.translateZ(-d);cam.updateMatrixWorld(true);g.focus-=d;}  // nothing in this film stands still
 const nb=J.beats[b.i+1],first=b.i===0||J.beats[b.i-1].chapter!==b.chapter,last=!nb||nb.chapter!==b.chapter;let f=1;if(first)f=ease(b.t0-.02,b.t0+(b.i?.45:.9),t);if(last)f*=1-ease(b.t1-.32,b.t1-.02,t);
 if(g.black)x.fillStyle="#000",x.fillRect(0,0,W,HH);else{S.draw(o.scene,o.cam||cam,{...g,t,fade:f*(g.fade??1)});x.imageSmoothingQuality="high";x.drawImage(S.canvas,0,0,W,HH);}
 x.save();x.scale(W/1920,W/1920);x.globalAlpha=1;o.over?.(x,s,g);overlay(x,s,g,o);x.restore();return true;};
await document.fonts.ready;await Promise.all(["900 80px 'Inter Display'","600 40px Inter","700 40px Inter","400 40px Inter"].map(f=>document.fonts.load(f)));window.READY=true;
