#!/bin/bash
# go.sh <name> <data> stills "t,t,t" rw          |   go.sh <name> <data> clip from to rw [w]
# draws from a snapshot, so the sources can be edited meanwhile
S=/tmp/claude-0/s/475399372586/scratchpad/build6; G=/home/user/General; export NODE_PATH=$(npm root -g)
name=$1; data=$2; X=$S/snap/$name-$$; mkdir -p $X/film $S/out/$name $S/clips; cp $G/studio/scene3d/kit.js $X/; cp $G/studio/scene3d/film/* $X/film/ 2>/dev/null; cp $G/scripts/06-pyramid-door/film/sets/*.js $X/film/
T=$G/studio/scene3d/node_modules/three
if [ "$3" = stills ]; then rw=${5:-640}; rm -f $S/out/$name/*.jpg; node $X/film/render.js $data $S/out/$name --stills "$4" --rw $rw --w $rw --threeDir $T $EXTRA 2>&1 | cut -c1-900
else rw=${6:-640}; w=${7:-$rw}; node $X/film/render.js $data $S/clips/$name.v.mp4 --from $4 --to $5 --rw $rw --w $w --threeDir $T $EXTRA 2>&1 | cut -c1-900
 ffmpeg -v error -y -i $S/clips/$name.v.mp4 -ss $4 -t $(python3 -c "print($5-$4)") -i $S/../sound6/master.wav -c:v copy -c:a aac -b:a 160k -shortest $S/clips/$name.mp4 && rm $S/clips/$name.v.mp4; ls -la $S/clips/$name.mp4; fi
rm -rf $X
