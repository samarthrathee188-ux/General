// The great room of the second pyramid: x east (the west wall is x=0), z south (the south wall is z=2.5), y up. 14.1 by 5 m, walls 5.2 m, ridge 7.2 m.
// Standing in it and looking into the south-west corner: his line on the left (south wall), the Arabic on the right (west wall).
import {THREE,PI,V,clamp,lerp,noise,rng,mesh,group} from "/kit.js";
import {ell,cone,box,half,tube,field,skinOf,lin,mix} from "/film/clay.js";
import {candle} from "/film/folk1818.js";
import {cam} from "/film/cams.js";
export const L=14.1,HZ=2.5,WH=5.2,RH=7.2,HI=2.9;
export const sm=(a,b,t)=>{const u=clamp((t-a)/(b-a));return u*u*(3-2*u);};
export const flick=(t,p=0)=>1+.05*Math.sin(9*t+p)+.03*Math.sin(23*t+p*2);
export const cnv=(w,h)=>{const c=document.createElement("canvas");c.width=w;c.height=h;return[c,c.getContext("2d",{willReadFrequently:true})];};
export const image=u=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=()=>no(new Error("no picture "+u));i.src=u;});
const tx=(c,srgb=1)=>{const t=new THREE.CanvasTexture(c);if(srgb)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t;};
// where things stand on the walls, in metres
export const AR={z:1.0,y:1.55,w:1.6,h:.42};           // the Arabic, west wall; its left end is z 1.8, its right end z .2
export const LN={x:2.35,y:1.66,w:2.9};                 // his line, south wall; its left end is x 3.8
// the camera: exactly there, with a breath of a thousandth
export function aim(p,l,fov,t=0,br=.0008){const d=Math.hypot(p[0]-l[0],p[1]-l[1],p[2]-l[2]);cam.near=.03;cam.position.set(p[0]+noise(t*.35,3)*br*d,p[1]+noise(t*.31,7)*br*d,p[2]+noise(t*.33,5)*br*d);cam.up.set(0,1,0);cam.fov=fov;cam.lookAt(l[0],l[1],l[2]);cam.updateProjectionMatrix();cam.updateMatrixWorld();return d;}
export const px=v=>{const p=V(...v).project(cam);return[(p.x*.5+.5)*1920,(.5-p.y*.5)*1080];};
// ---- plaster: soft mottling, hairline cracks that branch, places where it has come off, crumbs. Colour and height, drawn once. w h in metres, k pixels a metre
export function plaster(w,h,k,o={}){const W=Math.round(w*k),H=Math.round(h*k),R=rng(o.seed||1),[c,x]=cnv(W,H),[b,y]=cnv(W>>1,H>>1),S=o.seed||1;
 {const n=Math.min(1,420/Math.max(W,H)),a=Math.ceil(W*n),e=Math.ceil(H*n),[q,z]=cnv(a,e),im=z.createImageData(a,e),[qb,zb]=cnv(a,e),ib=zb.createImageData(a,e),C0=[201,183,154],C1=[176,154,122],C2=[218,205,180];for(let j=0;j<e;j++)for(let i=0;i<a;i++){const X=i/a*w,Y=j/e*h,f=.5+.5*(noise(X*1.1+S,Y*1.3)*.5+noise(X*3.1,Y*3.4+S)*.3+noise(X*9+S,Y*9)*.2),g=.5+.5*noise(X*.7,Y*2.4+S*3),d=.5+.5*noise(X*23,Y*23+S);const u=clamp((f-.36)*2.6),v=clamp((g-.5)*2),I=(j*a+i)*4;for(let m=0;m<3;m++)im.data[I+m]=lerp(lerp(C1[m],C0[m],u),C2[m],v*.45)*(.955+.08*d);im.data[I+3]=255;const bb=128+44*(f-.5)+18*(d-.5);ib.data[I]=ib.data[I+1]=ib.data[I+2]=bb;ib.data[I+3]=255;}z.putImageData(im,0,0);zb.putImageData(ib,0,0);x.imageSmoothingQuality=y.imageSmoothingQuality="high";x.drawImage(q,0,0,W,H);y.drawImage(qb,0,0,W>>1,H>>1);}
 y.save();y.scale(k/2,k/2);x.save();x.scale(k,k);const N=(o.dens||1)*w*h;
 // specks and trowel marks
 for(let i=0;i<N*150;i++){const X=R()*w,Y=R()*h,r=.0012+R()*R()*.006,q=R()<.6;x.fillStyle=q?`rgba(92,72,48,${.10+.22*R()})`:`rgba(238,228,206,${.10+.25*R()})`;x.beginPath();x.ellipse(X,Y,r*(1+R()),r,R()*3,0,7);x.fill();if(i%3===0){y.fillStyle=q?"rgba(0,0,0,.35)":"rgba(255,255,255,.3)";y.beginPath();y.ellipse(X,Y,r*1.4,r,R()*3,0,7);y.fill();}}
 for(let i=0;i<N*9;i++){const X=R()*w,Y=R()*h,l=.08+R()*.35,a=(R()-.5)*.7;x.strokeStyle=R()<.5?"rgba(120,98,68,.10)":"rgba(240,230,208,.12)";x.lineWidth=.002+R()*.010;x.beginPath();x.moveTo(X,Y);x.quadraticCurveTo(X+l*.5,Y+l*a*.5-.01,X+l,Y+l*a);x.stroke();y.strokeStyle=R()<.5?"rgba(0,0,0,.14)":"rgba(255,255,255,.14)";y.lineWidth=.003+R()*.008;y.beginPath();y.moveTo(X,Y);y.lineTo(X+l,Y+l*a);y.stroke();}
 // plaster that has come off: the darker stone under it, a light lip above, a shadow below
 const blob=(X,Y,r,sq=.6)=>{const P=[],n=26,ph=R()*9;for(let i=0;i<n;i++){const a=i/n*6.283,q=r*(.62+.55*(.5+.5*noise(Math.cos(a)*1.9+ph,Math.sin(a)*1.9+ph*2))+.18*R());P.push([X+Math.cos(a)*q,Y+Math.sin(a)*q*sq]);}return P;},path=(g,P)=>{g.beginPath();P.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.closePath();};
 for(let i=0;i<N*(o.off??.55);i++){let X=R()*w,Y=R()*h,r=.03+R()*R()*.16;if(o.keep&&o.keep(X,Y,r))continue;const P=blob(X,Y,r,.35+.4*R());x.fillStyle="rgba(250,242,222,.55)";x.save();x.translate(0,.0035);path(x,P);x.fill();x.restore();path(x,P);x.fillStyle="#9C8767";x.fill();x.save();path(x,P);x.clip();for(let j=0;j<60;j++){x.fillStyle=R()<.5?"rgba(70,54,36,.20)":"rgba(196,176,142,.22)";const q=.003+R()*.016;x.beginPath();x.ellipse(X+(R()-.5)*2*r,Y+(R()-.5)*2*r,q*1.6,q,R()*3,0,7);x.fill();}x.strokeStyle="rgba(52,38,24,.55)";x.lineWidth=.006;path(x,P);x.stroke();x.restore();path(y,P);y.fillStyle="rgba(58,58,58,.85)";y.fill();}
 // hairline cracks
 const crack=(X,Y,a,l,wd)=>{const P=[[X,Y]];let s=0;while(s<l){const d=.018+R()*.030;a+=(R()-.5)*.75;X+=Math.cos(a)*d;Y+=Math.sin(a)*d;P.push([X,Y]);s+=d;if(wd>.0011&&R()<.10)crack(X,Y,a+(R()<.5?-1:1)*(.6+R()*.6),l*.35*R()+.05,wd*.6);}const go=(g,c,W_,dy=0)=>{g.strokeStyle=c;g.lineWidth=W_;g.lineJoin="round";g.beginPath();P.forEach((p,i)=>i?g.lineTo(p[0],p[1]+dy):g.moveTo(p[0],p[1]+dy));g.stroke();};go(x,"rgba(246,236,214,.40)",wd*1.3,wd*1.1);go(x,"rgba(58,42,26,.78)",wd);go(y,"rgba(0,0,0,.8)",wd*2.2);};
 for(let i=0;i<N*(o.cracks??.8);i++)crack(R()*w,R()*h,R()*6.283,.25+R()*R()*1.5,.0010+R()*.0014);
 // damp and hands: large, faint, lower down more of it
 for(let i=0;i<N*.7;i++){const X=R()*w,Y=h*(.35+.65*R()),r=.15+R()*.5,g=x.createRadialGradient(X,Y,0,X,Y,r);g.addColorStop(0,"rgba(104,80,50,.10)");g.addColorStop(1,"rgba(104,80,50,0)");x.fillStyle=g;x.fillRect(X-r,Y-r,2*r,2*r);}
 o.draw?.(x,y,R);x.restore();y.restore();return{map:tx(c),bump:tx(b,0),c};}
