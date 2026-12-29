"""Everything around the 3D render. A video is one folder holding video.json and scene.py.

  python make.py lint   <folder>     check the script and facts BEFORE any work
  python make.py voice  <folder>     am_adam voice + exact word times -> voice.wav, words.json; prints the times to plan shots
  python make.py finish <folder>     frames/ + captions + labels + sound -> <key>.mp4 and <key>_thumb.jpg
  python make.py check  <file.mp4>   quality gate: prints PASS or every FAIL, writes a contact sheet
  python make.py times  <folder>     print word times again

video.json: channel (wwhi | htg | hth), key, script, title, description, pin, facts [{claim, source, checked: "YYYY-MM-DD"}]
optional:   speed 1.12, yellow [words], sfx [{kind, t, gain}], labels [{text, t0, t1, x, y}], thumb {t, text}, music_level .08,
            hth only: names [L, R], rounds [[name, left, right, "L"|"R"|"B"], ...], winner "L"|"R"|"D"   """
import difflib, json, math, os, re, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); W, H, FPS, SR = 1080, 1920, 30, 48000
MODELS = os.environ.get('STUDIO_MODELS', '/tmp/studio-models'); YEL = (255, 212, 0)


def load(d): return json.load(open(os.path.join(d, 'video.json')))
def norm(w): return re.sub(r'[^a-z0-9]', '', w.lower())


# ------------------------------------------------------------------ script checks
def lint(d):
    c = load(d); s = c['script'].strip(); bad = []; warn = []; n = len(s.split()); low = s.lower(); first = re.split(r'(?<=[.?!])\s', s)[0]
    if not 45 <= n <= 85: bad.append(f'script is {n} words; aim for 50-80 (17-28 s)')
    if len(first.split()) > 14: bad.append(f'first line is {len(first.split())} words; 14 at most, so it lands inside 3 s')
    for x in ('follow for', 'subscribe', 'like and', 'comment below', 'in this video', 'welcome', "let's find out", 'let’s find out', 'did you know'):
        if x in low: bad.append(f'remove "{x}": viewers leave on it')
    long_ = [x for x in re.split(r'(?<=[.?!])\s', s) if len(x.split()) > 18]
    if long_: warn.append(f'long sentence, split it: "{long_[0][:60]}..."')
    for x in re.findall(r'[×⅔½¼→✓✗]', s + ' '.join(l['text'] for l in c.get('labels', []))): bad.append(f'symbol {x} may not show in the caption font: write it in words')
    nums = [x for x in re.findall(r'\d[\d,.]*', s)]; F = c.get('facts', []); blob = ' '.join(f['claim'] for f in F)
    miss = [x.rstrip('.,') for x in nums if x.rstrip('.,') not in blob]
    if miss: bad.append(f'numbers in the script with no fact entry: {miss}')
    if not F: bad.append('no facts listed: every claim needs a source')
    for f in F:
        if not str(f.get('source', '')).startswith('http'): bad.append(f'fact has no source link: {f["claim"][:60]}')
        if not f.get('checked'): bad.append(f'fact has no checked date: {f["claim"][:60]}')
    t = c.get('title', '')
    if not 10 <= len(t) <= 60: bad.append(f'title is {len(t)} characters; 60 at most')
    if not c.get('pin', '').strip().endswith(('?', '🙋', '👇')) and '?' not in c.get('pin', ''): bad.append('pinned comment must be a question')
    if '#' not in c.get('description', ''): warn.append('description has no hashtags')
    ch = c.get('channel')
    if ch == 'htg':
        if not t.lower().startswith('how to'): bad.append('How To Guide titles start "How to" (people search for them)')
        if not first.lower().startswith('how to'): warn.append('say "How to ..." in the first line')
    elif ch == 'wwhi':
        if not re.match(r'(what (would|if|happens)|could|can )', t.lower()): warn.append('title usually starts "What if"')
    elif ch == 'hth':
        R = c.get('rounds', []); w = c.get('winner'); L_ = sum(r[3] == 'L' for r in R); R_ = sum(r[3] == 'R' for r in R)
        true = 'L' if L_ > R_ else 'R' if R_ > L_ else 'D'
        if not 2 <= len(R) <= 5: bad.append('2 to 5 rounds')
        if w != true: bad.append(f'winner says {w} but the rounds add up to {true} ({L_}-{R_})')
        run = [r[3] for r in R]
        if len(run) >= 3 and abs(sum((x == 'L') - (x == 'R') for x in run[:-1])) > 1: warn.append('it is decided before the last round: reorder so the last round settles it')
        if c.get('names') and not all(any(q.lower()[:5] in low for q in x.split()) for x in c['names']): bad.append('both names must be spoken')
    else: bad.append('channel must be wwhi, htg or hth')
    for b in bad: print('FAIL ', b)
    for b in warn: print('LOOK ', b)
    print('SCRIPT', 'PASS' if not bad else 'NOT READY', f'({n} words, about {n / 3.0:.0f} s)'); return not bad


