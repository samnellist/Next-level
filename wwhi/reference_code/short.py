"""Reusable framework for voiced 'What Would Happen If' Shorts."""
import sys; sys.path.insert(0, '/home/claude/vids')
from engine import *
import wave as _wv

ACCENT = (120, 220, 255)

def load_voice(path):
    out = f'/home/claude/voice/_{os.path.basename(path)}.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', path, '-vn', '-ac', '1', '-ar', str(SR), out], check=True)
    w = _wv.open(out); v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return v

def segments(v, thr=-38, gap=0.28):
    hop = 441
    e = np.array([np.sqrt(np.mean(v[i:i + hop] ** 2)) for i in range(0, len(v) - hop, hop)])
    act = 20 * np.log10(e + 1e-6) > thr
    segs, i, n = [], 0, len(act)
    while i < n:
        if act[i]:
            j = i
            while j < n and act[j]: j += 1
            segs.append([i * 0.01, j * 0.01]); i = j
        else: i += 1
    m = []
    for s in segs:
        if m and s[0] - m[-1][1] < gap: m[-1][1] = s[1]
        else: m.append(s)
    return m

def bgcol(top, bot, glow=None, gpos=(W / 2, 640), gr=900, vig=0.8):
    a = vgrad(top, bot)
    if glow is not None:
        a = a + radial(gpos[0], gpos[1], gr)[..., None] * np.array(glow, np.float32)
    return a * vignette(vig)

_cc = {}
def big_num(text, size=300, col=(255, 255, 255)):
    k = (text, size, col)
    if k not in _cc: _cc[k] = make_caption(text, size, color=col, stroke=0, upper=False)
    return _cc[k]
_lc = {}
def label(text, size=42, col=(200, 220, 255), weight=700):
    k = (text, size, col, weight)
    if k not in _lc: _lc[k] = small_label(text, size, col, weight=weight)
    return _lc[k]
def center(f, im, cy, a=1.0, s=1.0, cx=W / 2):
    if s != 1: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
    comp(f, with_alpha(im, a) if a < 1 else im, (cx - im.width / 2, cy - im.height / 2))
