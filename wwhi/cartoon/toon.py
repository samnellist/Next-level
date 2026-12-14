"""Tiny 2D cartoon toolkit on skia: outlined flat shapes with soft cel shading.

Style rules (keep every video consistent):
- dark navy outlines (INK), ~6 px at 1080x1920, round joins
- flat base colour + one shadow tone (darker, same hue) + small highlight
- gradient skies, soft contact shadows, gentle camera moves
"""
import math, os, random
import numpy as np
import skia

W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, '..', 'assets', 'fonts')
INK = '#1b1d3a'
LW = 6.0


def col(c, a=1.0):
    if isinstance(c, str):
        c = c.lstrip('#')
        if len(c) == 3: c = ''.join(ch * 2 for ch in c)
        r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    else:
        r, g, b = [int(x) for x in c[:3]]
    return skia.Color(r, g, b, int(max(0, min(1, a)) * 255))


def shade(c, k):
    """k<1 darker, k>1 lighter (mix toward white)"""
    c = c.lstrip('#')
    if len(c) == 3: c = ''.join(ch * 2 for ch in c)
    r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    if k <= 1: r, g, b = r * k, g * k, b * k
    else:
        m = k - 1; r, g, b = r + (255 - r) * m, g + (255 - g) * m, b + (255 - b) * m
    return '#%02x%02x%02x' % (int(r), int(g), int(b))


def paint(c, a=1.0, stroke=0.0, cap='round'):
    p = skia.Paint(AntiAlias=True, Color=col(c, a))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke)
        p.setStrokeCap(skia.Paint.kRound_Cap if cap == 'round' else skia.Paint.kButt_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


# ------------------------------------------------------------------ easing
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in(x): x = clamp(x); return x ** 3
def back(x, s=1.7): x = clamp(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def bounce(x):
    x = clamp(x)
    if x < 1 / 2.75: return 7.5625 * x * x
    if x < 2 / 2.75: x -= 1.5 / 2.75; return 7.5625 * x * x + .75
    if x < 2.5 / 2.75: x -= 2.25 / 2.75; return 7.5625 * x * x + .9375
    x -= 2.625 / 2.75; return 7.5625 * x * x + .984375
def lerp(a, b, t): return a + (b - a) * t
def wob(t, f=1.0, seed=0): return math.sin(t * f * 6.283 + seed) * 0.6 + math.sin(t * f * 2.7 * 6.283 + seed * 2.1) * 0.4


# ------------------------------------------------------------------ canvas
class Frame:
    def __init__(self):
        self.surface = skia.Surface(W, H); self.c = self.surface.getCanvas()

    def image(self):
        a = self.surface.makeImageSnapshot().toarray()  # BGRA on most builds
        return a


def to_rgb(arr):
    return arr[..., [2, 1, 0]]   # surface pixels are BGRA here


class cam:
    """with cam(c, zoom, cx, cy, rot): draw world coords; (cx,cy) world point lands at screen centre."""
    def __init__(self, c, zoom=1.0, cx=W / 2, cy=H / 2, rot=0.0, sx=W / 2, sy=H / 2):
        self.c, self.z, self.cx, self.cy, self.r, self.sx, self.sy = c, zoom, cx, cy, rot, sx, sy

    def __enter__(self):
        c = self.c; c.save(); c.translate(self.sx, self.sy); c.rotate(self.r); c.scale(self.z, self.z); c.translate(-self.cx, -self.cy)
        return c

    def __exit__(self, *a): self.c.restore()


class at:
    """local transform: translate, rotate (deg), scale"""
    def __init__(self, c, x=0, y=0, rot=0, s=1.0, sy=None):
        self.c, self.x, self.y, self.r, self.s, self.sy = c, x, y, rot, s, sy

    def __enter__(self):
        self.c.save(); self.c.translate(self.x, self.y); self.c.rotate(self.r); self.c.scale(self.s, self.sy if self.sy is not None else self.s)
        return self.c

    def __exit__(self, *a): self.c.restore()


# ------------------------------------------------------------------ shapes
def path_poly(pts, closed=True, smooth=0.0):
    p = skia.Path()
    if not smooth:
        p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
    else:  # quadratic smoothing through midpoints
        n = len(pts)
        mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
        if closed:
            p.moveTo(*mids[-1])
            for i in range(n): p.quadTo(pts[i][0], pts[i][1], mids[i][0], mids[i][1])
        else:
            p.moveTo(*pts[0])
            for i in range(1, n - 1): p.quadTo(pts[i][0], pts[i][1], mids[i][0], mids[i][1])
            p.lineTo(*pts[-1])
    if closed: p.close()
    return p


def blob(c, path, fill, ink=True, lw=LW, a=1.0, shadow=None, hi=None):
    """fill + optional cel-shadow path (clipped) + outline"""
    c.drawPath(path, paint(fill, a))
    if shadow is not None:
        c.save(); c.clipPath(path, doAntiAlias=True); c.drawPath(shadow[0], paint(shadow[1], a)); c.restore()
    if hi is not None:
        c.save(); c.clipPath(path, doAntiAlias=True); c.drawPath(hi[0], paint(hi[1], a * hi[2] if len(hi) > 2 else a)); c.restore()
    if ink and lw > 0: c.drawPath(path, paint(INK, a, stroke=lw))


def circle_path(x, y, r):
    p = skia.Path(); p.addCircle(x, y, r); return p


def oval_path(x, y, rx, ry):
    p = skia.Path(); p.addOval(skia.Rect(x - rx, y - ry, x + rx, y + ry)); return p


def rrect_path(x, y, w, h, r):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect(x, y, x + w, y + h), r, r)); return p


