"""voice.py <story_dir>: story.txt (one line = one beat) -> out/narration.wav + out/timing.json.
The narrator is Chatterbox (free, MIT), an expressive voice, then pitched up a little and sped up like the trend's voice.
Lines are spoken in groups, so the reading flows; every group is listened back to and spoken again if a word is missing.
ENGINE=chatter (default) | eleven (ElevenLabs "Chris" through the session's network secret for api.elevenlabs.io) ; HZ, WPM, LIVELY, SEED tune it. For a funny story: WPM=215 BREATH=.2 SLOW=.88 and a pauses.json.
The same word three or more times on one line is a chant, said very fast.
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
BREATH = float(os.environ.get('BREATH', .09)); SLOW = float(os.environ.get('SLOW', .92))   # longest pause kept inside a sentence; how far it may slow down
STEP = float(os.environ.get('STEP', .2)); GAP = float(os.environ.get('GAP', .5))
def chant(l): w = norm(l); return len(w) > 2 and len(set(w)) == 1   # "Huss. Huss. Huss." is said in one fast breath, a word every STEP seconds
def band(x, lo, hi): F = np.fft.rfft(x); k = np.fft.rfftfreq(len(x), 1 / SR); F[(k < lo) | (k > hi)] = 0; return np.fft.irfft(F, len(x)).astype(np.float32)
def rapid(x, n):
    """Each word is its first half (breath and vowel) joined to the loudest hiss after it, so the "ss" is still heard at this speed."""
    h = SR // 100; rms = lambda y: np.array([np.sqrt((y[i:i + h] ** 2).mean()) for i in range(0, len(y) - h, h)]); hiss = band(x, 4200, SR / 2); v, s = rms(band(x, 150, 3000)), rms(hiss); on = v > .3 * v.max(); cut = []; i = 0
    fade = lambda c, a, b: c * np.minimum(1, np.minimum(np.arange(len(c)) / a, np.arange(len(c))[::-1] / b))
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j:j + 4].any(): j += 1
            if j - i >= 5:
                p = max(0, i - 3); voc = x[p * h:p * h + int(.5 * STEP * SR)]; e = min(len(s) - 8, j + 16); q = max(range(i + 4, max(i + 5, e)), key=lambda q: s[q:q + 7].sum()); ss = hiss[q * h:q * h + int(.55 * STEP * SR)]
                voc = fade(voc / np.abs(voc).max(), 700, 300); ss = fade(ss / np.sqrt((ss ** 2).mean()) * .26, 250, 400); m = 250; c = np.zeros(len(voc) + len(ss) - m, np.float32); c[:len(voc)] += voc; c[len(voc) - m:] += ss; cut.append(c)
            i = j
        i += 1
    y = np.zeros(int(STEP * n * SR) + int((STEP + .05) * SR), np.float32)  # and a short breath
    for k in range(n): c = cut[k % len(cut)] * (.95 if k % 2 else .82); q = int(k * STEP * SR); c = c[:len(y) - q]; y[q:q + len(c)] += c
    return y
if __name__ == '__main__':
    lines = [l.strip() for l in open(S + '/story.txt') if l.strip()]; os.makedirs(S + '/out/takes', exist_ok=True); G = []; rest = []; new = True
    for l in lines:
        q = chant(l)
        if new or q or len(' '.join(G[-1] + [l])) > 170: G.append([]); rest.append(.06)
        G[-1].append(l.rstrip('.') + '.' if l.endswith('...') else l); new = q or l.endswith('...')
        if l.endswith('...'): rest[-1] = GAP + .14 - 2 * STEP if q else .5   # GAP seconds between two chants
    lines = [l.rstrip('.') + '.' if l.endswith('...') else l for l in lines]; fast = [len(g) == 1 and chant(g[0]) for g in G]
    with get_context('spawn').Pool(2) as P: files = P.map(take, [' '.join((g[0].split() * 3)[:3]) if q else ' '.join(g) for g, q in zip(G, fast)], chunksize=1)
    raw = [ff(sf.read(f, dtype='float32')[0], 'silenceremove=start_periods=1:start_threshold=-40dB,silenceremove=stop_periods=-1:stop_duration=' + str(max(.14, BREATH)) + ':stop_threshold=-38dB:stop_silence=' + str(BREATH) + ':detection=rms') for f in files]
    slow = [x for x, q in zip(raw, fast) if not q]; words = sum(len(' '.join(g).split()) for g, q in zip(G, fast) if not q); base = f0(np.concatenate(slow)); p = min(1.36, max(.95, HZ / base)); tot = max(p * SLOW, (sum(map(len, slow)) / SR) / (words / WPM * 60 - sum(rest))); tempo = tot / p
    out = []; at = []; n = 0; word = 0
    for x, r, g, q in zip(raw, rest, G, fast):
        k = len(' '.join(g).split()); x = ff(x, f'asetrate={SR * p:.0f},aresample={SR},atempo={tempo:.4f},highpass=f=80,acompressor=threshold=-18dB:ratio=3:attack=5:release=80:makeup=4dB,treble=g=4:f=4000')
        if q: x = rapid(x, k); at.append((word, k, n / SR))
        x = np.concatenate([x, np.zeros(int(r * SR), np.float32)]); out.append(x); n += len(x); word += k
    a = np.concatenate(out); a = a / np.abs(a).max() * .9; sf.write(S + '/out/narration.wav', a, SR); end = len(a) / SR
    flat = [[x, None, None] for l in lines for x in l.split()]; hw = hear(a); n1 = lambda x: ''.join(norm(x)); hit = 0
    for m in difflib.SequenceMatcher(None, [n1(w[0]) for w in flat], [n1(w.word) for w in hw], autojunk=False).get_matching_blocks():
        for i in range(m.size): flat[m.a + i][1:] = [hw[m.b + i].start, hw[m.b + i].end]; hit += 1
    for w0, k, t0 in at:
        for i in range(k): flat[w0 + i][1:] = [t0 + STEP * i, t0 + STEP * (i + 1)]
    i = 0
    while i < len(flat):  # words the listener missed share the space between their neighbours
        if flat[i][1] is None:
            j = i
            while j < len(flat) and flat[j][1] is None: j += 1
            a0 = flat[i - 1][2] if i else 0; b0 = flat[j][1] if j < len(flat) else end - .15; q = max(.06, (b0 - a0) / (j - i))
            for k in range(i, j): flat[k][1:] = [a0 + q * (k - i), a0 + q * (k - i + 1)]
            i = j
        else: i += 1
    locked = {w0 + i for w0, k, _ in at for i in range(k)}
    for i, (x, y) in enumerate(zip(flat, flat[1:])):
        if i + 1 not in locked: y[1] = max(y[1], x[1] + .05)
        x[2] = y[1] if y[1] - x[2] < .3 else x[2]
    T = []; i = 0
    for l in lines: w = flat[i:i + len(l.split())]; i += len(w); T.append(dict(text=l, start=w[0][1], end=w[-1][2], words=w))
    # pauses.json {"all": .1, "16": .6}: extra silence after every line, and after line 16 (counted from 0), so a joke can land
    if os.path.exists(S + '/pauses.json'):
        Q = json.load(open(S + '/pauses.json')); parts = []; last = 0; add = 0; old = [(t['start'], t['end']) for t in T]
        for i, t in enumerate(T):
            for w in t['words']: w[1] += add; w[2] += add
            t['start'], t['end'] = t['words'][0][1], t['words'][-1][2]
            if i + 1 == len(T): break
            x = Q.get(str(i), Q.get('all', 0)); lo = max(last, int((old[i][1] - .12) * SR)); hi = int((old[i + 1][0] + .08) * SR); h = SR // 100
            c = min(range(lo, max(lo + 1, hi), h // 2), key=lambda q: float((a[q:q + h] ** 2).mean())) + h // 2; parts += [a[last:c], np.zeros(int(x * SR), np.float32)]; last = c; add += int(x * SR) / SR
        a = np.concatenate(parts + [a[last:]]); sf.write(S + '/out/narration.wav', a, SR); end = len(a) / SR
    json.dump(dict(lines=T, end=end + HOLD), open(S + '/out/timing.json', 'w')); print(f'{eng}: {len(lines)} lines, {end:.1f}s, {words / end * 60:.0f} words a minute, pitch x{p:.2f} ({base:.0f} -> {f0(a):.0f} Hz), speed x{tot:.2f}, captions matched {hit}/{len(flat)}')
