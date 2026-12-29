#!/bin/bash
# Once per chat (~1 min). Then: . /tmp/studio-venv/bin/activate
set -e
D="$(cd "$(dirname "$0")" && pwd)"; V=/tmp/studio-venv
ldconfig -p | grep -q libEGL.so.1 || { (apt-get update -qq; apt-get install -y -qq libegl1 libgl1 libxi6 libxxf86vm1 libxfixes3 libxrender1 libxkbcommon0 libsm6) >/dev/null 2>&1; }
command -v ffmpeg >/dev/null || apt-get install -y -qq ffmpeg >/dev/null 2>&1
[ -x $V/bin/python ] || python3 -m venv $V
. $V/bin/activate
pip install -q bpy==5.3.1 kokoro-onnx==0.6.1 faster-whisper==1.2.1 soundfile numpy scipy scikit-image pillow requests || pip install -q bpy kokoro-onnx faster-whisper soundfile numpy scipy scikit-image pillow requests   # second try: a newer Python needs a newer bpy
M=/tmp/studio-models; mkdir -p $M
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s $M/$f ] || { curl -fsSL -o $M/$f.part https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f && mv $M/$f.part $M/$f; }; done
python -c "import bpy, kokoro_onnx, faster_whisper, skimage; print('studio ready: Blender', bpy.app.version_string)"
echo "Now run:  . $V/bin/activate"
