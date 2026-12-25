"""Realistic stills for the Mariana thumbnails, path traced in Blender Cycles on the CPU (pip install bpy).
python sea.py <alone|window|crack> out.png [--w 1920] [--spp 160]"""
import sys, math, random
import numpy as np, bpy
from mathutils import Vector, Matrix

def opt(k, d): return type(d)(sys.argv[sys.argv.index('--' + k) + 1]) if '--' + k in sys.argv else d
SHOT, OUT, W, SPP = sys.argv[1], sys.argv[2], opt('w', 1920), opt('spp', 160)
bpy.ops.wm.read_factory_settings(use_empty=True)
C, D = bpy.context, bpy.data; S = C.scene
rng = np.random.default_rng(7); random.seed(7)

# ---- noise -----------------------------------------------------------------
_P = np.concatenate([rng.permutation(256)] * 3); _G = rng.normal(size=(256, 3)); _G /= np.linalg.norm(_G, axis=1)[:, None]
def perlin(p):
    i = np.floor(p).astype(int); f = p - i; u = f * f * f * (f * (f * 6 - 15) + 10); i &= 255; r = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                g = _G[_P[_P[_P[i[:, 0] + a] + i[:, 1] + b] + i[:, 2] + c]]
                w = (u[:, 0] if a else 1 - u[:, 0]) * (u[:, 1] if b else 1 - u[:, 1]) * (u[:, 2] if c else 1 - u[:, 2])
                r = r + w * np.einsum('ij,ij->i', g, f - np.array([a, b, c]))
    return r * 1.5
def fbm(p, o=5, ridge=False):
    r = 0; a = 1; s = 0
    for k in range(o):
        n = perlin(p * 2 ** k + 17.3 * k); n = (1 - 2 * np.abs(n)) if ridge else n; r = r + a * n; s += a; a *= .5
    return r / s

# ---- mesh and material helpers ----------------------------------------------
def mesh(name, v, f, m, smooth=True):
    me = D.meshes.new(name); me.from_pydata([tuple(x) for x in v], [], [tuple(int(k) for k in q) for q in f]); me.materials.append(m)
    if smooth: me.shade_smooth()
    o = D.objects.new(name, me); S.collection.objects.link(o); return o
def grid(nu, nv):
    a = np.arange(nu * nv).reshape(nv, nu); return np.stack([a[:-1, :-1], a[:-1, 1:], a[1:, 1:], a[1:, :-1]], -1).reshape(-1, 4)
def prim(fn, m, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1), parent=None, bevel=0, **k):
    getattr(bpy.ops.mesh, 'primitive_' + fn + '_add')(location=loc, rotation=rot, **k); o = C.object; o.scale = scale; o.data.materials.append(m); o.data.shade_smooth()
    if bevel: b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 3; b.limit_method = 'ANGLE'
    if parent: o.parent = parent
    return o
class Mat:
    def __init__(s, name, col, rough=.6, metal=0, **k):
        s.m = D.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.b = s.t.nodes['Principled BSDF']; s.b.inputs['Base Color'].default_value = (*col, 1); s.b.inputs['Roughness'].default_value = rough; s.b.inputs['Metallic'].default_value = metal
        for a, v in k.items(): s.b.inputs[a.replace('_', ' ')].default_value = v
    def n(s, t, **k):
        x = s.t.nodes.new('ShaderNode' + t)
        for a, v in k.items():
            if a in x.inputs: x.inputs[a].default_value = v
            else: setattr(x, a, v)
        return x
    def l(s, a, b): s.t.links.new(a, b); return s
    def pos(s): return s.n('TexCoord').outputs['Object']
    def noise(s, scale, detail=8, rough=.6, dist=0): x = s.n('TexNoise', Scale=scale, Detail=detail, Roughness=rough, Distortion=dist); s.l(s.pos(), x.inputs['Vector']); return x.outputs[0]
    def ramp(s, src, stops):
        r = s.n('ValToRGB'); s.l(src, r.inputs[0]); e = r.color_ramp.elements
        while len(e) < len(stops): e.new(.5)
        for q, (p, c) in zip(e, stops): q.position = p; q.color = (*c, 1)
        return r.outputs[0]
    def color(s, src, stops): s.l(s.ramp(src, stops), s.b.inputs['Base Color']); return s
    def bump(s, *layers):  # (socket, strength, distance)
        prev = None
        for h, st, d in layers:
            b = s.n('Bump', Strength=st, Distance=d); s.l(h, b.inputs['Height'])
            if prev: s.l(prev, b.inputs['Normal'])
            prev = b.outputs[0]
        s.l(prev, s.b.inputs['Normal']); return s
