#!/bin/bash
# assemble.sh <pieces dir> <master.wav> <out name without .mp4>   Joins f??.mp4, adds the sound, writes <out>.mp4 for YouTube and <out>-phone.mp4.
set -euo pipefail
P=$1; A=$2; O=$3; L=$(mktemp); trap 'rm -f "$L"' EXIT
for f in "$P"/f??.mp4; do echo "file '$(realpath "$f")'"; done > "$L"
V="-c:v libx264 -preset medium -profile:v high -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart"
ffmpeg -nostdin -v error -stats_period 60 -y -f concat -safe 0 -i "$L" -i "$A" -map 0:v -map 1:a \
  $V -crf 20 -maxrate 14M -bufsize 28M -g 48 -c:a aac -b:a 320k -ar 48000 -shortest "$O.mp4" \
  -map 0:v -map 1:a -vf scale=1280:-2 $V -crf 24 -maxrate 3M -bufsize 6M -g 48 -c:a aac -b:a 160k -ar 48000 -shortest "$O-phone.mp4"
for f in "$O.mp4" "$O-phone.mp4"; do ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration,nb_frames -show_entries format=size,duration -of compact=p=0 "$f"; done
