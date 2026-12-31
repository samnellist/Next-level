#!/usr/bin/env bash
# One-time setup per cloud session. Safe to run again. About 7 GB, mostly the natural voice (set NOVOICE=1 to skip it).
set -euo pipefail
C="$HOME/.cache/in-this-town-phone"; mkdir -p "$C"; cd "$C"
[ -x v/bin/python ] || python3 -m venv v
v/bin/python -c 'import numpy, soundfile, faster_whisper' 2>/dev/null || v/bin/pip install -q numpy soundfile faster-whisper
[ -d node_modules/three ] && [ -d node_modules/@fontsource/fredoka ] || { [ -f package.json ] || echo '{"private":true}' > package.json; npm i --silent --no-fund --no-audit three@0.170.0 @fontsource/fredoka; }
if [ -z "${NOVOICE:-}" ] && [ ! -x "$C/voice" ]; then
  if [ -x "$HOME/.cache/itt-voices/cb/bin/python" ]; then ln -s "$HOME/.cache/itt-voices/cb" cb; else python3.11 -m venv cb; cb/bin/pip install -q chatterbox-tts faster-whisper soundfile; fi
  cb/bin/python -c 'import chatterbox, faster_whisper, soundfile' 2>/dev/null; printf '#!/bin/sh\nexec "%s" "$@"\n' "$C/cb/bin/python" > voice; chmod +x voice
fi
command -v ffmpeg >/dev/null || { echo "ffmpeg missing"; exit 1; }
echo READY