# ------------------------------------------------------------------ voice and word times
def voice(d):
    import soundfile as sf
    from kokoro_onnx import Kokoro
    c = load(d); k = Kokoro(f'{MODELS}/kokoro-v1.0.onnx', f'{MODELS}/voices-v1.0.bin'); A = []; sr = 24000
    for p in [x for x in re.split(r'(?<=[.?!…])\s+', c.get('spoken', c['script']).strip()) if x]:
        a, sr = k.create(p, voice='am_adam', speed=c.get('speed', 1.12), lang='en-us'); nz = np.nonzero(np.abs(a) > .008)[0]; a = a[max(0, nz[0] - 200):nz[-1] + 1200]; A += [a, np.zeros(int(sr * (.20 if p[-1] in '?…' else .11)), np.float32)]
    a = np.concatenate(A); sf.write(f'{d}/voice.wav', a, sr); heard = _hear(a, sr); S_ = c['script'].split(); T = _align(S_, heard)
    m = difflib.SequenceMatcher(None, [norm(w) for w in c.get('spoken', c['script']).split()], [norm(w['w']) for w in heard], autojunk=False); odd = [(S_[i1:i2] if len(S_) >= i2 else '', [w['w'] for w in heard[j1:j2]]) for op, i1, i2, j1, j2 in m.get_opcodes() if op != 'equal']
    json.dump(dict(dur=round(len(a) / sr, 2), words=[dict(w=w, a=round(x, 2), b=round(y, 2)) for w, (x, y) in zip(S_, T)]), open(f'{d}/words.json', 'w'), indent=0); times(d)
    if odd: print('HEARD DIFFERENTLY (fine for numbers and units; anything else: respell it in "spoken"):', odd)


def _hear(a, sr):
    from faster_whisper import WhisperModel
    n = int(len(a) * 16000 / sr); x = np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a).astype(np.float32); seg, _ = WhisperModel('small.en', device='cpu', compute_type='int8').transcribe(x, word_timestamps=True, beam_size=5)
    return [dict(w=w.word.strip(), a=float(w.start), b=float(w.end)) for s in seg for w in s.words]


def _align(S_, heard):
    m = difflib.SequenceMatcher(None, [norm(w) for w in S_], [norm(w['w']) for w in heard], autojunk=False); T = [None] * len(S_)
    for a, b, n in m.get_matching_blocks():
        for k in range(n): T[a + k] = (heard[b + k]['a'], heard[b + k]['b'])
    i = 0
    while i < len(S_):
        if T[i] is None:
            k = i
            while k < len(S_) and T[k] is None: k += 1
            a = T[i - 1][1] if i else 0.; b = T[k][0] if k < len(S_) else (heard[-1]['b'] if heard else a + .3 * (k - i)); b = max(b, a + .05); q = (b - a) / (k - i)
            for j in range(i, k): T[j] = (a + q * (j - i), a + q * (j - i + 1))
            i = k
        else: i += 1
    return T


