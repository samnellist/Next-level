#!/usr/bin/env python3
"""Read-only YouTube summary for the YouTube Jarvis workers (Analyst, Hook checker, Community).

Uses the channel owner's read-only Google sign-in (scopes: youtube.readonly and
yt-analytics.readonly) and prints one JSON summary to stdout: channel totals, the last
28 days (with traffic sources, age/gender, countries, devices and day by day), the latest comments, and recent Shorts with views, watch time, average % viewed, subscribers gained,
likes, comments and shares, plus a retention curve for the newest few.

Needs, set by the owner in the Claude environment settings (never in this repo or a chat):
  YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN

Usage:  python3 jarvis/youtube_read.py [--days 28] [--videos 30] > /tmp/youtube.json
It can't upload, edit or delete anything.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

TOKEN_URL = "https://oauth2.googleapis.com/token"
DATA = "https://www.googleapis.com/youtube/v3"
ANALYTICS = "https://youtubeanalytics.googleapis.com/v2/reports"


def access_token():
    need = ["YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"]
    missing = [n for n in need if not os.environ.get(n)]
    if missing:
        sys.exit(f"Not set in this environment: {', '.join(missing)}")
    body = urllib.parse.urlencode({
        "client_id": os.environ["YT_CLIENT_ID"],
        "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"],
        "grant_type": "refresh_token",
    }).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(TOKEN_URL, data=body), timeout=30) as r:
            return json.load(r)["access_token"]
    except urllib.error.HTTPError as e:
        err = json.loads(e.read() or b"{}")
        reason = err.get("error_description") or err.get("error") or str(e)
        if err.get("error") == "invalid_grant":
            reason += " (the YouTube connection has expired or been removed: reconnect it in the OAuth Playground and update YT_REFRESH_TOKEN)"
        sys.exit(f"YouTube sign-in failed: {reason}")


def get(token, url, params):
    req = urllib.request.Request(f"{url}?{urllib.parse.urlencode(params)}", headers={"Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        msg = json.loads(e.read() or b"{}").get("error", {}).get("message", str(e))
        return {"error": f"HTTP {e.code}: {msg}"}


def seconds(iso):
    """ISO 8601 duration (PT1M5S) -> seconds."""
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m:
        return None
    d, h, mi, s = (int(x or 0) for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s


def rows(report):
    if "error" in report:
        return []
    cols = [c["name"] for c in report.get("columnHeaders", [])]
    return [dict(zip(cols, r)) for r in report.get("rows", [])]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=28)
    ap.add_argument("--videos", type=int, default=30)
    ap.add_argument("--retention", type=int, default=5, help="retention curves for the newest N videos")
    a = ap.parse_args()
    tok = access_token()
    today = dt.date.today()
    start = today - dt.timedelta(days=a.days)
    out = {"generatedAt": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "period": f"{start}..{today}", "errors": []}

    ch = get(tok, f"{DATA}/channels", {"part": "snippet,statistics,contentDetails", "mine": "true"})
    if "error" in ch or not ch.get("items"):
        sys.exit(f"Couldn't read the channel: {ch.get('error', 'no channel on this Google account')}")
    c = ch["items"][0]
    st = c.get("statistics", {})
    out["channel"] = {
        "title": c["snippet"].get("title"),
        "subscribers": int(st["subscriberCount"]) if "subscriberCount" in st else None,
        "total_views": int(st.get("viewCount", 0)),
        "videos": int(st.get("videoCount", 0)),
    }
    uploads = c["contentDetails"]["relatedPlaylists"]["uploads"]

    # Recent uploads
    ids, page = [], None
    while len(ids) < a.videos:
        p = {"part": "contentDetails", "playlistId": uploads, "maxResults": 50}
        if page:
            p["pageToken"] = page
        pl = get(tok, f"{DATA}/playlistItems", p)
        if "error" in pl:
            out["errors"].append(f"uploads: {pl['error']}")
            break
        ids += [i["contentDetails"]["videoId"] for i in pl.get("items", [])]
        page = pl.get("nextPageToken")
        if not page:
            break
    ids = ids[: a.videos]
    videos = {}
    for i in range(0, len(ids), 50):
        vd = get(tok, f"{DATA}/videos", {"part": "snippet,contentDetails,statistics,status", "id": ",".join(ids[i:i + 50])})
        for v in vd.get("items", []):
            s = v.get("statistics", {})
            status = v.get("status", {})
            videos[v["id"]] = {
                "status": ("scheduled" if status.get("publishAt") and status.get("privacyStatus") == "private"
                           else status.get("privacyStatus")),
                "goes_live": (status.get("publishAt") or "")[:16].replace("T", " ") or None,
                "id": v["id"], "title": v["snippet"]["title"], "published": v["snippet"]["publishedAt"][:10],
                "length_s": seconds(v["contentDetails"].get("duration")),
                "views": int(s.get("viewCount", 0)), "likes": int(s.get("likeCount", 0)),
                "comments": int(s.get("commentCount", 0)),
            }

    # Channel totals for the period
    tot = rows(get(tok, ANALYTICS, {
        "ids": "channel==MINE", "startDate": str(start), "endDate": str(today),
        "metrics": "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,subscribersLost,likes,comments,shares",
    }))
    out["last_period"] = tot[0] if tot else None

    # Studio-style breakdowns for the period
    def breakdown(dim, metrics, sort=None, n=None):
        p = {"ids": "channel==MINE", "startDate": str(start), "endDate": str(today), "dimensions": dim, "metrics": metrics}
        if sort:
            p["sort"] = sort
        if n:
            p["maxResults"] = n
        r = get(tok, ANALYTICS, p)
        if "error" in r:
            out["errors"].append(f"{dim}: {r['error']}")
        return rows(r)
    out["traffic_sources"] = breakdown("insightTrafficSourceType", "views,estimatedMinutesWatched", "-views")
    out["audience_age_gender"] = breakdown("ageGroup,gender", "viewerPercentage")
    out["top_countries"] = breakdown("country", "views,averageViewPercentage", "-views", 10)
    out["devices"] = breakdown("deviceType", "views", "-views")
    out["by_day"] = breakdown("day", "views,subscribersGained,subscribersLost,likes", "day")

    # Per-video analytics, lifetime of each video
    per = get(tok, ANALYTICS, {
        "ids": "channel==MINE", "startDate": "2005-01-01", "endDate": str(today), "dimensions": "video",
        "metrics": "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,likes,comments,shares",
        "filters": "video==" + ",".join(ids) if ids else "", "maxResults": 200, "sort": "-views",
    }) if ids else {"rows": []}
    if "error" in per:
        out["errors"].append(f"per-video analytics: {per['error']}")
    for r in rows(per):
        v = videos.get(r.pop("video"))
        if v:
            v.update({
                "avg_view_s": r.get("averageViewDuration"), "avg_pct_viewed": r.get("averageViewPercentage"),
                "subs_gained": r.get("subscribersGained"), "shares": r.get("shares"),
                "minutes_watched": r.get("estimatedMinutesWatched"),
            })

    # Retention curves for the newest few (what share of viewers is still watching at each point)
    for vid in ids[: a.retention]:
        rr = rows(get(tok, ANALYTICS, {
            "ids": "channel==MINE", "startDate": "2005-01-01", "endDate": str(today),
            "dimensions": "elapsedVideoTimeRatio", "metrics": "audienceWatchRatio", "filters": f"video=={vid}",
        }))
        if rr and vid in videos:
            curve = {round(float(r["elapsedVideoTimeRatio"]), 2): round(float(r["audienceWatchRatio"]), 3) for r in rr}
            pick = lambda x: curve.get(x) or curve.get(min(curve, key=lambda k: abs(k - x)))
            videos[vid]["retention"] = {"at_start": pick(0.0), "at_10pct": pick(0.1), "at_25pct": pick(0.25),
                                        "at_50pct": pick(0.5), "at_75pct": pick(0.75), "at_end": pick(1.0)}

    # Latest comments across the channel (for Community to draft replies; Jarvis never posts)
    cm = get(tok, f"{DATA}/commentThreads", {"part": "snippet", "allThreadsRelatedToChannelId": c["id"],
                                            "maxResults": 20, "order": "time", "textFormat": "plainText"})
    if "error" in cm:
        out["errors"].append(f"comments: {cm['error']}")
    out["recent_comments"] = [{
        "comment_id": t["snippet"]["topLevelComment"]["id"],
        "video_id": t["snippet"].get("videoId"),
        "video": videos.get(t["snippet"].get("videoId"), {}).get("title"),
        "author": t["snippet"]["topLevelComment"]["snippet"].get("authorDisplayName"),
        "text": (t["snippet"]["topLevelComment"]["snippet"].get("textDisplay") or "")[:400],
        "when": t["snippet"]["topLevelComment"]["snippet"].get("publishedAt", "")[:10],
        "replies": t["snippet"].get("totalReplyCount", 0),
    } for t in cm.get("items", [])]

    vids = [videos[i] for i in ids if i in videos]
    live = [v for v in vids if v.get("status") == "public"]
    views = sorted(v["views"] for v in live)
    median = views[len(views) // 2] if views else 0
    for v in vids:
        v["vs_usual"] = round(v["views"] / median, 2) if median and v.get("status") == "public" else None
    out["channel_median_views"] = median
    out["videos"] = vids
    out["note"] = ("avg_pct_viewed can go over 100 on Shorts (people re-watch). retention values are the share of "
                   "viewers still watching at that point (1.0 = everyone). The Shorts 'viewed vs swiped away' figure "
                   "isn't available through Google's API. Shorts with status 'scheduled' or 'private' aren't out yet: ignore their 0 views (goes_live is the scheduled time, UTC).")
    if not out["errors"]:
        del out["errors"]
    print(json.dumps(out, indent=1, default=str))


if __name__ == "__main__":
    main()
