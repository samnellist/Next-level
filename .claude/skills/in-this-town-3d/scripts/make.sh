#!/bin/bash
# One entry point for every Blender and ffmpeg step of a story.
#   scripts/make.sh <story_dir> cast              cast lineup + one close-up each  -> check/cast_sheet.jpg
#   scripts/make.sh <story_dir> stills [3,7,12]   two stills per shot              -> check/shots_sheet.jpg
#   scripts/make.sh <story_dir> frame <sec>       one full-size frame              -> check/frame_<sec>.jpg
#   scripts/make.sh <story_dir> anim [f0 f1]      all frames (resumes if stopped)  -> frames/
#   scripts/make.sh <story_dir> sounds            footsteps + SOUNDS cues + music bed -> voice/mix.wav (40 s, no render)
#   scripts/make.sh <story_dir> final             picture + sound mix + captions, -14 LUFS -> <name>.mp4 and <name>_send.mp4
#                                                 (NOSOUND=1: voice only)
set -euo pipefail
SK="$(cd "$(dirname "$0")/.." && pwd)"
S="$(cd "$1" && pwd)"; M="$2"; shift 2
NAME="$(basename "$S")"
B="${BLENDER:-}"
if [ -z "$B" ]; then for c in /Applications/Blender.app/Contents/MacOS/Blender "$HOME/Applications/Blender.app/Contents/MacOS/Blender" "$(command -v blender 2>/dev/null)" "$HOME/.local/share/in-this-town-3d/blender/blender"; do [ -n "$c" ] && [ -x "$c" ] && { B="$c"; break; }; done; fi
[ -x "${B:-}" ] || { echo "Blender not found: run install.sh or set BLENDER=/path/to/blender"; exit 1; }
mkdir -p "$S/check"
run() { "$B" -b --factory-startup -P "$SK/lib/kit.py" -- "$S" "$@"; }
sheet() {  # sheet <out.jpg> <columns> <files...>
  local out="$1" cols="$2"; shift 2; local n=$#; [ "$n" -lt "$cols" ] && cols=$n; local rows=$(( (n + cols - 1) / cols )); local args=()
  for f in "$@"; do args+=(-i "$f"); done
  local inputs=""; for ((i=0; i<n; i++)); do inputs+="[$i:v]scale=270:480,setsar=1[v$i];"; done
  local cat=""; for ((i=0; i<n; i++)); do cat+="[v$i]"; done
  # pad with black so the last row is full
  local pad=$(( rows * cols - n )); local extra=""
  for ((i=0; i<pad; i++)); do extra+="color=black:s=270x480:d=1[p$i];"; cat+="[p$i]"; done
  local tot=$(( rows * cols )); local layout=""
  for ((i=0; i<tot; i++)); do layout+="$(( (i % cols) * 270 ))_$(( (i / cols) * 480 ))|"; done
  ffmpeg -loglevel error -y "${args[@]}" -filter_complex "${inputs}${extra}${cat}xstack=inputs=$tot:layout=${layout%|}" -frames:v 1 "$out"
}
case "$M" in
  cast)
    run cast > "$S/check/cast.log" 2>&1 || { tail -30 "$S/check/cast.log"; exit 1; }
    sheet "$S/check/cast_sheet.jpg" 6 "$S"/check/cast_one_*.jpg
    echo "CAST $S/check/cast_lineup.jpg $S/check/cast_sheet.jpg" ;;
  stills)
    run stills "$@" > "$S/check/stills.log" 2>&1 || { tail -30 "$S/check/stills.log"; exit 1; }
    grep -E '^(SHOT|UNCLIP)' "$S/check/stills.log" || true
    sheet "$S/check/shots_sheet.jpg" 8 "$S"/check/shot[0-9]*.jpg
    echo "SHEET $S/check/shots_sheet.jpg (each shot: a = early, b = late, left to right)" ;;
  frame)
    run frame "$1" > "$S/check/frame.log" 2>&1 || { tail -30 "$S/check/frame.log"; exit 1; }
    ls "$S"/check/frame_*.jpg | tail -1 ;;
  collide)
    run collide "$@" > "$S/check/collide.log" 2>&1 || { tail -30 "$S/check/collide.log"; exit 1; }
    grep '^COLLIDE' "$S/check/collide.log" ;;
  sounds)
    run sounds > "$S/check/sounds.log" 2>&1 || { tail -30 "$S/check/sounds.log"; exit 1; }
    grep '^SOUNDS' "$S/check/sounds.log"; python3 "$SK/scripts/mix.py" "$S" ;;
  anim)
    run anim "$@" > "$S/render.log" 2>&1 || { tail -30 "$S/render.log"; exit 1; }
    grep '^ANIM' "$S/render.log"; ls "$S/frames" | wc -l ;;
  final)
    HAVE=$(ls "$S/frames" | grep -c '^f_' || true)
    WANT=$(grep -o '[0-9]* frames$' "$S/render.log" 2>/dev/null | head -1 | grep -o '[0-9]*' || echo "$HAVE")
    if [ "$HAVE" -lt "$WANT" ] && [ -z "${PARTIAL:-}" ]; then echo "Only $HAVE of $WANT frames: run 'anim' again, it resumes (or PARTIAL=1)"; exit 1; fi
    AUDIO="$S/voice/narration.wav"
    if [ -z "${NOSOUND:-}" ]; then "$0" "$S" sounds && AUDIO="$S/voice/mix.wav"; fi
    ffmpeg -loglevel error -y -framerate 60 -i "$S/frames/f_%04d.png" -vf "eq=saturation=${GRADE_SAT:-1.2}" -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p "$S/picture.mp4"
    "$B" -b --factory-startup -P "$SK/lib/compose.py" -- "$S/picture.mp4" "$AUDIO" "$S/voice/words.json" "$S/composed.mp4" \
      > "$S/check/compose.log" 2>&1 || { tail -30 "$S/check/compose.log"; exit 1; }
    ffmpeg -loglevel error -y -i "$S/composed.mp4" -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k "$S/$NAME.mp4"
    rm -f "$S/composed.mp4"
    ffmpeg -loglevel error -y -i "$S/$NAME.mp4" -c:v libx264 -crf 26 -preset slow -pix_fmt yuv420p -c:a copy -movflags +faststart "$S/${NAME}_send.mp4"
    i=0; for t in $(python3 -c "
import json; w=json.load(open('$S/voice/words.json')); e=w[-1][1]
print(' '.join(f'{e*k/12+0.4:.2f}' for k in range(12)))"); do
      i=$((i+1)); ffmpeg -loglevel error -y -ss "$t" -i "$S/$NAME.mp4" -frames:v 1 "$S/check/final_$(printf %02d $i).jpg"; done
    sheet "$S/check/final_sheet.jpg" 6 "$S"/check/final_[0-9]*.jpg
    ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate:format=duration -of compact=p=0 "$S/$NAME.mp4"
    ls -la "$S/$NAME.mp4" "$S/${NAME}_send.mp4"; echo "CHECK $S/check/final_sheet.jpg" ;;
  *) echo "unknown step $M"; exit 1 ;;
esac
