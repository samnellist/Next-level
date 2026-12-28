---
name: shorts-qc
description: Final quality check before any Short is sent to Sam or scheduled (first frame, length, loudness, overlaps, facts, loop, titles). Use after every render and before every send or upload.
---

# Quality check: nothing goes to Sam until it passes

Run `python wwhi/pipeline/qc.py <out/VIDEO.mp4> [more.mp4 ...]`. It prints length, loudness and first-frame motion, and
writes a contact sheet (16 frames) next to the video as `<name>_qc.jpg`. **Open the sheet and look at it.**

## Must pass
1. **Length:** 17–30 s (What If / How To 18–25 s; versus ≤ ~28 s).
2. **Loudness:** about -15 LUFS (-16 to -14).
3. **First frame:** not empty, already moving, the most extreme picture, the hook readable (see shorts-hooks).
4. **Nothing hidden:** no labels or readouts behind the captions (y≈1300–1400) or under the hook pill (top 2.5 s); nothing cut off at the edges.
5. **Text renders:** no boxes or dashes where symbols should be (✓, ×, ⅔ are missing from the font: write the word or X).
6. **Every fact checked** and hedged on screen if it's an estimate. Real people are generic characters, not lookalikes.
7. **Movement:** no 2-second stretch where nothing moves.
8. **Clear result** for any versus/race: WINNER or DRAW unmistakable.
9. **Ending:** no "follow" line, no end card; the last line loops into the first.
10. **Copy ready:** title < 60 chars with an emoji, description with hashtags, pin question, each in its own copy box.

If anything fails, fix it and re-render before sending. Tell Sam honestly about anything uncertain (facts, audio you can't hear).