export function plasterMat(P,o={}){const m=new THREE.MeshStandardMaterial({map:P.map,bumpMap:P.bump,bumpScale:o.bump??3.2,roughness:.92,color:o.c||"#FFFFFF"});m.userData.kind="lime";return m;}
// ---- the writing that Belzoni printed, as it is: only its edge is uneven, as on a wall, and the last word is blotted. Returns a canvas with ink in it. gone: 0 whole .. 1 only flecks
let ARC=null;async function arabicAlpha(){if(ARC)return ARC;const im=await image("/film/wall-arabic.png"),w=1640,h=Math.round(1640*716/2735),[c,x]=cnv(w,h);x.drawImage(im,0,0,w,h);const d=x.getImageData(0,0,w,h),a=new Float32Array(w*h);for(let i=0;i<w*h;i++)a[i]=1-d.data[i*4]/255;return ARC={a,w,h};}
export async function arabicInk(o={}){const{a,w,h}=await arabicAlpha(),[c,x]=cnv(w,h),q=x.createImageData(w,h),g=o.gone||0,R=rng(4),C=o.c||(g?[126,110,86]:[42,33,29]),bl=[];
 for(let j=0;j<h;j++)for(let i=0;i<w;i++){const k=j*w+i;let v=a[k];if(v>.01||g){const n1=noise(i*.045,j*.045),n2=noise(i*.17,j*.17+7),n3=noise(i*.5,j*.5+3);v=clamp(v*1.5-.30-.10*n2)*(.90+.10*n1-.10*clamp(n2*1.6-.5))*(1-.35*clamp(n3*2-1.1));
   if(g){// what is left: islands of paler flecks, no letter whole
    const m=noise(i*.020+3,j*.028+9)*.55+noise(i*.075,j*.075+21)*.45,f=noise(i*.24+5,j*.24);v=a[k]*clamp((m-.10)*5)*clamp((f+.28)*3)*.62;v=Math.max(v,.16*clamp((noise(i*.012,j*.020+4)-.05)*2)*clamp((f)*2)*(j>h*.03&&j<h*.95?1:0));}}
  q.data[k*4]=C[0];q.data[k*4+1]=C[1];q.data[k*4+2]=C[2];q.data[k*4+3]=clamp(v)*255*(o.a??.93);}
 x.putImageData(q,0,0);
 // the last word, at the left of the last line, so blotted that it can hardly be seen (N78)
 if(!g){x.globalCompositeOperation="source-atop";const G=x.createLinearGradient(0,0,w*.19,0);G.addColorStop(0,"rgba(150,130,102,.62)");G.addColorStop(.75,"rgba(150,130,102,.42)");G.addColorStop(1,"rgba(150,130,102,0)");x.fillStyle=G;x.fillRect(0,h*.45,w*.19,h*.55);x.globalCompositeOperation="source-over";for(let i=0;i<26;i++){const X=w*(.01+.16*R()),Y=h*(.50+.34*R()),r=6+R()*22,q=x.createRadialGradient(X,Y,0,X,Y,r);q.addColorStop(0,"rgba(70,56,42,.16)");q.addColorStop(1,"rgba(70,56,42,0)");x.fillStyle=q;x.fillRect(X-r,Y-r,2*r,2*r);}}
 return c;}
