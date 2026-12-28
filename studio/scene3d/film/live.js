// LIVE: a sculpted head (face1818.js) that looks about, blinks, turns on its neck and talks. The skin is found once, with the lips a little apart,
// and is then moved by a handful of small pushes, each worked out once for every point. A frame costs about .02 s.
//   const h=liveHead(parent,"athanasi",{lid:.7},{talk:1,...}); h.set({yaw,pitch,lid,browL,browR, jaw,shut,wide,round,press,bite,smile, neck:[yaw,pitch,roll]})
import {THREE,V,clamp,lerp,noise,mesh,group} from "/kit.js";
import {skinOf,flesh,lin,mix,ell,tube,curve,field} from "/film/clay.js";
import {FACE,headField,facePaint,irisTex,eyeball,lids,brows,beard,tache,turban,shortBeard,hairMat} from "/film/face1818.js";
const S=(a,b,x)=>{const u=clamp((x-a)/(b-a));return u*u*(3-2*u);};
const HX=-.004,HY=-.022,MX=.0915,MY=-.0585;              // the hinge of the jaw, under the ear; the middle of the lips
const REST=.55;                                          // how far the lips are apart when the skin is found. The jaw itself is shut then
export function liveHead(parent,name,e={},o={}){const L=FACE[name],talk=o.talk?1:0,H=headField(L,{...e,jaw:talk?REST:0}),paint0=facePaint(H,o),HW=.0250*L.mouth.w;
 // inside the lips it is dark and wet
 const inside=(x,y,z)=>{const u=H.un(x,y,z),az=Math.abs(u[2]);return talk?S(MX+.0005,MX-.0045,u[0]-.10*az*az*10)*S(HW*.98,HW*.80,az)*S(.0075,.0050,Math.abs(u[1]-(MY-.0022))):0;};
 const paint=(x,y,z,a,b,c,oc)=>{const q=paint0(x,y,z,a,b,c,oc),k=inside(x,y,z);return k>0?mix(q,[.020,.006,.005],k*.96):q;};
 const g=skinOf(H.F,{cell:o.cell||.0018,paint,ao:[.004,.010,.024],pad:.012}),G=group(parent),skin=mesh(G,g,flesh({vc:true,rough:o.rough??.5,w:L.wr}));skin.frustumCulled=false;
 // its shadow is thrown by a coarse copy: nobody can count the pores of a shadow, and 50,000 points need not be drawn twice
 if(o.proxy!==0){skin.castShadow=false;const q=mesh(G,skinOf(H.F,{cell:.0065,pad:.014}),new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false,side:THREE.BackSide}));q.receiveShadow=false;q.material.shadowSide=THREE.BackSide;}const tx=irisTex(L.iris),balls=H.eyes.map(q=>eyeball(G,H,q,tx,{yaw:0,pitch:0,white:e.white}));
 const lm=flesh({vc:true,rough:.5,kind:null,w:L.wr});let lid=lids(G,H,paint0,lm);const hm=hairMat(o.hm);const parts=[skin];const hair=(x,sh)=>{const m=mesh(G,x,hm);m.castShadow=!!sh;m.frustumCulled=false;parts.push(m);return m;};
 const br=hair(brows(H,g,o.brows));if(o.beard)hair(beard(H,g,o.beard),1);if(o.tache)hair(tache(H,g,o.tache));if(o.short)hair(shortBeard(H,g,o.short));if(o.turban)G.tb=turban(G,o.turban);if(o.scale)G.scale.setScalar(o.scale);G.H=H;G.g=g;G.hm=hm;
 // ---- the pushes, at one point of the plain skull
 const push=(p)=>{const[x,y,z]=H.un(...p),az=Math.abs(z),sg=Math.sign(z)||1,r={};
  // which side of the mouth: 1 below the lips, 0 above; blurred only where there is no opening
  const open=az<HW*.97?1:0,cut=MY-.0012,side=open?(y<cut?1:0):S(.010,-.010,y-cut);const near=Math.exp(-(((y-MY)/.017)**2)-Math.max(0,az-HW*.6)**2/.00022)*S(.052,.075,x);
  // jaw: everything below the line from the hinge to the corner of the mouth
  const an=Math.atan2(y-HY,x-HX),am=Math.atan2(MY-HY,MX-HX);let j=x<HX?0:open&&x>.066&&y>-.082?side:S(am+.17,am-.13,an);j*=S(HX+.004,.034,x);j*=1-S(-.100,-.118,y)*S(.060,.030,x);r.j=clamp(j);
  // half the height of the opening here, so that shut lips just touch, and pushed apart nowhere
  const h=az<HW?Math.sqrt(Math.max(0,1-(az/HW)**2)):0,dn=side?1:0;r.shut=[-.0006*h*near,(dn?.0056:-.0016)*h*near*(open?1:0),0];
  r.wide=[-.0016*near*S(.004,.02,az),.0006*near*S(.008,.022,az),sg*.0042*near*S(0,.020,az)];
  r.round=[.0050*near*S(.030,.004,az),(dn?-.0006:.0004)*near,-sg*.0092*near*S(.002,.022,az)];
  r.press=[-.0022*near*h,(dn?.0011:-.0009)*near*h,0];r.bite=dn?[-.0036*near*h,.0022*near*h,0]:[.0008*near*h,.0014*near*h,0];r.up=[.0004*near,(dn?0:.0021)*near*S(.028,.006,az)+.0009*near,0];
  {const c=Math.exp(-(((y-MY)/.018)**2)-(((az-.027)/.013)**2))*S(.045,.066,x),k=Math.exp(-(((y+.030)/.016)**2)-(((az-.040)/.014)**2))*S(.03,.055,x);r.smile=[-.0020*c+.0010*k,.0052*c+.0018*k,sg*(.0034*c+.0012*k)];}
  const bw=Math.exp(-(((y-.036)/.0135)**2))*S(.030,.058,x)*S(.066,.052,az)*(y>.016?1:0)*S(.016,.0225,y);r.bL=[0,z<0?.001*bw*S(.001,.010,az):0,0];r.bR=[0,z>0?.001*bw*S(.001,.010,az):0,0];
  r.n=S(-.095,-.165,y)*S(.055,.030,x)*1+S(-.060,-.150,y)*S(.02,-.015,x)*(1-S(-.095,-.165,y)*S(.055,.030,x));r.n=clamp(r.n);return r;};
 const K=["shut","wide","round","press","bite","up","smile","bL","bR"];
 const bindAt=(m,root)=>{const p=m.geometry.attributes.position.array,n=p.length/3,ids=[],D=[],J=[],N=[];const q0=p.slice(),n0=m.geometry.attributes.normal.array.slice();let last=null,lk=-1;for(let i=0;i<n;i++){const k=root?root(i):i;if(k!==lk){last=push([q0[k*3],q0[k*3+1],q0[k*3+2]]);lk=k;}let s=last.j+last.n;for(const a of K){const v=last[a];s+=Math.abs(v[0])+Math.abs(v[1])+Math.abs(v[2]);}if(s<2e-6)continue;ids.push(i);J.push(last.j);N.push(last.n);for(const a of K)D.push(...last[a]);}
  return{m,q0,n0,ids:Uint32Array.from(ids),J:Float32Array.from(J),N:Float32Array.from(N),D:Float32Array.from(D),hair:!!root};};
 // a hair goes where its root goes: hairs() writes them root first, a fixed number of points each
 const segs={0:0};const B=parts.map((m,i)=>{if(!i)return bindAt(m,null);const P=m.geometry.index.array;let st=0;for(let k=0;k<P.length;k+=6)if(P[k]!==st*0+P[0]+(k/6)*2){st=P[k];break;}const per=st||m.geometry.attributes.position.count;return bindAt(m,v=>Math.floor(v/per)*per);});
 // teeth: two rows, the upper one still, the lower one on the jaw. Worn ivory in the shade of the lips
 let low=null;if(talk){const tm=new THREE.MeshPhysicalMaterial({color:"#93836B",roughness:.34,clearcoat:.35});tm.userData.plain=1;const row=(y,s)=>{const N=15,arch=i=>{const u=(i-(N-1)/2)/((N-1)/2),z=u*.0205;return[.0845-.0125*u*u,z,u];};
   // one even row with a hairline between the teeth, not ten pegs
   const q=skinOf(field([{k:.001,s:[tube(Array.from({length:N},(_,i)=>{const[x,z]=arch(i);return H.re(x,y+s*.0030,z);}),.0021,{k:.0004}),tube(Array.from({length:N},(_,i)=>{const[x,z]=arch(i);return H.re(x-.0002,y+s*.0058,z);}),.0022,{k:.0030}),...Array.from({length:9},(_,i)=>{const u=(i-4)/4.6,z=u*.0205,x=.0845-.0125*u*u;return tube([H.re(x+.0024,y-s*.002,z),H.re(x+.0024,y+s*.010,z)],.00045,{op:-1,k:.0006});})]}]),{cell:.0009,pad:.004});const m=mesh(G,q,tm);m.castShadow=false;return m;};row(MY-.0022,1);low=group(G);const lr=row(MY-.0088,-1);low.add(lr);const tg=mesh(low,skinOf(field([{k:.004,s:[ell(H.re(.0690,MY-.0070,0),[.0130,.0038,.0125],{k:.004})]}]),{cell:.0016,pad:.004}),flesh({color:"#5A2A24",rough:.35,kind:null}));tg.castShadow=false;
  // the back of the mouth: nothing is seen through it
  const bk=mesh(G,skinOf(field([{k:.004,s:[ell(H.re(.0650,MY-.004,0),[.010,.013,.020],{k:.004})]}]),{cell:.002,pad:.004}),new THREE.MeshBasicMaterial({color:"#070202"}));bk.castShadow=false;}
 const qn=new THREE.Quaternion(),hp=new THREE.Vector3(...H.re(HX,HY,0));let old="";
 G.set=(s={})=>{const jaw=clamp(s.jaw||0,0,1),A=-jaw*.150,ca=Math.cos(A),sa=Math.sin(A),C=[talk?clamp(s.shut??(jaw<.05?1:0),0,1.15):0,s.wide||0,s.round||0,s.press||0,s.bite||0,s.up||0,s.smile||0,s.browL||0,s.browR||0],nk=s.neck;const key=[jaw,...C,...(nk||[])].map(v=>v.toFixed(4)).join();
  if(key!==old){old=key;if(nk)qn.setFromEuler(new THREE.Euler(nk[2],nk[0],nk[1],"YZX")).invert();const nx=-.030,ny=-.070,q=new THREE.Vector3(),w=new THREE.Quaternion(),id=new THREE.Quaternion();
   for(const b of B){const p=b.m.geometry.attributes.position.array,N=b.m.geometry.attributes.normal.array;for(let k=0;k<b.ids.length;k++){const i=b.ids[k]*3;let x=b.q0[i],y=b.q0[i+1],z=b.q0[i+2];const j=b.J[k];let dx=0,dy=0,dz=0;for(let c=0;c<9;c++){const v=C[c];if(v===0)continue;const d=k*27+c*3;dx+=v*b.D[d];dy+=v*b.D[d+1];dz+=v*b.D[d+2];}x+=dx;y+=dy;z+=dz;
     if(j>0&&A){const X=x-hp.x,Y=y-hp.y;x+=j*(ca*X-sa*Y-X);y+=j*(sa*X+ca*Y-Y);}
     if(nk&&b.N[k]>0){w.copy(id).slerp(qn,b.N[k]);q.set(x-nx,y-ny,z).applyQuaternion(w);x=q.x+nx;y=q.y+ny;z=q.z;}
     p[i]=x;p[i+1]=y;p[i+2]=z;}
    if(b.hair)b.m.geometry.attributes.position.needsUpdate=true;else relightN(b.m.geometry,b.n0,b);}
   if(low){low.position.set(hp.x-(ca*hp.x-sa*hp.y),hp.y-(sa*hp.x+ca*hp.y),0);low.rotation.z=A;}}
  balls.forEach((b,i)=>b.rotation.set(0,s.yaw||0,s.pitch||0));const lv=s.lid??e.lid??L.lid,lk=[].concat(lv).concat(s.pitch||0).map(v=>v.toFixed(3)).join();if(G.lk!==lk){G.lk=lk;H.eyes.forEach((q,i)=>{const v=Array.isArray(lv)?lv[i]:lv,pt=clamp(s.pitch||0,-.4,.4);q.hi=lerp(-.0046,.0066,v)+.0125*.62*pt*Math.min(1,v*1.6);q.lo=lerp(-.0047,-.0053,clamp(v*1.1))+.0125*.30*pt;});const n=lids(new THREE.Group(),H,paint0,lm);lid.geometry.dispose();lid.geometry=n.geometry;}
  return G;};
 return G;}
