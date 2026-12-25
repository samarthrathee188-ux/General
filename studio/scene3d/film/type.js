// All type on screen: captions, lower thirds, source and reconstruction labels.
import {clamp,lerp,ease} from "/kit.js";
export const RED="#D81E28",INK="#0A0A0A";
export const F=(w,s,d)=>`${w} ${s}px ${d?"'Inter Display',":""}Inter,sans-serif`;
export function text(x,s,X,Y,font,fill="#fff",o={}){x.save();x.font=font;x.textAlign=o.align||"left";x.textBaseline=o.base||"alphabetic";if(o.track)x.letterSpacing=o.track+"px";x.globalAlpha*=o.a??1;if(o.shadow!==0){x.shadowColor=`rgba(0,0,0,${o.shadow??.75})`;x.shadowBlur=o.blur??18;x.shadowOffsetY=2;}x.fillStyle=fill;x.fillText(s,X,Y);const w=x.measureText(s).width;x.restore();return w;}
const NOPEOPLE=new Set(["paper","photo","portrait","map","quote","stat","warn","tally","chain","settle","word","title","end","ratio","mix","crash","price","money","specimen","voice","endcard"]);
const ACCT={book:"PICCARD'S BOOK, 1961",walsh:"WALSH'S INTERVIEWS",papers:"THE NEWSPAPERS, 1960",both:"BOTH ACCOUNTS"};
// the depth gauge: feet down the right-hand edge. It is the film's clock, so it is always in the same place
function gauge(x,s){const b=s.beat;if(b.d0===undefined)return;const u=clamp((s.t-b.t0)/(b.t1-b.t0)),d=lerp(+b.d0,+b.d1,u),X=1846,A=210,Z=812,y=lerp(A,Z,clamp(d/35800)),w=b.light?"#FFFFFF":"#FFFFFF";x.save();x.shadowColor="rgba(0,0,0,.7)";x.shadowBlur=10;x.strokeStyle=w;x.globalAlpha=.55;x.lineWidth=2;x.beginPath();x.moveTo(X,A);x.lineTo(X,Z);x.stroke();for(let i=0;i<=36;i++){const Y=lerp(A,Z,i/35.8);if(Y>Z+1)break;x.globalAlpha=i%5?.35:.8;x.beginPath();x.moveTo(X,Y);x.lineTo(X-(i%5?9:18),Y);x.stroke();}
 x.globalAlpha=1;x.fillStyle="#FFB45E";x.beginPath();x.moveTo(X-22,y);x.lineTo(X-38,y-10);x.lineTo(X-38,y+10);x.closePath();x.fill();const n=(Math.round(d/10)*10).toLocaleString("en-US");text(x,n,X-50,y+13,F(800,38,1),"#fff",{align:"right"});text(x,"FEET",X-50,y+38,F(700,17),"#FFB45E",{align:"right",track:2.4});x.restore();}
export function overlay(x,s,g,o){const{t,line:l,beat:b,run:r}=s;if(b.clean)return;
 // source, top left
 if(b.src){const a=ease(b.t0+.1,b.t0+.5,t),[p,q]=b.src.split("|");x.save();x.globalAlpha=a;x.font=F(700,25);x.letterSpacing="1.2px";let w=x.measureText(p).width;if(q){x.font=F(500,22);x.letterSpacing=".8px";w=Math.max(w,x.measureText(q).width);}x.letterSpacing="0px";x.fillStyle="rgba(10,8,8,.80)";x.fillRect(90,60,w+48,q?84:54);x.fillStyle=RED;x.fillRect(84,60,6,q?84:54);text(x,p,112,98,F(700,25),"#fff",{track:1.2});if(q)text(x,q,112,129,F(500,22),"#D7D2C8",{track:.8});x.restore();}
 if((!NOPEOPLE.has(b.set)||b.recon)&&!o.norecon)text(x,"RECONSTRUCTION",1830,98,F(600,19),"#fff",{align:"right",track:2.6,a:.62});
 if(b.acct&&ACCT[b.acct]&&!o.norecon)text(x,ACCT[b.acct],1830,130,F(700,22),"#FFD9A6",{align:"right",track:1.6,a:.92});gauge(x,s);
 // lower third
 for(const m of b.lines)if(m.sub&&t>=m.a-.05&&t<Math.max(m.a+4.2,m.run.lines.length>1?m.a+4.2:0)&&t<m.run.t1){const e=ease(m.a,m.a+.55,t),z=1-ease(m.a+3.7,m.a+4.2,t),[p,q]=m.sub.split("|"),y=q?806:836;x.save();x.globalAlpha=z;x.fillStyle=RED;x.fillRect(96,y-44,7,(q?96:58)*e);x.beginPath();x.rect(112,y-70,1500*e,190);x.clip();text(x,p,124,y,F(900,50,1),"#fff",{track:.5});if(q)text(x,q,125,y+44,F(600,27),"#E4DED2",{track:2});x.restore();}
{const z=b.set==="paper"||b.set==="map"||b.set==="wire"||b.set==="photo"?.72:.42,q=x.createLinearGradient(0,860,0,1080);q.addColorStop(0,"rgba(0,0,0,0)");q.addColorStop(1,`rgba(0,0,0,${z})`);if(l.caps?.length&&!g.nocap){x.fillStyle=q;x.fillRect(0,860,1920,220);}}
 // captions: the script's own words
 if(l.caps&&!g.nocap){const k=l.caps.find(k=>t>=k[0]-.02&&t<k[1]);if(k){const i=Math.min(1,(t-k[0]+.02)/.09);x.save();x.globalAlpha=lerp(.4,1,clamp(i));x.font=F(700,43);x.textAlign="center";x.lineJoin="round";x.strokeStyle="rgba(0,0,0,.82)";x.lineWidth=9;x.shadowColor="rgba(0,0,0,.8)";x.shadowBlur=14;x.strokeText(k[2],960,1000);x.shadowBlur=0;x.fillStyle="#fff";x.fillText(k[2],960,1000);x.restore();}}
}
