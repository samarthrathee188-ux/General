# WHAT DID HE SEE?: one lit window in the black, one man at it, and the light going down to something we are not shown
st = steel('ball', (.115, .125, .135)); ri = steel('ring', (.17, .175, .17), .35)
Rb = 2.6; bpy.ops.mesh.primitive_uv_sphere_add(segments=512, ring_count=320, radius=Rb); b = C.object; v = np.array([q.co[:] for q in b.data.vertices]); keep = ~((v[:, 1] < 0) & (np.hypot(v[:, 0], v[:, 2]) < .80)); v *= (1 + .004 * fbm(v * 1.3, 4))[:, None]
f = [tuple(p.vertices) for p in b.data.polygons if keep[list(p.vertices)].all()]; D.objects.remove(b); B = mesh('ball', v, f, st); py = -math.sqrt(Rb * Rb - .80 ** 2)
port((0, py + .02, 0), .60, st, ri)
n = 96; pr = [(.62, .0), (.86, .9)]; w = [(q * math.cos(t), py + h, q * math.sin(t)) for q, h in pr for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]; mesh('cone', w, [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)], Mat('cone', (.10, .07, .05), .35, .6).m)
bk = Mat('back', (.02, .012, .006), .9); tc = bk.n('TexCoord'); sx = bk.n('SeparateXYZ'); bk.l(tc.outputs['Object'], sx.inputs[0]); cx = bk.n('CombineXYZ'); bk.l(sx.outputs[0], cx.inputs[0]); bk.l(sx.outputs[1], cx.inputs[1]); ln = bk.n('VectorMath', operation='DISTANCE'); ln.inputs[1].default_value = (.22, -.30, 0); bk.l(cx.outputs[0], ln.inputs[0])
bk.l(bk.ramp(ln.outputs['Value'], [(0, (1, .62, .26)), (.30, (.90, .40, .11)), (.62, (.36, .11, .022)), (.95, (.07, .018, .004))]), bk.b.inputs['Emission Color']); bk.b.inputs['Emission Strength'].default_value = 1.7; prim('cylinder', bk.m, (0, py + 1.6, .0), (math.pi / 2, 0, 0), radius=1.35, depth=.05, vertices=96)
# the man: only an outline, because that is all the light behind him leaves
from scipy.interpolate import splprep, splev
hf = [(.0, 1.0), (.13, .990), (.25, .935), (.325, .83), (.352, .70), (.356, .585), (.372, .592), (.410, .585), (.428, .53), (.418, .44), (.392, .355), (.362, .325), (.350, .27), (.325, .14), (.265, .03), (.215, -.035), (.205, -.12), (.215, -.21), (.29, -.285), (.46, -.36), (.68, -.44), (.83, -.55), (.92, -.72), (.97, -1.0), (1.0, -1.6)]
hf = np.array(hf); tck = splprep(hf.T, s=.0004, k=3)[0]; xx, zz = splev(np.linspace(0, 1, 420), tck); xx[0] = 0; L_ = np.stack([-np.array(xx) * .985, zz], 1)[::-1]; R_ = np.stack([xx, np.array(zz) - .012 * np.array(xx)], 1)[1:]; P2 = np.concatenate([L_, R_])
hr_ = P2[:, 1] > .60; P2 *= (1 + np.where(hr_, .010 * fbm(np.stack([P2[:, 0] * 14, P2[:, 1] * 14, 0 * P2[:, 0]], 1), 4) + .004 * rng.normal(size=len(P2)), 0))[:, None]
t = math.radians(-4); k = .60; P2 = np.stack([P2[:, 0] * math.cos(t) - P2[:, 1] * math.sin(t), P2[:, 0] * math.sin(t) + P2[:, 1] * math.cos(t)], 1) * k + np.array([-.03, -.20])
cu = D.curves.new('man', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = .05; cu.bevel_depth = .012; sp = cu.splines.new('POLY'); sp.points.add(len(P2) - 1); [setattr(sp.points[i_], 'co', (p[0], p[1], 0, 1)) for i_, p in enumerate(P2)]; sp.use_cyclic_u = True
mo = D.objects.new('man', cu); S.collection.objects.link(mo); mo.location = (0, py + .42, 0); mo.rotation_euler = (math.pi / 2, 0, 0); cu.materials.append(Mat('dark man', (.012, .010, .010), .8).m)
lamp('AREA', (.1, py + 1.45, .35), 14, (1, .60, .28), (0, py + .2, 0), .8).hide_set(False); S.objects[-1].visible_transmission = S.objects[-1].visible_camera = False
for x_, r_, a_ in ((-.50, .035, .05), (.47, .022, -.12), (.40, .012, -.10)): prim('cylinder', Mat('pipe', (.03, .02, .015), .5, .6).m, (x_, py + 1.1, 0), (0, a_, 0), radius=r_, depth=3)
g = D.materials.new('glass'); g.use_nodes = True; q = g.node_tree.nodes['Principled BSDF']; q.inputs['Transmission Weight'].default_value = 1; q.inputs['Roughness'].default_value = .02; q.inputs['IOR'].default_value = 1.05; prim('cylinder', g, (0, py + .03, 0), (math.pi / 2, 0, 0), radius=.61, depth=.02, vertices=128)
prim('cylinder', ri, (-.35, py - .30, 1.52), (.5, 0, 0), radius=.17, depth=.34); prim('uv_sphere', glow('bulb', (.88, .97, 1), 60), (-.35, py - .46, 1.42), radius=.12)
lamp('SPOT', (-.40, py - .50, 1.38), 9000, (.72, .93, 1), (-3.3, py - 2.6, -2.2), .05, 34, .5); lamp('AREA', (-5, -7, 5), 420, (.10, .45, .72), (0, 0, 0), 3); lamp('AREA', (4, -5, -3), 60, (.10, .40, .60), (0, -2, 0), 2)
snow(500, (-6, 3, -6.4, -2.7, -3, 3), .006)
G = floor(-16, 10, -14, 14, amp=.3); G.location.z = -3.3
water(.055, (.10, .42, .62), (-20, -5.6, -5), (14, 16, 9))
camera((-1.02, -5.7, .02), (-.98, 0, .50), 32)