def glow(name, col, power): m = Mat(name, (0, 0, 0)); m.b.inputs['Emission Color'].default_value = (*col, 1); m.b.inputs['Emission Strength'].default_value = power; return m.m
def look(o, at, roll=0): o.rotation_euler = ((Vector(at) - o.location).to_track_quat('-Z', 'Y') @ __import__('mathutils').Quaternion((0, 0, 1), roll)).to_euler()
def lamp(kind, loc, power, col, at=None, size=.1, angle=40, blend=.3):
    l = D.lights.new('l', kind); l.energy = power; l.color = col
    if kind == 'AREA': l.size = size
    else: l.shadow_soft_size = size
    if kind == 'SPOT': l.spot_size = math.radians(angle); l.spot_blend = blend
    o = D.objects.new('l', l); o.location = loc; S.collection.objects.link(o)
    if at: look(o, at)
    return o
def camera(loc, at, lens, focus=None, f=2.8, roll=0):
    c = D.cameras.new('c'); c.lens = lens; o = D.objects.new('c', c); o.location = loc; S.collection.objects.link(o); look(o, at, roll); S.camera = o; c.clip_end = 500
    if focus: c.dof.use_dof = True; c.dof.focus_distance = focus; c.dof.aperture_fstop = f
    return o
def water(density, col, lo, hi, aniso=.55):
    m = D.materials.new('water'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); o = t.nodes.new('ShaderNodeOutputMaterial'); v = t.nodes.new('ShaderNodeVolumePrincipled')
    v.inputs['Color'].default_value = (*col, 1); v.inputs['Density'].default_value = density; v.inputs['Anisotropy'].default_value = aniso; t.links.new(v.outputs[0], o.inputs['Volume'])
    lo, hi = Vector(lo), Vector(hi); q = prim('cube', m, loc=(lo + hi) / 2, size=1); q.scale = hi - lo; return q

# ---- the sea floor, the walls, the drifting bits -------------------------------
def rock(k=1.0, wet=.82):
    m = Mat('rock', (.05, .055, .06), wet); a, b = m.noise(.5, 10, .62), m.noise(5, 12, .7); c = lambda *v: tuple(k * x for x in v)
    return m.color(a, [(.30, c(.018, .022, .026)), (.52, c(.075, .080, .082)), (.72, c(.15, .145, .13))]).bump((m.noise(1.6, 12, .68, .4), .9, .35), (b, .8, .06)).m
def floor(x0, x1, y0, y1, n=520, amp=.35, dents=0):
    u, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, n) ** 1.8); x = x0 + (x1 - x0) * u.ravel(); y = y0 + (y1 - y0) * v.ravel(); p = np.stack([x, y, 0 * x], 1)
    z = amp * fbm(p * .22, 4) + .06 * fbm(p * .9 + 9, 4) + .012 * fbm(p * 6, 3) + .006 * np.sin(9 * x + 5 * fbm(p * .8, 3) * 3 + 2 * y)
    m = Mat('sand', (.3, .24, .16), .95); g = m.noise(1.4, 10, .65)
    m.color(g, [(.3, (.15, .125, .09)), (.6, (.30, .25, .175)), (.8, (.40, .34, .25))]).bump((m.noise(7, 10, .7), .5, .05), (m.noise(90, 4, .8), .45, .006))
    return mesh('floor', np.stack([x, y, z], 1), grid(n, n), m.m)
def ground(o):
    from mathutils.bvhtree import BVHTree
    t = BVHTree.FromObject(o, C.evaluated_depsgraph_get()); return lambda x, y: (t.ray_cast(Vector((x, y, 50)), Vector((0, 0, -1)))[0] or Vector((0, 0, 0))).z
def wall(side, y0, y1, h, near, far, m, lean=.35, n=(520, 380), seed=0, rough=2.6):
    u, v = np.meshgrid(np.linspace(0, 1, n[0]) ** 1.3, np.linspace(-.05, 1, n[1])); y = y0 + (y1 - y0) * u.ravel(); z = h * v.ravel(); x = near + (far - near) * u.ravel() + lean * z
    p = np.stack([x * .6, y, z * .75], 1) + 40 * seed
    d = rough * 1.5 * fbm(p * .10, 3) + rough * fbm(p * .24, 7, True) + .5 * fbm(p * 1.3, 5, True); d += .35 * np.floor(z * .55 + 2 * fbm(p * .3, 3)) % 1
    x = x - d
    return mesh('wall', np.stack([side * x, y, z], 1), grid(*n), m)
