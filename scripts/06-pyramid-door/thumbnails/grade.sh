#!/bin/bash
# Light and colour only, on our own drawings: source/gap.jpg and source/noon.jpg become gap-g.jpg and noon-g.jpg.
cd "$(dirname "$0")/source"
# the gap: shadows go cold, so that the candle is the one warm thing
convert gap.jpg \( +clone -modulate 100,55 -fill '#6f93c4' -tint 62 \) \( gap.jpg -colorspace Gray -level 4%,42% -negate \) -composite -sigmoidal-contrast 3x42% -quality 95 gap-g.jpg
# the door: the loose rock round him goes quiet (its whites are held down); he, the door, the stone and the man at it keep the sun
convert noon.jpg \( noon.jpg -modulate 55,38 +level 0,62% \) \( -size 1920x1080 xc:white -fill black -draw 'polygon 337,132 405,72 550,85 567,166 1674,153 1674,458 1604,473 1646,1092 320,1092 285,533 294,256 349,213' -blur 0x4 \) -composite -channel B -evaluate multiply 1.05 +channel -modulate 107,125 -sigmoidal-contrast 3x45% -quality 95 noon-g.jpg
