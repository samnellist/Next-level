---
name: head-to-head
description: Make a "Head To Head" versus YouTube Short for Sam's third channel (X vs Y, round-by-round fight card with AI-generated fighters, action and a clear WINNER or DRAW). Use for any new, remade or changed Head To Head video, its ideas, images, scheduling or weekly check.
---

# Head To Head: making a versus Short

Channel brief and posting rules: `HH.md`. General rules for all of Sam's channels: `CLAUDE.md`.
Sam checks every video before anything is uploaded. Short replies; titles, descriptions and pins in separate copy boxes.

## DEFAULT FORMAT (since 28 Dec): stats battle cards (`cartoon/statcard.py`)
Sam's call after testing: no fight scenes (too slow to make); stats-only, made to look sharp. ~5 min per video.
- 2 full-scene portraits per matchup (no cut-outs): add a set to `pipeline/scene_images.py` (768x1344, ~60 s each), plus
  an optional hook backdrop shown behind the cards in the first second.
- json: `names`, `stats` = [[LABEL, L_text, R_text, L_num|null, R_num|null, 'L'|'R'|'B'], ...] (4–5 rows), `winner`, `final_phrase`.
- Script: "X versus Y. Pick a side now. LABEL. <left fact>. <right fact>. LABEL. ... Final score, three, two. X wins. Did you pick right?"
  Say each LABEL word exactly as written (the row appears on it).
- scenes.py: `from statcard import make; build, SFX = make('assets/hh/scenes/<set>/02_x.png', '.../03_y.png', focus=((0.5,0.3),(0.5,0.5)), hook_bg='.../01_hook.png')`
- Reference: `videos/k10_gorilla_stats`. Run `python pipeline/qc.py out/<file>.mp4` and look at the sheet before sending.
The fight-card (`vs2.py`) and hybrid fight-sequence versions below are kept for reference only.

## 0. Setup (once per chat)
```bash
bash wwhi/setup_cloud.sh && . /tmp/wwhi-venv/bin/activate          # engine, voice, captions (~15 s)
python3 -m venv /tmp/wwhi-ai && /tmp/wwhi-ai/bin/pip install torch diffusers transformers accelerate peft safetensors pillow "rembg[cpu]"   # only to make new fighters (~3 min)
```

## 1. Pick the matchup
- Mostly **sport** and **animal vs animal** (what goes viral: "100 men vs 1 gorilla", lion vs tiger). Sam likes sport first.
- It must be a real argument people take sides on, with **checkable facts** for every round.
- 2–3 rounds. Each round needs one clear winner (`L`/`R`) or a tie (`B`). The overall result must be obvious: a winner or **IT'S A DRAW**.
- Real athletes: name them, but draw them as generic characters in kit colours, never a lookalike face.

## 2. Script (voice speed 1.2, aim 22–28 s)
```
X versus Y. Pick one now.
Round one, STAT. <fact for each side>. Point to X.        (or "Point each.")
Round two, STAT. ... Point to Y.
Round three, STAT. ... Point to X.
Two, one. <one-line verdict / twist>. Did you pick right?
```
The engine reads its timings from these words, so keep "Pick", "Round one/two/three", "Point …" and the final score line exactly.
Write `videos/kNN_<name>.json` with: `script`, `spoken`, `hook` (e.g. "WHO WINS?"), `keywords`, `speed: 1.2`, `endcard: 0.15`, `end_q: ""`,
`rounds: [[STAT, "L"|"R"|"B"], ...]`, `winner: "L"|"R"|"D"`, `names: [LEFT, RIGHT]`, `title`, `description`, `pinned`, `channel: "Head To Head"`.
Put sources in the scenes.py docstring. Use `X` not `×` (the font lacks it).

## 3. Fighters (AI images)
- Add prompts to `F` in `pipeline/hh_images.py`: `name` (idle, standing/side view) and `name_atk` (attack/action pose: pouncing, charging, tackling, kicking).
  Humans use the CART style string (stylised 3D animated film, appealing, not cheap); animals use the pixar line. Plain flat grey background.
- Left fighter faces right, right fighter faces left (or set `flip`). Crowds: list member images in `CROWD` in `cartoon/vs2.py` (see `men`).
- Run `/tmp/wwhi-ai/bin/python pipeline/hh_images.py` (~35 s per image, skips existing files, removes the background, crops).
- **Look at every image** on a contact sheet. Regenerate anything deformed (change the prompt or seed). Backgrounds: `bg_stadium`, `bg_jungle`, `bg_ocean`, or add one.

## 4. Scenes (one line)
`videos/kNN_<name>/scenes.py`:
```python
from vs2 import make
build, SFX = make('lion', 'tiger', 'bg_jungle', values=[('250 KG', '300 KG'), ('PRIDE', 'SOLO'), ('MANE', 'NO MANE')], flip=(False, True), box=((620, 560), (620, 560)))
```
`values` = the stat pill shown under each fighter per round. `box` = max width/height per fighter (people ~540x840, animals ~620x560).

What the engine does (don't remove any of it; this is what Sam asked for):
- Fighters **charge in and clash** at the start (VS slam, flash, shake), then keep moving: pacing, bob, sway, hops.
- "Pick now" + 3-2-1 countdown. Fighting-game scoreboard (names, scores, round dots).
- Each round: slam-in round card, stat pills; on "Point", the winner **charges and hits**, the loser is **knocked back**, +1 flies to the score.
- Final: winner jumps in the middle with a gold glow and crown + **WINNER**; loser is knocked down and greyed. Draw: both keep clashing + **IT'S A DRAW**. Confetti.

## 5. Render and check
```bash
cd wwhi/pipeline && python voice.py ../videos/<key>.json
cd ../cartoon && python render.py <key> --stills 0.3,0.7,3,<round times>,<final>   # look at them
python render.py <key>        # ~4-5 min; output out/HH_NN_<Name>.mp4
```
Check: fighters big and moving, nothing hidden behind the captions (y≈1344) or the hook pill (top 2.5 s), scoreboard names readable, the result unmistakable.
Thumbnail: a frame from ~1.3 s (`ffmpeg -ss 1.3 -i X.mp4 -frames:v 1 X_thumb.png`).

## 6. Send, then schedule
Send the MP4s to Sam with the result of each and the proposed slots. Only after he says yes:
add them to `plans/hh_batchN.json` and run `python pipeline/yt_schedule.py plans/hh_batchN.json` (needs `HH_REFRESH_TOKEN`).
`out/` is gitignored: `git add -f` the MP4s and thumbs if another chat will upload them. Give the pins in copy boxes.
