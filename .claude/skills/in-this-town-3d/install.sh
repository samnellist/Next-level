#!/usr/bin/env bash
# One-time setup for the in-this-town-3d skill. Safe to run again: it only fetches what is missing.
#   bash install.sh            install everything (macOS with Homebrew, or Debian/Ubuntu Linux)
# What it installs or downloads, and roughly how big:
#   Blender (~400 MB), ffmpeg, whisper.cpp (whisper-cli), the whisper model large-v3-turbo q5_0 (~550 MB),
#   the Poly Haven textures, trees and sky (~220 MB, CC0). The sound library and music beds ship with the repo.
# Your ElevenLabs key is never asked for in chat: put it in ~/.config/elevenlabs/key yourself (see the end).
set -uo pipefail
SK="$(cd "$(dirname "$0")" && pwd)"
CACHE="$HOME/.cache/in-this-town-3d"; LOCAL="$HOME/.local/share/in-this-town-3d"; BIN="$HOME/.local/bin"
MODEL="${WHISPER_MODEL:-$CACHE/models/ggml-large-v3-turbo-q5_0.bin}"
OS="$(uname -s)"
say() { printf '\n== %s\n' "$*"; }
have() { command -v "$1" >/dev/null 2>&1; }

# 0. make the skill visible to Claude Code
say "Skill folder"
DEST="$HOME/.claude/skills/in-this-town-3d"
if [ "$(cd "$DEST" 2>/dev/null && pwd -P)" = "$(cd "$SK" && pwd -P)" ]; then
  echo "ok  $DEST"
elif [ -e "$DEST" ]; then
  echo "ok  $DEST already exists (left as it is)"
else
  mkdir -p "$HOME/.claude/skills" && ln -s "$SK" "$DEST" && echo "ok  linked $DEST -> $SK"
fi

find_blender() {
  for c in "${BLENDER:-}" /Applications/Blender.app/Contents/MacOS/Blender "$HOME/Applications/Blender.app/Contents/MacOS/Blender" \
           "$(command -v blender 2>/dev/null)" "$LOCAL/blender/blender"; do
    [ -n "$c" ] && [ -x "$c" ] && { echo "$c"; return 0; }
  done; return 1
}

# 1. tools
say "Tools: Blender, ffmpeg, whisper-cli"
if [ "$OS" = "Darwin" ]; then
  if ! have brew; then
    echo "Homebrew is needed (it asks for your Mac password, so run it yourself):"
    echo '  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"'
    echo "then run: bash $SK/install.sh"; exit 1
  fi
  have ffmpeg || brew install ffmpeg
  have whisper-cli || brew install whisper-cpp
  find_blender >/dev/null || brew install --cask blender
elif [ "$OS" = "Linux" ]; then
  SUDO=""; [ "$(id -u)" != 0 ] && have sudo && SUDO="sudo"
  if ! have ffmpeg || ! have cmake || ! have git || ! have g++; then
    if have apt-get; then $SUDO apt-get update -y && $SUDO apt-get install -y ffmpeg git cmake build-essential curl xz-utils libxi6 libxkbcommon0 libsm6 libgl1
    else echo "Install ffmpeg, git, cmake and a C++ compiler with your package manager, then run this again."; exit 1; fi
  fi
  if ! have whisper-cli; then
    mkdir -p "$LOCAL" "$BIN"
    [ -d "$LOCAL/whisper.cpp" ] || git clone --depth 1 https://github.com/ggml-org/whisper.cpp "$LOCAL/whisper.cpp"
    (cd "$LOCAL/whisper.cpp" && cmake -B build -DCMAKE_BUILD_TYPE=Release >/dev/null && cmake --build build -j --config Release)
    ln -sf "$LOCAL/whisper.cpp/build/bin/whisper-cli" "$BIN/whisper-cli"
    case ":$PATH:" in *":$BIN:"*) ;; *) echo "note: add $BIN to your PATH (export PATH=\"$BIN:\$PATH\")";; esac
    export PATH="$BIN:$PATH"
  fi
  if ! find_blender >/dev/null; then
    URL="$(python3 - <<'EOF'
import re, urllib.request
base = 'https://download.blender.org/release/'
idx = urllib.request.urlopen(base, timeout=60).read().decode()
vers = sorted({tuple(map(int, m)) for m in re.findall(r'Blender(\d+)\.(\d+)/', idx) if int(m[0]) >= 4})
for v in reversed(vers):
    d = f'{base}Blender{v[0]}.{v[1]}/'
    files = re.findall(r'href="(blender-[\d.]+-linux-x64\.tar\.xz)"', urllib.request.urlopen(d, timeout=60).read().decode())
    if files:
        files.sort(key=lambda f: tuple(int(x) for x in re.findall(r'\d+', f)[:3])); print(d + files[-1]); break
EOF
)"
    [ -n "$URL" ] || { echo "Could not find a Blender download; install Blender 4.2+ and set BLENDER=/path/to/blender"; exit 1; }
    echo "Blender: $URL"; mkdir -p "$LOCAL/blender"
    curl -L --fail "$URL" | tar -xJ -C "$LOCAL/blender" --strip-components=1
  fi
else
  echo "This installer supports macOS and Linux (on Windows use WSL2 with Ubuntu)."; exit 1
fi
B="$(find_blender)" && echo "ok  Blender: $("$B" --version 2>/dev/null | head -1)" || { echo "Blender missing"; exit 1; }
have ffmpeg && echo "ok  ffmpeg" ; have whisper-cli && echo "ok  whisper-cli"

# 2. the whisper model (word times for shots and captions)
say "Whisper model"
if [ -f "$MODEL" ]; then echo "ok  $MODEL"; else
  mkdir -p "$(dirname "$MODEL")"
  curl -L --fail -o "$MODEL.part" https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-large-v3-turbo-q5_0.bin && mv "$MODEL.part" "$MODEL" && echo "ok  $MODEL"
fi

# 3. textures, trees and sky from Poly Haven (CC0)
say "Town assets (Poly Haven, CC0)"
[ -L "$SK/assets" ] || mkdir -p "$SK/assets"
bash "$SK/scripts/setup.sh" --download-assets | grep -E "^(got|MISSING assets|ok  assets)" || true

# 4. check
say "Check"
bash "$SK/scripts/setup.sh"
if [ ! -f "$HOME/.config/elevenlabs/key" ] && [ -z "${ELEVENLABS_API_KEY:-}" ]; then
  cat <<EOF

The narrator voice uses ElevenLabs (a paid account; a Short costs about 3,000 characters).
Put your API key in a file yourself (do not paste it into a chat):
  mkdir -p ~/.config/elevenlabs && pbpaste > ~/.config/elevenlabs/key && chmod 600 ~/.config/elevenlabs/key   # macOS, key copied first
  mkdir -p ~/.config/elevenlabs && nano ~/.config/elevenlabs/key && chmod 600 ~/.config/elevenlabs/key        # anywhere
No key? Record the story yourself and save it as stories/<name>/voice/narration_raw.wav.
EOF
fi
