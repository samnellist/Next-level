---
name: shorts-lab
description: Read the real numbers for Sam's YouTube channels (What Would Happen If, The How To Guide, Head To Head), work out what is and isn't working, choose the next videos, and schedule approved ones. Use for a weekly check, "how are my videos doing", why a video failed, what to make next, posting times, ad money rules, or scheduling uploads.
---

# Shorts Lab

Decisions come from the channel's numbers, not from advice blogs.

## Weekly check

```
. /tmp/studio-venv/bin/activate      # or any Python with `requests`
python scripts/lab.py pull YT_REFRESH_TOKEN wwhi.json     # HTG_REFRESH_TOKEN, HH_REFRESH_TOKEN for the others
python scripts/lab.py report wwhi.json
python scripts/lab.py curve wwhi.json <video id> <folder>/words.json
```

- **stayed** is engaged views divided by all views. It's close to Studio's "stayed to watch", so Sam doesn't need to send screenshots. Compare it between his own videos, not with numbers from blogs.
- **watched** is the average percentage watched. **biggest drop** shows the second people leave. Use `curve` to see which words were being said then.
- Since 24 August 2026 YouTube counts a view from the first frame, so older videos' view counts aren't comparable. Engaged views are.

## Reading it

| What you see | What it means | Do this |
|---|---|---|
| Low stayed | The first frame or first line | Same video idea, new opening. Don't change the topic too |
| Good stayed, low watched | Middle is slow | Cut the line at the biggest drop; aim 5 seconds shorter |
| Both good, few views | Not tested widely yet, or a narrow topic | Wait a week, then try a broader version |
| Every video about the same views | A plateau | A new look or format, not another topic |
| High subs per 1,000 views | People want more of this | Make a second one from another angle, not a copy |
| Drop in the last 3 seconds | It sounds finished | End sooner, or join the last line to the first |

Honest limits: with under about 20 videos, or differences under 20%, it's probably luck. Say so. Change one thing at a time across at least 4 videos, then compare the middle value, not the best one.

## What to make next

1. List 15 ideas. Half close to the best performers, a quarter new kinds, a quarter tied to dates in the next 3 weeks.
2. Score them with the channel skill and keep 8. Don't give Sam a menu: tell him the 8, in order, and why the first is first.
3. For each: title, first frame in one sentence, the surprising fact and its source.
4. Before writing, check what the top 5 existing videos on it leave out. Make that.

## Report to Sam

Five lines at most: what went up, what went down, the one cause you're most sure of, the one thing changing next week, and what you need from him (usually nothing). Plain words, no "optimise", no "engagement".

## Scheduling

Only after Sam has seen each video and said yes to that batch. Silence isn't a yes.

`python scripts/lab.py schedule plan.json` checks and uploads nothing. Add `--go` to upload as private with a publish time. It refuses if the key belongs to another channel. Usual times are 12:00 and 18:00 UK time, two a day; the plan uses UTC, so take an hour off in summer. Pinned comments must be done by hand.

- Keys live in the environment settings. Never print one, and never ask for one in chat.
- Set `"realistic_ai": true` in `video.json` if any picture or sound could be mistaken for real footage or a real person. Plain 3D animation doesn't need it.

## Ad money rules (checked 29 December 2026, check again before quoting)

- To apply now: 1,000 subscribers and 10 million Shorts views in 90 days. For channels applying from 1 February 2027: 20 million. See support.google.com/youtube/answer/72851.
- Refused: videos that feel interchangeable, template storylines, slideshows with little story, generated content with nothing of your own in it. See support.google.com/youtube/answer/1311392. So: a different setting, shot order and ending each time, real research, and original 3D.
