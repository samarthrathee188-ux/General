#!/bin/bash
# Light and colour only, on our own drawings: source/gap.jpg and source/noon.jpg become gap-g.jpg and noon-g.jpg.
cd "$(dirname "$0")/source"
# the gap: shadows go cold, so that the candle is the one warm thing
convert gap.jpg \( +clone -modulate 100,55 -fill '#6f93c4' -tint 62 \) \( gap.jpg -colorspace Gray -level 4%,42% -negate \) -composite -sigmoidal-contrast 3x42% -quality 95 gap-g.jpg
# the door: the loose rock behind goes into shade; he, the door, the stone and the man at it keep the sun. noon-matte.png says which is which
convert noon.jpg \( noon.jpg -modulate 60,42 +level 0,72% \) \( noon-matte.png -blur 0x1.2 -size 1920x90 gradient:black-white -gravity south -compose Lighten -composite -negate \) -compose Over -composite -channel B -evaluate multiply 1.05 +channel -modulate 107,125 -sigmoidal-contrast 3x45% -quality 95 noon-g.jpg
# the pile: a true silhouette, so that nobody up there has a face
convert pile.jpg -sigmoidal-contrast 9x52% -level 3%,100% -quality 95 pile-g.jpg
