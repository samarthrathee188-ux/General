#!/bin/bash
# master.sh <mix.wav> <master.wav>  -> -14 LUFS, true peak at or under -1 dBFS. One static gain, then a limiter.
set -e
lufs(){ ffmpeg -nostdin -hide_banner -i "$1" -af ebur128=peak=true:framelog=quiet -f null - 2>&1; }
I=$(lufs "$1" | awk '/I:/{print $2}'); G=$(python3 -I -c "print(round(-14-($I),2))")
for n in 1 2 3; do
  ffmpeg -nostdin -v error -y -i "$1" -af "volume=${G}dB,aresample=192000,alimiter=limit=0.84:attack=4:release=90:level=false,aresample=48000" -c:a pcm_s24le "$2"
  M=$(lufs "$2" | awk '/I:/{print $2}'); G=$(python3 -I -c "print(round($G+(-14-($M)),2))")
  python3 -I -c "import sys;sys.exit(0 if abs(-14-($M))<.15 else 1)" && break
done
lufs "$2" | grep -E "I:|LRA:|Peak:"
