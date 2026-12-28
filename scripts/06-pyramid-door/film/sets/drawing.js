// What cannot be shown is drawn: brown ink on paper, seen straight from above. Shots 45 (the break-in from the side), 81 (the drawing that does not stop growing), 82 (the lid and its two pins)
// The paper is one plane as big as the picture; the ink is laid on again for every frame at the size at which it is seen, so that a line is sharp at .3 m and at 4.5 m.
import {THREE,PI,clamp,lerp,V,rng,noise,mesh,group} from "/kit.js";
import {cam} from "/film/cams.js";
import {track} from "/film/rig.js";
import {HIT,RUN} from "/film/hits.js";
import * as K from "/film/books_kit.js";
import {inkMan} from "/film/books_things.js";
import {bareHand} from "/film/books_table.js";
const {sm,eo,ei,lp,flick}=K,INK="#3A2A1C",RED="#8E4A3A";
function board(env,o={}){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.16;D.background=new THREE.Color("#E9DFC8");const W=1920,H=1080,[c,x]=K.cnv(W,H),t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;const m=new THREE.MeshStandardMaterial({map:t,roughness:.9});m.userData.plain=1;const P=mesh(D,new THREE.PlaneGeometry(1,1),m);P.rotation.x=-PI/2;P.castShadow=false;
 const pt=K.paperTex(1400,1400,{seed:o.seed||9,fox:0,edge:0})[0];{const y=pt.getContext("2d");for(let i=0;i<240;i++){const R=rng(i);const X=R()*1400,Y=R()*1400,r=1+R()*2.4;y.fillStyle=`rgba(150,110,60,${.05+.10*R()})`;y.beginPath();y.arc(X,Y,r,0,7);y.fill();}}
 const L=new THREE.DirectionalLight("#EAF0F2",2.1);L.castShadow=true;L.shadow.mapSize.set(2048,2048);L.shadow.radius=7;L.shadow.bias=-.0006;L.shadow.normalBias=.002;const sc=L.shadow.camera;sc.left=sc.bottom=-.35;sc.right=sc.top=.35;sc.near=.05;sc.far=3;D.add(L,L.target);D.add(new THREE.HemisphereLight("#DDE4E8","#B8AA90",.85));
 const Q={D,x,t,L,S:1,cx:0,cz:0};
 // stand over c at the height d
 Q.view=(cx,cz,d,fov=30)=>{cam.near=.02;cam.position.set(cx,d,cz);cam.up.set(0,0,-1);cam.fov=fov;cam.lookAt(cx,0,cz);cam.updateProjectionMatrix();cam.updateMatrixWorld(true);const h=2*d*Math.tan(fov*PI/360),w=h*16/9;P.scale.set(w,h,1);P.position.set(cx,0,cz);Q.S=H/h;Q.cx=cx;Q.cz=cz;Q.d=d;L.position.set(cx-.8,1.0,cz-.75);L.target.position.set(cx,0,cz);x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;
  // the skin of the paper at two sizes that change over as we rise
  const k=Math.log2(d/.3),f=k-Math.floor(k);x.fillStyle="#E9DFC8";x.fillRect(0,0,W,H);for(const[n,a]of[[Math.floor(k),1-f],[Math.floor(k)+1,f]]){const s=.40*2**n*Q.S;x.globalAlpha=Math.min(1,a*1.02);for(let i=Math.floor((-W/2/Q.S+cx)/(s/Q.S));i*s<W/2+cx*Q.S;i++)for(let j=Math.floor((-H/2/Q.S+cz)/(s/Q.S));j*s<H/2+cz*Q.S;j++){const X=i*s-cx*Q.S+W/2,Y=j*s-cz*Q.S+H/2;x.save();x.translate(X+s/2,Y+s/2);x.scale(i&1?-1:1,j&1?-1:1);x.drawImage(pt,-s/2-.5,-s/2-.5,s+1,s+1);x.restore();}}
  x.globalAlpha=1;x.setTransform(Q.S,0,0,Q.S,W/2-cx*Q.S,H/2-cz*Q.S);x.lineCap=x.lineJoin="round";return d;};
 Q.done=()=>{x.setTransform(1,0,0,1,0,0);t.needsUpdate=true;};
 Q.px=(X,Z)=>[(X-Q.cx)*Q.S+W/2,(Z-Q.cz)*Q.S+H/2];
 // a pen line from a to b, drawn as far as u; it trembles and swells. w in metres, never thinner than m pixels
 Q.line=(a,b,w,u=1,o={})=>{if(u<=0)return;const l=Math.hypot(b[0]-a[0],b[1]-a[1]),n=Math.max(2,Math.min(40,Math.ceil(l*Q.S/26))),nx=-(b[1]-a[1])/(l||1),nz=(b[0]-a[0])/(l||1),am=o.am??Math.min(.0011,l*.012),sd=o.s??(a[0]*91+a[1]*57+b[0]*33);x.strokeStyle=o.c||INK;x.lineWidth=Math.max((o.m??1.6)/Q.S,w*(.85+.3*Math.abs(noise(sd,3))));x.beginPath();for(let i=0;i<=n;i++){const v=i/n*Math.min(1,u),q=am*noise(v*l*34+sd,sd*1.7);const X=lerp(a[0],b[0],v)+nx*q,Z=lerp(a[1],b[1],v)+nz*q;i?x.lineTo(X,Z):x.moveTo(X,Z);}x.stroke();};
 Q.poly=(P,w,u=1,o={})=>{const d=[0];for(let i=1;i<P.length;i++)d.push(d[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));const l=d.at(-1)*u;for(let i=1;i<P.length;i++)if(l>d[i-1])Q.line(P[i-1],P[i],w,clamp((l-d[i-1])/(d[i]-d[i-1])),o);let i=1;while(i<P.length-1&&d[i]<l)i++;const v=clamp((l-d[i-1])/(d[i]-d[i-1]));return[lerp(P[i-1][0],P[i][0],v),lerp(P[i-1][1],P[i][1],v)];};
 Q.fill=(P,c,a=1)=>{x.globalAlpha=a;x.fillStyle=c;x.beginPath();P.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.closePath();x.fill();x.globalAlpha=1;};
 Q.hatch=(P,st,ang,w,o={})=>{x.save();x.beginPath();P.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.closePath();x.clip();const X=P.map(p=>p[0]),Z=P.map(p=>p[1]),x0=Math.min(...X),x1=Math.max(...X),z0=Math.min(...Z),z1=Math.max(...Z),r=Math.hypot(x1-x0,z1-z0)/2,mx=(x0+x1)/2,mz=(z0+z1)/2;x.strokeStyle=o.c||INK;x.globalAlpha=o.a??.6;x.lineWidth=Math.max(1.0/Q.S,w);const R=rng(o.s||3);x.beginPath();for(let q=-r;q<r;q+=st){const a=[mx+Math.cos(ang)*-r-Math.sin(ang)*(q+st*.3*R()),mz+Math.sin(ang)*-r+Math.cos(ang)*q],b=[mx+Math.cos(ang)*r-Math.sin(ang)*q,mz+Math.sin(ang)*r+Math.cos(ang)*(q+st*.3*R())];x.moveTo(...a);x.lineTo(...b);}x.stroke();x.restore();x.globalAlpha=1;};return Q;}
