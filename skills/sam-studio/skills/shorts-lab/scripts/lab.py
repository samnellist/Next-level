"""Channel numbers for Shorts, straight from YouTube. Reads only; `schedule` is the one command that changes anything.

  python lab.py pull  <TOKEN_ENV> <file.json>      get everything (read-only)
  python lab.py report <file.json>                 what works, what doesn't, where people leave
  python lab.py curve <file.json> <video id> [words.json]   retention second by second, with the words being said
  python lab.py schedule <plan.json>               DRY RUN: checks everything, uploads nothing
  python lab.py schedule <plan.json> --go          uploads private + timed. Only after Sam has seen every video and said yes.

Keys come from the environment (YT_CLIENT_ID, YT_CLIENT_SECRET and the channel's refresh token) and are never printed."""
import datetime as dt, json, os, re, statistics as st, sys
D = 'https://www.googleapis.com/youtube/v3'; A = 'https://youtubeanalytics.googleapis.com/v2/reports'


def login(env):
    import requests
    miss = [k for k in ('YT_CLIENT_ID', 'YT_CLIENT_SECRET', env) if not os.environ.get(k)]
    if miss: sys.exit(f'missing key(s): {", ".join(miss)}. Sam adds them in the environment settings, never in chat.')
    r = requests.post('https://oauth2.googleapis.com/token', timeout=30, data=dict(client_id=os.environ['YT_CLIENT_ID'], client_secret=os.environ['YT_CLIENT_SECRET'], refresh_token=os.environ[env], grant_type='refresh_token')).json()
    if 'access_token' not in r: sys.exit(f'login failed for {env}: {r.get("error")}')
    return {'Authorization': 'Bearer ' + r['access_token']}
def secs(s): m = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', s); return sum(int(x or 0) * k for x, k in zip(m.groups(), (3600, 60, 1)))


def pull(env, out):
    import requests
    H = login(env); get = lambda u, **p: requests.get(u, params=p, headers=H, timeout=60).json()
    def rep(**p):
        r = get(A, ids='channel==MINE', **{'startDate': '2020-01-01', 'endDate': str(dt.date.today()), **p})
        if 'error' in r: return dict(error=r['error'].get('message'))
        c = [x['name'] for x in r.get('columnHeaders', [])]; return [dict(zip(c, x)) for x in r.get('rows', [])]
    ch = get(f'{D}/channels', part='snippet,statistics,contentDetails', mine='true')['items'][0]; ids, pt = [], None
    while True:
        j = get(f'{D}/playlistItems', part='contentDetails', playlistId=ch['contentDetails']['relatedPlaylists']['uploads'], maxResults=50, **({'pageToken': pt} if pt else {})); ids += [i['contentDetails']['videoId'] for i in j.get('items', [])]; pt = j.get('nextPageToken')
        if not pt: break
    V = {}
    for i in range(0, len(ids), 50):
        for v in get(f'{D}/videos', part='snippet,statistics,status,contentDetails', id=','.join(ids[i:i + 50])).get('items', []): V[v['id']] = dict(id=v['id'], title=v['snippet']['title'], published=v['snippet']['publishedAt'], publishAt=v['status'].get('publishAt'), privacy=v['status']['privacyStatus'], length=secs(v['contentDetails']['duration']), views=int(v['statistics'].get('viewCount', 0)))
    q = 'views,engagedViews,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained'
    for i in range(0, len(ids), 40):
        r = rep(dimensions='video', metrics=q, filters='video==' + ','.join(ids[i:i + 40]))
        if isinstance(r, dict): print('LOOK: video numbers:', r['error']); continue
        for x in r: V.get(x['video'], {}).update(a=x)
    for k, v in V.items():
        if v['privacy'] != 'public': continue
        r = rep(dimensions='elapsedVideoTimeRatio', metrics='audienceWatchRatio,relativeRetentionPerformance', filters=f'video=={k}'); v['curve'] = r if isinstance(r, list) else []
        t = rep(dimensions='insightTrafficSourceType', metrics='views', filters=f'video=={k}'); v['traffic'] = {x['insightTrafficSourceType']: x['views'] for x in t} if isinstance(t, list) else {}
        d = rep(dimensions='day', metrics='views', filters=f'video=={k}', sort='day'); v['daily'] = [x['views'] for x in d] if isinstance(d, list) else []
    s90 = str(dt.date.today() - dt.timedelta(90)); o = dict(pulled=dt.datetime.now(dt.timezone.utc).isoformat()[:16], channel=dict(title=ch['snippet']['title'], subs=int(ch['statistics'].get('subscriberCount', 0)), views=int(ch['statistics']['viewCount'])), last90=rep(startDate=s90, metrics='views,engagedViews'), countries=rep(dimensions='country', metrics='views', sort='-views', maxResults=8), devices=rep(dimensions='deviceType', metrics='views'), videos=V)
    json.dump(o, open(out, 'w'), indent=1); print('saved', out, len(V), 'videos')