def circle(c, x, y, r, fill, ink=True, lw=LW, a=1.0, cel=True, light=(-0.4, -0.5)):
    p = circle_path(x, y, r)
    sh = None
    if cel:
        sp = circle_path(x - light[0] * r * 0.55, y - light[1] * r * 0.55, r * 1.05)
        sp2 = skia.Path(); sp2.addRect(skia.Rect(x - r * 2, y - r * 2, x + r * 2, y + r * 2))
        d = skia.Op(sp2, circle_path(x + light[0] * r * 0.35, y + light[1] * r * 0.35, r * 1.02), skia.PathOp.kDifference_PathOp)
        sh = (d, shade(fill, 0.82))
    blob(c, p, fill, ink, lw, a, sh)
    return p


def oval(c, x, y, rx, ry, fill, ink=True, lw=LW, a=1.0, cel=True):
    p = oval_path(x, y, rx, ry)
    sh = None
    if cel:
        o = oval_path(x - rx * 0.25, y - ry * 0.3, rx * 1.02, ry * 1.02)
        full = skia.Path(); full.addRect(skia.Rect(x - rx * 2, y - ry * 2, x + rx * 2, y + ry * 2))
        sh = (skia.Op(full, o, skia.PathOp.kDifference_PathOp), shade(fill, 0.82))
    blob(c, p, fill, ink, lw, a, sh)
    return p


def rrect(c, x, y, w, h, r, fill, ink=True, lw=LW, a=1.0, cel=True):
    p = rrect_path(x, y, w, h, r)
    sh = None
    if cel:
        s = skia.Path(); s.addRect(skia.Rect(x + w * 0.62, y - 5, x + w + 5, y + h + 5)); sh = (s, shade(fill, 0.85))
    blob(c, p, fill, ink, lw, a, sh)
    return p


def poly(c, pts, fill, ink=True, lw=LW, a=1.0, smooth=0.0, shadow_pts=None):
    p = path_poly(pts, True, smooth)
    sh = (path_poly(shadow_pts, True, smooth), shade(fill, 0.82)) if shadow_pts else None
    blob(c, p, fill, ink, lw, a, sh)
    return p


def limb(c, pts, width, fill, ink=True, lw=LW, a=1.0):
    """thick rounded stroke through pts (outline first, then fill)"""
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if ink: c.drawPath(p, paint(INK, a, stroke=width + lw * 2))
    c.drawPath(p, paint(fill, a, stroke=width))


def line(c, pts, width, color=INK, a=1.0, cap='round'):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    c.drawPath(p, paint(color, a, stroke=width, cap=cap))


def arc(c, x, y, rx, ry, a0, sweep, width, color=INK, a=1.0):
    p = skia.Path(); p.addArc(skia.Rect(x - rx, y - ry, x + rx, y + ry), a0, sweep)
    c.drawPath(p, paint(color, a, stroke=width))


def ground_shadow(c, x, y, rx, ry=None, a=0.22):
    ry = ry or rx * 0.18
    p = skia.Paint(AntiAlias=True, Color=col('#000000', a))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, rx * 0.12))
    c.drawOval(skia.Rect(x - rx, y - ry, x + rx, y + ry), p)


def glow(c, x, y, r, color, a=0.5):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((x, y), r, [col(color, a), col(color, 0)]))
    c.drawCircle(x, y, r, p)


def vgrad(c, top, bot, rect=(0, 0, W, H), stops=None):
    x0, y0, x1, y1 = rect
    p = skia.Paint(AntiAlias=True)
    cols = [col(x) for x in (top if isinstance(top, list) else [top, bot])]
    p.setShader(skia.GradientShader.MakeLinear([(x0, y0), (x0, y1)], cols, stops))
    c.drawRect(skia.Rect(x0, y0, x1, y1), p)


