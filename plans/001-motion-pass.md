# 001 — Motion pass (all five sport apps)

Stamped at commit 268f365. Applies identically to cricket.html, football.html, rugby.html, hockey.html, golf.html.
All motion CSS lives in the `css` template string at the end of each file; helpers (nlToast, nlBurst, nlCelebrate, nlStreakCheck) sit above `function NumberField(`.

Tokens to use (add to :root once): `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)` (entrances), existing `--nl-ease: cubic-bezier(0.32, 0.72, 0, 1)`.

1. **Navigation entrance (MEDIUM).** `.nl-page, .main > section, .tabs ~ .card { animation: nl-in 0.18s ... }` fires on every tab tap. Change to an opacity-only keyframe `nl-fade` (0 → 1), 120ms, `var(--ease-out)`. Keep `nl-in` (translate) only for `.nl-tour-card`.
2. **Toast timing (MEDIUM).** In `nlNextToast`: first toast visible 1600ms, any toast shown while more are queued 1200ms; exit = add class `out` then remove after 160ms. CSS `.nl-toast.out { opacity: 0; transform: translate(-50%, 6px); transition: opacity 160ms var(--ease-out), transform 160ms var(--ease-out); }`.
3. **Confetti origin (LOW).** Record the last `pointerdown` clientX/Y on document (passive). `nlBurst` starts particles there if the tap was < 1.5s ago, else at (50%, 38%).
4. **Shimmer easing (LOW).** `nl-shimmer 1.2s ease-in-out infinite` → `1.4s linear infinite`.
5. **Tour overlay (LOW).** `.nl-tour` fades in (opacity 0 → 1, 200ms, var(--ease-out)); `.nl-tour-card` enters from `scale(0.97)` + opacity 0, 220ms var(--ease-out).
6. **Missed: streak pop.** When nlStreakCheck celebrates "streak", add class `nl-pop` to `.sk-now b` (if on screen) for 400ms: keyframe scale 1 → 1.18 → 1, 400ms var(--ease-out).

Reduced motion: items 1, 2 (transform part), 5 and 6 collapse to opacity-only or none under `prefers-reduced-motion: reduce`; confetti already skipped.

Verify: compile with tools/compile.py; feel-check tab switching (should feel instant), save a streak session twice (toasts brisk, confetti from the Save button, number pops), toggle reduce motion.