def times(d):
    j = json.load(open(f'{d}/words.json')); line = []
    for w in j['words']:
        line.append(w)
        if w['w'][-1] in '.?!…': print(f"{line[0]['a']:6.2f}  " + ' '.join(f"{x['w']}" for x in line)); line = []
    if line: print(f"{line[0]['a']:6.2f}  " + ' '.join(x['w'] for x in line))
    print(f"voice ends {j['dur']:.2f} s")


def at(d, phrase, nth=0):
    """start time of a phrase; import this in scene.py so shots follow the voice"""
    w = json.load(open(f'{d}/words.json'))['words']; q = [norm(x) for x in phrase.split()]; hits = [i for i in range(len(w) - len(q) + 1) if [norm(x['w']) for x in w[i:i + len(q)]] == q]
    if len(hits) <= nth: raise SystemExit(f'phrase not in the script: {phrase!r} (match {nth})')
    return w[hits[nth]]['a']
def length(d): return math.ceil((json.load(open(f'{d}/words.json'))['dur'] + .10) * FPS) / FPS


# ------------------------------------------------------------------ captions, labels, sound
def _font(sz):
    from PIL import ImageFont
    return ImageFont.truetype(f'{HERE}/fonts/Anton-Regular.ttf', sz)
def _groups(words, yellow):
    G = []; cur = []
    for i, w in enumerate(words):
        cur.append(w); nxt = words[i + 1]['w'] if i + 1 < len(words) else ''; ln = len(' '.join(x['w'] for x in cur)); unit = re.search(r'\d', w['w']) and re.match(r'(metre|second|minute|hour|day|year|per|percent|kilo|km|kg|degree|time|mile|litre|million|billion|thousand|newton|psi)', nxt.lower())
        if (len(cur) >= 3 or ln >= 14 or re.search(r'[.,?!:;…]$', w['w']) or ln + len(nxt) + 1 > 17) and not (unit and ln + len(nxt) < 22): G.append(cur); cur = []
    if cur: G.append(cur)
    out = []
    for i, g in enumerate(G): out.append(dict(a=max(0, g[0]['a'] - .04), b=G[i + 1][0]['a'] - .04 if i + 1 < len(G) and G[i + 1][0]['a'] - g[-1]['b'] < .6 else g[-1]['b'] + .25, w=[x['w'].rstrip('.,;:') for x in g], y=[bool(re.search(r'\d', x['w'])) or norm(x['w']) in yellow for x in g]))
    out[0]['a'] = 0; return out
def _cap_img(g, size=92):
    from PIL import Image, ImageDraw, ImageFilter
    f = _font(size); sp = f.getlength(' ') * 1.1; ws = [f.getlength(w.upper()) for w in g['w']]
    while sum(ws) + sp * (len(ws) - 1) > W - 150: size -= 4; f = _font(size); sp = f.getlength(' ') * 1.1; ws = [f.getlength(w.upper()) for w in g['w']]
    im = Image.new('RGBA', (W, 170)); q = ImageDraw.Draw(im); x = (W - sum(ws) - sp * (len(ws) - 1)) / 2
    for w, l, y in zip(g['w'], ws, g['y']): q.text((x, 85), w.upper(), font=f, fill=YEL if y else (255, 255, 255), stroke_width=7, stroke_fill=(0, 0, 0), anchor='lm'); x += l + sp
    sh = Image.new('RGBA', im.size); sh.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * .55))); sh.alpha_composite(im); return sh
def _label_img(t, size=64):
    from PIL import Image, ImageDraw
    f = _font(size); w = int(f.getlength(t.upper())) + 56; im = Image.new('RGBA', (w, int(size * 1.7))); q = ImageDraw.Draw(im); q.rounded_rectangle([0, 0, w - 1, im.height - 1], 18, fill=(10, 14, 22, 205)); q.text((w / 2, im.height / 2), t.upper(), font=f, fill=(255, 255, 255), anchor='mm'); return im