def at(c, k):
    p = [x for x in c if x['elapsedVideoTimeRatio'] <= k + 1e-6]; return p[-1]['audienceWatchRatio'] if p else None
def drop(v):
    """worst fall over any 2 seconds after the first 2, as (second, points lost)"""
    c, n = v.get('curve') or [], v['length']
    if len(c) < 20 or n < 5: return None
    b = max(((at(c, t / n) or 0) - (at(c, min(1, (t + 2) / n)) or 0), t) for t in range(2, n - 2)); return b[1], round(b[0] * 100)


def report(p):
    o = json.load(open(p)); V = [v for v in o['videos'].values() if v['privacy'] == 'public' and v.get('a')]; now = dt.datetime.now(dt.timezone.utc)
    if not V: print('No public videos with numbers yet.'); return
    for v in V:
        a = v['a']; v['age'] = (now - dt.datetime.fromisoformat(v['published'].replace('Z', '+00:00'))).total_seconds() / 86400; v['stay'] = 100 * a['engagedViews'] / a['views'] if a.get('engagedViews') and a['views'] else None; v['apv'] = a['averageViewPercentage']; v['two'] = sum(v.get('daily', [])[:3]); v['per1k'] = 1000 * a['subscribersGained'] / max(1, a['views'])
    old = [v for v in V if v['age'] >= 3] or V; med = st.median(v['a']['views'] for v in old); print(f"{o['channel']['title']}: {o['channel']['subs']} subscribers, {o['channel']['views']:,} views, {len(V)} public videos, median {med:,.0f} views (videos 3+ days old)")
    if isinstance(o['last90'], list) and o['last90']: e = o['last90'][0]; print(f"Last 90 days: {e['views']:,} views, {e['engagedViews']:,} engaged. Ad money needs 1,000 subscribers and 10,000,000 qualified Shorts views in 90 days (20,000,000 for channels applying from 1 Feb 2027).")
    print(f"\n{'views':>7} {'stayed':>6} {'watched':>7} {'secs':>4} {'subs/1k':>7} {'search':>6}  biggest drop   title")
    for v in sorted(V, key=lambda v: -v['a']['views']):
        d = drop(v); t = v.get('traffic', {}); print(f"{v['a']['views']:>7,} {('%.0f%%' % v['stay']) if v['stay'] else '-':>6} {v['apv']:>6.0f}% {v['length']:>4} {v['per1k']:>7.1f} {100 * t.get('YT_SEARCH', 0) / max(1, sum(t.values())):>5.0f}%  {('at %2ds: -%d' % d) if d else '-':<13}  {v['title'][:52]}{'  (new)' if v['age'] < 3 else ''}")
    def corr(f, g):
        P = [(f(v), g(v)) for v in old if f(v) is not None]; X, Y = zip(*P) if len(P) > 7 else ((), ())
        return round(st.correlation(X, Y), 2) if len(set(X)) > 2 and len(set(Y)) > 2 else None
    print('\nWhat moves with views (-1 to 1; under 0.4 with this few videos means nothing proved):'); [print(f'  {n}: {c}') for n, c in (('stayed to watch', corr(lambda v: v['stay'], lambda v: v['a']['views'])), ('percent watched', corr(lambda v: v['apv'], lambda v: v['a']['views'])), ('length', corr(lambda v: v['length'], lambda v: v['a']['views'])))]; print(f"  length against percent watched: {corr(lambda v: v['length'], lambda v: v['apv'])}")
    vs = sorted(v['a']['views'] for v in old); spread = vs[int(len(vs) * .8)] / max(1, vs[int(len(vs) * .2)]) if len(vs) > 7 else None
    if spread and spread < 2: print(f'\nPLATEAU: nearly every video gets {vs[int(len(vs) * .2)]:,} to {vs[int(len(vs) * .8)]:,} views whatever the topic. New topics alone will not fix that: change the opening second or the look, and judge it on "stayed".')
    S_ = [v['stay'] for v in old if v['stay']]; print('\nVerdict:')
    if S_: m = st.median(S_); print(f"  Opening: {m:.0f}% stay (goal 70%). " + ('This is the first thing to fix.' if m < 65 else 'Good enough; work on the middle.'))
    m = st.median(v['apv'] for v in old); print(f"  Middle: {m:.0f}% watched (goal 75%+ under 25 s). " + ('Shorten, and cut the lines at the biggest drops.' if m < 70 else 'Strong.'))
    for t, f in (('Copy these', lambda v: -(v['stay'] or 0) - v['apv']), ('Learn from these', lambda v: (v['stay'] or 0) + v['apv'])): print(f'  {t}: ' + '; '.join(v['title'][:45] for v in sorted(old, key=f)[:3]))


