#!/bin/bash
# One-time setup so any cloud chat can make videos with the 2D cartoon engine.
#   bash wwhi/setup_cloud.sh        (then: . /tmp/wwhi-venv/bin/activate)
set -e
cd "$(dirname "$0")"
V=/tmp/wwhi-venv
if [ ! -x $V/bin/python ]; then python3 -m venv $V; fi
. $V/bin/activate
pip install -q --upgrade pip
pip install -q skia-python==144.1 kokoro-onnx==0.6.1 faster-whisper==1.2.1 soundfile==0.14.0 av==19.1.0 numpy pillow requests
mkdir -p models
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s models/$f ] || curl -sSL -o models/$f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f
done
command -v ffmpeg >/dev/null || { apt-get update -qq && apt-get install -y -qq ffmpeg; }
python -c "import skia, kokoro_onnx, faster_whisper; print('engine ready')"
echo "Use: . $V/bin/activate ; cd wwhi/pipeline ; python voice.py ../videos/<key>.json ; cd ../cartoon ; python render.py <key>"