def stones(g, n, box, m, big=.16):
    base = []
    for k in range(5):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=1); o = C.object; v = np.array([q.co[:] for q in o.data.vertices]); v *= (1 + .55 * fbm(v * .9 + 31 * k, 5))[:, None]; v[:, 2] *= .6
        o.data.vertices.foreach_set('co', v.ravel()); o.data.materials.append(m); o.data.shade_smooth(); o.hide_render = True; base.append(o)
    for k in range(n):
        x, y = random.uniform(box[0], box[1]), box[2] + (box[3] - box[2]) * random.random() ** 1.6; s = big * random.random() ** 3 + .012; o = D.objects.new('s', base[k % 5].data); o.location = (x, y, g(x, y) + s * .15); o.scale = (s, s * random.uniform(.6, 1.2), s); o.rotation_euler = (0, 0, random.uniform(0, 6)); S.collection.objects.link(o)
def snow(n, box, r=.008, power=1.2):
    m = Mat('snow', (.8, .9, .9), .5); m.b.inputs['Emission Color'].default_value = (.6, .85, .9, 1); m.b.inputs['Emission Strength'].default_value = power * .05
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1); b = C.object; b.data.materials.append(m.m); b.hide_render = True
    for _ in range(n):
        o = D.objects.new('f', b.data); o.location = [random.uniform(box[i], box[i + 1]) for i in (0, 2, 4)]; s = r * random.uniform(.4, 1.6); o.scale = (s, s * random.uniform(.6, 1.6), s); S.collection.objects.link(o)

# ---- the Trieste: a float full of gasoline, two shot hoppers, one steel ball ------
def trieste(loc, turn, k=1.0, lamps=1.0):
    E = D.objects.new('trieste', None); S.collection.objects.link(E)
    wh = Mat('white', (.62, .62, .58), .55); a = wh.noise(2.2, 10, .7); st = wh.n('TexWave', wave_type='BANDS', bands_direction='X', Scale=.36, Distortion=0); wh.l(wh.pos(), st.inputs['Vector'])
    band = wh.n('ValToRGB'); band.color_ramp.interpolation = 'CONSTANT'; band.color_ramp.elements[0].color = (.55, .55, .50, 1); band.color_ramp.elements[1].position = .62; band.color_ramp.elements[1].color = (.022, .024, .028, 1); wh.l(st.outputs[1], band.inputs[0])
    mx = wh.n('MixRGB', blend_type='MULTIPLY'); mx.inputs[0].default_value = .75; wh.l(band.outputs[0], mx.inputs[1]); wh.l(wh.ramp(a, [(.35, (.35, .27, .20)), (.6, (1, 1, 1))]), mx.inputs[2]); wh.l(mx.outputs[0], wh.b.inputs['Base Color']); wh.bump((a, .25, .04))
    gr = Mat('steel', (.20, .21, .22), .42, .85); gr.bump((gr.noise(6, 8, .7), .35, .02)); dk = Mat('dark', (.03, .032, .035), .5, .6)
    n = 96; prof = [(-3.0, 0)] + [(-3.0 + .75 * (1 - math.cos(t)), .82 * math.sin(t)) for t in np.linspace(.12, math.pi / 2, 12)] + [(x, .82) for x in np.linspace(-2.1, 2.1, 30)] + [(3.0 - .75 * (1 - math.cos(t)), .82 * math.sin(t)) for t in np.linspace(math.pi / 2, .12, 12)] + [(3.0, 0)]
    v = [(x, r * math.cos(q), r * math.sin(q)) for x, r in prof for q in np.linspace(0, 2 * math.pi, n, endpoint=False)]; f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(prof) - 1) for j in range(n)]
    mesh('float', v, f, wh.m).parent = E
    for x in np.linspace(-2.2, 2.2, 12): prim('torus', wh.m, (x, 0, 0), (0, math.pi / 2, 0), parent=E, major_radius=.822, minor_radius=.012, major_segments=96)
    prim('cube', wh.m, (-.15, 0, .98), scale=(1.1, .42, .36), parent=E, bevel=.05, size=1); prim('cube', wh.m, (0, 0, -.86), scale=(4.6, .10, .16), parent=E, bevel=.02, size=1)
    for z in (0, .3): 
        for s in (-1, 1): prim('cylinder', dk.m, (-.15, s * .24, 1.20 + z * .5), (0, math.pi / 2, 0), parent=E, radius=.012, depth=1.0)
    for x in (-1.5, 1.5): prim('cone', gr.m, (x, 0, -1.05), (math.pi, 0, 0), parent=E, radius1=.30, radius2=.20, depth=.75, vertices=48)
    b = prim('uv_sphere', gr.m, (0, 0, -1.42), parent=E, radius=.44, segments=64, ring_count=48); prim('cylinder', gr.m, (0, 0, -.95), parent=E, radius=.26, depth=.3)
    for r in (.445,): prim('torus', dk.m, (0, 0, -1.42), parent=E, major_radius=r, minor_radius=.016)
    prim('torus', dk.m, (0, -.40, -1.56), (math.pi / 2 + .34, 0, 0), parent=E, major_radius=.10, minor_radius=.032); prim('cylinder', glow('port', (1, .62, .25), 14 * lamps), (0, -.405, -1.56), (math.pi / 2 + .34, 0, 0), parent=E, radius=.085, depth=.03)
    L = []
    for x in (-.62, .62, 0):
        y = -.42 if x else -.16; z = -1.02 if x else -1.02; prim('cylinder', dk.m, (x, y, z), (.9, 0, 0), parent=E, radius=.085, depth=.16); prim('uv_sphere', glow('bulb', (.88, .97, 1), 240 * lamps), (x, y - .07, z - .06), parent=E, radius=.062); L.append((x, y - .10, z - .08))
    E.location = loc; E.rotation_euler = (0, 0, turn); E.scale = (k, k, k); C.view_layer.update(); return E, [E.matrix_world @ Vector(p) for p in L]

