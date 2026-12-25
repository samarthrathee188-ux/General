// Hands that close. The palm faces -x in the hand's own frame, fingers run down -y, the thumb is on the body side.
import {THREE,PI,TAU,clamp,lerp,V,mesh,group,loft} from "/kit.js";
const LEN=[.95,1.06,1.0,.82],ZS=[-.029,-.0098,.0098,.0285];
export function hands(m,o={}){for(const l of[m.left,m.right])hand60(l.hand,l.s,m.skin,l,o);return m;}
export function hand60(G,s,skin,l={},o={}){for(const c of G.children)c.visible=false;const H=group(G,0,.006,0),k=o.k||1.06;H.scale.setScalar(k);l.h60=H;
 mesh(H,loft([[-.088,0,0,-.001],[-.086,.0085,.036,-.001],[-.072,.0135,.0405],[-.045,.0160,.0395],[-.018,.0165,.0330,.001],[.004,.0165,.0265,.001],[.022,.0170,.0235,.001],[.030,0,0]],28),skin);
 const heel=mesh(H,new THREE.SphereGeometry(1,16,12),skin,-.006,-.034,-s*.023);heel.scale.set(.0135,.026,.0165);
 l.fing=ZS.map((z,i)=>{const L=LEN[i],a=group(H,0,-.080,z),seg=(p,r,len,y)=>{const q=group(p,0,y,0);mesh(q,new THREE.CapsuleGeometry(r,len,6,12),skin,0,-len/2,0);return q;};const p1=seg(a,.0098,.031*L,0),p2=seg(p1,.0091,.021*L,-.036*L),p3=seg(p2,.0082,.014*L,-.026*L);const nail=mesh(p3,new THREE.SphereGeometry(1,10,8),skin.nail||(skin.nail=(()=>{const n=skin.clone();n.color.lerp(new THREE.Color("#F4DCCB"),.6);n.roughness=.3;return n;})()),.0052,-.014*L,0);nail.scale.set(.0036,.0070,.0058);return{a,p1,p2,p3,i,z};});
 const T=group(H,-.004,-.022,-s*.027),t1=group(T);mesh(t1,new THREE.CapsuleGeometry(.0118,.026,6,12),skin,0,-.013,0);const t2=group(t1,0,-.034,0);mesh(t2,new THREE.CapsuleGeometry(.0102,.019,6,12),skin,0,-.012,0);l.thumb=[T,t1,t2];l.sg=s;grip(l,.3);return l;}
// c 0 flat .. 1 fist. fan spreads the fingers. th 0 thumb out to the side .. 1 closed over
export function grip(l,c,o={}){const f=o.fan??.06,th=o.th??c;l.fing.forEach(q=>{const k=clamp((o.each?o.each[q.i]:c));q.a.rotation.set((q.i-1.5)*-f*(1-k*.7),0,0);q.p1.rotation.z=-(.08+1.30*k);q.p2.rotation.z=-(.10+1.45*k);q.p3.rotation.z=-(.06+.85*k);});const[T,t1,t2]=l.thumb,s=l.sg;T.rotation.set(s*lerp(.95,.42,th),s*lerp(-.1,.75,th),-lerp(.10,.55,th));t1.rotation.set(0,0,0);t2.rotation.set(0,0,-lerp(.10,.65,th));}
