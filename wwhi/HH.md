# Head To Head: handover for the HH chat

Read this and `CLAUDE.md` first. Sam's third YouTube Shorts channel. Short replies, step-by-step when he
has to do something, titles / descriptions / pins in separate copy boxes. He checks every video before
anything is uploaded or scheduled.

## STATUS (29 Dec) and the next job, read this first
- **Format is decided: stats battle cards** (`cartoon/statcard.py`; see the head-to-head skill, "DEFAULT FORMAT").
  Sam approved the test `videos/k10_gorilla_stats` → `out/HH_10_Gorilla_vs_100_Men_STATS.mp4` and said "make the rest like this".
  Rejected along the way: drawn 2D cartoons (cheap), cut-out fight cards and fight sequences (looked cheap / too slow).
- **Batch of 8 (`k10`-`k17`) is UPLOADED AND SCHEDULED (done 29 Dec). Do NOT run `plans/hh_batch1.json` again: it would upload duplicates.**
  - 2026-12-30 12:00 UK · `k10_gorilla_stats` · qL197lKG4Qg
  - 2026-12-30 18:00 UK · `k11_lion_tiger_stats` · pDHvFvlcemU
  - 2026-12-31 12:00 UK · `k12_header_dunk_stats` · yqGbrZ-vPj0
  - 2026-12-31 18:00 UK · `k13_shark_croc_stats` · tnjpxY4oyac
  - 2027-01-01 12:00 UK · `k14_swimmer_sprinter_stats` · cacAX2jccEM
  - 2027-01-01 18:00 UK · `k15_football_rugby_stats` · 5w8otde60qs
  - 2027-01-02 12:00 UK · `k16_serve_pitch_stats` · d1HdL8MelVU
  - 2027-01-02 18:00 UK · `k17_tour_marathon_stats` · BByGOxE_aX8
- **New Year two-parter made 31 Dec, WAITING FOR SAM'S OK** (`k18` Part 1, `k19` Part 2; `out/HH_18_*`, `HH_19_*`). Once he says yes:
  upload Part 1 for Fri 1 Jan 12:00 and Part 2 for 18:00, and move the other four on by one day (`videos.update` publishAt, don't re-upload):
  `k14` Sat 2 Jan 12:00, `k15` Sat 18:00, `k16` Sun 3 Jan 12:00, `k17` Sun 18:00. Leave Monday empty: Sam wants to plan Monday on Sunday.
  Story videos: `statcard.make` takes a list of pictures per side; json `part`, `start_score`, winner `P`. Render with `--jobs 4` for speed.
- **Thumbnails still to do**: YouTube refused all 8 (403, no permission for custom thumbnails) because the new channel needs phone
  verification (Sam does it at youtube.com/verify on the Head to Head account). Then set `out/*_thumb.png` on the IDs above
  with `thumbnails/set` (see the end of `yt_schedule.py`).
- Pins by hand as each goes live (`pinned` in each `videos/k*.json`).
- Results: tiger 3-2 · dunk 3-2 · shark/croc 3-3 draw · sprinter 3-2 · football/rugby 3-3 draw · baseball harder 3-2 (was a draw in v2) · Tour rider 3-2.
- Image lessons: people holding kit (racket, ball, hoop) need `scene_images.py <set> 11 --hq` (~7 min each on a free CPU); fast mode is fine for animals and portraits.
  Never ask for a swimmer standing by a pool (comes out undressed). Check for spare or missing arms and crop tighter if they are at the edge
  (header and pitcher were hand-cropped after generating). First frame (`hook_bg`) must show a face or jaws, not an empty stadium.
- Script lesson: a stat LABEL's first word must not be spoken earlier in the previous stat, or its row pops up early.
- Channel exists and `HH_REFRESH_TOKEN` works. Its exact title is **Head to Head** (small "to"); plans must match it exactly.
- Sam's standing rule (CLAUDE.md): decide, say what you think plainly, do it; don't just agree.

## The channel
- **Head To Head**: "this vs that" showdowns on any topic (animals, space, sport, vehicles, nature).
  The *format* is the niche: keep the format fixed, vary the topic.
- Login key: env var `HH_REFRESH_TOKEN` (+ `YT_CLIENT_ID` / `YT_CLIENT_SECRET`). Never print key values.
- Profile picture: `images/Versus_profile_A.png` (big VS with lightning).

## The format (v2, every video): fight card
- Engine: `cartoon/vs2.py`. A scenes.py is one line: `build, SFX = make('lion', 'tiger', 'bg_jungle', values=[...], flip=(False, True), box=(...))`.
- json carries `rounds` ([[STAT, 'L'|'R'|'B'], ...]), `winner` ('L'|'R'|'D') and `names` [L, R].
- Script pattern: "X versus Y. Pick one now. Round one, STAT. ... Point to X. Round two ... Two, one. ... Did you pick right?"
  The engine finds "Pick", "Round one/two/three", each "Point", and the final score line in the voice.
- Look: AI fighters (`assets/hh/*.png`, cut-outs) on an AI arena, fighting-game scoreboard, slam-in round cards,
  stat pills under the HUD, +1 flying to the score, winner gold glow / loser greys out, WINNER crown or IT'S A DRAW + confetti.
- New fighters: add prompts to `pipeline/hh_images.py` (setup line at the top), run it with /tmp/wwhi-ai.
  Left fighter faces right, right fighter faces left (use `flip`). Keep humans generic: kit colours, no real faces.
- Mostly sport and animal matchups (the research: animal vs animal and "100 men vs 1 gorilla" go viral). Every
  round must have a clear point (or "Point each"), and the result must be unmistakable: winner or draw.
- 22–29 s, voice speed 1.2. Pin: "Who did you pick?"
- First time in a chat: `bash wwhi/setup_cloud.sh` then `. /tmp/wwhi-venv/bin/activate`.

## Posting
- 2 a day, 12:00 and 18:00 UK: `python pipeline/yt_schedule.py plans/hh_batch1.json`
  (refuses if the key isn't for "Head To Head"). Pins by hand. `git add -f` MP4s if another chat uploads.

## Weekly check: every Sunday
Same as `HTG.md`: `python pipeline/yt_stats.py HH_REFRESH_TOKEN /tmp/hh.json`, ask Sam for "Stayed to
watch" screenshots, find the drop-offs, report in plain words, propose the next 8 (he picks), make, send, schedule after his OK.
