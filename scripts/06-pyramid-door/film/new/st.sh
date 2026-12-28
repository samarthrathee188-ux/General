#!/bin/bash
# st.sh times rw name
S=/tmp/claude-0/s/475399372586/scratchpad/design6; cd $S/s3d/film
NODE_PATH=$(npm root -g) node render.js $S/data $S/out/$3 --stills $1 --rw $2 --w $2 --threeDir /home/user/General/studio/scene3d/node_modules/three 2>&1 | cut -c1-600
