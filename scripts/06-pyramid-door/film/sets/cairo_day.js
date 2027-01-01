// Cairo, the winter of 1817 to 1818: Belzoni reads the newspapers. 9: his two hands smooth a sheet out; 10: his finger looks for his name and ends in the white; 11: the hand shuts on the page; 12: three taps on other names; 13: a purse falls on them.
import * as K from "/film/books_kit.js";
import {THREE,PI,V,clamp,lerp,noise,rng,mesh,group,POSE,blendPose,hisHand,io,hump,POINT,hisArm,latticeSun,motes,purse} from "/film/cairo_kit.js";
import {track,tracks,at,sprung} from "/film/rig.js";
import {arms} from "/film/crew.js";
import {HANDS} from "/film/knees.js";
import {HIT} from "/film/hits.js";
const PW=.60,PH=.44,PX=5400,CX=[-.222,-.075,.073,.221],CW=.130; // the sheet; the middle of each column
// ---- nine line engravings. u: across -.5 to .5 (times the height), v: 0 at the foot to 1
const L_=(...p)=>p,ST=[
 // a king sitting on his block, from the front
 {l:[L_([-.24,0],[-.24,.50],[-.20,.72],[-.10,.76],[-.13,.94],[0,1],[.13,.94],[.10,.76],[.20,.72],[.24,.50],[.24,0],[-.24,0]),L_([-.10,.76],[-.14,.66],[-.09,.84],[-.07,.90],[.07,.90],[.09,.84],[.14,.66],[.10,.76]),L_([-.14,.02],[-.15,.42],[-.02,.43],[-.03,.02]),L_([.14,.02],[.15,.42],[.02,.43],[.03,.02]),L_([-.24,.50],[-.15,.44]),L_([.24,.50],[.15,.44]),L_([-.03,.80],[.03,.80]),L_([-.015,.76],[0,.68],[.015,.76])],sh:[[-.24,0,-.15,.5],[.03,.02,.14,.42],[.08,.5,.22,.72]]},
 // a colossal head
 {l:[L_([-.30,0],[-.34,.30],[-.22,.36],[-.24,.70],[-.16,.92],[0,1],[.16,.92],[.24,.70],[.22,.36],[.34,.30],[.30,0],[-.30,0]),L_([-.15,.38],[-.15,.66],[-.10,.82],[.10,.82],[.15,.66],[.15,.38],[.06,.27],[-.06,.27],[-.15,.38]),L_([-.11,.62],[-.07,.645],[-.03,.62]),L_([.11,.62],[.07,.645],[.03,.62]),L_([0,.62],[-.025,.49],[.025,.49]),L_([-.05,.41],[0,.425],[.05,.41],[0,.39],[-.05,.41])],sh:[[.05,.28,.15,.8],[.16,.36,.23,.9],[-.3,0,.3,.16]]},
 // one who stands, with a tall crown
 {l:[L_([-.13,0],[-.10,.40],[-.15,.60],[-.14,.70],[-.05,.73],[-.06,.82],[-.045,.99],[.045,.99],[.06,.82],[.05,.73],[.14,.70],[.15,.60],[.10,.40],[.13,0],[-.13,0]),L_([-.02,0],[0,.36],[.03,0]),L_([-.10,.44],[.10,.44]),L_([-.09,.66],[-.09,.44]),L_([.09,.66],[.09,.44]),L_([-.10,.44],[-.03,.30],[.03,.30],[.10,.44])],sh:[[.03,0,.12,.4],[.04,.45,.10,.7]]},
 // a sphinx that lies
 {w:1.7,l:[L_([-.50,0],[-.50,.16],[-.20,.20],[-.17,.44],[-.22,.62],[-.16,.84],[-.04,.90],[.06,.80],[.10,.50],[.34,.48],[.48,.34],[.50,0],[-.50,0]),L_([-.18,.44],[-.11,.50],[-.02,.44]),L_([-.16,.68],[-.11,.69]),L_([.10,.50],[.12,.16],[.28,.06]),L_([.34,.48],[.30,.20],[.50,.10])],sh:[[-.04,.2,.1,.8],[.3,0,.48,.34]]},
 // the lid of a coffin
 {l:[L_([-.13,0],[-.19,.20],[-.20,.66],[-.14,.76],[-.13,.94],[0,1],[.13,.94],[.14,.76],[.20,.66],[.19,.20],[.13,0],[-.13,0]),L_([-.07,.80],[-.06,.90],[.06,.90],[.07,.80],[0,.74],[-.07,.80]),L_([-.16,.56],[.10,.64]),L_([.16,.56],[-.10,.64]),L_([-.04,.08],[-.05,.50]),L_([.04,.08],[.05,.50]),L_([-.12,.32],[.12,.32]),L_([-.12,.20],[.12,.20])],sh:[[.05,.05,.17,.62]]},
 // an obelisk
 {l:[L_([-.13,0],[-.13,.06],[-.09,.06],[-.060,.90],[0,1],[.060,.90],[.09,.06],[.13,.06],[.13,0],[-.13,0]),L_([-.060,.90],[.060,.90]),L_([0,.84],[0,.10]),L_([-.03,.74],[.03,.76]),L_([-.03,.60],[.035,.60]),L_([-.03,.46],[.03,.49]),L_([-.035,.32],[.035,.31]),L_([-.04,.18],[.04,.20])],sh:[[.03,.06,.075,.9]]},
 // a lioness with a disc
 {l:[L_([-.20,0],[-.20,.46],[-.17,.64],[-.09,.68],[-.11,.80],[-.07,.88],[.07,.88],[.11,.80],[.09,.68],[.17,.64],[.20,.46],[.20,0],[-.20,0]),L_([.10,.92],[.06,1],[-.06,1],[-.10,.92],[-.06,.86]),L_([-.04,.74],[0,.71],[.04,.74]),L_([0,.79],[0,.73]),L_([-.12,.02],[-.13,.40],[.13,.40],[.12,.02]),L_([0,.02],[0,.40])],sh:[[.02,.02,.12,.40],[.06,.44,.16,.64]]},
 // a fist as large as a man
 {w:1.3,l:[L_([-.46,.10],[-.42,.52],[-.16,.60],[.0,.66],[.30,.64],[.44,.50],[.46,.20],[.34,.06],[-.10,.04],[-.46,.10]),L_([.02,.64],[.06,.36],[.02,.06]),L_([.15,.65],[.19,.36],[.14,.06]),L_([.28,.63],[.32,.36],[.27,.06]),L_([-.16,.58],[.02,.40],[.20,.36],[.22,.24],[.0,.24])],sh:[[.3,.08,.45,.5],[-.44,.12,-.1,.28]]},
 // two who sit side by side
 {w:1.25,l:[L_([-.36,0],[-.36,.50],[-.30,.70],[-.22,.74],[-.24,.90],[-.15,.98],[-.06,.90],[-.08,.74],[0,.70],[.08,.74],[.06,.90],[.15,.98],[.24,.90],[.22,.74],[.30,.70],[.36,.50],[.36,0],[-.36,0]),L_([-.26,.02],[-.26,.42],[-.05,.42],[-.06,.02]),L_([.26,.02],[.26,.42],[.05,.42],[.06,.02]),L_([0,.02],[0,.70])],sh:[[.1,.02,.24,.42],[-.16,.02,-.07,.42]]}];
