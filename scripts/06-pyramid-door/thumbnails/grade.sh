#!/bin/bash
# Light and colour only, on our own drawings: source/gap.jpg and source/noon.jpg become gap-g.jpg and noon-g.jpg.
cd "$(dirname "$0")/source"
# the gap: shadows go cold, so that the candle is the one warm thing
convert gap.jpg \( +clone -modulate 100,55 -fill '#6f93c4' -tint 62 \) \( gap.jpg -colorspace Gray -level 4%,42% -negate \) -composite -sigmoidal-contrast 3x42% -quality 95 gap-g.jpg
# the door: the rocks go into shade, the light stays round the giant, the door and the man at the stone
convert noon.jpg \( -size 1920x1080 xc:black -fill white -draw 'ellipse 1010,560 640,470 0,360' -blur 0x150 -level 0,100%,1 +level 30%,100% \) -compose Multiply -composite -modulate 104,118 -sigmoidal-contrast 4x45% -quality 95 noon-g.jpg
