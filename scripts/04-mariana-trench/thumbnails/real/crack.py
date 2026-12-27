# The bang past thirty thousand feet: a window has split. Black water behind it, one warm bulb on our side, nothing else.
from collections import defaultdict
ring = steel('ring', (.24, .22, .19), .36, 1); P0 = (1.05, 1.2, .10); RAD = .92
plate = steel('bulkhead', (.15, .14, .125), .55); w0 = prim('cube', plate, (0, 1.42, 0), scale=(9, .25, 6), size=1)
b = prim('cylinder', plate, (P0[0], 1.42, P0[2]), (math.pi / 2, 0, 0), radius=RAD * 1.0, depth=1, vertices=128); q = w0.modifiers.new('h', 'BOOLEAN'); q.operation = 'DIFFERENCE'; q.object = b; b.hide_render = True
port(P0, RAD, 0, ring)
for x, z in [(x * .42 - 3, z) for x in range(16) for z in (-1.62, 1.62)]: prim('uv_sphere', ring, (x, 1.28, z), scale=(1, .5, 1), radius=.045)
gl = Mat('glass', (.004, .010, .016), .06, 0, Coat_Weight=1.0, Coat_Roughness=.03); G_ = gl.n('TexGradient', gradient_type='SPHERICAL'); mp = gl.n('Mapping'); mp.inputs['Location'].default_value = (.10, .42, 0); mp.inputs['Scale'].default_value = (.95, .95, .95); gl.l(gl.pos(), mp.inputs['Vector']); gl.l(mp.outputs[0], G_.inputs['Vector']); gl.l(gl.ramp(G_.outputs[0], [(0, (.000, .004, .012)), (.45, (.002, .030, .065)), (1, (.010, .16, .27))]), gl.b.inputs['Emission Color']); gl.b.inputs['Emission Strength'].default_value = .85
fl_ = glow('bits', (.55, .80, .90), .9)
for k in range(46):
    a, q_ = random.uniform(0, 6.28), RAD * .95 * random.random() ** .5; prim('uv_sphere', fl_, (P0[0] + q_ * math.cos(a), P0[1] + .066, P0[2] + q_ * math.sin(a)), radius=random.uniform(.002, .0065), segments=8, ring_count=6)
prim('cylinder', gl.m, (P0[0], P0[1] + .10, P0[2]), (math.pi / 2, 0, 0), radius=RAD * 1.05, depth=.06, vertices=160)
# the break: it cracked and it held. A star near one side; a few long arms cross the window, the rest die out inside the thick plastic
random.seed(33); seg = []; O = (P0[0] + .20, P0[2] + .20)
def inside(x, z): return math.hypot(x - P0[0], z - P0[2]) < RAD * 1.0
def arm(x, z, a, w, n, dep=0):
    a0 = a; pts = [(x, z)]; k = 0; w0 = w
    while inside(x, z) and k < n:
        a += random.gauss(0, .05) + .15 * (a0 - a); st = random.uniform(.045, .10); u, t = x + st * math.cos(a), z + st * math.sin(a); w1 = w0 * (1 - (k + 1) / n) ** .8 + .0015; seg.append((x, z, u, t, w, w1)); x, z, w = u, t, w1; k += 1; pts.append((x, z))
        if dep < 2 and k > 1 and random.random() < .10: arm(x, z, a + random.choice((-1, 1)) * random.uniform(.25, .60), w * .6, random.randint(3, 8), dep + 1)
    return pts
LONG = [(205, .046, 19), (238, .036, 15), (283, .032, 13), (168, .024, 11), (28, .030, 9), (95, .024, 8), (330, .020, 9), (128, .014, 6), (60, .012, 5), (262, .012, 6), (185, .012, 7)]
R = sorted((math.radians(a), arm(*O, math.radians(a), w, n)) for a, w, n in LONG)
for k in range(len(R)):                    # short ties close to the star
    for d in (2, 4, 7):
        p, q = R[k][1], R[(k + 1) % len(R)][1]
        if len(p) > d and len(q) > d and random.random() < {2: .85, 4: .70, 7: .45}[d]: (x, z), (u, v_) = p[d], q[d]; m_ = ((x + u) / 2 + random.uniform(-.02, .02), (z + v_) / 2 + random.uniform(-.02, .02)); seg += [(x, z, *m_, .006, .003), (*m_, u, v_, .003, .007)]