// where they stand: column, how far down (metres from the top edge), height; the line of print with a name on it is 7 mm under the foot
const AT=[[0,.088,.046],[0,.205,.042],[0,.322,.044],[1,.120,.046],[1,.262,.038],[2,.098,.046],[2,.248,.042],[3,.092,.034],[3,.205,.044]];
export const NAME=AT.map(([c,y])=>[CX[c],y+.0112-PH/2]); // on the sheet: x, z of the line under each picture
export const WHITE=[CX[3]-.004,.372-PH/2];
function paper(){const[c,x]=K.paperTex(PW*PX,PH*PX,{seed:31,c:"#DED4BC",fox:20,edge:.30}),S=PX,R=rng(6),w=c.width,h=c.height;
 // print: four columns, grey, too soft to read; white where the last one ends
 const blocks=[[0,.014,.030],[0,.108,.150],[0,.224,.268],[0,.342,.428],[1,.014,.066],[1,.140,.214],[1,.282,.428],[2,.014,.044],[2,.118,.196],[2,.268,.428],[3,.014,.050],[3,.112,.152],[3,.224,.262]];
 K.soft(x,w,h,2.3,y=>{blocks.forEach(([q,a,b],i)=>K.type(y,{X:(CX[q]-CW/2+PW/2)*S,Y:a*S+14,W:CW*S,n:Math.floor((b-a)/.0040),lh:.0040*S,z:.0031*S,seed:50+i,ink:"#3E372E",ind:1,a:.9}));y.fillStyle="#3A342C";for(const q of[-.1485,-.001,.147])y.fillRect((q+PW/2)*S,.012*S,2,.416*S);});
 AT.forEach(([q,y,H_],i)=>{const s=ST[i],cx=(CX[q]+PW/2)*S,base=y*S,hh=H_*S,wd=(s.w||1)*hh,P=([u,v])=>[cx+u*wd,base-v*hh];x.save();x.translate(cx,base);x.rotate((R()-.5)*.05);x.translate(-cx,-base);x.strokeStyle="#2A241D";x.lineJoin=x.lineCap="round";x.fillStyle="rgba(58,50,40,.10)";s.l.forEach((l,j)=>{x.lineWidth=j?3.6:5.6;x.beginPath();l.forEach((p,k)=>{const[a,b]=P(p);k?x.lineTo(a,b):x.moveTo(a,b);});if(!j){x.closePath();x.fill();}x.stroke();});
  x.lineWidth=1.7;for(const[a,b,a2,b2]of s.sh){const[x0,y0]=P([a,b]),[x1,y1]=P([a2,b2]);for(let u=y1;u<y0;u+=7.5){x.beginPath();x.moveTo(x0+R()*3,u);x.lineTo(x1-R()*3,u-5);x.stroke();}}x.strokeStyle="rgba(58,50,40,.6)";x.lineWidth=1.6;for(let k=0;k<7;k++){x.beginPath();x.moveTo(cx-wd*.62+R()*20,base+3+k*2.6);x.lineTo(cx+wd*.62-R()*20,base+3+k*2.6);x.stroke();}x.restore();
  // the line with a name: one line, heavier than the rest
  const[t,ty]=K.cnv(w,90);K.type(ty,{X:cx-CW*.40*S,Y:60,W:CW*.80*S,n:1,lh:30,z:.0042*S,seed:90+i,ink:"#2A241D",a:.95});x.filter="blur(2px)";x.drawImage(t,0,base+.0095*S-44);x.filter="none";});
 // the folds of the post bag: dirty lines
 for(const u of[.25,.5,.75]){const g=x.createLinearGradient(u*w-26,0,u*w+26,0);g.addColorStop(0,"rgba(90,70,44,0)");g.addColorStop(.5,"rgba(90,70,44,.30)");g.addColorStop(1,"rgba(90,70,44,0)");x.fillStyle=g;x.fillRect(u*w-26,0,52,h);}{const g=x.createLinearGradient(0,h/2-26,0,h/2+26);g.addColorStop(0,"rgba(90,70,44,0)");g.addColorStop(.5,"rgba(90,70,44,.32)");g.addColorStop(1,"rgba(90,70,44,0)");x.fillStyle=g;x.fillRect(0,h/2-26,w,52);}return c;}
