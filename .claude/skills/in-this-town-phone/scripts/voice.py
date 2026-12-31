"""voice.py <story_dir>: story.txt (one line = one beat) -> out/narration.wav + out/timing.json, in the trend's voice:
fast (about 255 words a minute) and pitched up to about 188 Hz, the measured average of the hits.
ENGINE=kokoro (free, default; VOICE=am_liam) or ENGINE=eleven (ElevenLabs "Chris"; VOICE=another name in the account).
The ElevenLabs key is added by the session's network secret for api.elevenlabs.io, never typed in chat or stored here."""
import difflib, io, json, os, re, subprocess, sys, urllib.request
import numpy as np, soundfile as sf
S = sys.argv[1]; M = os.path.expanduser('~/.cache/in-this-town-phone/models/'); eng = os.environ.get('ENGINE', 'kokoro')
WPM, HZ, GAP, HOLD = float(os.environ.get('WPM', 255)), float(os.environ.get('HZ', 188)), .1, 2.3; SR = 24000
lines = [l.strip() for l in open(os.path.join(S, 'story.txt')) if l.strip()]
def ff(a, af): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', af, '-ar', str(SR), '-f', 'f32le', '-'], input=a.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32)
def ff16(a): return np.interp(np.arange(0, len(a), SR / 16000), np.arange(len(a)), a).astype(np.float32)
def f0(a):
    r = []; n = 1200
    for i in range(0, len(a) - 2 * n, n):
        x = a[i:i + 2 * n]
        if np.sqrt((x ** 2).mean()) < .03: continue
        x = x - x.mean(); c = np.correlate(x, x, 'full')[2 * n - 1:]; k = c[SR // 400:SR // 65]; j = k.argmax()
        if k[j] > .5 * c[0]: r.append(SR / (j + SR // 400))
    return float(np.median(r))
if eng == 'eleven':
    H = {'xi-api-key': 'set-by-network-secret', 'content-type': 'application/json'}; want = os.environ.get('VOICE', 'Chris').lower()
    vs = json.load(urllib.request.urlopen(urllib.request.Request('https://api.elevenlabs.io/v1/voices', headers=H), timeout=30))['voices']
    vid = next((v['voice_id'] for v in vs if v['name'].lower().startswith(want)), None) or sys.exit(f'no voice called {want} in this account')
    def say(l):
        b = json.dumps(dict(text=l, model_id='eleven_multilingual_v2', voice_settings=dict(stability=.35, similarity_boost=.8, style=.45))).encode()
        d = urllib.request.urlopen(urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128', data=b, headers=H), timeout=120).read()
        return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', '-', '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], input=d, capture_output=True, check=True).stdout, np.float32)
else:
    from kokoro_onnx import Kokoro
    K = Kokoro(M + 'kokoro-v1.0.onnx', M + 'voices-v1.0.bin'); say = lambda l: K.create(l, voice=os.environ.get('VOICE', 'am_liam'), speed=1.1, lang='en-us')[0]
raw = []
for l in lines:
    a = say(l); a = a / np.abs(a).max() * .9; loud = np.where(np.abs(a) > .02)[0]; raw.append(a[max(0, loud[0] - 300):loud[-1] + 900])
words = sum(len(l.split()) for l in lines); spoken = sum(map(len, raw)) / SR
base = f0(np.concatenate(raw)); p = min(1.6, max(.9, HZ / base)); total = max(1, spoken / (words / WPM * 60 - GAP * len(lines))); tempo = min(1.7, max(.7, total / p))
out = []; T = []; t = 0.
for l, a in zip(lines, raw):
    a = ff(a, f'asetrate={SR * p:.0f},aresample={SR},atempo={tempo:.4f},highpass=f=90,treble=g=3:f=5000'); d = len(a) / SR; W = l.split()
    w = [len(re.sub(r'\W', '', x)) + 1.5 + (3 if x[-1] in '.!?,' and j < len(W) - 1 else 0) for j, x in enumerate(W)]; c = np.concatenate([[0], np.cumsum(w)]) / sum(w) * d
    T.append(dict(text=l, start=t, end=t + d, words=[[x, t + c[j], t + c[j + 1]] for j, x in enumerate(W)])); out += [a, np.zeros(int(GAP * SR), np.float32)]; t += len(a) / SR + int(GAP * SR) / SR
a = np.concatenate(out); a = a / np.abs(a).max() * .9; os.makedirs(S + '/out', exist_ok=True); sf.write(S + '/out/narration.wav', a, SR)
# captions: replace the estimated word times with heard ones wherever the speech tool recognises the word
from faster_whisper import WhisperModel
hw = [w for s in WhisperModel('base.en', device='cpu', compute_type='int8').transcribe(ff16(a), word_timestamps=True)[0] for w in s.words]
n = lambda x: re.sub(r'[^a-z0-9]', '', x.lower()); flat = [w for l in T for w in l['words']]; hit = 0
for m in difflib.SequenceMatcher(None, [n(w[0]) for w in flat], [n(w.word) for w in hw], autojunk=False).get_matching_blocks():
    for i in range(m.size):
        w, h = flat[m.a + i], hw[m.b + i]
        if abs(w[1] - h.start) < .6: w[1], w[2] = h.start, h.end; hit += 1
for a_, b_ in zip(flat, flat[1:]): b_[1] = max(b_[1], a_[1] + .05); a_[2] = b_[1] if b_[1] - a_[2] < .3 else a_[2]
json.dump(dict(lines=T, end=t + HOLD), open(S + '/out/timing.json', 'w'))
print(f'{eng}: {len(lines)} lines, {t:.1f}s, {words / t * 60:.0f} words a minute, pitch {base:.0f} -> {f0(a):.0f} Hz, captions matched {hit}/{len(flat)}')