# ---- the thing on the floor: a flatfish a foot long, seen from very close -----------
def fish(loc, turn, k=1.0, gaze=None, shine=0.0, fins=True):
    E = D.objects.new('fish', None); S.collection.objects.link(E); mb = D.metaballs.new('b'); mb.resolution = mb.render_resolution = .022; mb.threshold = .3; o = D.objects.new('b', mb); S.collection.objects.link(o)
    def ball(x, y, z, r, sx=1, sy=1, sz=1): e = mb.elements.new(type='ELLIPSOID'); e.co = (x, y, z); e.radius = r; e.size_x, e.size_y, e.size_z = sx, sy, sz
    ball(0, .55, .02, 1.05, .95, 1.15, .20); ball(0, .05, .05, .62, 1.0, .9, .30); ball(0, -.28, .05, .36, 1.0, .8, .36)
    eyes = [(-.255, -.12, .245), (.255, -.05, .255)]
    for x, y, z in eyes: ball(x, y + .05, z - .07, .27, .80, .85, .80)
    C.view_layer.update(); me = D.meshes.new_from_object(o.evaluated_get(C.evaluated_depsgraph_get())); D.objects.remove(o); v = np.array([q.co[:] for q in me.vertices]); nn = np.array([q.normal[:] for q in me.vertices])
    for x, y, z in eyes:  # leave the eye itself free of skin
        c = np.array([x, y, z]); d = v - c; r = np.linalg.norm(d, axis=1); k0 = np.clip((.150 - r) / .150, 0, 1); v -= 0 * d
    v += nn * (.016 * fbm(v * 7, 4) + .010 * np.maximum(0, fbm(v * 22, 3)))[:, None]; me.vertices.foreach_set('co', v.ravel()); me.shade_smooth()
    m = Mat('skin', (.2, .16, .11), .42, Subsurface_Weight=.12, Coat_Weight=.35, Coat_Roughness=.22); a = m.noise(5.5, 9, .66, .6); vo = m.n('TexVoronoi', Scale=46); m.l(m.pos(), vo.inputs['Vector'])
    m.color(a, [(.34, (.035, .028, .020)), (.47, (.13, .10, .065)), (.58, (.26, .21, .14)), (.70, (.50, .43, .30))]).bump((a, .35, .03), (vo.outputs[0], .55, .010), (m.noise(60, 5, .7), .35, .005)); me.materials.clear(); me.materials.append(m.m)
    b = D.objects.new('body', me); S.collection.objects.link(b); b.parent = E
    fm = Mat('fin', (.22, .17, .11), .5, Subsurface_Weight=.4, Alpha=.92); fa = fm.noise(9, 6, .6); fm.color(fa, [(.35, (.05, .04, .03)), (.65, (.30, .24, .15))])
    for s in (-1, 1) if fins else ():  # the fringe of fin rays
        n = 260; t = np.linspace(-.9, 2.5, n); ro = []
        for j, w in enumerate(np.linspace(0, 1, 9)):
            x = .93 * np.cos((t - .35) * .78) * (1 + .0 * t); ray = .5 + .5 * np.cos(np.arange(n) * 1.35); ro.append(np.stack([s * (x * .98 + w * (.17 + .035 * ray)), .42 + 1.02 * np.sin((t - .35) * .78) + w * .05, .035 - .03 * w + .020 * w * np.sin(t * 11 + s) + .010 * w * ray], 1))
        mesh('fin', np.concatenate(ro), grid(n, 9), fm.m).parent = E
    E.location = loc; E.rotation_euler = (0, 0, turn); E.scale = (k, k, k); C.view_layer.update(); g = Vector(gaze) if gaze else None
    ir = Mat('iris', (.5, .3, .05), .35); tc = ir.n('TexCoord'); sep = ir.n('SeparateXYZ'); ir.l(tc.outputs['Object'], sep.inputs[0])
    at = ir.n('Math', operation='ARCTAN2'); ir.l(sep.outputs[0], at.inputs[0]); ir.l(sep.outputs[1], at.inputs[1]); cb = ir.n('CombineXYZ'); mu = ir.n('Math', operation='MULTIPLY'); mu.inputs[1].default_value = 9; ir.l(at.outputs[0], mu.inputs[0]); ir.l(mu.outputs[0], cb.inputs[0]); ir.l(sep.outputs[2], cb.inputs[1])
    ns = ir.n('TexNoise', Scale=2.2, Detail=6, Roughness=.7); ir.l(cb.outputs[0], ns.inputs['Vector']); xy = ir.n('CombineXYZ'); ir.l(sep.outputs[0], xy.inputs[0]); sq = ir.n('Math', operation='MULTIPLY'); sq.inputs[1].default_value = 1.22; ir.l(sep.outputs[1], sq.inputs[0]); ir.l(sq.outputs[0], xy.inputs[1]); ln = ir.n('VectorMath', operation='LENGTH'); ir.l(xy.outputs[0], ln.inputs[0])
    rad = ir.ramp(ln.outputs['Value'], [(.60, (0, 0, 0)), (.625, (.85, .60, .24)), (.68, (.42, .27, .09)), (.80, (.12, .075, .03)), (.94, (.012, .010, .008))]); mm = ir.n('MixRGB', blend_type='MULTIPLY'); mm.inputs[0].default_value = .8; ir.l(rad, mm.inputs[1]); ir.l(ir.ramp(ns.outputs[0], [(.36, (.10, .06, .03)), (.60, (1.3, 1.1, .9))]), mm.inputs[2]); ir.l(mm.outputs[0], ir.b.inputs['Base Color'])
    if shine: ir.l(mm.outputs[0], ir.b.inputs['Emission Color']); ir.b.inputs['Emission Strength'].default_value = shine
    co = D.materials.new('cornea'); co.use_nodes = True; q = co.node_tree.nodes['Principled BSDF']; q.inputs['Transmission Weight'].default_value = 1; q.inputs['Roughness'].default_value = .0; q.inputs['IOR'].default_value = 1.18; q.inputs['Coat Weight'].default_value = 1; q.inputs['Coat Roughness'].default_value = .02
    for x, y, z in eyes:
        c = E.matrix_world @ Vector((x, y, z + .0)); r = .128 * k; e = prim('uv_sphere', ir.m, c, radius=1, segments=96, ring_count=64); e.scale = (r, r, r); d = ((g - c).normalized() if g else Vector((0, -1, 0)))
        e.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); h = prim('uv_sphere', co, c, radius=1, segments=96, ring_count=64); h.scale = (r * 1.04,) * 3
        # the lids: a skin shell round the eye, open towards the gaze, heavier above than below
        nu, nv = 160, 56; a, w = np.meshgrid(np.linspace(0, 2 * np.pi, nu), np.linspace(0, 1, nv)); a, w = a.ravel(), w.ravel(); up = np.sin(a); open_ = np.radians(47 - 15 * np.clip(up, 0, 1) ** 1.5 + 5 * np.clip(-up, 0, 1)) + .03 * np.sin(5 * a + x * 9); th = open_ + (np.radians(150) - open_) * w
        rr = 1.05 + .16 * np.sin(np.clip(w * 7, 0, np.pi / 2)) + .25 * w ** 1.5; q = np.stack([np.sin(th) * np.cos(a), np.sin(th) * np.sin(a), np.cos(th)], 1); rr = rr + .045 * fbm(q * 4 + x, 4) + .03 * np.sin(w * 34) * np.exp(-w * 5) + .02 * fbm(q * 13, 3)
        R3 = np.array(Matrix((Vector((0, 0, 1)).cross(-d).normalized() * -1, d.cross(Vector((0, 0, 1)).cross(-d).normalized() * -1).normalized(), d)).transposed()); mesh('lid', np.array(c) + (q * rr[:, None] * r) @ R3.T, grid(nu, nv), m.m)
    return E