// the crease of shot 11: it runs right through the page and stays
const cDist=(x,z)=>{const d=(z-.045)*.985+(x)*.17+.006*noise(x*14,3);return d;},creaseH=(x,z)=>.0042*Math.exp(-((cDist(x,z)/.0052)**2))-.0018*Math.exp(-(((cDist(x,z)-.011)/.008)**2))+.0024*Math.exp(-((((x+.14)*.5+(z+.05)*.86)/.006)**2))*clamp(.5+x*4);
// the sheet as a skin of its own: y(x,z) in metres, and where it is dragged to
export function sheet(D,o={}){const c=paper(),map=K.tex(c,{an:16}),G=group(D),nx=240,nz=176,g=new THREE.PlaneGeometry(PW,PH,nx,nz);g.rotateX(-PI/2);const p=g.attributes.position,q=p.array.slice(),mt=K.paperMat(map,{rep:[PW/.045,PH/.045],glow:.2,b:.5}),m=mesh(G,g,mt);m.frustumCulled=false;
 const fold=(x,z)=>.0009+.0030*[-.15,0,.15].reduce((a,f)=>a+Math.exp(-Math.abs(x-f)/.011),0)*.55+.0030*Math.exp(-Math.abs(z)/.011)*.55+.0012*noise(x*9+2,z*9)+.0012;
 G.set=f=>{for(let i=0;i<p.count;i++){const x=q[i*3],z=q[i*3+2],r=f(x,z,fold(x,z));p.setXYZ(i,r[0],Math.max(.0004,r[1]),r[2]);}p.needsUpdate=true;g.computeVertexNormals();return G;};G.mat=mt;G.fold=fold;return G;}
