// Counter: a solitaire in a retail case, under one jeweller's lamp. Cold, not romantic.
film({
  title: 'Counter', seconds: 8, stage: '3d', size: [1920, 1080],
  look: { light: 'pool', floor: '#0e0d0d', accent: '#9B8C87', key: '#f1f5fb', keyP: 3.6, fillP: .06, rimP: .6, rim: '#9fb0c4', backdrop: '#0B0A0A', edge: .22, haze: .05, from: [.1, 3, .5] },
  lens: { blur: .18, bloom: .3, exposure: 1.3, grain: .03, vignette: .55, saturation: .8 },
  moves: {
    'ring.yaw': [{ t: 0, v: .25 }, { t: .6, v: .25 }, { t: 7.5, v: 1.15, ease: 'soft', pull: .06, wind: .12, sound: 'tick', db: -12, pitch: .8, at: 'start' }],
  },
  follows: { sway: { of: 'ring.yaw', swing: 1.0, damp: .3, gain: .015 } },
  light: {
    key: [{ t: 0, v: .6 }, { t: 1.0, v: .6 }, { t: 1.5, v: 1.05, ease: 'snap' }, { t: 8, v: 1.0, ease: 'soft' }],
    rim: [{ t: 0, v: .8 }, { t: 8, v: 1.2, ease: 'soft', sound: 'shimmer', db: -15, at: 5.5 }],
  },
  focus: [{ t: 0, on: 'ring' }],
  camera: [
    { t: 0, look: [-.04, .5, 0], from: [-.5, .2, 1], wide: 1.75 },
    { t: 8, look: [.0, .5, 0], from: [.3, .12, 1], wide: .95, ease: 'soft' },
  ],
  sound: { bed: { s: 'night', db: -8 }, hush: [], cues: [{ t: 1.5, s: 'click', db: -4, pitch: .7, for: 'the jeweller\'s lamp comes on' }, { t: 0.1, s: 'rumble', db: -16, len: 3, for: 'shop room tone' }] },
  setup(D) {
    const T = D.THREE; D.floor('#0e0d0d', { rough: .3 });
    const plat = D.mat('#d8dbe0', { rough: .2, metal: .55, clearcoat: .6 }), pad = D.mat('#141313', { rough: .9 }), steel = D.mat('#34363a', { rough: .3, metal: 1 });
    // the case: black counter top, a velvet pad, a glass hood, a metal rim
    D.add(D.box(5, .5, 2.4, .02), D.mat('#111010', { rough: .35, metal: .2 }), [0, -.25, 0]);
    D.add(D.box(1.0, .05, .6, .02), steel, [0, .02, 0]);
    D.add(D.box(.9, .09, .5, .035), pad, [0, .07, 0]);
    D.cushion = D.group([0, .12, 0]);
    D.add(D.box(.26, .12, .2, .05), pad, [0, .03, 0], D.cushion);
    // ring: a flat-sided platinum band, a basket of four prongs, a brilliant stone
    D.ring = D.group([0, .12, 0]); D.mark('ring', D.ring);
    const band = new T.TorusGeometry(.2, .03, 20, 72); D.add(band, plat, [0, .2, 0], D.ring);
    D.add(new T.TorusGeometry(.2, .012, 12, 72), D.mat('#eceef1', { rough: .12, metal: .6 }), [0, .2, .012], D.ring);
    D.add(D.turned([[0, 0], [.05, 0], [.06, .03], [.04, .07], [0, .07]]), plat, [0, .39, 0], D.ring);
    const prong = (a) => D.add(D.tube([[Math.cos(a) * .035, .0, Math.sin(a) * .035], [Math.cos(a) * .085, .1, Math.sin(a) * .085], [Math.cos(a) * .095, .15, Math.sin(a) * .095]], .008), plat, [0, .43, 0], D.ring);
    [.78, 2.36, 3.93, 5.5].forEach(prong);
    // brilliant: crown and pavilion with 16 flat facets, vertex colours animated for sparkle
    const prof = [[0, -.1], [.05, -.06], [.12, -.01], [.16, .03], [.155, .045], [.1, .09], [.06, .1], [0, .1]].map(([r, y]) => new T.Vector2(r * 1.0, y * 1.0));
    let g = new T.LatheGeometry(prof, 24).toNonIndexed(); g.computeVertexNormals();
    const cnt = g.attributes.position.count; g.setAttribute('color', new T.Float32BufferAttribute(new Float32Array(cnt * 3).fill(1), 3));
    D.gem = g; D.gemN = []; { const a = g.attributes.position, V = T.Vector3; for (let t = 0; t < cnt; t += 3) { const A = new V().fromBufferAttribute(a, t), B = new V().fromBufferAttribute(a, t + 1), C = new V().fromBufferAttribute(a, t + 2); D.gemN.push(new V().crossVectors(B.clone().sub(A), C.clone().sub(A)).normalize()); } }
    D.gemBase = []; for (let f = 0; f < cnt / 3; f++) D.gemBase.push(.3 + Math.pow(D.rnd(f * 3 + 5), 1.2) * .7);
    D.gemMat = D.mat('#ffffff', { vertexColors: true, rough: .12, metal: .6, clearcoat: 1, emissive: new T.Color('#2c3745'), emissiveIntensity: 1, side: T.DoubleSide });
    D.add(g, D.gemMat, [0, .47, 0], D.ring); D.gemH = new T.Vector3(.4, 2.4, .9).normalize().add(new T.Vector3(.1, .3, 1).normalize()).normalize();
    D.contact(D.ring, .35, .12, .8);
    // the case behind: a glass hood edge, a second pad with a ring slotted in, out of focus
    D.add(new T.BoxGeometry(5, .015, .015), steel, [0, .9, .9]); D.add(new T.BoxGeometry(.015, 1.3, .015), steel, [-1.4, .5, .9]); D.add(new T.BoxGeometry(.015, 1.3, .015), steel, [1.4, .5, .9]);
    D.add(new T.BoxGeometry(2.8, 1.3, .01), D.mat('#cfe0f5', { transparent: true, opacity: .05, rough: .05 }), [0, .5, .9]);
    for (let i = 0; i < 5; i++) { const x = -1.9 + i * .95, z = -.95; D.add(D.box(.6, .08, .4, .02), pad, [x, .04, z]); const rg = D.group([x, .08, z]); rg.rotation.y = .3 * i; D.add(new T.TorusGeometry(.15, .016, 14, 48), plat, [0, .16, 0], rg); D.add(new T.SphereGeometry(.04 + D.rnd(i) * .02, 14, 10), D.mat('#e6e9ee', { rough: .1, metal: 1 }), [0, .33, 0], rg); }
    D.add(D.box(6, 2.4, .3, .02), D.mat('#0e0d0d', { rough: .6 }), [0, 1.2, -1.6]);
    D.dust(70, [3, 1.5, 2], [0, .5, 0], '#cfd6e0', .22);
  },
  draw(t, m, D) {
    D.ring.rotation.set(m.sway * .6, m['ring.yaw'] + m.sway, 0);
    const c = D.gem.attributes.color, y = m['ring.yaw'] + m.sway, cs = Math.cos(y), sn = Math.sin(y), H = D.gemH, k0 = .4 + .6 * m['light.rim'];
    D.gemN.forEach((n, f) => { const nx = n.x * cs + n.z * sn, nz = -n.x * sn + n.z * cs, d = Math.max(0, nx * H.x + n.y * H.y + nz * H.z), k = Math.pow(d, 60) * 5 * k0, b = D.gemBase[f]; for (let v = 0; v < 3; v++) c.setXYZ(f * 3 + v, b + k, b + k, b + k * 1.05); });
    c.needsUpdate = true;
  },
});
