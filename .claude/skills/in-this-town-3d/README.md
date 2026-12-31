# in-this-town-3d

A Claude Code skill that makes finished **"In This Town" story Shorts** (1080x1920, 60 fps, about 2 minutes):
Roblox-style 3D characters with real cloth, a whole little town (street, houses, kitchen, kids' room, school,
downtown, farm road), a fast narrator voice, a cut every 1 to 1.6 seconds, one-word captions, music, footsteps
and sound effects. You give it one idea ("In this town, a giant plays tag every Saturday"); Claude writes the
story, voices it, stages every shot in Blender code, checks its own frames, renders and mixes the final video.

It was built to the measured numbers of 318 viral Shorts in the niche (pace, cut rate, story shape, light,
sound; see `references/`). Nothing in it promises views: the story is what separates a Short.

## Install (one message to Claude Code)

> Install this skill: https://github.com/vladgermanyuk/in-this-town-3d

Claude clones it into `~/.claude/skills/in-this-town-3d` and runs `install.sh`, which fetches everything else:

| What | Size | How |
|---|---|---|
| Blender 4.2+ (5.x tested) | ~400 MB | Homebrew cask on macOS, blender.org tarball on Linux |
| ffmpeg, whisper.cpp | small | Homebrew / apt + a local build |
| whisper model large-v3-turbo q5_0 | ~550 MB | Hugging Face |
| textures, trees, sky | ~210 MB | Poly Haven (CC0) |
| sound effects and two music beds | in the repo | made with ElevenLabs for this skill |

By hand:

```bash
git clone https://github.com/vladgermanyuk/in-this-town-3d ~/.claude/skills/in-this-town-3d
bash ~/.claude/skills/in-this-town-3d/install.sh
```

macOS (Apple Silicon is fastest) or Debian/Ubuntu Linux. On macOS Homebrew must be there first (the installer
prints the command if it is not, because it asks for your password). Windows: use WSL2 with Ubuntu.

## The voice (ElevenLabs)

The narrator is an ElevenLabs voice, so you need an ElevenLabs account (a Short costs about 3,000 characters).
Put your API key in a file yourself, never in a chat:

```bash
mkdir -p ~/.config/elevenlabs && nano ~/.config/elevenlabs/key && chmod 600 ~/.config/elevenlabs/key
```

The default voice is "Lowy" from the ElevenLabs Voice Library. If your account cannot use it, add it to your
voices in the library, or set `VOICE_ID` to another young narrator. No account: record the story yourself and
save it as `stories/<name>/voice/narration_raw.wav`.

## Use

In Claude Code: *"make an in this town short: in this town, every time you lie, it starts raining on you"*
(or in your own language). Claude asks before long or paid steps, shows you stills before the long render,
and sends you the final MP4. Rendering a 2-minute Short takes about 1.5 hours on an M-series Mac.

What is inside:

- `SKILL.md`: the method Claude follows (story shape, staging, camera, checklist for every still, sound).
- `lib/`: the town, the characters, the sets and the frame-by-frame kit (Blender Python).
- `scripts/`: story checker, voice, word timing, sound library, mixing, `make.sh` (cast, stills, collide, anim, final).
- `stories/`: real Shorts made with it (`statue` is the strongest), plus demos of the cast (`family`) and every place (`sets`).
- `references/`: the teardown of 318 hits (`BRANDBOOK.md`, in Russian), the animation spec, the first study.

## Rules it keeps

Our own characters only: no Roblox logos, models, clothing, faces or footage, and no clips, music or sounds
from other videos. Say "Roblox-style". Nothing is uploaded or published anywhere without your yes.

## License

Code: MIT. Textures, trees and sky: Poly Haven, CC0 (downloaded, not in the repo). Sound effects and music in
`sfx/` and `music/`: generated with ElevenLabs on a paid plan for this skill; use them in your own videos.
