// KEY 2 and KEY 5: the gap under the slab, from both sides
import {THREE,V,clamp,lerp,noise,rng,mat,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {ell,cone,box,half,tube,curve,lin,mix} from "/film/clay.js";
import {cloth,clothPaint,clothMat,hand,headOf,headFrame,handFrame,candle,candleLight,POSE,blendPose,skinPart} from "/film/folk1818.js";
import {passage,slab,chock} from "/film/granite.js";
const GAP=.36;
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.035;D.background=new THREE.Color("#040405");const t0=performance.now();
 passage(D);slab(D,GAP);chock(D,-.50,.06,GAP,3);chock(D,.50,-.02,GAP,8);chock(D,.485,.11,GAP*.55,5);
 // Belzoni on his front. His right is +x. He is 1.99 m; the shoulders are .56 m across and do not go in
 const B=group(D),J={pel:[-.24,.17,1.42],che:[-.25,.195,.76],nk:[-.17,.310,.47],sR:[.045,.258,.322],sL:[-.43,.235,.62],eR:[.060,.098,.125],wR:[.115,.070,-.080],eL:[-.44,.07,.52],wL:[-.36,.04,.30],hR:[-.08,.15,1.52],hL:[-.32,.15,1.52],kR:[.02,.10,2.0],kL:[-.36,.10,2.02]};
 const sq=[0,1,0,.72],coat=[{k:.02,s:[cone(J.pel,J.che,.205,.225,{k:.05,sq}),cone(J.che,J.nk,.215,.085,{k:.06,sq:[0,1,0,.85]}),cone(J.sL,J.sR,.098,.105,{k:.08}),ell([-.02,.265,.66],[.13,.075,.14],{k:.06}),ell([-.30,.25,.78],[.11,.07,.15],{k:.06}),
   cone(J.sR,J.eR,.098,.074,{k:.045}),cone(J.eR,J.wR,.076,.060,{k:.03}),cone(J.sL,J.eL,.095,.072,{k:.045}),cone(J.eL,J.wL,.074,.058,{k:.03}),
   cone(J.pel,J.hR,.20,.17,{k:.06,sq}),cone(J.hR,J.kR,.165,.17,{k:.06,sq}),cone(J.hL,J.kL,.165,.17,{k:.06,sq})]},{k:.004,op:-1,s:[box([0,GAP+.5,0],[.8,.5,.19],.002)]},
  {k:.012,op:-1,s:[cone([J.wR[0],J.wR[1],J.wR[2]-.05],[J.wR[0]+.006,J.wR[1]+.01,J.wR[2]+.05],.045,.040)]}];
 const F=[{a:[-.03,.36,.45],b:[-.34,.36,1.05],R:.30,n:17,amp:.017,ph:2},{a:[.02,.36,.38],b:[.0,.12,.66],R:.20,n:26,amp:.013,ph:5},{a:J.sR,b:J.eR,R:.15,n:30,amp:.010,ph:1},{a:[.07,.15,.22],b:[.09,.10,.03],R:.12,n:34,amp:.014,x:1,ph:3},{a:J.eR,b:J.wR,R:.10,n:36,amp:.008,x:1,ph:7},{a:[-.40,.26,.74],b:[-.24,.30,1.25],R:.24,n:18,amp:.014,ph:9},{a:[-.40,.3,1.30],b:[.05,.3,1.36],R:.22,n:15,amp:.018,ph:4},{a:[-.2,.3,1.5],b:[-.2,.25,2.0],R:.34,n:12,amp:.016,ph:6}];
 cloth(B,[{k:.01,s:[cone([-.245,.186,1.02],[-.240,.176,1.24],.232,.226,{k:.02,sq}),box([-.24,-.30,1.13],[.5,.30,.4],.001,{op:-1,k:.002})]}],{c:'#45362A',dark:'#1E140A',dust:'#8E8678',dustK:.3,cell:.0062,folds:[{a:[-.5,.3,1.06],b:[.0,.3,1.08],R:.3,n:22,amp:.005,ph:2},{a:[-.5,.3,1.2],b:[.0,.3,1.18],R:.25,n:26,amp:.004,ph:5}],band:(x,y,z,q)=>{const k=Math.abs(((z*1+.012*noise(x*9,3))*26)%1-.5)<.16?1:0;return k?mix(q,lin('#4A2A22'),.45):q;}});
 const seam=(x,y,z)=>{const s=Math.abs(x+.165+.02*noise(z*4,1))<.0022&&y>.30&&z>.55?1:0;return s;};
 const cm=cloth(B,coat,{c:"#26344F",dark:"#030304",dust:"#A89E8C",dustK:.42,cell:.0062,folds:F,sheen:.35});
 // a shirt cuff and the hand that reaches after the light
 cloth(B,[{k:.004,s:[cone(J.wR,[.116,.071,-.119],.044,.040,{k:.01})]},{k:.003,op:-1,s:[cone([.113,.069,-.090],[.122,.076,-.150],.036,.036)]}],{c:"#C9BEA6",dark:"#3A2E22",cell:.0035,folds:[{a:J.wR,b:[.117,.07,-.12],R:.06,n:42,amp:.0016,x:1}]});
 const h=hand(B,blendPose(POSE.flat,POSE.rest,.42),1,{skin:"#C08A66",palm:"#D9A98A",scale:1.13,dirt:"#8F846F",dirtK:.40,cell:.0017});handFrame(h,[.122,.076,-.112],[.22,.40,-1],[.30,1,.45]);
 // the head: turned after the light; we see the turban, an ear, the cheekbone and the beard against it
 const hd=headOf(B,"belzoni",{lid:.62,yaw:.25},{beard:{n:5200},tache:{},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F",tail:null},scale:1.10});headFrame(hd,[-.195,.435,.425],[.72,-.24,-.64],[.10,.90,-.40]);
 // the second pose, seen from inside: his cheek nearly on the floor, he looks at the flame
 const B2=group(D);{const K={pel:[-.05,.17,1.75],che:[-.13,.22,.98],nk:[-.17,.24,.56],sR:[.16,.20,.62],sL:[-.42,.19,.66],eR:[.27,.10,.30],wR:[.10,.045,.115],eL:[-.45,.07,.42],wL:[-.42,.04,.20]};
  cloth(B2,[{k:.02,s:[cone(K.pel,K.che,.205,.225,{k:.05,sq}),cone(K.che,K.nk,.215,.10,{k:.06,sq:[0,1,0,.85]}),cone(K.sL,K.sR,.10,.105,{k:.08}),cone(K.sR,K.eR,.098,.074,{k:.045}),cone(K.eR,K.wR,.076,.058,{k:.03}),cone(K.sL,K.eL,.095,.072,{k:.045}),cone(K.eL,K.wL,.074,.058,{k:.03})]},{k:.010,op:-1,s:[cone([.155,.052,.17],[.07,.042,.085],.043,.043)]}],{c:"#1E2840",dark:"#030304",dust:"#8E8678",dustK:.24,cell:.0062,folds:[{a:K.sR,b:K.eR,R:.15,n:30,amp:.010,ph:1},{a:[.26,.12,.36],b:[.22,.08,.22],R:.12,n:30,amp:.012,x:1,ph:3},{a:[.15,.3,.62],b:[-.2,.36,1.1],R:.28,n:18,amp:.014,ph:2},{a:K.sL,b:K.eL,R:.15,n:30,amp:.010,ph:8}]});
  const h2=hand(B2,blendPose(POSE.flat,POSE.rest,.30),1,{skin:"#C08A66",palm:"#D9A98A",scale:1.13,dirt:"#8F846F",dirtK:.40,cell:.0017,wrist:.10});handFrame(h2,[.105,.032,.12],[-.52,-.04,-.86],[.04,1,-.05]);
  cloth(B2,[{k:.004,s:[cone([.125,.045,.14],[.095,.040,.105],.044,.041,{k:.01})]},{k:.003,op:-1,s:[cone([.14,.047,.16],[.07,.037,.08],.036,.036)]}],{c:"#C9BEA6",dark:"#3A2E22",cell:.0035});
  const H2=headOf(B2,"belzoni",{lid:.60,yaw:.05,pitch:.06,brow:1.5,tilt:.25},{beard:{n:8200,keep:(v)=>{}},tache:{},turban:{w:.150,h:.145,n:9,color:"#C6BAA2",dust:"#8F846F"},scale:1.10,cell:.0016});headFrame(H2,[-.135,.215,.13],[.44,-.02,-.86],[-.52,.80,-.02]);}
 // beyond: a candle in a thin hand
 const c=group(D,.29,0,-.66),cd=candle(c,{h:.165,r:.0135,seed:6,fh:.044,k:3.4});const cl=candleLight(c,2.2,{d:7,map:1024,decay:2});cl.position.set(0,.198,0);
 const th=hand(D,POSE.grip,-1,{skin:"#3E2519",palm:"#5E3E2E",crease:"#140A06",nail:"#7A5E50",tip:"#48281C",thin:.86,scale:1.0,veins:1,cell:.0017,wrist:.26});
 const lamp=new THREE.PointLight("#FFD3A4",3.1,4.5,1.6);lamp.position.set(-.22,.84,2.15);lamp.castShadow=true;lamp.shadow.mapSize.set(1024,1024);lamp.shadow.bias=-.001;lamp.shadow.normalBias=.006;D.add(lamp);
 // collar of the shirt, and the light that the floor gives back
 {const u=V(.10,.90,-.40).normalize(),e1=V(1,0,.25).addScaledVector(u,-u.x-.25*u.z).normalize(),e2=u.clone().cross(e1),c0=[-.205,.352,.468],ring=(r,k)=>Array.from({length:21},(_,i)=>{const a=i/20*6.283;return[0,1,2].map(j=>c0[j]+[u.x,u.y,u.z][j]*k+r*(Math.cos(a)*[e1.x,e1.y,e1.z][j]+1.12*Math.sin(a)*[e2.x,e2.y,e2.z][j]));});
  cloth(B,[{k:.012,s:[tube(ring(.082,-.018),.020,{k:.01}),tube(ring(.079,.006),.012,{k:.014})]}],{c:"#1E2840",dark:"#030304",dust:"#8E8678",dustK:.24,cell:.004});cloth(B,[{k:.01,s:[tube(ring(.071,.018),.0065,{k:.01})]}],{c:"#D2C7B0",dark:"#4A3A2A",cell:.0025});}
 const bo=new THREE.PointLight("#FFC892",.10,1.2,1.4);bo.position.set(.34,.10,.42);D.add(bo);
 const day=new THREE.DirectionalLight('#9DB4CC',.16);day.position.set(.15,.75,3);D.add(day);
 // dust in the slit of light
 {const R=rng(9),P=[];for(let i=0;i<110;i++)P.push(-.5+R(),.02+R()*.34,-.7+R()*1.5);const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(P,3));const m=new THREE.Points(g,new THREE.PointsMaterial({color:"#FFDDB0",size:.0022,transparent:true,opacity:.5,depthWrite:false}));D.add(m);}
 console.warn("gap built",(performance.now()-t0).toFixed(0)+" ms, coat",cm.userData.cells);
 D.traverse(o=>{if(o.isLight&&o.castShadow){o.shadow.autoUpdate=false;o.shadow.needsUpdate=true;}});let lastCam='';return{scene:D,draw(s){if(s.cam!==lastCam){lastCam=s.cam;D.traverse(o=>{if(o.isLight&&o.castShadow)o.shadow.needsUpdate=true;});}const q=s.cam;B.visible=q==='gap';B2.visible=!B.visible;day.intensity=B.visible?.16:.07;bo.visible=B.visible;handFrame(th,[.29+.075*.55+.035*.83,.058,-.66-.075*.83+.035*.55],[-.55,0,.83],[.83,0,.55]);
  cl.intensity=q==='gap'?2.2:1.7;if(q==="gap"){const f=dolly([.30,.50,1.75],[.30,.50,1.73],[.06,.345,0],[.06,.345,0],40,s,.002);return{focus:f-.25,ap:3,ex:1.6,grain:.03,vig:.45,bloom:.45,th:1.3,ao:.9,aoR:.10};}
  const f=dolly([-.18,.16,-1.55],[-.18,.16,-1.53],[.02,.24,.2],[.02,.24,.2],34,s,.002);return{focus:f-.1,ap:3,ex:1.15,grain:.03,vig:.6,bloom:.45,th:1.3,ao:.9,aoR:.08};}};}
