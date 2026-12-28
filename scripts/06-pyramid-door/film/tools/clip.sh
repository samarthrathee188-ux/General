#!/bin/bash
# clip.sh <name> <data> <from> <to> <rw> <w> [parts]    a clip with the narration, drawn in parts at once from one snapshot
S=/tmp/claude-0/s/475399372586/scratchpad/build6; G=/home/user/General; export NODE_PATH=$(npm root -g)
n=$1; X=$S/snap/$n-$$; mkdir -p $X/film $S/clips; cp $G/studio/scene3d/kit.js $X/; cp $G/studio/scene3d/film/* $X/film/ 2>/dev/null; cp $G/scripts/06-pyramid-door/film/sets/*.js $X/film/; N=${7:-3}
python3 - $3 $4 $N > $X/parts <<'P'
import sys
a,b,n=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]); A,B=round(a*24),round(b*24)
for i in range(n): print(i,(A+(B-A)*i//n)/24,(A+(B-A)*(i+1)//n)/24)
P
while read i a b; do node $X/film/render.js $2 $X/p$i.mp4 --from $a --to $b --rw $5 --w $6 --threeDir $G/studio/scene3d/node_modules/three $EXTRA 2>&1 | cut -c1-500 | sed "s/^/[$i] /" & done < $X/parts; wait
for i in $(seq 0 $((N-1))); do echo "file $X/p$i.mp4"; done > $X/l; ffmpeg -v error -y -f concat -safe 0 -i $X/l -c copy $X/v.mp4
a=$(python3 -c "print(round($3*24)/24)"); ffmpeg -v error -y -i $X/v.mp4 -ss $a -i $S/../sound6/master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest $S/clips/$n.mp4 && ls -la $S/clips/$n.mp4; rm -rf $X