// our light on a word: warm plaster round dark letters. b: [x0,y0,x1,y1] in pixels of the picture (2735 by 716)
export async function wordLight(D,b,o={}){const{a,w,h}=await arabicAlpha(),s=2735/w,p=o.pad||34,X0=b[0]-p,Y0=b[1]-p,X1=b[2]+p,Y1=b[3]+p,W=Math.round((X1-X0)/s),H=Math.round((Y1-Y0)/s),[c,x]=cnv(W,H),d=x.createImageData(W,H),C=lin(o.c||"#FFD9A0");for(let j=0;j<H;j++)for(let i=0;i<W;i++){const u=Math.min(i,W-1-i)/(p/s),v=Math.min(j,H-1-j)/(p/s),e=clamp(u)*clamp(v),k=Math.round(j+Y0/s)*w+Math.round(i+X0/s),l=a[k]||0,f=e*e*(3-2*e)*(1-.93*clamp(l*1.6));for(let m=0;m<3;m++)d.data[(j*W+i)*4+m]=255*Math.pow(C[m]*f,1/2.2);d.data[(j*W+i)*4+3]=255;}x.putImageData(d,0,0);
 const m=new THREE.MeshBasicMaterial({map:tx(c),transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false}),K=AR.w/2735,q=mesh(D,new THREE.PlaneGeometry((X1-X0)*K,(Y1-Y0)*K),m,.0035,AR.y+AR.h/2-(Y0+Y1)/2*K,AR.z+AR.w/2-(X0+X1)/2*K);q.rotation.y=PI/2;q.castShadow=q.receiveShadow=false;q.renderOrder=3;return q;}