const flat=cr=>(x,z,f)=>[x,f+(cr?creaseH(x,z):0),z];
function cup(D,x,z){const G=group(D,x,0,z),ch=new THREE.MeshPhysicalMaterial({color:"#D8D4C8",roughness:.15,clearcoat:.6});ch.userData.plain=1;const pr=[[.0,.004],[.016,.0045],[.019,.0],[.021,.004],[.030,.020],[.035,.040],[.037,.055],[.0355,.055],[.0335,.040],[.028,.020],[.0,.012]].map(p=>new THREE.Vector2(...p));mesh(G,new THREE.LatheGeometry(pr,40),ch);const cf=new THREE.MeshPhysicalMaterial({color:"#1E120B",roughness:.06,clearcoat:.8});cf.userData.plain=1;const s=mesh(G,new THREE.CircleGeometry(.0345,36),cf,0,.044,0);s.rotation.x=-PI/2;s.castShadow=false;G.s=s;
 const st=mesh(D,new THREE.RingGeometry(.029,.033,40),new THREE.MeshBasicMaterial({color:"#150B06",transparent:true,opacity:.45,depthWrite:false}),x-.05,.0006,z+.045);st.rotation.x=-PI/2;st.castShadow=false;return G;}
const room=env=>{const D=K.world(env,{env:.16,tb:{kind:"oak",w:3,h:2,c:"#D8C8B4"}});K.fill(D,"#D4D8DC","#6A4E34",1.0);return D;};
export async function make(env,b){const S=b.shot,t0=performance.now(),D=room(env),r=S==="9"?smooth(D):S==="10"?search(D):S==="11"?vexed(D):S==="12a"?taps(D):money(D);console.warn(S,"built",(performance.now()-t0).toFixed(0),"ms");return r;}
// ---------------------------------------------------------------- 9: the hands of shot 8, in the same place on the screen; he sits across the table from us
function smooth(D){const Y=.640,T=HIT["9 the sheet is smoothed"],P=sheet(D);P.rotation.y=PI;P.position.set(0,0,-.085);cup(D,.405,-.12);
 const sun=latticeSun(D,[1.9,1.85,-1.35],[.02,0,-.08],26,{a:.20,n:15,rot:.3,miss:[6,7]});const L=hisHand(D,POSE.flat,-1,{dirtK:.10}),R=hisHand(D,POSE.flat,1,{dirtK:.10});
 const ap=x=>({sR:[-.27,.52,-.66],sL:[.27,.52,-.66],wR:x.R,wL:x.L,eR:[-1,-.25,-.1],eL:[1,-.25,-.1],dR:x.dR,dL:x.dL,bR:[0,1,0],bL:[0,1,0]}),h0=HANDS.R[1]-Y;
 // from the middle outwards; he lets go with his left, and the corner springs up
 const mv=tracks({x:[[46.1,.165],[46.40,.150],[T,.232,"hit"],[48.0,.228],[50,.226]],z:[[46.1,-.215],[46.4,-.225],[T,-.200],[50,-.202]],y:[[46.1,h0],[46.42,.030],[50,.030]],p:[[46.35,0],[46.55,1],[T+.1,1],[T+.5,.6],[50,.6]],off:[[48.62,0],[49.05,1],[50,1.05]]}),spring=t=>{const u=t-48.66;return u<0?0:1-Math.exp(-u*7)*Math.cos(u*17);};
 const B=arms(D,ap({R:[-.165,h0,-.215],L:[.165,h0,-.215],dR:[.12,.02,1],dL:[-.12,.02,1]}),{wool:1,cell:.0052,ua:.34,fa:.30});B.hR.visible=B.hL.visible=false;const mo=motes(D,120,[.15,.16,-.1],[.5,.16,.3]);const fl=blendPose(POSE.flat,POSE.rest,.22),pr={...blendPose(POSE.flat,POSE.rest,.05),sp:[-.15,-.03,.09,.22]},up_=blendPose(POSE.flat,POSE.rest,.6);
 return{scene:D,draw(s){const t=s.t,k=at(mv,t),sp=spring(t),o=k.off;const xR=[-k.x,k.y,k.z],xL=[k.x+.03*o,k.y+.075*o,k.z-.10*o],dR=[.12+.05*k.p,.02-.03*k.p,1],dL=[-.12-.05*k.p,.02-.03*k.p,1];
  P.set((x,z,f)=>{const X=-x,Z=-z-.085; // on the table as we see it
   let h=0;for(const[w,d,a]of[[xR,dR,1],[xL,dL,1-o]]){const u=clamp(((X-w[0])*d[0]+(Z-w[2])*1)/.20),q=Math.hypot(X-w[0]-d[0]*u*.2,Z-w[2]-u*.2);h=Math.max(h,a*Math.exp(-((q/.085)**2)));}
   // what his hands have not reached yet stands up; ahead of them it bulges
   const mid=Math.abs(X)<k.x?1:0,wv=clamp((t-46.2)/1.3),rest=f*(1+1.6*(1-wv)*(1-mid*.6)),bul=.010*Math.exp(-(((Math.abs(X)-k.x-.075)/.028)**2))*clamp((k.x-.150)/.03)*clamp((T+.05-t)/.3);
   const cz=clamp(Math.hypot(X-.30,Z-.135)/.16);const cor=.026*sp*(1-cz)**2+.010*(1-clamp(Math.hypot(X+.30,Z-.135)/.12))**2+.008*(1-clamp(Math.hypot(X+.30,Z+.305)/.12))**2;return[x,(rest+bul)*(1-.94*h)+.0005+cor*(1-h),z];});
  R.to(blendPose(fl,pr,k.p));L.to(blendPose(blendPose(fl,pr,k.p),up_,clamp(o)));R.set(xR,dR,[0,1,.02]);L.set(xL,dL,[.15*o,1,.02]);B.pose(ap({R:[xR[0],xR[1],xR[2]-.01],L:[xL[0],xL[1],xL[2]-.01],dR,dL}));B.hR.visible=B.hL.visible=false;sun.tex.offset.x=.0016*(t-46);mo(t);
  const c=HANDS.cam,l=HANDS.look,e=io((t-47.2)/2.8);const f=K.aim([c[0]+.0*e,c[1]-Y-.06*e,c[2]-.05*e],[l[0]+.0*e,l[1]-Y,l[2]-.02*e],HANDS.fov,t,.0005);return{focus:f,ap:4,ao:.7,aoR:.02,ex:1.05,vig:.4,bloom:.25,th:1.25,grain:.03};}};}
