# Head To Head: handover for the HH chat

Read this and `CLAUDE.md` first. Sam's third YouTube Shorts channel. Short replies, step-by-step when he
has to do something, titles / descriptions / pins in separate copy boxes. He checks every video before
anything is uploaded or scheduled.

## STATUS (29 Dec) and the next job, read this first
- **Format is decided: stats battle cards** (`cartoon/statcard.py`; see the head-to-head skill, "DEFAULT FORMAT").
  Sam approved the test `videos/k10_gorilla_stats` → `out/HH_10_Gorilla_vs_100_Men_STATS.mp4` and said "make the rest like this".
  Rejected along the way: drawn 2D cartoons (cheap), cut-out fight cards and fight sequences (looked cheap / too slow).
- **Next job: remake the other 7 in the stats-card style** (scripts/facts already exist in `videos/k02`–`k08` json; turn
  their rounds into 4–5 stat rows each, keep the facts):
  lion vs tiger · Ronaldo header vs NBA dunk · great white vs croc · fastest swimmer vs fastest sprinter ·
  footballer vs rugby player · tennis serve vs baseball pitch · Tour de France rider vs marathon runner.
  For each: 2 portraits (+ optional hook backdrop) via a new set in `pipeline/scene_images.py`, json with `stats`,
  voice, render, `python pipeline/qc.py`, look at the sheet. Real athletes = generic characters in kit colours.
- Then send all 8 to Sam with titles, descriptions, pins (copy boxes) and the slots in `plans/hh_batch1.json`
  (update the keys to the new k-files; the gorilla one is `k10_gorilla_stats`).
- **Posting is blocked until Sam creates the Head To Head channel and saves `HH_REFRESH_TOKEN`** (same steps as How To
  Guide: Chrome Incognito OAuth Playground, scopes youtube.force-ssl + yt-analytics.readonly, pick the HH account).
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
