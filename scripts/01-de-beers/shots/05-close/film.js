// Close: the same stone, the same slab, the camera drawing back, and the one light going out.
film({
  title: 'Close', seconds: 10, stage: '3d', size: [1920, 1080],
  look: { light: 'pool', floor: '#0e0d0d', accent: '#9B8C87', key: '#f4f6fa', keyP: 3.4, fillP: .12, rimP: .5, rim: '#9fb0c4', backdrop: '#0B0A0A', edge: .3, haze: .03, from: [-1.3, 2.2, .9] },
  lens: { blur: .5, bloom: .22, exposure: 1.45, grain: .03, vignette: .55, saturation: .85 },
  moves: {
    'dia.yaw': [{ t: 0, v: 1.9 }, { t: .5, v: 1.9 }, { t: 7.8, v: 2.45, ease: 'soft', pull: .1, wind: .2, quiet: 'a slow turn, too gentle to sound' }],
    'dia.set': [{ t: 0, v: 0 }, { t: 7.9, v: 0 }, { t: 8.0, v: 1, ease: 'out', sound: 'tick', db: -9, pitch: .6 }, { t: 9.2, v: 0, ease: 'soft', quiet: 'the settle of the tick' }],
  },
  follows: { rock: { of: 'dia.set', swing: .9, damp: .25, gain: .02 } },
  light: {
    key: [{ t: 0, v: 1.25 }, { t: 5.2, v: 1.2, ease: 'soft' }, { t: 9.2, v: .09, ease: 'io', sound: 'power-down', db: -5, at: 'start' }, { t: 10, v: .07, ease: 'soft' }],
    fill: [{ t: 0, v: 1 }, { t: 5.2, v: 1 }, { t: 9.2, v: .1, ease: 'io', quiet: 'goes with the key' }],
    backdrop: [{ t: 0, v: 1 }, { t: 5.2, v: 1 }, { t: 9.2, v: .1, ease: 'io', quiet: 'goes with the key' }],
    rim: [{ t: 0, v: .8 }, { t: 5.2, v: .75 }, { t: 9.2, v: .05, ease: 'io', quiet: 'goes with the key' }],
  },
  focus: [{ t: 0, on: 'dia' }],
  camera: [
    { t: 0, look: [0, .27, 0], from: [.1, .3, 1], wide: 1.3 },
    { t: 10, look: [.05, .25, 0], from: [.3, .45, 1], wide: 2.6, ease: 'soft' },
  ],
  sound: { bed: { s: 'night', db: -6 }, hush: [[7.6, 8.9]], cues: [{ t: 0.05, s: 'rumble', db: -13, len: 3, for: 'room tone, the same as the open' }] },
  setup(D) {
    const T = D.THREE; D.floor('#0e0d0d', { rough: .35 });
    // rough crystal as a true polyhedron: octahedral faces, truncated by cube and edge planes, every offset jittered.
    const hull = (r, seed, tilt, sy) => {
      const P = [], V = T.Vector3, jit = (i) => 1 + (D.rnd(seed * 50 + i) - .5) * .2;
      const add = (x, y, z, d, i) => { const n = new V(x, y, z).normalize().applyEuler(new T.Euler(tilt[0], tilt[1], tilt[2])); n.x += (D.rnd(seed + i * 3) - .5) * .06; n.z += (D.rnd(seed + i * 3 + 1) - .5) * .06; n.normalize(); P.push({ n, d: d * r * jit(i) }); };
      let i = 0; for (const x of [-1, 1]) for (const y of [-1, 1]) for (const z of [-1, 1]) add(x, y, z, .58, i++);
      for (const a of [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]]) add(...a, .78, i++);
      for (const x of [-1, 1]) for (const y of [-1, 1]) { add(x, y, 0, .92, i++); add(x, 0, y, .92, i++); add(0, x, y, .92, i++); }
      add(0, -1, 0, .42, 99);
      for (let e = 0; e < 14; e++) add(D.rnd(seed + e * 7) - .5, D.rnd(seed + e * 7 + 2) - .5, D.rnd(seed + e * 7 + 4) - .5, .5 + D.rnd(seed + e) * .1, 60 + e);
      const pos = [], col = [];
      P.forEach((pl, k) => {
        const up = Math.abs(pl.n.y) > .9 ? new V(1, 0, 0) : new V(0, 1, 0), u = new V().crossVectors(pl.n, up).normalize(), w = new V().crossVectors(pl.n, u), c = pl.n.clone().multiplyScalar(pl.d);
        let poly = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([a, b]) => c.clone().addScaledVector(u, a * 3).addScaledVector(w, b * 3));
        P.forEach((o, j) => { if (j === k || !poly.length) return; const out = [], f = (p) => o.n.dot(p) - o.d;
          for (let m = 0; m < poly.length; m++) { const A = poly[m], B = poly[(m + 1) % poly.length], fa = f(A), fb = f(B); if (fa <= 0) out.push(A); if ((fa < 0 && fb > 0) || (fa > 0 && fb < 0)) out.push(A.clone().lerp(B, fa / (fa - fb))); } poly = out; });
        for (let m = 1; m < poly.length - 1; m++) for (const q of [poly[0], poly[m], poly[m + 1]]) { pos.push(q.x, q.y * sy, q.z); const sh = .2 + Math.pow(D.rnd(seed * 91 + k * 7 + 1), 1.3) * .9; col.push(sh * .9, sh * .95, sh); }
      });
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new T.Float32BufferAttribute(col, 3));
      // wind each triangle outward
      const a = g.attributes.position; for (let t = 0; t < a.count; t += 3) { const A = new V().fromBufferAttribute(a, t), B = new V().fromBufferAttribute(a, t + 1), C = new V().fromBufferAttribute(a, t + 2), n = new V().crossVectors(B.clone().sub(A), C.clone().sub(A)); if (n.dot(A.clone().add(B).add(C)) < 0) { a.setXYZ(t + 1, C.x, C.y, C.z); a.setXYZ(t + 2, B.x, B.y, B.z); } }
      g.computeVertexNormals(); g.computeBoundingBox(); return g;
    };
    const stone = D.stone = D.mat('#aeb4bd', { vertexColors: true, rough: .2, metal: .55, clearcoat: 1, clearcoatRoughness: .1, emissive: new T.Color('#1b2128'), emissiveIntensity: 1 });
    const body = hull(.36, 4, [0, .4, 0], 1.2); D.dia = D.group([0, -body.boundingBox.min.y - .004, 0]); D.rest = D.dia.position.y; { const a = body.attributes.position, V = D.THREE.Vector3; D.gl = { geo: body, n: [], base: Array.from(body.attributes.color.array) }; for (let t = 0; t < a.count; t += 3) { const A = new V().fromBufferAttribute(a, t), B = new V().fromBufferAttribute(a, t + 1), C = new V().fromBufferAttribute(a, t + 2); D.gl.n.push(new V().crossVectors(B.clone().sub(A), C.clone().sub(A)).normalize()); } D.gl.h = new V(-1.3, 2.2, .9).normalize().add(new V(.2, .4, 1).normalize()).normalize(); } D.mark('dia', D.dia); D.add(body, stone, [0, 0, 0], D.dia);
    D.contact(D.dia, .4, 0, .9);
    // surface: slate slab with a chamfer, a second dark slab behind, a loose fleck, for place
    const slate = D.mat('#1a1918', { rough: .5 });
    D.add(D.box(3.2, .12, 1.8, .02), slate, [0, -.06, -.1]);
    D.add(D.box(1.4, .5, .9, .03), D.mat('#121111', { rough: .6 }), [-1.7, .2, -1.4]);
    D.add(D.box(.5, .3, .4, .03), D.mat('#151414', { rough: .55 }), [1.5, .12, -1.0]);
    for (let i = 0; i < 6; i++) D.add(new T.OctahedronGeometry(.012 + D.rnd(i) * .014, 0), D.mat('#252322', { rough: .8 }), [-.5 + D.rnd(i + 20) * 1.1, .012, .3 + D.rnd(i + 40) * .5]);
    D.dust(70, [4, 1.5, 3], [0, .8, 0], '#cfd6e0', .22);
  },
  draw(t, m, D) {
    D.stone.emissiveIntensity = Math.min(1, m['light.key'] * .8);
    { const G = D.gl, c = G.geo.attributes.color, y = m['dia.yaw'], cs = Math.cos(y), sn = Math.sin(y);
      G.n.forEach((n, f) => { const nx = n.x * cs + n.z * sn, nz = -n.x * sn + n.z * cs, d = Math.max(0, nx * G.h.x + n.y * G.h.y + nz * G.h.z), k = Math.pow(d, 160) * 2.4 * (.5 + .5 * m['light.rim']); for (let v = 0; v < 3; v++) { const i = (f * 3 + v) * 3; c.setXYZ(f * 3 + v, G.base[i] + k, G.base[i + 1] + k, G.base[i + 2] + k * 1.05); } });
      c.needsUpdate = true; }
    D.dia.rotation.set(m.rock, m['dia.yaw'], 0); D.dia.position.y = D.rest + .006 * m['dia.set'];
  },
});