export const WORD={mohammed:[1724,40,1936,179],cutter:[1247,33,1504,249],othman:[2428,490,2698,662]}; // sources.md, "The Arabic of N106"
// ---- his line, traced from the photograph of 2007 and set square; the thin frame is drawn along its points. Pixels of the tracing: 2639 by 349, the frame 2400 wide
export async function lineInk(k=1){const im=await image("/film/room-line.png"),[c,x]=cnv(2639*k,349*k);x.scale(k,k);x.drawImage(im,0,0);const d=x.getImageData(0,0,c.width,c.height);for(let i=0;i<d.data.length;i+=4){d.data[i]=30;d.data[i+1]=26;d.data[i+2]=23;}x.putImageData(d,0,0);const R=rng(6),F=[[[132,107],[400,110],[693,118],[1200,116],[1649,109],[2080,100],[2507,95]],[[2507,95],[2512,170],[2518,247]],[[2518,247],[2111,259],[1700,268],[1319,272],[989,270],[640,260],[330,249],[107,243]],[[107,243],[118,180],[132,107]]];x.strokeStyle="rgba(30,26,23,.86)";x.lineCap="round";for(const P of F){const C=new THREE.CatmullRomCurve3(P.map(p=>V(p[0],p[1],0))).getPoints(220);for(let i=1;i<C.length;i++){if(R()<.05)continue;x.lineWidth=2.6+1.8*noise(i*.21,P[0][0]);x.beginPath();x.moveTo(C[i-1].x,C[i-1].y);x.lineTo(C[i].x,C[i].y+(R()-.5)*1.2);x.stroke();}}return c;}
// names that are no letters: loops and strokes. n of them, in metres; free(x,y,l,h) says where one may stand
export function scrawls(x,R,n,box_,free,o={}){for(let i=0;i<n;i++){const h=.035+R()*R()*.13,l=h*(2.2+R()*4.2),X=lerp(box_[0],box_[2]-l,R()),Y=lerp(box_[1]+h,box_[3],R());if(!free(X,Y-h,l,h))continue;const a=(R()-.5)*.24,q=R(),col=q<.62?[34,28,24]:q<.82?[232,224,206]:[112,88,60],al=(q<.62?.50:.55)+.35*R();x.save();x.translate(X,Y);x.rotate(a);x.strokeStyle=`rgba(${col},${al})`;x.lineWidth=h*(.055+.07*R());x.lineCap=x.lineJoin="round";const N=3+Math.floor(R()*8),w=l/N,sl=(R()-.3)*.5;for(let j=0;j<N;j++){const u=j*w,tall=j===0||R()<.24,H=h*(tall?1:.52),z=(p,q)=>[u+p*w+q*H*sl,-q*H];x.beginPath();const k=Math.floor(R()*6);
   if(k===0){x.moveTo(...z(.1,0));x.lineTo(...z(.12,1));x.quadraticCurveTo(...z(.95,.95),...z(.85,.5));x.quadraticCurveTo(...z(.7,.05),...z(.15,.12));}
   else if(k===1){x.moveTo(...z(.85,.85));x.bezierCurveTo(...z(.1,1.1),...z(-.05,.1),...z(.45,0));x.quadraticCurveTo(...z(.9,.05),...z(.95,.35));}
   else if(k===2){x.moveTo(...z(.05,0));x.lineTo(...z(.15,.9));x.quadraticCurveTo(...z(.55,1.1),...z(.55,.4));x.lineTo(...z(.58,0));}
   else if(k===3){x.moveTo(...z(.3,1));x.lineTo(...z(.35,0));x.moveTo(...z(.05,.62));x.lineTo(...z(.75,.7));}
   else if(k===4){x.moveTo(...z(.1,.8));x.quadraticCurveTo(...z(.3,-.2),...z(.6,.1));x.quadraticCurveTo(...z(.85,.4),...z(.8,.9));x.lineTo(...z(.9,-.4));}
   else{x.ellipse(...z(.45,.5),w*.36,H*.46,sl*.5,0,6.6);if(R()<.4){x.moveTo(...z(.8,.6));x.lineTo(...z(.95,.0));}}
   x.stroke();}
  if(R()<.35){x.beginPath();x.moveTo(-.01,h*.22);x.quadraticCurveTo(l*.5,h*(.1+.3*R()),l*(.8+.3*R()),h*.18);x.stroke();}x.restore();}}