v = []; f = []; y = P0[1] + .055
for x, z, u, w, a, c in seg:
    d = math.hypot(u - x, w - z) + 1e-6; nx, nz = -(w - z) / d, (u - x) / d; i = len(v); v += [(x + nx * a / 2, y, z + nz * a / 2), (x - nx * a / 2, y, z - nz * a / 2), (u - nx * c / 2, y, w - nz * c / 2), (u + nx * c / 2, y, w + nz * c / 2)]; f.append((i, i + 1, i + 2, i + 3))
def ice(name, col, lo, hi, scale):        # light caught in a break: never even, bright here and gone there
    m = Mat(name, (0, 0, 0)); n = m.noise(scale, 6, .75, .6); r = m.n('MapRange'); r.inputs[1].default_value, r.inputs[2].default_value, r.inputs[3].default_value, r.inputs[4].default_value = .36, .66, lo, hi; m.l(n, r.inputs[0]); m.l(r.outputs[0], m.b.inputs['Emission Strength']); m.b.inputs['Emission Color'].default_value = (*col, 1); return m
mesh('crack', v, f, ice('crack', (.88, .96, 1), 1.6, 8, 5).m, False)
def veil(name, col, lo, hi, alpha):       # the broken faces inside the thick plastic, seen through it
    m = ice(name, col, lo, hi, 7); a = m.noise(10, 5, .7); r = m.n('MapRange'); r.inputs[1].default_value, r.inputs[2].default_value, r.inputs[3].default_value, r.inputs[4].default_value = .40, .70, 0, alpha; m.l(a, r.inputs[0]); m.l(r.outputs[0], m.b.inputs['Alpha']); return m.m
v = []; f = []
for x, z, u, w, a, c in seg:
    if a < .0045: continue
    k = random.uniform(.7, 1.3) * (.012 + 1.9 * a); s_ = 1 if (x - O[0]) * (w - z) - (z - O[1]) * (u - x) > 0 else -1; d = math.hypot(u - x, w - z) + 1e-6; nx, nz = -(w - z) / d * s_, (u - x) / d * s_; i = len(v); v += [(x, y + .004, z), (u, y + .004, w), (u + nx * k, y + .034, w + nz * k), (x + nx * k, y + .034, z + nz * k)]; f.append((i, i + 1, i + 2, i + 3))
mesh('faces', v, f, veil('faces', (.70, .90, 1), .20, 1.9, .70), False)
v = []; f = []
for k in range(34):   # crushed flakes round the start
    a, r = random.uniform(0, 6.28), .12 * random.random() ** 1.2; cx, cz = O[0] + r * math.cos(a), O[1] + r * math.sin(a); s = random.uniform(.006, .030) * (1.2 - 5 * r); i = len(v); t = random.uniform(0, 6.28); v += [(cx + s * math.cos(t + q * 2.1), y + .002, cz + s * math.sin(t + q * 2.1) * random.uniform(.5, 1)) for q in range(3)]; f.append((i, i + 1, i + 2))
mesh('flakes', v, f, ice('flake', (.80, .92, 1), .2, 4.5, 14).m, False)
lamp('POINT', (-1.9, .45, 1.9), 190, (1, .46, .13), size=.12); lamp('SPOT', (2.9, -2.2, 2.6), 760, (1, .60, .28), at=(1.15, 1.2, .1), size=.35, angle=40, blend=.6); g_ = lamp('POINT', (P0[0] - .25, P0[1] - .55, P0[2] + .1), 26, (.70, .88, 1), size=.2); g_.visible_glossy = False
camera((-.30, -4.45, .20), (-.26, 1.0, .05), opt('lens', 48), focus=5.7, f=2.4)
