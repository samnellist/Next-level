---
name: in-this-town-3d
description: Make a finished "In This Town" story Short (1080x1920, 60 fps, 45-60 s) in Blender, with photo-cloth Roblox-style characters, a textured suburban street, the hits' fast high narrator voice (~260 words a minute), cuts every 1-1.6 s with whooshes, a music bed, footsteps and sound effects, and one-word captions - built to the measured numbers of the viral hits. Writes the story, designs the cast, stages every shot in code, renders, voices, captions and checks its own frames. Use for "in this town ...", "make an in this town short", "roblox story short", "сделай in this town", "сделай шортс в стиле in this town", "новых персонажей для in this town". Replaces the older code-drawn in-this-town skill.
---

# in-this-town-3d

One sentence in, one finished Short out. The user brings the rule of the town ("In this town, smiling is
against the law"). You write the story, design the cast, stage every shot, look at your own frames,
render, add the voice and captions. Do not ask for approval at each step; show the cast sheet before the
long render (see step 4) and the finished Short at the end. `examples/smile/` is a complete Short made
this way: read its `short.py` before you write your own, and `stories/statue/short.py` (the best one so far:
a game with the whole street, a sibling at stake) plus `stories/family/short.py` (the recurring cast). Copy its staging, not its
pace: it was made before the hits were measured (165 words a minute, 2.6 s shots, 121 words). New Shorts
follow the numbers below.

The viral hits in this format are made in Blender. Ours: our own characters drawn in code, textures and
trees from Poly Haven (CC0). Never use Roblox logos, models, clothing, faces or game footage, and never
put clips of the hits into the user's video. Say "Roblox-style".

Talk to the user in their language; everything on screen and the narration are in English.

## Setup (first use on a new machine)

Run `bash scripts/setup.sh` from this folder. If it prints READY, go on. If not, tell the user what is
missing and what the installer will fetch (Blender ~400 MB, ffmpeg, whisper.cpp, the whisper model ~550 MB,
Poly Haven textures ~220 MB, CC0), ask once, then run `bash install.sh` in the background and wait for it.
It works on macOS (Homebrew; if Homebrew itself is missing it prints the one command the user must run,
because that asks for their password) and on Debian/Ubuntu Linux. It is safe to run again.

The narrator needs an ElevenLabs key in `~/.config/elevenlabs/key` (or `$ELEVENLABS_API_KEY`). Never ask the
user to paste the key into the chat: tell them to put it in that file themselves (install.sh prints how). The
voice is the ElevenLabs library voice "Lowy" (`VOICE_ID` overrides it; if the API answers 404, the user adds
"Lowy" to their voices in the ElevenLabs Voice Library or picks another young narrator and sets `VOICE_ID`).
Without a key the user can record the story and save it as `stories/<name>/voice/narration_raw.wav`.

## The run

Work in `stories/<short-name>/` inside this skill folder. Note the start time.

1. **Story** -> `story.txt` (shape below). 420 to 600 words (about 2 minutes), short plain sentences, one per line. Then
   `python3 scripts/check_story.py stories/<name>` and fix every FAIL before you spend credits on the
   voice. It also prints where 70% falls (the twist goes there) and the stakes and jokes questions:
   answer them honestly, rewrite if the answer is weak.
2. **Voice:** `python3 scripts/voice.py stories/<name>` (ElevenLabs, narrator "Lowy"; about one credit
   per letter, ~1,200 for a Short, prints what is left). It saves the raw take as
   `voice/narration_raw.wav` and runs `scripts/voice_fx.py`, which makes the hits' voice: long pauses cut
   to 0.09 s, pitch a little up, pace 260 words a minute. Retuning is free:
   `WPM=250 PITCH=1.08 python3 scripts/voice_fx.py stories/<name>` (then run words.py again).
   `VOICE_STYLE=calm` keeps the plain narrator. A recording by the user goes to `voice/narration_raw.wav`,
   then run voice_fx.py.
3. **Word times:** `python3 scripts/words.py stories/<name>`, then `python3 scripts/align.py stories/<name>`
   (ElevenLabs forced alignment against story.txt, billed like Speech to Text per second of audio, tiny). Whisper's
   own times are guesses (redlight: 0.15 s off at the median, up to 0.44 s, captions visibly out of sync);
   align.py brings it to ~0.02 s and overwrites `voice/words.json` and `voice/words.txt`
   (numbered words with start times, sentence ends marked). Shots are timed from this list. Run
   `check_story.py` again: it now checks the pace, the first word at second zero and dead pauses.
4. **Cast:** write `short.py` with `CAST` first (guide below), `SHOTS = [0]`, `def shot(t): pass`, then
   `scripts/make.sh stories/<name> cast` (25 s) -> `check/cast_lineup.jpg` and `check/cast_sheet.jpg`.
   Look at both. Everyone must be told apart at a glance: different hair shape, hair colour and top.
   Send the user the lineup with SendUserFile before you continue (they judge the look first).
5. **Shots:** write `SHOTS` (cut times) and `shot(t)`. **A cut every 1 to 1.6 s** (the hits; at 260 wpm
   that is every 4 to 7 words), never over 2 s, cut on a word start: `w(i)` from `words.txt`. A 55 s Short
   has about 40 shots. Half of them are face close-ups (`close_up`), the rest change place or angle; the
   camera always moves (`push`). Every Blender step prints `shot median, longest` and lists shots over
   2 s: split those. Then
   `scripts/make.sh stories/<name> stills` (about 2.5 s per shot) -> `check/shots_sheet.jpg`, two stills
   per shot (15% and 80% into it). **Look at every still** against the checklist below. Fix, then
   re-render only those shots: `scripts/make.sh stories/<name> stills 3,7,12`. Two or three rounds are
   normal. `scripts/make.sh stories/<name> frame 12.4` renders one full-size frame for a close look.
6. **Render:** `scripts/make.sh stories/<name> anim` in the background (`run_in_background`). About 2.3 to 2.8 s
   per frame at 16 samples on the M5: a 55 s Short is 3,300 frames, about 2 h 10 min to 2 h 30 min. Tell the user
   the ETA. If it stops, run it again: it skips frames already on disk. Never run two renders at once.
   To test motion first, render a range: `anim 600 840` (frames, 60 per second).
7. **Sound** (can be done while the render runs, it takes 15 s): add `MUSIC` and `SOUNDS` to `short.py`
   (section "Sound" below), then `scripts/make.sh stories/<name> sounds` -> `voice/mix.wav`.
8. **Final:** `scripts/make.sh stories/<name> final` -> `<name>.mp4` (picture + sound mix + captions,
   -14 LUFS) and `<name>_send.mp4` (smaller copy for the phone, Remote Control takes files under 30 MB),
   plus `check/final_sheet.jpg`. Look at the sheet (colour, captions, faces). Check walking on a strip:
   `ffmpeg -ss <t> -i <name>.mp4 -t 0.8 -vf "fps=10,scale=216:384,tile=8x1" -frames:v 1 strip.jpg`.
9. **Send** `<name>_send.mp4` with SendUserFile and say: length, shots, how long it took, what you fixed
   after looking at your frames, and what is still weaker than the hits. Nothing is published anywhere
   without the user's yes.

## The story shape

From mr miro's study of 58 In This Town Shorts on 13 channels (hits against flops of the same channel)
and our own measurements of the hits, 28.11.2026 (`references/HITS-2026-11-28.md`).

1. **Line 1 is the rule, spoken at second zero, over a shot that moves and shows the rule itself** (a fast
   push or whip onto the giant, the counter, the strange thing; the hits' first 2 s carry twice the motion of
   our early Shorts, which opened on a calm face and lost 44% to the swipe). The hero's face comes in shot 2.
   Said like it is normal, with one concrete detail that makes it absurd ("the bell hasn't rung since 1987").
2. **A rule you can see**, about something everyone has (a voice, a shadow, height, a mood, a lie). If it
   cannot be drawn, people watching without sound will not get it.
3. **First person** ("I", "my dad", "my best friend Finn"), short sentences (under 10 words on average),
   **a laugh or a surprise every 3 to 4 lines**: show the rule hitting other people with a punch word
   ("Finn doesn't have a dog. Shrunk."). Two or three quick examples before it turns personal.
4. **Someone at stake:** the hero risks something for someone else, or someone sacrifices for the hero.
   The best channel had this in most of its biggest hits and in none of its weakest.
5. **It gets worse, then the twist at about 70%:** the rule flips, or it shows what it really cost
   (the dad who "lied" so his son could eat). `check_story.py` prints where 70% falls.
6. **The ending calls back the first line** (44 of 58 hits) and lands on a small visual beat.
7. **Length comes from story, never from slow talk:** 420 to 600 words, 100 to 160 s (29.11.2026 teardown of
   105 hits vs flops of the same channels: hits median 133 s and 556 words; 4+ escalations).
8. **What leaned to hits** (same teardown): a game or a town-wide threat with real danger (life-or-death 53%
   of hits vs 42% of flops, mild stakes 13% vs 23%), fear or injustice over tearjerkers, a twist (84% vs 70%),
   an ending that is a punchline or loops into line 1. The biggest breakouts on small channels were deadly
   playground games (tag, hide and seek with a giant, a bowling robot).

Do not reuse rules the tutorials and the big channels already used: every lie makes you shrink, secrets
turn into mice, you are not allowed to speak, and our own smiling one (`check_story.py` flags them).

Write for what the engine shows: up to 6 characters, one street (sidewalk, road, lawns, three houses).
Walking, standing, hopping, arm and head poses, face changes, a thrown object. No lip sync: the narrator
tells it, quoted lines are said by the narrator too. No vehicles, water, fire, crowds or indoor scenes.
Family-safe. Every shot needs one visible change: a move, a face change, an arm going up, a hat flying.

## Characters

`CAST = {'name': dict(...)}` in `short.py`; `SCALE = {'kid': 0.78}` for children. The fabric helpers come
from `lib/chars.py`:

- `fab_tile(name, recolor=None, studs=2.2)`: photo fabric. `plaid_red`, `plaid_green`, `plaid_blue`,
  `check_red`, `check_green`, `check_blue`, `denim`. `recolor` multiplies (0.95, 0.72, 0.52 = warmer).
- `fab_flat(rgb, grain, seed)`: plain cloth with grain (0.015 smooth cotton to 0.06 wool).
- `fab_knit(c1, c2, c3)`: Fair Isle sweater with bands, zigzags and dots.

| Key | Values |
|---|---|
| `top` | `shirt` (collar, buttons, pocket), `police` (badge, pockets, belt), `tee`, `tank` (+ `trim` colour, `logo`, `under` tee colour), `suit` (+ `tie`), `sweater` (+ `rib` colour) |
| `top_fab`, `pants_fab` | a fabric from above |
| `sleeve` | `short`, `long`, `none` |
| `pants` | `jeans` (pockets, seams), `track` (+ `stripe` colour), `slacks` |
| `shoes` | `white`, `brown`, `black` |
| `hair` | `swoop` (teen quiff), `messy` (spiky kid), `long` (bangs, to the shoulders), `curly`, `horseshoe` (bald top, sides) or leave out for bald |
| `hair_rgb` | linear colour: ginger (0.95, 0.28, 0.03), auburn (0.75, 0.25, 0.04), brown (0.3, 0.14, 0.05), black (0.06, 0.045, 0.035) |
| `hat` | `police`, `cap` (baseball cap) or `beanie`, colour in `hat_rgb`; it is `C['x'].cap` and can be thrown with `toss` |
| `glasses` | `True` for round glasses, colour in `glasses_rgb` |
| `face` | starting face (toon faces since 29.11.2026: white eyes with pupils, acting brows, open mouths): `smile`, `smug`, `happy`, `grin`, `shock`, `squint`, `angry`, `sad`, `flat`, `scream`, `cry`, `nervous`, `laugh`, `evil`, `wink`, `determined`, `starry` |
| `skin` | `roblox` (the classic orange-yellow, default), `light`, `pale`, `tan`, `brown` |
| `seed` | different per character (hair and wrinkles differ); `wrinkle_k` 5.5 default, 6 for a crumpled tee |

What makes them read like the hits:
- **One strong idea per person:** a red plaid dad, a white-tee ginger kid, a navy-tank teen, a knit-sweater
  mom, a black-suit boss, a blue-shirt cop. Never two similar tops or two similar hair shapes in one cast.
- **Real fabric on adults** (plaid, denim, knit), plain bright cloth on kids.
- **A hat needs `horseshoe` hair** (or none): fuller styles poke through the cap.
- **Faces carry the story.** `flat` is the default for a "rule" town, `angry` for an enforcer, `happy`/`grin`
  for the rule-breaker, `squint` for holding something in, `smug` for a tiny final smile.
- The examples in `examples/smile/short.py` CAST are tested; start from them and change one thing each.

## Staging (`short.py`)

`lib/kit.py` builds the town and the cast, then calls your `shot(t)` for every frame (t in seconds).
Everything a shot does is computed from `t`, so each shot starts from scratch: **first line of every shot
is `hide_all_but([...])`** and every listed character gets `place` + `stand` or `walk`.

- `w(i)`, `w_end(i)`: start and end of word i. `END_T`: end of the Short (voice end + 1.1 s; override it).
- `place(c, x, y, yaw)`; `stand(c, t, face, arms=((fwd, out), (fwd, out)), head=(pitch, yaw), lean)`:
  arms in radians, left arm first; `fwd` 1.5 = straight forward, `out` 1.0 = raised to the side.
  `head`: pitch > 0 looks down, < 0 looks up (fixed 29.11.2026: before that the sign was the other way round,
  so older stories that "looked up" with a negative pitch now look down); yaw > 0 turns to their left.
- `walk(c, t, x0, y0, x1, y1, t0, t1, face)`: 4 to 8 studs per second is a walk.
- `bounce(c, t)` after `stand` for hops and laughing; `c.set_face(kind)` any time.
- `act(c, t, pose, face, k=ramp(t, t0), wiggle=0)`: named poses from `POSES` (`cheer`, `panic`, `scared`, `shrug`, `point`, `wave`, `akimbo`, `think`, `facepalm`, `reach`, `stop`, `flex`, `sneak`). Block arms have no elbows, so a pose only reads if the arm is clear of the body: up, out or forward. Change the face on almost every beat; the hits act with the face, a flat face reads as a dull character.
- `scripts/make.sh` has no faces mode yet: `blender -b --factory-startup -P lib/kit.py -- stories/<name> faces <who>` renders every face on one character (`check/face_*.jpg`) and each character in its `FUN = {'name': (pose, face)}` pose (`check/fun_*.jpg`).
- `aim(pos, target, lens, fstop)`, `push(t, t0, t1, a, b)` (camera eased from a to b over the shot, use it
  in every shot so the camera never freezes), `head_pos(c)`, `close_up(c, t, t0, t1)` (chest-up from in
  front of anyone, pushing in).
- `toss(obj, t, t0, p0, v)`: a thrown object with gravity that lands and stays (the cop's hat).
- `size(c, s)`: someone grows or shrinks this frame (1 = their CAST size). `glow(c, k)`: someone glows
  (k 0..1.5: a warm light on them and the ground plus a soft halo). Both reset on every frame, so a shot
  sets them again; lying down: after `place`, `c.root.rotation_euler = (math.pi / 2, 0, 0)` (face up).
- Props: build them at the top of `short.py` with `box`, `ellipsoid`, `empty` and `flat` (colour), park them
  at y = -400 and move them in each shot (examples: the skateboard in `stories/grow`, the dog in `stories/glow`).
- **Nobody goes through anybody (automatic, since 29.11.2026).** After `shot(t)` a pass checks everyone in
  the frame: people standing closer than their bodies allow are pushed apart along the line between them,
  and an arm that goes into someone is eased towards hanging just far enough to clear (smooth frame to
  frame). `stills` prints `UNCLIP` lines for what it had to change: a big push means the staging is too
  tight, move them apart yourself (two grown-ups side by side need 4.2 studs between centres, kids 3.3).
  A hug, holding hands or a hand on a shoulder: call `touch('kid', 'ivy')` in that shot. `UNCLIP = False`
  turns it off.
- `sm`, `ramp(t, t0)`, `pulse(t, t0, t1)`, `ease_out`, `lerp`: smooth 0..1 for poses (no snapping).
- Yaw: `SOUTH` (0) faces the road and the usual camera, `WEST`, `EAST`, `NORTH`; `yaw_to(dx, dy)`.

**The world** (studs; a grown-up stands about 6 tall, their head centre is at z ≈ 4.8, a kid's ≈ 3.8):
the sidewalk runs along x, from y = -4.4 to 4.4; the curb is at y = 4.6, the road beyond it (y 5 to 65).
Lawns are y < -4.4, a stone path runs from the sidewalk to the green house's door at x = 0 (door at
y = -31). Houses: green siding at x = 0, red brick at x = -46, beige siding at x = 46. Trees behind and
between them. Stand people on the sidewalk (y -1 to 2) or the lawn by the path (Dad at (3, -9.5)).
The camera usually stands on the road side (+y) looking towards the houses (-y).

**A different town for every Short** (the same street every time looks like one long video):
`<story>/town.json`, all keys optional: `"houses"`: three walls for x = 0, -46, 46, each `[r, g, b]` siding or
`"brick"`; `"door"`: `[r, g, b]`; `"light"`: `"day"`, `"golden"` (low warm sun, good for glow and sad endings)
or `"overcast"`; `"ground"`: `"grass"`, `"autumn"` or `"snow"` (snow on the roofs too); `"fence"`: `true` for a
white picket fence at y = -6.2 (open at the path, 2.6 tall: kids behind it lose their legs). Examples in
`stories/grow`, `glow`, `feet`, `rock`. Also change the cast's colours and hair, so two Shorts in a row never
look the same.

Camera recipes (from the example): wide street `aim(push(t, t0, t1, (4.5, 20, 7.5), (2, 14.5, 5.2)),
(0, 0, 3.6), lens=21, fstop=3.5)`; medium of a walker: target his head, camera 6-7 back and 2.6 below;
close-up: camera 5-7 in front, target the head, lens 30-36, fstop 1.3-1.6; low hero angle on an enforcer:
camera at z ≈ 2, target his head. Change the angle and the distance at every cut.

## Maple Hollow: the recurring family, more places, the rule on screen (02.12.2026)

From the teardown of 318 viral Shorts (`references/BRANDBOOK.md`, in Russian: read its
section 1 targets and section 13 checklist before writing a new Short). The hits use about 6 places per Short,
show the rule as on-screen UI in 70% of them, keep one recurring hero, and are bright (frame brightness 0.43).

- **Cast:** copy `stories/family/short.py` CAST (Max the narrator in the yellow/blue striped sweater, Bea in pink
  with cat ears, Dad, Mom, Gus, Kim) and add only the creature/giant of the episode. Same faces in every Short.
  New spec keys: `fab_stripes(c1, c2, per_stud)`, `cat_ears=(r,g,b)`, `hair='pigtails' | 'bob'`.
- **Places:** `town.json` `"sets": "all"` (or a list) builds them far from the street; stage with
  `SET['kitchen'] + Vector((x, y, 0))` and add `SOLIDS = SET_SOLIDS` so `collide` sees the furniture.
  kitchen, living (TV screen material `SET_TV`), kids (two beds), school (front, sign, flag), hallway (lockers),
  classroom (`SET_BOARD.data.body = 'RULE #3'` writes on the chalkboard), downtown (clock tower, shops),
  outskirts (field, water tower, barn). Interiors: back wall at y = -D/2, a door gap in the front wall; the
  camera goes inside the room. Example of every place: `stories/sets/short.py` (`make.sh stories/sets stills`).
- **The rule on screen:** `t = head_tag(C['max'], 'LIVES: 3', (1, 0.9, 0.2))` once (first frame), a label over
  the head that always faces the camera; `head_tag_set(t, 'LIVES: 2')` changes it per frame.
  `sign(name, 'NO RUNNING', (x, y, z), w, h)` puts the rule in the world. Use one rule device in most shots.
- **Light and colour:** `"light": "day"` is the default look (golden made goose twice as dark as the hits; use it
  only for one ending scene). `final` grades saturation x1.2 (`GRADE_SAT`). Check stills: brightness 0.40–0.50.

- **Motion (measured on the top 30, `references/ANIMATION.md`):** `walk()` now steps at
  ~3.3 a second with the cadence tied to the speed you give (no sliding: adults 4-7 studs/s), arms +-20 deg, bob
  lowest at contact, a small sway. `run(c, t, x0, y0, x1, y1, t0, t1, face)` is a run with held arm ends;
  `panic=True` is the sprint (camera at knee height dollying back). `stand()` is never frozen (breathing, head
  drift, arm sway; `life=0` for a statue). `gesture(c, t, t0, 'point', 'angry', back=t2)` moves into a pose over
  0.45 s at even speed, no overshoot. One action or one face change per shot, the camera always moving.

## Sound

The hits never go quiet: a music bed runs under the whole voice (their quietest moments are only 9 to 13 dB
under it), with sound effects on the jokes. The skill does the same from its own library, made once with
ElevenLabs (commercial use allowed on Starter and up, nobody else's recording, so no Content ID claims):

- **Music bed:** `MUSIC = 'playful'` (default, pizzicato and glockenspiel) or `'tense'` (sneaky, ticking,
  for a strict rule or a chase) or `None`. It loops, fades in and out, sits about 6 LU under the voice and
  ducks while someone speaks. `MUSIC_GAIN = -3` makes it quieter.
- **Footsteps** come by themselves for every `walk()` of a character who is in the shot, quieter when far
  from the camera. `STEPS = False` turns them off.
- **A whoosh on every cut and a pop when a face changes mid-shot** come by themselves too (the hits do
  this; it makes a Short feel twice as expensive). They step aside where a story cue sits within 0.25 s.
  `CUT_WHOOSH = -13` and `FACE_POP = -11` are their gains in dB; `None` turns one off.
- **Effects:** `SOUNDS = [(time, 'name', gain_db), ...]` in `short.py`; time is seconds or `w(i)`, gain
  0 is normal, -6 is quieter. One effect per story beat (the jokes, the twist, the ending); 10 to 16 in a
  55 s Short, on top of the automatic whooshes and pops.

| Name | Use it for |
|---|---|
| `whistle` | the enforcer stops someone |
| `sting` | the moment it goes wrong ("Is that a smile?") |
| `riser` | 1.5 s build-up that ends right before the turn |
| `gasp` | shock, the rule is broken in front of people |
| `record_scratch` | everything stops, a freeze joke ("He held it for three seconds.") |
| `kid_laugh`, `man_laugh`, `crowd_laugh` | laughs; start them on the word "laughed" |
| `cheer` | happy ending, everyone joins |
| `whoosh`, `whoosh_hat` | a fast move, something flying |
| `thud` | a fall, an object lands |
| `pop`, `boing`, `ding` | a face changes or someone appears, a jump, a realisation or the final small beat |

`python3 scripts/sfx.py list` shows the library. A sound the story needs and the library lacks:
`python3 scripts/sfx.py add <name> <seconds> "<prompt>" "<when to use>"` (about 40 credits per second;
tell the user the cost). Never take sounds or music from other videos, TikTok sounds or unknown sites.

## Checklist for every still

Found by rendering real Shorts.
- **Is the face visible?** Faces exist on the front only: keep the camera within ~50° of where a person
  faces. Two people talking: turn both a little towards the camera.
- **Is anything in front of the face?** A raised arm, another head, a hat brim, a tree. Move the camera.
- **Does the frame fit?** It is tall and narrow: at 10 studs away you see about 5 across. Two people far
  apart do not both fit; aim between them or cut.
- **Is the face above the captions?** Captions sit at 70% down the frame. Keep faces in the top 60%.
- **Is the head cut by the top edge, or too small?** Close-ups: head fills about a quarter of the width.
- **Is the wrong person in the shot?** `hide_all_but` must list exactly who is needed.
- **Does something change?** A still pair (a/b) that looks identical is a dead shot.
- **Wide shots once.** The hits cut to a new place or angle every 1 to 1.6 s and stay close.
- **Shot 1 moves and shows the rule** (fast push onto the strange thing); the hero's face is shot 2.

## What the scripts already fix (do not redo)

- Captions never overlap: each word ends where the next starts; very short words are joined to the next
  ("a smile?").
- Caption words are the story's own spelling ("twenty", not "20") with whisper's timing.
- The final edit keeps the render's colours (the sequencer's second tone mapping is switched off).
- Loudness is set to about -14 LUFS.

## Honest limits to tell the user

Close to the hits, not identical: no lip sync, one street, a small sound library (17 effects, 2 music
beds; the hits often use trending sounds we cannot use). Rendering is slow (about 2 h 10 min for 55 s).
The fast voice is a pitch and tempo effect on an ElevenLabs narrator, not a real "Roblox voice"; if it
sounds thin, lower PITCH to 1.06 before lowering the pace. The format is crowded since late November
2026 and thousands of people use free skills with the same look: the story is what separates a Short.
Nothing here promises views.
