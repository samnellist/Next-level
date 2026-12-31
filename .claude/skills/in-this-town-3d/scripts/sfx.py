#!/usr/bin/env python3
"""The skill's sound library: sound effects and music beds made once with ElevenLabs, reused by every Short.
   python3 scripts/sfx.py list            what is in the library and what is missing
   python3 scripts/sfx.py build           make the missing ones (prints the ElevenLabs credits spent)
   python3 scripts/sfx.py add <name> <seconds> "<prompt>"   add a new effect to library.json and make it
Effects cost about 40 credits per second, music about 800 per minute (Starter plan, measured 28.11.2026).
Starter and higher plans allow commercial use; nothing here is anyone else's recording, so no Content ID risk."""
import json, os, re, subprocess, sys, time, urllib.request

SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(SK, 'sfx', 'library.json')
kp = os.path.expanduser('~/.config/elevenlabs/key')
KEY = os.environ.get('ELEVENLABS_API_KEY') or (open(kp).read().strip() if os.path.exists(kp) else None)
H = {'xi-api-key': KEY or '', 'Content-Type': 'application/json'}


def left():
    s = json.load(urllib.request.urlopen(urllib.request.Request('https://api.elevenlabs.io/v1/user/subscription', headers=H), timeout=30))
    return s['character_limit'] - s['character_count']


def path(name, item): return os.path.join(SK, 'sfx' if item['kind'] == 'sfx' else 'music', name + '.mp3')


def peak_normalize(p, target=-1.0):
    out = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr
    peak = float(re.search(r'max_volume: ([-0-9.]+)', out).group(1))
    if abs(peak - target) > 0.5:
        tmp = p + '.tmp.mp3'
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', p, '-af', f'volume={target - peak:.1f}dB', '-b:a', '160k', tmp], check=True)
        os.replace(tmp, p)


def make(name, item):
    p = path(name, item); os.makedirs(os.path.dirname(p), exist_ok=True)
    if item['kind'] == 'sfx':
        url = 'https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128'
        body = {'text': item['prompt'], 'duration_seconds': item['seconds'], 'prompt_influence': item.get('influence', 0.6)}
    else:
        url = 'https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128'
        body = {'prompt': item['prompt'], 'music_length_ms': int(item['seconds'] * 1000)}
    data = urllib.request.urlopen(urllib.request.Request(url, data=json.dumps(body).encode(), headers=H), timeout=600).read()
    open(p, 'wb').write(data)
    # trim leading silence of effects so a cue lands on its frame
    if item['kind'] == 'sfx':
        tmp = p + '.tmp.mp3'
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', p, '-af', 'silenceremove=start_periods=1:start_threshold=-50dB', tmp], check=True)
        os.replace(tmp, p)
        peak_normalize(p)
    print('made', name, os.path.relpath(p, SK))


lib = json.load(open(LIB))
cmd = sys.argv[1] if len(sys.argv) > 1 else 'list'
if cmd == 'add':
    name, sec, prompt = sys.argv[2], float(sys.argv[3]), sys.argv[4]
    lib[name] = {'kind': 'sfx', 'seconds': sec, 'prompt': prompt, 'use': sys.argv[5] if len(sys.argv) > 5 else ''}
    json.dump(lib, open(LIB, 'w'), indent=1); cmd = 'build'
missing = {k: v for k, v in lib.items() if not os.path.exists(path(k, v))}
if cmd == 'list':
    for k, v in lib.items(): print(f"{'ok ' if k not in missing else 'MISSING'}  {v['kind']:5s} {k:16s} {v['seconds']:5.1f}s  {v.get('use', '')}")
    est = sum(v['seconds'] * (40 if v['kind'] == 'sfx' else 14) for v in missing.values())
    print(f'{len(missing)} missing, about {est:.0f} credits to make them')
elif cmd == 'build':
    if not KEY: sys.exit('No ElevenLabs key in ~/.config/elevenlabs/key')
    b = left()
    for k, v in missing.items():
        try: make(k, v)
        except urllib.error.HTTPError as e: print('FAILED', k, e.code, e.read()[:300])
    time.sleep(10); a = left(); print(f'spent {b - a} credits, {a} left')