// ---------------------------------------------------------------- the same for 10, 12 and 13: his own view of the page, a finger on it
const DF=[-.22,-.27,-1],BF=[-.14,1,-.22],KF=[.28,.40,1];
function desk(D,cr){const P=sheet(D);P.set(flat(cr));const A=hisArm(D,POINT,{cell:.0014,sc:.0046}),sun=latticeSun(D,[.95,1.55,-1.05],[.02,0,0],15,{a:.235,n:19,rot:.25,miss:[8,9]}),mo=motes(D,40,[0,.10,0],[.3,.1,.25]);return{P,A,sun,mo,
  // the finger on a place, press 0..1; lift in metres
  put(x,z,lift=0,pr=0,q={}){const p={...POINT,f:[[POINT.f[0][0]-.05*pr,POINT.f[0][1]+.08*pr,POINT.f[0][2]-.30*pr],...POINT.f.slice(1)]},d=[DF[0]+(q.y||0),DF[1]-.06*pr+(q.p||0),DF[2]],w=A.tip([x,.0026+lift-.0008*pr,z],d,BF,p);A.at(w,d,BF,KF,p);return w;},
  // the camera goes as the finger goes
  eye(x,z,t,o={}){const d=o.d||.50,a=(o.tilt||60)*PI/180;return K.aim([x+(o.dx||0),Math.sin(a)*d,z+Math.cos(a)*d+(o.dz||0)],[x+(o.dx||0),0,z+(o.dz||0)],22,t,.0004);}};}