const LOOK={ap:0,ao:.3,aoR:.02,ex:.92,vig:.45,bloom:.06,sat:.92,grain:.03,ink:1};
const penAt=(o={})=>null;
// ------------------------------------------------------------------ 45. 1 m of stone = 8 mm of paper. The mouth is at 0, the tunnel goes to the left
async function section(env){const Q=board(env,{seed:12}),x=Q.x,M=.0080,R=rng(7),L=30.5*M,n=26,up=[],dn=[];for(let i=0;i<=n;i++){const u=i/n,X=-u*L,b=.006*Math.sin(u*5)-.010*u+.0022*noise(u*9,3);up.push([X,b-.0085-.0026*Math.abs(noise(u*17,1))]);dn.push([X,b+.0045+.0022*noise(u*15,5)]);}
 const T0=HIT["45 the drawn men run"],T1=HIT["45 the tunnel is drawn"],T2=HIT["45 six stones are drawn"],steps=RUN["45 the drawn men run, every step"];const W=K.writer(Q.D,"steel",{sleeve:{c:"#5A5852",r:.036,l:.26,linen:"#D8D0BE"}});
 // the rock is a wash of brown round the tunnel, and it ends where we know no more
 const top=X=>-.105+.010*noise(X*30,1),wash=u=>{const X=-Math.max(.030,u*L+.006);const P=[[.086,.030],[.012,-.078]];for(let i=0;i<=16;i++){const v=i/16;P.push([lerp(.0,X,v),-.082+.004*noise(v*8,2)]);}for(let i=0;i<=9;i++)P.push([X-.005*noise(i*1.7,4)-.002*(i%2),lerp(-.080,.046,i/9)]);for(let i=0;i<=12;i++)P.push([lerp(X,.086,i/12),.046+.003*noise(i,7)]);return P;};
 const blocks=[];{const r=rng(15);for(let i=0;i<9;i++)blocks.push({t:Math.max(258.06,T2+.02)+i*.115,x:-L+.0065+(i%3)*.0085-.004*(i>5)+.002*r(),z:[.0025,.0025,.0020,-.0045,-.0050,-.0045,-.0105,-.0100,.0010][i],w:.0070+.0035*r(),h:.0062+.0022*r(),a:(r()-.5)*.6,s:i});}
 const f0=.0;const cz=i=>up[i][1]+0;
 return{scene:Q.D,draw(s){const t=s.t,u=(()=>{const v=clamp((t-T1)/(258.0-T1));return v*(1.25-.25*v);})();const tip=lerp(.17,1,u);const cx=lerp(-.002,-L+.052,sm(T1+.10,258.6,t)),d=.265;Q.view(cx,-.022,d,30);
  Q.fill(wash(tip),"#8A6B4A",.62);const wp=wash(tip);x.save();x.beginPath();wp.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.closePath();x.clip();x.strokeStyle=INK;x.globalAlpha=.55;x.lineWidth=.00045;const r=rng(4);x.beginPath();for(let j=0;j<11;j++){const z=-.084+j*.0125;x.moveTo(-L-.03,z);for(let X=-L-.03;X<.09;X+=.012)x.lineTo(X,z+.0007*noise(X*60,j));for(let X=-L-.03+r()*.012;X<.09;X+=.016+.010*r()){x.moveTo(X,z);x.lineTo(X+.0004,z+.0125);}}x.stroke();x.restore();x.globalAlpha=1;
  // the hole itself is paper
  const k=Math.max(2,Math.floor(tip*n)),cut=[...up.slice(0,k+1),...dn.slice(0,k+1).reverse()];const e=tip*n-k,ie=Math.min(n,k+1),a=lp(up[k],up[ie],e),b=lp(dn[k],dn[ie],e);const hole=[...up.slice(0,k+1),a,b,...dn.slice(0,k+1).reverse()];hole.unshift([.010,up[0][1]-.004]);hole.push([.012,dn[0][1]+.002]);Q.fill(hole,"#EFE6D0",1);Q.poly([[.010,up[0][1]-.004],...up.slice(0,k+1),a],.00085,1);Q.poly([[.012,dn[0][1]+.002],...dn.slice(0,k+1),b],.00085,1);
  // the face of the pyramid, and what lies in front of it
  Q.line([.012,-.078],[.086,.030],.0013,1,{am:.0012});Q.line([-.002,-.098],[.014,-.074],.0012,1);x.fillStyle="#C9B48C";x.strokeStyle=INK;const hp=[[.030,-.0525+.0],[.046,-.0290]];for(let i=0;i<34;i++){const q=rng(i+40),v=q(),X=.018+v*.115,Z=.010+v*.022-q()*.010*(1-v)+.004,w=.004+.006*q();x.globalAlpha=1;x.fillStyle=q()<.5?"#D8C6A0":"#BFA880";x.lineWidth=.0004;x.beginPath();x.moveTo(X-w,Z+w*.6);x.lineTo(X-w*.6,Z-w*.5);x.lineTo(X+w*.4,Z-w*.7);x.lineTo(X+w,Z+w*.5);x.closePath();x.fill();x.stroke();}
  // four of them run for it; the tall one is last
  if(t<256){for(let i=0;i<4;i++){const st=T0+i*.30,run=(t-st)*.062,X=-.034+Math.max(0,run);const last=i===3,vis=clamp((t-st)/.12);if(vis<=0||X>.21)continue;const z0=X<.012?lerp(dn[4][1],dn[0][1]+.002,clamp((X+.0376)/.050)):dn[0][1]+.002+(X-.012)*.165;x.globalAlpha=vis;x.fillStyle=x.strokeStyle="#241A12";inkMan(x,X,z0-.0+.0004,last?.0162:.0124,{p:(t-st)*12.9+i,run:1,lean:X<.012?.36:.20,w:1.15,turban:last});x.globalAlpha=1;}}
  // the measure
  const mu=sm(256.18,257.75,t);if(mu>0){const z=.0245,X=-L*mu;Q.line([0,z],[X,z],.0008,1,{c:"#F4ECD8",am:.0002});for(const q of[0,X])Q.line([q,z-.0035],[q,z+.0035],.0008,1,{c:"#F4ECD8",am:0});for(let i=1;i<10;i++)if(-i*L/10>X)Q.line([-i*L/10,z-.0014],[-i*L/10,z+.0014],.0005,1,{c:"#F4ECD8",am:0});}
  // the roof has come down across it: nine blocks, one after another
  for(const b of blocks){const v=clamp((t-b.t)/.16);if(v<=0)continue;const bz=up[n][1]*0+b.z+(dn[n][1]-.0035)*1-.0100*(1-v*v),an=b.a+.09*(1-v);x.save();x.translate(b.x,bz);x.rotate(an);const P=[[-b.w/2,-b.h/2],[b.w*.42,-b.h*.55],[b.w/2,b.h*.4],[-b.w*.44,b.h/2]];x.fillStyle="#A78A62";x.beginPath();P.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.closePath();x.fill();x.lineWidth=.0009;x.strokeStyle="#2A1C10";x.stroke();x.lineWidth=.0004;x.beginPath();for(let i=0;i<5;i++){x.moveTo(-b.w*.4+i*b.w*.17,-b.h*.4);x.lineTo(-b.w*.4+i*b.w*.17-.0012,b.h*.35);}x.stroke();x.restore();}
  // the pen goes with the end of the line
  const nib=t<258.02?[(a[0]+b[0])/2-.0005,(t*9%1<.5?a[1]:b[1])*.0+b[1]]:null;W.visible=t>T1-.35&&t<259.4;{const i=eo(T1-.35,T1,t),o=sm(258.95,259.4,t),bl=blocks.filter(q=>t>q.t).at(-1);const bz=q=>[q.x+.002,dn[n][1]-.004+q.z];let p=[a[0],b[1]];if(t>=258.0){const j=blocks.findIndex(q=>q.t>t),A_=j===0?null:blocks[j<0?8:j-1],B_=j<0?null:blocks[j];const pa=A_?bz(A_):p,pb=B_?bz(B_):pa;p=lp(pa,pb,B_?sm(A_?A_.t:258.0,B_.t,t):0);}p=[lerp(p[0]+.10,p[0],i)+.14*o,0,lerp(p[1]+.12,p[1],i)+.16*o];W.at([p[0],.0002+.006*(1-i)+.02*o+(t>T2?.0022*Math.abs(Math.sin((t-T2)*27)):0),p[2]],{dir:[.62,.55,.56]});}
  const lb=Q.px(-L*.50,-.0365);Q.done();const vis=Q.px(cx,0);return{...LOOK,focus:d,at:{tunnel:[clamp(lb[0],420,1500),lb[1]]}};}};}
