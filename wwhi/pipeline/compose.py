"""Overlay + audio pass: captions, hook pill, zoom punches, progress bar, end card, SFX, music.

  python compose.py <video.json>                      # joins build/<id>/shots/*.mp4 -> out/<name>.mp4
  python compose.py <video.json> --still 12.3 in.png out.png   # overlays on one rendered still
Needs: numpy, pillow, soundfile, ffmpeg on PATH.
"""
import json, os, re, sys, subprocess, math, difflib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from config import ROOT, FONTS, OUT, W, H, FPS

YEL = (255, 212, 0); CYAN = (0, 200, 255); WHITE = (255, 255, 255)
ANTON = os.path.join(FONTS, 'Anton-Regular.ttf'); MONT = os.path.join(FONTS, 'Montserrat.ttf')
_fc = {}


def font(path, size, wt=900):
    k = (path, size, wt)
    if k not in _fc:
        f = ImageFont.truetype(path, size)
        if path == MONT:
            try: f.set_variation_by_axes([wt])
            except Exception: pass
        _fc[k] = f
    return _fc[k]


# ------------------------------------------------------------------ captions
def norm(w):
    return re.sub(r'[^a-z0-9]', '', w.lower().replace('metres', 'meters').replace('metre', 'meter'))


def align_words(script, words):
    """Give every script word a time from the whisper words (spelling/numbers come from the script)."""
    S = script.split(); ns = [norm(w) for w in S]; nw = [norm(w['w']) for w in words]
    sm = difflib.SequenceMatcher(None, ns, nw, autojunk=False)
    t = [None] * len(S)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n): t[a + k] = (words[b + k]['a'], words[b + k]['b'])
    # fill gaps by interpolation between known neighbours
    for i in range(len(S)):
        if t[i] is None:
            j = i - 1; k = i + 1
            while k < len(S) and t[k] is None: k += 1
            a = t[j][1] if j >= 0 and t[j] else 0.0
            b = t[k][0] if k < len(S) and t[k] else a + 0.4 * (k - j)
            span = (b - a) / (k - j)
            for q in range(i, k): t[q] = (a + span * (q - j - 1), a + span * (q - j))
    return list(zip(S, t))


def is_num(w): return bool(re.search(r'\d', w))


def group(tw, maxw=3, maxc=15):
    caps, cur = [], []
    for i, (w, (a, b)) in enumerate(tw):
        cur.append((w, a, b))
        txt = ' '.join(x[0] for x in cur)
        nxt = tw[i + 1][0] if i + 1 < len(tw) else ''
        brk = (len(cur) >= maxw or len(txt) >= maxc or re.search(r'[.,?!:…]$', w)
               or (nxt and len(txt) + len(nxt) + 1 > maxc))
        if is_num(w) and nxt and re.match(r'metres?|seconds?|m\b', nxt.lower()) and len(cur) < maxw + 1:
            brk = False   # keep "100 metre" / "9.58 seconds" together
        if brk:
            caps.append(cur); cur = []
    if cur: caps.append(cur)
    out = []
    for i, c in enumerate(caps):
        a = c[0][1] - 0.05
        b = caps[i + 1][0][1] - 0.05 if i + 1 < len(caps) else c[-1][2] + 0.4
        words = [x[0] for x in c]
        # highlight: numbers (+unit), else the longest key word if >=5 letters
        hl = set(k for k, w in enumerate(words) if is_num(w))
        for k in list(hl):
            if k + 1 < len(words) and re.match(r'metres?|seconds?', words[k + 1].lower()): hl.add(k + 1)
        for k, w in enumerate(words):
            if norm(w) in KEY: hl.add(k)
        out.append(dict(a=a, b=b, words=[w.replace('…', '...') for w in words], hl=sorted(hl)))
    # merge captions shorter than 0.4 s into the next one when it still fits
    i = 0
    while i < len(out) - 1:
        c, n = out[i], out[i + 1]
        dt = c['b'] - c['a']; nw = len(c['words']) + len(n['words']); nc = len(' '.join(c['words'] + n['words']))
        if (dt < 0.4 and nw <= 4 and nc <= 19) or (dt < 0.3 and nw <= 5 and nc <= 22):
            off = len(c['words'])
            out[i] = dict(a=c['a'], b=n['b'], words=c['words'] + n['words'], hl=c['hl'] + [h + off for h in n['hl']])
            del out[i + 1]
        else: i += 1
    return out


