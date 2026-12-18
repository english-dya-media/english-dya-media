#!/usr/bin/env bash
# One-time setup of a fresh machine: drawing library, voice + speech-recognition models (~0.5 GB, cached).
# `bash setup.sh figures` installs the drawing library only, which is all the daily figure needs.
set -euo pipefail
cd "$(dirname "$0")"
CACHE="${GEOWORKS_CACHE:-$HOME/.cache/geoworks}"; mkdir -p "$CACHE"
[ -d node_modules/@napi-rs/canvas ] || npm install --no-audit --no-fund --silent
if [ "${1:-}" = "figures" ]; then node -e "require('./lib/fig')" && echo "setup ok (figures only)"; exit 0; fi   # figures need no models
command -v ffmpeg >/dev/null || { echo "ffmpeg is missing"; exit 1; }
python3 -c "import kokoro_onnx, soundfile, sherpa_onnx" 2>/dev/null || pip install --break-system-packages -q kokoro-onnx soundfile sherpa-onnx
get() { [ -s "$CACHE/$1" ] || curl -sS -L --fail --max-time 900 -o "$CACHE/$1" "$2"; }
get kokoro-v1.0.onnx "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx"
get voices-v1.0.bin  "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin"
if [ ! -d "$CACHE/sherpa-onnx-whisper-base.en" ]; then
  get whisper-base.en.tar.bz2 "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2"
  tar xjf "$CACHE/whisper-base.en.tar.bz2" -C "$CACHE" && rm -f "$CACHE/whisper-base.en.tar.bz2"
fi
node -e "require('./lib/gw')" && echo "setup ok (models in $CACHE)"
