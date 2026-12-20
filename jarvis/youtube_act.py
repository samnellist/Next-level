#!/usr/bin/env python3
"""Makes changes on the YouTube channel for the YouTube Jarvis, ONLY for things the boss has approved.

Every action needs --approval <id>: the id of an approval in Jarvis · YouTube whose status is
"approved". The worker must check that before running this (db_get approvals/<id>), and then mark
the approval done. Never run it for anything that isn't approved.

Actions:
  reply      --comment <comment_id> --text "..."            reply to a comment
  update     --video <video_id> [--title ..] [--description ..] [--tags a,b,c]
  thumbnail  --video <video_id> --file thumb.png|jpg          set a custom thumbnail (max 2 MB)

Needs YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN with the youtube.force-ssl permission.
Prints one JSON line with what it did.
"""
import argparse
import json
import mimetypes
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from youtube_read import DATA, access_token, get  # noqa: E402


def send(tok, method, url, body=None, data=None, ctype="application/json"):
    payload = data if data is not None else json.dumps(body).encode()
    req = urllib.request.Request(url, data=payload, method=method,
                                 headers={"Authorization": f"Bearer {tok}", "Content-Type": ctype})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        msg = json.loads(e.read() or b"{}").get("error", {}).get("message", str(e))
        if e.code == 403 and "insufficient" in msg.lower():
            msg += " (the YouTube connection is read-only: reconnect with the youtube.force-ssl permission)"
        sys.exit(json.dumps({"ok": False, "error": f"HTTP {e.code}: {msg}"}))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["reply", "update", "thumbnail"])
    ap.add_argument("--approval", required=True, help="id of the approved approval in Jarvis")
    ap.add_argument("--comment")
    ap.add_argument("--video")
    ap.add_argument("--text")
    ap.add_argument("--title")
    ap.add_argument("--description")
    ap.add_argument("--tags")
    ap.add_argument("--file")
    a = ap.parse_args()
    tok = access_token()

    if a.action == "reply":
        if not (a.comment and a.text):
            sys.exit("reply needs --comment and --text")
        r = send(tok, "POST", f"{DATA}/comments?part=snippet",
                 {"snippet": {"parentId": a.comment, "textOriginal": a.text[:9000]}})
        print(json.dumps({"ok": True, "approval": a.approval, "action": "reply", "reply_id": r.get("id")}))

    elif a.action == "update":
        if not a.video or not any([a.title, a.description, a.tags]):
            sys.exit("update needs --video and at least one of --title/--description/--tags")
        cur = get(tok, f"{DATA}/videos", {"part": "snippet", "id": a.video})
        if "error" in cur or not cur.get("items"):
            sys.exit(json.dumps({"ok": False, "error": cur.get("error", "video not found on this channel")}))
        sn = cur["items"][0]["snippet"]
        new = {"title": a.title or sn["title"], "description": a.description if a.description is not None else sn.get("description", ""),
               "categoryId": sn["categoryId"], "tags": [t.strip() for t in a.tags.split(",")] if a.tags else sn.get("tags", [])}
        if len(new["title"]) > 100:
            sys.exit("title is over YouTube's 100-character limit")
        send(tok, "PUT", f"{DATA}/videos?part=snippet", {"id": a.video, "snippet": new})
        print(json.dumps({"ok": True, "approval": a.approval, "action": "update", "video": a.video,
                          "changed": [k for k in ("title", "description", "tags") if getattr(a, k)]}))

    else:
        f = Path(a.file or "")
        if not (a.video and f.is_file()):
            sys.exit("thumbnail needs --video and an existing --file")
        if f.stat().st_size > 2 * 1024 * 1024:
            sys.exit("thumbnail is over YouTube's 2 MB limit")
        ctype = mimetypes.guess_type(f.name)[0] or "image/png"
        send(tok, "POST", f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={a.video}",
             data=f.read_bytes(), ctype=ctype)
        print(json.dumps({"ok": True, "approval": a.approval, "action": "thumbnail", "video": a.video}))


if __name__ == "__main__":
    main()
