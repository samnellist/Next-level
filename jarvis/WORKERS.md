# Jarvis workers

There are two Jarvises, both Claude artifacts, each with its own workers, jobs board and approvals:

| Jarvis | Link | Slug | Page file |
|---|---|---|---|
| Next Level | https://claude.ai/artifact/RTvXKX8uBim5MogEoKTQw4 | `c61da682-34ec-47af-b583-e3ebc5be912b` | `jarvis/nextlevel.html` |
| YouTube | https://claude.ai/artifact/KkQ8xJhwCHaedLUFhYiZh6 | `97d3bc9b-d471-4a42-98d8-20b420e27ded` | `jarvis/youtube.html` |

Both pages are built from `jarvis/template.html` by `python3 jarvis/build.py` (run it from `jarvis/`).
Edit the template or the per-Jarvis settings in `build.py`, rebuild, then publish each page with the
claude-artifacts `publish_files` tool (`as: index.html`, with the matching slug).

A worker writes to the Jarvis it belongs to: Next Level workers to the Next Level slug, YouTube
workers to the YouTube slug. Each has its own Planner.

Each worker is a Claude Code session that does one job, then writes its report into the
artifact's database with the claude-artifacts `db_write` tool. Jarvis (the chat in the page)
reads those reports and the jobs board.

## How a worker run goes

1. Read the jobs board: `db_list` collection `tasks`. Pick up open jobs (`done: false`) whose
   `owner` is your worker id.
2. Do your job (below) and each queued job.
3. Write your report with `db_write` op `set` (with `ifVersion` from `db_get`) to `workers/<id>`:

```json
{
  "status": "ok | warn | bad | blocked | idle",
  "summary": "One or two plain sentences for the boss.",
  "metrics": [{"label": "Views (7d)", "value": "12.4k"}],
  "findings": [{"severity": "high | medium | low | \"\"", "title": "Short title", "detail": "What and why"}],
  "needs": ["Things only the boss can do, in plain words"],
  "updatedAt": 1797536600000
}
```

   `updatedAt` is milliseconds since 1970 (`date +%s%3N`). At most 3 metrics, 8 findings.
4. Mark each finished job: `db_write` op `update` on `tasks/<id>` with
   `{"done": true, "doneAt": <ms>, "result": "one line on what you did"}`.
5. Never invent numbers. If you can't get data, set `status: "blocked"` and say what's missing.

## The workers

Golden rule: anything that goes public, spends money or changes the live app needs the boss's OK.
Ask for it by writing to `approvals/<new id>`:
`{"from": "<worker id>", "title": "...", "detail": "...", "status": "pending", "createdAt": <ms>}`.
The boss taps Approve or Reject in Jarvis HQ, which sets `status` to `approved` or `rejected`.

### Next Level (the app)
| id | Name | Job | Runs | Needs |
|---|---|---|---|---|
| `finance` | Finance | Money in, trials to paid, cancellations, costs, profit | Daily | PayPal connected (plan IDs in the app) + list of costs |
| `users` | Users | Sign-ups, active users, who comes back, what they use | Daily | Firebase read access for Jarvis |
| `support` | Support | Help tickets (Firebase `helpTickets`), drafts replies (approval), spots repeat questions | Every few hours | Firebase read access for Jarvis |
| `bughunter` | Bug hunter | Opens every page (index, the 5 sport apps, admin, support, privacy, terms) in a headless browser, never signing in, and reads the code for anything broken | Daily | Nothing |
| `builder` | Builder | Fixes bugs and builds approved features on a branch; asks approval before merge | On demand | Nothing |
| `product` | Product | Reads feedback and usage, suggests what to build next, keeps the roadmap | Weekly | Users + Support running |
| `adscout` | Ad scout (Advertising) | What's working in sports/fitness reels and ads on Instagram and TikTok right now (formats, hooks, sounds), and what rival sports apps advertise (web search, Meta Ad Library pages) | Weekly (Mondays) | Nothing |
| `adwriter` | Ad writer (Advertising) | The week's posts: 3-5 reel scripts (made from screen recordings of the app), captions, hashtags and ad text, each hook scored out of 10 and fixed. Each is an approval; the boss posts them | Weekly (Mondays) | Nothing |
| `adanalyst` | Ad analyst (Advertising) | Sign-ups per day around each post or ad (jobs "Posted: ..."), against the usual daily sign-ups; which posts worked | Daily | Optional: Instagram/Meta access for reach and cost per click |
| `growth` | Growth | Weekly: tries the app as a brand-new visitor (never signing up), checks rival sports apps, and gives the top 3 changes to win more sign-ups and paying users, each with why and how big a job. Each one is an approval; Builder makes the approved ones | Weekly (Wednesdays) | Nothing |