def rgrad(c, x, y, r, inner, outer, rect=(0, 0, W, H)):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((x, y), r, [col(inner), col(outer)]))
    c.drawRect(skia.Rect(*rect), p)


def vignette(c, a=0.35):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((W / 2, H * 0.45), H * 0.75, [col('#000000', 0), col('#000000', 0), col('#000000', a)], [0, 0.55, 1]))
    c.drawRect(skia.Rect(0, 0, W, H), p)


_tf = {}


def font(size, name='Anton-Regular.ttf'):
    k = (name, size)
    if k not in _tf:
        tf = skia.Typeface.MakeFromFile(os.path.join(FONTS, name))
        _tf[k] = skia.Font(tf, size)
    return _tf[k]


def text(c, s, x, y, size, color='#ffffff', ink=True, lw=10, a=1.0, align='center', name='Anton-Regular.ttf'):
    f = font(size, name)
    w = f.measureText(s)
    xx = x - w / 2 if align == 'center' else (x - w if align == 'right' else x)
    blob_ = skia.TextBlob.MakeFromString(s, f)
    yy = y + size * 0.36
    if ink: c.drawTextBlob(blob_, xx, yy, paint(INK, a, stroke=lw))
    c.drawTextBlob(blob_, xx, yy, paint(color, a))
    return w


def stars(c, n, seed=1, a=0.8, rect=(0, 0, W, H * 0.6), t=0):
    r = random.Random(seed)
    for i in range(n):
        x = r.uniform(rect[0], rect[2]); y = r.uniform(rect[1], rect[3]); s = r.uniform(1.5, 4)
        tw = 0.6 + 0.4 * math.sin(t * r.uniform(1, 4) + i)
        c.drawCircle(x, y, s, paint('#ffffff', a * tw))


def cloud(c, x, y, s, fill='#ffffff', a=1.0, ink=True):
    pts = []
    p = skia.Path()
    for dx, dy, r in ((-60, 10, 45), (-15, -20, 60), (40, -5, 50), (80, 15, 38), (10, 20, 50)):
        p.addCircle(x + dx * s, y + dy * s, r * s)
    base = skia.Path(); base.addRRect(skia.RRect.MakeRectXY(skia.Rect(x - 100 * s, y, x + 115 * s, y + 52 * s), 26 * s, 26 * s))
    u = skia.Op(p, base, skia.PathOp.kUnion_PathOp)
    for dx, dy, r in ((-60, 10, 45), (-15, -20, 60), (40, -5, 50), (80, 15, 38), (10, 20, 50)):
        u = skia.Op(u, circle_path(x + dx * s, y + dy * s, r * s), skia.PathOp.kUnion_PathOp)
    sh = skia.Path(); sh.addRect(skia.Rect(x - 130 * s, y + 18 * s, x + 130 * s, y + 70 * s))
    blob(c, u, fill, ink, LW * 0.8, a, (sh, shade(fill, 0.9) if fill.startswith('#') else fill))


def speed_lines(c, t, n=24, color='#ffffff', a=0.5, y0=200, y1=1500, dirn=-1, speed=2600, seed=3):
    r = random.Random(seed)
    for i in range(n):
        y = r.uniform(y0, y1); L = r.uniform(120, 420)
        x = (r.uniform(0, W + 800) + dirn * t * speed * r.uniform(0.7, 1.3)) % (W + 800) - 400
        line(c, [(x, y), (x + L, y)], r.choice([4, 6, 8]), color, a)


def burst(c, x, y, r0, r1, n=14, color='#ffd400', a=1.0, rot=0.0, width=10):
    for i in range(n):
        ang = rot + i * 2 * math.pi / n
        line(c, [(x + math.cos(ang) * r0, y + math.sin(ang) * r0), (x + math.cos(ang) * r1, y + math.sin(ang) * r1)], width, color, a)


def label_pill(c, s, x, y, size=54, fill='#ffd400', tc=INK, a=1.0):
    f = font(size); w = f.measureText(s); h = size * 1.6
    rrect(c, x - w / 2 - 34, y - h / 2, w + 68, h, h / 2, fill, a=a, cel=False)
    text(c, s, x, y, size, tc, ink=False, a=a)


def big_number(c, s, x, y, size, color='#ffd400', a=1.0, s_=1.0):
    with at(c, x, y, s=s_):
        text(c, s, 0, 0, size, color, lw=size * 0.12, a=a)