// normals from the faces, but only where something moves; the change is added to what the sculpture had, so that nothing else is touched
function relightN(g,n0,b){const p=g.attributes.position.array,N=g.attributes.normal.array,ix=g.index.array;if(!b.f){const s=new Uint8Array(n0.length/3);for(const i of b.ids)s[i]=1;const f=[];for(let k=0;k<ix.length;k+=3)if(s[ix[k]]||s[ix[k+1]]||s[ix[k+2]])f.push(k);b.f=Uint32Array.from(f);b.a=new Float32Array(n0.length);b.a0=new Float32Array(n0.length);acc(b.q0,ix,b.f,b.a0);b.hit=[...new Set(f.flatMap(k=>[ix[k],ix[k+1],ix[k+2]]))].filter(i=>s[i]);}
 acc(p,ix,b.f,b.a);for(const v of b.hit){const i=v*3;const x=n0[i]+b.a[i]-b.a0[i],y=n0[i+1]+b.a[i+1]-b.a0[i+1],z=n0[i+2]+b.a[i+2]-b.a0[i+2],l=Math.hypot(x,y,z)||1;N[i]=x/l;N[i+1]=y/l;N[i+2]=z/l;}g.attributes.position.needsUpdate=g.attributes.normal.needsUpdate=true;}
function acc(p,ix,f,A){A.fill(0);for(const k of f){const a=ix[k]*3,b=ix[k+1]*3,c=ix[k+2]*3,ux=p[b]-p[a],uy=p[b+1]-p[a+1],uz=p[b+2]-p[a+2],vx=p[c]-p[a],vy=p[c+1]-p[a+1],vz=p[c+2]-p[a+2],x=uy*vz-uz*vy,y=uz*vx-ux*vz,z=ux*vy-uy*vx;for(const i of[a,b,c]){A[i]+=x;A[i+1]+=y;A[i+2]+=z;}}
 for(let i=0;i<A.length;i+=3){const l=Math.hypot(A[i],A[i+1],A[i+2]);if(l>0){A[i]/=l;A[i+1]/=l;A[i+2]/=l;}}}
