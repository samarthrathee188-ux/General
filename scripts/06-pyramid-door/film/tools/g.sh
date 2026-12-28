#!/bin/bash
# g.sh <name> "<shots>" stills "t,t" rw   |  g.sh <name> "<shots>" clip from to rw [w] [parts] | probe from to     draws from a snapshot of the sources
S=/tmp/claude-0/s/475399372586/scratchpad/build6; G=/home/user/General; PY=$S/../.venv/bin/python; export NODE_PATH=$(npm root -g)
n=$1; X=$S/snap/$n-$$; DT=$S/data/$n; mkdir -p $X/film $X/sets $S/o/$n $S/clips; cp $G/studio/scene3d/kit.js $X/; cp $G/studio/scene3d/film/*.* $X/film/ 2>/dev/null
$PY $G/scripts/06-pyramid-door/film/shots.py $S/../pyr/v7 $DT $2 || exit 1; cp $G/scripts/06-pyramid-door/film/sets/* $X/sets/; T=$G/studio/scene3d/node_modules/three; A="--sets $X/sets --threeDir $T $EXTRA"
if [ "$3" = stills ]; then rw=${5:-640}; [ -n "$KEEP" ] || rm -f $S/o/$n/*.jpg; node $X/film/render.js $DT $S/o/$n --stills "$4" --rw $rw --w $rw $A 2>&1 | cut -c1-900
elif [ "$3" = probe ]; then node $X/film/render.js $DT $S/o/$n.probe.json --probe --from $4 --to $5 --rw 320 --w 320 $A 2>&1 | cut -c1-600; $PY -c "
import json,collections;r=json.load(open('$S/o/$n.probe.json'));print(len(r));[print(x) for x in r[:40]]"
else N=${8:-2}; python3 - $4 $5 $N > $X/parts <<'P'
import sys
a,b,n=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]); A,B=round(a*24),round(b*24)
for i in range(n): print(i,(A+(B-A)*i//n)/24,(A+(B-A)*(i+1)//n)/24)
P
 while read i a b; do node $X/film/render.js $DT $X/p$i.mp4 --from $a --to $b --rw $6 --w ${7:-$6} $A 2>&1 | cut -c1-500 | sed "s/^/[$i] /" & done < $X/parts; wait
 for i in $(seq 0 $((N-1))); do echo "file $X/p$i.mp4"; done > $X/l; ffmpeg -v error -y -f concat -safe 0 -i $X/l -c copy $X/v.mp4; a=$(python3 -c "print(round($4*24)/24)")
 ffmpeg -v error -y -i $X/v.mp4 -ss $a -i $S/../sound6/master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest $S/clips/$n.mp4 && ls -la $S/clips/$n.mp4; fi
rm -rf $X
