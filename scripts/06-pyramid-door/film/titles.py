"""Every word that stands on the screen, for the whole film, in seconds of the film. shots.py puts it into timing.json, sets/type.js draws it.

A title: (from, to, kind, words, {options}). The words are copied from the TO READ notes in script.md; `python titles.py` checks each of them against the script.
Kinds: plate  the film speaks: a dark slip with a thin light edge and a red bar, always the same place, at least 420 px wide
       empty  the same slip with nothing on it (law 5)
       label  the film speaks inside the picture: a number or a name that stands beside the thing. at="name" lets the set say where: draw() returns {at:{name:[x,y]}} in 1920 by 1080
       serif  somebody else speaks. words=[seconds] lights them one at a time
What stands ON a thing (a sheet, a label on a string, a card, the wall) belongs to its set and not here; those are listed at the end.
Options: x y size align(l c r) ink=1 (dark, on a bright ground) sub="second, smaller line" cut=1 (goes with the cut, no way out) hold=1 (was there before the cut, no way in)"""
import re
from pathlib import Path

P, L, S = "plate", "label", "serif"
TITLES = [
    (3.40, 6.40, P, "LONDON, 1803"),
    (17.70, 21.20, P, "GIZA, EGYPT. 1818"),
    (39.10, 40.50, "empty", ""),
    (46.80, 49.60, P, "CAIRO, WINTER 1817 TO 1818"),
    (57.00, 58.70, P, "BELZONI. NOT MENTIONED"),
    (60.20, 61.57, S, '"a little vexed"', dict(x=1240, y=470, size=74, ground=.6, cut=1)),
    (65.20, 67.19, S, '"the governor of Siberia"', dict(x=960, y=250, size=70, align="c", ink=1, cut=1)),
    (70.60, 73.90, P, "GIOVANNI BELZONI"),
    (79.60, 82.60, P, "HENRY SALT, BRITISH CONSUL"),
    (92.30, 96.10, L, "THE SECOND PYRAMID", dict(at="second", x=1100, y=330, size=46, cut=1)),
    (94.50, 96.10, L, "THE GREAT PYRAMID", dict(at="great", x=420, y=430, size=46, cut=1)),
    (117.90, 121.32, L, "LESS THAN £200", dict(at="less", x=960, y=700, size=52, align="c", cut=1)),
    (130.60, 133.60, P, "UP THE NILE"),
    (141.60, 143.90, S, '"a little private business"', dict(x=960, y=470, size=72, align="c")),
    (154.90, 157.58, S, '"the laughter of all the world"', dict(x=960, y=232, size=70, align="c", ground=.5, cut=1)),
    (160.00, 165.08, P, "PERMISSION TO DIG", dict(grey=1, cut=1)),
    (165.08, 167.16, P, "PERMISSION TO DIG", dict(grey=166.0, hold=1)),
    (167.80, 172.20, P, "10 FEBRUARY 1818"),
    (169.20, 172.60, L, "60 MEN", dict(at="sixty", x=1250, y=560, size=76)),
    (170.20, 172.60, L, "OR 80", dict(at="eighty", x=1250, y=650, size=76)),
    (173.80, 176.60, P, "1 PIASTRE", dict(sub="A DAY'S WORK", subat=175.2)),
    (177.80, 179.08, P, "SIXPENCE", dict(sub="ONE RIDE", cut=1)),
    (181.90, 183.32, P, "3 PENCE A DAY", dict(cut=1)),
    (184.70, 188.90, P, "THE MIDDLE"),
    (218.70, 220.34, S, '"has opened the second pyramid"', dict(at="opened", x=1080, y=560, size=58, cut=1)),
    (224.00, 227.60, S, '"without powerful protection, without companions, without subscriptions"', dict(at="without", x=960, y=300, size=58, align="c", lit="without companions,", litat=225.7, wrap=1500)),
    (256.20, 259.79, L, "100 FEET", dict(at="tunnel", x=960, y=430, size=64, align="c", cut=1)),
    (296.40, 297.86, L, "THE MIDDLE", dict(at="middle", x=990, y=420, size=52, cut=1)),
    (297.86, 300.97, L, "THE MIDDLE", dict(at="middle", x=990, y=420, size=52, hold=1, cut=1)),
    (298.60, 300.97, L, "EAST", dict(at="east", x=640, y=640, size=60, align="r", arrow=1, cut=1)),
    (303.20, 307.70, L, "ABOUT 30 FEET", dict(at="feet30", x=960, y=700, size=56, align="c")),
    (310.10, 312.42, S, '"my pyramidical brains"', dict(x=1120, y=480, size=60, ground=.5, cut=1)),
    (320.50, 322.30, S, "magnoon", dict(x=96, y=230, size=60, ink=1, cut=1)),
    (322.30, 324.08, S, "madman", dict(x=92, y=230, size=120, ink=1, cut=1)),
    (339.30, 341.43, P, "1 MARCH", dict(cut=1)),
    (342.70, 345.60, P, "2 MARCH 1818, NOON"),
    (346.70, 348.50, P, "10 FEBRUARY TO 2 MARCH", dict(cut=1)),
    (351.70, 355.30, L, "100 FEET", dict(at="hundred", x=1220, y=560, size=60)),
    (357.70, 360.63, L, "4 FEET", dict(at="four", x=1340, y=420, size=58, cut=1)),
    (358.90, 360.63, L, "6 FEET 6", dict(at="six", x=900, y=250, size=58, cut=1)),
    (366.40, 369.40, S, '"stared me in the face"', dict(x=1130, y=230, size=72, align="c")),
    (373.90, 377.20, L, "8 INCHES", dict(at="eight", x=1300, y=500, size=58)),
    (384.40, 385.64, L, "3 FEET", dict(at="three", x=960, y=420, size=66, align="c", cut=1)),
    (415.20, 417.95, S, '"on account of his bulk"', dict(x=960, y=220, size=60, align="c")),
    (444.90, 446.60, S, '"the skin of a white lamb"', dict(x=640, y=300, size=70, align="c")),
    (466.90, 470.60, P, "FLINDERS PETRIE, 1880 TO 1882"),
    (475.70, 477.40, L, "TOO WIDE BY LESS THAN 1 INCH", dict(at="inch", x=960, y=300, size=60, align="c", cut=1)),
    (527.70, 534.59, P, "OPENED", dict(at="wall", y=430, cut=1)),
    (532.50, 534.59, P, "MOHAMMED, STONE-CUTTER", dict(at="wall", y=430, row=1, cut=1)),
    (534.59, 541.70, P, "OPENED", dict(at="wall", y=430, hold=1, cut=1)),
    (534.59, 541.70, P, "MOHAMMED, STONE-CUTTER", dict(at="wall", y=430, row=1, hold=1, cut=1)),
    (539.30, 541.70, P, "OTHMAN", dict(at="wall", y=430, row=2, sub="AND A SULTAN", subat=540.1, cut=1)),
    (573.20, 574.55, P, "FIRST REPORT TO LONDON, 1818", dict(cut=1)),
    (577.00, 578.96, S, '"a little private business"', dict(at="letter", x=960, y=640, size=52, align="c", cut=1)),
    (583.60, 588.60, S, '"chance had nothing to do with the discovery"', dict(x=960, y=360, size=66, align="c", sub="BELZONI", subat=587.3)),
    (594.90, 598.90, P, "DISCOVERED BY G. BELZONI, 2 MARCH 1818"),
    (616.10, 619.70, P, "A CLERK FROM CAIRO"),
    (636.70, 639.40, P, "LONDON"),
    (640.00, 643.60, S, '"a very pungent salt taste"', dict(x=960, y=300, size=68, align="c")),
    (656.40, 660.40, P, "MARCH 1833"),
    (668.80, 672.20, P, "1837"),
    (678.40, 680.30, P, "PHOTOGRAPH, 2007", dict(cut=1)),
    (691.50, 694.90, S, "PIERI", dict(at="pieri", x=960, y=420, size=96, align="c")),
    (695.10, 696.93, S, "THE CHEVALIER FREDIANI", dict(at="frediani", x=960, y=420, size=84, align="c", cut=1)),
    (701.94, 705.90, S, "An Arab then entered with a candle", dict(x=960, y=560, size=74, align="c", hold=1, words=[702.1, 702.1, 703.8, 704.1, 704.5, 704.8, 704.8], cut=1)),
    (707.10, 709.00, S, "An Arab then entered with a candle", dict(x=960, y=560, size=74, align="c", hold=1, words=[0, 0, 0, 0, 0, 0, 0], keep=2, keepat=0, cut=1)),
    (709.00, 711.74, S, "An Arab then entered with a candle", dict(x=960, y=560, size=74, align="c", hold=1, words=[0, 0, 0, 0, 0, 0, 0], keep=2, keepat=0, cut=1)),
    (709.00, 710.80, "empty", ""),
    (719.80, 723.80, P, "ABU SIMBEL, FAR UP THE NILE. SUMMER 1817"),
    (737.00, 738.70, S, '"two old rusty pistols"', dict(x=960, y=250, size=66, align="c", cut=1)),
    (739.60, 741.52, P, "2 PIASTRES A DAY", dict(sub="WE EARNED 4", subat=740.7, cut=1)),
    (758.10, 760.60, S, '"perhaps, for a thousand years"', dict(x=960, y=790, size=68, align="c")),
    (763.20, 767.16, S, "We soon made the passage wider, and entered", dict(at="wesoon", x=960, y=470, size=60, align="c", words=[763.21, 763.5, 763.8, 764.1, 764.3, 764.7, 765.4, 765.6], cut=1)),
    (767.20, 770.17, S, "We", dict(x=960, y=360, size=220, align="c", cut=1)),
    (770.70, 774.60, S, "Mahomed, a soldier sent to us by Mr. Salt", dict(at="mahomed", x=960, y=470, size=60, align="c")),
    (777.60, 779.81, S, '"squeezed himself through the hole"', dict(at="squeezed", x=960, y=420, size=64, align="c", sub="A NAVY CAPTAIN'S LETTER, 1817", cut=1)),
    (779.90, 783.40, P, "LONDON"),
    (786.50, 789.00, P, "GIOVANNI FINATI", dict(cut=1)),
    (791.00, 796.09, P, "MARCH 1818", dict(sub="ON HIS WAY TO PALESTINE", subat=794.75, cut=1)),
    (802.91, 806.60, P, "PERMISSION TO DIG"),
    (811.40, 813.95, P, "THE CONSUL'S INTERPRETER", dict(cut=1)),
    (820.10, 822.00, S, '"most intimate friends"', dict(x=1232, y=400, size=54, cut=1, ground=.55)),
    (825.20, 827.40, S, '"two servants"', dict(x=1120, y=345, size=62, ground=.55)),
    (831.40, 833.12, P, "GIOVANNI D'ATHANASI", dict(cut=1)),
    (835.60, 837.44, S, '"on account of his bulk"', dict(x=1330, y=258, size=60, align="c", cut=1)),
    (847.80, 848.97, P, "WEST AFRICA, 1823", dict(cut=1)),
    (854.50, 857.58, P, "IN CAIRO", dict(at="cairo", cut=1)),
    (859.00, 865.60, P, "2", dict(at="two", narrow=1)),
    (866.10, 868.95, P, "1", dict(at="n1", narrow=1, cut=1)),
    (866.90, 868.95, P, "2", dict(at="n2", narrow=1, cut=1)),
    (867.60, 868.95, P, "3", dict(at="n3", narrow=1, cut=1)),
    (871.30, 875.20, S, '"at Cairo"', dict(at="atcairo", x=960, y=420, size=68, align="c", ground=.5)),
    (879.80, 884.18, S, '"the servant of Mr. Salt"', dict(at="servant", x=960, y=420, size=64, align="c", cut=1)),
    (885.90, 887.23, P, "SALT, ABOUT BELZONI", dict(cut=1)),      # Salt's words stand on his own sheet, in his own hand, as in shot 96
    (887.40, 894.40, P, "A KING'S TOMB, 1817"),
    (919.30, 923.40, P, "1822"),
    (941.20, 942.92, P, "SIXPENCE", dict(cut=1)),
    (944.60, 947.20, S, "An Arab then entered with a candle", dict(at="line144", x=960, y=420, size=60, align="c")),
    (954.80, 957.90, P, "ARGIAN"),
]
# in the world, drawn by their sets: £20,000 on the sheet (110.5), £ on the tag (68.6), BRITISH MUSEUM (77.9 and 631.0), KING CEPHRENES and its ? and OX (624.2, 646.5),
# the scratched line of Belzoni (591.9), the Arabic (521 to 541), Finati's I (789.4), G. BELZONI, 1820 on the book (686.1), GIOVANNI D'ATHANASI, LONDON, 1836 on the other (841.0),
# G. BELZONI on the board in West Africa (847.8), "destroyed all his papers" on Salt's page (920)