def eye(O, n, gaze, R, Rs, squash=.86, shine=.2, seed=0):
    """One eye and the skin round it, from very close: a polar sheet that starts at the lid and runs over the head."""
    O, n, d = Vector(O), Vector(n).normalized(), Vector(gaze).normalized(); C0 = O - n * Rs * .90
    side = n.cross(Vector((0, 0, 1))).normalized(); up = side.cross(n).normalized(); B = np.array([side, up, n]).T
    nu, nv = 1100, 520; a, w = np.meshgrid(np.linspace(0, 2 * np.pi, nu), np.linspace(0, 1, nv)); a, w = a.ravel(), w.ravel(); s_ = np.sin(a); c_ = np.cos(a)
    op = (.80 - .27 * np.clip(s_, 0, 1) ** 1.3 - .06 * np.clip(-s_, 0, 1) + .10 * np.abs(c_) ** 3) * R * (1 + .02 * np.sin(6 * a + 1))           # the opening, an almond under a heavy brow
    f0 = op / Rs; fi = f0 + (2.5 - f0) * w ** 1.55; rho = fi * Rs / R; e = (rho - op / R)
    lift = R * (.30 * np.exp(-((rho - 1.12) / .30) ** 2) * (1 + .55 * np.clip(s_, 0, 1)) + .10 * np.exp(-((rho - 1.75) / .22) ** 2) - .34 * np.exp(-(e / .10) ** 1) * .9)
    q = np.stack([np.sin(fi) * c_, np.sin(fi) * s_, np.cos(fi)], 1); p = q * Rs / R + 5 * seed
    skin = R * (.075 * fbm(p * 1.1, 5) + .035 * np.sin(rho * 24 + 2.2 * fbm(p * 1.6, 3)) * np.exp(-e * 2.6) * (.4 + .6 * np.clip(e * 9, 0, 1)) + .030 * fbm(p * 5, 4, True) * np.clip(e * 4, 0, 1))
    v = q * (Rs + lift + skin)[:, None]; v[:, 1] *= np.where(v[:, 1] > 0, squash, 1); v[:, 0] *= np.where(v[:, 0] > 0, 1, 1.35)
    m = Mat('hide', (.1, .09, .07), .36, Subsurface_Weight=.10, Coat_Weight=.55, Coat_Roughness=.16); k = 1 / R; A = m.noise(1.9 * k * .5, 10, .68, .7); vo = m.n('TexVoronoi', Scale=9 * k); vo.feature = 'DISTANCE_TO_EDGE'; m.l(m.pos(), vo.inputs['Vector']); v2 = m.n('TexVoronoi', Scale=24 * k); m.l(m.pos(), v2.inputs['Vector'])
    m.color(A, [(.34, (.012, .013, .013)), (.47, (.055, .052, .042)), (.57, (.13, .115, .080)), (.68, (.30, .265, .18))]); sm = m.ramp(vo.outputs[0], [(0, (0, 0, 0)), (.09, (1, 1, 1))]); m.bump((sm, .35, .012 * R / .2), (v2.outputs[0], .35, .006), (m.noise(40 * k * .3, 5, .7), .3, .004))
    o = mesh('hide', v @ B.T + np.array(C0), grid(nu, nv), m.m); ec = O - n * R * .60; r = R * .98
    ir = Mat('iris', (.5, .3, .05), .3); tc = ir.n('TexCoord'); sep = ir.n('SeparateXYZ'); ir.l(tc.outputs['Object'], sep.inputs[0]); th = ir.n('Math', operation='ARCTAN2'); ir.l(sep.outputs[0], th.inputs[0]); ir.l(sep.outputs[1], th.inputs[1])
    sq = ir.n('Math', operation='MULTIPLY'); sq.inputs[1].default_value = 1.18; ir.l(sep.outputs[1], sq.inputs[0]); xy = ir.n('CombineXYZ'); ir.l(sep.outputs[0], xy.inputs[0]); ir.l(sq.outputs[0], xy.inputs[1]); ln = ir.n('VectorMath', operation='LENGTH'); ir.l(xy.outputs[0], ln.inputs[0])
    pol = ir.n('CombineXYZ'); m1 = ir.n('Math', operation='MULTIPLY'); m1.inputs[1].default_value = 14; ir.l(th.outputs[0], m1.inputs[0]); m2 = ir.n('Math', operation='MULTIPLY'); m2.inputs[1].default_value = 5; ir.l(ln.outputs['Value'], m2.inputs[0]); ir.l(m1.outputs[0], pol.inputs[0]); ir.l(m2.outputs[0], pol.inputs[1])
    ns = ir.n('TexNoise', Scale=1.3, Detail=9, Roughness=.72, Distortion=.6); ir.l(pol.outputs[0], ns.inputs['Vector']); mm = ir.n('MixRGB', blend_type='MULTIPLY'); mm.inputs[0].default_value = 1
    ir.l(ir.ramp(ln.outputs['Value'], [(.33, (0, 0, 0)), (.355, (1.0, .70, .26)), (.42, (.80, .47, .11)), (.60, (.50, .25, .05)), (.76, (.12, .055, .018)), (.84, (.006, .006, .006))]), mm.inputs[1]); ir.l(ir.ramp(ns.outputs[0], [(.36, (.10, .06, .04)), (.50, (.75, .66, .55)), (.64, (1.6, 1.45, 1.2))]), mm.inputs[2]); ir.l(mm.outputs[0], ir.b.inputs['Base Color']); ir.bump((ns.outputs[0], .6, .02))
    ir.l(mm.outputs[0], ir.b.inputs['Emission Color']); ir.b.inputs['Emission Strength'].default_value = shine
    b = prim('uv_sphere', ir.m, ec, radius=1, segments=128, ring_count=96); b.scale = (r,) * 3; b.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    co = D.materials.new('cornea'); co.use_nodes = True; g = co.node_tree.nodes['Principled BSDF']
    for a_, v_ in (('Transmission Weight', 1), ('Roughness', 0), ('IOR', 1.22), ('Coat Weight', 1), ('Coat Roughness', .01)): g.inputs[a_].default_value = v_
    h = prim('uv_sphere', co, ec, radius=1, segments=128, ring_count=96); h.scale = (r * 1.03,) * 3; return o

