#!/bin/bash
# strip.sh <clip name> <first second in the clip> <every n frames> <count> <cols> <width>
S=/tmp/claude-0/s/475399372586/scratchpad/build6; ffmpeg -v error -y -ss $2 -i $S/clips/$1.mp4 -vf "select=not(mod(n\,$3)),scale=$6:-1,tile=$5x$(( ($4+$5-1)/$5 )):padding=3" -frames:v 1 -q:v 3 $S/out/$1-strip.jpg; ls -la $S/out/$1-strip.jpg
