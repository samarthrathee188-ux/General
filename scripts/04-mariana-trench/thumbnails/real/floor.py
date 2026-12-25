# The first dive, from the floor: the craft comes down between the walls, and something is already watching
R = rock(); G = floor(-16, 16, -4, 46, amp=.20); g = ground(G)
wall(-1, -3, 60, 34, 13.0, 7.0, R, seed=1); wall(1, -3, 60, 34, 12.5, 6.5, R, seed=2)
stones(g, 260, (-7, 8, 1.6, 20), R, .28)
title('MARIANA TRENCH', (.42, 8.4, 4.12), 15.4, FONT, depth=.02, power=2.1)
T, L = trieste((2.75, 9.2, 1.45), .50, .74)
for i, p in enumerate(L): lamp('SPOT', p, [26000, 14000, 26000][i], (.78, .95, 1), (p.x + [-2.6, 1.5, -.9][i], p.y - [2.4, 2.0, 2.8][i], -.1), .03, 27, .25)
lamp('AREA', (-.6, 5.2, 3.4), 170, (.55, .85, 1), (2.75, 9.2, 1.6), 1.2).visible_camera = False      # so the hull reads as a hull
lamp('AREA', (0, 34, 24), 7500, (.05, .34, .75), (0, 8, 2), 16)                      # the last blue, far behind
lamp('AREA', (-5, 1, 9), 230, (.10, .42, .72), (0, 7, 1), 5)
O = (-.585, -2.05, .43); eye(O, (.70, -.95, .30), (.78, -.80, .22), .235, .50, shine=.42)
lamp('AREA', (.75, -2.75, 1.25), 7, (.80, .93, 1), O, .30); lamp('AREA', (.6, -.9, .9), 14, (.55, .86, 1), O, .4)
snow(900, (-6, 6, -1.2, 13, .2, 8), .009)
water(.024, (.10, .42, .62), (-22, -6, -3), (22, 62, 40))
camera((-.05, -3.35, .66), (.22, 6, 1.15), 25, 1.5, 11)
