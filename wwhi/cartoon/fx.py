"""Action & effects toolkit: make every second move.

Use inside a scene fn(c, lt, t). All functions are pure drawing helpers; d = seconds since the event."""
import math, random
import skia
from toon import *

GOLD = '#ffd400'


def shake_for(t, impacts, amp=22, dur=0.35):
    """camera offset from a list of impact times; apply with c.translate(*shake_for(...))"""
    s = 0.0
    for ti in impacts:
        d = t - ti
        if 0 <= d < dur: s = max(s, (1 - d / dur) * amp)
    return math.sin(t * 90) * s, math.cos(t * 77) * s


def push_in(c, t, t0, t1, z0=1.0, z1=1.12, cx=W / 2, cy=H / 2):
    """slow camera push between t0 and t1 (call before drawing the scene, inside c.save/restore)"""
    z = lerp(z0, z1, ease(clamp((t - t0) / max(0.01, t1 - t0))))
    c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def impact(c, x, y, d, size=1.0, colr=GOLD):
    """burst + shock ring + white flash for ~0.4 s after a hit"""
    if not (0 <= d < 0.45): return
    k = ease_out(clamp(d / 0.3))
    burst(c, x, y, 40 * size, (60 + 380 * k) * size, 16, colr, 1 - d / 0.45, width=12 * size)
    c.drawCircle(x, y, (40 + 300 * k) * size, paint('#ffffff', 0.6 * (1 - d / 0.45), stroke=10 * size))
    if d < 0.07: c.drawRect(skia.Rect(-60, -60, W + 60, H + 60), paint('#ffffff', 0.4 * (1 - d / 0.07)))


def slam_title(c, txt, d, y=H * 0.42, size=150, fill=GOLD, tc='#0b0e1f', hold=1.2):
    """big title that slams in from 3x scale, holds, then whips away"""
    if d < 0 or d > hold + 0.25: return
    s = lerp(3.0, 1.0, ease_out(clamp(d / 0.18)))
    a = 1.0 if d < hold else 1 - (d - hold) / 0.25
    with at(c, W / 2 + (d - hold) * 3000 * (d > hold), y, s=s, rot=-4):
        label_pill(c, txt, 0, 0, size, fill, tc, a=max(0, a))


def fly(c, im, p0, p1, k, height=300, spin=540, box=(300, 300), flip=False, alpha=1.0):
    """throw a cut-out along an arc from p0 to p1 (k 0..1), spinning"""
    from vs2 import draw_img
    k = clamp(k); x = lerp(p0[0], p1[0], k); y = lerp(p0[1], p1[1], k) - height * 4 * k * (1 - k)
    draw_img(c, im, x, y, box[0], box[1], 1.0, flip, alpha, 0.0, None, spin * k)


def pile_on(c, ims, cx, base, n, k, t, spread=320, box=(260, 300), seed=5):
    """n cut-outs drop in one after another and heap up on a target at (cx, base)"""
    from vs2 import draw_img
    r = random.Random(seed)
    spots = [(r.uniform(-spread, spread), r.uniform(-60, 140) - 70 * (i / max(1, n)) * 3, r.uniform(-35, 35), r.random() < 0.5) for i in range(n)]
    shown = k * n
    for i, (dx, dy, rot, fl) in enumerate(spots):
        q = clamp(shown - i)
        if q <= 0: continue
        drop = (1 - ease_in(clamp(q * 3))) * 700
        wob = math.sin(t * 12 + i) * 3
        draw_img(c, ims[i % len(ims)], cx + dx, base + dy - drop, box[0], box[1], 1.0, fl, 1.0, 0.0, None, rot + wob)


def speed_streaks(c, t, a=0.5, y0=300, y1=1600, dirn=-1):
    speed_lines(c, t, 26, '#ffffff', a, y0, y1, dirn=dirn, speed=3600)


def dizzy_stars(c, x, y, t, r=90, n=5):
    for i in range(n):
        a = t * 4 + i * 2 * math.pi / n
        text(c, '*', x + math.cos(a) * r, y + math.sin(a) * r * 0.35, 70, GOLD, lw=6)


def countdown(c, t, t0, x=W / 2, y=1700, step=0.4, label='PICK NOW!'):
    q = t - t0
    if q < 0 or q > step * 3.3: return
    label_pill(c, label, x, y - 150, 74, GOLD)
    n = 3 - int(q / step)
    if n > 0: big_number(c, str(n), x, y, 150, '#ffffff', s_=1 + 0.4 * (1 - (q % step) / step))


def letterbox(c, k):
    """cinematic bars for the 'fight' sequence"""
    h = 150 * ease(clamp(k))
    c.drawRect(skia.Rect(0, 0, W, h), paint('#000000')); c.drawRect(skia.Rect(0, H - h, W, H), paint('#000000'))