// ------------------------------------------------------------------ 81
async function grow(env){const Q=board(env,{seed:14}),x=Q.x,T1=HIT["81 one pen"],T2=HIT["81 the coffin goes down"],T3=HIT["81 a workshop of pens"],T4=HIT["81 the last stone is drawn"];const W=K.writer(Q.D,"steel",{sleeve:{c:"#5A5852",r:.036,l:.26,linen:"#E2DACA"},grip:.033});
 // first sheet: the door, and the outline that would not go through it
 const S1=K.sheet(Q.D,(()=>{const[c]=K.paperTex(1900,1250,{seed:5,c:"#E6DBC2",fox:8});return K.tex(c);})(),.38,.25,{curl:.003,glow:.2}),sc=S1.mat.map.image,sx=sc.getContext("2d"),base=K.cnv(sc.width,sc.height)[0];base.getContext("2d").drawImage(sc,0,0);const KS=1900/.38;
 const st=(P,a,b,o={})=>({p:P,a,b,w:.0011,c:INK,...o});const O=[.19,.125],q=(X,Z)=>[O[0]+X,O[1]+Z];
 const FX=[st([q(-.060,.055),q(-.060,-.062)],0,0),st([q(-.060,-.062),q(.060,-.062)],0,0),st([q(.060,-.062),q(.060,.055)],0,0),st([q(-.105,.055),q(-.060,.055)],0,0),st([q(.060,.055),q(.110,.055)],0,0),st([q(-.066,.052),q(-.066,-.004)],0,0,{c:RED,w:.0013}),st([q(-.066,-.004),q(.066,-.004)],0,0,{c:RED,w:.0013}),st([q(.066,-.004),q(.066,.052)],0,0,{c:RED,w:.0013}),st([q(.066,.052),q(-.066,.052)],0,0,{c:RED,w:.0013})];
 const A=K.strokes([...FX,st(K.cr([q(-.050,-.052),q(-.01,.002),q(.052,.060)],10),T1+.16,T1+.62,{w:.0016}),st(K.cr([q(.056,-.050),q(.012,-.002),q(-.046,.062)],10),T1+.92,T1+1.38,{w:.0016})]);
 // the second: a pit, a coffin, beams, a room, a hundred and twenty-four courses
 const B=1.66,HH=2.20,N=124,g=.0;const tc=i=>T3+(T4-T3)*(1-(1-i/N)**1.9)*.98;const PIT=[[-.120,g],[-.030,g],[-.030,.036],[.030,.036],[.030,g],[.120,g]];
 const EE=track([[482.4,0],[T2,.16],[T3,.42],[T4,.955],[486.95,1]]);
 return{scene:Q.D,draw(s){const t=s.t;const d=.30*Math.pow(5.6/.30,EE(t))*(1+.10*(1-sm(477.4,482.4,t)));const cz=lerp(.012,-1.035,clamp((d-.30)/5.3));Q.view(0,cz,d,30);Q.L.shadow.camera.far=3;
  const pu=sm(482.42,483.30,t);
  // the course on course, lowest first, each from the middle outwards. The rock below is a wash
  Q.fill([[-B*4,g],[-.030,g],[-.030,.036],[.030,.036],[.030,g],[B*4,g],[B*4,2],[-B*4,2]],"#8A6B4A",.30*sm(482.5,483.4,t));
  const nib=Q.poly(PIT,.0011,pu);if(t>483.0){Q.hatch([[-.12,g],[-.030,g],[-.030,.036],[-.12,.036]],.0042,1.0,.0004,{a:.5*sm(483,483.5,t)});Q.hatch([[.030,g],[.12,g],[.12,.036],[.030,.036]],.0042,1.0,.0004,{a:.5*sm(483,483.5,t),s:6});}
  if(t>T3-.1){Q.line([-B-.05,g],[-.120,g],.005,sm(T3-.1,T3+.35,t));Q.line([.120,g],[B+.05,g],.005,sm(T3-.1,T3+.35,t));}
  if(t>T3){x.save();for(const ps of[0,1])for(let i=0;i<N;i++){const a=tc(i),v=clamp((t-a)/.16);if(v<=0)break;const y0=-HH*i/N,y1=-HH*(i+1)/N,w0=B*(1-i/N),w=w0*eo(0,1,v);if(!ps){Q.fill([[-w,y0],[w,y0],[Math.min(w,w0*(1-1/(N-i))),y1],[-Math.min(w,w0*(1-1/(N-i))),y1]],i%2?"#D9C49A":"#D0B98C",1);continue;}x.strokeStyle=INK;x.globalAlpha=.75;x.lineWidth=Math.max(1.05/Q.S,.0022);x.beginPath();const ov=.010;x.moveTo(-w-ov,y1);x.lineTo(w+ov,y1);const bw=.034+.010*Math.abs(noise(i,2)),of=(i%2)*bw/2;if(bw*Q.S>7)for(let X=-w+of;X<w;X+=bw){x.moveTo(X,y0);x.lineTo(X+.001,y1);}x.stroke();x.globalAlpha=1;}x.restore();
   // the two long sides, once they are there
   const sd=sm(T3+.2,T4,t);Q.line([-B-.012,g+.004],[-B*(1-sd),-HH*sd],.0085,1,{am:.004,s:1});Q.line([B+.012,g+.004],[B*(1-sd),-HH*sd],.0085,1,{am:.004,s:2});}
  // the room and its roof stay open in the middle of all that, and never get smaller than a thumbnail
  const ks=Math.max(1,34/(.04*Q.S));x.save();x.scale(ks,ks);
  const rf=[sm(484.22,484.45,t),sm(484.40,484.62,t),sm(484.58,484.88,t)];if(rf[0]>0){const RM=[[-.075,g],[-.075,-.036],[0,-.070],[.075,-.036],[.075,g]];if(rf[2]>0){x.globalAlpha=1;Q.fill(RM,"#EFE6D0",Math.min(1,rf[2]*1.4));Q.fill([[-.030,g],[.030,g],[.030,.036],[-.030,.036]],"#EFE6D0",1);}for(let i=0;i<6;i++){const u=clamp(rf[0]*6-i);if(u>0&&rf[2]<1){const X=-.034+i*.0136;x.globalAlpha=1-rf[2];x.fillStyle="#D9C49A";x.fillRect(X-.0062,-.0075-.012*(1-u),.0124,.0075);x.strokeStyle=INK;x.lineWidth=.0007;x.strokeRect(X-.0062,-.0075-.012*(1-u),.0124,.0075);x.globalAlpha=1;}}Q.poly(RM,.0016,rf[1]);}
  Q.poly(PIT.slice(1,5),.0011,t>483.2?1:0);
  // the coffin: the only colour on the sheet. It goes down into the rock and never moves again
  const cy=lerp(-.075,.0145,ei(T2-.42,T2,t)),co=sm(483.40,483.60,t);if(co>0){const X=.0200,h=.0205,P=[[-X,cy],[X,cy],[X,cy+h],[-X,cy+h]];x.globalAlpha=co;Q.fill(P,RED,.95*co);Q.hatch(P,.0030,.9,.0005,{c:"#4A1E16",a:.7*co});x.strokeStyle="#2E1610";x.globalAlpha=co;x.lineWidth=Math.max(1.4/Q.S,.0011);x.strokeRect(-X,cy,2*X,h);x.beginPath();x.moveTo(-X,cy+.0048);x.lineTo(X,cy+.0048);x.stroke();x.globalAlpha=1;}
  x.restore();Q.done();
  // the first sheet, and the hand that crosses it out, then turns it over to the left
  const off=sm(480.90,481.55,t);S1.visible=off<1;S1.position.set(-.62*off*off-.05*off,.0016+.05*Math.sin(PI*off),.012-.02*off);S1.rotation.z=.35*off;S1.rotation.y=.10*off;sx.drawImage(base,0,0);A.ink(sx,KS,t);S1.mat.map.needsUpdate=true;
  const h1=()=>{const n=A.nib(clamp(t,T1+.16,T1+1.38));return[n[0]-.19+S1.position.x,S1.position.y+.0006+n[2],n[1]-.125+S1.position.z];};let p;if(t<T1+1.38)p=h1();else{const r=sm(T1+1.45,T1+2.1,t);const e=A.nib(T1+1.38);p=lp([e[0]-.19,.0022,e[1]-.125+.012],[.105,.020,.080],r);const g2=sm(480.4,480.88,t);p=lp(p,[.150,.012,.090],g2);if(t>480.88){p=lp([.150,.012,.090],[-.20,.05,.060],sm(480.90,481.50,t));p=lp(p,[-.11,.012,.010],sm(481.55,482.25,t));}if(t>482.25)p=lp([-.11,.012,.010],[nib[0],.0012,nib[1]],sm(482.25,482.42,t));if(t>483.30)p=lp([.120,.0012,0],[.42,.10,.36],sm(483.30,483.85,t));}
  if(t<T1+.16){const i=eo(T1-.0,T1+.16,t);p=lp([p[0]+.05,.03,p[2]+.05],p,i);}W.visible=t<483.86;W.at(p,{dir:[.60,.56,.56]});
  return{...LOOK,focus:d,ap:0};}};}