def curve(p, vid, words=None):
    v = json.load(open(p))['videos'][vid]; n = v['length']; W = json.load(open(words)) if words else []; W = W.get('words', W) if isinstance(W, dict) else W; print(v['title'], n, 's'); last = None
    for t in range(n + 1):
        k = at(v.get('curve', []), t / n)
        if k is None: continue
        s = ' '.join(w['w'] for w in W if t <= w['a'] < t + 1); print(f"{t:3d}s {k * 100:4.0f}% {'#' * int(k * 40):<44} {('<- lost %d' % round((last - k) * 100)) if last and last - k > .04 else '':<11} {s}"); last = k


def schedule(p, go=False):
    """plan.json: {"token_env": "...", "channel": "exact channel name", "videos": [{"folder": "...", "at": "2027-01-04T12:00:00Z"}]}"""
    import requests
    P = json.load(open(p)); base = os.path.dirname(os.path.abspath(p)); H = login(P['token_env']); ch = requests.get(f'{D}/channels', params=dict(part='snippet', mine='true'), headers=H, timeout=30).json()['items'][0]['snippet']['title']; bad = []; jobs = []; seen = set()
    if ch != P['channel']: sys.exit(f'STOP: this key belongs to {ch!r}, the plan is for {P["channel"]!r}. Nothing uploaded.')
    for x in P['videos']:
        d = os.path.join(base, x['folder']); c = json.load(open(f'{d}/video.json')); f = f"{d}/{c['key']}.mp4"; w = dt.datetime.fromisoformat(x['at'].replace('Z', '+00:00'))
        if not os.path.exists(f): bad.append(f'{c["key"]}: no mp4')
        if w < dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=20): bad.append(f'{c["key"]}: {x["at"]} is in the past or too soon')
        if x['at'] in seen: bad.append(f'{c["key"]}: two videos at {x["at"]}')
        if len(c['title']) > 100: bad.append(f'{c["key"]}: title too long')
        seen.add(x['at']); jobs.append((c, f, d, x['at'])); print(f"{x['at']}  {c['title']}")
    if bad: sys.exit('STOP, nothing uploaded:\n' + '\n'.join(bad))
    if not go: print(f'Dry run: {len(jobs)} videos ready for {ch}. Nothing uploaded.'); return
    for c, f, d, at_ in jobs:
        m = dict(snippet=dict(title=c['title'], description=c['description'], tags=re.findall(r'#(\w+)', c['description']), categoryId=P.get('category', '27'), defaultLanguage='en-GB', defaultAudioLanguage='en-GB'), status=dict(privacyStatus='private', publishAt=at_, selfDeclaredMadeForKids=False, containsSyntheticMedia=bool(c.get('realistic_ai', False))))
        r = requests.post('https://www.googleapis.com/upload/youtube/v3/videos', params=dict(uploadType='resumable', part='snippet,status'), headers={**H, 'Content-Type': 'application/json; charset=UTF-8', 'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(os.path.getsize(f))}, data=json.dumps(m), timeout=60)
        if r.status_code != 200: sys.exit(f'{c["key"]}: refused {r.status_code} {r.text[:300]}')
        u = requests.put(r.headers['Location'], headers={**H, 'Content-Type': 'video/mp4'}, data=open(f, 'rb'), timeout=900)
        if u.status_code not in (200, 201): sys.exit(f'{c["key"]}: failed {u.status_code} {u.text[:300]}')
        i = u.json()['id']; th = f"{d}/{c['key']}_thumb.jpg"; k = requests.post('https://www.googleapis.com/upload/youtube/v3/thumbnails/set', params=dict(videoId=i), headers={**H, 'Content-Type': 'image/jpeg'}, data=open(th, 'rb'), timeout=60).status_code if os.path.exists(th) else 'none'; print(f'uploaded {c["key"]} {i} thumbnail {k}', flush=True)
    print('Pinned comments cannot be set from here: give Sam each one in its own copy box.')


if __name__ == '__main__':
    a = sys.argv[1:]; n = dict(pull=(3,), report=(2,), curve=(3, 4), schedule=(2, 3))
    if not a or a[0] not in n or len(a) not in n[a[0]]: sys.exit(__doc__)
    if a[0] == 'schedule': schedule(a[1], go=a[2:] == ['--go'])
    else: globals()[a[0]](*a[1:])
