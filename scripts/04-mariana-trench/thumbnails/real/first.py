# THE FIRST DIVE, 1960: the Trieste goes down between the walls, with the name of the place standing in the water behind it
R = rock(1.0, .42); w1 = wall(-1, -5, 60, 34, 9.2, 3.8, R, lean=.10, seed=1, rough=2.9); w2 = wall(1, -5, 60, 34, 10.4, 4.2, R, lean=.08, seed=2, rough=2.9); w1.location.z = w2.location.z = -11
G = floor(-20, 20, -8, 60, amp=1.0); G.location.z = -7.5
title('MARIANA TRENCH', (0, 3.0, 4.05), 12.75, FONT, depth=.02, power=2.1)
T, L = trieste((2.62, 1.5, 1.22), .62, .52, .9); T.rotation_euler = (0, .09, .62); C.view_layer.update()
for i, p in enumerate(L): lamp('SPOT', p, [36000, 26000, 30000][i], (.80, .95, 1), [(-3.2, 8.5, -5.6), (-.6, 1.2, -6), (-3.0, 2.4, -5)][i], .02, [25, 24, 22][i], .30)
lamp('AREA', (-.8, -3.4, 4.2), 170, (.60, .88, 1), (2.3, 1.5, 1.4), 1.2).visible_camera = False      # the hull must read as this craft and no other
lamp('AREA', (0, 26, 22), 1100, (.03, .30, .80), (0, 8, 0), 12).visible_camera = False
for s_ in (-1, 1):  # light running down the faces of the rock, so that every edge shows
    lamp('AREA', (s_ * 2.8, 9, 11), 1500, (.07, .46, .86), (s_ * 7.2, 9, -3), 2.5).visible_camera = False; lamp('AREA', (s_ * 2.0, 2.5, 8), 190, (.12, .55, .90), (s_ * 7.5, 6, -4), 1.5).visible_camera = False
snow(1100, (-7, 7, -4.8, 9, -5, 6), .010)
water(.018, (.10, .42, .62), (-30, -5.6, -14), (30, 64, 46))
camera((0, -6.2, 1.6), (0, 10, 2.1), 24)
