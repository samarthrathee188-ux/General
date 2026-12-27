# Two men in the steel ball, cut open like a fruit: the only warm thing in seven miles of black water.
# The ball was about two metres across inside, with walls five inches thick and one small window. Light: one bulb, over their heads.
WARM = (1, .55, .20); R0, R1 = .98, 1.16
sea = water(.030, (.10, .42, .62), (-14, -6, -7), (14, 16, 8), .4)
# the shell: a thick wall, cut on a tilted plane so we look down into it
def shell():
    n, k = 160, 80; cut = .16; st = steel('shell', (.12, .125, .13), .5); P_ = Mat('cutface', (.62, .63, .64), .30, 1); g_ = P_.n('TexNoise', Scale=2.2, Detail=6); P_.l(P_.pos(), g_.inputs['Vector']); P_.l(P_.ramp(g_.outputs[0], [(.3, (.24,) * 3), (.7, (.40,) * 3)]), P_.b.inputs['Roughness']); rg = P_.n('TexWave', wave_type='RINGS', rings_direction='Y', Scale=26, Distortion=.6, Detail=2); P_.l(P_.pos(), rg.inputs['Vector']); P_.bump((rg.outputs[1], .16, .004)); pol = P_.m
    def cap(r, inner):
        a0 = math.asin(cut / r); v = []; f = []
        for i in range(k + 1):
            a = a0 + (math.pi / 2 - a0) * i / k   # from the cut to the back pole
            for j in range(n): t = 2 * math.pi * j / n; v.append((r * math.cos(a) * math.cos(t), r * math.sin(a), r * math.cos(a) * math.sin(t)))
        for i in range(k):
            for j in range(n): q = (i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j); f.append(q if inner else q[::-1])
        return v, f
    a = mesh('inner', *cap(R0, 1), PAINT); b = mesh('outer', *cap(R1, 0), st)
    ri, ro = math.sqrt(R0 ** 2 - cut ** 2), math.sqrt(R1 ** 2 - cut ** 2); v = [(r * math.cos(2 * math.pi * j / n), cut, r * math.sin(2 * math.pi * j / n)) for r in (ri, ri + .012, ro - .012, ro) for j in range(n)]
    v = [(x, y - (.0 if i // n in (0, 3) else .010), z) for i, (x, y, z) in enumerate(v)]
    c = mesh('cut', v, [(i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n) for i in range(3) for j in range(n)], pol); return [a, b, c]
W_ = Mat('paint', (.84, .60, .31), .55); n_ = W_.noise(1.6, 8, .6); W_.color(n_, [(.30, (.58, .38, .17)), (.52, (.84, .60, .31)), (.75, (.92, .69, .38))]).bump((W_.noise(9, 6, .6), .10, .006)); PAINT = W_.m
B = shell()
# what is bolted to the walls: boxes, dials, bottles, pipes, one window
dk = steel('kit', (.10, .105, .10), .4); gr = Mat('green', (.10, .15, .11), .5).m; br = Mat('brass', (.75, .52, .20), .28, 1).m; wh = Mat('dial', (.34, .30, .22), .4).m; face = glow('lit', (1, .50, .12), 2.2)
def on(lon, lat, r=.90): a, b = math.radians(lon), math.radians(lat); return (r * math.cos(b) * math.sin(a), .10 + r * math.cos(b) * math.cos(a) * .92, r * math.sin(b)), a
random.seed(3)
for lon, lat, w, h in [(-38, 28, .22, .17), (-14, 36, .20, .13), (12, 34, .24, .15), (36, 26, .20, .20), (-30, 2, .18, .22), (28, 0, .20, .20), (0, 12, .22, .16), (-4, -10, .20, .12)]:
    p, a = on(lon, lat, .86); prim('cube', random.choice([dk, gr, dk]), p, (math.radians(lat), 0, -a), (w, .12, h), bevel=.008, size=1)
    for q in range(random.randint(1, 3)):
        ox = (q - .8) * w * .3; c = (p[0] + ox * math.cos(a), p[1] - .068 - .0 * q, p[2] + random.uniform(-.2, .2) * h); s = random.uniform(.014, .024); prim('cylinder', br, c, (math.pi / 2 + math.radians(lat) * .6, 0, -a), radius=s * 1.15, depth=.02, vertices=40); prim('cylinder', random.choice([wh, face]), (c[0], c[1] - .012, c[2]), (math.pi / 2 + math.radians(lat) * .6, 0, -a), radius=s, depth=.006, vertices=40)
# the white perforated uprights in the 1960 photograph
rk = Mat('rack', (.86, .80, .68), .5).m; ho = Mat('hole', (.01, .008, .006), .9).m
for x in (-.40, .40):
    prim('cube', rk, (x, .60, .05), scale=(.060, .012, 1.30), size=1); prim('cube', rk, (x + .030 * (1 if x > 0 else -1), .625, .05), scale=(.010, .06, 1.30), size=1)
    for k in range(17): prim('cylinder', ho, (x, .592, -.55 + .075 * k), (math.pi / 2, 0, 0), radius=.0125, depth=.006, vertices=24)
for z in (.20, -.16): prim('cube', rk, (0, .62, z), scale=(.80, .05, .018), size=1)
for x in (-.60, .62): prim('cylinder', gr, (x, .52, -.18), radius=.075, depth=.55, vertices=48, bevel=.03); prim('uv_sphere', gr, (x, .52, .10), radius=.075); prim('cylinder', br, (x, .52, .20), radius=.018, depth=.08)
for k in range(9):
    a = math.radians(-60 + 15 * k); prim('torus', dk, (0, .15 + .02 * k, 0), (math.pi / 2, 0, 0), major_radius=.93 - .02 * k, minor_radius=.010 + .004 * (k % 3), major_segments=128)
port((0, .80, .02), .085, 0, steel('ring', (.16, .15, .13), .4)); prim('cylinder', Mat('black', (.002, .004, .007), .05).m, (0, .86, .02), (math.pi / 2, 0, 0), radius=.09, depth=.02)
prim('cube', steel('deck', (.13, .12, .11), .6), (0, .62, -.80), scale=(1.15, .80, .03), size=1)
# ---- two men, knee to knee
def body(x, face_, seed, coat, hair, lean=0, look_=0, arm=0):
    s = face_; mb = D.metaballs.new('m'); mb.resolution = mb.render_resolution = .020; mb.threshold = .34; o = D.objects.new('m', mb); S.collection.objects.link(o); part = []
    def b(px, py, pz, r, sx=1, sy=1, sz=1): e = mb.elements.new(type='ELLIPSOID'); e.co = (px, py, pz); e.radius = r; e.size_x, e.size_y, e.size_z = sx, sy, sz
    def limb(p, q, r0, r1, n=7):
        for i in range(n): t = i / (n - 1); b(*[p[j] + (q[j] - p[j]) * t for j in range(3)], r0 + (r1 - r0) * t)
    hip = (0, 0, 0); sh = (.10 * lean * 4 + .02, 0, .50); limb(hip, (.02 + .2 * lean, 0, .28), .22, .215, 5); limb((.02 + .2 * lean, 0, .28), sh, .215, .20, 5)
    for z in (-1, 1):
        limb((sh[0], .15 * z, sh[2] - .02), (sh[0] + .03, .17 * z, sh[2] - .04), .12, .12, 3)
        kn = (.43, .09 * z, .20 + .02 * z); limb((.02, .08 * z, .0), kn, .135, .095, 8); limb(kn, (.38, .09 * z, -.22), .085, .060, 8); limb((.38, .09 * z, -.25), (.50, .09 * z, -.27), .058, .045, 4)
        el = (sh[0] + .14 + .05 * arm * (z < 0), .20 * z, .24 + .10 * arm * (z < 0)); ha = (sh[0] + .36, .11 * z, .26 + .20 * arm * (z < 0)); limb((sh[0], .17 * z, sh[2] - .05), el, .082, .066, 7); limb(el, ha, .062, .046, 7); b(ha[0] + .04, ha[1], ha[2], .060, 1, .7, .8)
    C.view_layer.update(); me = D.meshes.new_from_object(o.evaluated_get(C.evaluated_depsgraph_get())); D.objects.remove(o)
    v = np.array([q.co[:] for q in me.vertices]); nn = np.array([q.normal[:] for q in me.vertices]); v += nn * (.020 * fbm(v * np.array([5, 5, 8]) + seed, 4, True) + .008 * fbm(v * 17 + seed, 3))[:, None]; me.vertices.foreach_set('co', v.ravel()); me.shade_smooth()
    wo = Mat('wool%d' % seed, coat, .92); wo.bump((wo.noise(60, 4, .8), .6, .006)); pa = Mat('pants%d' % seed, tuple(.62 * c for c in coat), .9); sk = Mat('skin%d' % seed, (.055, .026, .015), .62); me.materials.clear(); [me.materials.append(q.m) for q in (wo, pa, sk)]
    for p in me.polygons: q = v[list(p.vertices)].mean(0); p.material_index = 2 if q[0] > sh[0] + .335 and q[2] > .20 and q[0] < sh[0] + .5 and abs(q[1]) < .2 and q[2] > .22 + .0 and not (q[0] > .30 and q[2] < .30 and abs(q[1] - .09) < .0) and q[2] > .235 else 1 if q[2] < .10 + .10 * math.sin(3 * q[0] + 1.2) and q[0] > -.4 else 0
    E = D.objects.new('man', me); S.collection.objects.link(E); E.location = (x, .52, -.44); E.rotation_euler = (0, 0, 0 if s > 0 else math.pi); E.scale = (.92,) * 3
    # the head: built facing +x, then turned
    h = D.metaballs.new('h'); h.resolution = h.render_resolution = .010; h.threshold = .35; q = D.objects.new('h', h); S.collection.objects.link(q)
    def e(px, py, pz, r, sx, sy, sz): k = h.elements.new(type='ELLIPSOID'); k.co = (px, py, pz); k.radius = r; k.size_x, k.size_y, k.size_z = sx, sy, sz
    e(-.02, 0, .045, .155, .92, .76, .80); e(.035, 0, -.045, .115, .72, .72, .88); e(.070, 0, -.085, .055, .8, .9, .7); e(.088, 0, -.010, .025, 1.1, .55, 1.1); e(.080, 0, .030, .050, .7, 1.4, .45); e(.086, 0, -.050, .030, .8, 1.2, .5); e(-.03, 0, -.13, .085, .8, .8, 1.3)
    for z in (-1, 1): e(-.01, .098 * z, -.01, .034, .8, .4, 1.2)
    C.view_layer.update(); hm = D.meshes.new_from_object(q.evaluated_get(C.evaluated_depsgraph_get())); D.objects.remove(q); w = np.array([a.co[:] for a in hm.vertices]); m = np.array([a.normal[:] for a in hm.vertices]); hr = (w[:, 2] > .065 - .50 * np.clip(-w[:, 0] - .0, 0, .2)) & (w[:, 0] < .072 + .1 * (w[:, 2] - .10)); w += m * (np.where(hr, .012 + .010 * fbm(w * 40 + seed, 3), .0012 * fbm(w * 60, 3)))[:, None]; hm.vertices.foreach_set('co', w.ravel()); hm.shade_smooth()
    ha_ = Mat('hair%d' % seed, hair, .6); ha_.bump((ha_.noise(90, 5, .8), .8, .004)); hm.materials.clear(); hm.materials.append(sk.m); hm.materials.append(ha_.m)
    for p in hm.polygons: p.material_index = int(hr[list(p.vertices)].mean() > .5)
    Hd = D.objects.new('head', hm); S.collection.objects.link(Hd); Hd.location = (x + s * .92 * (sh[0] + .05), .52, -.44 + .92 * (sh[2] + .225)); Hd.rotation_euler = (0, -look_ if s > 0 else -look_, 0 if s > 0 else math.pi); Hd.scale = (1.02,) * 3
EMPTY = '--empty' in sys.argv      # for pack/inball.py: the ring alone, with its bolts; the real men go inside
if not EMPTY: body(-.62, 1, 5, (.006, .008, .013), (.004, .003, .003), .07, .42, 1)
if not EMPTY: body(.62, -1, 11, (.012, .008, .005), (.007, .005, .003), .11, .36, 0)
if EMPTY:
    bo = Mat('bolt', (.55, .56, .57), .32, 1).m
    for k in range(20): t = 2 * math.pi * (k + .5) / 20; prim('cylinder', bo, (1.066 * math.cos(t), .135, 1.066 * math.sin(t)), (math.pi / 2, 0, t), vertices=6, radius=.034, depth=.05, bevel=.006)
# ---- light
bulb = (0.02, .50, .70); prim('uv_sphere', glow('bulb', (1, .78, .48), 60), bulb, radius=.035); prim('cone', dk, (bulb[0], bulb[1], bulb[2] + .05), radius1=.075, radius2=.02, depth=.06, vertices=40)
lamp('POINT', (bulb[0], bulb[1] - .03, bulb[2] - .05), 30, WARM, size=.06); lamp('POINT', (0, .72, -.28), 34, (1, .46, .14), size=.18); lamp('POINT', (0, .68, .40), 30, (1, .50, .17), size=.15); lamp('AREA', (0, -2.4, .9), .5, (1, .62, .34), at=(0, .4, 0), size=1.4)
lamp('AREA', (-3.4, -3.2, 3.6), 330, (.80, .90, 1), at=(0, .1, .1), size=1.6); lamp('SPOT', (-5, -1.5, 4.5), 900, (.30, .62, 1), at=(0, .4, .2), size=.6, angle=34); lamp('SPOT', (5, 6, 5), 1500, (.22, .55, 1), at=(0, .6, 0), size=.8, angle=36)
snow(420, (-7, 7, -2.5, 5, -3.5, 3.5), .005, 3)
CX = opt('cx', .80); camera((CX * .9, -6.2, .38), (CX, .3, .0), opt('lens', 57), focus=6.7, f=4)
