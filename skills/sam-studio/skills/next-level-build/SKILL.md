---
name: next-level-build
description: Change, fix, test and ship Sam's Next Level apps (cricket, football, rugby, hockey, golf) without breaking any of them. Use for any bug, new feature, design change, build, check or release of Next Level, its admin page or its website.
---

# Next Level: build and ship

Five apps, one file each, about 95% the same code. The usual way they break is a change that reaches three of them, or an old copy being edited.

## Rules that come first

- **Only build what Sam asked for.** Spot something else? Tell him in one line and leave it. He was unhappy when a test feature was built without his go-ahead.
- Never change or delete saved data. If how something is stored must change, old data must still open, and prove it with a test.
- The live database has real people in it, some of them children. Never test against it, never sign up fake accounts on it.
- Never put a private key in these files: anyone can read them. (The Firebase web config is meant to be public; the rules in `firestore-rules.txt` are what protects people.)

## Steps

1. **Find the newest source.** `git fetch`, then look at which branch last changed `cricket.html`. Source files contain `type="text/babel"`. Copies on `main` may be older, compiled ones; never edit those. Another chat may be working on it: check for recent commits and don't push to its branch without asking.
2. **Look before changing**: `python scripts/five.py drift <folder>` lists functions that differ between the sports. Write the "before" numbers down.
3. **Make the change once**, as an edit file, and let the script put it in all five:
   `python scripts/five.py apply <folder> edit.json`, then the same with `--write`.
   It uses `{sport}`, `{Sport}` and `{SPORT}` for the names, and writes nothing if any app doesn't match exactly.
4. **Check drift again.** The number that differ should only go up if you meant it to.
5. **Build**: `python scripts/five.py build <folder>`.
6. **Test**: `node scripts/smoke.js <folder> <pictures folder>`. It opens every app as a new visitor, a player and a coach on a phone screen, with the database cut off. It must say PASS. Then **look at the pictures**.
7. **Test your change itself** the same way: a short Playwright script that does what the user does, in at least cricket and golf (golf is the odd one out), with an empty account, with one log, and with lots of logs.
8. If you touched stats or tips, also run the `next-level-analysis` audit.
9. **Show Sam** before and after, same screen and size, and wait for a clear yes.
10. **Ship**: he uploads `dist/*.html`, everything in `site/`, and `admin.html` to Netlify. Raise `VERSION` in `site/sw.js` only if a library version changed. Then open the live site and check that the change is there.

## Fits the app

- Phone first: 390 px wide, thumb reach, 44 px buttons, one main action a screen. Works with no signal.
- Match what is there: dark navy, one blue, the `NLIcon` icons (no emoji), `card`, `hint` and `nl-btn` styles. No new libraries.
- Words: a 13-year-old should understand every one. "Work on it", not "underperforming".
- Golf has one position and no "team" in the same way, so check its wording every time.
- Every new thing that is saved goes under the player's own prefix (`cricketUserPrefix` and friends), so nobody sees anybody else's.
- Under-18s: collect nothing new about them without telling Sam it affects the privacy page.

## Say at the end

What changed, in which sports, what was tested, and what wasn't. A passing smoke test means that pages open, not that the feature is right.
