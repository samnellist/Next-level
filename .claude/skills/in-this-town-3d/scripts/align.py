#!/usr/bin/env python3
"""Exact word times for the captions: ElevenLabs forced alignment of voice/narration.wav against story.txt.
   python3 scripts/align.py <story_dir>
Whisper's own word times (scripts/words.py) are guesses: on the redlight Short they were off by 0.15 s at the
median and up to 0.44 s, so captions jumped ahead or lagged. Forced alignment knows the text and only places
it on the audio. Billed like ElevenLabs Speech to Text (per second of audio, small). Writes voice/words.json
and voice/words.txt in the same format as words.py; the old ones are kept as words_whisper.json/.txt.
The key is read from ~/.config/elevenlabs/key (or $ELEVENLABS_API_KEY), passed to curl on stdin, never printed."""
import difflib, json, os, re, shutil, subprocess, sys

story = os.path.abspath(sys.argv[1]); vd = os.path.join(story, 'voice')
wav = os.path.join(vd, 'narration.wav')
kp = os.path.expanduser('~/.config/elevenlabs/key')
key = os.environ.get('ELEVENLABS_API_KEY') or (open(kp).read().strip() if os.path.exists(kp) else None)
if not key: sys.exit('No ElevenLabs key: put it in ~/.config/elevenlabs/key')
text = open(os.path.join(story, 'story.txt')).read()
script = text.split()


def curl(args, data=None):
    cfg = f'header = "xi-api-key: {key}"\n'
    r = subprocess.run(['curl', '-sS', '-K', '-'] + args, input=cfg, capture_output=True, text=True)
    if r.returncode: sys.exit('curl failed: ' + r.stderr[-300:])
    return json.loads(r.stdout)


def credits():
    try:
        s = curl(['https://api.elevenlabs.io/v1/user/subscription'])
        return s['character_limit'] - s['character_count']
    except Exception:
        return None


c0 = credits()
txt_path = os.path.join(vd, 'align_text.txt'); open(txt_path, 'w').write(text)
res = curl(['-X', 'POST', 'https://api.elevenlabs.io/v1/forced-alignment',
            '-F', f'file=@{wav}', '-F', f'text=<{txt_path}'])
if 'words' not in res: sys.exit('alignment failed: ' + json.dumps(res)[:400])
json.dump(res, open(os.path.join(vd, 'align.json'), 'w'))
c1 = credits()

al = [w for w in res['words'] if re.search(r'[A-Za-z0-9]', w['text'])]
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower().replace('’', "'"))
A = [norm(x) for x in script]; B = [norm(w['text']) for w in al]
times = [None] * len(A); matched = 0
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(a=A, b=B, autojunk=False).get_opcodes():
    if tag == 'equal' or (tag == 'replace' and i2 - i1 == j2 - j1):
        for k in range(i2 - i1): times[i1 + k] = (al[j1 + k]['start'], al[j1 + k]['end'])
        matched += i2 - i1
    elif tag == 'replace':
        a, b, n = al[j1]['start'], al[j2 - 1]['end'], i2 - i1
        for k in range(n): times[i1 + k] = (a + (b - a) * k / n, a + (b - a) * (k + 1) / n)
for i in range(len(times)):
    if times[i] is None:
        j = i
        while j < len(times) and times[j] is None: j += 1
        a = times[i - 1][1] if i > 0 else 0.0
        b = times[j][0] if j < len(times) else a + 0.3 * (j - i)
        for k in range(i, j): times[k] = (a + (b - a) * (k - i) / (j - i), a + (b - a) * (k - i + 1) / (j - i))

# The aligner sometimes lets a word start inside the pause before it ("Green" at the start of a 0.2 s gap):
# a word that starts in a silence starts where the silence ends, one that ends in a silence ends where it begins.
out = subprocess.run(['ffmpeg', '-v', 'info', '-i', wav, '-af', 'silencedetect=noise=-38dB:d=0.05', '-f', 'null', '-'],
                     capture_output=True, text=True).stderr
v = [float(x) for x in re.findall(r'silence_(?:start|end): ([0-9.]+)', out)]
gaps = list(zip(v[0::2], v[1::2])); snapped = 0
for i, (a, b) in enumerate(times):
    for g0, g1 in gaps:
        if g0 - 0.005 <= a < g1 - 0.03 and g1 < b: a = g1; snapped += 1
        if g0 + 0.03 < b <= g1 + 0.005 and g0 > a: b = g0
    times[i] = (a, b)

for f in ('words.json', 'words.txt'):
    p = os.path.join(vd, f)
    if os.path.exists(p) and not os.path.exists(p.replace('words.', 'words_whisper.')):
        shutil.copy(p, p.replace('words.', 'words_whisper.'))
words = [[round(t[0], 3), round(t[1], 3), s] for t, s in zip(times, script)]
json.dump(words, open(os.path.join(vd, 'words.json'), 'w'))
lines = [f'{i:4d}  {a:6.2f}  {s}' + ('   <- sentence ends' if re.search(r'[.?!]["”]?$', s) else '')
         for i, (a, b, s) in enumerate(words)]
open(os.path.join(vd, 'words.txt'), 'w').write('\n'.join(lines) + '\n')
print(f'ALIGNED {len(words)} words, {matched} matched 1:1, {snapped} starts moved out of a pause, '
      f'loss {res.get("loss")}, voice ends at {words[-1][1]:.2f} s')
if c0 is not None and c1 is not None: print(f'credits used {c0 - c1}, left {c1}')
