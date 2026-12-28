"""Full channel stats pull: every video, daily views, retention curves, traffic, audience, comments.

  python pipeline/yt_stats.py HTG_REFRESH_TOKEN /tmp/htg.json
  python pipeline/yt_stats.py YT_REFRESH_TOKEN /tmp/wwhi.json

"Stayed to watch" (viewed vs swiped away) is NOT in the API: ask Sam for Studio screenshots."""
import os, sys, json, datetime as dt, requests
TOKEN_ENV = sys.argv[1] if len(sys.argv) > 1 else 'YT_REFRESH_TOKEN'   # HTG_REFRESH_TOKEN for The How To Guide
OUT_PATH = sys.argv[2] if len(sys.argv) > 2 else '/tmp/yt_stats.json'
tok = requests.post('https://oauth2.googleapis.com/token', data=dict(client_id=os.environ['YT_CLIENT_ID'], client_secret=os.environ['YT_CLIENT_SECRET'],
      refresh_token=os.environ[TOKEN_ENV], grant_type='refresh_token'), timeout=30).json()['access_token']
H = {'Authorization': 'Bearer ' + tok}
D = 'https://www.googleapis.com/youtube/v3'; A = 'https://youtubeanalytics.googleapis.com/v2/reports'
def rep(**p):
    p.setdefault('ids', 'channel==MINE'); p.setdefault('startDate', '2026-11-01'); p.setdefault('endDate', str(dt.date.today()))
    r = requests.get(A, params=p, headers=H, timeout=60).json()
    if 'error' in r: return {'error': r['error'].get('message')}
    cols = [c['name'] for c in r.get('columnHeaders', [])]
    return [dict(zip(cols, x)) for x in r.get('rows', [])]
out = {}
ch = requests.get(f'{D}/channels', params=dict(part='snippet,statistics,contentDetails', mine='true'), headers=H).json()['items'][0]
out['channel'] = dict(title=ch['snippet']['title'], stats=ch['statistics'])
up = ch['contentDetails']['relatedPlaylists']['uploads']
ids = []; pt = None
while True:
    p = dict(part='contentDetails', playlistId=up, maxResults=50)
    if pt: p['pageToken'] = pt
    j = requests.get(f'{D}/playlistItems', params=p, headers=H).json(); ids += [i['contentDetails']['videoId'] for i in j.get('items', [])]
    pt = j.get('nextPageToken')
    if not pt: break
vids = {}
for i in range(0, len(ids), 50):
    for v in requests.get(f'{D}/videos', params=dict(part='snippet,statistics,status,contentDetails', id=','.join(ids[i:i+50])), headers=H).json()['items']:
        vids[v['id']] = dict(id=v['id'], title=v['snippet']['title'], published=v['snippet']['publishedAt'], publishAt=v['status'].get('publishAt'),
                             privacy=v['status']['privacyStatus'], duration=v['contentDetails']['duration'], stats=v['statistics'])
out['videos'] = vids
# per-video analytics (lifetime)
m = 'views,engagedViews,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained,subscribersLost'
per = rep(dimensions='video', metrics=m, sort='-views', maxResults=50)
if isinstance(per, dict): m = m.replace('engagedViews,', ''); per = rep(dimensions='video', metrics=m, sort='-views', maxResults=50)
out['per_video'] = per
# daily per video (for first-days curve)
out['daily_video'] = {}
for vid in vids:
    if vids[vid]['privacy'] != 'public': continue
    out['daily_video'][vid] = rep(dimensions='day', metrics='views,averageViewPercentage', filters=f'video=={vid}', sort='day')
    out.setdefault('retention', {})[vid] = rep(dimensions='elapsedVideoTimeRatio', metrics='audienceWatchRatio,relativeRetentionPerformance', filters=f'video=={vid};audienceType==ORGANIC')
    out.setdefault('traffic', {})[vid] = rep(dimensions='insightTrafficSourceType', metrics='views', filters=f'video=={vid}')
out['daily'] = rep(dimensions='day', metrics='views,estimatedMinutesWatched,averageViewPercentage,subscribersGained,subscribersLost,likes,comments,shares', sort='day')
out['traffic_all'] = rep(dimensions='insightTrafficSourceType', metrics='views,estimatedMinutesWatched', sort='-views')
out['countries'] = rep(dimensions='country', metrics='views,averageViewPercentage', sort='-views', maxResults=15)
out['age_gender'] = rep(dimensions='ageGroup,gender', metrics='viewerPercentage')
out['devices'] = rep(dimensions='deviceType', metrics='views,averageViewPercentage')
out['subscribed'] = rep(dimensions='subscribedStatus', metrics='views,averageViewPercentage')
out['hours'] = 'n/a'
cm = requests.get(f'{D}/commentThreads', params=dict(part='snippet', allThreadsRelatedToChannelId=ch['id'], maxResults=100), headers=H).json()
out['comments'] = [dict(video=c['snippet']['videoId'], text=c['snippet']['topLevelComment']['snippet']['textOriginal'][:200], likes=c['snippet']['topLevelComment']['snippet']['likeCount'],
                        when=c['snippet']['topLevelComment']['snippet']['publishedAt'][:10]) for c in cm.get('items', [])]
json.dump(out, open(OUT_PATH, 'w'), indent=1)
print('videos', len(vids), '| per_video rows', len(per) if isinstance(per, list) else per, '| comments', len(out['comments']))
print('errors:', {k: v for k, v in out.items() if isinstance(v, dict) and 'error' in v})
