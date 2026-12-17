# Jarvis workers

Jarvis HQ is a Claude artifact: https://claude.ai/artifact/RTvXKX8uBim5MogEoKTQw4
Artifact slug: `c61da682-34ec-47af-b583-e3ebc5be912b`
Page source: `jarvis/index.html` (publish it with the claude-artifacts `publish_files` tool, `as: index.html`).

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

| id | Name | Job | Needs |
|---|---|---|---|
| `finance` | Finance | Revenue, subscriptions, costs (hosting, AI). | Stripe account + key |
| `problems` | Problems | Scan `Index.html` for bugs, read help inbox messages, fix small bugs on a branch. | Nothing for code scans; database for help inbox |
| `people` | People count | Sign-ups, daily/weekly active users, most-used sports and pages. | App database with accounts |
| `promo` | App content | Turn new app features into post and Short ideas. | Nothing |
| `video` | Video maker | Make Shorts with the `wwhi-shorts` skill for topics queued on the board. | Nothing |
| `hooks` | Hook checker | Score hooks before posting (first 2 seconds: question, stakes, picture). After posting, check 3-second hold and average view % per video. | YouTube Analytics access for the after-posting part |
| `analyst` | Analyst | Rank recent videos by views, retention and subs gained; explain why winners won; write "do more of this" rules for Video maker. | YouTube Data + Analytics API access |
| `comments` | Comments | Read new comments, draft replies, put drafts on the board for approval. Never post without approval. | YouTube Data API access (OAuth) |

## Still to set up

- **YouTube access**: a Google Cloud project with YouTube Data API v3 and YouTube Analytics API,
  OAuth signed in with the channel's account. Unlocks `analyst`, `hooks` (after posting), `comments`.
- **App database**: move Next Level's saving from browser storage to Supabase with logins.
  Unlocks `people`, the help inbox for `problems`, and a real admin view.
- **Payments**: Stripe Checkout in place of the home-made card form. Unlocks `finance`.
- **Schedule**: a daily scheduled Claude Code session that runs every worker in turn.