CAPY = 1330
class Overlay:
    def __init__(s, c, words): s.G = _groups(words, {norm(x) for x in c.get('yellow', [])}); s.im = [_cap_img(g) for g in s.G]; s.L = [(l, _label_img(l['text'], l.get('size', 64))) for l in c.get('labels', [])]
    def draw(s, im, t):
        from PIL import Image
        im = im.convert('RGBA')
        for l, p in s.L:
            if l['t0'] <= t < l['t1']:
                k = min(1, (t - l['t0']) / .12, (l['t1'] - t) / .10 + .01); q = p.copy(); q.putalpha(q.getchannel('A').point(lambda v: int(v * max(0, k)))); im.alpha_composite(q, (max(24, min(W - q.width - 24, int(l.get('x', W // 2) - q.width / 2))), int(l.get('y', 330) + (1 - k) * 14)))
        for g, p in zip(s.G, s.im):
            if g['a'] <= t < g['b']:
                k = min(1, (t - g['a']) / .09); z = .90 + .10 * k; q = p if z > .995 else p.resize((int(W * z), int(170 * z)), Image.BICUBIC); im.alpha_composite(q, ((W - q.width) // 2, CAPY - q.height // 2)); break
        return im.convert('RGB')


SFX = dict(whoosh='short-video-whoosh-01', impact='short-video-impact-01', reveal='reveal-impact-01', boom='cinematic-boom-01', cheer='crowd-cheer-43', applause='crowd-applause-01', ooh='crowd-ooh-01', groan='crowd-groan-01', boing='cartoon-boing-01', pop='cartoon-pop-01', whistle='cartoon-slide-whistle-01', fail='feedback-fail-04', riser='transition-riser-01', sparkle='sparkle', flyby='spaceship-flyby-01')
def _aud(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).copy()
def _made(kind, d=1.0):
    """sounds built from maths: heartbeat, kick, footsteps are layered real-world shapes; rumble/wind/underwater are beds"""
    r = np.random.default_rng(3); n = int(d * SR); t = np.arange(n) / SR; nz = r.normal(0, 1, n); lp = lambda x, k: np.convolve(x, np.ones(k) / k, 'same')
    if kind == 'heartbeat': b = lambda t0, f: np.where(t > t0, np.sin(2 * np.pi * f * (t - t0)) * np.exp(-(t - t0) * 22), 0); return (b(0, 52) + .7 * b(.22, 62)).astype(np.float32)
    if kind == 'kick': return ((np.sin(2 * np.pi * 95 * t * np.exp(-t * 5)) * np.exp(-t * 28) + .5 * lp(nz, 6) * np.exp(-t * 60)) * 1.0).astype(np.float32)
    if kind == 'step': return ((lp(nz, 14) * 2.2 * np.exp(-t * 55) + .5 * np.sin(2 * np.pi * 80 * t) * np.exp(-t * 45)) * .8).astype(np.float32)
    if kind in ('rumble', 'underwater'): x = lp(lp(nz, 260), 260); return (x / np.abs(x).max() * np.minimum(1, np.minimum(t / .2, (d - t) / .3))).astype(np.float32)
    if kind == 'wind': x = lp(nz, 26) * (.6 + .4 * np.sin(t * 2.1)); return (x / np.abs(x).max() * np.minimum(1, np.minimum(t / .3, (d - t) / .3))).astype(np.float32)
    raise SystemExit(f'unknown sound {kind}: use {sorted(SFX)} or heartbeat, kick, step, rumble, wind, underwater')
def sound(d, c, dur, cuts):
    import soundfile as sf
    n = int(dur * SR); v = _aud(f'{d}/voice.wav')[:n]; v = np.pad(v, (0, n - len(v))); rms = lambda x: float(np.sqrt(np.mean(x[np.abs(x) > 1e-3] ** 2)) + 1e-9) if np.any(np.abs(x) > 1e-3) else 1.; v = v / rms(v) * .12; fx = np.zeros(n, np.float32)
    def add(x, t, g):
        i = int(t * SR); x = x[-i:] if i < 0 else x; i = max(0, i); j = min(n, i + len(x))
        if i < n: fx[i:j] += x[:j - i] / (np.abs(x).max() + 1e-9) * g
    w = _aud(f'{HERE}/audio/{SFX["whoosh"]}.mp3'); pk = int(np.argmax(np.abs(w))) / SR
    for q in cuts if c.get('cut_whoosh', False) else []: add(w, q - pk, .10)
    for e in c.get('sfx', []): x = _aud(f'{HERE}/audio/{SFX[e["kind"]]}.mp3') if e['kind'] in SFX else _made(e['kind'], e.get('d', .6)); add(x, e['t'] - (len(x) / SR if e['kind'] == 'riser' else 0), e.get('gain', .22))
    m = _aud(f'{HERE}/audio/music.mp3'); m = np.tile(m, math.ceil(n / len(m)))[:n]; t = np.arange(n) / SR; m = m / rms(m) * .12 * c.get('music_level', .08) * np.minimum(1, np.minimum(t / .15, (dur - t) / .35))
    env = np.convolve(np.abs(v), np.ones(4800) / 4800, 'same'); y = v + (m + fx) * (1 - .35 * np.clip(env / (env.max() + 1e-9) * 3, 0, 1)); sf.write(f'{d}/pre.wav', y / max(1, np.abs(y).max() / .97), SR)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{d}/pre.wav', '-af', 'loudnorm=I=-14.5:TP=-1.5:LRA=9', '-ar', str(SR), '-ac', '2', f'{d}/mix.wav'], check=True)


def finish(d):
    from PIL import Image
    c = load(d); j = json.load(open(f'{d}/words.json')); dur = length(d); n = round(dur * FPS); F = [f'{d}/frames/f{i:04d}.jpg' for i in range(n)]; miss = [i for i, f in enumerate(F) if not os.path.exists(f)]
    if miss: raise SystemExit(f'{len(miss)} of {n} frames missing (first {miss[0]}): run scene.py --frames again')
    cuts = json.load(open(f'{d}/cuts.json')) if os.path.exists(f'{d}/cuts.json') else []; sound(d, c, dur, cuts); o = Overlay(c, j['words']); out = f"{d}/{c['key']}.mp4"
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', f'{d}/mix.wav', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-t', str(dur), '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i, f in enumerate(F): enc.stdin.write(o.draw(Image.open(f).convert('RGB').resize((W, H), Image.LANCZOS), i / FPS).tobytes())
    enc.stdin.close()
    if enc.wait(): raise SystemExit('encoding failed')
    th = c.get('thumb', {}); im = Image.open(F[min(n - 1, round(th.get('t', 0) * FPS))]).convert('RGB').resize((W, H), Image.LANCZOS).convert('RGBA')
    if th.get('text'):
        y = th.get('y', 300)
        for ln in th['text'].split('\n'): g = _cap_img(dict(w=ln.split(), y=[norm(x) in {norm(z) for z in th.get('yellow', [])} for x in ln.split()]), 150); im.alpha_composite(g, (0, y)); y += 165
    im.convert('RGB').save(f"{d}/{c['key']}_thumb.jpg", quality=90); print('wrote', out); return check(out)


# ------------------------------------------------------------------ quality gate
def check(p):
    from PIL import Image
    r = lambda *a: subprocess.run(a, capture_output=True, text=True); j = json.loads(r('ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', p).stdout); v = [s for s in j['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in j['streams'] if s['codec_type'] == 'audio']; dur = float(j['format']['duration']); bad = []; warn = []
    if (v['width'], v['height']) != (W, H): bad.append(f"size {v['width']}x{v['height']}, needs 1080x1920")
    if v['r_frame_rate'] != '30/1': bad.append(f"frame rate {v['r_frame_rate']}")
    if not 14 <= dur <= 32: bad.append(f'length {dur:.1f} s (14-32)')
    if not a: bad.append('no sound')
    else:
        e = r('ffmpeg', '-nostats', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-').stderr; I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]); pk = float(re.findall(r'Peak:\s+(-?[\d.]+)', e)[-1])
        if not -16.5 <= I <= -13: bad.append(f'loudness {I} LUFS (-16.5 to -13)')
        if pk > -.5: bad.append(f'sound peaks at {pk} dB: will distort')
        s = r('ffmpeg', '-nostats', '-i', p, '-af', 'silencedetect=n=-38dB:d=0.7', '-f', 'null', '-').stderr; q = re.findall(r'silence_start: ([\d.]+)', s)
        if q: warn.append(f'silence at {q} s')
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', 'scale=108:192', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout; X = np.frombuffer(raw, np.uint8).reshape(-1, 192, 108, 3).astype(np.float32); G = X.mean(3); M = np.ones((192, 108), bool); M[int(192 * .645):int(192 * .745)] = False   # ignore captions
    df = np.array([np.abs(b - a)[M].mean() for a, b in zip(G, G[1:])]); med = np.median(df) + .2; cuts = [i + 1 for i in range(len(df)) if df[i] > 9 and df[i] > 5 * max(np.median(df[max(0, i - 6):i + 7]), .3)]
    cj = os.path.join(os.path.dirname(os.path.abspath(p)), 'cuts.json')
    if os.path.exists(cj): cuts = [round(x * 30) for x in json.load(open(cj))]   # known cuts beat guessing
    if G[0].std() < 14: bad.append('first frame is nearly empty')
    if G[0].mean() < 14: warn.append('first frame is very dark')
    if df[:9].mean() < .25: bad.append('nothing moves in the first 0.3 s')
    still = [round(i / 30, 1) for i in range(0, len(df) - 45, 15) if df[i:i + 45].mean() < .12]
    if still: bad.append(f'frozen for 1.5 s at {still} s')
    blk = [round(i / 30, 1) for i in range(0, len(G), 5) if G[i][M].mean() < 4]
    if blk: bad.append(f'black at {blk[:5]} s')
    single = [i for i in range(1, len(G) - 1) if df[i - 1] > 12 and df[i] > 12 and np.abs(G[i + 1] - G[i - 1])[M].mean() < 3]
    if single: bad.append(f'one-frame flash (wrong frame) at frames {single}')
    gaps = np.diff([0, *cuts, len(G)]) / 30
    if gaps.max() > 5: warn.append(f'one shot lasts {gaps.max():.1f} s')
    loop = np.abs(G[0] - G[-1])[M].mean(); idx = np.linspace(0, len(X) - 3, 24).astype(int); sh = Image.new('RGB', (12 * 160, 2 * 284))
    for k, i in enumerate(idx): f = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{i / 30:.3f}', '-i', p, '-frames:v', '1', '-vf', 'scale=160:284', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout; f and sh.paste(Image.frombytes('RGB', (160, 284), f), (k % 12 * 160, k // 12 * 284))
    o = p[:-4] + '_check.jpg'; sh.save(o, quality=88)
    for b in bad: print('FAIL ', b)
    for b in warn: print('LOOK ', b)
    print(f"{'PASS' if not bad else 'FAIL'}  {os.path.basename(p)}  {dur:.1f} s, {len(cuts) + 1} shots, longest {gaps.max():.1f} s, movement {df.mean():.1f}, loop difference {loop:.0f}\nNow open {o} and look at it: this gate cannot see wrong anatomy, wrong facts or ugly poses."); return not bad


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('lint', 'voice', 'times', 'finish', 'check'): sys.exit(__doc__)
    sys.exit(0 if globals()[sys.argv[1]](sys.argv[2].rstrip('/')) in (None, True) else 1)
