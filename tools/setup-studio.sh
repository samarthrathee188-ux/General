#!/usr/bin/env bash
# One command that puts everything the films need back on a Linux or Mac machine, or in a cloud session.
#   bash tools/setup-studio.sh            everything
#   bash tools/setup-studio.sh --no-voice skip the 350 MB voice model
# Safe to run again: each step checks first. VARNISH_HOME (default ~/varnish) holds what does not belong in git.
set -euo pipefail
R="$(cd "$(dirname "$0")/.." && pwd)"; H="${VARNISH_HOME:-$HOME/varnish}"; V="$H/voices"; mkdir -p "$V" "$H/videos"
say(){ printf '\n== %s\n' "$*"; }; have(){ command -v "$1" >/dev/null 2>&1; }; bad=0
say "Programs"; for c in ffmpeg node npm python3; do have $c && echo "ok  $c" || { echo "MISSING  $c"; bad=1; }; done
[ $bad = 0 ] || { echo "Install the missing programs first (Ubuntu: sudo apt install ffmpeg nodejs npm python3-venv; Mac: brew install ffmpeg node python)."; exit 1; }
say "Python tools"; PY="$H/.venv/bin/python"; [ -x "$PY" ] || python3 -m venv "$H/.venv"; "$PY" -m pip install -q --disable-pip-version-check -r "$R/tools/requirements-studio.txt"; "$PY" -c "import kokoro_onnx,onnx,soundfile,numpy,PIL;print('ok  kokoro, soundfile, numpy, pillow')"
say "3D engine"; cd "$R/studio/scene3d"
if node -e "require('playwright')" 2>/dev/null; then npm install --silent --no-audit --no-fund --no-package-lock --omit=optional; else npm install --silent --no-audit --no-fund --no-package-lock; npx playwright install chromium; fi
[ -f node_modules/three/build/three.module.js ] && echo "ok  three.js $(node -p "require('./node_modules/three/package.json').version")"
if [ "${1:-}" != "--no-voice" ]; then say "Narrator (Kokoro-82M, Apache-2.0)"; U=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
 sum(){ if have sha256sum; then sha256sum "$1"; else shasum -a 256 "$1"; fi | cut -d' ' -f1; }
 get(){ [ -f "$V/$1" ] && [ "$(sum "$V/$1")" = "$2" ] && { echo "ok  $1"; return; }; curl -fSL --retry 3 -s -o "$V/$1.part" "$U/$1"; [ "$(sum "$V/$1.part")" = "$2" ] || { echo "BAD DOWNLOAD  $1"; exit 1; }; mv "$V/$1.part" "$V/$1"; echo "ok  $1"; }
 get voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; get kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5; fi
say "Cutaways and exploded views (doorlessai/explainer-video, MIT, fixed version, without its gallery)"; X="$H/explainer-video"; XC=ec2b64028ac3716a5dda559dec6551c40c164ba5
xv(){ [ -d "$X/.git" ] || git clone -q --filter=blob:none --no-checkout --depth 1 https://github.com/doorlessai/explainer-video "$X" || return 1
 cd "$X" && git sparse-checkout set core styles skills && { git cat-file -e "$XC^{commit}" 2>/dev/null || git fetch -q --filter=blob:none --depth 1 origin "$XC"; } && git checkout -q "$XC" && npm install --silent --ignore-scripts --no-audit --no-fund --no-package-lock; }
if (xv); then echo "ok  $X"; else echo "SKIPPED  explainer-video (our own films do not need it)"; fi
say "Ready"; echo "python   $PY"; echo "voices   $V"; echo "three.js $R/studio/scene3d/node_modules/three"
