---
name: in-this-town-phone
description: Make a finished "In this town..." blocky, Roblox-style story Short (1080x1920, about 55 s) entirely in a Claude cloud session, so it works from a phone with no computer, no paid voice and no Blender. Use for "in this town", "in this world", "Roblox story short" or a one-line town rule. Use it for any new or remade video in this style.
---

# In This Town, from a phone

The user gives one rule ("In this town, everyone gets one undo button"). You write the story, stage it, check your own pictures, and send the finished MP4 with SendUserFile. Talk to the user in short, plain words.

`P=<this skill's base directory>`, `C=~/.cache/in-this-town-phone`, `PY=$C/v/bin/python`, `ST=in-this-town/<name>` in the working folder (make it; never write new stories inside the skill).

## What the biggest ones do (studied from four the user sent; 534K to 1.2M likes on three)
- **One impossible idea you can SEE in two seconds**, with the sound off: houses stacked to the moon, towns inside towns. If the idea needs explaining, pick another. The first shot shows it happening, never a street of people standing.
- **A short, flat joke nearly every line.** Say the mad thing as if it were normal, then stop: "Like the WiFi." "He's been up there since March."
- **A running gag and a hidden answer.** One line comes back (Grandma's "Great view"), and the ending was in plain sight in shot one, so people watch again. Say so: "Go back to the start, and look up."
- **Huge against tiny**: wide lens (`fov` 70-80), camera low, swooping or pulling back, something enormous in the sky.
- **A rule with money or unfairness in it** (rich people buy extra, poor people improvise) gives free jokes.
- They run 165-208 words a minute, with a beat of silence after punchlines. Use `WPM=215 BREATH=.2 SLOW=.88` and `$ST/pauses.json` (`{"all": .1, "16": .6}`: extra silence after every line, and after line 16, counted from 0).
- Take the techniques only. Write a new story every time.
Use **look 2** for every new story (`export const look = 2;` in shots.js): painted skies, glossy toy people, surface grain, glow, big yellow popping captions. `$P/stories/gravity/` is the worked example; copy its shape.

## Also good (measured on a hit with 333K likes)
- **Wide camera.** Whole bodies, whole houses, sky and street. Close-ups are rare and short.
- **The rule is always on screen**, as an object or something in the sky. The tornado story used a button over every head (`button: 0` hides it).
- **Big stakes.** Quick jokes first, then something threatens the whole town, only the hero can help, and it costs them.
- **The world changes**: street, kitchen, classroom, bedroom, then a storm or night sky. Crowds, not one person.
- A cut every 1-1.5 s, small rounded white captions in the middle.
- Learn from other people's videos, but never copy their story, characters, names, logos or sounds.

## Steps
1. **Setup**, once per session: `bash $P/scripts/setup.sh` (about 7 GB, a few minutes, ends with READY).
2. **Story**: `$ST/story.txt`, one short sentence per line, 30-38 lines, 200-240 words.
   - Line 1 starts "In this town,". Then "everyone wastes it, except me", 4 quick funny neighbours, the hero nearly using it, the disaster (about 45% in), everyone else has run out, the hero pays the price, and a last joke that calls back to an early one.
   - Slow down for the peak and show it, don't have people explain it: everyone closes their eyes without a word, then a countdown with the danger closer on each number, and the hero acting just before it hits. Move the camera closer to faces there.
   - Kid-friendly and original.
   - For a part 2, hide one fair clue in plain sight, stop right before the answer, and end on "Follow for part two." Keep a twist to one simple idea.
   - A line that is one word three or more times ("Huss. Huss. Huss.") is fired off very fast, one every .2 s. End it with ... for half a second (`GAP`) before the next one. Cut and bounce to that beat.
   - Stay on the one idea the user gave. No extra twists, monsters or scenes after the cliffhanger: stop on the strongest line, then the follow line.
3. **Voice**: `$C/voice $P/scripts/voice.py $ST` in the background (about 5 minutes). It is Chatterbox, an expressive free voice, lifted to about 236 Hz at 255+ words a minute with tiny gaps, to match a hit's measured style (242 Hz, lively, no pauses). Never clone a real creator's voice. End a line with ... for half a second of silence before a big moment. `LIVELY`, `SEED`, `HZ`, `WPM` tune it; only changed lines are spoken again.
   For a chant or panic story keep 255 words a minute; for a funny one use the slower settings above.
   Nobody has confirmed the trend's own narrator; the likeliest is ElevenLabs "Chris", sped up (named by one creator guide). If the user has an ElevenLabs key, use the request_credential tool (host `api.elevenlabs.io`, header `xi-api-key`), never chat, then `ENGINE=eleven`. That path is untested. Tell them to check their plan allows videos that earn money.
4. **Shots**: write `$ST/shots.js`. Read `$P/stories/gravity/shots.js` first (`tornado` is the older look) and copy its shape:
   - `setup(scene)` returns every actor and prop (all hidden, then shown each frame by `at()`/`put()`).
   - `shots[i]` lists the shots for story line i; they share that line's time. Give a shot `on: n` to start it exactly as word n (from 0) is said, so a fridge lands on "fridge"; always do this when a line names several things. `play` and `over` get a last argument `w`, the seconds at which each word is said.
   - Look 2 extras: `glow` per shot (.26), `motes(n, colours, radius, up)` floating bits, poses float flail up. Set `world.houses.visible = false` to fly your own houses.
   - A shot has `cam: [from, to]`, `look: [from, to]`, `play(c, t, k)`, and optional `fov` (60), `mood` (`day`, `storm`, `night`, `sunset`, `dark`), `rubble: 1`, `linear`, `shake`, `boom: seconds` (impact), `lines: 1` (speed lines), `over(g, t, k)`.
   - Places (`lib/town.js`): the street along x (pavements at z=+-7.5, y=.2; porches start at z=+-11.5, so keep cameras between them), the hill at (0, 14, 95) looking down on the town, the woods at (0, 0, -420) with a path toward +z, bedroom x=400 (bed at x=392: `at(392, 2.95, -2.4).pose('lie')`), kitchen x=600, classroom x=800 (back walls at z=-9). `house()`, `car()` and `tornado()` can be moved as props. Lamp posts stand at x=-112+20n (z=-9) and x=-103+20n (z=9).
   - People face +z when turn is 0. Poses: stand walk run cheer sad shock point press slap hold crouch wave sit hand pump knock proud pushup lie hug dance dribble (set `p.beat`, seconds a bounce) shoot aim shrug. Faces: smile happy sad shock flat angry smug nervous closed void (black eyes, smiling) glow (monster). `button: 0` on a Person hides the button. `.on(true/false, secondsSinceChange)` sets the button.
   - Helpers: `people(n)` and `crowd(c, n, at, t, pose, face)` with `bunch()` for crowds, `sign('TWO|LINES', width)` for writing on walls and boards, and for `over`: `banner(g, 'WORD', t, colour)` (a big word, never cut off), `vignette`, `tint`, `rain`, `disco`.
   - Props: monsters: any `Person` whose face splits open sideways, so it keeps its own hair and clothes: `p.at(...).pose('roar'|'reach'|'walk', t).maw(k, size)` with k = `snap(t, openAt, shutAt)` or `chomp(t)`; it also gets taller; call `p.maw(0)` at the start of every other shot, a basketball court at x=1200 (hoop at (1200, 9.4, -13.5), stands behind), `basketball()`, `blaster()` (add it to `p.aR`, pose aim; never show anyone being hit), `bow()` (add it to `p.head`), `smoke(n, colour)`, `followCard(g, t)` for a part-2 ending. Copy `in-this-town/party|lie|twin/shots.js` if the repository has them.
   - Captions sit in the middle of the picture, so aim `look` below the face when a smile or the eyes matter. Keep crowds off the camera's side of the street, and races away from the parked cars.
   - One person head to toe with the button needs the camera about 10 away; groups 13-18.
5. **Check**: `node $P/scripts/render.js $ST stills`, then look at `$ST/out/sheet.jpg`. Fix blocked cameras, people seen from behind, dark pictures, and anything that doesn't show what the line says. Repeat until every shot reads.
6. **Sound**: `$ST/sounds.json`: `music` is a list of `[from line, track]`: `bounce` (happy), `worry` (tense), `playful`, `tense`, or `null` for silence on the big decision. Cues are `[line, seconds after the line starts, sound, dB]`, from `$P/sfx/`, 40-55 a minute. Cuts get a whoosh by themselves.
7. **Video**: `WORKERS=4 node $P/scripts/render.js $ST video` in the background, then `$PY $P/scripts/mix.py $ST` -> `$ST/out/<name>.mp4`, and `<name>_no_music.mp4` for adding a song in the YouTube app. Look at 4 frames a second of the finished file before sending it: a blocked camera can last a moment. `ONLY=2` redraws one part after a fix in it.
8. **Send** the MP4 plus a title (under 60 characters, ends with an emoji), a one-line description with a question and hashtags, and a pinned comment. Never upload it anywhere unless the user asks.

Never build a real song or another video's audio into a file. The song most often named for this trend is "Numbers" by Temporex: the user can look for it in the YouTube app's sound picker and put it, quietly, over the no-music version.

Say "Roblox-style": no Roblox logos, faces, models or footage. `bounce`, `worry`, `boom`, `fail`, `heartbeat`, `rewind`, `sparkle`, `wind`, `growl`, `bounce`, `swish` and `blast` are original (`scripts/make_audio.py`). The other music and sounds come from github.com/vladgermanyuk/in-this-town-3d (MIT, see SOUNDS-LICENSE.txt; its README allows using them in your own videos).
The cloud session is wiped later: send the video before finishing, and don't commit `out/`.
