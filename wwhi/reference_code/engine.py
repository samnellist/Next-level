import numpy as np, subprocess, math, random, wave, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.signal import lfilter, butter

W, H, FPS, SR = 1080, 1920, 30, 44100
G = '/usr/share/fonts/truetype/google-fonts/ofl/'
ANTON = G + 'anton/Anton-Regular.ttf'
MONT = G + 'montserrat/Montserrat[wght].ttf'
CARDO = '/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf'
if not os.path.exists(CARDO):
    import glob
    c = glob.glob(G + 'cardo/*Bold*') or glob.glob(G + 'cardo/*')
    CARDO = c[0]
CARDO_REG = (lambda g: g[0] if g else CARDO)(__import__('glob').glob(G + 'cardo/Cardo-Regular*'))

_fc = {}
def font(path, size, weight=None):
    k = (path, size, weight)
    if k not in _fc:
        f = ImageFont.truetype(path, size)
        if weight:
            try: f.set_variation_by_axes([weight])
            except Exception: pass
        _fc[k] = f
    return _fc[k]

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in_out(x): x = clamp(x); return 3 * x * x - 2 * x * x * x
def ease_out_back(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

# ---------------- captions ----------------
def make_caption(text, size, color=(255, 255, 255), hl=(255, 196, 0), maxw=940,
                 stroke=9, fontpath=ANTON, upper=True, gap=1.12, weight=None, shadow=True):
    f = font(fontpath, size, weight)
    words, on = [], False
    for w in text.split():
        flag = on
        if w.startswith('*'): w = w[1:]; on = True; flag = True
        if w.endswith('*'): w = w[:-1]; flag = True; on = False
        if upper: w = w.upper()
        words.append((w, flag))
    sp = f.getlength(' ')
    lines, cur, cw = [], [], 0
    for w, fl in words:
        wl = f.getlength(w)
        if cur and cw + sp + wl > maxw:
            lines.append((cur, cw)); cur, cw = [], 0
        cw = cw + (sp if cur else 0) + wl; cur.append((w, fl, wl))
    if cur: lines.append((cur, cw))
    lh = int(size * gap)
    pad = stroke + 30
    cwid = int(max(l[1] for l in lines)) + pad * 2
    chei = lh * len(lines) + pad * 2 + int(size * 0.25)
    img = Image.new('RGBA', (cwid, chei), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, (ln, lw) in enumerate(lines):
        x = (cwid - lw) / 2; y = pad + i * lh
        for w, fl, wl in ln:
            d.text((x, y), w, font=f, fill=hl if fl else color, stroke_width=stroke, stroke_fill=(0, 0, 0))
            x += wl + sp
    if shadow:
        a = img.getchannel('A').filter(ImageFilter.GaussianBlur(14))
        sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); sh.putalpha(a.point(lambda v: int(v * 0.7)))
        base = Image.new('RGBA', img.size, (0, 0, 0, 0))
        base.alpha_composite(sh, (0, 8)); base.alpha_composite(img)
        img = base
    return img

def comp(frame, im, pos):
    pos = (int(pos[0]), int(pos[1]))
    if frame.mode == 'RGB': frame.paste(im, pos, im)
    else: frame.alpha_composite(im, pos)

def to_rgb(arr):
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGB')

def with_alpha(im, a):
    if a >= 0.999: return im
    im = im.copy()
    al = np.asarray(im.getchannel('A'), dtype=np.float32) * a
    im.putalpha(Image.fromarray(al.astype(np.uint8)))
    return im

def place(frame, cap, cx, cy, t, t0, t1, pop=True, fin=0.3, fout=0.22):
    if t < t0 or t > t1: return
    pin = clamp((t - t0) / fin); pout = clamp((t1 - t) / fout)
    a = min(ease_out(pin), pout)
    s = (0.78 + 0.22 * ease_out_back(pin)) if pop else 1.0
    im = cap
    if abs(s - 1) > 0.004:
        im = cap.resize((max(1, int(cap.width * s)), max(1, int(cap.height * s))), Image.BILINEAR)
    im = with_alpha(im, a)
    dy = int((1 - ease_out(pin)) * 30)
    comp(frame, im, (int(cx - im.width / 2), int(cy - im.height / 2 + dy)))

class Captions:
    """beats: list of (t0, t1, text). Renders cached caption images."""
    def __init__(self, beats, size=104, cy=1230, hook_size=128, hook_cy=1000, **kw):
        self.beats = beats; self.cy = cy; self.hook_cy = hook_cy
        self.caps = []
        for i, (a, b, txt) in enumerate(beats):
            sz = hook_size if i == 0 else size
            self.caps.append(make_caption(txt, sz, **kw))
    def draw(self, frame, t):
        for i, ((a, b, _), c) in enumerate(zip(self.beats, self.caps)):
            place(frame, c, W / 2, self.hook_cy if i == 0 else self.cy, t, a, b)

# --------------- visuals helpers ---------------
def vgrad(top, bot, h=H, w=W, curve=1.0):
    t = np.linspace(0, 1, h, dtype=np.float32)[:, None] ** curve
    top = np.array(top, np.float32); bot = np.array(bot, np.float32)
    g = top[None, None, :] * (1 - t[..., None]) + bot[None, None, :] * t[..., None]
    g = np.repeat(g, w, axis=1)
    return g

def radial(cx, cy, r, w=W, h=H):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / r
    return np.clip(1 - d, 0, 1)

def vignette(strength=0.65):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x - W / 2) / (W * 0.62)) ** 2 + ((y - H / 2) / (H * 0.6)) ** 2)
    v = 1 - strength * np.clip(d - 0.35, 0, 1) ** 1.4
    return np.clip(v, 0, 1)[..., None]