// ---------------------------------------------------------------- 10: along the line under every picture, and then there is only white
function search(D){const E=desk(D,0),TW=HIT["10 the finger stops in the white"],N=NAME;
 // [name, from, to] one sweep of the finger along each line; between two it jumps
 const sw=[[0,50.0,51.15],[1,51.45,52.1],[2,52.35,52.9],[3,53.25,53.75],[4,53.98,54.62],[5,54.95,55.35],[6,55.52,55.9],[7,56.12,56.36],[8,56.48,56.72]];const KX=[[49.4,N[0][0]-.062]],KZ=[[49.4,N[0][1]+.006]],KL=[[49.4,.05],[49.94,.0]];
 sw.forEach(([i,a,c],j)=>{const[x,z]=N[i];KX.push([a,x-.046],[c,x+.044]);KZ.push([a,z+.0035],[c,z+.0035]);KL.push([a,0],[c,0]);const n=sw[j+1];if(n)KL.push([(c+n[1])/2,.013]);});
 KX.push([TW,WHITE[0]-.008,"hit"],[57.66,WHITE[0]-.008],[58.22,N[0][0]-.046],[58.34,N[0][0]-.046],[58.9,N[0][0]+.012]);KZ.push([TW,WHITE[1],"hit"],[57.66,WHITE[1]],[58.22,N[0][1]+.0035],[58.9,N[0][1]+.0035]);KL.push([56.84,.008],[TW,0,"hit"],[57.66,0],[57.94,.050],[58.22,0],[58.9,0]);
 const fx=track(KX),fz=track(KZ),fl=track(KL),pr=track([[53.95,0],[54.20,1],[54.34,1],[54.6,.1],[56.9,0],[TW+.08,.55],[57.6,.4],[57.7,0]]);
 // the eye: smoother than the finger, and still when it stops
 const cam=t=>{let X=0,Z=0,W=0;for(let i=-7;i<=7;i++){const u=t+i*.055,w=Math.exp(-((i/4)**2));X+=w*fx(Math.min(u,t>56.6?Math.max(t,57.66):u));Z+=w*fz(Math.min(u,t>56.6?Math.max(t,57.66):u));W+=w;}return[X/W,Z/W];};
 return{scene:D,draw(s){const t=s.t,x=fx(t),z=fz(t);E.put(x,z,fl(t),pr(t),{y:.05*Math.sin(t*1.9)});
  // the squares of sun creep over the page; one comes to rest in the white
  const c=cam(t);const k=io((t-56.9)/.7);E.sun.tex.offset.set(.010*(t-50)-.0*k,.004*(t-50));E.P.mat.lit(.34*k*(t<57.7?1:1-io((t-57.7)/.4)),(WHITE[0]+PW/2)/PW,1-(.345)/PH,.105,.155,.04,.05);E.mo(t);
  const f=E.eye(lerp(c[0],c[0]*.9,1),c[1],t,{d:.56,dz:-.022,dx:-.01});return{focus:f-.01,ap:7,ao:.7,aoR:.01,ex:1.12,vig:.45,bloom:.22,th:1.3,grain:.03};}};}
