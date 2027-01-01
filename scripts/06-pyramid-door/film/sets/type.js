// All type of THIS film (render.js --sets takes it instead of the studio's type.js): captions, name plates, the plate that stays empty, quotations in the serif,
// numbers beside things, RECONSTRUCTION and whose account it is. What, when and where: film/titles.py. Sets may move a title with draw() -> {at:{name:[x,y,scale]}} (1920 by 1080)
import {clamp,lerp} from "/kit.js";
export const RED="#D81E28",INK="#0A0A0A",WARM="#F4E9D2";
const f=new FontFace("Caslon","url(/film/serif.woff2)");await f.load();document.fonts.add(f);
export const F=(w,s,d)=>`${w} ${s}px ${d?"'Inter Display',":""}Inter,sans-serif`;
const SF=s=>`${s}px Caslon,'DejaVu Serif',serif`,out=u=>1-(1-clamp(u))**4,io=u=>{u=clamp(u);return u*u*(3-2*u);};
export function text(x,s,X,Y,font,fill="#fff",o={}){x.save();x.font=font;x.textAlign=o.align||"left";x.textBaseline=o.base||"alphabetic";if(o.track)x.letterSpacing=o.track+"px";x.globalAlpha*=o.a??1;if(o.shadow!==0){x.shadowColor=`rgba(0,0,0,${o.shadow??.75})`;x.shadowBlur=o.blur??18;x.shadowOffsetY=2;}x.fillStyle=fill;x.fillText(s,X,Y);const w=x.measureText(s).width;x.restore();return w;}
const wide=(x,s,font,tr=0)=>{x.save();x.font=font;x.letterSpacing=tr+"px";const w=x.measureText(s).width;x.restore();return w;};
const curly=s=>s.replace(/^"/,"\u201C").replace(/"$/,"\u201D").replace(/'/g,"\u2019");
// ---- the plate: a finished dark slip with a thin light edge and a red bar. The bar comes first, the slip runs out from it, the words are already on it
const PX=96,PH=78;
function plate(x,t,q,at,sleep){const o=q[4]||{},[a,b,k,s]=q,p=o.at&&at?.[o.at],row=o.row||0,on=o.hold?1:out((t-a)/.38),off=o.cut?0:io((t-(b-.28))/.28),u=on*(1-off);if(u<=.002)return;
 const f1=F(900,o.narrow?56:46,1),has=o.sub&&t>=(o.subat??a),e2=has?out((t-(o.subat??a))/.35):0,w1=k==="empty"?0:wide(x,s.toUpperCase(),f1,.6),w2=has?wide(x,o.sub,F(700,30),1.4):0,W=o.narrow?w1+56:Math.max(420,w1+62,(w2+62)*e2),H=PH+(o.sub?46*e2:0);
 const X=p?p[0]:PX,Y=(p?p[1]:o.y??806)+row*94-(o.sub&&!row?46*e2:0);x.save();x.shadowColor="rgba(0,0,0,.55)";x.shadowBlur=22;x.shadowOffsetY=3;x.fillStyle="rgba(14,12,11,.80)";x.fillRect(X,Y,W*u,H);x.shadowBlur=0;x.shadowOffsetY=0;x.strokeStyle="rgba(244,233,210,.42)";x.lineWidth=1.6;x.strokeRect(X+.8,Y+.8,Math.max(0,W*u-1.6),H-1.6);
 x.fillStyle=RED;const h=H*out(on*2.2);x.fillRect(X,Y+(H-h)/2,8,h);x.beginPath();x.rect(X+8,Y,Math.max(0,W*u-12),H);x.clip();
 if(k!=="empty"){const g=o.grey===1?1:o.grey?1-io((t-o.grey)/.3):0,c=g>0?`rgb(${lerp(255,142,g)|0},${lerp(255,138,g)|0},${lerp(255,128,g)|0})`:"#fff",dx=(1-on)*-26;text(x,s.toUpperCase(),X+30+dx,Y+PH-23+(o.narrow?2:0),f1,c,{track:.6,shadow:.5,blur:8});if(has)text(x,o.sub,X+31,Y+PH+22,F(700,30),"#E9DFCB",{track:1.4,shadow:.5,blur:8,a:e2});}
 x.restore();}
// a number or a name beside the thing it belongs to
function label(x,t,q,at){const o=q[4]||{},[a,b,,s]=q,p=at?.[o.at]||[o.x,o.y],k=p[2]||1,on=o.hold?1:out((t-a)/.35),off=o.cut?0:io((t-(b-.25))/.25),u=on*(1-off);if(u<=.002)return;x.save();x.translate(p[0],p[1]);if(p[3])x.rotate(p[3]);x.scale(k*lerp(.94,1,on),k*lerp(.94,1,on));x.globalAlpha=u;const al={l:"left",c:"center",r:"right"}[o.align||"l"];text(x,s,0,0,F(900,o.size||56,1),o.ink?INK:"#fff",{align:al,track:.8,shadow:o.ink?0:.9,blur:16});if(!o.ink)text(x,s,0,0,F(900,o.size||56,1),"#fff",{align:al,track:.8,shadow:.6,blur:4});
 if(o.arrow){const w=wide(x,s,F(900,o.size||56,1),.8),X=-w-34,Y=-(o.size||56)*.36;x.strokeStyle=x.fillStyle="#fff";x.lineWidth=7;x.shadowColor="rgba(0,0,0,.8)";x.shadowBlur=12;x.beginPath();x.moveTo(X,Y);x.lineTo(X-120*on,Y);x.stroke();x.beginPath();x.moveTo(X-120*on-26,Y);x.lineTo(X-120*on+6,Y-19);x.lineTo(X-120*on+6,Y+19);x.fill();}x.restore();}
// a soft dark patch, without an edge, under words that stand on something bright
export function ground(x,X,Y,rx,ry,a){x.save();x.shadowBlur=0;x.translate(X,Y);x.scale(rx/100,ry/100);const g=x.createRadialGradient(0,0,0,0,0,100);for(let i=0;i<=8;i++){const u=i/8;g.addColorStop(u,`rgba(10,7,4,${(a*(1-u*u)**2).toFixed(3)})`);}x.fillStyle=g;x.fillRect(-100,-100,200,200);x.restore();}
// somebody else's words
function serif(x,t,q,at){const o=q[4]||{},[a,b,,s]=q,p=at?.[o.at]||[o.x,o.y],z=(o.size||58)*(p[2]||1),on=o.hold?1:out((t-a)/.40),off=o.cut?0:io((t-(b-.30))/.30),u=on*(1-off);if(u<=.002)return;const c=o.ink?"#221B12":WARM,sh=o.ink?0:.85;x.save();x.globalAlpha=u;if(o.ground){const w=wide(x,curly(s),SF(z));ground(x,p[0]+(o.align==="c"?0:o.align==="r"?-w/2:w/2),p[1]-z*.28,w*.72,z*1.7,o.ground);}const S=curly(s),al={l:"left",c:"center",r:"right"}[o.align||"l"],dy=(1-on)*8;
 const line=(S,X,Y)=>{if(!o.ink)text(x,S,X,Y,SF(z),c,{align:al,shadow:sh,blur:24});text(x,S,X,Y,SF(z),c,{align:al,shadow:o.ink?0:.6,blur:5});};
 if(o.words){const W=S.split(" "),sp=wide(x," ",SF(z)),ws=W.map(v=>wide(x,v,SF(z))),tot=ws.reduce((a,b)=>a+b,0)+sp*(W.length-1);let X=p[0]-(o.align==="c"?tot/2:0);W.forEach((v,i)=>{const e=io((t-o.words[i])/.22),k=o.keep&&i>=o.keep?1-io((t-o.keepat)/.6):1;text(x,v,X,p[1],SF(z),c,{shadow:.8*e,blur:20,a:lerp(.13,1,e*k)});X+=ws[i]+sp;});}
 else if(o.wrap){const W=S.split(" "),R=[];let L="";for(const v of W){const n=L?L+" "+v:v;if(wide(x,n,SF(z))>o.wrap&&L){R.push(L);L=v;}else L=n;}R.push(L);const lit=o.lit?.replace(/"/g,"");R.forEach((r,i)=>{const w=wide(x,r,SF(z));let X=p[0]-w/2;const e=lit?io((t-o.litat)/.35):0;r.split(" ").forEach(v=>{const hot=lit&&lit.split(" ").includes(v)&&s.split(v).length>1&&r.includes(lit)?1:0;const wl=text(x,v,X,p[1]+i*z*1.35+dy,SF(z),c,{shadow:.85,blur:20,a:lit?(hot?1:lerp(1,.34,e)):1});X+=wl+wide(x," ",SF(z));});});}
 else line(S,p[0],p[1]+dy);
 if(o.sub&&t>=(o.subat??a)){const e=out((t-(o.subat??a))/.35);text(x,o.sub,p[0],p[1]+z*.95,F(o.subat?900:600,o.subat?46:30,1),o.ink?"#221B12":"#fff",{align:al,track:1,a:e,shadow:.85,blur:18});}x.restore();}
export function overlay(x,s,g,o){const{t,line:l,beat:b,J}=s;const inn=A=>(A||[]).find(q=>t>=q[0]-1e-4&&t<q[1]-1e-4);
 // whose picture this is. 30 px: it has to be read on a phone
 if(!o.norecon&&!g.clean&&!b.clean&&b.set!=="none"&&!inn(J.clean)){const k=(g.ink||0)>.5,c=k?"#1A1712":"#fff",q=inn(J.account);if(!k)ground(x,1920,0,q?860:780,q?330:270,.70);/* the shade comes out of the corner: a patch that hangs in a pale sky looks like smoke */text(x,"RECONSTRUCTION",1836,92,F(700,30),c,{align:"right",track:2.2,a:.95,shadow:k?0:.85,blur:8});if(q)text(x,q[2],1836,132,F(700,30),k?"#5A3A12":"#FFE0B4",{align:"right",track:1.0,a:.95,shadow:k?0:.85,blur:8});}
 const cap=l.caps&&!g.nocap&&!inn(J.nocap)&&l.caps.find(k=>t>=k[0]-.02&&t<k[1]);
 if(l.caps?.length&&!g.nocap){const q=x.createLinearGradient(0,880,0,1080);q.addColorStop(0,"rgba(0,0,0,0)");q.addColorStop(1,"rgba(0,0,0,.42)");x.globalAlpha=1-(g.ink||0);x.fillStyle=q;x.fillRect(0,880,1920,200);x.globalAlpha=1;}
 for(const q of J.titles||[])if(t>=q[0]-1e-4&&t<q[1]-1e-4)(q[2]==="plate"||q[2]==="empty"?plate:q[2]==="label"?label:serif)(x,t,q,g.at);
 if(cap){const i=Math.min(1,(t-cap[0]+.02)/.09);x.save();x.globalAlpha=lerp(.4,1,clamp(i));x.font=F(700,43);x.textAlign="center";x.lineJoin="round";const K=(g.ink||0)>.5;x.strokeStyle=K?"rgba(255,252,244,.75)":"rgba(0,0,0,.82)";x.lineWidth=9;x.shadowColor=K?"rgba(255,255,255,.6)":"rgba(0,0,0,.8)";x.shadowBlur=14;x.strokeText(cap[2],960,1000);x.shadowBlur=0;x.fillStyle=K?"#14120E":"#fff";x.fillText(cap[2],960,1000);x.restore();}}