def glow_sprite(r, color, power=2.0):
    s = 2 * r
    y, x = np.mgrid[0:s, 0:s].astype(np.float32)
    d = np.sqrt((x - r) ** 2 + (y - r) ** 2) / r
    a = np.clip(1 - d, 0, 1) ** power
    arr = np.zeros((s, s, 4), np.uint8)
    arr[..., :3] = color; arr[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(arr, 'RGBA')

def to_img(arr):
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')

def grain(frame_arr, amt, rng):
    n = rng.normal(0, amt, (H // 2, W // 2)).astype(np.float32)
    n = np.repeat(np.repeat(n, 2, 0), 2, 1)
    return frame_arr + n[..., None]

def small_label(text, size=40, color=(255, 255, 255), fontpath=MONT, weight=700, alpha=230, spacing=6):
    f = font(fontpath, size, weight)
    txt = text
    wl = int(f.getlength(txt) + spacing * len(txt)) + 20
    img = Image.new('RGBA', (wl, int(size * 1.6)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img); x = 10
    for ch in txt:
        d.text((x, 4), ch, font=f, fill=color + (alpha,))
        x += f.getlength(ch) + spacing
    return img

# ---------------- audio ----------------
def silence(dur): return np.zeros(int(dur * SR), np.float32)
def tarr(dur): return np.arange(int(dur * SR), dtype=np.float32) / SR
def lp(x, fc, order=2):
    b, a = butter(order, fc / (SR / 2), 'low'); return lfilter(b, a, x).astype(np.float32)
def hp(x, fc, order=2):
    b, a = butter(order, fc / (SR / 2), 'high'); return lfilter(b, a, x).astype(np.float32)
def bp(x, lo, hi, order=2):
    b, a = butter(order, [lo / (SR / 2), hi / (SR / 2)], 'band'); return lfilter(b, a, x).astype(np.float32)

def add(buf, snd, t0, gain=1.0):
    i = int(t0 * SR)
    if i >= len(buf): return
    n = min(len(snd), len(buf) - i); buf[i:i + n] += snd[:n] * gain

def whoosh(dur=0.5, rng=None):
    rng = rng or np.random.default_rng(1)
    n = rng.normal(0, 1, int(dur * SR)).astype(np.float32)
    t = tarr(dur); env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    return bp(n, 300, 3000) * env * 0.35

def boom(dur=1.6, f0=55):
    t = tarr(dur)
    f = f0 * (1 + 1.5 * np.exp(-t * 12))
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * np.exp(-t * 2.6)).astype(np.float32) * 0.9

def pad(dur, freqs, amp=0.08, lfo=0.1):
    t = tarr(dur); s = np.zeros_like(t)
    for i, f in enumerate(freqs):
        s += np.sin(2 * np.pi * f * t + i) * (0.6 + 0.4 * np.sin(2 * np.pi * lfo * t + i * 1.7))
        s += 0.3 * np.sin(2 * np.pi * f * 2.003 * t + i)
    s /= len(freqs)
    return lp(s, 1800) * amp

def tone(freq, dur, decay=3.0, harm=(1, 0.5, 0.25), amp=0.3):
    t = tarr(dur); s = np.zeros_like(t)
    for k, h in enumerate(harm):
        s += h * np.sin(2 * np.pi * freq * (k + 1) * t)
    att = np.clip(t / 0.01, 0, 1)
    return (s * np.exp(-t * decay) * att * amp).astype(np.float32)

def fade(buf, fin=0.5, fout=1.0):
    n = len(buf); a = int(fin * SR); b = int(fout * SR)
    buf[:a] *= np.linspace(0, 1, a); buf[n - b:] *= np.linspace(1, 0, b)
    return buf

def write_wav(path, mono_or_st):
    x = mono_or_st
    if x.ndim == 1: x = np.stack([x, x], 1)
    peak = np.max(np.abs(x)) + 1e-9
    x = x / peak * 0.89
    d = (x * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())

# ---------------- render ----------------
def render(name, dur, frame_fn, audio, outdir='/home/claude/vids/out', frames=None):
    os.makedirs(outdir, exist_ok=True)
    wav = f'{outdir}/{name}.wav'; write_wav(wav, audio)
    tmp = f'{outdir}/{name}.part.mp4'; final = f'{outdir}/{name}.mp4'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
           '-r', str(FPS), '-i', '-', '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int(dur * FPS)
    for i in range(n):
        im = frame_fn(i / FPS)
        p.stdin.write(im.convert('RGB').tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, final)
    os.remove(wav)
    return final

def still(name, t, frame_fn, outdir='/home/claude/vids/stills'):
    os.makedirs(outdir, exist_ok=True)
    p = f'{outdir}/{name}_{t:05.2f}.jpg'
    frame_fn(t).convert('RGB').save(p, quality=88); return p
