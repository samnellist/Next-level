# The How To Guide: handover for the HTG chat

Read this and `CLAUDE.md` before doing anything. Sam runs two YouTube Shorts channels; this file is the
second one. Keep replies short, give step-by-step instructions when he has to do something, and put
titles, descriptions and pins in separate copy boxes.

## The channel
- **The How To Guide**: fun how-to Shorts. Mix of **sport skills** (most) and **fun body hacks**.
  Same topic every time (how to do one thing); vary the *style*, not the topic.
- Separate Google account from What Would Happen If. Login key: env var `HTG_REFRESH_TOKEN`
  (with `YT_CLIENT_ID` / `YT_CLIENT_SECRET`). Never print or paste key values.
- Profile picture: `images/How_To_Guide_profile_B.png` (Max pointing at a lightbulb), A is the alternative.
- Max (cyan hoodie, "?") is the mascot on both channels.

## How every video is made (lessons from What Would Happen If)
- **First time in a chat:** `bash wwhi/setup_cloud.sh` then `. /tmp/wwhi-venv/bin/activate` (about 15 s; installs the engine, voice and captions).
- 17–25 s. Voice Kokoro `am_adam`, speed 1.12. Engine: `cartoon/render.py <key>` (see wwhi-shorts skill).
- **First second = the result**: the goal going in, the throw flying. Big yellow hook pill ("CURL IT LIKE A PRO").
- **Max fails first, then nails it.** Tick/cross marks + on-screen labels for each tip (works with sound off).
- Say the "How to…" once at the start. **No follow line, no end card** (`endcard: 0.15`, `end_q: ""`):
  retention collapsed at the follow line on WWHI. End on a line that loops back to the start.
- Searchable titles that start "How to…", ending with an emoji. Facts must be right; say "might" when the evidence is weak.
- Configs: `videos/hNN_<name>.json` + `videos/hNN_<name>/scenes.py`; output `out/HTG_NN_<Name>.mp4`.
- Sam checks every video before anything is uploaded or scheduled.

## Posting
- 2 a day, 12:00 and 18:00 UK. Schedule with `python pipeline/yt_schedule.py plans/<plan>.json`
  (uploads private + publishAt, sets thumbnails, refuses if the key belongs to the wrong channel).
- Pinned comments can't be set by the API: give Sam each pin in its own copy box.
- `out/` is gitignored: `git add -f` the MP4s + thumbs if another chat needs to upload them.
- Batch 1 (h01–h08) is planned in `plans/htg_batch1.json` for Tue 29 Dec – Fri 1 Jan.

## Weekly check: every Sunday
1. `python pipeline/yt_stats.py HTG_REFRESH_TOKEN /tmp/htg.json`: views per Short by day since posting,
   average % viewed, retention curve points, likes/comments/shares/subs, traffic sources (search vs feed).
2. Ask Sam for **"Stayed to watch"** screenshots (Studio → Short → Engagement); the API doesn't give it.
   Targets: stayed-to-watch 70%+ (80% is elite), average viewed 70%+.
3. Find where the curves drop (first 3 s = hook; middle = pacing; end = ending) and which styles and
   topics beat the channel median. Watch **search** traffic: it's the reason this channel exists.
4. Tell Sam in plain words what worked and what didn't, then propose the next 8 (ideas first, he picks).
5. Make the batch, send it to him, schedule only after he says yes.

## Later
- A "Day 1 vs Day 365" channel is planned for later, as its own channel.
