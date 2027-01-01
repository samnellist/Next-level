"""YouTube helper for the office workers. Needs `requests` (it is in /tmp/wwhi-venv).

  python office/yt.py slots HTH                 booked videos and the free slots in the next batch (read only)
  python office/yt.py book card.json            book ONE approved board card (see office/GUIDE.md)

A card is the board document saved as JSON, plus "mp4" and "thumb" paths on this machine."""
import sys, os, json, datetime as dt
from zoneinfo import ZoneInfo
import requests

UK = ZoneInfo('Europe/London')
CH = {'WWHI': ('YT_REFRESH_TOKEN', 'What Would Happen If', '27'),
      'HTG': ('HTG_REFRESH_TOKEN', 'The how to guide', '26'),
      'HTH': ('HH_REFRESH_TOKEN', 'Head To Head', '27'),
      'ITT': ('ITT_REFRESH_TOKEN', None, '1')}   # None: the channel's exact name goes here once Sam has confirmed it
API = 'https://www.googleapis.com/youtube/v3/'
UP = 'https://www.googleapis.com/upload/youtube/v3/'


def login(code):
    env, title, _ = CH[code]
    if not os.environ.get(env): sys.exit(f'{code}: not connected to YouTube yet (no {env})')
    r = requests.post('https://oauth2.googleapis.com/token', timeout=30, data=dict(
        client_id=os.environ['YT_CLIENT_ID'], client_secret=os.environ['YT_CLIENT_SECRET'],
        refresh_token=os.environ[env], grant_type='refresh_token')).json()
    if 'access_token' not in r: sys.exit(f'{code}: login failed ({r.get("error")}). Sam needs to reconnect it.')
    H = {'Authorization': 'Bearer ' + r['access_token']}
    c = get('channels', H, part='snippet,contentDetails', mine='true')['items'][0]
    if title is None: sys.exit(f"{code}: the key belongs to {c['snippet']['title']!r}. Ask Sam if that is the right channel, then put the name in CH.")
    if c['snippet']['title'].strip().lower() != title.lower():
        sys.exit(f"{code}: wrong channel, the key belongs to {c['snippet']['title']!r}")
    return H, c['contentDetails']['relatedPlaylists']['uploads']


def get(path, H, **q):
    r = requests.get(API + path, params=q, headers=H, timeout=30)
    if r.status_code != 200: sys.exit(f'{path}: {r.status_code} {r.text[:300]}')
    return r.json()


def recent(H, uploads, n=100):
    ids, tok = [], None
    while len(ids) < n:
        p = get('playlistItems', H, part='contentDetails', playlistId=uploads, maxResults=50, **({'pageToken': tok} if tok else {}))
        ids += [i['contentDetails']['videoId'] for i in p['items']]; tok = p.get('nextPageToken')
        if not tok: break
    out = []
    for i in range(0, len(ids), 50):
        for v in get('videos', H, part='snippet,status', id=','.join(ids[i:i + 50]))['items']:
            at = v['status'].get('publishAt')
            out.append(dict(id=v['id'], title=v['snippet']['title'], status=v['status']['privacyStatus'], booked=at,
                            at=int(dt.datetime.fromisoformat(at.replace('Z', '+00:00')).timestamp() * 1000) if at else None,
                            published=v['snippet']['publishedAt']))
    return out


def batch(now):
    """Sunday run: Mon-Thu (8). Wednesday run: Fri-Sun (6). Any other day: the next batch to be made."""
    d = now.date()
    while d.weekday() not in (6, 2): d += dt.timedelta(1)
    n = 4 if d.weekday() == 6 else 3; first = 1 if n == 4 else 2
    return [dt.datetime.combine(d + dt.timedelta(first + i), dt.time(h), UK) for i in range(n) for h in (12, 18)]


def slots(code, now=None):
    now = now or dt.datetime.now(UK); linked = bool(os.environ.get(CH[code][0]))
    vids = recent(*login(code)) if linked else []   # not linked: every slot looks free, so the board is the only record
    booked = sorted((v for v in vids if v['at'] and v['at'] > now.timestamp() * 1000), key=lambda v: v['at'])
    free = [s for s in batch(now) if not any(abs(b['at'] / 1000 - s.timestamp()) < 3 * 3600 for b in booked)]
    return dict(channel=code, linked=linked, booked=booked, free=[dict(uk=s.strftime('%a %d %b %H:%M'), at=int(s.timestamp() * 1000)) for s in free],
                recent_titles=[v['title'] for v in vids if v not in booked][:60])


def book(card):
    if card.get('state') != 'approved' or not card.get('decidedAt'): sys.exit('not approved by Sam: nothing uploaded')
    H, up = login(card['channel']); vids = recent(H, up)
    at = dt.datetime.fromtimestamp(card['at'] / 1000, dt.timezone.utc)
    if at < dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=15): sys.exit('slot has passed: pick the next free slot and run again')
    for v in vids:
        if v['title'].strip() == card['title'].strip(): sys.exit(f"already on YouTube: https://youtube.com/shorts/{v['id']}")
        if v['at'] and abs(v['at'] - card['at']) < 3 * 3600 * 1000: sys.exit(f"slot taken by {v['title']!r}: pick the next free slot")
    desc = card['description']; size = os.path.getsize(card['mp4'])
    meta = {'snippet': dict(title=card['title'], description=desc, categoryId=CH[card['channel']][2], defaultLanguage='en-GB', defaultAudioLanguage='en-GB',
                            tags=[w.lstrip('#') for w in desc.split() if w.startswith('#')]),
            'status': dict(privacyStatus='private', publishAt=at.strftime('%Y-%m-%dT%H:%M:%SZ'), selfDeclaredMadeForKids=False)}
    r = requests.post(UP + 'videos', params=dict(uploadType='resumable', part='snippet,status'), data=json.dumps(meta), timeout=60,
                      headers={**H, 'Content-Type': 'application/json; charset=UTF-8', 'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(size)})
    if r.status_code != 200: sys.exit(f'upload start failed: {r.status_code} {r.text[:300]}')
    with open(card['mp4'], 'rb') as f: r = requests.put(r.headers['Location'], headers={**H, 'Content-Type': 'video/mp4'}, data=f, timeout=900)
    if r.status_code not in (200, 201): sys.exit(f'upload failed: {r.status_code} {r.text[:300]}')
    vid = r.json()['id']; ok = None
    if card.get('thumb') and os.path.exists(card['thumb']):
        with open(card['thumb'], 'rb') as f: ok = requests.post(UP + 'thumbnails/set', params=dict(videoId=vid), data=f, timeout=60,
            headers={**H, 'Content-Type': 'image/png' if card['thumb'].endswith('png') else 'image/jpeg'}).status_code
    return dict(id=vid, url=f'https://youtube.com/shorts/{vid}', publishAt=meta['status']['publishAt'], thumbnail=ok)


if __name__ == '__main__':
    print(json.dumps(slots(sys.argv[2]) if sys.argv[1] == 'slots' else book(json.load(open(sys.argv[2]))), ensure_ascii=False, indent=1))