### YouTube (What Would Happen If)
Production line: `scout` → `script` → `hooks` → `video` → `publisher` → `analyst`, and the analyst's
rules feed back to `scout` and `script`.

| id | Name | Job | Runs | Needs |
|---|---|---|---|---|
| `scout` | Trend scout | Finds topics, watches rival channels, keeps the idea bank | Daily | Web search; YouTube API key for rivals |
| `script` | Scriptwriter | Writes scripts in the channel style using the analyst's rules | On demand | Nothing |
| `hooks` | Hook checker | Scores and fixes the first 2 seconds; after posting checks 3-second hold | Each video | YouTube Analytics for after-posting |
| `video` | Video maker | Builds the Short with the `wwhi-shorts` skill | On demand | Nothing |
| `publisher` | Publisher | Titles, descriptions, hashtags, posting times, content calendar; uploads with approval | Each video | YouTube upload access |
| `analyst` | Analyst | Ranks videos, explains why winners won, writes "do more of this" rules | Daily | YouTube Data + Analytics |
| `community` | Community | Drafts comment replies (approval), finds ideas in comments, flags spam | Daily | YouTube access |

### You
| id | Name | Job | Runs | Needs |
|---|---|---|---|---|
| `planner` | Planner | The boss's daily plan and the morning brief | Daily | Google Calendar (optional) |

## Reading Firebase (Users, Support, Product, Finance)

`python3 jarvis/firebase_read.py` signs in as Jarvis's own Firebase login and prints a JSON
summary: user counts (total, new today / 7 / 30 days, by sport and role), teams, plans by
status (trial, active, free access, trials ending soon), open help tickets (with the last
replies and how long they've waited) and open reports. It needs `JARVIS_FIREBASE_EMAIL` and
`JARVIS_FIREBASE_PASSWORD`, which the owner sets in the Claude environment settings. If they
aren't set, the script says so: leave those workers' reports as they are.

The Firestore rules give that login read-only access to profiles, teams, plans, tickets and
reports only. Jarvis can't reply to tickets itself: Support puts each draft reply in an
approval (`approvals/<id>`, title "Reply to <username>", detail = the draft) and the boss
sends it from the admin app.

## Reading YouTube (Analyst, Hook checker, Community, Planner)

`python3 jarvis/youtube_read.py > /tmp/youtube.json` signs in with the channel owner's
read-only Google connection (`YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` in the
Claude environment settings) and prints: channel totals, the last 28 days (views, watch time,
average % viewed, subscribers gained/lost, likes, comments, shares), the recent Shorts with
per-video stats, `vs_usual` (views divided by the channel median), retention points for the
newest few (share of viewers still watching at the start, 10%, 25%, 50%, 75% and end), and the
latest comments. Watch-time stats lag 2-3 days behind views. It can't upload, reply or change
anything: Community drafts replies as approvals and the boss posts them.

It also gives Studio-style breakdowns for the 28 days: `traffic_sources` (SHORTS = the Shorts
feed), `audience_age_gender`, `top_countries`, `devices` and `by_day`. Not available to apps:
the Shorts "viewed vs swiped away" rate, impressions and click-through rate (the boss can share
Studio screenshots of those).

**Making changes** (`jarvis/youtube_act.py`): post a comment reply, update a title/description/
tags, or set a custom thumbnail. Only for an approval whose status is "approved": `db_get` it
first, pass its id as `--approval`, then set the approval's `done: true` and `result`. Never act on
anything pending, rejected or not in an approval. Uploads stay with the boss (Google keeps
videos uploaded by unverified apps private).

If it says the connection expired ("invalid_grant"), put a "Reconnect YouTube" item in the
Planner's needs: the boss gets a new refresh token from the OAuth Playground (pick the What
Would Happen If channel) and replaces `YT_REFRESH_TOKEN`.

