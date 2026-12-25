# FIRST MEN TO THE BOTTOM, 1960: the same craft from below, and the one small lit window that two men are sitting behind
R = rock(1.0, .42); w1 = wall(-1, -8, 60, 40, 9.5, 5.0, R, lean=.10, seed=1, rough=2.9); w2 = wall(1, -8, 60, 40, 10.5, 5.2, R, lean=.08, seed=2, rough=2.9); w1.location.z = w2.location.z = -14
title('MARIANA TRENCH', (0, 3.2, 4.30), 14.3, FONT, depth=.02, power=2.1)
T, L = trieste((.35, .9, .42), .0, 1.08, .75); T.rotation_euler = (.0, .05, .40); C.view_layer.update()
for i, p in enumerate(L): lamp('SPOT', p, [21000, 21000, 9000][i], (.76, .94, 1), (p.x + [-4.2, 3.0, -.6][i], p.y - [2.2, 3.6, 2.4][i], p.z - 4.6), .03, 27, .30)
lamp('AREA', (-4.5, -6, 3.5), 520, (.55, .85, 1), (0, .6, .4), 2).visible_camera = False; lamp('AREA', (.6, -4.6, -2.8), 34, (.60, .88, 1), (.35, .6, -1.2), .8).visible_camera = False
lamp('AREA', (0, 26, 22), 1500, (.03, .30, .80), (0, 8, 0), 12).visible_camera = False
for s_ in (-1, 1): lamp('AREA', (s_ * 3.0, 9, 12), 1900, (.07, .46, .86), (s_ * 7.6, 9, -3), 2.5).visible_camera = False
snow(900, (-7, 7, -5.0, 8, -5, 6), .010)
water(.018, (.10, .42, .62), (-30, -6.4, -16), (30, 64, 46))
camera((0, -7.2, -.75), (0, 4, 1.05), 24)
