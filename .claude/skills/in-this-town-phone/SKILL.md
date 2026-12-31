---
name: in-this-town-phone
description: Make a finished "In this town..." blocky, Roblox-style story Short (1080x1920, about 40 s) entirely in a Claude cloud session, so it works from a phone with no computer, no paid voice and no Blender. Use for "in this town", "in this world", "Roblox story short" or a one-line town rule. Use it for any new or remade video in this style.
---

# In This Town, from a phone

The user gives one rule ("In this town, everyone gets one undo button"). You write the story, stage it, check your own pictures, and send the finished MP4 with SendUserFile. Talk to the user in short, plain words.

`P=<this skill's base directory>`, `PY=~/.cache/in-this-town-phone/v/bin/python`, `ST=in-this-town/<name>` in the working folder (make it; never write new stories inside the skill).

1. **Setup**, once per session: `bash $P/scripts/setup.sh` (about 350 MB, ends with READY).
2. **Story**: write `$ST/story.txt`, one short sentence per line (each line is a beat; 22-28 lines, 140-170 words).
   - Line 1 is the rule, starting "In this town,". Then 2-3 funny quick examples of neighbours. Then the narrator's own problem.
   - The rule has a cost. Someone gives something up for someone else. The twist comes about 70% in, and the last line pays it off.
   - Write an original story. Don't copy other channels' stories, characters or clips. Keep it kid-friendly.
3. **Voice**: `$PY $P/scripts/voice.py $ST` (free Kokoro `am_adam`; `SPEED`, `VOICE` can be set). Aim for 35-50 s.
4. **Shots**: write `$ST/shots.js`. Read `$P/stories/undo/shots.js` first and copy its shape:
   - `setup(scene)` returns every actor and prop (all are hidden, then `at()`/`put()` shows them, each frame).
   - `shots[i]` is the list of shots for story line i; they share that line's time. Aim for a cut every 1-1.7 s.
   - A shot has `cam: [from, to]`, `look: [from, to]`, optional `fov`, `linear`, `shake`, `play(c, t, k)` and `over(g, t, k)`.
   - Places (`lib/town.js`): street around x=0 (pavement z=-5.8, houses behind it, facing +z), football pitch at x=200, bedroom at x=400. Add new places or props in `setup`, or in the library if they will be reused.
   - Poses: stand walk run cheer sad shock point press hold crouch wave. Faces: smile happy sad shock flat angry smug.
   - The frame is tall and narrow. One person head to toe needs the camera about 9 units away; two people need 12-15. Captions sit at 66% of the height: keep faces above them.
5. **Check**: `node $P/scripts/render.js $ST stills`, then look at `$ST/out/sheet.jpg`. Fix cut-off heads, hidden props, and anything that doesn't show what the line says. Repeat until every shot reads.
6. **Sound**: write `$ST/sounds.json`: `music` is `playful` or `tense`; cues are `[line, seconds after the line starts, sound, dB]`. Sounds are the files in `$P/sfx/`. Cuts get a whoosh by themselves.
7. **Video**: `node $P/scripts/render.js $ST video` in the background, then `$PY $P/scripts/mix.py $ST` -> `$ST/out/<name>.mp4`. Look at a few frames of the finished file before sending it.
8. **Send** the MP4 plus a title (under 60 characters, ends with an emoji), a one-line description with a question and hashtags, and a pinned comment. Never upload it anywhere unless the user asks.

Say "Roblox-style": no Roblox logos, faces, models or footage. Music and sounds come from github.com/vladgermanyuk/in-this-town-3d (MIT, see SOUNDS-LICENSE.txt; its README allows using them in your own videos).
The cloud session is wiped later: send the video before finishing, and don't commit `out/`.