// ------------------------------------------------------------------ 82: cut lengthwise through the wall of the coffin
async function pins(env){const Q=board(env,{seed:16}),x=Q.x,T1=HIT["82 the lid slides"],Ta=HIT["82 the first pin"],Tb=HIT["82 the second pin"],Tp=HIT["82 somebody pushes, nothing"];const Hn=bareHand(Q.D,K.blendPose(K.POSE.flat,K.POSE.rest,.3),1);const PX_=[-.088,.070],X0=-.150,X1=.150,Z0=.0,Z1=.105,LH=.034;
 return{scene:Q.D,draw(s){const t=s.t;Q.view(.018,.024,.64,24);const u=1-(1-clamp((t-T1)/(489.30-T1)))**2.4,ps=.0011*Math.exp(-(((t-Tp-.03)/.05)**2)),sh=lerp(.100,0,u)-ps;const G=.0006;
  // the floor it stands in
  Q.line([-.24,Z1+.003],[.27,Z1+.003],.0014,1);Q.hatch([[-.24,Z1+.004],[.27,Z1+.004],[.27,Z1+.022],[-.24,Z1+.022]],.0050,.9,.0006,{a:.55});
  // the box, cut: a wash of red, the hollow behind it lighter with a dotted line, two holes in the wall
  const BX=[[X0,Z0],[X1,Z0],[X1,Z1],[X0,Z1]];Q.fill(BX,RED,.86);Q.hatch(BX,.0040,2.2,.0005,{c:"#4A1E16",a:.55});x.setLineDash([.006,.0045]);x.strokeStyle="rgba(60,24,16,.75)";x.lineWidth=.0010;x.strokeRect(X0+.026,Z0+.020,X1-X0-.052,Z1-Z0-.042);x.setLineDash([]);
  for(const p of PX_){Q.fill([[p-.0072,Z0-.0004],[p+.0072,Z0-.0004],[p+.0072,.0260],[p-.0072,.0260]],"#EADFC6",1);Q.poly([[p-.0072,Z0],[p-.0072,.0260],[p+.0072,.0260],[p+.0072,Z0]],.0011,1,{am:.0002});}
  Q.poly([[X0,Z0],[X0,Z1],[X1,Z1],[X1,Z0]],.0017,1,{am:.0006});Q.line([X0,Z0],[PX_[0]-.0072,Z0],.0014,1,{am:.0003});Q.line([PX_[0]+.0072,Z0],[PX_[1]-.0072,Z0],.0014,1,{am:.0003});Q.line([PX_[1]+.0072,Z0],[X1,Z0],.0014,1,{am:.0003});
  // the lid with its two sockets
  const L0=X0+sh,L1=X1+sh,LD=[[L0,-G],[L1,-G],[L1,-G-LH],[L0+.010,-G-LH-.004],[L0,-G-LH+.004]];Q.fill(LD,"#A35A47",.95);Q.hatch(LD,.0040,.9,.0005,{c:"#4A1E16",a:.5,s:5});for(const p of PX_)Q.fill([[p+sh-.0072,-G+.0002],[p+sh+.0072,-G+.0002],[p+sh+.0072,-G-.0270],[p+sh-.0072,-G-.0270]],"#EADFC6",1);for(const p of PX_)Q.poly([[p+sh-.0072,-G],[p+sh-.0072,-G-.0270],[p+sh+.0072,-G-.0270],[p+sh+.0072,-G]],.0011,1,{am:.0002,s:p*9});Q.poly([[L0,-G],[L0,-G-LH+.004],[L0+.010,-G-LH-.004],[L1,-G-LH],[L1,-G],[L0,-G]],.0019,1,{am:.0004,s:3});
  // the pins: held up in the lid until there is a hole under them
  PX_.forEach((p,i)=>{const T=[Ta,Tb][i],f=.17,v=clamp((t-T+f)/f),drop=.0150,b=t>T?.0016*Math.abs(Math.sin((t-T)*26))*Math.exp(-(t-T)*16):0,zt=-G-.0258+drop*v*v-b;const X=p+(t<T?sh:sh*0-ps*.4);x.fillStyle="#1A1512";x.beginPath();x.roundRect(X-.0056,zt,.0112,.0245,.0016);x.fill();x.fillStyle="rgba(255,246,220,.20)";x.fillRect(X-.0038,zt+.002,.0016,.020);
   const r=t-T;if(r>0&&r<.35){x.strokeStyle=INK;x.lineWidth=.0011;x.globalAlpha=1-r/.35;for(const a of[-1,1])for(const q of[.2,.7]){const c=[X+a*.0110,.0010-q*.004],l=.004+.012*Math.min(1,r*6);x.beginPath();x.moveTo(c[0]+a*.004,c[1]-.002);x.lineTo(c[0]+a*l,c[1]-l*q);x.stroke();}x.globalAlpha=1;}});
  Q.done();
  // a hand tries it
  const i=sm(491.75,Tp-.06,t),o=sm(493.35,494.0,t),pr=.0035*Math.exp(-(((t-Tp-.05)/.09)**2))+.0018*sm(Tp,Tp+.1,t)*(1-sm(493.2,493.4,t));Hn.visible=i>0&&o<1;const w=lp([X1+.34,.10,.16],[X1+.181-pr,.024,-.004],i);Hn.set(lp(w,[X1+.36,.12,.20],o),[-.985,-.06,-.19],[-.05,.95,.30]);
  return{...LOOK,focus:.64};}};}
export const make=(env,b)=>({"45":section,"81":grow,"82":pins})[b.shot](env,b);