// ---- the room. o: west "arabic" | "gone" | "bare"; south "none" | "line" | "scrawls"; k pixels a metre on the two walls that are read; coffin, lid, slabs
const stoneMat=(c,r=.85,kind="lime")=>{const m=new THREE.MeshStandardMaterial({color:c,roughness:r});m.userData.kind=kind;return m;};
export const RED=()=>{const m=new THREE.MeshPhysicalMaterial({vertexColors:true,color:"#FFFFFF",roughness:.18,clearcoat:.55,clearcoatRoughness:.10,specularIntensity:.75});m.userData.kind="polish";m.userData.plain=1;return m;};
// red granite: pink feldspar, black mica, grey quartz, grains of 4 to 8 mm. For canvases
export function graniteTex(seed=3,n=1024,o={}){const[c,x]=cnv(n,n),R=rng(seed),s=n/1024;x.fillStyle=o.c||"#7E3E31";x.fillRect(0,0,n,n);for(let i=0;i<9000;i++){const X=R()*n,Y=R()*n,r=(2.5+R()*6.5)*s,q=R(),C=q<.40?`rgba(168,92,72,${.35+.45*R()})`:q<.62?`rgba(30,22,22,${.5+.4*R()})`:q<.80?`rgba(196,140,116,${.25+.4*R()})`:`rgba(104,48,38,${.4+.4*R()})`;x.fillStyle=C;const m=3+Math.floor(R()*4),a0=R()*6.3;for(const[dx,dy]of[[0,0],[n,0],[-n,0],[0,n],[0,-n]]){if(X+dx<-20||X+dx>n+20||Y+dy<-20||Y+dy>n+20)continue;x.beginPath();for(let j=0;j<m;j++){const a=a0+j/m*6.283,e=r*(.7+.5*((j*7919%11)/11));j?x.lineTo(X+dx+Math.cos(a)*e,Y+dy+Math.sin(a)*e):x.moveTo(X+dx+Math.cos(a)*e,Y+dy+Math.sin(a)*e);}x.fill();}}
 const t=tx(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;return t;}
export const redMat=(o={})=>{const m=new THREE.MeshPhysicalMaterial({map:graniteTex(3),color:o.c||"#FFFFFF",roughness:o.r??.20,clearcoat:o.cc??.5,clearcoatRoughness:.12,specularIntensity:.8});m.userData.plain=1;return m;};
// a box with its texture laid in metres, edges broken by e
export function block(w,h,d,e=.004,f=2.6){const s=new THREE.Shape();s.moveTo(-w/2+e,-d/2+e);s.lineTo(w/2-e,-d/2+e);s.lineTo(w/2-e,d/2-e);s.lineTo(-w/2+e,d/2-e);s.closePath();const g=new THREE.ExtrudeGeometry(s,{depth:h-2*e,bevelEnabled:true,bevelThickness:e,bevelSize:e,bevelSegments:2,curveSegments:1});g.rotateX(-PI/2);g.translate(0,-h/2+e,0);const p=g.attributes.position,n=g.attributes.normal,u=g.attributes.uv;for(let i=0;i<p.count;i++){const a=Math.abs(n.getX(i)),b=Math.abs(n.getY(i)),c=Math.abs(n.getZ(i)),X=p.getX(i),Y=p.getY(i),Z=p.getZ(i);b>=a&&b>=c?u.setXY(i,X*f,Z*f):a>=c?u.setXY(i,Z*f,Y*f+.37):u.setXY(i,X*f,Y*f+.71);}return g;}
export const COF={x:3.55,z:-.55,w:1.07,l:2.60,d:.78,wall:.19}; // the coffin in the floor: middle, outside width (x) and length (z), depth
export async function room(D,o={}){const K=o.k||700,G=group(D),R=rng(12),wall=(w,h,k,s,p,ry,opt)=>{const P=plaster(w,h,k,{seed:s,...opt}),q=mesh(G,new THREE.PlaneGeometry(w,h,o.seg||1,1),plasterMat(P),...p);q.rotation.y=ry;q.castShadow=false;return q;};
 const u2=1.72;// the camera's height, for the writing
 if(o.west!==null){const ink=o.west==="bare"?null:await arabicInk({gone:o.west==="gone"?1:0});const near=(X,Y,r)=>{const z=HZ-X,y=HI-Y;return Math.abs(z-AR.z)<AR.w/2+.10+r&&Math.abs(y-AR.y)<AR.h/2+.10+r;};
  // seen from inside, left is south: canvas x runs from z=2.5 to z=-2.5
  o.W=wall(2*HZ,HI,K,21,[0,HI/2,0],PI/2,{keep:near,off:.42,draw:(x,y)=>{if(!ink)return;const X=HZ-(AR.z+AR.w/2),Y=HI-(AR.y+AR.h/2);x.drawImage(ink,X,Y,AR.w,AR.w*716/2735);y.globalAlpha=.25;y.drawImage(ink,X,Y,AR.w,AR.w*716/2735);y.globalAlpha=1;}});
  wall(2*HZ,RH-HI,140,22,[0,(HI+RH)/2,0],PI/2,{cracks:.3});}
 if(o.south!==null){const X0=5.6,line=o.south==="line"||o.south==="scrawls"?await lineInk(1):null,nearL=(X,Y,r)=>{const x=X0-X,y=HI-Y;return Math.abs(x-LN.x)<LN.w/2+.05+r&&Math.abs(y-LN.y)<.13+r;};
  // seen from inside, left is east: canvas x runs from x=X0 to x=0
  o.S=wall(X0,HI,K,31,[X0/2,HI/2,HZ],PI,{keep:nearL,off:.45,draw:(x,y,R)=>{if(!line)return;const k=LN.w/2400,X=X0-(LN.x+LN.w/2)-119*k,Y=HI-LN.y-181*k;
    if(o.south==="scrawls"){const q=rng(77);scrawls(x,q,o.n||330,[.05,.55,5.55,2.75],(a,b,l,h)=>!(a<X+2540*k+.05&&a+l>X+80*k-.05&&b<Y+290*k+.05&&b+h>Y+80*k-.05));}
    // plaster flakes along the lower edge of the frame
    for(let i=0;i<46;i++){const u=.12+.86*R(),a=X+(119+2400*u)*k,b=Y+(262+R()*26)*k;x.fillStyle=`rgba(150,120,84,${.35+.35*R()})`;x.beginPath();x.ellipse(a,b,.012+R()*.05,.004+R()*.008,(R()-.5)*.2,0,7);x.fill();}
    x.drawImage(line,X,Y,2639*k,349*k);}});
  wall(X0,WH-HI,140,32,[X0/2,(HI+WH)/2,HZ],PI,{cracks:.3});if(o.far!==0)wall(L-X0,WH,150,33,[X0+(L-X0)/2,WH/2,HZ],PI);}
 if(o.north!==0&&o.far!==0){const n=wall(L,WH,150,41,[L/2,WH/2,-HZ],0);}
 if(o.far!==0)wall(2*HZ,RH,140,51,[L,RH/2,0],-PI/2);
 // the roof: great slabs that lean against each other
 if(o.roof!==0){const sl=Math.hypot(HZ,RH-WH),a=Math.atan2(RH-WH,HZ);for(const s of[-1,1])for(let i=0,x=0;x<L;i++){const w=Math.min(L-x,1.35+R()*.5),m=stoneMat("#BFAE90",.92);m.color.multiplyScalar(.82+.22*R());const q=mesh(G,new THREE.BoxGeometry(w-.012,.2,sl+.1),m,x+w/2,(WH+RH)/2+.10+R()*.012,s*HZ/2);q.rotation.x=s*a;x+=w;}}
 // the floor: slabs of limestone and granite, joints of a finger's breadth; along the north side they have been pulled up
 if(o.floor!==0){const C=COF,hx0=C.x-C.w/2-.30,hx1=C.x+C.w/2+.30,hz0=C.z-C.l/2-.30,hz1=C.z+C.l/2+.30;let x=0,i=0;const cols=[];while(x<L-.01){let w=.72+R()*.45;if(x<hx0&&x+w>hx0-.35)w=hx0-x;else if(Math.abs(x-hx0)<.01)w=hx1-hx0;w=Math.min(w,L-x);cols.push([x,w]);x+=w;}
  for(const[x0,w]of cols){let z=-HZ;while(z<HZ-.01){const inC=Math.abs(x0-hx0)<.01;let l=.7+R()*.8;if(inC&&z<hz0&&z+l>hz0-.3)l=hz0-z;else if(inC&&Math.abs(z-hz0)<.01){z=hz1;continue;}l=Math.min(l,HZ-z);const gr=R()<.4,m=stoneMat(gr?"#6E6A64":"#9A8C72",gr?.62:.86,gr?"granite":"lime");m.color.multiplyScalar(.72+.38*R());const pulled=o.pulled!==0&&z<-1.3&&x0>5&&x0<11;const q=mesh(G,new THREE.BoxGeometry(w-.010,.16,l-.010),m,x0+w/2,-.08-(pulled?.20+.1*R():R()*.004),z+l/2);if(pulled){q.rotation.set((R()-.5)*.3,(R()-.5)*.4,(R()-.5)*.25);}else q.rotation.set((R()-.5)*.003,0,(R()-.5)*.003);q.castShadow=pulled;z+=l;}}
  const u=mesh(G,new THREE.BoxGeometry(L,.1,5),stoneMat("#2A241C",1),L/2,-.95,0);u.castShadow=false;}
 return G;}
// ---- the coffin: red, polished, let into the floor in a frame of granite blocks, its rim level with the floor. lid: pushed aside, half off, resting on the rim
export function coffin(D,o={}){const C=COF,G=group(D,C.x,0,C.z),m=redMat(),R=rng(8),dk=redMat({r:.45,cc:.1,c:"#B8A8A0"});const w=C.w/2,l=C.l/2,t=C.wall;
 for(const s of[-1,1]){mesh(G,block(t,C.d,C.l),m,s*(w-t/2),-C.d/2,0);mesh(G,block(C.w-2*t-.0005,C.d,t),m,0,-C.d/2+.0002,s*(l-t/2));}mesh(G,block(C.w,.2,C.l),dk,0,-C.d-.0,0);
 for(const s of[-1,1]){let z=-l-.30;while(z<l+.29){const q=Math.min(.5+R()*.35,l+.30-z);const k=stoneMat("#6A655E",.6,"granite");k.color.multiplyScalar(.8+.3*R());mesh(G,block(.292,.3,q-.006,.005),k,s*(w+.150),-.151-R()*.003,z+q/2);z+=q;}for(const c of[-1,1]){const k=stoneMat("#6A655E",.6,"granite");k.color.multiplyScalar(.8+.3*R());mesh(G,block(C.w/2-.004,.3,.292,.005),k,c*C.w/4,-.151-R()*.003,s*(l+.150));}}
 G.mat=m;G.dk=dk;return G;}
export const LID={w:1.10,h:.20,l:2.62};
// earth and rubble in it, to a hand's breadth under the rim; one pale curved thing among it
export function rubbish(G,o={}){const R=rng(19),C=COF,w=C.w-2*C.wall,l=C.l-2*C.wall,g=new THREE.PlaneGeometry(w,l,60,130);g.rotateX(-PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);p.setY(i,.10*noise(x*3,z*2.2+3)+.03*noise(x*11,z*11)+.012*noise(x*34,z*34));}g.computeVertexNormals();const e=stoneMat("#6A5640",1,"sand"),y0=o.y??-.34;mesh(G,g,e,0,y0,0);const hy=(x,z)=>y0+.10*noise(x*3,z*2.2+3)+.03*noise(x*11,z*11);
 const st=[0,1,2].map(i=>{const q=new THREE.IcosahedronGeometry(1,1),a=q.attributes.position;for(let j=0;j<a.count;j++){const v=V(a.getX(j),a.getY(j),a.getZ(j)),n=1+.45*noise(v.x*1.6+i*7,v.y*1.6,v.z*1.6);a.setXYZ(j,v.x*n,v.y*n*.72,v.z*n);}q.computeVertexNormals();return q;}),sm_=stoneMat("#8A7658",1,"rough");for(let i=0;i<(o.n||90);i++){const x=(R()-.5)*w*.94,z=(R()-.5)*l*.96,r=.009+R()*R()*.040,q=mesh(G,st[i%3],sm_,x,hy(x,z)+r*.25,z);q.scale.setScalar(r);q.rotation.set(R()*6,R()*6,R()*6);}
 if(o.bone!==0){const b=o.bone||[.10,.35],y=hy(...b),q=mesh(G,skinOf(field([{k:.004,s:[tube([[-.035,0,0],[-.012,.012,.004],[.014,.012,.002],[.036,.002,-.004]],[.0085,.0062,.0062,.0090],{k:.006}),ell([.038,.002,-.010],[.010,.008,.009],{k:.006}),ell([.040,.002,.006],[.009,.008,.008],{k:.006})]}]),{cell:.0022}),new THREE.MeshStandardMaterial({color:"#C9B994",roughness:.7}),b[0],y+.012,b[1]);q.rotation.y=.7;q.scale.setScalar(1.15);G.bone=q;}
 G.hy=hy;return G;}
