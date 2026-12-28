#!/bin/bash
# dr.sh <name> "<shots>" "<t,t,t>" [rw] [cols] [tile w] : draws stills of my shots from a snapshot of the sources, tiles them
S=/tmp/claude-0/s/475399372586/scratchpad/giza6; G=/home/user/General; export NODE_PATH=$(npm root -g); P=/tmp/claude-0/s/475399372586/scratchpad/.venv/bin/python
n=$1; X=$S/snap/$n-$$; mkdir -p $X/film $S/out/$n; cp $G/studio/scene3d/kit.js $X/; cp $G/studio/scene3d/film/* $X/film/ 2>/dev/null; cp $G/scripts/06-pyramid-door/film/sets/* $X/film/
$P $S/mk.py $S/data/$n $2 || exit 1
[ -d $S/img ] && cp $S/img/* $S/data/$n/ 2>/dev/null
rm -f $S/out/$n/*.jpg; rw=${4:-640}
if [ -n "$CLIP" ]; then node $X/film/render.js $S/data/$n $S/out/$n.mp4 --from ${3%%,*} --to ${3##*,} --rw $rw --w ${W:-$rw} --threeDir $G/studio/scene3d/node_modules/three --look "$LOOK" 2>&1 | grep -v "^    at" | cut -c1-400 | head -${MAXL:-14}
else node $X/film/render.js $S/data/$n $S/out/$n --stills "$3" --rw $rw --w ${W:-$rw} --threeDir $G/studio/scene3d/node_modules/three --look "$LOOK" 2>&1 | grep -v "^    at" | cut -c1-400 | head -${MAXL:-14}
$P $S/../build6/sheet.py $S/out/$n.jpg ${5:-3} ${6:-640} $S/out/$n; fi
rm -rf $X
