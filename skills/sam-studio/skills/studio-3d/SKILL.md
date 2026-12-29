---
name: studio-3d
description: Make real 3D animated video in Blender with no Blender install, on a plain cloud machine. Includes posable people, true-to-scale physics, sports pitches and tracks, space, a head cutaway, blood vessels and see-through organs, voice, captions, sound and a quality gate. Use for any 3D Short, clip, still or thumbnail, in the style of Zack D Films, and whenever another Sam channel skill asks for a render.
---

# Studio 3D

Blender runs as a Python library, so a video is code: exact, repeatable, and the same character in every shot. The look is clean 3D explaining one thing clearly. Not AI pictures: those change between shots and get hands, kit and anatomy wrong.

`T` below means this skill's `scripts` folder.

## Every video, in this order

1. **Set up** (once per chat): `bash $T/setup.sh`, then `. /tmp/studio-venv/bin/activate && export STUDIO=$T`.
2. **Make a folder** with `video.json` (fields are listed at the top of `make.py`). Look up every fact and put its link in `facts`. `python $T/make.py lint <folder>` must pass before anything else.
3. **Voice**: `python $T/make.py voice <folder>`. It prints when each line is said. If a word was heard wrongly, respell it in a `spoken` field.
4. **Write `scene.py`** from the pattern below. Shots start on spoken phrases, never on guessed seconds.
5. **Preview**: `python <folder>/scene.py --previs`. About a minute. Open `previs.jpg` and go through the checklist. Fix and repeat until nothing is wrong. This is where quality comes from, because it costs seconds here and an hour later.
6. **Stills**: `--stills 0,1.2,4.5` for the first frame, each point of contact and each close-up. Look at them large.
7. **Render** in the background: `--frames`. It continues where it stopped if interrupted. Expect 4 to 8 seconds a frame on 4 processors, so 35 to 70 minutes for 20 seconds. Tell Sam that once.
8. **Finish**: `python $T/make.py finish <folder>`. Adds captions, labels and sound, then runs the quality gate.
9. **Look at the contact sheet yourself**, then send Sam the video. Never upload it: that is `shorts-lab`, after he says yes.

## Scene pattern

```python
import os, sys; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.environ['STUDIO'])
import stage as S, anatomy as A
from human import *; from make import at, length
from mathutils import Vector
DUR = length(D); t1 = at(D, 'first words of shot two')
S.new(); S.day(); S.track(4); S.crowd_wall(24)
h = Human('vest')                                   # build once, reuse in every shot
run(h, S.race_pos(9.58), 0, t1, x=S.lane_x(1))      # feet match the speed
cam = S.camera(45)
S.shot(cam, 0, t1, lambda t: ((2, -4 - S.race_pos(9.58)(t), 1), (S.lane_x(1), -S.race_pos(9.58)(t), 1)))
S.shot(cam, t1, DUR, ((1, -3, 1.6), (0, 0, 1.5)), ((.6, -2, 1.6), (0, 0, 1.6)))
S.cli(DUR, D)
```

A complete, tested example is `examples/curl/` (free kick, wall of players, slow motion, airflow, overhead diagram). Read it before writing your first scene.

| Need | Use |
|---|---|
| Person | `Human('max' 'kit' 'vest' 'wetsuit', name=, skin=, hair=, shirt=, height=)`. Faces -Y; `yaw=180` turns them round. `max` is the channel mascot |
| Moves | `gait(phase, speed)`, `idle(t)`, `seq(t, KICK / JUMP / THROW)`, `CHEER(t)`, `FALL(t)`, `THINK(t)`, `SQUAT(0..1)`, `mix(a, b, k)`. `h.bake(fn, f0, f1)` for anything else |
| Kick or strike | `strike(h, ball, t_hit, t0, t1, contact=, slow=)`. The foot really meets the ball and the standing foot stays planted |
| Running | `run(h, dist_fn, t0, t1)` |
| Real physics | `ballistic(p, v, g=GRAVITY['moon'])`, `flight(p, v, spin)` with drag and swerve, `aim_flight(p, target, speed, spin)`, `race_pos(time_for_100m)` |
| Places | `pitch(goal_y)`, `track(lanes)`, `street()`, `moon()`, `sand()`, `floor()`, `crowd_wall(y)`, `earth(r, at)` |
| Light | `day() sunset() night() space() studio(target)` |
| Inside the body | `A.head_cutaway()`, `A.vessel()` with `.set(width, t, frame)`, `A.chest()` with `.breathe .beat .glow`, `A.nerve(points)` with `.pulse` |
| New object | `sculpt(name, function, bounds, detail, material)` using the shapes in `sdf.py`, or `ball box tube plane text football` |
| Free model | `import_glb(file, height=metres)`. Only CC0 or CC BY, with the credit in the description |
| Show in some shots only | `visible(o, [(t0, t1)], DUR)` |

If something is missing, build it from the `sdf.py` shapes and check it from three sides with `--stills`. If it proves useful, add it to the toolkit.

## Preview checklist

- **First frame:** you can tell what it is about with the sound off. The main thing is large, bright and already moving.
- **Contact:** feet on the ground, hands and feet touch what they hold or hit, nothing passes through anything, the camera never goes through a person.
- **Physics:** real sizes, real speeds, the right gravity. Say on screen when it is slow motion.
- **Bodies:** two arms, two legs, sensible joints, eyes looking at the point of interest. Organs in the right place; the viewer's left is the person's right.
- **Framing:** heads and feet not cut off by accident. Keep the key thing between 15% and 62% of the height: captions sit at 69% and YouTube's buttons cover the bottom and the lower right.
- **Every 1 to 3 seconds** something new: angle, scale, or a step in the explanation. Cut on the word, not before.
- **Nothing random.** No sparkles, glows, shakes, zoom flashes or floating shapes unless they show something real, such as a nerve signal. Sam's words: no random stuff that looks AI.
- **Words on screen** only where they add a number, a name or "slow motion". Plain dark label, one at a time.

## Known limits, so plan round them

- Faces are simple. Keep faces out of extreme close-ups, or go inside the body instead.
- No cloth, hair or liquid simulation. Show water with a surface, a level and drops, not a splash.
- Never make a real person's likeness. Use a runner in plain kit and say the name in the voice.
- Animals: use a licensed model that already has its own walk or run. Do not sculpt fur.
- If the quality gate passes, that only means the file is sound. It can't see a wrong fact or an ugly pose. You have to look.
