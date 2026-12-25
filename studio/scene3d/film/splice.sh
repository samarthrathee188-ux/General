#!/bin/bash
# splice.sh <pieces dir> <patch dir> <out dir> NN <first frame inside the piece> <patch name>...
# Puts redrawn frames (render.js --from --to) into piece fNN, keeping its length, and compares both seams with the first drawing (grain alone gives about 0.97-0.98).
set -euo pipefail
PC=$1; PT=$2; OD=$3; n=$4; a=$5; shift 5; in=$PC/f$n.mp4; out=$OD/f$n.mp4; mkdir -p "$OD"
c=0; I="-i $in"; F=""; k=1; for p in "$@"; do I="$I -i $PT/$p.mp4"; m=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $PT/$p.mp4); c=$((c+m)); F="$F[p$k]"; k=$((k+1)); done
P=""; for j in $(seq 1 $((k-1))); do P="$P[$j:v]setpts=PTS-STARTPTS[p$j];"; done
ffmpeg -nostdin -v error -y $I -filter_complex "[0:v]split[x][y];[x]trim=end_frame=$a,setpts=PTS-STARTPTS[h];${P}[y]trim=start_frame=$((a+c)),setpts=PTS-STARTPTS[t];[h]$F[t]concat=n=$((k+1)):v=1:a=0[v]" -map "[v]" -r 24 -c:v libx264 -crf 14 -preset fast -threads 3 -g 48 -pix_fmt yuv420p $out
echo "f$n $(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $out) frames, patched $a to $((a+c))"
for f in $a $((a+c-1)); do echo -n " seam frame $f against the first drawing: "; ffmpeg -nostdin -hide_banner -i $in -i $out -filter_complex "[0:v]trim=start_frame=$f:end_frame=$((f+1)),setpts=PTS-STARTPTS[a];[1:v]trim=start_frame=$f:end_frame=$((f+1)),setpts=PTS-STARTPTS[b];[a][b]ssim" -f null - 2>&1 | grep -oE "All:[0-9.]+"; done
