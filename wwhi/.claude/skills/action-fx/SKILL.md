---
name: action-fx
description: Add action and constant movement to Sam's Shorts (charges, hits, knock-backs, throws, pile-ons, slam titles, camera shake, fight sequences) using cartoon/fx.py and the vs2 engine. Use whenever a video feels static, or for any fight, race or showdown.
---

# Action & effects: something moves every frame

Sam's rule: characters must never just stand there while the voice talks. The most-liked example (100 men vs gorilla,
98k likes) shows the fight actually happening. We can't do real 3D on this machine (no GPU), so action = AI cut-outs in
several poses + fast motion + effects. Module: `wwhi/cartoon/fx.py` (+ `vs2.fighter`, `vs2.draw_img`).

## Building blocks (d = seconds since the event)
- `c.translate(*fx.shake_for(t, impact_times, amp))`: camera shake on every hit.
- `fx.impact(c, x, y, d)`: burst + shock ring + white flash.
- `fx.slam_title(c, 'THE FIGHT', d, y)`: title slams in from 3x, holds, whips out. Pair with `fx.letterbox(c, k)` for fight sequences.
- `fx.fly(c, img('man_fly'), p0, p1, k, height, spin)`: throw a body along a spinning arc.
- `fx.pile_on(c, [imgs], cx, base, n, k, t)`: bodies drop one after another onto a heap.
- `vs2.fighter(..., atk=True, run=1.0)`: attack pose + gallop bob; crowds (`men`) bob and charge as a pack.
- `draw_img(..., rot=...)`: tilt, knock over (rotate ~80° about the feet) and spin.
- `fx.speed_streaks`, `fx.dizzy_stars`, `sweat`, `fx.countdown`, `vs2.confetti`, `vs2.dust`.

## Patterns
- **Idle is never still:** pace (±20 px sine), bob, sway (±2°), breathe (±2% scale), an occasional hop.
- **Every point/fact = a hit:** the winner charges (attack pose, ghosts), impact + shake, the loser knocked back (slide + tilt + grey flash).
- **Fight sequence (end of a versus):** letterbox + "THE FIGHT" slam → 4–6 beats of 1.5–2 s, each one physical
  (thrown, pile on, tired, dragged down) → WINNER/DRAW → loop to the opening brawl.
- **Open mid-action:** frame 1 shows fighters already charging or bodies already flying (never an empty arena).
- Cut every 1.5–3 s; new camera framing or a new visual each cut.
Reference implementation: `wwhi/videos/k09_gorilla_hybrid/scenes.py` (hybrid fact visuals + fight) and `wwhi/cartoon/vs2.py` (fight-card engine).
