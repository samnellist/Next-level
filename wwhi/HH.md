# Head To Head: handover for the HH chat

Read this and `CLAUDE.md` first. Sam's third YouTube Shorts channel. Short replies, step-by-step when he
has to do something, titles / descriptions / pins in separate copy boxes. He checks every video before
anything is uploaded or scheduled.

## The channel
- **Head To Head**: "this vs that" showdowns on any topic (animals, space, sport, vehicles, nature).
  The *format* is the niche: keep the format fixed, vary the topic.
- Login key: env var `HH_REFRESH_TOKEN` (+ `YT_CLIENT_ID` / `YT_CLIENT_SECRET`). Never print key values.
- Profile picture: `images/Versus_profile_A.png` (big VS with lightning; B = Max vs cheetah).

## The format (every video)
- First second: `vs_split` split screen, both sides, name tags, `vs_badge`, hook pill ("WHO WINS?").
- Second line: "Pick one now" with a 3-2-1 `countdown`. Viewers commit, then stay to see if they were right.
- Head-to-head stats (`stat_bar`), the showdown, a twist where there is one, then `winner` crown.
- End: "Did you pick right?" and back to the face-off (loop). 18–25 s, no follow line, no end card.
- Pin: "Who did you pick?". Titles "X vs Y: who would win? 🦁🐯".
- Facts must be real and checked; say "estimated" / "models suggest" when they are.
- First time in a chat: `bash wwhi/setup_cloud.sh` then `. /tmp/wwhi-venv/bin/activate`.
- Configs `videos/vNN_<name>.json` + `videos/vNN_<name>/scenes.py`; output `out/HH_NN_<Name>.mp4`.

## Posting
- 2 a day, 12:00 and 18:00 UK: `python pipeline/yt_schedule.py plans/hh_batch1.json`
  (refuses if the key isn't for "Head To Head"). Pins by hand. `git add -f` MP4s if another chat uploads.

## Weekly check: every Sunday
Same as `HTG.md`: `python pipeline/yt_stats.py HH_REFRESH_TOKEN /tmp/hh.json`, ask Sam for "Stayed to
watch" screenshots, find the drop-offs, report in plain words, propose the next 8 (he picks), make, send, schedule after his OK.
