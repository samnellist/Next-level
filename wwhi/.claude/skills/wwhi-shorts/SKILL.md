---
name: wwhi-shorts
description: Make a "What Would Happen If" YouTube Short for Sam's channel in Blender, with Max the mascot, the Kokoro am_adam voice, synced captions, a hook and a comment end card. Use for any new or remade video for this channel.
---

# What Would Happen If: making a Short

The channel brief is in CLAUDE.md in the project folder (channel, Max, schedule, lessons learned). This skill is the step-by-step process for making one video. `scripts/` (in the project folder) holds the existing scripts, `images/` holds Max and the profile picture, and `reference_code/` holds the old cloud pipeline (only for its caption rules, alignment and overlay layout; don't reuse its renderer).

## 1. Script
- 75–110 words (25–40 s spoken). The opening line is the question itself. Next comes a surprising fact within 3 s, then 5–8 quick beats with concrete numbers, then a twist or payoff line at the end.
- Check every fact against a reliable source. Fix anything wrong and tell Sam what changed.
- Write a **hook question** (yellow pill, first 2.5 s, e.g. "Would YOU survive?") and an **end question** (end card, something easy to answer in one comment).

## 2. Voice
- Kokoro-onnx, voice `am_adam`, lang `en-us`, speed 1.0–1.1. Write a 24 kHz WAV, then normalise to about -16 LUFS.
- Get **word timestamps** with faster-whisper (`word_timestamps=True`) on the generated WAV. Match them to the script text so the spelling and numbers come from the script, not the transcription.

## 3. Shot list
- Split the voice into beats. Each beat gets 1–2 shots of **1.5–3 s**, and no two consecutive shots use the same framing (mix wide, close-up, low angle, tracking, overhead, slow push-in).
- Max appears in at least a third of the shots and reacts to what's happening (shock, thinking, cheering).
- Plan a different colour palette and setting for each video so they don't look alike.
- Leave the top 18% and bottom 22% of the frame free of important action, because captions and YouTube UI sit there.

## 4. Blender build (Python, run with `blender -b -P build.py`)
- Engine EEVEE at 1080x1920, 30 fps. Turn on soft shadows, ambient occlusion, bloom (or the compositor glare node), depth of field on close shots and motion blur. Use an HDRI sky (Poly Haven, CC0) for lighting.
- **Max**: build him once as a reusable rigged asset and save it in `assets/max.blend` (stylised kid: big head, cyan hoodie with a "?" on the chest, brown hair, expressive eyes). Make pose and expression actions (stand, run, wave, cheer, think, slump, jump, shocked) and reuse them in every video.
- Animals, vehicles and buildings: use real CC0/CC-BY models (Poly Haven, Quaternius, Kenney, Sketchfab CC0). Never use primitive shapes for animals. Keep `assets/CREDITS.txt` up to date.
- Animate with eased curves; nothing should move linearly except the camera on tracking shots.
- For anything with a winner or result, make it **visually unmistakable**: slow motion, a photo-finish angle, a clear gap.

## 5. Check before the full render
Render 3–4 stills at full size from the busiest moments and look at them yourself: framing, Max on model, nothing clipping, the result readable. Fix any problems, then render.

## 6. Render efficiently
- Render **one MP4 per shot** (FFMPEG output, H.264, same size, fps and settings for every shot) to a temporary name ending in `.mp4`, and rename it only after the render finishes successfully. If one shot needs changing, re-render only that shot.
- Join the shots with the ffmpeg concat demuxer and `-c copy`. Put transitions inside a shot file rather than crossfading between finished files.
- For long batches, render overnight and keep a log so a stopped batch can resume from the last finished shot.

## 7. Overlays and audio (ffmpeg or Python/OpenCV pass on the joined video)
- **Captions**: Anton (or Montserrat Black), about 95 px, white with an 8 px black outline, 1–3 words at a time following the word timestamps, centred at about 62% of the height. Show numbers and the key word of each line in yellow (#FFD400). Add a 1.045 zoom punch for 0.2 s when each caption starts.
- **Hook pill**: yellow rounded pill near the top (y≈165) with the hook question during the first 2.5 s. Open on a quick 1.18 → 1.0 zoom over 0.35 s.
- **Progress bar**: thin cyan bar along the bottom edge.
- **End card** for the final ~2.5 s after the voice ends: the end question at y≈760, a "COMMENT BELOW" pill at y≈1040 and a bouncing arrow pointing right, toward YouTube's comment button.
- **Audio**: voice at full level, music at about 30% under it (royalty-free or generated), plus a whoosh on cuts and impacts on big moments. Final file: AAC 192k, H.264 CRF 18, `-movflags +faststart`.

## 8. Deliver
Save to `Videos\WWHI\out\WWHI_<nn>_<Short_Name>.mp4`, then give Sam:
- **Title**: under 60 characters, ends with an emoji
- **Description**: one hook line + a question 👇 + `#whatwouldhappenif #<topic> #<topic> #facts #shorts`
- **Pinned comment**: the end question
- **Suggested slot**: 12pm or 7pm
Keep the message short.
