#!/usr/bin/env python3
"""Read-only Firebase summary for the Jarvis workers (Users, Support, Product, Finance).

Signs in as Jarvis's own Firebase login and prints one JSON summary to stdout.
The Firestore rules let that login read profiles, teams, plans, help tickets and
reports, and nothing else (never anyone's private logs), and it can't change anything.

Needs two environment variables, set by the owner in the Claude environment
settings (never in this repo or a chat):
  JARVIS_FIREBASE_EMAIL     e.g. jarvis@nextleveluk.app
  JARVIS_FIREBASE_PASSWORD

Usage:  python3 jarvis/firebase_read.py > /tmp/firebase-summary.json
For tests against the Firebase emulators, set FIREBASE_AUTH_EMULATOR_HOST,
FIRESTORE_EMULATOR_HOST and JARVIS_FIREBASE_PROJECT.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter

PROJECT = os.environ.get("JARVIS_FIREBASE_PROJECT", "next-level-75393")
# The app's public web API key (it's in every page of the app; not a secret).
API_KEY = "AIzaSyDBxWSu4RMjYC_EQsDvHPepJXtfhiAIQII"
SPORTS = ["rugby", "football", "hockey", "cricket", "golf"]
DAY_MS = 86_400_000


def _post(url, body):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def sign_in(email, password):
    host = os.environ.get("FIREBASE_AUTH_EMULATOR_HOST")
    base = f"http://{host}/identitytoolkit.googleapis.com" if host else "https://identitytoolkit.googleapis.com"
    try:
        data = _post(f"{base}/v1/accounts:signInWithPassword?key={API_KEY}",
                     {"email": email, "password": password, "returnSecureToken": True})
    except urllib.error.HTTPError as e:
        reason = json.loads(e.read() or b"{}").get("error", {}).get("message", str(e))
        sys.exit(f"Jarvis couldn't sign in to Firebase: {reason}")
    return data["idToken"]


def _value(v):
    """Turn a Firestore REST value into plain Python."""
    if "nullValue" in v:
        return None
    for k in ("stringValue", "booleanValue", "doubleValue"):
        if k in v:
            return v[k]
    if "integerValue" in v:
        return int(v["integerValue"])
    if "timestampValue" in v:
        return v["timestampValue"]
    if "arrayValue" in v:
        return [_value(x) for x in v["arrayValue"].get("values", [])]
    if "mapValue" in v:
        return {k: _value(x) for k, x in v["mapValue"].get("fields", {}).items()}
    return None


def list_collection(token, name):
    host = os.environ.get("FIRESTORE_EMULATOR_HOST")
    base = f"http://{host}" if host else "https://firestore.googleapis.com"
    url = f"{base}/v1/projects/{PROJECT}/databases/(default)/documents/{name}"
    docs, page = [], None
    while True:
        q = {"pageSize": 300}
        if page:
            q["pageToken"] = page
        req = urllib.request.Request(f"{url}?{urllib.parse.urlencode(q)}", headers={"Authorization": f"Bearer {token}"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                data = json.load(r)
        except urllib.error.HTTPError as e:
            return {"error": f"{name}: HTTP {e.code} (check the Firestore rules give Jarvis read access)"}
        for d in data.get("documents", []):
            row = {k: _value(v) for k, v in d.get("fields", {}).items()}
            row["id"] = d["name"].rsplit("/", 1)[-1]
            docs.append(row)
        page = data.get("nextPageToken")
        if not page:
            return docs


def regs_of(p):
    """What each account signed up for: {"football": ["player", "coach"], ...}."""
    regs = p.get("registrations") or {}
    if regs:
        return regs
    return {k: [v] for k, v in (p.get("roles") or {}).items()}


def summarise(token):
    now = int(time.time() * 1000)
    out = {"generatedAt": now}
    cols = {c: list_collection(token, c) for c in ["publicProfiles", "teams", "subscriptions", "helpTickets", "reports"]}
    errors = [v["error"] for v in cols.values() if isinstance(v, dict)]
    if errors:
        out["errors"] = errors
    get = lambda c: cols[c] if isinstance(cols[c], list) else []

    profiles = get("publicProfiles")
    joined = [p.get("joinedAt") for p in profiles if isinstance(p.get("joinedAt"), (int, float))]
    by_sport = {s: Counter() for s in SPORTS}
    for p in profiles:
        for sport, roles in regs_of(p).items():
            for role in roles or []:
                by_sport.setdefault(sport, Counter())[role] += 1
    out["users"] = {
        "total": len(profiles),
        "new_today": sum(j > now - DAY_MS for j in joined),
        "new_7d": sum(j > now - 7 * DAY_MS for j in joined),
        "new_30d": sum(j > now - 30 * DAY_MS for j in joined),
        "by_sport": {s: dict(c) for s, c in by_sport.items() if c},
        "joined_by_day_30d": dict(sorted(Counter(
            time.strftime("%Y-%m-%d", time.gmtime(j / 1000)) for j in joined if j > now - 30 * DAY_MS).items())),
        "note": "Counts accounts by sign-up date (UTC days). The app doesn't record last-active times yet.",
    }

    teams = get("teams")
    out["teams"] = {
        "total": len(teams),
        "verified": sum(1 for t in teams if t.get("verified")),
        "players_in_teams": sum(len(t.get("members") or []) for t in teams),
        "by_sport": dict(Counter(t.get("sport") for t in teams)),
    }

    subs = get("subscriptions")
    live = [s for s in subs if s.get("status") in ("trial", "active")]
    out["plans"] = {
        "live_total": len(live),
        "by_plan_and_status": dict(Counter(f"{s.get('plan')}:{s.get('status')}" for s in subs)),
        "free_access": sum(1 for s in subs if s.get("free")),
        "paying": sum(1 for s in live if s.get("status") == "active" and not s.get("free")),
        "trials_ending_7d": sum(1 for s in subs if s.get("status") == "trial"
                                and now < (s.get("trialEnds") or 0) < now + 7 * DAY_MS),
    }

    tickets = get("helpTickets")
    open_t = sorted((t for t in tickets if t.get("status") == "open"), key=lambda t: t.get("updatedAt") or 0)
    out["help"] = {
        "open": len(open_t),
        "answered": sum(1 for t in tickets if t.get("status") == "answered"),
        "closed": sum(1 for t in tickets if t.get("status") == "closed"),
        "open_tickets": [{
            "id": t["id"], "username": t.get("username"), "sport": t.get("sport"),
            "message": (t.get("message") or "")[:500],
            "replies": [{"from": r.get("from"), "text": (r.get("text") or "")[:300]} for r in (t.get("replies") or [])][-4:],
            "waiting_hours": round((now - (t.get("updatedAt") or now)) / 3_600_000, 1),
        } for t in open_t[:20]],
    }

    reports = get("reports")
    open_r = [r for r in reports if r.get("status") == "open"]
    out["reports"] = {
        "open": len(open_r),
        "open_reports": [{k: r.get(k) for k in ("id", "sport", "reason", "coachName", "teamName", "createdAt")} for r in open_r[:20]],
    }
    return out


def main():
    email = os.environ.get("JARVIS_FIREBASE_EMAIL")
    password = os.environ.get("JARVIS_FIREBASE_PASSWORD")
    if not email or not password:
        sys.exit("JARVIS_FIREBASE_EMAIL and JARVIS_FIREBASE_PASSWORD aren't set in this environment.")
    print(json.dumps(summarise(sign_in(email, password)), indent=1, default=str))


if __name__ == "__main__":
    main()
