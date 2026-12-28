---
name: fact-visuals
description: Turn facts and numbers into instant pictures (scales, gauges, power bars, icon grids, size charts with a person for scale) in Sam's Shorts using cartoon/factviz.py. Use whenever a script states a weight, speed, force, size, count or comparison.
---

# Fact visuals: never show a bare number

People understand a picture in half a second; a number on its own makes them swipe. The best versus channels show
every fact as an object (a weight on a scale, a person next to a shark). Module: `wwhi/cartoon/factviz.py`.
Every function takes `k` (0..1) so it animates in: pass `lt / 1.2` (scene-local time) so it counts up as the voice says it.

| Fact | Function | Example |
|---|---|---|
| Weight | `top = weigh_scale(c, x, y, 200, 250, 'KG', k, w)` then stand the cut-out on `top` | gorilla 200 kg vs man 75 kg |
| Speed / force / psi | `gauge(c, x, y, r, value, vmax, 'LABEL', ' PSI', k)` | bite force, km/h |
| "X times stronger" | `power_bars(c, [(label, value, colour, image), ...], x, base, k)` | images ride on the bars |
| "That's 35 gorillas" | `icon_grid(c, image, 35, x0, y0, w, h, k, cols)` | pops in one by one |
| Length / height | `size_chart(c, [(image, metres, x)], base, px_per_m, k)` | shark vs croc vs a person |
| Two numbers | `versus_numbers(c, lv, rv, y, k)` | 263 vs 170 |

Rules
- One fact = one visual, on screen while the voice says it (cut on the phrase start with `ctx.T`).
- Keep readouts out of the caption band (y≈1300–1400) and the hook pill area (top 2.5 s). Put labels at y≈300–520.
- Use the same left/right colours as the fighters (BLUE left, RED right) so viewers track who's who.
- Estimates must say so on screen ("BITE (ESTIMATED)").
- Fonts lack "×": write "X".
