// Manufactured scarcity: forty-five identical stones, then two plates close and leave three in the light.
film({
  title: 'Manufactured', seconds: 8, stage: '3d', size: [1920, 1080],
  look: { light: 'pool', floor: '#0e0d0d', accent: '#9B8C87', key: '#f4f6fa', keyP: 3.2, fillP: .08, rimP: .3, rim: '#9fb0c4', backdrop: '#0B0A0A', edge: .25, haze: .03, from: [-.8, 3, 1.2] },
  lens: { blur: .5, bloom: .2, exposure: 1.3, grain: .03, vignette: .55, saturation: .85 },
  moves: {
    'shut': [{ t: 0, v: 0 }, { t: 2.3, v: 0 }, { t: 3.7, v: 1, ease: 'io', pull: .1, wind: .3, sound: 'clunk', db: 2, pitch: .8 }],
    'lift': [{ t: 0, v: 0 }, { t: 4.2, v: 0 }, { t: 4.34, v: 1, ease: 'out', sound: 'tick', db: -8, pitch: 1.3 }, { t: 5.4, v: 0, ease: 'soft', quiet: 'the tick settles' }],
  },
  follows: { rock: { of: 'shut', swing: 1.1, damp: .3, gain: .012 } },
  light: {
    key: [{ t: 0, v: 1 }, { t: 2.3, v: 1 }, { t: 3.7, v: .7, ease: 'soft' }, { t: 8, v: .85, ease: 'soft' }],
    backdrop: [{ t: 0, v: .35 }, { t: 3.7, v: .2, ease: 'soft' }],
  },
  focus: [{ t: 0, on: 'grid' }, { t: 2.4, on: 'mid', over: 1.2 }],
  camera: [
    { t: 0, look: [0, 0, .05], from: [0, 1.6, .9], wide: 7.2 },
    { t: 3.7, look: [0, 0, .05], from: [0, 1.5, .95], wide: 5.2 },
    { t: 8, look: [0, .05, -.05], from: [.1, 1.1, 1], wide: 3.0, ease: 'soft' },
  ],
  sound: { bed: { s: 'night', db: -7 }, hush: [[3.2, 3.75]], cues: [{ t: 2.4, s: 'slide', db: -4, len: 1.2, for: 'the plates start to travel' }, { t: 6.5, s: 'shimmer', db: -14, for: 'the three stones catch the light' }] },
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
    const body = hull(.19, 4, [0, .4, 0], 1.15), lift = -body.boundingBox.min.y - .003;
    const stone = D.mat('#ffffff', { vertexColors: true, rough: .2, metal: .55, clearcoat: 1, clearcoatRoughness: .1, emissive: new T.Color('#1b2128'), emissiveIntensity: 1 });
    D.grid = D.group(); D.mark('grid', D.grid); D.stones = [];
    for (let c = -7; c <= 7; c++) for (let r = 0; r < 4; r++) { const g = D.group([c * .5, lift, (r - 1.5) * .5], D.grid); g.rotation.y = .4; D.add(body, stone, [0, 0, 0], g); D.stones.push(g); if (c === 0 && r === 2) { D.mid = g; D.mark('mid', g); } }
    const slab = D.mat('#1c1b1b', { rough: .4, metal: .4, clearcoat: .5 });
    D.shL = D.group([-6, 0, 0]); D.shR = D.group([6, 0, 0]);
    D.add(D.box(6, .5, 2.2, .03), slab, [0, .25, 0], D.shL); D.add(D.box(6, .5, 2.2, .03), slab, [0, .25, 0], D.shR);
    D.add(D.box(6, .04, 2.2, .01), D.mat('#6a6666', { rough: .25, metal: .9 }), [0, .51, 0], D.shL); D.add(D.box(6, .04, 2.2, .01), D.mat('#6a6666', { rough: .25, metal: .9 }), [0, .51, 0], D.shR);
    D.add(D.box(14, .1, 3.2, .02), D.mat('#171616', { rough: .5 }), [0, -.05, 0]);
    D.dust(60, [8, 1.5, 3], [0, .6, 0], '#cfd6e0', .2);
  },
  draw(t, m, D) {
    const inner = -8 + m.shut * 7.73; D.shL.position.set(inner - 3, 0, 0); D.shR.position.set(3 - inner, 0, 0);
    D.shL.rotation.z = m.rock; D.shR.rotation.z = -m.rock;
    D.mid.position.y = D.mid.userData.base ?? (D.mid.userData.base = D.mid.position.y); D.mid.position.y = D.mid.userData.base + .004 * m.lift;
  },
});
