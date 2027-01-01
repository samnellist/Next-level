"""voice.py <story_dir>: story.txt (one line = one beat) -> out/narration.wav + out/timing.json.
The narrator is Chatterbox (free, MIT), an expressive voice, then pitched up a little and sped up like the trend's voice.
Lines are spoken in groups, so the reading flows; every group is listened back to and spoken again if a word is missing.
ENGINE=chatter (default) | eleven (ElevenLabs "Chris" through the session's network secret for api.elevenlabs.io) ; HZ, WPM, LIVELY, SEED tune it.
A line ending in ... is followed by a beat of silence (the dots are not shown).
Takes are kept in out/takes: changing HZ or WPM is quick, and only changed lines are spoken again."""
import difflib, hashlib, json, os, re, subprocess, sys, urllib.request
from multiprocessing import get_context
import numpy as np, soundfile as sf
S = sys.argv[1]; eng = os.environ.get('ENGINE', 'chatter'); SR = 24000; HOLD = 1.0
WPM, HZ, LIVELY, SEED = (float(os.environ.get(k, d)) for k, d in (('WPM', 255), ('HZ', 236), ('LIVELY', .95), ('SEED', 4)))
NUM = dict(zip('0123456789', 'zero one two three four five six seven eight nine'.split())); norm = lambda x: [NUM.get(w, w) for w in re.sub(r'[^a-z0-9 ]', '', x.lower().replace('\n', ' ')).split()]
def hear(a):
    from faster_whisper import WhisperModel
    global W
    if 'W' not in globals(): W = WhisperModel('base.en', device='cpu', compute_type='int8', cpu_threads=2)
    return [w for s in W.transcribe(np.interp(np.arange(0, len(a), SR / 16000), np.arange(len(a)), a).astype(np.float32), word_timestamps=True)[0] for w in s.words]