// ---------------------------------------------------------------- 12, first part: three taps on three names; then the hand waves them all away
function taps(D){const E=desk(D,1),T=[1,2,3].map(i=>HIT["12 finger taps "+i]),Q=[NAME[3],NAME[4],NAME[6]];
 const fx=track([[61.4,Q[0][0]+.004],[T[0]+.16,Q[0][0]+.004],[T[1]-.06,Q[1][0]+.002],[T[1]+.16,Q[1][0]+.002],[T[2]-.06,Q[2][0]],[63.7,Q[2][0]],[64.2,Q[2][0]-.02],[64.75,Q[2][0]+.034],[65.1,Q[2][0]+.034],[65.6,Q[2][0]+.14]]),fz=track([[61.4,Q[0][1]+.004],[T[0]+.16,Q[0][1]+.004],[T[1]-.06,Q[1][1]+.004],[T[1]+.16,Q[1][1]+.004],[T[2]-.06,Q[2][1]+.004],[65.05,Q[2][1]+.004],[65.6,Q[2][1]+.05]]);
 const fl=track([[61.4,.030],[61.56,.040],[T[0],0,"hit"],[T[0]+.09,.003],[T[0]+.34,.038],[T[1],0,"hit"],[T[1]+.09,.003],[T[1]+.30,.036],[T[2],0,"hit"],[T[2]+.12,0],[65.02,0],[65.3,.05],[65.6,.11]]),pr=track([[T[0]-.01,0],[T[0]+.04,1],[T[0]+.12,0],[T[1]-.01,0],[T[1]+.04,1],[T[1]+.12,0],[T[2]-.01,0],[T[2]+.04,1],[T[2]+.6,.5],[65,.2]]);
 const ex=track([[61.4,Q[0][0]],[61.95,Q[0][0]],[62.45,Q[1][0]],[62.6,Q[1][0]],[63.2,Q[2][0]-.005],[65.6,Q[2][0]-.005]]),ez=track([[61.4,Q[0][1]],[61.95,Q[0][1]],[62.45,Q[1][1]],[62.6,Q[1][1]],[63.2,Q[2][1]],[65.6,Q[2][1]]]);
 return{scene:D,draw(s){const t=s.t;E.put(fx(t),fz(t),fl(t),pr(t),{p:-.10*clamp(fl(t)/.04)});E.sun.tex.offset.set(.10+.010*(t-61),.05);E.mo(t);const f=E.eye(ex(t),ez(t),t,{d:.52,dz:-.016});return{focus:f-.01,ap:7,ao:.7,aoR:.01,ex:1.12,vig:.45,bloom:.22,th:1.3,grain:.03};}};}
// ---------------------------------------------------------------- 13: a purse falls on the names
function money(D){const E=desk(D,1),T=HIT["13 the purse lands"],C=[NAME[6][0]+.006,NAME[6][1]-.002],U=purse(D,{}),drop=.235;E.A.show(false);const R=rng(7),dust=motes(D,46,[0,0,0],[1,1,1],{c:"#F4E6C8",size:.0016,a:.55}),DP=Array.from({length:46},()=>[R()*6.283,.05+.14*R(),.05+.16*R()]);
 // a corner of the picture under it still moves a little
 const tag=track([[T+.02,0],[T+.12,.06],[T+.38,1.06],[T+.5,1]]);
 return{scene:D,draw(s){const t=s.t,u=(T-t)/.219,y=u>0?drop*(1-(1-u)**2)*0+.5*9.81*0+drop*Math.min(u*2-u*u>0?1:1,1)*(u>=1?1.2+(u-1)*3:1-(1-u)**2):0;
  const v=t-T,sq=v<0?0:v<.05?v/.05:Math.exp(-(v-.05)*9)*Math.cos((v-.05)*21)*.9+.25*hump(v,.10,.30);U.position.set(C[0],.0012+Math.max(0,u<0?0:drop*1.05*(u>=1?1+(u-1)*2.2:(1-(1-u)**2))),C[1]);U.rotation.set(0,-.35+.10*clamp(u),.30*clamp(u));U.set(Math.max(-.25,sq),tag(t));U.visible=u<4;
  E.P.set((x,z,f)=>{const d=Math.hypot(x-C[0],z-C[1]),on=v>0?Math.exp(-((d/.07)**4)):0,w=v>0&&v<.6?.0035*Math.exp(-v*8)*Math.sin(d*90-v*60)*Math.exp(-d*9)*(1-on):0;return[x,(f+creaseH(x,z))*(1-.9*on)+w,z];});
  {const p=dust.m.geometry.attributes.position;DP.forEach(([a,r,h],i)=>{const q=clamp(v/.8);p.setXYZ(i,C[0]+Math.cos(a)*(.045+r*(1-(1-q)**3)),v<0?-1:.004+h*q*(1-q*.6),C[1]+Math.sin(a)*(.045+r*(1-(1-q)**3)));});p.needsUpdate=true;dust.m.material.opacity=v>0?.5*(1-clamp(v/.9)):0;}
  E.sun.tex.offset.set(.16+.010*(t-67),.05);E.mo(t);const j=v>0?.004*Math.exp(-v*16)*Math.cos(v*70):0;const f=E.eye(C[0]-.02,C[1]+j,t,{d:.58,dz:-.026,dx:.028,tilt:57});return{focus:f-.02*clamp(v/.1),ap:7,ao:.8,aoR:.02,ex:1.12,vig:.45,bloom:.22,th:1.3,grain:.03,shutter:v<0&&u<1?.5:0,subs:6};}};}
