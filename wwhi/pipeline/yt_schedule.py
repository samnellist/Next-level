"""Upload + schedule Shorts to a YouTube channel (private + publishAt).

  python pipeline/yt_schedule.py plans/htg_batch1.json

The plan names the refresh-token env var (YT_REFRESH_TOKEN for What Would Happen If,
HTG_REFRESH_TOKEN for The How To Guide) and the expected channel title, so a video can
never go to the wrong channel. Client id/secret come from YT_CLIENT_ID / YT_CLIENT_SECRET.
Pinned comments can't be set through the API: pin them by hand after each goes live."""
import os, re, sys, json, requests
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def token(env):
    r = requests.post('https://oauth2.googleapis.com/token', timeout=30, data=dict(
        client_id=os.environ['YT_CLIENT_ID'], client_secret=os.environ['YT_CLIENT_SECRET'],
        refresh_token=os.environ[env], grant_type='refresh_token')).json()
    if 'access_token' not in r: sys.exit(f'login failed for {env}: {r.get("error")}')
    return r['access_token']


def main(plan_path):
    plan = json.load(open(plan_path))
    H = {'Authorization': 'Bearer ' + token(plan['token_env'])}
    ch = requests.get('https://www.googleapis.com/youtube/v3/channels', params=dict(part='snippet', mine='true'), headers=H).json()['items'][0]
    if ch['snippet']['title'] != plan['channel']:
        sys.exit(f"wrong channel: token is for {ch['snippet']['title']!r}, plan wants {plan['channel']!r}")
    out = []
    for key, when in plan['videos']:
        c = json.load(open(f'{ROOT}/videos/{key}.json'))
        tags = [t.lstrip('#') for t in re.findall(r'#\w+', c['description'])] + plan.get('tags', [])
        meta = {'snippet': {'title': c['title'], 'description': c['description'], 'tags': tags, 'categoryId': plan.get('category', '27'),
                            'defaultLanguage': 'en-GB', 'defaultAudioLanguage': 'en-GB'},
                'status': {'privacyStatus': 'private', 'publishAt': when, 'selfDeclaredMadeForKids': False}}
        f = f"{ROOT}/out/{c['name']}.mp4"
        init = requests.post('https://www.googleapis.com/upload/youtube/v3/videos', params={'uploadType': 'resumable', 'part': 'snippet,status'},
                             headers={**H, 'Content-Type': 'application/json; charset=UTF-8', 'X-Upload-Content-Type': 'video/mp4',
                                      'X-Upload-Content-Length': str(os.path.getsize(f))}, data=json.dumps(meta), timeout=60)
        if init.status_code != 200: sys.exit(f'{key}: upload start failed {init.status_code} {init.text[:300]}')
        up = requests.put(init.headers['Location'], headers={**H, 'Content-Type': 'video/mp4'}, data=open(f, 'rb'), timeout=900)
        if up.status_code not in (200, 201): sys.exit(f'{key}: upload failed {up.status_code} {up.text[:300]}')
        vid = up.json()['id']
        th = f"{ROOT}/out/{c['name']}_thumb.png"; ok = None
        if os.path.exists(th):
            jpg = f'/tmp/{key}_thumb.jpg'; Image.open(th).convert('RGB').save(jpg, quality=88)
            ok = requests.post(f'https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}',
                               headers={**H, 'Content-Type': 'image/jpeg'}, data=open(jpg, 'rb'), timeout=60).status_code
        out.append(dict(key=key, id=vid, title=c['title'], publishAt=when, thumb=ok, pin=c.get('pinned')))
        print(json.dumps(out[-1], ensure_ascii=False), flush=True)
    return out


if __name__ == '__main__':
    main(sys.argv[1])