def port(at, r, m, ring, inner=None):
    """A round window in heavy steel, facing -y: flange, bolts, a cone of glass behind it."""
    x, y, z = at; prim('torus', ring, (x, y, z), (math.pi / 2, 0, 0), major_radius=r * 1.02, minor_radius=r * .07, major_segments=128, minor_segments=24); prim('torus', ring, (x, y + .01 * r, z), (math.pi / 2, 0, 0), major_radius=r * 1.36, minor_radius=r * .055, major_segments=128, minor_segments=24)
    n = 128; pr = [(1.04, -.02), (1.08, -.06), (1.32, -.06), (1.36, -.02), (1.36, .10)]; v = [(x + r * q * math.cos(t), y + r * h, z + r * q * math.sin(t)) for q, h in pr for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    mesh('flange', v, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(pr) - 1) for j in range(n)], ring)
    for k in range(16):
        t = 2 * math.pi * (k + .5) / 16; prim('cylinder', ring, (x + r * 1.2 * math.cos(t), y - .095 * r, z + r * 1.2 * math.sin(t)), (math.pi / 2, 0, random.random()), vertices=6, radius=r * .062, depth=r * .08, bevel=.004 * r); prim('cylinder', ring, (x + r * 1.2 * math.cos(t), y - .065 * r, z + r * 1.2 * math.sin(t)), (math.pi / 2, 0, 0), vertices=32, radius=r * .085, depth=r * .03)