// ---- four candles stuck together in one hand. Their light is one light with one shadow
export function bundle(D,n=4,o={}){const G=group(D),P=n===1?[[0,0]]:n===4?[[-.012,-.010],[.012,-.012],[.002,.012],[.024,.010]]:[[-.012,0],[.012,0]];G.C=P.map(([x,z],i)=>{const h=(o.h||.17)-[0,.022,.010,.034][i%4],c=candle(G,{h,r:o.r||.0105,seed:4+i,fh:o.fh||.036,k:o.fk||2.6,foot:0});c.position.set(x,0,z);return c;});
 const l=new THREE.PointLight(o.c||"#FFCE9A",o.I??2,o.d||12,o.decay||1.6);if(o.shadow!==0){l.castShadow=true;l.shadow.mapSize.set(o.map||1024,o.map||1024);l.shadow.bias=-.0008;l.shadow.normalBias=.006;l.shadow.radius=4;l.shadow.camera.near=.02;l.shadow.camera.far=o.d||12;}l.position.set(o.lx||0,(o.h||.17)+.035,o.lz||0);G.add(l);G.l=l;G.I=o.I??2;
 G.go=(t,k=1,lean=0)=>{l.intensity=G.I*flick(t)*k;G.C.forEach((c,i)=>{const f=c.flame;f.scale.set(1+.05*Math.sin(t*11+i*2),1+.09*Math.sin(t*8.3+i*1.7)+.05*Math.sin(t*19+i),1);f.rotation.z=lean+.05*Math.sin(t*5.1+i*2.3);f.visible=k>.02;});};return G;}
// smoke that hangs: soft, few, slow
export {V,clamp,lerp,noise,rng,mesh,group,THREE,PI,cam};
