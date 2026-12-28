# What Would Happen If: YouTube Shorts project

Read this whole file before doing anything. It is the handover from the claude.ai chat where this channel was started.

## The owner
Sam, based in York, UK. He's on a Surface Pro running Windows. Keep replies short and direct, with step-by-step instructions when he has to do something himself. He finds long or vague answers frustrating.
His ideas are suggestions. If one of them would make a video worse, say so and do the better thing. If it's right, do exactly what he said.

**Standing rule from Sam (permanent, all chats, all channels): don't just agree with him.** Never open with "yes, you're right" or
hand him a list of options to pick from. Make the decision yourself: work out the best thing that is actually possible here, say
plainly what you think and why (including when he's wrong), and then do it. Only ask him when the choice is genuinely his
(his money, his accounts, publishing), not to get his approval for your judgement. Everything is aimed at one goal: the most
views and likes, which means people stopping on the first frame and watching to the end.

## The channel
- Name: **What Would Happen If**, handle @What-Happens-If-Uk. Faceless AI channel for YouTube Shorts.
- Profile picture: `images/What_Would_Happen_If_profile_picture.png`, a glowing cyan "?" with "WHAT IF".
- Mascot: **Max**, a kid in a cyan hoodie with a "?" on the chest and brown hair. He appears in every video (see `images/mascot_options.png`). Keep him consistent from video to video, cartoon-style like Pixar.
- Audience: "No, it's not made for kids".

## Goal for this machine
The earlier videos were made in the cloud with a home-made software 3D renderer (`reference_code/`). Sam doesn't think they're good enough. **Rebuild the pipeline in Blender** so the videos look like proper 3D animation: real lighting, soft shadows, smooth characters, realistic animals, ground and grass, water, sky, depth of field and motion blur.

## Step 1: set up the machine (do this yourself and explain each step briefly)
1. Check the processor: `Get-CimInstance Win32_Processor | Select Name` and `$env:PROCESSOR_ARCHITECTURE`. It's either Intel (x64) or Snapdragon (ARM64). Choose builds to match. Blender has native Windows ARM64 builds. If an ARM64 package is missing, an x64 build usually runs under emulation, but more slowly.
2. Install with winget where possible: Python 3.12, Blender (latest LTS), ffmpeg (`winget install Gyan.FFmpeg`), Git.
3. `pip install kokoro-onnx soundfile numpy opencv-python pillow`. Download `kokoro-v1.0.onnx` and `voices-v1.0.bin` from the kokoro-onnx GitHub releases (thewh1teagle/kokoro-onnx).
4. Run a test render: one Blender EEVEE frame at 1080x1920, timed. Tell Sam the time per frame and an estimate for a 35-second video. The Surface has integrated graphics, so use **EEVEE**, not Cycles. Fall back to Cycles only for a single shot if it really needs it.

## Video format (keep all of this)
- 1080x1920, 30 fps, 25–40 seconds long, H.264 MP4 with AAC audio.
- **Voice: Kokoro, voice `am_adam`**, lang `en-us`, speed 1.0 (try 1.05–1.1 if it sounds slow). Sam chose this voice. It's Apache-2.0 licensed, so fine for a monetised channel.
- **Hook prompt** in the first ~2.5 s: a yellow pill near the top with a question, e.g. "Would YOU survive?", plus a quick zoom-in at the very start (1.18 → 1.0 over 0.35 s).
- **Captions** synced to the voice: big bold font (Anton or Montserrat Black), white with a black outline, 1–3 words at a time, key numbers and words highlighted in yellow. A small punch-in zoom when each caption starts. Get word timings from the TTS itself (Kokoro gives phoneme/segment timing, or use whisper / faster-whisper for word-level timestamps), not by guessing.
- **Fast pacing**: a new camera angle every 1.5–3 s, different shots (wide, close, low angle, tracking, overhead), with whooshes and impact sounds on cuts. Quiet background music, about 30% of the voice level.
- **Comment end card** for the last ~2.5 s: a question (e.g. "Would you join the jump?"), a "COMMENT BELOW" pill and a bouncing arrow pointing to where the comment button sits on the right-hand side.
- A thin progress bar along the bottom.
- Facts must be accurate. If a fact in a script is wrong, fix the script and tell Sam.

## Lessons from the earlier videos (avoid these)
- In Bolt vs cheetah, Bolt looked as if he crossed the line first even though the cheetah wins. Make race results visually unmistakable: a photo-finish camera with slow motion.
- Animals looked bad. Use proper animal models (free CC0 or CC-BY assets, e.g. Poly Haven, Sketchfab CC0, Quaternius; keep a credits list) rather than primitive shapes.
- Two videos used almost the same Earth shot. Every video needs its own look.
- Don't frame shots too tightly; leave room above and below for the captions and UI.

## Videos
`scripts/` holds the six scripts already made. The voices were recorded on Sam's phone (CapCut), but redo them in Kokoro am_adam.
Already posted: No Phone 30 Days (old 2D version), Earth Stops Spinning (Sun 13 Dec).
Scheduled using the current versions (Sam may swap in Blender remakes): Mon 14 Jump 12pm / Humans 7pm, Tue 15 Money 12pm / Workout 7pm, Wed 16 Bolt 7pm.
**From Thu 17 Dec: 2 a day (12pm and 7pm)**, which is about 14 a week, including Christmas topics. Batch-render overnight.

Topic ideas to choose from (suggestions only; check facts and pick the strongest): Santa delivered every present in one night; it snowed everywhere on Earth at once; you ate only Christmas dinner for a month; the Moon disappeared; you fell into a black hole; the Sun went out; you stayed awake for 11 days; the oceans dried up; a footballer kicked a ball at the speed of light; everyone on Earth stood in one place; you only drank energy drinks; the internet shut down for a week.

## For every finished video, give Sam
1. The MP4 saved to `Videos\WWHI\out\` with a clear name (e.g. `WWHI_08_Santa_One_Night.mp4`).
2. Title (under 60 characters, ends with an emoji), description (one hook line, a question, then `#whatwouldhappenif` plus 3 topic hashtags and `#shorts`), and a pinned comment question.
Example: "What if everyone on Earth jumped at once? 🤯" / "The jump isn't the problem… Would YOU join in? 👇 #whatwouldhappenif #earth #science #facts #shorts" / pin "Would you join the jump? 🙋"

## Workflow
1. Build a reusable Blender Python pipeline (`pipeline/`): Max rig, sets, cameras, caption/overlay compositing, audio mix.
2. Before a full render, render 3–4 stills from the busiest moments and check them yourself.
3. Remake **Bolt vs Cheetah** first as the quality test, and show Sam before doing the rest.
4. Then do the new videos, 2 per day.

`reference_code/` has the old cloud pipeline. It's useful for the caption highlighting rules (`kit.py` hl_text), the phrase-to-voice alignment (`align.py`), the end card and hook pill layout (`short.py`) and the shot list ideas (`kit3d.py`). Don't reuse the software renderer.
