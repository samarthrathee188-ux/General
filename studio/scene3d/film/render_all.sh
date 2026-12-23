#!/bin/bash
# render_all.sh <data dir> <out dir> <three dir> [workers]   Resumable: finished 40 s pieces are skipped, so run it again after any stop.
D=$1; O=$2; T=$3; P=${4:-3}; H=$(cd "$(dirname "$0")" && pwd); mkdir -p "$O"
DUR=$(python3 -I -c "import json;print(json.load(open('$D/timing.json'))['dur'])")
N=$(python3 -I -c "import math;print(math.ceil($DUR/40))")
export D O T H DUR
one(){ local a=$(($1*40)) f; f="$O/f$(printf %02d "$1").mp4"; [ -s "$f" ] && return
  local b; b=$(python3 -I -c "print(min($a+40,$DUR))"); node "$H/render.js" "$D" "$f" --from $a --to "$b" --threeDir "$T"; }
export -f one; seq 0 $((N-1)) | xargs -P "$P" -I{} bash -c 'one {}'
ls "$O"/f??.mp4 | grep -vc part | sed "s/$/ of $N pieces done/"
