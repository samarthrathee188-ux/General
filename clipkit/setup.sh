#!/usr/bin/env bash
# One-time setup. Works on a laptop with no graphics card.
#
#   bash setup.sh
#
# Afterwards, always work inside the venv:
#   source .venv/bin/activate
set -euo pipefail
cd "$(dirname "$0")"

need() { command -v "$1" >/dev/null 2>&1; }

if ! need ffmpeg; then
  cat <<'MSG'
ffmpeg is missing. Install it first, then re-run this script:

  Windows (PowerShell, as admin):  winget install Gyan.FFmpeg
  macOS:                           brew install ffmpeg
  Debian/Ubuntu:                   sudo apt update && sudo apt install -y ffmpeg

MSG
  exit 1
fi

# libass is what burns the captions in. If this prints nothing, captions
# will silently not appear -- the single most common failure in this pipeline.
if ! ffmpeg -hide_banner -version 2>/dev/null | grep -q enable-libass; then
  echo "WARNING: your ffmpeg has no libass; burned-in captions will not render."
  echo "Install a full build (the winget/brew/apt ones above all include it)."
fi

python3 -m venv .venv
# shellcheck disable=SC1091
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# Pre-download the speech model so the first real run isn't a surprise wait.
python - <<'PY'
from faster_whisper import WhisperModel
print("fetching speech model (~150 MB, once)...")
WhisperModel("base", device="cpu", compute_type="int8")
print("ready")
PY

echo
echo "Setup done. Check it with:"
echo "  source .venv/bin/activate && python -m pytest tests/ -q"
