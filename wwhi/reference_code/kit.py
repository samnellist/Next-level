"""Shared kit for the WWHI videos: Max sprite, icons, auto captions from alignment."""
from short import *
import chars, re, pickle
from align import phrase_times

_spr = {}
def max_spr(pose='stand', expr='happy', ph=0.0, s=1.0, rot=0, who='max'):
    phq = round((ph % (2 * math.pi)) / (2 * math.pi) * 16) % 16 if pose == 'run' else 0
    k = (who, pose, expr, phq, round(s, 2), int(rot))
    if k not in _spr:
        cw, ch = int(700 * s) + 40, int(1000 * s) + 40
        im = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
        chars.draw_char(im, who, cw / 2, ch - 30 * s - 10, s, pose, expr, ph=phq / 16 * 2 * math.pi)
        bb = im.getbbox()
        if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
        _spr[k] = im
        if len(_spr) > 400: _spr.clear()
    return _spr[k]
def put_max(f, x, feet_y, pose='stand', expr='happy', ph=0.0, s=1.0, rot=0, a=1.0, who='max'):
    im = max_spr(pose, expr, ph, s, rot, who)
    if rot:
        comp(f, with_alpha(im, a) if a < 1 else im, (x - im.width / 2, feet_y - im.height / 2 - 330 * s))
    else:
        comp(f, with_alpha(im, a) if a < 1 else im, (x - im.width / 2, feet_y - im.height + 10))

def hl_text(p):
    p = re.sub(r'(\d[\d,.]*[.,?!:…]*)', r'*\1*', p)
    if '*' not in p:
        ws = p.split()
        if ws:
            last = ws[-1]; core = re.sub(r'[^A-Za-z]', '', last)
            if len(core) >= 5: ws[-1] = '*' + last + '*'
            p = ' '.join(ws)
    return p.replace('**', '').replace('…', '...')

def captions_from(groups, P, dur, merge_short=0.55):
    pt = phrase_times(groups)
    n = len(P); out = []
    i = 0
    while i < n:
        a = pt[i]; j = i
        # merge tiny phrases with the next one (but not countdown pieces)
        while j + 1 < n and (pt[j + 1] - pt[i]) < merge_short and not re.match(r'^\d…', P[j]):
            j += 1
        b = pt[j + 1] if j + 1 < n else dur - 0.1
        out.append((max(0, a - 0.05), b - 0.05, hl_text(' '.join(P[i:j + 1]))))
        i = j + 1
    return out, pt

def load_align(key):
    return pickle.load(open('/home/claude/voice/align6.pkl', 'rb'))[key]

RED = (255, 70, 80); YEL = (255, 196, 60); GRN = (80, 220, 140); WHITE = (255, 255, 255)
def counter_label(f, big, small, cy=560, col=WHITE, scol=(200, 220, 255), size=230, pop=1.0):
    center(f, big_num(big, size, col), cy, s=1 + 0.3 * (1 - ease_out(pop)))
    center(f, label(small, 40, scol, 800), cy + size * 0.66)
def speed_lines(d, t, n=26, col=(255, 255, 255, 120), y0=200, y1=1200, dirn=-1, speed=2400):
    r = random.Random(7)
    for i in range(n):
        y = r.uniform(y0, y1); L = r.uniform(120, 380); x = (r.uniform(0, W + 600) + dirn * t * speed * r.uniform(0.7, 1.3)) % (W + 600) - 300
        d.line([x, y, x + L, y], fill=col, width=r.choice([3, 4, 6]))

from scripts6 import FILES
def build(key, starts, SC, BG, name):
    groups, P = load_align(key)
    v = load_voice(FILES[key]); dur = len(v) / SR + 1.2
    caps, pt = captions_from(groups, P, dur)
    C = [0.0] + [pt[i] - 0.08 for i in starts[1:]]
    S = Short(name, FILES[key], C, caps, SC, BG, dur=dur)
    return S, pt, C
def globe(f, cx, cy, R, rot, land=(70, 170, 90), sea=(40, 110, 200), night=0.0):
    """spinning globe: rot in [0,1) shifts continents"""
    lay = Image.new('RGBA', (int(2 * R) + 4, int(2 * R) + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([2, 2, 2 * R + 2, 2 * R + 2], fill=sea)
    rr = random.Random(11)
    blobs = [(rr.uniform(0, 1), rr.uniform(0.15, 0.85), rr.uniform(0.12, 0.3), rr.uniform(0.1, 0.22)) for _ in range(9)]
    for (u, v, w, h) in blobs:
        for k in (-1, 0, 1):
            x = ((u + rot) % 1 + k) * 2 * R * 1.6 - R * 0.3
            d.ellipse([x - w * R, v * 2 * R - h * R, x + w * R, v * 2 * R + h * R], fill=land)
    m = Image.new('L', lay.size, 0); ImageDraw.Draw(m).ellipse([2, 2, 2 * R + 2, 2 * R + 2], fill=255)
    a = np.asarray(lay).copy(); a[..., 3] = np.minimum(a[..., 3], np.asarray(m))
    # shading
    yy, xx = np.mgrid[0:lay.size[1], 0:lay.size[0]].astype(np.float32)
    sh = np.clip(1.15 - ((xx - R * 0.7) ** 2 + (yy - R * 0.6) ** 2) ** 0.5 / (R * 1.9), 0.45, 1.0) * (1 - night * 0.7)
    a[..., :3] = (a[..., :3] * sh[..., None]).astype(np.uint8)
    lay = Image.fromarray(a, 'RGBA')
    comp(f, lay, (cx - R - 2, cy - R - 2))
    ImageDraw.Draw(f, 'RGBA').ellipse([cx - R, cy - R, cx + R, cy + R], outline=(150, 210, 255, 160), width=5)