# whose account it is, under RECONSTRUCTION (production-prompt.md, 8)
ACCOUNT = [
    (127.41, 145.86, "AS SALT TELLS IT"), (145.86, 215.94, "AS BELZONI TELLS IT"), (227.92, 348.50, "AS BELZONI TELLS IT"), (349.50, 389.10, "AS BELZONI TELLS IT"),
    (393.22, 415.20, "AS BELZONI TELLS IT"), (418.34, 466.01, "AS BELZONI TELLS IT"), (494.10, 574.55, "AS BELZONI TELLS IT"), (574.55, 588.66, "AS SALT TELLS IT"),
    (614.10, 626.81, "AS BELZONI TELLS IT"), (802.91, 810.49, "AS BELZONI TELLS IT"), (810.49, 830.24, "AS THE INTERPRETER TELLS IT"), (831.40, 837.44, "AS ATHANASI TELLS IT"),
    (850.89, 868.95, "AS ATHANASI TELLS IT"), (887.23, 898.70, "AS ATHANASI TELLS IT"), (898.70, 901.51, "AS BELZONI TELLS IT"), (954.10, 966.74, "AS ATHANASI TELLS IT"),
]
# no RECONSTRUCTION: real things and pages, and nobody in the picture
CLEAN = [(215.94, 220.34), (348.50, 349.50), (677.60, 680.30), (701.94, 711.74), (968.24, 981.94)]
# the caption steps aside where the words on the screen are the very words that are spoken
NOCAP = [(59.90, 61.57), (65.10, 67.19), (141.50, 143.40), (154.70, 157.58), (218.60, 220.34), (309.90, 312.42), (366.30, 368.10), (415.10, 418.00), (444.80, 446.70), (583.40, 586.60), (701.94, 706.00),
         (757.90, 760.20), (763.10, 767.16), (777.40, 779.81), (919.90, 922.50)]

if __name__ == "__main__":
    script = " ".join(re.findall(r"TO READ[^\n]*", (Path(__file__).resolve().parents[1] / "script.md").read_text())) + " UP THE NILE \"the skin of a white lamb\""
    bad = [t[3] for t in TITLES for w in (t[3], (t[4].get("sub") if len(t) > 4 else None)) if w and w.strip('"') not in script]
    late = [t for t in TITLES if t[1] - t[0] < 1.2 + .3 * len(t[3].split()) - .35 and not (len(t) > 4 and (t[4].get("cut") or t[4].get("hold")))]
    print(len(TITLES), "titles;", "not in the script:", bad or "none"); print("shorter than 1.2 s and .3 s a word:", [(t[0], t[3]) for t in late] or "none")
    raise SystemExit(bool(bad))
