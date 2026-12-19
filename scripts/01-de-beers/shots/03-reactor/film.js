// Reactor: a growth chamber, a plasma ball switched on, one crystal thickening on its plate. Clinical, inevitable.
film({
  title: 'Reactor', seconds: 10, stage: '3d', size: [1920, 1080],
  look: { light: 'backlit', floor: '#0d0d0e', accent: '#9B8C87', key: '#dfe8f5', rim: '#b8c8e0', keyP: .9, fillP: .05, rimP: 1.2, backdrop: '#0B0A0A', edge: .3, haze: .05, from: [1.2, 1.6, 1.2] },
  lens: { blur: .3, bloom: .45, exposure: 1.3, grain: .03, vignette: .55, saturation: .8 },
  moves: {
    'plasma': [{ t: 0, v: 0 }, { t: 1.5, v: 0 }, { t: 2.3, v: 1, ease: 'out', sound: 'power-up', db: -2, at: 'start' }],
    'grow': [{ t: 0, v: .22 }, { t: 2.2, v: .22 }, { t: 9.4, v: 1, ease: 'soft', pull: .04, wind: .1, sound: 'rumble', db: -8, at: 'start' }],
    'hum': [{ t: 2.3, v: 0 }, { t: 2.45, v: 1, ease: 'out', sound: 'click', db: -6, pitch: .6 }, { t: 3.2, v: 0, ease: 'soft', quiet: 'the relay settles' }],
  },
  follows: { flare: { of: 'plasma', swing: 1.3, damp: .3, gain: .12 } },
  light: {
    key: [{ t: 0, v: .6 }, { t: 2.3, v: 1 }, { t: 10, v: 1.1, ease: 'soft' }],
    glow: [{ t: 0, v: 0 }, { t: 1.5, v: 0 }, { t: 2.3, v: 1, ease: 'out' }, { t: 10, v: 1.12, ease: 'soft' }],
  },
  focus: [{ t: 0, on: 'chamber' }, { t: 1.8, on: 'crystal', over: 1 }],
  camera: [
    { t: 0, look: [0, .78, 0], from: [.35, .12, 1], wide: 3.6 },
    { t: 10, look: [0, .7, 0], from: [.12, .08, 1], wide: 1.25, ease: 'soft' },
  ],
  sound: { bed: { s: 'tense', db: -9 }, hush: [[1.3, 1.9]], cues: [{ t: 6.5, s: 'shimmer', db: -16, for: 'the plasma settles' }] },
  setup(D) {
    const T = D.THREE; D.floor('#0d0d0e', { rough: .3 });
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
    const steel = D.mat('#8d9299', { rough: .35, metal: 1 }), dark = D.mat('#17181a', { rough: .5, metal: .6 }), brass = D.mat('#6e6860', { rough: .4, metal: 1 });
    D.chamber = D.group(); D.mark('chamber', D.chamber);
    D.add(D.box(2.6, .14, 1.8, .02), dark, [0, .07, 0]);                                     // bench
    D.add(D.turned([[0, 0], [.62, 0], [.62, .06], [.58, .09], [.58, .16], [0, .16]]), steel, [0, .14, 0], D.chamber);    // lower flange
    D.add(D.turned([[0, 0], [.62, 0], [.62, .06], [.58, .09], [.58, .16], [0, .16]]), steel, [0, 1.38, 0], D.chamber);   // upper flange
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; D.add(D.turned([[0, 0], [.03, 0], [.03, .035], [0, .04]]), brass, [Math.cos(a) * .53, .3, Math.sin(a) * .53], D.chamber); D.add(D.turned([[0, 0], [.03, 0], [.03, .035], [0, .04]]), brass, [Math.cos(a) * .53, 1.54, Math.sin(a) * .53], D.chamber); }
    D.add(new T.CylinderGeometry(.5, .5, 1.24, 64, 1, true), D.mat('#cfe0f5', { rough: .05, transparent: true, opacity: .07, side: T.DoubleSide, clearcoat: 1 }), [0, .84, 0], D.chamber);   // glass
    D.add(D.turned([[0, 0], [.28, 0], [.3, .02], [.3, .12], [.1, .2], [.08, .24], [.14, .27], [0, .27]]), steel, [0, .3, 0], D.chamber);       // stage pedestal
    D.add(D.box(.46, .035, .46, .01), D.mat('#b0b4ba', { rough: .25, metal: 1 }), [0, .575, 0], D.chamber);                           // substrate plate
    D.plate = D.group([0, .5925, 0], D.chamber);
    const body = hull(.2, 7, [0, .3, 0], 1.0), lift = -body.boundingBox.min.y;
    const stone = D.mat('#ffffff', { vertexColors: true, rough: .2, metal: .5, clearcoat: 1, emissive: new T.Color('#566478'), emissiveIntensity: 1 });
    D.crystal = D.group([0, lift, 0], D.plate); D.mark('crystal', D.crystal); D.add(body, stone, [0, 0, 0], D.crystal); D.lift = lift;
    D.ball = D.glow('#9db8e8', 0); D.plasma = D.group([0, 1.17, 0], D.chamber); D.add(new T.SphereGeometry(.26, 48, 32), D.ball, [0, 0, 0], D.plasma);
    { const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d'), gr = x.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, 'rgba(190,210,245,.9)'); gr.addColorStop(.25, 'rgba(150,175,225,.35)'); gr.addColorStop(.6, 'rgba(120,150,210,.08)'); gr.addColorStop(1, 'rgba(120,150,210,0)'); x.fillStyle = gr; x.fillRect(0, 0, 256, 256);
      D.halo = new T.Sprite(new T.SpriteMaterial({ map: new T.CanvasTexture(c), transparent: true, blending: T.AdditiveBlending, depthWrite: false, opacity: 0 })); D.halo.scale.set(3.4, 3.4, 1); D.plasma.add(D.halo); }
    D.pl = new T.PointLight('#c9dcff', 0, 0, 1.2); D.pl.position.set(0, 1.0, 0); D.chamber.add(D.pl);
    // gas lines and a cabinet behind, out of focus
    D.add(D.tube([[.0, 1.54, 0], [0, 1.9, -.1], [-.6, 1.95, -.7], [-1.4, 1.5, -1.2]], .035), steel, [0, 0, 0], D.chamber);
    D.add(D.tube([[.45, .3, 0], [.9, .25, -.3], [1.3, .3, -1.0]], .03), steel, [0, 0, 0], D.chamber);
    D.add(D.box(1.8, 2.4, .6, .03), dark, [-1.5, 1.2, -2.0]); D.add(D.box(1.2, 1.8, .6, .03), dark, [1.8, .9, -2.2]);
    D.dust(50, [3, 2, 2], [0, 1, 0], '#cfd6e0', .15);
  },
  draw(t, m, D) {
    const p = m.plasma, f = Math.max(0, p + m.flare), pulse = 1 + .03 * Math.sin(t * 3.1) * p;
    D.ball.power(.4 * p * m['light.glow'] * pulse); D.pl.intensity = 4 * f * m['light.glow'] * pulse;
    D.halo.material.opacity = 1 * p * m['light.glow'] * pulse;
    D.plasma.scale.set(1 + .18 * m.flare, .8 + .1 * m.flare, 1 + .18 * m.flare);
    const g = m.grow; D.crystal.scale.set(g * 1.5, g * 1.5, g * 1.5); D.crystal.position.y = D.lift * g * 1.5; D.crystal.rotation.y = .5;
    D.plate.position.y = .5925 - .002 * m.hum;
  },
});
