---
name: next-level-analysis
description: Design, check and improve the sport analysis in Sam's Next Level apps, including stats, ratings, verdicts, tips, drills, comparisons and progress for cricket, football, rugby, hockey and golf. Use when adding or changing a stat, target, tip or chart, when a verdict looks wrong, or when asked what a player's numbers mean.
---

# Next Level: sport analysis

The promise is "know what to work on". So every number must be right, be fair to that player, and end in one thing to do.

## Check it first

`node scripts/audit.js <folder with the source files> [sport] [--table]`

It runs the app's own code and reports sums that can't work, stats judged the wrong way round, missing drills, and crashes on empty logs. `--table` prints every metric, target and count rule. Run it before and after any change. It doesn't know sport: whether a target is sensible is for you to judge below.

**Found on 29 December 2026 and not fixed, because Sam hasn't asked for app changes:**

1. Football and hockey: more *shots off target* shows as "better" than your average.
2. Hockey: more *poor penalty corner injections* shows as "better".
3. Cricket: 4.3 overs means 4 overs and 3 balls, but the sums treat it as 4.3. Economy comes out too high (6.28 rather than 6.00 for 27 off 27 balls), and spells add up wrong.
4. Cricket *catches taken* and rugby *high balls taken* never show as better, however many there are.
5. Football and hockey cards, and football errors leading to a goal, are counted over every log, so one bad game is mentioned for ever.
6. Golf targets don't change with ability: 55% of greens in regulation is "good", which is about scratch level, so nearly every club golfer is told to work on it.

Check whether they still stand before repeating them.

## Rules for any stat or verdict

1. **A rate needs both halves.** Made and missed, not just made. If only one half is logged, show the count and don't judge.
2. **Enough to go on.** Below the minimum number of attempts, say "early days" and give no red. One match proves nothing about a player; young players vary a lot from game to game.
3. **Compare with themselves first**: last 5 logs against the 5 before. Then with a target for their level. Never with professionals.
4. **Targets depend on age, level and position.** If there isn't good evidence for one, call it the app's target, not a fact.
5. **Add up first, then divide.** Total runs over total balls, never the average of each match's rate.
6. **Blank is not zero.** An empty box must never look perfect or terrible.
7. **Recent form fades.** Cards, mistakes and good spells count over the last 5 matches, not for ever.
8. **At most three things**: one to be proud of, one to work on, one to try this week. More than that and nobody does any of them.
9. **Say what they control.** "Two more accurate passes a half", not "win more".

## Writing a verdict

Number, what it means, what to do. "You held 6 of 9 catches. Most drops came late in the match. Try 20 high catches at the end of training, when you're tired." Kind, exact, no blame, no "poor" or "bad". Never comment on a young player's body or weight.

Every drill has a set-up, a number to beat and a time: "10 throws at one stump from 15 metres; beat 3 hits; 5 minutes."

## What matters in each sport

| Sport | Look at together | Worth adding if Sam wants more |
|---|---|---|
| **Cricket** | Batting: dot ball % with boundary %, and balls faced per dismissal. Bowling: dot ball % with wides, before wickets | How out (bowled, caught, lbw). Overs entered as overs and balls. Junior fast bowling limits as a warning |
| **Football** | By position. Defenders: duels with fouls. Midfield: passes completed with possession lost. Forwards: shots on target with chances missed | Recoveries and passes *per 90 minutes*, since playing time varies |
| **Rugby** | Tackle % with missed tackles, metres per carry, turnovers won against conceded, penalties | Which side the missed tackle was on. Research on match winners points to kicking, metres made, clean breaks and fewer turnovers; more carries alone doesn't |
| **Hockey** | Circle entries, then shots per entry, then goals per shot: shows where attacks stop. Penalty corners won and scored | Left and right side tackles; reverse-stick tackles |
| **Golf** | Greens hit with up-and-downs; three-putts with putts per hole; penalties and doubles, the quickest shots to save | Targets by handicap (below); first putt distance |

**Golf by handicap** (Shot Scope figures reported by Golf Monthly; the greens numbers came from a badly formatted table, so check the page before putting them in the app):

| Handicap | 0 | 5 | 10 | 15 | 20 | 25 |
|---|---|---|---|---|---|---|
| Greens in regulation | 59% | 41% | 32% | 21% | 14% | 9% |
| Up and down | 54% | 47% | 39% | 34% | 31% | 25% |

Sources: golfmonthly.com/features/how-many-greens-in-regulation-5-10-and-15-handicap-golfers and golfmonthly.com/features/short-game-2026-amateur-data

**Junior fast bowling limits, 2025 revision, overs a spell / a day:** 11 and under 4 / 8; 12 to 13 5 / 10; 14 to 15 5 / 12; 16 to 17 6 / 15; 18 to 19 7 / 18. This is a safety rule: check the current ECB Recreational Cricket Safety Regulations each season before using it.

## Injury, food and sleep

General, safe advice only. Pain that lasts or gets worse, any head knock, dizziness or chest pain: stop and see a professional. For head knocks in the UK: "if in doubt, sit them out". No calorie cutting or weight targets for under-18s.

## Adding a stat

Write these down before any code: the question it answers for the player, the two numbers logged and where the tap goes in the live tally, which positions see it, whether higher is better, the minimum attempts, the target and its source, the good and work-on messages, and two drills. Then make the change with `next-level-build` and add its key to the better/worse list (`statDirection`), which is where faults 1, 2 and 4 come from.
