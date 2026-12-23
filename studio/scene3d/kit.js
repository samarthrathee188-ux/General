// Varnish 3D kit. Three.js, no models, no downloads: everything is a pure function of t.
// The lofted-figure method follows doorlessai/explainer-video (MIT); shapes and sets are ours.
import * as THREE from "three";
export { THREE };
export const PI = Math.PI, TAU = PI * 2;
export const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const ease = (a, b, t) => { const u = clamp((t - a) / (b - a)); return u * u * u * (u * (u * 6 - 15) + 10); };
export const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
export function rng(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
const H = (x, y, z) => { let n = Math.imul(x, 374761393) + Math.imul(y, 668265263) + Math.imul(z, 1440662683); n = Math.imul(n ^ (n >>> 13), 1274126177); return ((n ^ (n >>> 16)) >>> 0) / 4294967295; };
export function noise(x, y, z = 0) {
  const X = Math.floor(x), Y = Math.floor(y), Z = Math.floor(z), s = v => v * v * (3 - 2 * v), u = s(x - X), v = s(y - Y), w = s(z - Z);
  const p = (k) => lerp(lerp(H(X, Y, Z + k), H(X + 1, Y, Z + k), u), lerp(H(X, Y + 1, Z + k), H(X + 1, Y + 1, Z + k), u), v);
  return lerp(p(0), p(1), w) * 2 - 1;
}
export const fbm = (x, y, z = 0, o = 4) => { let a = 0, g = .5, f = 1; for (let i = 0; i < o; i++) { a += g * noise(x * f, y * f, z * f + i * 7); f *= 2.03; g *= .5; } return a; };
export const mat = (color, roughness = .9, metalness = 0, x = {}) => new THREE.MeshStandardMaterial({ color, roughness, metalness, ...x });
export function mesh(parent, geo, m, x = 0, y = 0, z = 0) { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; parent.add(o); return o; }
export function group(parent, x = 0, y = 0, z = 0) { const g = new THREE.Group(); g.position.set(x, y, z); parent.add(g); return g; }
// Rows of [height, radiusX, radiusZ, offsetX], bottom to top. Front faces +X.
export function loft(rows, n = 30) {
  const p = [], ix = [];
  rows.forEach(([y, rx, rz, x = 0], j) => { for (let i = 0; i < n; i++) { const a = TAU * i / n; p.push(x + rx * Math.cos(a), y, rz * Math.sin(a)); if (j) { const k = (j - 1) * n + i, q = (j - 1) * n + (i + 1) % n; ix.push(k, k + n, q, q, k + n, q + n); } } });
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.computeVertexNormals(); return g;
}
export function scatter(parent, geo, m, items, shadow = true) {
  const o = new THREE.InstancedMesh(geo, m, items.length), j = new THREE.Object3D(), c = new THREE.Color();
  items.forEach((q, i) => { j.position.set(q.x, q.y, q.z); j.rotation.set(q.rx || 0, q.ry || 0, q.rz || 0); j.scale.set(q.s * (q.sx || 1), q.s * (q.sy || 1), q.s * (q.sz || 1)); j.updateMatrix(); o.setMatrixAt(i, j.matrix); if (q.c) o.setColorAt(i, c.set(q.c)); });
  o.castShadow = o.receiveShadow = shadow; o.frustumCulled = false; parent.add(o); return o;
}
// A faceless man of the 1870s: sack coat, waistcoat, trousers, boots, wide hat. 1.8 units tall.
export function gentleman(parent, c = {}) {
  const coat = mat(c.coat || "#4A3A2C", .95), vest = mat(c.vest || "#7A3B2E", .9), trouser = mat(c.trouser || "#3A3733", .95), skin = mat("#E9E2D4", .55), boot = mat("#1C1512", .6), hat = mat(c.hat || "#2B211A", .92), band = mat(c.band || "#8E1A20", .8), shirt = mat("#D9CFBB", .9), brass = mat("#C99A4B", .4, .6);
  const root = group(parent), hips = group(root, 0, .93, 0), spine = group(hips, 0, .04, 0);
  mesh(spine, loft([[-.30, .0, .0], [-.30, .185, .235], [-.27, .19, .24], [-.12, .165, .215], [.03, .142, .19], [.16, .142, .192], [.30, .152, .222], [.38, .142, .246], [.425, .125, .226], [.465, .10, .16], [.49, .08, .095], [.49, 0, 0]]), coat);
  mesh(spine, loft([[.02, .02, .075, .128], [.16, .02, .082, .132], [.32, .02, .07, .138], [.42, .015, .045, .115]], 16), vest);
  mesh(spine, loft([[.36, .018, .032, .142], [.44, .02, .05, .112], [.485, .03, .05, .075]], 14), shirt);
  for (const s of [-1, 1]) { const l = mesh(spine, new THREE.BoxGeometry(.02, .24, .062), coat, .138, .33, s * .083); l.rotation.set(s * .32, -s * .5, .05); }
  for (let i = 0; i < 4; i++) mesh(spine, new THREE.SphereGeometry(.009, 8, 6), brass, .153, .08 + i * .06, 0);
  mesh(spine, loft([[.44, .088, .1], [.50, .082, .085], [.525, .076, .078]]), shirt);
  mesh(spine, new THREE.CylinderGeometry(.055, .062, .14, 20), skin, .008, .54, 0);
  const head = group(spine, .02, .665, 0);
  mesh(head, loft([[-.132, 0, 0, .055], [-.126, .045, .046, .055], [-.105, .07, .068, .045], [-.065, .1, .086, .02], [-.012, .116, .1, .007], [.04, .122, .104], [.08, .115, .1, -.004], [.117, .093, .086, -.006], [.15, .03, .03, -.008], [.153, 0, 0, -.008]], 40), skin);
  for (const s of [-1, 1]) { const e = mesh(head, new THREE.SphereGeometry(1, 12, 10), skin, -.016, -.01, s * .098); e.scale.set(.017, .03, .01); }
  const h = group(head, -.004, .085, 0); h.rotation.z = -.06;
  mesh(h, loft([[-.008, .0, .0], [-.010, .235, .215], [.004, .24, .22], [.014, .16, .15], [.018, .13, .118], [.10, .122, .106], [.145, .108, .09], [.158, .07, .05], [.148, 0, 0]], 40), hat);
  mesh(h, loft([[.014, .134, .122], [.045, .131, .118], [.048, .124, .112]], 40), band);
  const limb = [];
  for (const s of [-1, 1]) {
    const arm = group(spine, 0, .385, s * .218), elbow = group(arm, 0, -.30, 0);
    mesh(arm, loft([[-.335, 0, 0], [-.32, .058, .06], [-.265, .066, .064], [-.12, .078, .075], [0, .088, .08], [.045, .06, .06], [.066, 0, 0]]), coat);
    mesh(elbow, loft([[-.262, 0, 0], [-.262, .06, .056], [-.20, .06, .058], [-.05, .066, .064], [.0, .066, .065], [.058, 0, 0]]), coat);
    mesh(elbow, loft([[-.275, .046, .043], [-.255, .046, .043]]), shirt);
    const hand = group(elbow, 0, -.31, 0); const pm = mesh(hand, new THREE.SphereGeometry(1, 16, 12), skin); pm.scale.set(.028, .055, .043);
    for (let f = 0; f < 4; f++) { const q = mesh(hand, new THREE.CapsuleGeometry(.0105, .05, 4, 8), skin, .008, -.065, -.027 + f * .018); q.rotation.z = .25; }
    const th = mesh(hand, new THREE.CapsuleGeometry(.011, .035, 4, 8), skin, .02, -.02, -s * .044); th.rotation.x = -s * .7;
    const hip = group(hips, 0, -.02, s * .098), knee = group(hip, 0, -.43, 0), foot = group(knee, 0, -.415, 0);
    mesh(hip, loft([[-.47, 0, 0], [-.455, .07, .068], [-.34, .08, .077], [-.2, .097, .09], [0, .115, .1], [.06, 0, 0]]), trouser);
    mesh(knee, loft([[-.36, .066, .06], [-.30, .072, .066], [-.16, .08, .073, -.01], [0, .078, .076], [.06, 0, 0]]), trouser);
    mesh(knee, loft([[-.44, .062, .055], [-.34, .074, .068, -.006], [-.21, .083, .077, -.012], [-.195, .078, .072, -.012]]), boot);
    mesh(foot, loft([[-.085, 0, 0, .05], [-.085, .138, .058, .05], [-.06, .14, .06, .05], [-.03, .125, .056, .04], [.0, .08, .055, .01], [.05, .064, .056]]), boot);
    limb.push({ s, arm, elbow, hand, hip, knee, foot });
  }
  return { root, hips, spine, head, hatGroup: h, left: limb[0], right: limb[1], coat };
}
export function environment(renderer, { sky = "#38506A", warm = "#FFB36B", ground = "#5A3C26" } = {}) {
  const s = new THREE.Scene(), b = c => new THREE.MeshBasicMaterial({ color: c, side: THREE.BackSide });
  s.add(new THREE.Mesh(new THREE.SphereGeometry(20, 24, 16), b(sky)));
  const add = (c, k, w, h, x, y, z) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(k), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m); };
  add(warm, 9, 9, 5, -12, 3, -5); add("#BFD6EE", 2, 14, 8, 4, 14, 4); add(ground, .8, 40, 40, 0, -8, 0); add("#FFFFFF", 14, 1.4, 1.4, 6, 7, 9);
  const g = new THREE.PMREMGenerator(renderer), t = g.fromScene(s, .02).texture; g.dispose(); return t;
}
// Rough gem crystals: ruby = stubby hexagonal prism, diamond = worn octahedron.
export function rubyGeometry(seed = 3, detail = true) { const r = rng(seed), g = new THREE.CylinderGeometry(.62, .78, .92, 6, detail ? 2 : 1).toNonIndexed(), p = g.attributes.position, m = new Map(); for (let i = 0; i < p.count; i++) { const k = [0, 1, 2].map(a => p.getComponent(i, a).toFixed(2)).join(); if (!m.has(k)) m.set(k, [r() - .5, r() - .5, r() - .5]); const d = m.get(k); p.setXYZ(i, p.getX(i) + d[0] * .24, p.getY(i) + d[1] * .3, p.getZ(i) + d[2] * .24); } g.computeVertexNormals(); return g; }
