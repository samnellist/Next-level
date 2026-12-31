---
name: in-this-town-phone
description: Make a finished "In this town..." blocky, Roblox-style story Short (1080x1920, about 40 s) entirely in a Claude cloud session, so it works from a phone with no computer, no paid voice and no Blender. Use for "in this town", "in this world", "Roblox story short" or a one-line town rule. Use it for any new or remade video in this style.
---

# In This Town, from a phone

The user gives one rule ("In this town, everyone gets one undo button"). You write the story, stage it, check your own pictures, and send the finished MP4 with SendUserFile. Talk to the user in short, plain words.

`P=<this skill's base directory>`, `PY=~/.cache/in-this-town-phone/v/bin/python`, `ST=in-this-town/<name>` in the working folder (make it; never write new stories inside the skill).

1. **Setup**, once per session: `bash $P/scripts/setup.sh` (about 500 MB, ends with READY).
2. **Story**: write `$ST/story.txt`, one short sentence per line (each line is a beat; 22-28 lines, 140-170 words).
   - Line 1 is the rule, starting "In this town,". Then 2-3 funny quick examples of neighbours. Then the narrator's own problem.
   - The rule has a cost. Someone gives something up for someone else. The twist comes about 70% in, and the last line pays it off.
   - Write an original story. Don't copy other channels' stories, characters or clips. Keep it kid-friendly.
3. **Voice**: `$PY $P/scripts/voice.py $ST` makes the trend's voice: 255 words a minute, pitched up to 188 Hz (the measured average of the hits). Free Kokoro `am_liam` by default (`VOICE=am_michael` or `am_puck` also work).
   Nobody has confirmed the trend's own narrator; the likeliest is ElevenLabs "Chris", sped up (named by one creator guide). If the user has an ElevenLabs key, ask for it with the request_credential tool (host `api.elevenlabs.io`, header `xi-api-key`), never in chat, then run with `ENGINE=eleven`. That path has not been tried yet: check the result. Tell them to check their plan allows videos that earn money.
   Aim for 35-50 s.
4. **Shots**: write `$ST/shots.js`. Read `$P/stories/undo/shots.js` first and copy its shape:
   - `setup(scene)` returns every actor and prop (all are hidden, then `at()`/`put()` shows them, each frame).
   - `shots[i]` is the list of shots for story line i; they share that line's time. Aim for a cut every 1-1.7 s.
   - A shot has `cam: [from, to]`, `look: [from, to]`, optional `fov`, `linear`, `shake`, `boom: seconds` (impact: flash, zoom and shake), `lines: 1` (speed lines), `play(c, t, k)` and `over(g, t, k)`. Every cut lands with a small zoom, and people blink, by themselves.
   - Export `hook` (question on screen for the first 2.4 s) and `ask` (end card question with COMMENT BELOW).
   - Keep it exciting: something slams, falls or explodes in the first half second; an emote (`emote('!')`), `burst()` (confetti, dust, crumbs), chase or impact every 3-4 s; a face change on each joke.
   - Places (`lib/town.js`): street around x=0 (pavement z=-5.8, houses behind it, facing +z), football pitch at x=200, bedroom at x=400. Add new places or props in `setup`, or in the library if they will be reused.
   - Poses: stand walk run cheer sad shock point press hold crouch wave. Faces: smile happy sad shock flat angry smug.
   - The frame is tall and narrow. One person head to toe needs the camera about 9 units away; two people need 12-15. Captions sit at 66% of the height: keep faces above them.
5. **Check**: `node $P/scripts/render.js $ST stills`, then look at `$ST/out/sheet.jpg`. Fix cut-off heads, hidden props, and anything that doesn't show what the line says. Repeat until every shot reads.
6. **Sound**: write `$ST/sounds.json`: `music` is a list of `[from line, track]`: `bounce` (happy synth), `worry` (tense), `playful`, `tense`, or `null` for silence. Switch to `worry` when it goes wrong, go silent on the big decision, and bring `bounce` back on the payoff. Cues are `[line, seconds after the line starts, sound, dB]`. Sounds are the files in `$P/sfx/` (`boom`, `fail`, `heartbeat`, `rewind` and `sparkle` suit big moments). Use 18-22 a minute. Cuts get a whoosh by themselves.
7. **Video**: `node $P/scripts/render.js $ST video` in the background, then `$PY $P/scripts/mix.py $ST` -> `$ST/out/<name>.mp4`, and `<name>_no_music.mp4` for adding a song in the YouTube app. Look at a few frames of the finished file before sending it.
8. **Send** the MP4 plus a title (under 60 characters, ends with an emoji), a one-line description with a question and hashtags, and a pinned comment. Never upload it anywhere unless the user asks.

Never build a real song or another video's audio into a file. The song most often named for this trend is "Numbers" by Temporex: the user can look for it in the YouTube app's sound picker and put it, quietly, over the no-music version.

Say "Roblox-style": no Roblox logos, faces, models or footage. `bounce`, `worry` and the five big-moment sounds are original (`scripts/make_audio.py`). The other music and sounds come from github.com/vladgermanyuk/in-this-town-3d (MIT, see SOUNDS-LICENSE.txt; its README allows using them in your own videos).
The cloud session is wiped later: send the video before finishing, and don't commit `out/`.
