# THE WINDOW BROKE: the pane in the flooded tunnel, six miles down, with the dark on the other side
st = steel('wall', (.10, .115, .125)); ri = steel('ring', (.19, .19, .18), .33)
n = 420; u, w = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n)); x, z = 3.6 * u.ravel(), 2.7 * w.ravel(); d = np.hypot(x, z); y = .06 * (x * .3) ** 2 + .012 * fbm(np.stack([x, 0 * x, z], 1) * 1.4, 4); ok = d > .97; f = grid(n, n); f = f[ok[f].all(1)]; mesh('wall', np.stack([x, y, z], 1), f, st); port((0, .02, 0), .92, st, ri)
nn = 128; mesh('tube', [(.95 * math.cos(t), h, .95 * math.sin(t)) for h in (0, .55) for t in np.linspace(0, 2 * math.pi, nn, endpoint=False)], [(j, (j + 1) % nn, nn + (j + 1) % nn, nn + j) for j in range(nn)], ri)
g = D.materials.new('glass'); g.use_nodes = True; q = g.node_tree.nodes['Principled BSDF']; q.inputs['Transmission Weight'].default_value = 1; q.inputs['Roughness'].default_value = .01; q.inputs['IOR'].default_value = 1.08; q.inputs['Coat Weight'].default_value = 0; prim('cylinder', g, (0, .10, 0), (math.pi / 2, 0, 0), radius=.95, depth=.03, vertices=128)
cm = Mat('crack', (.85, .97, 1), .25, Transmission_Weight=.25); cm.b.inputs['Emission Color'].default_value = (.55, .88, 1, 1); cm.b.inputs['Emission Strength'].default_value = .35; hit = np.array([.24, .10]); V, Fc = [], []
def crackline(p, a, L, wd, depth=0):
    p = np.array(p, float); pts = [p.copy()]; s = 0
    while s < L and np.hypot(*p) < .93:
        h = random.uniform(.03, .09); a += random.gauss(0, .055 if depth == 0 else .10); p = p + h * np.array([math.cos(a), math.sin(a)]); s += h; pts.append(p.copy())
        if depth < 2 and random.random() < .075: crackline(p, a + random.choice((-1, 1)) * random.uniform(.25, .6), L * random.uniform(.25, .6), wd * .55, depth + 1)
    m = len(pts)
    for i in range(m - 1):
        a0, b0 = pts[i], pts[i + 1]; t = (b0 - a0) / (np.hypot(*(b0 - a0)) + 1e-9); nr = np.array([-t[1], t[0]]); w0, w1 = wd * (1 - i / m) ** .7 * random.uniform(.5, 1.3), wd * (1 - (i + 1) / m) ** .7 * random.uniform(.5, 1.3); k = len(V); dy = random.uniform(-.02, .02)
        V.extend([(a0[0] - nr[0] * w0, .075 + dy, a0[1] - nr[1] * w0), (a0[0] + nr[0] * w0, .085 - dy, a0[1] + nr[1] * w0), (b0[0] + nr[0] * w1, .085 - dy, b0[1] + nr[1] * w1), (b0[0] - nr[0] * w1, .075 + dy, b0[1] - nr[1] * w1)]); Fc.append((k, k + 1, k + 2, k + 3))
for i in range(17): crackline(hit, 2 * math.pi * i / 17 + random.uniform(-.14, .14), random.choice((.5, .9, 1.9, 1.9)), random.uniform(.0045, .0095))
for r in (.045, .075, .12, .19):                       # short arcs between the long lines
    for i in range(int(5 + r * 9)):
        a = random.uniform(0, 6.3); w = random.uniform(.25, .8); P = [hit + r * (1 + .10 * math.sin(3 * q + i)) * np.array([math.cos(q), math.sin(q)]) for q in np.linspace(a, a + w, 7)]
        for p0, p1 in zip(P[:-1], P[1:]):
            if max(np.hypot(*p0), np.hypot(*p1)) > .92: continue
            t = (p1 - p0) / np.hypot(*(p1 - p0)); nr = np.array([-t[1], t[0]]) * random.uniform(.0018, .0036); k = len(V); V.extend([(p0[0] - nr[0], .07, p0[1] - nr[1]), (p0[0] + nr[0], .08, p0[1] + nr[1]), (p1[0] + nr[0], .08, p1[1] + nr[1]), (p1[0] - nr[0], .07, p1[1] - nr[1])]); Fc.append((k, k + 1, k + 2, k + 3))
for i in range(60): a = random.uniform(0, 6.3); r = random.random() ** 1.6 * .075; crackline(hit + r * np.array([math.cos(a), math.sin(a)]), random.uniform(0, 6.3), .05, .004, 2)
sh = Mat('shard', (.55, .85, 1), .12, Transmission_Weight=.75, Alpha=.35).m; sv, sf = [], []   # a few loose splinters catch the light
for i in range(26):
    a0 = random.uniform(0, 6.3); r0, r1 = sorted((random.uniform(.03, .30), random.uniform(.06, .55))); w = random.uniform(.06, .22); k = len(sv); q = [hit + r0 * np.array([math.cos(a0), math.sin(a0)]), hit + r1 * np.array([math.cos(a0), math.sin(a0)]), hit + r1 * np.array([math.cos(a0 + w), math.sin(a0 + w)])]
    if max(np.hypot(*t) for t in q) > .92: continue
    sv.extend([(t[0], .06 + random.uniform(-.025, .025), t[1]) for t in q]); sf.append((k, k + 1, k + 2))
mesh('shards', sv, sf, sh, False)
mesh('cracks', V, Fc, cm.m, False)
R = rock(); G = floor(-16, 16, 3, 50, amp=.5); G.location.z = -3.2; wall(-1, 2, 60, 34, 8, 5, R, seed=1); wall(1, 2, 60, 34, 9.5, 5.5, R, seed=2)
for o in S.objects:
    if o.name.startswith('wall') and o.location.length == 0 and len(o.data.vertices) > 190000: o.location.z = -4
lamp('AREA', (6, 30, 18), 1500, (.04, .34, .76), (0, 8, 0), 14); lamp('SPOT', (2.4, 2.4, 2.6), 15000, (.72, .93, 1), (-2.2, 7, -3.4), .05, 26, .4); pass
lamp('AREA', (-3.4, -2.0, 2.2), 90, (1, .70, .42), (0, 0, 0), .8); lamp('AREA', (3.4, -1.8, -1.0), 40, (.35, .75, 1), (0, 0, 0), .8)
snow(500, (-4, 4, .8, 9, -3, 4), .012); water(.040, (.10, .42, .62), (-22, .7, -8), (22, 62, 40))
camera((-.35, -4.7, .10), (-.30, 0, .62), 31)