// ---------------------------------------------------------------- 11: the hand shuts, and the page goes with it
function vexed(D){const P=sheet(D),T=HIT["11 he crushes the page"],TV=60.38;const A=hisArm(D,POSE.flat,{cell:.0014,sc:.0042,e:[-.3,-1,.3]}),sun=latticeSun(D,[1.5,.62,.25],[-.04,.0,-.02],30,{a:.26,n:7,rot:.1,bias:-.0003,nb:.001}),mo=motes(D,30,[.05,.10,0],[.3,.1,.2]);
 const k_=track([[58.7,0],[T,0],[59.5,.30],[60.1,.72],[60.62,.97],[60.95,1],[62,1.0]]),cr=track([[TV-.16,0],[TV+.10,1],[62,1]]);const C=[-.040,.005],gr={...blendPose(POSE.grip,POSE.flat,.20),th:[.95,.60,.30,.50]},op={...blendPose(POSE.flat,POSE.rest,.30),sp:[-.13,-.03,.06,.17]};
 const RG=Array.from({length:13},(_,i)=>{const R=rng(i+3);return[i/13*6.283+R()*.3,.6+.7*R(),R()*6];});
 return{scene:D,draw(s){const t=s.t,k=k_(t),kl=k_(t-.02),c=cr(t),pulse=k>.98?.0006*Math.max(0,Math.sin((t-60.9)*5.7))**6:0;
  P.set((x,z,f)=>{const dx=x-C[0],dz=z-C[1],r=Math.hypot(dx,dz),a=Math.atan2(dz,dx);
   // dragged towards the fist; ridges stand in rays round it, bunched up under it
   const pull=.040*kl*Math.exp(-((r/.13)**2))*clamp(r/.03),reach=.05+.17*kl,ray=RG.reduce((q,[b,w,p])=>{let d=Math.abs(((a-b+PI*3)%(2*PI))-PI);return q+w*Math.exp(-((d*(.55+r*6)/.13)**2));},0);
   const ridge=.0175*kl*ray*clamp(r/.045)*Math.exp(-((r/reach)**2))*(.75+.5*noise(x*30,z*30)),bun=.030*kl*Math.exp(-((r/.050)**2))*(.72+.28*Math.sin(dx*190+2*noise(x*40,z*40)));const far=clamp(c*1.25-Math.abs(x+.08)/.45)>0?1:0,fr=clamp((c*.62-Math.abs(x+.085))/.06);
   return[x-dx/(r+1e-6)*pull,f+ridge+bun*.55+creaseH(x,z)*fr*1.25,z-dz/(r+1e-6)*pull];});
  const p=blendPose(op,gr,io(k)*.97),d=[1,-.10-.10*k,-.10],b=[.10+.05*k,1,.10],w=[C[0]-.118+.030*k,.036+.020*k+pulse,C[1]+.012];A.at(w,d,b,[-1,.20,.30],p);sun.tex.offset.x=.004*(t-58);mo(t);
  const e=(t-58.8)/2.8,f=K.aim([.085,.225-.008*e,.46-.028*e],[.070,.026,-.01],26,t,.0005);return{focus:f-.02,ap:7,ao:.8,aoR:.02,ex:1.15,vig:.5,bloom:.22,th:1.3,grain:.03};}};}
