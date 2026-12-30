"""Cinematic shots engine (Zack-D-style look): every shot is one full AI picture, animated with camera moves,
flashes, shake and a few clean overlays. Fast cuts come from the scene list (one shot per 1-2.5 s).

    from shots import shot, still
    S = [(0.0, t1, shot('assets/hh/scenes/lightning/01_storm.png', 'in', flicker=True)), ...]
moves: 'in' (slow push in), 'out', 'left', 'right', 'up', 'down', 'punch' (fast zoom), 'still'.
extra=fn(c, lt, t) draws overlays on top (labels, heart monitor, numbers)."""
import math, os, random
import skia
from toon import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
_c = {}


def load(p):
    if p not in _c: _c[p] = skia.Image.open(os.path.join(ROOT, p))
    return _c[p]


def draw_cover(c, im, z, dx, dy, alpha=1.0):
    k = max(W / im.width(), H / im.height()) * z; w, h = im.width() * k, im.height() * k
    p = skia.Paint(); p.setAlphaf(alpha)
    c.drawImageRect(im, skia.Rect((W - w) / 2 + dx, (H - h) / 2 + dy, (W + w) / 2 + dx, (H + h) / 2 + dy), SAMP, p)


def camera(move, k):
    """zoom, dx, dy for a move at progress k (0..1)"""
    e = ease(clamp(k))
    return {'in': (1.06 + 0.14 * e, 0, 0), 'out': (1.22 - 0.14 * e, 0, 0), 'left': (1.18, 60 - 120 * e, 0), 'right': (1.18, -60 + 120 * e, 0),
            'up': (1.18, 0, 70 - 140 * e), 'down': (1.18, 0, -70 + 140 * e), 'punch': (1.0 + 0.3 * ease_out(clamp(k * 3)), 0, 0),
            'still': (1.06, 0, 0),
            # Zack-style: gentle 2-10% drift, top kept in frame (heads never cropped)
            'zin': top(1.02 + 0.08 * e), 'zout': top(1.10 - 0.08 * e),
            'zleft': top(1.07, 25 - 50 * e), 'zright': top(1.07, -25 + 50 * e)}[move]


def top(z, dx=0):
    """zoom z with the picture's top edge held near the frame top (nothing cut from the top)"""
    return (z, dx, (z - 1) * H * 0.5)


def shot(img, move='in', dur=2.5, flicker=False, flash_at=(), shake_at=(), extra=None, grade=None):
    """returns fn(c, lt, t). flash_at/shake_at are shot-local times."""
    def fn(c, lt, t):
        sh = 0
        for ts in shake_at:
            d = lt - ts
            if 0 <= d < 0.45: sh = max(sh, (1 - d / 0.45) * 26)
        c.save(); c.translate(math.sin(t * 93) * sh, math.cos(t * 71) * sh)
        z, dx, dy = camera(move, lt / dur)
        draw_cover(c, load(img), z, dx, dy)
        if grade: c.drawRect(skia.Rect(-60, -60, W + 60, H + 60), paint(grade[0], grade[1]))
        c.restore()
        # lightning flicker: irregular white pulses
        if flicker:
            r = random.Random(int(t * 7))
            if r.random() < 0.18: c.drawRect(skia.Rect(0, 0, W, H), paint('#dfe8ff', r.uniform(0.15, 0.45)))
        for ts in flash_at:
            d = lt - ts
            if 0 <= d < 0.35: c.drawRect(skia.Rect(0, 0, W, H), paint('#ffffff', 0.95 * (1 - d / 0.35) ** 1.5))
        vignette(c, 0.2)
        if extra: extra(c, lt, t)
    return fn


def big_label(c, txt, lt, y=520, size=96, fill='#ffd400', tc='#0b0e1f', delay=0.15):
    k = clamp((lt - delay) / 0.25)
    if k <= 0: return
    with at(c, W / 2, y, s=back(k) if k < 1 else 1.0, rot=-2):
        label_pill(c, txt, 0, 0, size, fill, tc)


def ecg(c, lt, t, flat_at=0.9, y=1050):
    """heart monitor across the screen; the line goes flat at flat_at seconds"""
    rrect(c, 60, y - 170, W - 120, 340, 30, '#020a08', lw=0, cel=False, a=0.75)
    pts = []
    for i in range(160):
        x = 90 + i * (W - 180) / 159; tt = t * 2.2 - i / 40
        local = lt - (159 - i) / 159 * 0.8
        beat = (tt % 1) if local < flat_at else 0.5
        yy = y
        if local < flat_at:
            if 0.10 < beat < 0.13: yy -= 140
            elif 0.13 < beat < 0.16: yy += 70
            elif 0.30 < beat < 0.40: yy -= 25 * math.sin((beat - 0.3) / 0.1 * math.pi)
        pts.append((x, yy))
    line(c, pts, 6, '#39ff88' if lt < flat_at + 0.6 else '#ff3b3b')
    glow(c, pts[-1][0], pts[-1][1], 40, '#39ff88', 0.6)
    if lt > flat_at + 0.6: text(c, 'FLATLINE', W / 2, y - 110, 60, '#ff3b3b', lw=6)