def ff(a, af): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', af, '-ar', str(SR), '-f', 'f32le', '-'], input=a.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32)
def f0(a):
    r = []; n = 1200
    for i in range(0, len(a) - 2 * n, n):
        x = a[i:i + 2 * n]
        if np.sqrt((x ** 2).mean()) < .04: continue
        x = x - x.mean(); c = np.correlate(x, x, 'full')[2 * n - 1:]; k = c[SR // 400:SR // 70]; j = k.argmax()
        if k[j] > .6 * c[0]: r.append(SR / (j + SR // 400))
    return float(np.median(r))
def eleven(txt, _):
    H = {'xi-api-key': 'set-by-network-secret', 'content-type': 'application/json'}; want = os.environ.get('VOICE', 'Chris').lower()
    vs = json.load(urllib.request.urlopen(urllib.request.Request('https://api.elevenlabs.io/v1/voices', headers=H), timeout=30))['voices']
    vid = next(v['voice_id'] for v in vs if v['name'].lower().startswith(want)); b = json.dumps(dict(text=txt, model_id='eleven_multilingual_v2', voice_settings=dict(stability=.35, similarity_boost=.8, style=.45))).encode()
    d = urllib.request.urlopen(urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128', data=b, headers=H), timeout=120).read()
    return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', '-', '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], input=d, capture_output=True, check=True).stdout, np.float32)
def chatter(txt, seed):
    import torch
    global C
    if 'C' not in globals():
        torch.set_num_threads(2); from chatterbox.tts import ChatterboxTTS; C = ChatterboxTTS.from_pretrained('cpu')
    torch.manual_seed(int(seed)); return C.generate(txt, exaggeration=LIVELY, cfg_weight=.4).squeeze().numpy()
def take(txt):
    f = f"{S}/out/takes/{hashlib.md5(f'{eng}{txt}{LIVELY}{SEED}'.encode()).hexdigest()[:12]}.wav"
    if os.path.exists(f): return f
    best = None
    for k in range(3):
        a = (eleven if eng == 'eleven' else chatter)(txt, SEED + 100 * k); a = a / np.abs(a).max() * .9; h = norm(' '.join(w.word for w in hear(a))); m = difflib.SequenceMatcher(None, norm(txt), h, autojunk=False).ratio()
        if best is None or m > best[0]: best = (m, a)
        if m > .93: break
    sf.write(f, best[1], SR); print(f'{best[0]:.2f} {txt[:70]}', flush=True); return f
if __name__ == '__main__':
    lines = [l.strip() for l in open(S + '/story.txt') if l.strip()]; os.makedirs(S + '/out/takes', exist_ok=True); G = [[]]; rest = []
    for l in lines:
        if G[-1] and (len(' '.join(G[-1] + [l])) > 170 or len(rest) == len(G)): G.append([]); rest += [.06] * (len(G) - 1 - len(rest))
        G[-1].append(l.rstrip('.') + '.' if l.endswith('...') else l)
        if l.endswith('...'): rest.append(.5)
    rest += [.06] * (len(G) - len(rest)); lines = [l.rstrip('.') + '.' if l.endswith('...') else l for l in lines]
    with get_context('spawn').Pool(2) as P: files = P.map(take, [' '.join(g) for g in G], chunksize=1)
    raw = [ff(sf.read(f, dtype='float32')[0], 'silenceremove=start_periods=1:start_threshold=-40dB,silenceremove=stop_periods=-1:stop_duration=0.14:stop_threshold=-38dB:stop_silence=0.09:detection=rms') for f in files]
    words = sum(len(l.split()) for l in lines); base = f0(np.concatenate(raw)); p = min(1.36, max(.95, HZ / base)); tot = max(p * .92, (sum(map(len, raw)) / SR) / (words / WPM * 60 - sum(rest))); tempo = tot / p
    a = np.concatenate([np.concatenate([ff(x, f'asetrate={SR * p:.0f},aresample={SR},atempo={tempo:.4f},highpass=f=80,acompressor=threshold=-18dB:ratio=3:attack=5:release=80:makeup=4dB,treble=g=4:f=4000'), np.zeros(int(r * SR), np.float32)]) for x, r in zip(raw, rest)]); a = a / np.abs(a).max() * .9; sf.write(S + '/out/narration.wav', a, SR); end = len(a) / SR
    flat = [[x, None, None] for l in lines for x in l.split()]; hw = hear(a); n1 = lambda x: ''.join(norm(x)); hit = 0
    for m in difflib.SequenceMatcher(None, [n1(w[0]) for w in flat], [n1(w.word) for w in hw], autojunk=False).get_matching_blocks():
        for i in range(m.size): flat[m.a + i][1:] = [hw[m.b + i].start, hw[m.b + i].end]; hit += 1
    i = 0
    while i < len(flat):  # words the listener missed share the space between their neighbours
        if flat[i][1] is None:
            j = i
            while j < len(flat) and flat[j][1] is None: j += 1
            a0 = flat[i - 1][2] if i else 0; b0 = flat[j][1] if j < len(flat) else end - .15; q = max(.06, (b0 - a0) / (j - i))
            for k in range(i, j): flat[k][1:] = [a0 + q * (k - i), a0 + q * (k - i + 1)]
            i = j
        else: i += 1
    for x, y in zip(flat, flat[1:]): y[1] = max(y[1], x[1] + .05); x[2] = y[1] if y[1] - x[2] < .3 else x[2]
    T = []; i = 0
    for l in lines: w = flat[i:i + len(l.split())]; i += len(w); T.append(dict(text=l, start=w[0][1], end=w[-1][2], words=w))
    json.dump(dict(lines=T, end=end + HOLD), open(S + '/out/timing.json', 'w')); print(f'{eng}: {len(lines)} lines, {end:.1f}s, {words / end * 60:.0f} words a minute, pitch x{p:.2f} ({base:.0f} -> {f0(a):.0f} Hz), speed x{tot:.2f}, captions matched {hit}/{len(flat)}')