def steel(name, col=(.13, .14, .15), rough=.45, rust=1):
    m = Mat(name, col, rough, .75); a = m.noise(1.7, 11, .72, .8); m.color(a, [(.34, tuple(.30 * c for c in col)), (.50, col), (.62, tuple(1.5 * c for c in col)), (.74, (.16, .085, .045) if rust else col)])
    m.l(m.ramp(a, [(.3, (.62,) * 3), (.7, (.30,) * 3)]), m.b.inputs['Roughness']); return m.bump((m.noise(3.5, 10, .7), .35, .05), (m.noise(38, 6, .75), .4, .006)).m
def man(at, turn, k=1.0, hand=True):
    """Head, shoulders and one hand on the glass, only ever seen against the light."""
    mb = D.metaballs.new('m'); mb.resolution = mb.render_resolution = .018; mb.threshold = .35; o = D.objects.new('m', mb); S.collection.objects.link(o)
    def b(x, y, z, r, sx, sy, sz): e = mb.elements.new(type='ELLIPSOID'); e.co = (x, y, z); e.radius = r; e.size_x, e.size_y, e.size_z = sx, sy, sz
    b(0, .03, .13, .30, .70, .84, .80); b(0, -.04, -.03, .25, .66, .78, .86); b(0, -.09, -.16, .17, .66, .7, .55); b(0, -.19, -.01, .075, .5, .7, .9)
    b(0, .05, -.28, .20, .74, .74, 1.3)
    for s in (-1, 1): b(s * .150, .02, .0, .085, .55, .7, 1); b(s * .17, .08, -.47, .28, 1.0, .78, .55); b(s * .34, .08, -.60, .27, .9, .8, .9)
    b(0, .08, -.68, .42, 1.1, .7, .8); C.view_layer.update(); me = D.meshes.new_from_object(o.evaluated_get(C.evaluated_depsgraph_get())); D.objects.remove(o); v = np.array([q.co[:] for q in me.vertices]); nn = np.array([q.normal[:] for q in me.vertices])
    hair = (v[:, 2] > .13 + .25 * np.clip(-v[:, 1] - .10, 0, 1)) | ((v[:, 1] > .05) & (v[:, 2] > -.10)); cl = v[:, 2] < -.36; v += nn * (np.where(hair, .014 + .012 * fbm(v * 26, 3), 0) + np.where(cl, .012 * fbm(v * 9, 4), .002 * fbm(v * 20, 3)))[:, None]; me.vertices.foreach_set('co', v.ravel()); me.shade_smooth()
    sk = Mat('skin', (.42, .25, .17), .5, Subsurface_Weight=.2); sk.bump((sk.noise(60, 5, .7), .15, .003)); hr = Mat('hair', (.02, .014, .010), .55).m; wo = Mat('wool', (.030, .034, .045), .95); wo.bump((wo.noise(70, 4, .8), .7, .01)); me.materials.clear(); [me.materials.append(x) for x in (sk.m, hr, wo.m)]
    for p in me.polygons: q = list(p.vertices); p.material_index = 2 if cl[q].mean() > .5 else 1 if hair[q].mean() > .5 else 0
    q = D.objects.new('man', me); S.collection.objects.link(q); q.location = at; q.rotation_euler = (0, 0, turn); q.scale = (k,) * 3; return q