def pill(f, text, cy=150, fill=(255, 196, 60), tc=(20, 15, 10), a=1.0, size=40):
    fn = font(MONT, size, 800); tw = int(fn.getlength(text)) + 70
    p = Image.new('RGBA', (tw, int(size * 2.1)), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rounded_rectangle([0, 0, tw - 1, p.height - 1], p.height // 2, fill=fill + (255,))
    d.text((35, size * 0.45), text, font=fn, fill=tc)
    center(f, p, cy, a)

def impact(r):
    n = r.normal(0, 1, int(0.9 * SR)).astype(np.float32)
    return boom(0.9, 55) * 0.9 + lp(n, 2500) * np.exp(-tarr(0.9) * 14) * 0.5
def ping(f0=1320, amp=0.25): return tone(f0, 0.6, 7, (1, 0.4, 0.15), amp)
def click(r, amp=0.3): return hp(r.normal(0, 1, 900).astype(np.float32), 2500) * np.exp(-np.arange(900) / 90) * amp

def prompt_pill(f, text, cy, a, t):
    fn = font(ANTON, 54); tw = fn.getlength(text)
    lay = Image.new('RGBA', (int(tw) + 110, 100), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([0, 0, lay.width - 1, 99], 50, fill=(255, 196, 60, 255))
    d.text((40, 12), text, font=fn, fill=(20, 15, 10))
    bx = lay.width - 50; d.polygon([(bx - 16, 38), (bx + 16, 38), (bx, 64)], fill=(20, 15, 10))
    s = 1 + 0.04 * math.sin(t * 8)
    lay = lay.resize((int(lay.width * s), int(lay.height * s)))
    comp(f, with_alpha(lay, a), (W / 2 - lay.width / 2, cy - lay.height / 2))
def end_card(f, text, q):
    s = ease_out_back(clamp(q / 0.35))
    cap = make_caption(text, 96, hl=(255, 196, 60), maxw=900)
    im = cap.resize((max(1, int(cap.width * s)), max(1, int(cap.height * s))))
    comp(f, im, (W / 2 - im.width / 2, 760 - im.height / 2))
    if q > 0.3:
        a = clamp((q - 0.3) / 0.25)
        lab = make_caption('COMMENT BELOW', 70, color=(20, 15, 10), stroke=0, shadow=False)
        p = Image.new('RGBA', (lab.width + 40, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        d.rounded_rectangle([0, 0, p.width - 1, 129], 65, fill=(255, 196, 60, 255)); comp(p, lab, (20, 130 / 2 - lab.height / 2))
        comp(f, with_alpha(p, a), (W / 2 - p.width / 2, 1040))
        d = ImageDraw.Draw(f, 'RGBA'); bob = 14 * math.sin(q * 9)
        ax, ay = 940, 1240 + bob
        d.line([W / 2 + 200, 1150, ax, ay], fill=(255, 196, 60, int(255 * a)), width=14)
        d.polygon([(ax + 30, ay + 30), (ax - 32, ay + 10), (ax + 6, ay - 34)], fill=(255, 196, 60, int(255 * a)))

class Short:
    def __init__(self, name, voice_path, cuts, caps, scenes, bgs, dur=None, hl=ACCENT, cap_cy=1340):
        self.name = name; self.v = load_voice(voice_path)
        self.dur = dur or (len(self.v) / SR + 1.3)
        self.C = cuts; self.scenes = scenes; self.bgs = bgs
        self.caps = Captions(caps, hl=hl, cy=cap_cy, hook_cy=cap_cy, size=104, hook_size=116)
        self.post = []  # optional post effects f(frame, sc, lt, t) -> frame
        self.hook_q = None; self.end_q = None; self.vend = None; self.cap_starts = [c[0] for c in caps]
    def scene_of(self, t):
        i = 0
        for k, c in enumerate(self.C):
            if t >= c: i = k
        return i
    def frame(self, t):
        sc = self.scene_of(t); lt = t - self.C[sc]
        bg = self.bgs[sc]
        f = to_rgb(bg(lt) if callable(bg) else bg)
        r = self.scenes[sc](f, lt)
        if r is not None: f = r
        for p in self.post:
            r = p(f, sc, lt, t)
            if r is not None: f = r
        endc = self.vend is not None and self.end_q and t > self.vend + 0.15
        if endc:
            q = t - self.vend - 0.15
            f = Image.blend(f, Image.new('RGB', (W, H), (5, 8, 20)), 0.55 * clamp(q / 0.3))
            end_card(f, self.end_q, q)
        else:
            self.caps.draw(f, t)
        if self.hook_q and 0.15 < t < self.C[1] + 0.6:
            a = min(clamp((t - 0.15) / 0.25), clamp((self.C[1] + 0.6 - t) / 0.3))
            prompt_pill(f, self.hook_q, 165, a, t)
        d = ImageDraw.Draw(f, 'RGBA')
        d.rectangle([0, 0, W, 12], fill=(255, 255, 255, 50)); d.rectangle([0, 0, W * min(1, t / self.dur), 12], fill=ACCENT + (255,))
        # caption punch-ins keep the energy up between scene cuts
        cs = [c for c in self.cap_starts if c <= t]
        dc = t - cs[-1] if cs else 99
        if 0 <= dc < 0.22 and all(abs(cs[-1] - c) > 0.1 for c in self.C[1:]) and not endc:
            z = 1 + 0.045 * (1 - dc / 0.22) ** 2
            cw, ch = int(W / z), int(H / z); x0, y0 = (W - cw) // 2, (H - ch) // 2
            f = f.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR)
        if t < 0.35:  # opening zoom-in
            z = 1 + 0.18 * (1 - t / 0.35) ** 2
            cw, ch = int(W / z), int(H / z); x0, y0 = (W - cw) // 2, (H - ch) // 2
            f = f.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR)
        dt = lt if sc > 0 else 99
        if dt < 0.3:
            z = 1 + 0.10 * (1 - dt / 0.3) ** 2
            cw, ch = int(W / z), int(H / z)
            sx = int(math.sin(dt * 90) * 26 * (1 - dt / 0.3)); sy = int(math.cos(dt * 77) * 26 * (1 - dt / 0.3))
            x0 = max(0, min(W - cw, (W - cw) // 2 + sx)); y0 = max(0, min(H - ch, (H - ch) // 2 + sy))
            f = f.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR)
        if dt < 0.14:
            f = Image.blend(f, Image.new('RGB', (W, H), (255, 255, 255)), 0.7 * (1 - dt / 0.14))
        return f
    def audio(self, sfx_fn, pad_notes=(65.4, 98, 130.8, 155.6)):
        a = silence(self.dur); r = np.random.default_rng(4)
        a += pad(self.dur, list(pad_notes), amp=0.35, lfo=0.05)
        for c in self.C[1:]: add(a, whoosh(0.45, r), c - 0.4, 0.9); add(a, impact(r), c, 1.0)
        sfx_fn(a, r)
        a = fade(a, 0.05, 1.0)
        a = a / (np.max(np.abs(a)) + 1e-9) * 0.30
        v = silence(self.dur); n = min(len(v), len(self.v)); v[:n] = self.v[:n]
        v = v / (np.max(np.abs(v)) + 1e-9) * 0.95
        return a + v
    def stills(self, ts):
        os.makedirs('/home/claude/vids/stills', exist_ok=True)
        ims = [self.frame(t).resize((324, 576)) for t in ts]
        s = Image.new('RGB', (324 * min(5, len(ims)), 576 * ((len(ims) + 4) // 5)))
        for i, im in enumerate(ims): s.paste(im, ((i % 5) * 324, (i // 5) * 576))
        p = f'/home/claude/vids/stills/{self.name}_sheet.jpg'; s.save(p, quality=85); return p
    def render(self, sfx_fn, **kw):
        return render(self.name, self.dur, self.frame, self.audio(sfx_fn, **kw))
