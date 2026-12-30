---
name: wwhi-shorts
description: Make a "What Would Happen If" YouTube Short (or a "The How To Guide" Short) for Sam with the 2D cartoon engine, Max the mascot, the Kokoro am_adam voice and synced captions. Use for any new, remade or changed video for these channels. For "Head To Head" versus videos use the head-to-head skill.
---

# What Would Happen If / The How To Guide: making a Short

Channel briefs: `CLAUDE.md` (What If, general rules) and `HTG.md` (How To Guide). Sam checks every video before
anything is uploaded. Short replies; titles, descriptions and pins in separate copy boxes. Blender was dropped
(too slow without a GPU): everything is the 2D skia engine in `cartoon/`.

## Look: Zack D Films (Dec 2026 onward)
**Read `wwhi/ZACK.md` first and follow it exactly.** Pictures come from `pipeline/zimg.py` (Juggernaut XL Lightning,
`{MAN}` = the same man in a plain white t-shirt and jeans), shot lists live in `videos/<key>/zshots.json`, picked
images go in `assets/zack/<key>/sNN.png`. Safe poses only (sitting, waist-up, close-ups, wide places): never jumping,
falling, kneeling or mid-air bodies. Check every image at full size. Configs use `"cap_style": "zack"`, `"flash": false`.
Topics: fun, sport, funny everyday, "how good would you get". No bugs or gross body science.

## 0. Setup (once per chat)
`bash wwhi/setup_cloud.sh && . /tmp/wwhi-venv/bin/activate` (~15 s: engine, Kokoro voice, faster-whisper captions).

## 1. Script: what the channel's numbers taught us
- **18–25 s** (60–75 words). Longer videos held worse.
- **First second = the most extreme picture**, with Max already moving. Say the question once at the start
  (repeating it at ~3 s made viewers swipe). Strong opening styles: result first, split screen (Day 1 vs Day 365),
  true/false quiz, a challenge to join in with (hold your breath + on-screen timer via `EXTRAS`).
- **No follow line, no end card** (`endcard: 0.15`, `end_q: ""`): retention fell off a cliff at "Follow for…".
  End on a line that loops back into the first line.
- Concrete numbers in every beat; facts checked; say "about", "might" or "one estimate" when they are estimates.
- How To Guide: Max fails first, then nails it; ticks/crosses (`mark`) and labels for each tip; titles start "How to…".

## 2. Config + voice
`videos/<key>.json`: `name`, `out_dir`, `script` = `spoken`, `hook` (big pill, ≤ ~22 chars), `keywords` (yellow caption
words), `speed: 1.12`, `endcard: 0.15`, `end_q: ""`, `title`, `description`, `pinned`.
`cd wwhi/pipeline && python voice.py ../videos/<key>.json`, then print sentence start times to plan the shots.

## 3. Scenes
`videos/<key>/scenes.py` defines `build(ctx)` → `[(t0, t1, fn(c, lt, t))]` and `SFX(ctx)`; `ctx.T('phrase', nth)` gives a
phrase's start time (apostrophes are dropped: "theres", "youd"; use nth for repeats). Copy the pattern from a recent video
(`videos/24_*`… `31_*`, `h01_*`… `h09_*`) and its `seg()` helper.
- Props live in `cartoon/props.py`, Max in `cartoon/max2d.py` (`draw_max(c, x, y, s, pose, t, expr=…)`; poses include stand,
  walk, run, jump, cheer, think, shocked, point, shrug, kick, throw, squat, bowl, lift, flex, tired, swing).
- A new shot every 1.5–3 s; Max in at least a third of them; keep big things out of the caption band (y≈1344) and the
  hook pill (top 2.5 s); make results visually unmistakable.

## 4. Check, render, deliver
```bash
cd wwhi/cartoon && python render.py <key> --stills 0.4,2,5,9,…   # look at every still, fix framing/overlaps/missing glyphs
python render.py <key>                                             # 2–4 min; out/<name>.mp4
python thumb.py <key> <t> "LINE 1" "LINE 2"                        # out/<name>_thumb.png
```
Check duration and loudness (ffprobe; about -15 LUFS). Send the MP4s with titles, descriptions, pins and proposed slots
(12:00 and 18:00 UK). Schedule only after Sam says yes: `python pipeline/yt_schedule.py plans/<plan>.json`.
