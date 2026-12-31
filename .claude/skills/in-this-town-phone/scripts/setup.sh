#!/usr/bin/env bash
# One-time setup per cloud session. Safe to run again.
set -euo pipefail
C="$HOME/.cache/in-this-town-phone"; mkdir -p "$C/models"; cd "$C"
[ -x v/bin/python ] || python3 -m venv v
v/bin/python -c 'import kokoro_onnx, soundfile, faster_whisper' 2>/dev/null || v/bin/pip install -q kokoro-onnx soundfile faster-whisper
[ -d node_modules/three ] || { [ -f package.json ] || echo '{"private":true}' > package.json; npm i --silent --no-fund --no-audit three@0.170.0 @fontsource/anton; }
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "models/$f" ] || { curl -sSL --fail -o "models/$f.part" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"; mv "models/$f.part" "models/$f"; }
done
command -v ffmpeg >/dev/null || { echo "ffmpeg missing"; exit 1; }
echo READY