def title(text, at, width, font, turn=0, depth=.10, power=.9, tint=(.80, .93, 1), seed=0):
    """Words as solid things standing in the water: worn white faces, darker cut sides, lit by whatever light is there."""
    c = D.curves.new('t', 'FONT'); c.body = text; c.font = D.fonts.load(font); c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = depth; c.bevel_depth = .004; c.bevel_resolution = 1; c.size = 1; c.space_character = 1.08
    o = D.objects.new('t', c); S.collection.objects.link(o); C.view_layer.update(); k = width / o.dimensions.x; o.scale = (k,) * 3; o.location = at; o.rotation_euler = (math.pi / 2, 0, turn)
    m = Mat('letters', (.75, .80, .82), .7); g = m.noise(3.2, 12, .78, .5); g2 = m.noise(14, 8, .8); mx = m.n('MixRGB', blend_type='MULTIPLY'); mx.inputs[0].default_value = 1
    m.l(m.ramp(g, [(.36, (.10, .16, .20)), (.46, (.72, .80, .84)), (.60, (1, 1, 1))]), mx.inputs[1]); m.l(m.ramp(g2, [(.30, (.35, .42, .46)), (.44, (1, 1, 1))]), mx.inputs[2]); m.l(mx.outputs[0], m.b.inputs['Base Color'])
    e = m.n('MixRGB', blend_type='MULTIPLY'); e.inputs[0].default_value = 1; m.l(mx.outputs[0], e.inputs[1]); e.inputs[2].default_value = (*tint, 1); m.l(e.outputs[0], m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value = power; m.bump((g2, .5, .02), (g, .4, .04))
    C.view_layer.update(); me = D.meshes.new_from_object(o.evaluated_get(C.evaluated_depsgraph_get())); q = D.objects.new('title', me); q.matrix_world = o.matrix_world.copy(); S.collection.objects.link(q); D.objects.remove(o)
    sd = Mat('sides', (.012, .045, .075), .6); me.materials.clear(); me.materials.append(m.m); me.materials.append(sd.m)          # dark sides keep the gaps in N, C and H open at phone size
    for p in me.polygons: p.material_index = 0 if p.normal.z > .5 else 1
    return q

def render():
    r = S.render; r.engine = 'CYCLES'; c = S.cycles; c.device = 'CPU'; c.samples = SPP; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 6; c.volume_bounces = 1; c.transparent_max_bounces = 8; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.sample_clamp_direct = 0
    r.resolution_x = W; r.resolution_y = W * 9 // 16; r.resolution_percentage = 100; r.image_settings.file_format = 'PNG'; r.image_settings.color_depth = '16'; r.filepath = OUT
    if '--crop' in sys.argv: r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = map(float, sys.argv[sys.argv.index('--crop') + 1].split(','))
    S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = opt('ev', 0.0)
    w = D.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (0, 0, 0, 1); bpy.ops.render.render(write_still=True)

FONT = opt('font', '')
exec(open(__file__.replace('sea.py', SHOT + '.py')).read())
render()