## YouTube growth playbook

From a "break the 1,000-views flatline" breakdown the boss shared. YouTube workers follow it:

1. **Warm up a new channel**: 3-7 days of watching, liking and commenting in the niche before posting (Planner raises it only if the channel is new).
2. **Vary ideas, double down on winners**: `analyst` flags any Short beating the channel's median views; `scout` proposes more in that style plus fresh angles.
3. **Study viral Shorts** (YouTube and TikTok): `scout` notes why each stopped the scroll (hook, captions, length, pacing).
4. **First 3-4 seconds decide everything**: no intro. Open on a scroll-stopper: loud sound, arrow, bold caption, meme or shocking fact. `hooks` scores against this; `script` and `video` build it in.
5. **Engagement**: a natural, subtle subscribe ask (`script`), the comment end card (`video`), replies with approval (`community`), subscribers gained per Short (`analyst`).
6. **Trending sound**: can only be added in the YouTube app, so `publisher` names one per Short in the upload checklist, quiet under the voice.
7. **Custom thumbnail** for every Short: `video` renders one (Max, bold caption, arrow); `publisher` includes it.
8. **Consistency with gaps**: 2 Shorts a day (the boss's choice), spaced out: around 12:00 and 18:00 UK time, since most viewers are in the UK. Never upload in batches.

### Two batches a week (2 Shorts a day)
- **Sunday: 8 Shorts** for Monday to Thursday.
- **Wednesday: 6 Shorts** for Friday to Sunday.

The boss asks Claude in a Claude Code chat to "make this batch from Jarvis" (Sunday's 8 or Wednesday's 6):
1. Read Jarvis · YouTube: the analyst's rules, scout's idea bank and hook scores, and the playbook.
2. Pick the topics (mix: body, whole planet, sport stars vs animals; nothing repeated from the last 4 weeks).
3. Write the scripts (30-35 s: scroll-stopper first line, wow fact by second 4, subscribe line, comment question, last line loops into the first) and put each in Jarvis as an approval from "script" (title = the topic, detail = the full script).
4. Build the approved ones with the wwhi-shorts skill (with a custom thumbnail), and give each a posting slot: 2 a day at about 12:00 and 18:00 UK, covering exactly the batch's days.
5. The boss uploads them; the analyst checks them on the next runs.

## The app

Next Level Sport (nextleveluk.netlify.app) is the files at the repo root: `index.html` (sports
picker), one app per sport (`rugby.html`, `football.html`, `hockey.html`, `cricket.html`,
`golf.html`), `admin.html` (admin app), `support.html`, `privacy.html`, `terms.html`, `sw.js`
(offline cache) and the icons/manifests. Accounts and data use Firebase (project
`next-level-75393`). Payments use PayPal; the `PAYPAL` settings in each sport app are empty,
so the paywall is off. The site is uploaded to Netlify by hand.

Prices: one sport £4.99/month or £39.99/year; All Sports £14.99/£99.99; Coach team (one sport) £20/£200; Club (coach every sport) £60/£600;
every plan starts with a 1-month free trial.

## Still to set up

- **PayPal**: a PayPal Business account (adult owner), 8 subscription plans at the prices above,
  and the client ID and plan IDs filled into `PAYPAL` in each sport app. Unlocks `finance`.
- **Firebase read access for Jarvis**: a service account key, saved as a secure credential, never
  in the repo. Unlocks `users`, `support`, `product`.
- **Firebase security rules**: `firestore.rules` in the repo (with a placeholder instead of the admin setup code, because the repo is public). Published in the Firebase console.
- **YouTube access**: a Google Cloud project with YouTube Data API v3 and YouTube Analytics API.
  Unlocks `analyst`, `community`, `publisher` uploads, `hooks` (after posting).
