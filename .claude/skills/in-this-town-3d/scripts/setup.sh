#!/bin/bash
# Checks everything the skill needs and says what is missing. Downloads nothing unless you pass --download-assets
# (about 221 MB from Poly Haven, all CC0).
SK="$(cd "$(dirname "$0")/.." && pwd)"; ok=1
B="${BLENDER:-}"
if [ -z "$B" ]; then for c in /Applications/Blender.app/Contents/MacOS/Blender "$HOME/Applications/Blender.app/Contents/MacOS/Blender" "$(command -v blender 2>/dev/null)" "$HOME/.local/share/in-this-town-3d/blender/blender"; do [ -n "$c" ] && [ -x "$c" ] && { B="$c"; break; }; done; fi
[ -n "$B" ] && [ -x "$B" ] && echo "ok  Blender: $("$B" --version 2>/dev/null | head -1)" || { echo "MISSING Blender 4.2+ (5.x tested): run install.sh (or set BLENDER=/path)"; ok=0; }
for t in ffmpeg ffprobe whisper-cli; do command -v $t >/dev/null && echo "ok  $t" || { echo "MISSING $t: run install.sh"; ok=0; }; done
M="${WHISPER_MODEL:-$HOME/.cache/in-this-town-3d/models/ggml-large-v3-turbo-q5_0.bin}"
[ -f "$M" ] && echo "ok  whisper model $M" || { echo "MISSING whisper model ($M): run install.sh"; ok=0; }
n=$(ls "$SK"/sfx/*.mp3 "$SK"/music/*.mp3 2>/dev/null | wc -l | tr -d " "); echo "ok  sound library: $n files (python3 scripts/sfx.py list)"
[ -f ~/.config/elevenlabs/key ] || [ -n "${ELEVENLABS_API_KEY:-}" ] && echo "ok  ElevenLabs key" || echo "note: no ElevenLabs key, record the voice yourself as voice/narration.wav"
A="${TOWN_ASSETS:-$SK/assets}"
need="hdri/kloofendal_2k.hdr tex/red_brick tex/exterior_wall_cladding_02 tex/roof_slates_03 tex/pavement_02 tex/asphalt_02 tex/aerial_grass_rock tex/denmin_fabric_02 tex/fabric_pattern_05 tex/fabric_pattern_07 models/island_tree_02 models/fir_sapling_medium models/shrub_sorrel_01"
miss=""; for p in $need; do [ -e "$A/$p" ] || miss="$miss $p"; done
if [ -z "$miss" ]; then echo "ok  assets in $A"; else
  echo "MISSING assets:$miss"; ok=0
  if [ "${1:-}" = "--download-assets" ]; then
    python3 - "$A" <<'EOF'
import json, os, sys, urllib.request
A = sys.argv[1]; UA = {'User-Agent': 'town-skill'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120)
def save(u, p):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if not os.path.exists(p): open(p, 'wb').write(get(u).read()); print('got', p)
f = json.load(get('https://api.polyhaven.com/files/kloofendal_48d_partly_cloudy_puresky'))
save(f['hdri']['2k']['hdr']['url'], os.path.join(A, 'hdri', 'kloofendal_2k.hdr'))
maps = {'Diffuse': 'diff.jpg', 'nor_gl': 'nor.jpg', 'Rough': 'rough.jpg'}
for t in ['red_brick', 'exterior_wall_cladding_02', 'roof_slates_03', 'pavement_02', 'asphalt_02', 'aerial_grass_rock', 'denmin_fabric_02', 'fabric_pattern_05', 'fabric_pattern_07']:
    f = json.load(get('https://api.polyhaven.com/files/' + t))
    for k, v in f.items():
        if k in maps and '2k' in v: save(v['2k']['jpg']['url'], os.path.join(A, 'tex', t, maps[k]))
        elif k.startswith('col_') and '2k' in v: save(v['2k']['jpg']['url'], os.path.join(A, 'tex', t, k + '.jpg'))
for m in ['island_tree_02', 'fir_sapling_medium', 'shrub_sorrel_01', 'grass_medium_01']:
    g = json.load(get('https://api.polyhaven.com/files/' + m))['gltf']['1k']['gltf']
    d = os.path.join(A, 'models', m); save(g['url'], os.path.join(d, m + '.gltf'))
    for rel, inc in g.get('include', {}).items(): save(inc['url'], os.path.join(d, rel))
EOF
  else echo "     run: scripts/setup.sh --download-assets"; fi
fi
[ $ok = 1 ] && echo "READY" || echo "NOT READY"