KEY = set()


_cap = {}


ZACK = False   # Zack D Films captions: white sentence case, soft shadow, no yellow (cfg "cap_style": "zack")


def caption_img(c, size=104, stroke=9):
    k = (tuple(c['words']), tuple(c['hl']))
    if k in _cap: return _cap[k]
    if ZACK: size, stroke = 78, 3
    f = font(MONT, size, 700) if ZACK else font(ANTON, size)
    words = list(c['words']) if ZACK else [w.upper() for w in c['words']]
    sp = f.getlength(' ')
    ws = [f.getlength(w) for w in words]; tw = sum(ws) + sp * (len(words) - 1)
    lines = [list(range(len(words)))]
    if tw > W - 120:  # wrap into two lines
        acc = 0; cut = 1
        for i, w in enumerate(ws):
            acc += w + sp
            if acc > tw / 2: cut = max(1, i); break
        lines = [list(range(cut)), list(range(cut, len(words)))]
    lh = int(size * 1.18); im = Image.new('RGBA', (W, lh * len(lines) + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for li, idx in enumerate(lines):
        lw = sum(ws[i] for i in idx) + sp * (len(idx) - 1); x = (W - lw) / 2; y = 20 + li * lh
        for i in idx:
            col = WHITE if ZACK else (YEL if i in c['hl'] else WHITE)
            d.text((x, y), words[i], font=f, fill=col, stroke_width=stroke, stroke_fill=(30, 30, 30) if ZACK else (0, 0, 0))
            x += ws[i] + sp
    sh = im.filter(ImageFilter.GaussianBlur(6)); a = np.array(sh); a[..., :3] = 0; a[..., 3] = (a[..., 3] * 0.55).astype(np.uint8)
    out = Image.alpha_composite(Image.fromarray(a).transform(im.size, Image.AFFINE, (1, 0, -4, 0, 1, -6)), im)
    _cap[k] = out
    return out


def pop(q):  # ease-out-back for caption pop-in
    q = max(0.0, min(1.0, q)); c1 = 1.7; return 1 + (c1 + 1) * (q - 1) ** 3 + c1 * (q - 1) ** 2


# ------------------------------------------------------------------ UI pieces
def pill(text, size, fill=YEL, tc=(20, 15, 10), pad=46, fnt=None, arrow=False):
    f = font(fnt or ANTON, size); tw = f.getlength(text); h = int(size * 1.75)
    im = Image.new('RGBA', (int(tw + pad * 2 + (40 if arrow else 0)), h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, h - 1], h // 2, fill=fill + (255,))
    d.text((pad, h / 2), text, font=f, fill=tc, anchor='lm')
    if arrow:
        bx = im.width - pad + 4; d.polygon([(bx - 14, h / 2 - 8), (bx + 14, h / 2 - 8), (bx, h / 2 + 12)], fill=tc)
    return im


def paste_c(base, im, cx, cy, a=1.0, s=1.0):
    if s != 1.0: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BICUBIC)
    if a < 1.0:
        im = im.copy(); al = np.array(im.getchannel('A')).astype(np.float32) * a; im.putalpha(Image.fromarray(al.astype(np.uint8)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def zoom(img, z, cx=W / 2, cy=H / 2):
    if abs(z - 1) < 1e-3: return img
    cw, ch = W / z, H / z
    x0 = min(max(cx - cw / 2, 0), W - cw); y0 = min(max(cy - ch / 2, 0), H - ch)
    return img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))


class Overlay:
    def __init__(self, cfg, words):
        global ZACK; ZACK = cfg.get('cap_style') == 'zack'
        self.cfg = cfg; self.vend = words['dur']
        self.dur = cfg.get('total', self.vend + 2.8)
        KEY.update(norm(k) for k in cfg.get('keywords', []))
        self.caps = group(align_words(cfg['script'], words['words']))
        self.cuts = cfg.get('cuts', [])
        hk = pill(cfg['hook'].upper(), 104, pad=64)
        if hk.width > W - 70:   # keep long hooks on screen
            k = (W - 70) / hk.width; hk = hk.resize((int(hk.width * k), int(hk.height * k)), Image.LANCZOS)
        self.hook = hk
        self.extras = cfg.get('extras', [])

    def frame(self, img, t):
        img = img.convert('RGBA')
        # zoom punches: opening 1.18 -> 1.0 over .35 s; 1.045 for .2 s on each caption start
        z = 1.0
        if t < 0.35: z *= 1 + 0.18 * (1 - t / 0.35) ** 2
        cs = [c['a'] for c in self.caps if c['a'] <= t]
        if cs and t - cs[-1] < 0.2 and t < self.vend and not ZACK: z *= 1 + 0.045 * (1 - (t - cs[-1]) / 0.2) ** 2
        img = zoom(img, z)
        # flash on cuts
        dc = min([t - c for c in self.cuts if c <= t] or [9])
        if dc < 0.08 and self.cfg.get('flash', True):
            img = Image.blend(img, Image.new('RGBA', (W, H), (255, 255, 255, 255)), 0.35 * (1 - dc / 0.08))
        end = t > self.vend + 0.2 and bool(self.cfg.get('end_q'))
        for e in self.extras:
            if e['a'] <= t < e['b'] and not end: self.extra(img, e, t)
        if end:
            q = t - self.vend - 0.2
            img = Image.alpha_composite(img, Image.new('RGBA', (W, H), (4, 8, 22, int(150 * min(1, q / 0.3)))))
            self.end_card(img, q)
        else:
            for c in self.caps:
                if c['a'] <= t < c['b']:
                    ci = caption_img(c); s = pop((t - c['a']) / 0.16) * 0.85 + 0.15 if t - c['a'] < 0.16 and not ZACK else 1.0
                    paste_c(img, ci, W / 2, int(H * 0.70), s=s); break
        if t < 2.5:
            a = min(1, (t - 0.1) / 0.2) if t > 0.1 else 0
            a = min(a, (2.5 - t) / 0.25)
            paste_c(img, self.hook, W / 2, 200, a=max(0, a), s=1 + 0.035 * math.sin(t * 9))
        d = ImageDraw.Draw(img)
        d.rectangle([0, H - 10, W, H], fill=(255, 255, 255, 60)); d.rectangle([0, H - 10, int(W * min(1, t / self.dur)), H], fill=CYAN + (255,))
        return img.convert('RGB')

    def extra(self, img, e, t):
        q = t - e['a']; a = min(1, q / 0.15, (e['b'] - t) / 0.15)
        k = e['kind']
        if k == 'rewind':
            ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
            for y in range(0, H, 6): d.line([0, y, W, y], fill=(0, 0, 0, 40))
            off = int((t * 900) % H); d.rectangle([0, off, W, off + 26], fill=(255, 255, 255, 40))
            img.alpha_composite(ov)
            if int(t * 3) % 2 == 0 or q < 0.4:
                paste_c(img, pill('◀◀  REWIND', 56, fill=(20, 20, 20), tc=WHITE, fnt=MONT), W / 2, 420, a=a)
        elif k == 'label':
            paste_c(img, pill(e['text'], e.get('size', 46), fill=tuple(e.get('fill', YEL)), tc=tuple(e.get('tc', (20, 15, 10)))),
                    e.get('x', W / 2), e.get('y', 420), a=a, s=pop(q / 0.2) if q < 0.2 else 1.0)
        elif k == 'timer':
            v = np.interp(t, e['t'], e['v'])
            f = font(ANTON, 86); txt = f'{v:0.2f} s'
            box = Image.new('RGBA', (360, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(box)
            d.rounded_rectangle([0, 0, 359, 129], 22, fill=(10, 10, 14, 215))
            d.text((180, 65), txt, font=f, fill=YEL, anchor='mm')
            paste_c(img, box, e.get('x', W / 2), e.get('y', 420), a=a)

    def end_card(self, img, q):
        s = pop(q / 0.35)
        ci = caption_img(dict(words=self.cfg['end_q'].split(), hl=[i for i, w in enumerate(self.cfg['end_q'].split()) if w.isupper() and len(w) > 1]), size=96)
        paste_c(img, ci, W / 2, 760, s=max(0.05, s))
        if q > 0.3:
            a = min(1, (q - 0.3) / 0.25)
            paste_c(img, pill('COMMENT BELOW', 70, pad=56), W / 2, 1040, a=a)
            d = ImageDraw.Draw(img); bob = 22 * math.sin(q * 8)
            ax, ay = 1000 + bob, 1250
            col = YEL + (int(255 * a),)
            d.line([720 + bob, ay, ax - 30, ay], fill=col, width=18)
            d.polygon([(ax + 22, ay), (ax - 40, ay - 42), (ax - 40, ay + 42)], fill=col)


# ------------------------------------------------------------------ audio
SR = 48000


def sfx_track(cfg, dur, cuts):
    n = int(dur * SR); a = np.zeros(n, np.float32); r = np.random.default_rng(5); tt = lambda d: np.arange(int(d * SR)) / SR

    def add(x, t, g=1.0):
        i = int(t * SR); j = min(n, i + len(x))
        if 0 <= i < n: a[i:j] += x[:j - i] * g

    def lp(x, k):  # crude one-pole low-pass
        y = np.empty_like(x); acc = 0.0; al = k
        for i in range(len(x)): acc += al * (x[i] - acc); y[i] = acc
        return y

    def whoosh(d=0.45):
        t = tt(d); nz = r.normal(0, 1, len(t)).astype(np.float32)
        env = np.sin(np.pi * t / d) ** 2
        y = np.convolve(nz, np.ones(24) / 24, 'same') * env
        return y * 0.9

    def boom(d=0.9, f0=60):
        t = tt(d); return (np.sin(2 * np.pi * f0 * t * (1 - 0.35 * t)) * np.exp(-t * 6)).astype(np.float32)

    def bang():
        t = tt(0.8); nz = r.normal(0, 1, len(t)).astype(np.float32)
        return (nz * np.exp(-t * 18) * 0.9 + boom(0.8, 90) * 0.6).astype(np.float32)

    def tape(d=1.3):
        t = tt(d); f = 900 + 1800 * t / d; ph = 2 * np.pi * np.cumsum(f) / SR
        return (np.sign(np.sin(ph)) * 0.08 + r.normal(0, 0.15, len(t))).astype(np.float32) * np.minimum(1, (d - t) / 0.1)

    for c in cuts:
        add(whoosh(), c - 0.3, 0.35)
    for ev in cfg.get('sfx', []):
        k, t = ev['kind'], ev['t']
        if k == 'bang': add(bang(), t, 0.9)
        elif k == 'impact': add(boom(), t, 0.8)
        elif k == 'rewind': add(tape(ev.get('d', 1.3)), t, 0.6)
    # crowd bed: band-passed noise with slow swells
    nz = r.normal(0, 1, n).astype(np.float32)
    bed = np.convolve(nz, np.ones(18) / 18, 'same') - np.convolve(nz, np.ones(180) / 180, 'same')
    sw = 0.6 + 0.4 * np.sin(np.arange(n) / SR * 0.7) ** 2
    for ev in cfg.get('sfx', []):
        if ev['kind'] == 'cheer':
            i0 = int(ev['t'] * SR); L = int(2.5 * SR); env = np.zeros(n, np.float32)
            env[i0:i0 + L] = np.sin(np.linspace(0, np.pi, min(L, n - i0))) * 1.6; sw += env
    a += bed * sw * 0.18
    return a


def music(dur, bpm=118):
    """Light driving bed: bass pulse + soft chord pad + hats (generated, royalty-free)."""
    n = int(dur * SR); t = np.arange(n) / SR; beat = 60 / bpm
    prog = [(55.0, [220.0, 277.18, 329.63]), (49.0, [196.0, 246.94, 293.66]), (41.2, [164.81, 207.65, 246.94]), (46.25, [185.0, 233.08, 277.18])]
    out = np.zeros(n, np.float32)
    bar = beat * 4
    for i in range(int(dur / bar) + 1):
        bass, ch = prog[i % 4]; s0 = int(i * bar * SR); s1 = min(n, int((i + 1) * bar * SR))
        if s0 >= n: break
        tl = t[s0:s1] - i * bar
        pad = sum(np.sin(2 * np.pi * f * tl) + 0.3 * np.sin(4 * np.pi * f * tl) for f in ch) / 3
        out[s0:s1] += pad * 0.18 * np.minimum(1, tl / 0.3)
        for k in range(8):  # eighth-note bass
            b0 = s0 + int(k * beat / 2 * SR); b1 = min(n, b0 + int(beat / 2 * SR))
            if b0 >= n: break
            tb = np.arange(b1 - b0) / SR
            out[b0:b1] += np.sin(2 * np.pi * bass * tb) * np.exp(-tb * 7) * 0.5
    r = np.random.default_rng(1); hat = r.normal(0, 1, int(0.05 * SR)).astype(np.float32) * np.exp(-np.arange(int(0.05 * SR)) / SR * 90)
    hat = hat - np.convolve(hat, np.ones(8) / 8, 'same')
    for k in range(int(dur / (beat / 2))):
        i = int((k * beat / 2 + beat / 4) * SR)
        if i + len(hat) < n: out[i:i + len(hat)] += hat * 0.25
    fade = np.minimum(1, np.minimum(t / 0.5, (dur - t) / 1.2)); return out * fade


def loudnorm(src, dst, target=-16):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-af', f'loudnorm=I={target}:TP=-1.5:LRA=11', '-ar', str(SR), '-ac', '1', dst], check=True)


SFX_FILES = dict(whoosh='short-video-whoosh-01', impact='short-video-impact-01', reveal='reveal-impact-01', boom='cinematic-boom-01',
                 bang='cinematic-boom-01', cheer='crowd-cheer-43', applause='crowd-applause-01', ooh='crowd-ooh-01', groan='crowd-groan-01',
                 boing='cartoon-boing-01', pop='cartoon-pop-01', riser='transition-riser-01', flyby='spaceship-flyby-01',
                 sparkle='owner-2026-09-22-short-magic-sparkle', whistle='cartoon-slide-whistle-01', fail='feedback-fail-04',
                 portal='magic-scifi-portal-32', rewind='cartoon-slide-whistle-01')
_aud = {}


def load_audio(path, sr=SR):
    if path not in _aud:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'], capture_output=True, check=True).stdout
        _aud[path] = np.frombuffer(raw, np.float32).copy()
    return _aud[path]


def real_beds(cfg, dur, cuts):
    """music + sound effects from the CC0 library in assets/audio"""
    from config import ASSETS
    n = int(dur * SR); fx = np.zeros(n, np.float32)

    def add(x, t, g):
        i = int(t * SR)
        if i < 0: x = x[-i:]; i = 0
        j = min(n, i + len(x))
        if i < n: fx[i:j] += x[:j - i] * g

    def snd(kind): return load_audio(os.path.join(ASSETS, 'audio', 'sfx', SFX_FILES[kind] + '.mp3'))
    w = snd('whoosh'); peak = int(np.argmax(np.abs(w)))
    for ccut in cuts: add(w, ccut - peak / SR, 0.55)
    gains = dict(cheer=0.8, applause=0.7, ooh=0.8, groan=0.8, riser=0.6, flyby=0.7, sparkle=0.7, boom=1.0, bang=1.0)
    for ev in cfg.get('sfx', []):
        x = snd(ev['kind']) if ev['kind'] in SFX_FILES else None
        if x is None: continue
        t0 = ev['t'] - (len(x) / SR if ev['kind'] == 'riser' else 0)   # risers end on the beat
        add(x, t0, gains.get(ev['kind'], 0.9))
    mpath = os.path.join(ASSETS, 'audio', 'music', cfg.get('music', 'laidback_indie.mp3'))
    m = load_audio(mpath); off = int(cfg.get('music_offset', 0.0) * SR)
    m = m[off:]
    while len(m) < n: m = np.concatenate([m, m])
    m = m[:n].copy()
    tt = np.arange(n) / SR
    m *= np.minimum(1, np.minimum(tt / 0.3, (dur - tt) / 1.5))
    for a_, b_ in cfg.get('music_mute', []):   # musical drop-outs (e.g. "the stadium is silent")
        g = np.clip(np.minimum((tt - a_) / 0.25, (b_ - tt) / 0.25), 0, 1)
        m *= 1 - g * 0.97
    return m, fx


def mix(cfg, out_wav, cuts, dur):
    import soundfile as sf
    d = os.path.join(ROOT, cfg['out_dir'])
    vn = os.path.join(d, 'voice_norm.wav'); loudnorm(os.path.join(d, 'voice.wav'), vn)
    v, sr = sf.read(vn, dtype='float32')
    n = int(dur * SR); voice = np.zeros(n, np.float32); voice[:min(n, len(v))] = v[:n]
    rms = lambda x: float(np.sqrt(np.mean(x[np.abs(x) > 1e-4] ** 2)) + 1e-9)
    if cfg.get('audio') == 'real':
        m, fx = real_beds(cfg, dur, cuts)
        m *= cfg.get('music_level', 0.07) * rms(voice) / rms(m); fx *= 0.55 * rms(voice) / (rms(fx) + 1e-9)   # music barely audible
    else:
        m = music(dur); m *= 0.30 * rms(voice) / rms(m)
        fx = sfx_track(cfg, dur, cuts); fx *= 0.45 * rms(voice) / (rms(fx) + 1e-9)
    # gentle ducking of music + bed under the voice
    env = np.convolve(np.abs(voice), np.ones(4800) / 4800, 'same'); duck = 1 - 0.35 * np.clip(env / (env.max() + 1e-9) * 3, 0, 1)
    y = voice + (m + fx) * duck
    y = y / max(1.0, np.abs(y).max() / 0.97)
    tmp = out_wav[:-4] + '_pre.wav'; sf.write(tmp, y, SR)
    # final loudness for Shorts: about -14 LUFS, peaks under -1 dB
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.0:LRA=11', '-ar', str(SR), '-ac', '1', out_wav], check=True)


# ------------------------------------------------------------------ main
def load(cfgp):
    cfg = json.load(open(cfgp)); d = os.path.join(ROOT, cfg['out_dir'])
    words = json.load(open(os.path.join(d, 'words.json')))
    return cfg, words, d


def main():
    cfg, words, d = load(sys.argv[1])
    ov = Overlay(cfg, words)
    if '--still' in sys.argv:
        i = sys.argv.index('--still'); t = float(sys.argv[i + 1])
        im = Image.open(sys.argv[i + 2]).convert('RGB').resize((W, H))
        ov.frame(im, t).save(sys.argv[i + 3]); return
    shots = sorted(f for f in os.listdir(os.path.join(d, 'shots')) if re.match(r'S\d+\.mp4$', f))
    lst = os.path.join(d, 'shots', 'concat.txt')
    open(lst, 'w').write(''.join(f"file '{s}'\n" for s in shots))
    joined = os.path.join(d, 'joined.mp4')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', joined], check=True)
    dur = ov.dur; wav = os.path.join(d, 'mix.wav'); mix(cfg, wav, ov.cuts, dur)
    outdir = OUT; os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, cfg['name'] + '.mp4')
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', joined, '-vf', f'scale={W}:{H}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-i', wav, '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                            '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    fsz = W * H * 3; k = 0; last = None
    nfr = int(round(dur * FPS))
    while k < nfr:
        buf = dec.stdout.read(fsz)
        if len(buf) == fsz: last = Image.frombytes('RGB', (W, H), buf)
        if last is None: break
        enc.stdin.write(ov.frame(last, k / FPS).tobytes()); k += 1
    enc.stdin.close(); enc.wait(); dec.kill()
    print('wrote', out)


if __name__ == '__main__':
    main()
