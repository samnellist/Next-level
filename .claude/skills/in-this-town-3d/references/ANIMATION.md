# How the top-30 "In This Town" hits move (measured 02.12.2026)

Study only. Source: the 30 most-viewed videos in `strips/top30.txt` (11.2M–30.4M views), their strips, cards and
source files. Every number below comes from frames I counted or from a script run on the source video. Where a
number is an estimate, it says so. Frame counts are given at the rate I counted them at (`@30` or `@60`); the spec at
the end converts everything to 60 fps.

Extra evidence written for this file (all in `strips/extra/`):
- `<id>_stack.jpg`: the three motion strips of each video stacked; `strip_times.json`: where each strip sits in the
  source (found by matching frames; start times are quoted as `id@t`).
- `<id>_t<T>_<fps>fps.jpg`: dense frame tiles of single shots (read left to right, top row first, frame 0 = top-left).
- `cam_measure.json` (per-frame camera translation), `flashes.json` (white flashes), `special_motion.jpg`,
  `giants.jpg`, `J42_walk_crop.jpg`, `TV64_walk44.jpg`.

## 0. Two styles, and they move very differently

| | "Photoreal Blender/Unreal" look | "Roblox Studio" look |
|---|---|---|
| Videos in the top 30 | 8, all Volze: k8Z1xyv-xKE, Z30w7q0siMw, 9XVbwfdwryI, GS1P52baszE, O1xrUNdm7eE, btKAjr1PKP4, RxA2cRQ-Jv0, TV64j38Hjxg (incl. the #1 and #2 videos) | 22: Baseplate, studby, GreenBroRants, Noobified, playit, Zuppo, Drip Dyl, BloxyRiddles, Revan |
| Upload frame rate | 60 fps, 720x960, true 60 (no duplicated frames: 0.0–0.2% dup frames in 20 s samples) | 30 fps, 608x1080 (Drip Dyl Hshxau0e7do is 60 fps) |
| Median shot (detected) | 4.1 s (p25–p75 2.1–6.7 s, 229 shots) | 1.17 s (0.87–1.53 s, 2493 shots) |
| Picture motion inside a shot (mean frame diff, metrics) | 9.7–20.8 | 3.3–11.2 (median ~4.5) |
| Camera completely static in a shot (zoom <2% and pan <1.5 px/s) | 25% of shots | 12% of shots |
| Zoom rate, median / p75 / p90 | 0.6 / 2.3 / 6.0 % per s | 5.0 / 9.4 / 13.3 % per s (13% is the meter's ceiling) |
| How the "life" is made | long continuous camera moves joined by whip pans inside one take; faces blend; small body motion | a cut every ~1.2 s, a linear push or pull in every shot; characters often fully frozen in a held pose |

For comparison, our own three Shorts (`STATS.md`) had in-shot motion 2.75–4.11 against a hit median of 5.79.

Only about 32 of the 90 "most-motion" strips actually show limbs moving (walks, runs, falls, a turn, a mouth). The other
~58 are camera moves, whips, crowds standing still or VFX. Character animation is not where these videos spend their
motion budget; the camera is.

## 1. Walk

| Measure | Roblox Studio look | Photoreal look (Volze) |
|---|---|---|
| Steps per second | **3.0** (J42dEN6jUaA@28.15, bakery side view: leg-spread maxima at frames 0, 11, 21 and minima at 6, 16, 25 @30; script autocorrelation peak at lag 10 and 20) | **~4.5, low confidence** (GS1P52baszE@94.6, dad walking at camera: shirt bob minima at frames 2 and 15 @60 = 13 frames per step) |
| Full cycle | 20 frames @30 = 0.67 s | ~26 frames @60 = 0.43 s (estimate) |
| Stride (feet apart at contact) | ~0.4 body heights (leg-spread std 83 px ≈ 166 px foot-to-foot on a ~400 px tall girl) | short, under ~0.3 BH (front views only; TV64j38Hjxg@21.85, @43.4: feet barely separate) |
| Arm swing | big: near arm reaches ~70–80° forward of vertical, ~45° back (J42@28.15 frames 6–8 forward, 14–17 back) | small: ±15–20° forearm sway (GS1P@94.6); TV64@21.85 arms hang almost still (<10°) |
| Bounce / head bob | none visible: head line level in every frame of J42_walk_crop.jpg | yes, shirt centroid moves ~3% of body height per step (GS1P@94.6, 316–340 px) plus side sway |
| Torso lean | 0° (upright) | 0–3° |
| Feet | camera tracks the walker, so planting cannot be judged on the flat look; walk is the Roblox default (straight stiff legs, hinge at hip only) | stiff legs, block feet; walkers usually move toward a camera that dollies back faster than they walk (TV64@43.4: walker shrinks in frame over 0.8 s) |

Walk shots almost never stand alone: in TV64@43.4 the camera whips off the walker after ~0.9 s (frames 28–31 @30).

## 2. Run and sprint

| Run type | Cadence | Limbs | Evidence |
|---|---|---|---|
| Default Roblox run | cycle **19 frames @30 = 0.63 s → 3.2 steps/s** (almost the same cadence as the walk: the run is the walk with bigger angles) | arm arc ~150°: from horizontal forward to raised behind the shoulder; **holds 3–4 frames @30 at each extreme** (linear key-to-key, then hold) | oLZGPU1I0IU@133.2 (arm up-back at frames 0 and 18–21, forward and held at 9–11 and 26–29) |
| Panic run (fists pumping) | cycle **~18 frames @60 = 0.3 s → ~6.5 steps/s**, about 2x the default (medium confidence) | elbows bent ~90°, fists alternate in front of chest, scream mouth + wide eyes decal | Hshxau0e7do@55.1 (60 fps tile), camera at knee height dollying back |
| Hunched scramble | not countable | torso pitched ~30–45° forward, head low | pZwbchHeD6s@22.6 |
| Airplane run (kid) | ~6–7 frames @30 per step (estimate) | arms straight out to the sides at shoulder height, knees kicking up | NEa2iWnyLVU@43.9 |
| Crowd panic run | uniform | many characters running at camera with arms swinging, all in the same default run | enTFOIw7MUo@45.43 |

How panic differs: double cadence, arms bent and pumping instead of straight swings, open-mouth face, camera low and
moving backwards, and the shot usually cuts within ~1 s.

## 3. Idle and standing

- **Roblox Studio look: characters are perfectly still.** Crying kid J42dEN6jUaA@112.6: no body or face movement
  across 23 frames @30; the only change is a punch-in cut at frame 6 and a face-decal swap at frame 22. Hug
  pZwbchHeD6s@93.4: a held pose for 36 frames @30, nothing moves but the camera. Laugh pZwbchHeD6s@28.6 and crying-in-bed
  pZwbchHeD6s@31.7: static bodies for 1.2 s. The camera push (5–9% per s) carries the shot.
- **Photoreal look: never fully still, but tiny.** Head yaw over ~1 s (GS1P52baszE@93.0, boy's head turns while the
  crowd holds), a slow arm lift (Z30w7q0siMw@14.0), mouth and brows drifting in a close-up (O1xrUNdm7eE@42.0, row 2).
  The camera also drifts and reverses: O1xr@42.1 moved −0.12% → 0 → +0.09% of frame width per frame over 30 frames @60
  (a slow sway, no jitter).
- Breathing: not visible in any sampled frame of either style. Weight shift: not seen. **Blinking: 0 blinks** in all
  face close-ups I sampled (O1xr@42.0, btKA@80.5, J42@112.6, TV64 cards). The only eyelid motion was a creature eye
  opening (Z30w7q0siMw@23.8).

## 4. Gestures and acting

| Action | Timing | Evidence |
|---|---|---|
| Hand to face (sneeze) | arm lifts over 6–9 frames @15 = 0.4–0.6 s, no visible anticipation | Z30w7q0siMw@14.0 |
| Body turn ~90–120° | ~11 frames @30 = 0.37 s | kPoxsGeBj8I@90.73 (alien turns from facing left to facing right) |
| Turn to look back ~30° | 12 frames @30 = 0.4 s, slow and even | O1xrUNdm7eE@34.63 |
| Character enters frame | 8 frames @30 from frame edge to mark | pZwbchHeD6s@31.7 (mom, row 2 frames 5–12) |
| Hug, laugh, crying, sitting | a **held pose** for the whole 1.2 s shot; no settle, no overlap | pZwbchHeD6s@93.4, @109.5, @28.6, @31.7; 8WYwqy3lWW0@21.8 (sitting, 12 frames identical) |
| Talking | **no lip-sync anywhere**: mouths do not move with narration in any sampled shot | all |
| Pointing | not found in the sampled shots | — |
| Push arm out (photoreal) | slow, constant arm extension over 12 frames @30 | O1xrUNdm7eE@121.7 |

Acting is carried by pose + face decal + camera, not by the motion between poses. Anticipation, overshoot and
settle were not seen in any gesture (Roblox Studio look). In the photoreal look moves are slow and even (0.4–0.6 s),
again without clear anticipation.

## 5. Faces

| | Roblox Studio look | Photoreal look |
|---|---|---|
| How an expression changes | **snap: decal swap in 1 frame** (iCoCXt4knQ0@121.9 frame 11→12 neutral → grin; J42dEN6jUaA@112.6 frame 21→22 crying → sad-cry) | **blend: mouth morphs over ~6 frames @60 = 0.1 s** (O1xrUNdm7eE@42.0 frames 8→14 neutral → frown), then keeps drifting (brows lower over frames 13–25, mouth shape keeps changing to frame 35) |
| When it changes | on a cut or a whip; one face per shot is the norm | inside a shot, on the emotional word |
| Big mouth | — | monster jaw opens in 4 frames @30 (0.13 s) then grows slowly for 8 more frames (EBFLUx-J1qE@20.3): fast open, slow settle |
| Eyes | fixed decal dots or ovals; no eye darts seen | eyes and brows painted on the face, brows move with the mouth; no darts seen; creature eyelid opens in 4 frames @30 (Z30w@23.8) |
| Faces seen | smile, grin, frown, crying with tears, scream (open mouth + wide eyes), worried brows | custom drawn eyes with brows, frown, open "no" mouth, worried |

## 6. Camera

Roblox Studio look (22 videos, 2493 shots):
- Every shot moves. Static camera in only 12% of shots. Scale change per shot: median 6.6%, p75 10.9% (push in 32% of
  shots, pull out 36%). Pan median 2.7% of frame width per s, p90 13% per s.
- Speed is constant through the shot: the average motion profile over 10 bins is 1.20, 1.01, 0.98, 1.00, 1.04, 1.05,
  1.02, 0.99, 0.93, 0.90, so moves start already moving and are cut while still moving. Drip Dyl is the exception:
  Hshxau0e7do decelerates to zero just before a cut (frame diffs 3.0 → 0.1 over 18 frames @60, then cut).
- Punch-in cuts: same angle, closer, hard cut (J42dEN6jUaA@112.6 frame 6).
- Whips: 4–5 frames @30 of heavy motion blur (iCoCXt4knQ0@121.9: whip in frames 1–4, whip out 19–23, new subject
  lands at frame 29; LJKcwuBRpeE@43.43 and @29.83).
- Handheld shake: practically none. Frame-to-frame jitter 0.06–0.25 px at 108 px width for most channels; only Revan
  (xddz7TmqTnw 0.85), BloxyRiddles (8WYwqy3lWW0 0.59) and Noobified (iCoC 0.52) have some.
- Height: mostly chest to eye height; Drip Dyl and Noobified use a low, very wide, almost fisheye lens (Hshxau0e7do
  playground, LJKcwuBRpeE classroom, h6m19JdCnuo plaza).
- Depth of field: none; everything is sharp (J42, pZwb, EBFL, 3Atm).

Photoreal look (Volze, 8 videos):
- Long continuous takes (median 4.1 s) that travel: in-shot motion 2.5–4x the Roblox Studio look.
- **Whip pans inside a take** instead of cuts: O1xrUNdm7eE@42.6 accelerates linearly from 0.93% to 2.5% of frame width
  per frame over 9 frames @60 (peak ~150% of frame width per s); TV64j38Hjxg@44.3 whip of 5 frames @30;
  GS1P52baszE@95.0 whip/orbit of ~10 frames @30 onto a sign; k8Z1xyv-xKE@0.0 opens on the giant's face, whips down to
  the climbers and back up inside 3 s.
- Crane reveals: TV64j38Hjxg@21.6 rises from walker eye level to nearly top-down (~70° of tilt) in ~0.8 s;
  Z30w7q0siMw@23.8 cranes down while the creature eye opens; Z30w@100.0 travels along the giant's arm for ~2.5 s.
- Slow drift between moves: 0.6–6% of frame width per s, with direction reversals (O1xr@42.1).
- Height: low. Many shots at hip or knee height looking up 10–25° (Z30w@14.0, TV64j38Hjxg@43.4, GS1P@94.6).
- Lens: wide for walks and crowds (strong perspective convergence, TV64@21.6, k8Z1 wall); tighter for faces.
  Focal lengths are my estimate from perspective, not measured.
- Depth of field: strong background blur in close-ups (TV64 card shots 3, 13, 16, 17; O1xr@42.0; GS1P@93.0).
- Dissolves: a fog/white dissolve of ~2 frames @30 (btKAjr1PKP4@23.37).

## 7. What moves in one 1–2 s shot

Counted over the stacks and cards:
- Roblox Studio look: **camera always moves** (88% of shots). Character: usually **one** action or none (walk, run,
  turn, fall), or a held pose. Props/VFX: in about a third of shots (money "+$1" floating up in bTT9CgpNfRk@55.6,
  counter rolling in bTT9@83.53, sparkles oLZGPU1I0IU@61.43, fire MY6OrG6ewVY@46.2, rain 3AtmVboi2D4@55.9).
- Photoreal look: camera always travels; the character does one small thing (turn, arm, face blend); something in the
  environment moves (sparks RxA2cRQ-Jv0@20.53, clouds, crowds, steam RxA2@46.83).
- Never-static rule as practised: nothing is frozen **and** uncut for more than ~1.2 s. If the body is frozen, the
  camera pushes at ≥5% per s; if the camera is slow (photoreal), something in the frame moves.

## 8. Special motion

- **Falls:** hHX5QBz-8Ko@0.3: the camera is locked to the falling body from above, the body tumbles and flails, then a
  top-down shot with the default Roblox fall pose (arms up) shrinking toward the ground; ~1 s per phase.
  SuMUaaGDYGI@38.2: fall through leaves, the body rotates ~90° every 2–3 frames @20 and leaf bursts bloom white for 3–4
  frames @20.
- **Jumps and landings:** 3AtmVboi2D4@8.4 and @9.7: airborne 4–6 frames @30, then lands straight into a still idle pose
  with **no squash, no knee bend, no settle**. Trampoline bTT9CgpNfRk@53.1: camera rides up and down with the jumper.
- **Flying:** MY6OrG6ewVY@6.2: a small figure rises slowly past skyscrapers, low dutch camera tilting up, ~1 s.
- **Giants:** moved slowly or not at all. Their size comes from the camera: a crane along the body (Z30w@100.0, 2.5 s),
  only a shadow sliding over the ground (TV64j38Hjxg@94.0, ~1.5 s), a camera truck past a row of gorillas standing at
  every door (EILDkW0pxUU@103.2), a giant face held while the camera whips (k8Z1@0.0). Limbs of giants that do move:
  a claw sweeping down through a crowd in ~8 frames @30 with motion blur (h6m19JdCnuo@74.53).
- **Crowds:** standing in rows and nearly frozen (GS1P@93.0, 9XVbwfdwryI@27.9, h6m1@73.4), or all doing the same
  default walk/run (TV64 card shot 24, enTF@45.43). No crowd variation in timing was visible.
- **Transformations / VFX:** wall bursting into planks (hHX5QBz-8Ko@103.5, ~4 frames @30 from intact to flying
  planks); grinding sparks (RxA2@20.53); fire (MY6O@46.2).
- **White flashes are rare.** 21 of 30 videos have none. Where present they are short: btKAjr1PKP4@14.6 3 frames,
  iCoCXt4knQ0@30.63 4 frames, @68.8 5 frames, @103.53 5 frames, xddz7TmqTnw@7.57 2 frames (all @30, peak on the first
  or second frame). Most "flashes" in the list are white scenes (sky, snow), not transitions.
- **Slow motion:** not seen in any sampled shot.

## 9. Photoreal vs Roblox Studio, in motion

1. Frame rate: photoreal is uploaded at true 60 fps; the Studio look at 30.
2. Joining shots: photoreal joins moments with in-take whips and cranes (long takes, 4 s); Studio cuts every 1.2 s.
3. Camera speed: photoreal drifts slowly (0.6% zoom per s) then whips hard (~150% width per s); Studio pushes at a
   steady 5–9% per s and rarely whips.
4. Faces: photoreal blends (~0.1 s) and keeps moving; Studio snaps (1 frame) and holds.
5. Bodies: photoreal has small, slow body motion and short quick steps; Studio has default Roblox walk/run with large
   swings and frozen poses between actions.
6. Optics: photoreal has DOF, motion blur, low wide lens and soft light; Studio is all sharp, no blur except whips.

## Animation spec for our characters

Our pipeline is Blender at 60 fps with photo-cloth Roblox-style characters (photoreal look) cut at 1–1.6 s
(`in-this-town-3d` skill). So: Volze-style motion quality inside each shot, Studio-style cut rhythm. All timings in
frames @60. BH = body height. Items marked "(rec)" are my recommendations where the hits gave no measurable value.

**Walk (normal)**
- Cycle 36 frames (contacts at 0 and 18) = 3.3 steps/s. Allowed range 30–40 frames (hits: 40 @60 Studio, ~26 @60 Volze).
- Stride: feet 0.35–0.40 BH apart at contact.
- Legs: stiff, rotate at the hip only, ±25° from vertical.
- Arms: ±20° calm walk (Volze); ±45° only when copying the default Roblox walk look.
- Bob: 2% BH, twice per cycle, lowest at contact; side sway 1% BH once per cycle; torso lean 0–3°; no separate head bob.
- Feet planted, no sliding (the photoreal look shows slides; the Studio hits hide it by tracking the walker).

**Run**
- Normal run: cycle 38 frames (3.2 steps/s), arms ±75° (150° arc), hold 6–8 frames at each arm extreme, legs ±40°,
  lean 5°.
- Panic run: cycle 18 frames (6.5 steps/s), elbows bent 90°, fists pump ±30° in front of chest, lean 10–15°, scream
  face, camera at knee height dollying back as fast as the runner.

**Idle**
- Never fully frozen in a photoreal shot (rec, based on Volze): head yaw drift ±4° over 60–120 frames, chest
  breathing scale 1% over 240 frames (rec), arm sway ±2° (rec). No blinks needed (hits have none); if added, 6 frames.
- A held hug/cry/laugh pose is fine for a whole 1.2 s shot if the camera pushes at ≥5% per s.

**Gestures**
- Hand to face, wave, arm out: 24–36 frames from start to end pose, even speed; hold until the cut.
- Body turn 90°: 22 frames. Head turn to look back 30°: 24 frames.
- Entering frame: 16 frames from edge to mark.
- Optional polish (rec, hits don't use it): 4-frame anticipation and 6-frame settle. Do not add overshoot on Roblox
  blocks, the hits have none.
- Jump landing: straight into the idle pose, no squash (as in 3Atm).

**Faces**
- Expression change on the emotional word: blend mouth/brows over 6 frames, then let brows keep drifting for 12–20
  frames (O1xr). Hard snap (1 frame) only on a cut or whip.
- Big mouth (scream, monster): open in 8 frames, keep growing 10% over the next 16 frames.
- Eyelid/eye open (creature): 8 frames.
- No lip-sync to narration.

**Camera**
- Every shot moves. Push or pull at 5% scale per s (range 3–9%, up to 13% on beats); pans 3% of frame width per s
  (range 1–13%).
- Constant speed through the cut; it is fine to cut while the camera is still moving.
- Whip transition: ramp from 0 to ~2.5% of frame width per frame over 9 frames, peak ~150% per s, total 10–20 frames,
  with motion blur (180° shutter).
- Crane reveal: eye level to near top-down (~70° tilt) in 48 frames.
- Character shots: camera at hip or knee height (0.3–0.5 BH), tilted up 10–20°; wide lens for walks and crowds,
  tighter lens with shallow DOF for faces (focus on eyes; background visibly soft). Focal lengths: estimate 18–24 mm
  wide, 50 mm close-up (rec).
- Handheld: no random shake. A slow sway of ≤0.1% of frame width per frame that reverses every ~30 frames is enough.
- White flash: at most 1–2 per video, 6–10 frames, peak on frame 2.

**Per 1–2 s shot (checklist)**
- Camera moves the whole shot.
- One character action or one face change, not more.
- Something in the background moves (crowd, particles, clouds, steam) when the hero is still.
- Nothing is frozen and uncut for more than 72 frames (1.2 s).
