// KEY 5: the far side of the slab. The candle is on the floor, and the last man in the film gets his face
import {THREE,V,clamp,lerp,noise,rng,mat,mesh,group} from "/kit.js";
import {dolly} from "/film/cams.js";
import {ell,cone,box,half,tube,curve,lin,mix} from "/film/clay.js";
import {cloth,hand,headOf,headFrame,handFrame,candle,candleLight,skullcap,skinPart,POSE,blendPose} from "/film/folk1818.js";
import {passage,slab,chock} from "/film/granite.js";
import {hairs,rootsOn} from "/film/face1818.js";
export async function make(env,b){const D=new THREE.Scene();D.environment=env;D.environmentIntensity=.03;D.background=new THREE.Color("#040405");const t0=performance.now();passage(D);
 // he comes up off the floor on his left hand, folded under the roof: head, shoulders, knees, long arms. He faces +z, towards us; his right is -x
 const J={pel:[.10,.38,-1.02],che:[.03,.66,-.62],nk:[.0,.74,-.42],sR:[-.175,.67,-.50],sL:[.185,.65,-.56],eR:[-.345,.345,-.28],wR:[-.295,.130,-.010],eL:[.41,.34,-.44],wL:[.36,.055,-.24],kR:[-.20,.42,-.66],kL:[.34,.50,-.72],aR:[-.22,.06,-1.05],aL:[.36,.06,-1.08]};
 const cloth1=[{k:.018,s:[cone(J.pel,J.che,.140,.150,{k:.05}),cone(J.che,J.nk,.140,.058,{k:.05}),cone(J.sR,J.sL,.056,.056,{k:.05}),cone(J.sR,[-.275,.50,-.43],.060,.070,{k:.035}),cone(J.sL,[.305,.49,-.50],.060,.070,{k:.035}),cone(J.pel,J.kR,.115,.085,{k:.05}),cone(J.pel,J.kL,.115,.085,{k:.05})]},
  {k:.008,op:-1,s:[cone([-.262,.525,-.44],[-.34,.40,-.38],.044,.062),cone([.292,.515,-.512],[.375,.39,-.46],.044,.062),ell([.0,.775,-.385],[.068,.05,.062])]}];
 cloth(D,cloth1,{c:"#B4A88F",dark:"#3A2A1C",dust:"#8F846F",dustK:.25,cell:.005,sheen:.1,folds:[{a:[-.02,.66,-.47],b:[.08,.40,-.80],R:.26,n:24,amp:.013,ph:2},{a:J.sR,b:[-.27,.5,-.43],R:.13,n:36,amp:.009,ph:4},{a:J.sL,b:[.3,.49,-.5],R:.13,n:36,amp:.009,ph:7},{a:J.pel,b:J.kL,R:.17,n:26,amp:.010,ph:1},{a:J.pel,b:J.kR,R:.17,n:26,amp:.010,ph:3},{a:[-.13,.72,-.42],b:[.13,.72,-.42],R:.12,n:40,amp:.006,x:1,ph:6}]});
 const sk="#6A4632",ds="#20120C",WR=[.20,.13,.09],lp=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k)),arm=(s,e,w)=>skinPart(D,[{k:.010,s:[tube([s,lp(s,e,.35),lp(s,e,.7),e,lp(e,w,.12),lp(e,w,.3),lp(e,w,.55),lp(e,w,.8),w],[.040,.0385,.033,.0305,.0325,.0350,.0310,.0250,.0225],{k:.02}),ell(lp(e,s,.02),[.0315,.0325,.0325],{k:.02})]}],{skin:sk,dark:ds,cell:.004,w:WR});
 skinPart(D,[{k:.02,s:[ell([.0,.700,-.475],[.110,.070,.070],{k:.03}),cone([-.13,.685,-.47],[.13,.68,-.49],.030,.030,{k:.03}),tube([[-.12,.712,-.445],[-.03,.716,-.405],[.0,.708,-.402],[.03,.716,-.405],[.125,.706,-.462]],[.004,.0075,.006,.0075,.004],{k:.016}),cone([-.022,.775,-.40],[.0,.66,-.47],.048,.066,{k:.03})]}],{skin:sk,dark:ds,cell:.004,w:WR});
 arm([-.235,.57,-.46],J.eR,J.wR);arm([.255,.565,-.53],J.eL,J.wL);
 for(const[k,a]of[[J.kR,J.aR],[J.kL,J.aL]])skinPart(D,[{k:.01,s:[cone(k,a,.050,.034,{k:.02}),ell([k[0],k[1]+.01,k[2]+.02],[.048,.05,.045],{k:.02})]}],{skin:sk,dark:ds,cell:.006});
 // his hand shields the flame, and opens: that is what lets the light on to his face
 const hR=hand(D,blendPose(POSE.flat,POSE.rest,.55),1,{skin:"#4E3324",palm:"#7A5442",crease:"#24100A",nail:"#A8806C",tip:"#8A4A32",thin:.84,w:WR,cell:.0016,scale:1.08,wrist:.05});
 handFrame(hR,[J.wR[0],J.wR[1],J.wR[2]],[.34,.90,.05],[-.90,.34,-.14]);
 const hL=hand(D,blendPose(POSE.flat,POSE.rest,.2),-1,{skin:"#4E3324",palm:"#7A5442",crease:"#24100A",nail:"#A8806C",tip:"#8A4A32",thin:.84,w:WR,cell:.0018,scale:1.08,wrist:.05});handFrame(hL,[.36,.045,-.24],[-.05,-.03,1],[0,1,.03]);
 const H=headOf(D,"argian",{neck:.135,lid:.56,yaw:.16,pitch:-.20,brow:1.0,smile:.35},{scale:1.06,cell:.0015,stubble:.18});headFrame(H,[-.030,.815,-.345],[-.10,-.10,1],[-.13,1,.10]);skullcap(H,H.H,{ribs:0,low:.006});
 // a few hairs on the chin
 {const g=H.g,U=H.H.un,m=(x_,y_,z_)=>{const[x,y,z]=U(x_,y_,z_);return x>.055&&y<-.083&&y>-.118&&Math.abs(z)<.018?1:0;};mesh(H,hairs(rootsOn(g,m,420,(p,n)=>({p,n,d:[n[0]*.6,-.7,n[2]*.6],L:.028,c:[.075,0,0],g:.8})),{seg:6,w:.00030,color:"#120C0A",tip:"#2A1C14",curl:.6,clump:14,fall:1,seed:3}),H.hm);}
 const c=group(D,-.085,0,.16),cd=candle(c,{h:.135,r:.0135,seed:9,fh:.040,k:3.4});const cl=candleLight(c,2.1,{d:6,decay:1.6});cl.position.set(0,.165,0);
 console.warn("argian built",(performance.now()-t0).toFixed(0)+" ms");
 D.traverse(o=>{if(o.isLight&&o.castShadow){o.shadow.autoUpdate=false;o.shadow.needsUpdate=true;}});let lastCam='';return{scene:D,draw(s){if(s.cam!==lastCam){lastCam=s.cam;D.traverse(o=>{if(o.isLight&&o.castShadow)o.shadow.needsUpdate=true;});}const w=s.cam==="argw";const f=w?dolly([.02,.22,1.62],[.02,.22,1.60],[.0,.50,-.4],[.0,.50,-.4],40,s,.002):dolly([.03,.24,1.22],[.03,.24,1.20],[-.02,.47,-.35],[-.02,.47,-.35],37,s,.002);return{focus:w?1.95:1.62,ap:w?3:6,ex:1.25,vig:.6,grain:.03,bloom:.45,th:1.3,ao:.8,aoR:.06};}};}
