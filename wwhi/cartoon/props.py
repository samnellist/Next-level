"""Reusable cartoon props and backgrounds (same ink/cel style as Max)."""
import math, random
from toon import *

SKINS = ['#f3c9a6', '#e0a47c', '#b97850', '#8a5434', '#f0c09a', '#d18f62']
SHIRTS = ['#ff6b6b', '#ffd166', '#06d6a0', '#118ab2', '#ef476f', '#8e7dff', '#f78c40', '#4cc9f0', '#90be6d', '#ffffff']
HAIRS = ['#2b1a10', '#4a2b17', '#7a4a1f', '#1a1a1a', '#c58b3a', '#8a8a8a']


# ------------------------------------------------------------------ skies & ground
def sky(c, top='#58b7ff', bot='#d9f2ff', sun=None):
    vgrad(c, top, bot)
    if sun: glow(c, sun[0], sun[1], 320, '#fff6c8', 0.75); circle(c, sun[0], sun[1], 70, '#fff3b0', ink=False, cel=False)


def space(c, t=0, seed=2):
    rgrad(c, W * 0.5, H * 0.35, H, '#1d2a6b', '#070a1f')
    stars(c, 160, seed=seed, rect=(0, 0, W, H), t=t)


def hills(c, y, color='#7ccf5c', far='#a6e38a', t=0, seed=0):
    r = random.Random(seed)
    for layer, (yy, cc, amp) in enumerate(((y - 160, far, 60), (y, color, 40))):
        top = [(-200 + i * (W + 400) / 12, yy - amp * (0.5 + 0.5 * math.sin(i * 1.3 + layer * 2 + seed))) for i in range(13)]
        p = path_poly(top, closed=False, smooth=1.0)
        p.lineTo(W + 200, H + 2000); p.lineTo(-200, H + 2000); p.close()
        c.drawPath(p, paint(cc))
        c.drawPath(path_poly(top, closed=False, smooth=1.0), paint(INK, stroke=5))


def ground(c, y, color='#7ccf5c', edge=True):
    p = skia.Path(); p.addRect(skia.Rect(-2000, y, W + 2000, H + 2000))
    c.drawPath(p, paint(color))
    if edge: line(c, [(-2000, y), (W + 2000, y)], 6)


def tree(c, x, y, s=1.0, leaf='#4caf50'):
    with at(c, x, y, s=s):
        rrect(c, -14, -120, 28, 125, 10, '#8b5a2b', lw=5)
        for dx, dy, r in ((-45, -150, 55), (45, -150, 55), (0, -200, 70), (0, -140, 60)):
            circle(c, dx, dy, r, leaf, lw=5)


# ------------------------------------------------------------------ Earth
CONT = [  # rough continent blobs (lon deg, lat deg, rx, ry)
    (-100, 45, 38, 22), (-60, -15, 20, 32), (20, 50, 28, 14), (20, 5, 22, 30), (90, 50, 55, 20), (100, 15, 20, 14),
    (135, -25, 22, 13), (-40, 72, 18, 9), (40, 25, 14, 10)]


def earth(c, x, y, r, rot=0.0, t=0, clouds=True, night=0.0, ink=True):
    """rot in degrees of longitude (spins the continents)"""
    p = circle_path(x, y, r)
    c.save(); c.clipPath(p, doAntiAlias=True)
    pp = skia.Paint(AntiAlias=True)
    pp.setShader(skia.GradientShader.MakeRadial((x - r * 0.35, y - r * 0.35), r * 1.5, [col('#4fb3ff'), col('#1d6fd6'), col('#0d3d8c')], [0, 0.6, 1]))
    c.drawCircle(x, y, r, pp)
    for lon, lat, rx, ry in CONT:
        L = math.radians(((lon + rot + 180) % 360) - 180); B = math.radians(lat)
        if math.cos(L) < -0.05: continue
        px = x + r * math.cos(B) * math.sin(L); py = y - r * math.sin(B)
        k = math.cos(L)
        c.drawOval(skia.Rect(px - rx / 90 * r * k, py - ry / 90 * r, px + rx / 90 * r * k, py + ry / 90 * r), paint('#5cc25a'))
        c.drawOval(skia.Rect(px - rx / 90 * r * k * 0.7, py - ry / 90 * r * 0.6 + ry / 90 * r * 0.25, px + rx / 90 * r * k * 0.7, py + ry / 90 * r * 0.6 + ry / 90 * r * 0.25), paint('#3f9e48', 0.6))
    if clouds:
        rr = random.Random(5)
        for i in range(10):
            lon = rr.uniform(-180, 180) + t * 8; lat = rr.uniform(-60, 60)
            L = math.radians(((lon + rot + 180) % 360) - 180)
            if math.cos(L) < 0: continue
            px = x + r * math.cos(math.radians(lat)) * math.sin(L); py = y - r * math.sin(math.radians(lat))
            c.drawOval(skia.Rect(px - r * 0.14 * math.cos(L), py - r * 0.035, px + r * 0.14 * math.cos(L), py + r * 0.035), paint('#ffffff', 0.75))
    sh = skia.Paint(AntiAlias=True)
    sh.setShader(skia.GradientShader.MakeRadial((x - r * 0.45, y - r * 0.4), r * 2.0, [col('#000000', 0), col('#000000', 0), col('#000000', 0.45 + night * 0.4)], [0, 0.45, 1]))
    c.drawCircle(x, y, r, sh)
    c.restore()
    glow(c, x, y, r * 1.12, '#7fd3ff', 0.0)
    c.drawCircle(x, y, r + 8, paint('#8fdcff', 0.35, stroke=14))
    if ink: c.drawPath(p, paint(INK, stroke=LW))


# ------------------------------------------------------------------ people
def person(c, x, y, s=1.0, seed=0, jump=0.0, arms_up=0.0, face=True, walk=None, look=0):
    r = random.Random(seed)
    sk = r.choice(SKINS); sh = r.choice(SHIRTS); hr = r.choice(HAIRS); pants = r.choice(['#24305e', '#3b3b4f', '#5a4632', '#2f5d8a'])
    with at(c, x, y - jump * 120 * s, s=s):
        ground_shadow(c, 0, jump * 120 + 2, 34 * (1 - jump * 0.4), 7, a=0.2)
        lw = 4
        if walk is not None:
            sw = math.sin(walk) * 14
            limb(c, [(-9, -60), (-9 + sw, -4)], 14, pants, lw=lw); limb(c, [(9, -60), (9 - sw, -4)], 14, pants, lw=lw)
        elif jump > 0.05:
            limb(c, [(-9, -60), (-14, -20), (-8, -6)], 14, pants, lw=lw); limb(c, [(9, -60), (14, -20), (8, -6)], 14, pants, lw=lw)
        else:
            limb(c, [(-9, -60), (-10, -4)], 14, pants, lw=lw); limb(c, [(9, -60), (10, -4)], 14, pants, lw=lw)
        a = arms_up
        for sg in (-1, 1):
            hx = sg * (28 + 10 * a); hy = -70 - 70 * a
            limb(c, [(sg * 20, -108), (hx, hy)], 12, sh, lw=lw)
            c.drawCircle(hx, hy, 7, paint(sk)); c.drawCircle(hx, hy, 7, paint(INK, stroke=3))
        rrect(c, -24, -118, 48, 64, 18, sh, lw=lw)
        circle(c, 0, -142, 26, sk, lw=lw)
        hp = skia.Path(); hp.addArc(skia.Rect(-27, -170, 27, -118), 180, 180); hp.close()
        c.drawPath(hp, paint(hr)); c.drawPath(hp, paint(INK, stroke=3))
        if face:
            c.drawCircle(-9 + look, -142, 3.5, paint(INK)); c.drawCircle(9 + look, -142, 3.5, paint(INK))
            arc(c, look, -132, 8, 5, 20, 140, 3)


def crowd(c, y0, y1, n, t=0, jump=0.0, seed=1, s0=0.35, s1=1.0, x0=-60, x1=W + 60, arms=0.0, crouch=0.0, wave=False):
    """rows of people from far (y0, small) to near (y1, big). jump/arms 0..1"""
    r = random.Random(seed)
    items = []
    for i in range(n):
        k = r.random() ** 0.7
        y = y0 + (y1 - y0) * k; s = s0 + (s1 - s0) * k
        items.append((y, r.uniform(x0, x1), s, r.randint(0, 10 ** 6), r.uniform(0, 6.28)))
    items.sort()
    for y, x, s, sd, ph in items:
        j = jump
        if wave: j = max(0, math.sin(t * 6 + ph)) * 0.25
        person(c, x, y + crouch * 10 * s, s, sd, jump=j * (0.85 + 0.3 * ((sd % 7) / 7)), arms_up=arms, face=s > 0.55)


def crowd_top(c, cx, cy, R, n, t=0, seed=4, jump=0.0):
    """dense crowd seen from above: heads + shoulders"""
    r = random.Random(seed)
    for i in range(n):
        a = r.uniform(0, 6.283); d = R * math.sqrt(r.random())
        x = cx + math.cos(a) * d; y = cy + math.sin(a) * d * 0.62
        s = 1 + jump * 0.25 * (0.8 + 0.4 * r.random())
        c.drawCircle(x, y + 6, 16 * s, paint(r.choice(SHIRTS))); c.drawCircle(x, y + 6, 16 * s, paint(INK, stroke=2.5))
        c.drawCircle(x, y, 10 * s, paint(r.choice(HAIRS))); c.drawCircle(x, y, 10 * s, paint(INK, stroke=2.5))


# ------------------------------------------------------------------ vehicles & roads
def car(c, x, y, s=1.0, color='#ff6b6b', flip=False):
    with at(c, x, y, s=s):
        if flip: c.scale(-1, 1)
        rrect(c, -110, -70, 220, 52, 20, color, lw=5)
        poly(c, [(-60, -70), (-35, -112), (45, -112), (75, -70)], color, lw=5)
        poly(c, [(-48, -74), (-30, -104), (4, -104), (4, -74)], '#bfe8ff', lw=4)
        poly(c, [(14, -74), (14, -104), (40, -104), (62, -74)], '#bfe8ff', lw=4)
        for wx in (-62, 62):
            circle(c, wx, -18, 24, '#2a2a35', lw=5, cel=False); circle(c, wx, -18, 10, '#cfd3dc', lw=3, cel=False)
        c.drawCircle(104, -52, 7, paint('#fff3a0'))


def car_top(c, x, y, s=1.0, color='#ff6b6b', rot=0):
    with at(c, x, y, rot=rot, s=s):
        rrect(c, -34, -60, 68, 120, 20, color, lw=4)
        rrect(c, -26, -30, 52, 40, 10, '#bfe8ff', lw=3, cel=False)
        rrect(c, -26, 18, 52, 22, 8, '#9fd2ef', lw=3, cel=False)


# ------------------------------------------------------------------ science bits
def atom(c, x, y, r, t=0, a=1.0):
    for k in range(3):
        with at(c, x, y, rot=k * 60 + t * 20):
            c.drawOval(skia.Rect(-r, -r * 0.36, r, r * 0.36), paint('#8fdcff', a, stroke=8))
            ang = t * 4 + k * 2.1
            ex, ey = math.cos(ang) * r, math.sin(ang) * r * 0.36
            circle(c, ex, ey, r * 0.07, '#4cc9f0', lw=4, a=a)
    for i, (dx, dy) in enumerate(((-12, -10), (12, -8), (0, 12), (-14, 12), (14, 10), (0, -18))):
        circle(c, x + dx * r / 160, y + dy * r / 160, r * 0.11, '#ff6b6b' if i % 2 else '#ffd166', lw=4, a=a)


def seismo(c, x, y, w, h, t, blip=0.0, scroll=300):
    """paper strip with a trace; blip = size of the bump at centre"""
    rrect(c, x, y, w, h, 24, '#fffdf4', lw=6, cel=False)
    for i in range(1, 6):
        line(c, [(x + 10, y + h * i / 6), (x + w - 10, y + h * i / 6)], 2, '#c9d6e8')
    p = skia.Path(); first = True
    for i in range(0, int(w - 40), 4):
        xx = x + 20 + i; u = (i + t * scroll) * 0.05
        yy = y + h / 2 + math.sin(u * 3.1) * 2 + math.sin(u * 7.3) * 1.5
        d = (xx - (x + w / 2)); yy += -blip * math.exp(-d * d / 300) * math.sin(d * 0.6)
        if first: p.moveTo(xx, yy); first = False
        else: p.lineTo(xx, yy)
    c.drawPath(p, paint('#e63946', stroke=5))


def magnifier(c, x, y, r, rot=-35):
    with at(c, x, y, rot=rot):
        limb(c, [(0, r), (0, r * 2.1)], 30, '#8b5a2b', lw=6)
    c.drawCircle(x, y, r, paint('#ffffff', 0.18)); c.drawCircle(x, y, r, paint(INK, stroke=14)); c.drawCircle(x, y, r, paint('#c0c7d1', stroke=8))


def sign(c, x, y, txt, s=1.0, fill='#ffd166', size=60):
    with at(c, x, y, s=s):
        rrect(c, -10, 0, 20, 220, 6, '#8b5a2b', lw=5, cel=False)
        f = font(size); w = f.measureText(txt)
        rrect(c, -w / 2 - 30, -size * 1.5, w + 60, size * 1.7, 16, fill, lw=6)
        text(c, txt, 0, -size * 0.65, size, INK, ink=False)


def warn(c, x, y, s=1.0):
    with at(c, x, y, s=s):
        poly(c, [(0, -90), (85, 60), (-85, 60)], '#ffd166', lw=8)
        text(c, '!', 0, 12, 110, INK, ink=False)


def calendar(c, x, y, s, top_txt, big, fill='#ffffff', head='#ef476f', flip=0.0):
    with at(c, x, y, s=s):
        rrect(c, -140, -150, 280, 300, 30, fill, lw=7)
        p = rrect_path(-140, -150, 280, 90, 30); c.save(); c.clipPath(rrect_path(-140, -150, 280, 300, 30), doAntiAlias=True)
        c.drawRect(skia.Rect(-140, -150, 140, -70), paint(head)); c.restore()
        c.drawPath(rrect_path(-140, -150, 280, 300, 30), paint(INK, stroke=7))
        for rx in (-70, 70): rrect(c, rx - 10, -175, 20, 55, 10, '#cfd3dc', lw=5, cel=False)
        text(c, top_txt, 0, -110, 50, '#ffffff', ink=False)
        text(c, big, 0, 40, 140, INK, ink=False)


def shelf(c, x, y, w, items, s=1.0):
    """shop shelf; items = list of (kind, colour) or None for empty"""
    with at(c, x, y, s=s):
        rrect(c, -w / 2, -330, w, 360, 16, '#c98d5a', lw=6, cel=False)
        for k, yy in enumerate((-230, -110, 10)):
            rrect(c, -w / 2 + 14, yy, w - 28, 18, 6, '#8b5a2b', lw=4, cel=False)
        r = random.Random(3)
        for i, it in enumerate(items):
            if not it: continue
            row = i // 5; colx = i % 5
            bx = -w / 2 + 50 + colx * (w - 100) / 4; by = (-230, -110, 10)[row]
            if it[0] == 'bottle':
                rrect(c, bx - 18, by - 80, 36, 80, 12, it[1], lw=4)
                rrect(c, bx - 8, by - 96, 16, 18, 4, '#ffffff', lw=3, cel=False)
            else:
                rrect(c, bx - 26, by - 70, 52, 70, 8, it[1], lw=4)


# ------------------------------------------------------------------ buildings & city
def building(c, x, y, w, h, color='#6c7a99', win='#ffe58a', lit=1.0, seed=0, vines=0.0, broken=0.0):
    r = random.Random(seed)
    with at(c, x, y):
        rrect(c, 0, -h, w, h, 8, color, lw=6)
        cols = max(2, int(w // 60)); rows = max(2, int(h // 80))
        for i in range(cols):
            for j in range(rows):
                wx = 18 + i * (w - 36) / cols; wy = -h + 24 + j * (h - 40) / rows
                ww = (w - 36) / cols - 14; wh = (h - 40) / rows - 22
                on = r.random() < lit
                cc = win if on else shade(color, 0.6)
                if broken and r.random() < broken: cc = '#2b2f3a'
                c.drawRect(skia.Rect(wx, wy, wx + ww, wy + wh), paint(cc))
                c.drawRect(skia.Rect(wx, wy, wx + ww, wy + wh), paint(INK, stroke=3))
        if vines > 0:
            vine_cover(c, 0, -h, w, h, vines, seed)


def vine_cover(c, x, y, w, h, k, seed=0):
    r = random.Random(seed + 7)
    for i in range(int(6 + w / 40)):
        vx = x + r.uniform(0, w); top = y + h - h * k * r.uniform(0.5, 1.1)
        p = skia.Path(); p.moveTo(vx, y + h)
        for s in range(8):
            yy = y + h - (y + h - top) * (s + 1) / 8
            p.quadTo(vx + r.uniform(-25, 25), yy + 10, vx + r.uniform(-12, 12), yy)
        c.drawPath(p, paint('#2e7d32', stroke=8))
        for s in range(int(10 * k)):
            ly = lerp(y + h, top, r.random()); lx = vx + r.uniform(-22, 22)
            c.drawOval(skia.Rect(lx - 14, ly - 9, lx + 14, ly + 9), paint(r.choice(['#43a047', '#66bb6a', '#2e7d32'])))


def skyline(c, base, t=0, lit=1.0, vines=0.0, seed=1, palette=('#5d6b8a', '#7484a6', '#4d5a78', '#8a96b5')):
    r = random.Random(seed)
    x = -40
    while x < W + 40:
        w = r.randint(130, 230); h = r.randint(380, 900)
        building(c, x, base, w, h, r.choice(palette), lit=lit, seed=r.randint(0, 999), vines=vines)
        x += w + r.randint(-10, 20)


def power_station(c, x, y, s=1.0, t=0, smoke=1.0, on=1.0):
    with at(c, x, y, s=s):
        for i, cx in enumerate((-180, 40)):
            poly(c, [(cx - 70, 0), (cx - 45, -380), (cx + 45, -380), (cx + 70, 0)], '#c9ced8', lw=7,
                 shadow_pts=[(cx + 10, 0), (cx + 10, -380), (cx + 45, -380), (cx + 70, 0)])
            line(c, [(cx - 52, -300), (cx + 52, -300)], 10, '#e63946', 0.8)
            if smoke > 0:
                for k in range(5):
                    ph = (t * 0.6 + k / 5 + i * 0.3) % 1
                    circle(c, cx + ph * 60 + math.sin(ph * 6) * 15, -400 - ph * 320, 40 + ph * 50, '#f2f4f8', lw=5, a=smoke * (1 - ph))
        rrect(c, 120, -200, 260, 200, 14, '#8a96b5', lw=7)
        for i in range(3):
            c.drawRect(skia.Rect(150 + i * 75, -160, 200 + i * 75, -110), paint('#ffe58a' if on > 0.5 else '#3a4256'))
            c.drawRect(skia.Rect(150 + i * 75, -160, 200 + i * 75, -110), paint(INK, stroke=4))
        # pylons
        line(c, [(380, -150), (560, -260)], 5, INK, 0.7)


def night_earth(c, x, y, r, rot, lights=1.0, t=0):
    earth(c, x, y, r, rot, t, clouds=False, night=0.9)
    rr = random.Random(11)
    c.save(); c.clipPath(circle_path(x, y, r), doAntiAlias=True)
    c.drawCircle(x, y, r, paint('#060a24', 0.72))
    for i in range(260):
        lon = rr.uniform(-130, 150); lat = rr.uniform(-40, 65)
        L = math.radians(((lon + rot + 180) % 360) - 180)
        if math.cos(L) < 0.05: continue
        thr = rr.random()
        if thr > lights: continue
        px = x + r * math.cos(math.radians(lat)) * math.sin(L); py = y - r * math.sin(math.radians(lat))
        glow(c, px, py, 16, '#ffd36b', 0.8); c.drawCircle(px, py, 3, paint('#fff3c0'))
    c.restore()


# ------------------------------------------------------------------ subway / water
def tunnel(c, water=0.0, t=0, train=True, light=1.0):
    vgrad(c, '#1b2233', '#0d111c')
    cx, cy = W / 2, 980
    for k in range(7, 0, -1):
        rr = 120 + k * 95
        c.drawCircle(cx, cy, rr, paint(shade('#3b4660', 0.55 + k * 0.06)))
        c.drawCircle(cx, cy, rr, paint(INK, stroke=6, a=0.6))
    for k in range(6):
        glow(c, cx + (k - 2.5) * 160, 330 + k * 0, 90, '#ffe9a8', 0.5 * light)
    # rails
    for sx in (-1, 1):
        line(c, [(cx + sx * 40, 1000), (cx + sx * 420, 1920)], 14, '#9aa3b5')
    if train:
        rrect(c, cx - 230, 700, 460, 360, 60, '#d8dde8', lw=8)
        rrect(c, cx - 180, 760, 360, 150, 30, '#24305e', lw=6, cel=False)
        for sx in (-120, 120): circle(c, cx + sx, 980, 34, '#fff3b0', lw=6, cel=False)
        rrect(c, cx - 230, 930, 460, 30, 8, '#e63946', lw=5, cel=False)
    if water > 0:
        wy = 1920 - water * 1100
        p = skia.Path(); p.moveTo(0, wy)
        for i in range(0, W + 40, 40): p.lineTo(i, wy + math.sin(i * 0.02 + t * 4) * 12)
        p.lineTo(W, 1920); p.lineTo(0, 1920); p.close()
        c.drawPath(p, paint('#3a86ff', 0.78)); c.drawPath(p, paint(INK, stroke=5, a=0.8))
        for i in range(8):
            bx = (i * 157 + t * 90) % W
            c.drawCircle(bx, wy + 30 + (i % 3) * 40, 8, paint('#ffffff', 0.6))


def water_fill(c, level_y, t, color='#3a86ff', a=0.8):
    p = skia.Path(); p.moveTo(-50, level_y)
    for i in range(-50, W + 90, 40): p.lineTo(i, level_y + math.sin(i * 0.02 + t * 4) * 12)
    p.lineTo(W + 50, H + 50); p.lineTo(-50, H + 50); p.close()
    c.drawPath(p, paint(color, a)); c.drawPath(p, paint(INK, stroke=5, a=0.7))


def pump(c, x, y, s=1.0, on=False, t=0):
    with at(c, x, y, s=s):
        rrect(c, -140, -260, 280, 260, 30, '#ef476f', lw=7)
        circle(c, 0, -150, 70, '#ffd166', lw=6)
        with at(c, 0, -150, rot=t * 400 if on else 0):
            for k in range(4):
                with at(c, 0, 0, rot=k * 90):
                    poly(c, [(0, 0), (12, -55), (-12, -55)], '#8d99ae', lw=4)
        label_pill(c, 'ON' if on else 'OFF', 0, -310, 46, '#06d6a0' if on else '#ff5964', '#ffffff')


# ------------------------------------------------------------------ nature
def crack_and_plants(c, k, t, y=1100):
    """road with a crack; k 0..1 plants grow"""
    c.drawRect(skia.Rect(0, y - 500, W, H), paint('#5c6370'))
    for i in range(0, W, 220): line(c, [(i + 40, y), (i + 160, y)], 16, '#ffd166', 0.9)
    p = skia.Path(); p.moveTo(140, y - 420)
    for i, (dx, dy) in enumerate(((260, y - 300), (380, y - 330), (520, y - 120), (640, y - 160), (760, y + 80), (940, y + 140))):
        p.lineTo(dx, dy)
    c.drawPath(p, paint('#2b2f36', stroke=18 + 10 * k))
    r = random.Random(3)
    for i in range(14):
        px = r.uniform(180, 920); py = lerp(y - 380, y + 120, (px - 180) / 740) + r.uniform(-30, 30)
        g = ease_out(k * 1.3 - i * 0.04)
        if g <= 0: continue
        hgt = (60 + r.uniform(40, 160)) * g
        line(c, [(px, py), (px + r.uniform(-20, 20), py - hgt)], 8, '#2e7d32')
        for j in range(3):
            ly = py - hgt * (0.35 + j * 0.3); sx = -1 if j % 2 else 1
            with at(c, px + sx * 18, ly, rot=sx * 30):
                c.drawOval(skia.Rect(-24 * g, -12 * g, 24 * g, 12 * g), paint('#5cbf4a')); c.drawOval(skia.Rect(-24 * g, -12 * g, 24 * g, 12 * g), paint(INK, stroke=3))
        if i % 3 == 0 and g > 0.8: circle(c, px, py - hgt - 10, 16, '#ffd166', lw=4)


def wood_house(c, x, y, s=1.0, collapse=0.0, seed=0):
    with at(c, x, y, s=s):
        k = ease(collapse)
        with at(c, 0, 0, rot=-14 * k, sy=1 - 0.45 * k):
            rrect(c, -220, -300, 440, 300, 6, '#b5793e', lw=7)
            for yy in range(-280, 0, 40): line(c, [(-216, yy), (216, yy)], 3, '#8b5a2b', 0.8)
            rrect(c, -60, -170, 120, 170, 6, '#7a4a22', lw=6, cel=False)
            for wx in (-170, 90): rrect(c, wx, -240, 80, 70, 6, '#bfe8ff' if k < 0.3 else '#2b2f3a', lw=5, cel=False)
            with at(c, 0, -300, rot=22 * k):
                poly(c, [(-260, 0), (0, -190), (260, 0)], '#9c3d2e', lw=7)
        if k > 0.6:
            r = random.Random(seed)
            for i in range(9):
                bx = r.uniform(-260, 260); rrect(c, bx - 60, -24 - r.uniform(0, 30), 120, 20, 6, '#8b5a2b', lw=4, cel=False)
            vine_cover(c, -240, -180, 480, 180, (k - 0.6) * 2.5, seed)


def animal(c, x, y, s=1.0, kind='deer', t=0.0, speed=1.0, flip=False):
    """side-view cartoon quadruped. kind: deer wolf horse cheetah. speed: 0 stand, 1 walk, 3 run"""
    spec = dict(
        deer=dict(body='#b9783f', belly='#f1d6b0', L=200, Hb=80, leg=150, neck=(70, -110), head=46, tail=20),
        wolf=dict(body='#8d8f99', belly='#d7d8de', L=190, Hb=74, leg=110, neck=(90, -60), head=44, tail=70),
        horse=dict(body='#7a4a22', belly='#9b6436', L=250, Hb=100, leg=170, neck=(100, -130), head=52, tail=80),
        cheetah=dict(body='#e8a948', belly='#fbe7c2', L=230, Hb=62, leg=140, neck=(95, -50), head=40, tail=150),
        dog=dict(body='#c98b4a', belly='#f3dcc0', L=190, Hb=76, leg=112, neck=(88, -62), head=46, tail=60),
    )[kind]
    L, Hb, leg = spec['L'], spec['Hb'], spec['leg']
    ph = t * (2.2 + speed * 3.2)
    run = speed >= 2
    bob = (abs(math.sin(ph)) * 18 if run else abs(math.sin(ph)) * 5) if speed else 0
    with at(c, x, y, s=s):
        if flip: c.scale(-1, 1)
        ground_shadow(c, 0, 4, L * 0.75, 16, a=0.22)
        by = -leg - Hb * 0.4 - bob
        stretch = math.sin(ph) * (0.12 if run else 0)
        legs = [(-L * 0.38, 0.0), (L * 0.35, math.pi)] if not run else [(-L * 0.38, 0.0), (L * 0.35, 0.6)]
        def leg_draw(lx, off, far):
            a = math.sin(ph + off) * (0.75 if run else 0.35) * (1 if speed else 0)
            col_ = shade(spec['body'], 0.78) if far else spec['body']
            kx = lx + math.sin(a) * leg * 0.5; ky = by + Hb * 0.3 + math.cos(a) * leg * 0.5
            fx = kx + math.sin(a * 0.4) * leg * 0.5; fy = min(0, ky + leg * 0.5)
            limb(c, [(lx, by + Hb * 0.2), (kx, ky), (fx, fy - 6)], 24 if kind != 'horse' else 30, col_, lw=5)
            if kind in ('deer', 'horse'): c.drawCircle(fx, fy - 6, 13, paint('#3a2a1a'))
        for lx, off in legs: leg_draw(lx, off + math.pi / 2, True)
        # tail
        tl = spec['tail']; tw = math.sin(ph * 0.5) * 0.3
        if kind == 'cheetah':
            p = skia.Path(); p.moveTo(-L * 0.5, by - 6); p.quadTo(-L * 0.5 - tl * 0.6, by + 10 + tw * 40, -L * 0.5 - tl, by - 40 + tw * 60)
            c.drawPath(p, paint(INK, stroke=24)); c.drawPath(p, paint(spec['body'], stroke=14))
            for k_ in range(3):
                q = 0.65 + k_ * 0.12; c.drawCircle(-L * 0.5 - tl * q, by - 30 * q + tw * 50 * q, 9, paint('#2a1a0a'))
        else:
            limb(c, [(-L * 0.5, by - 10), (-L * 0.5 - tl * 0.6, by + 10 + tw * 30)], 22 if kind != 'deer' else 26, spec['body'] if kind != 'deer' else '#ffffff', lw=5)
        # body
        bp = oval_path(0, by, L * 0.55 * (1 + stretch), Hb * 0.6)
        sh = skia.Path(); sh.addRect(skia.Rect(-L, by + Hb * 0.12, L, by + Hb))
        blob(c, bp, spec['body'], True, 6, 1.0, (sh, spec['belly']))
        if kind == 'cheetah':
            rr = random.Random(2)
            c.save(); c.clipPath(bp, doAntiAlias=True)
            for i in range(46):
                sx = rr.uniform(-L * 0.55, L * 0.55); sy = by + rr.uniform(-Hb * 0.6, Hb * 0.35)
                c.drawCircle(sx * (1 + stretch), sy, rr.uniform(5, 9), paint('#2a1a0a'))
            c.restore()
        for lx, off in legs: leg_draw(lx, off, False)
        # neck + head
        nx, ny = spec['neck']
        hx, hy = L * 0.45 + nx * 0.6, by + ny
        limb(c, [(L * 0.38, by - 8), (hx, hy)], 44 if kind != 'cheetah' else 34, spec['body'], lw=5)
        hr = spec['head']
        if kind in ('horse', 'deer'):
            with at(c, hx + 20, hy, rot=30):
                rrect(c, -hr * 0.7, -hr * 0.6, hr * 2.1, hr * 1.1, hr * 0.55, spec['body'], lw=6)
                c.drawCircle(hr * 1.2, hr * 0.1, 6, paint(INK))
        else:
            circle(c, hx + 18, hy, hr, spec['body'], lw=6)
            poly(c, [(hx + 40, hy - 8), (hx + 40 + hr * 1.1, hy + 6), (hx + 40, hy + 22)], spec['body'] if kind == 'wolf' else spec['belly'], lw=5)
            c.drawCircle(hx + 40 + hr * 1.05, hy + 6, 7, paint(INK))
        # eye + ears
        c.drawCircle(hx + 26, hy - 10, 8, paint('#ffffff')); c.drawCircle(hx + 28, hy - 10, 5, paint(INK))
        if kind == 'cheetah':
            line(c, [(hx + 26, hy - 2), (hx + 34, hy + 22)], 4, '#2a1a0a')
        for ex in (-8, 10):
            poly(c, [(hx + ex, hy - hr * 0.7), (hx + ex + 10, hy - hr * 1.5 if kind in ('wolf', 'deer') else hy - hr * 1.15), (hx + ex + 22, hy - hr * 0.6)], spec['body'], lw=4)
        if kind == 'deer':
            for ax in (0, 18):
                line(c, [(hx + ax, hy - hr * 0.9), (hx + ax - 10, hy - hr * 2.0), (hx + ax - 34, hy - hr * 2.5)], 8, '#6d4c2e')
                line(c, [(hx + ax - 10, hy - hr * 1.6), (hx + ax + 12, hy - hr * 2.2)], 7, '#6d4c2e')
        if kind == 'horse':
            for i in range(5): line(c, [(L * 0.38 + i * 16, by - 30 - i * 22), (L * 0.38 + i * 16 - 30, by - 10 - i * 22)], 10, '#2a1a0a')


def ferris_wheel(c, x, y, r, t=0, rust=True):
    colr = '#c8792f' if rust else '#ffd166'
    for k in range(12):
        a = k * math.pi / 6
        line(c, [(x, y), (x + math.cos(a) * r, y + math.sin(a) * r)], 6, colr)
    c.drawCircle(x, y, r, paint(INK, stroke=16)); c.drawCircle(x, y, r, paint(colr, stroke=9))
    for k in range(12):
        a = k * math.pi / 6
        px, py = x + math.cos(a) * r, y + math.sin(a) * r
        rrect(c, px - 26, py, 52, 44, 8, '#e6b422' if rust else SHIRTS[k % 8], lw=4, cel=False)
    line(c, [(x, y), (x - r * 0.55, y + r * 1.35)], 14, colr); line(c, [(x, y), (x + r * 0.55, y + r * 1.35)], 14, colr)
    circle(c, x, y, 20, '#8d99ae', lw=5, cel=False)


def pyramids(c, base, sun_k=0.0):
    for px, w, h, cc in ((300, 520, 360, '#e9b872'), (760, 680, 470, '#f2c37e'), (980, 360, 250, '#d9a35f')):
        poly(c, [(px - w / 2, base), (px, base - h), (px + w / 2, base)], cc, lw=7,
             shadow_pts=[(px, base - h), (px + w / 2, base), (px + 10, base)])
        for i in range(1, 7):
            yy = base - h * i / 7; hw = w / 2 * (1 - i / 7)
            line(c, [(px - hw, yy), (px + hw, yy)], 3, INK, 0.25)


def dunes(c, y, color='#f4cf86'):
    p = path_poly([(-200 + i * 160, y + 30 * math.sin(i * 1.7)) for i in range(12)], closed=False, smooth=1.0)
    p.lineTo(W + 400, H + 50); p.lineTo(-200, H + 50); p.close()
    c.drawPath(p, paint(color)); c.drawPath(path_poly([(-200 + i * 160, y + 30 * math.sin(i * 1.7)) for i in range(12)], closed=False, smooth=1.0), paint(INK, stroke=5))


def bottle(c, x, y, s=1.0, rot=0, color='#8fdcff'):
    with at(c, x, y, rot=rot, s=s):
        p = path_poly([(-60, 0), (-60, -240), (-40, -300), (-22, -330), (-22, -370), (22, -370), (22, -330), (40, -300), (60, -240), (60, 0)], True, smooth=0.6)
        blob(c, p, color, True, 7, 0.85, None, (rrect_path(-44, -230, 22, 200, 11), '#ffffff', 0.6))
        rrect(c, -30, -400, 60, 40, 8, '#2196f3', lw=6, cel=False)
        rrect(c, -62, -180, 124, 80, 6, '#ff6b6b', lw=5, cel=False)


# ------------------------------------------------------------------ money
def banknote(c, x, y, s=1.0, rot=0, a=1.0, value='20'):
    with at(c, x, y, rot=rot, s=s):
        rrect(c, -170, -85, 340, 170, 18, '#8fd694', lw=6, a=a)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-150, -66, 150, 66), 12, 12), paint('#3f8f4a', a, stroke=4))
        circle(c, 0, 0, 46, '#c6efc8', lw=4, a=a, cel=False)
        text(c, value, -110, -36, 40, '#2e6b36', ink=False, a=a); text(c, value, 110, 40, 40, '#2e6b36', ink=False, a=a)
        text(c, '£', 0, 2, 54, '#2e6b36', ink=False, a=a)


def coin(c, x, y, r, spin=0.0, face='£', fill='#ffd166', a=1.0):
    k = abs(math.cos(spin))
    with at(c, x, y, s=1, sy=1):
        c.scale(max(0.08, k), 1)
        circle(c, 0, 0, r, fill, lw=7, a=a)
        c.drawCircle(0, 0, r * 0.78, paint(shade(fill, 0.8), a, stroke=6))
        if k > 0.3: text(c, face, 0, 0, r * 1.0, shade(fill, 0.6), ink=False, a=a)


def card_terminal(c, x, y, s=1.0, status='DECLINED', t=0):
    with at(c, x, y, s=s):
        rrect(c, -160, -330, 320, 520, 40, '#2b2d42', lw=7)
        rrect(c, -125, -290, 250, 150, 16, '#ff5964' if status else '#06d6a0', lw=5, cel=False)
        text(c, status or 'OK', 0, -215, 48, '#ffffff', ink=False)
        for i in range(3):
            for j in range(4):
                rrect(c, -110 + i * 80, -110 + j * 62, 60, 46, 10, '#8d99ae', lw=4, cel=False)
        # card
        with at(c, 70, -360 + math.sin(t * 3) * 6, rot=-12):
            rrect(c, -130, -80, 260, 160, 18, '#4361ee', lw=6)
            rrect(c, -100, -40, 50, 38, 6, '#ffd166', lw=4, cel=False)


def shop(c, x, y, s=1.0, closed=1.0, name='SHOP', awning='#ef476f'):
    with at(c, x, y, s=s):
        rrect(c, -360, -560, 720, 560, 10, '#f4e1c1', lw=7)
        for i in range(8):
            poly(c, [(-360 + i * 90, -560), (-270 + i * 90, -560), (-270 + i * 90, -470), (-360 + i * 90, -470)], awning if i % 2 == 0 else '#ffffff', lw=4)
        rrect(c, -220, -640, 440, 80, 16, '#2b2d42', lw=6)
        text(c, name, 0, -600, 56, '#ffd166', ink=False)
        rrect(c, -320, -440, 640, 440, 8, '#bfe8ff', lw=6, cel=False)
        sh = 440 * ease(closed)
        c.drawRect(skia.Rect(-320, -440, 320, -440 + sh), paint('#9aa3b5'))
        for yy in range(int(-440), int(-440 + sh), 26): line(c, [(-320, yy), (320, yy)], 4, '#6c7489')
        c.drawRect(skia.Rect(-320, -440, 320, 0), paint(INK, stroke=6))
        if closed > 0.8:
            with at(c, 0, -230, rot=-6):
                rrect(c, -170, -60, 340, 120, 14, '#ff5964', lw=6)
                text(c, 'CLOSED', 0, 0, 70, '#ffffff', ink=False)


def phone(c, x, y, s=1.0, rot=0):
    with at(c, x, y, rot=rot, s=s):
        rrect(c, -80, -150, 160, 300, 28, '#2b2d42', lw=7)
        rrect(c, -64, -124, 128, 240, 14, '#4cc9f0', lw=4, cel=False)
        for i in range(3):
            for j in range(3): rrect(c, -48 + i * 36, -100 + j * 40, 26, 26, 7, SHIRTS[(i + j * 3) % 9], lw=0, cel=False)


def food_bag(c, x, y, s=1.0):
    with at(c, x, y, s=s):
        poly(c, [(-130, 0), (-150, -260), (150, -260), (130, 0)], '#d9a066', lw=7, shadow_pts=[(40, 0), (40, -260), (150, -260), (130, 0)])
        circle(c, -60, -290, 60, '#ffd166', lw=6)  # bread
        rrect(c, 10, -350, 70, 110, 14, '#ef476f', lw=6)  # carton
        circle(c, 90, -280, 50, '#ff6b6b', lw=6)   # apple
        line(c, [(90, -330), (100, -360)], 8, '#6d4c2e')


def baker(c, x, y, s=1.0, t=0, shake=True):
    with at(c, x, y, s=s):
        rot = math.sin(t * 12) * 12 if shake else 0
        person(c, 0, 0, 2.2, seed=4, face=False)
        with at(c, 0, -142 * 2.2, rot=rot):
            circle(c, 0, 0, 58, '#f3c9a6', lw=6)
            c.drawCircle(-20, -4, 7, paint(INK)); c.drawCircle(20, -4, 7, paint(INK))
            line(c, [(-18, 26), (18, 26)], 6)
            line(c, [(-34, -26), (-10, -18)], 6); line(c, [(34, -26), (10, -18)], 6)
            for dx in (-40, 0, 40): circle(c, dx, -84, 34, '#ffffff', lw=6, cel=False)
            rrect(c, -56, -70, 112, 40, 10, '#ffffff', lw=6, cel=False)
        rrect(c, -46, -250, 92, 120, 20, '#ffffff', lw=5, cel=False)


def bubble(c, x, y, r, s=1.0, a=1.0):
    with at(c, x, y, s=s):
        circle(c, 0, 0, r, '#ffffff', lw=6, a=a, cel=False)
        circle(c, -r * 0.6, r * 1.05, r * 0.16, '#ffffff', lw=5, a=a, cel=False)
        circle(c, -r * 0.85, r * 1.35, r * 0.09, '#ffffff', lw=4, a=a, cel=False)


def bars(c, x0, x1, y0, y1, n=7):
    for i in range(n):
        x = lerp(x0, x1, i / (n - 1))
        limb(c, [(x, y0), (x, y1)], 26, '#8d99ae', lw=6)
    limb(c, [(x0 - 20, y0 + 60), (x1 + 20, y0 + 60)], 30, '#6c7489', lw=6)
    limb(c, [(x0 - 20, y1 - 60), (x1 + 20, y1 - 60)], 30, '#6c7489', lw=6)


def stamps(c, x, y, s=1.0, rot=0):
    with at(c, x, y, rot=rot, s=s):
        for k, (dx, dy, cc) in enumerate(((-40, 20, '#ef476f'), (0, 0, '#4361ee'), (40, -20, '#06d6a0'))):
            with at(c, dx, dy, rot=(k - 1) * 8):
                p = skia.Path(); p.addRect(skia.Rect(-80, -100, 80, 100))
                c.drawPath(p, paint('#ffffff'))
                for i in range(9):
                    for (ex, ey) in ((-80 + i * 20, -100), (-80 + i * 20, 100), (-80, -100 + i * 25), (80, -100 + i * 25)):
                        c.drawCircle(ex, ey, 6, paint('#ffe8c2'))
                c.drawRect(skia.Rect(-62, -80, 62, 80), paint(cc)); c.drawRect(skia.Rect(-80, -100, 80, 100), paint(INK, stroke=5))
                c.drawCircle(0, -10, 28, paint('#ffffff', 0.7))


def noodles(c, x, y, s=1.0):
    with at(c, x, y, s=s):
        poly(c, [(-110, -230), (110, -230), (80, 0), (-80, 0)], '#ffffff', lw=7, shadow_pts=[(30, -230), (110, -230), (80, 0), (30, 0)])
        c.drawRect(skia.Rect(-100, -170, 100, -110), paint('#ef476f'))
        text(c, 'NOODLES', 0, -140, 36, '#ffffff', ink=False)
        rrect(c, -125, -260, 250, 40, 12, '#ffd166', lw=6, cel=False)


def fish_tin(c, x, y, s=1.0):
    with at(c, x, y, s=s):
        rrect(c, -170, -110, 340, 120, 50, '#c0c7d1', lw=7)
        rrect(c, -150, -95, 300, 90, 40, '#118ab2', lw=4, cel=False)
        with at(c, 0, -50):
            poly(c, [(-80, 0), (-20, -34), (60, -10), (90, -34), (90, 34), (60, 10), (-20, 34)], '#ffd166', lw=4, smooth=0.5)
            c.drawCircle(-48, -6, 6, paint(INK))
        circle(c, 150, -110, 28, '#c0c7d1', lw=5, cel=False)


def handshake(c, x, y, s=1.0, t=0):
    with at(c, x, y + math.sin(t * 8) * 8, s=s):
        limb(c, [(-520, 120), (-60, 0)], 120, '#3ec8f0', lw=7)
        limb(c, [(520, 120), (60, 0)], 120, '#ffd166', lw=7)
        oval(c, -30, -6, 110, 70, '#f0c09a', lw=7)
        oval(c, 40, 6, 110, 70, '#c98b62', lw=7)
        for i in range(4): line(c, [(-10 + i * 26, -50), (-10 + i * 26, 40)], 4, INK, 0.5)


# ------------------------------------------------------------------ gym & body
def gym(c, floor=1300, accent='#ef476f'):
    vgrad(c, '#3d4a6b', '#26304a', rect=(0, 0, W, floor))
    for i in range(6):
        c.drawRect(skia.Rect(i * 190, 0, i * 190 + 8, floor), paint('#ffffff', 0.05))
    c.drawRect(skia.Rect(0, 360, W, 420), paint(accent, 0.85)); line(c, [(0, 360), (W, 360)], 5); line(c, [(0, 420), (W, 420)], 5)
    text(c, 'GYM', 140, 390, 46, '#ffffff', ink=False)
    c.drawRect(skia.Rect(0, floor, W, H), paint('#4a3b35'))
    for i in range(0, W, 120): line(c, [(i, floor), (i - 60, H)], 4, '#3a2d28')
    line(c, [(0, floor), (W, floor)], 6)
    # rack of dumbbells
    rrect(c, 640, floor - 300, 380, 24, 8, '#8d99ae', lw=5, cel=False)
    rrect(c, 640, floor - 160, 380, 24, 8, '#8d99ae', lw=5, cel=False)
    for row, yy in enumerate((floor - 330, floor - 190)):
        for i in range(4): dumbbell(c, 690 + i * 92, yy, 0.42, rot=90)
    for lx in (660, 1000): rrect(c, lx - 10, floor - 310, 20, 310, 6, '#6c7489', lw=5, cel=False)


def dumbbell(c, x, y, s=1.0, rot=0, color='#2b2d42'):
    with at(c, x, y, rot=rot, s=s):
        rrect(c, -130, -10, 260, 20, 8, '#c0c7d1', lw=5, cel=False)
        for sx in (-1, 1):
            rrect(c, sx * 120 - 22, -60, 44, 120, 12, color, lw=6)
            rrect(c, sx * 160 - 16, -45, 32, 90, 10, color, lw=6)


def battery(c, x, y, s, level, color=None):
    color = color or ('#06d6a0' if level > 0.6 else '#ffd166' if level > 0.25 else '#ff5964')
    with at(c, x, y, s=s):
        rrect(c, -100, -200, 200, 400, 36, '#2b2d42', lw=8, cel=False)
        rrect(c, -40, -236, 80, 40, 10, '#2b2d42', lw=6, cel=False)
        hh = 360 * clamp(level)
        rrect(c, -80, 180 - hh, 160, hh, 22, color, lw=0, cel=False) if hh > 4 else None
        text(c, f'{int(level * 100)}%', 0, 0, 70, '#ffffff', lw=8)


def stairs(c, x0, y0, n=8, step=(110, 90), color='#c9b79c', face=False, t=0):
    for i in range(n):
        x = x0 + i * step[0]; y = y0 - i * step[1]
        rrect(c, x, y - step[1], W + 200 - x, step[1], 6, color if i % 2 else shade(color, 0.9), lw=5, cel=False)
    if face:
        fx, fy = x0 + n * step[0] * 0.55, y0 - n * step[1] * 0.55
        for sx in (-40, 40):
            c.drawCircle(fx + sx, fy, 22, paint('#ffffff')); c.drawCircle(fx + sx + 4, fy + 4, 11, paint(INK)); c.drawCircle(fx + sx, fy, 22, paint(INK, stroke=5))
            line(c, [(fx + sx - 30 * (1 if sx < 0 else -1) - 0, fy - 44), (fx + sx + 20 * (1 if sx < 0 else -1), fy - 30)], 9)
        arc(c, fx, fy + 70, 50, 26, 200, 140, 8)


def treadmill(c, x, y, s=1.0, t=0):
    with at(c, x, y, s=s):
        rrect(c, -330, -50, 660, 60, 26, '#2b2d42', lw=6, cel=False)
        for i in range(10):
            xx = -300 + ((i * 64 - t * 600) % 600); line(c, [(xx, -46), (xx, -6)], 4, '#555a70')
        limb(c, [(280, -40), (330, -440)], 26, '#8d99ae', lw=5)
        rrect(c, 230, -500, 200, 90, 20, '#4cc9f0', lw=6)
        text(c, 'EASY', 330, -455, 40, INK, ink=False)


def brain(c, x, y, s=1.0, t=0):
    with at(c, x, y, s=s):
        p = skia.Path()
        for dx, dy, r in ((-90, -20, 90), (-20, -70, 95), (70, -40, 90), (90, 40, 75), (0, 40, 90), (-90, 50, 70)):
            p = skia.Op(p, circle_path(dx, dy, r), skia.PathOp.kUnion_PathOp) if not p.isEmpty() else circle_path(dx, dy, r)
        blob(c, p, '#ff9fb5', True, 7, 1.0, (skia.Op(circle_path(40, 60, 200), circle_path(-30, -20, 150), skia.PathOp.kDifference_PathOp), '#f07a98'))
        for k in range(5):
            q = skia.Path(); q.moveTo(-120 + k * 50, -90 + (k % 2) * 30); q.quadTo(-90 + k * 50, -20, -110 + k * 50, 60)
            c.drawPath(q, paint('#d65a7d', stroke=6))
        glow(c, 0, 0, 240, '#fff3a0', 0.25 + 0.2 * math.sin(t * 8))


def bolt_icon(c, x, y, s=1.0, a=1.0):
    with at(c, x, y, s=s):
        poly(c, [(20, -110), (-60, 10), (0, 10), (-30, 110), (60, -20), (0, -20)], '#ffd400', lw=7, a=a)


def muscle_arm(c, x, y, s=1.0, pump=0.0):
    with at(c, x, y, s=s):
        limb(c, [(-200, 120), (0, 120), (40, -80)], 110, '#f0c09a', lw=8)
        oval(c, -60, 70 - 20 * pump, 120 + 20 * pump, 80 + 25 * pump, '#f0c09a', lw=8)
        circle(c, 50, -120, 70, '#f0c09a', lw=8)


def week_grid(c, x, y, s, ticks, rest_days=()):
    with at(c, x, y, s=s):
        rrect(c, -420, -150, 840, 300, 30, '#ffffff', lw=7)
        for i, d in enumerate('MTWTFSS'):
            cx = -360 + i * 120
            text(c, d, cx, -100, 44, INK, ink=False)
            rrect(c, cx - 48, -60, 96, 160, 16, '#e9eef7', lw=4, cel=False)
            if i < ticks:
                if i in rest_days: text(c, 'Z', cx, 20, 70, '#4361ee', ink=False)
                else:
                    line(c, [(cx - 30, -10), (cx + 30, 50)], 14, '#ff5964'); line(c, [(cx + 30, -10), (cx - 30, 50)], 14, '#ff5964')


def graph(c, x, y, w, h, up=True, k=1.0, t=0):
    rrect(c, x, y, w, h, 24, '#ffffff', lw=7, cel=False)
    line(c, [(x + 50, y + h - 50), (x + w - 40, y + h - 50)], 6); line(c, [(x + 50, y + h - 50), (x + 50, y + 40)], 6)
    pts = []
    for i in range(9):
        u = i / 8
        if u > k: break
        v = 0.15 + 0.7 * (u ** 1.3) if up else 0.55 + 0.15 * math.sin(u * 3) - 0.5 * u ** 2
        pts.append((x + 60 + u * (w - 120), y + h - 60 - v * (h - 120)))
    if len(pts) > 1:
        line(c, pts, 14, '#06d6a0' if up else '#ff5964')
        ex, ey = pts[-1]; px, py = pts[-2]; a = math.atan2(ey - py, ex - px)
        with at(c, ex, ey, rot=math.degrees(a)):
            poly(c, [(26, 0), (-18, -24), (-18, 24)], '#06d6a0' if up else '#ff5964', lw=5)


def storm(c, x, y, s=1.0, t=0):
    cloud(c, x, y, s, '#6c7489')
    if int(t * 4) % 3 == 0: bolt_icon(c, x + 10 * s, y + 140 * s, 0.6 * s)
    for i in range(6):
        dy = (t * 600 + i * 70) % 200
        line(c, [(x - 90 * s + i * 36 * s, y + 70 * s + dy), (x - 96 * s + i * 36 * s, y + 96 * s + dy)], 5, '#8fdcff')


def bed(c, x, y, s=1.0):
    with at(c, x, y, s=s):
        rrect(c, -380, -140, 760, 140, 26, '#8b5a2b', lw=7)
        rrect(c, -380, -330, 60, 330, 20, '#8b5a2b', lw=7)
        rrect(c, -330, -200, 680, 80, 30, '#ffffff', lw=6, cel=False)
        rrect(c, -330, -250, 180, 80, 36, '#ffffff', lw=6)


# ------------------------------------------------------------------ athletics
def sprinter(c, x, y, s=1.0, t=0.0, speed=1.0, crouch=False, flip=False):
    """side-view cartoon sprinter (yellow vest, green shorts) running to +x"""
    SK, VEST, SH = '#7a4a2e', '#ffd400', '#0f9d58'
    ph = t * 9.5 * max(0.3, speed)
    with at(c, x, y, s=s):
        if flip: c.scale(-1, 1)
        ground_shadow(c, 0, 4, 110, 16, a=0.22)
        bob = -abs(math.cos(ph)) * 18 * (speed > 0.2)
        lean = 16 if speed > 0.2 else 0
        if crouch: lean = 55; bob = 60
        with at(c, 0, bob):
            hip = (0, -250 if not crouch else -170)
            def leg(phase, far):
                a = math.sin(phase) * (0.9 if speed > 0.2 else 0.05)
                if crouch: a = 0.9 if far else -0.4
                knee = (hip[0] + math.sin(a) * 120, hip[1] + math.cos(a) * 120)
                bend = 0.3 + max(0, -math.cos(phase)) * 1.4 * (speed > 0.2) + (1.4 if crouch else 0)
                foot = (knee[0] + math.sin(a - bend) * 125, knee[1] + math.cos(a - bend) * 125)
                cc = shade(SK, 0.8) if far else SK
                limb(c, [hip, knee, foot], 34, cc, lw=5)
                rrect(c, foot[0] - 22, foot[1] - 10, 62, 24, 10, '#1b1d3a' if far else '#222', lw=4, cel=False)
                line(c, [(foot[0] - 18, foot[1] + 10), (foot[0] + 36, foot[1] + 10)], 4, '#ffd400')
            def arm(phase, far, sh):
                a = -math.sin(phase) * (1.1 if speed > 0.2 else 0.1)
                if crouch: a = 0.2
                el = (sh[0] + math.sin(a) * 92, sh[1] + math.cos(a) * 92)
                hd = (el[0] + math.sin(a + 1.4) * 84, el[1] + math.cos(a + 1.4) * 84)
                if crouch: hd = (el[0] + 10, el[1] + 84)
                limb(c, [sh, el, hd], 28, shade(SK, 0.8) if far else SK, lw=5)
                circle(c, hd[0], hd[1], 15, shade(SK, 0.8) if far else SK, lw=4, cel=False)
            with at(c, hip[0], hip[1], rot=lean):
                leg_hip = (0, 0)
                # far limbs
                c.save(); c.translate(-hip[0], -hip[1])
                leg(ph + math.pi, True)
                c.restore()
                sh = (0, -190)
                arm(ph, True, sh)
                rrect(c, -50, -40, 100, 70, 22, SH, lw=5)                 # shorts
                rrect(c, -56, -205, 112, 175, 40, VEST, lw=6)             # vest
                line(c, [(-56, -60), (56, -60)], 10, SH)
                c.save(); c.translate(-hip[0], -hip[1]); leg(ph, False); c.restore()
                limb(c, [(0, -205), (8, -232)], 34, SK, lw=5)
                with at(c, 12, -282):
                    circle(c, 0, 0, 58, SK, lw=6)
                    hp = skia.Path(); hp.addArc(skia.Rect(-60, -60, 60, 60), 190, 160); hp.close()
                    c.drawPath(hp, paint('#1a1a1a')); c.drawPath(hp, paint(INK, stroke=4))
                    c.drawCircle(30, -6, 8, paint('#ffffff')); c.drawCircle(33, -6, 5, paint(INK))
                    line(c, [(18, -24), (44, -22)], 6)
                    arc(c, 32, 24, 16, 8, 0 if speed > 0.2 else 20, 160 if speed > 0.2 else 140, 5)
                arm(ph + math.pi, False, sh)


def track_side(c, ground_y, t_scroll=0.0, lanes=2, px_per_m=40, start_x=None, finish_x=None, horizon=None):
    """side-view running track band with lane lines; t_scroll = world metres at screen centre"""
    horizon = horizon or ground_y - 330
    vgrad(c, '#4aa3ff', '#cfeaff', rect=(0, 0, W, horizon - 280))
    cloud(c, (300 - t_scroll * 4) % (W + 400) - 200, 260, 0.8); cloud(c, (900 - t_scroll * 3) % (W + 400) - 200, 420, 0.6)
    c.drawRect(skia.Rect(0, horizon - 330, W, horizon - 280), paint('#2b2d42'))
    # stands
    c.drawRect(skia.Rect(0, horizon - 280, W, horizon), paint('#3d4a6b'))
    r = random.Random(1)
    off = (t_scroll * px_per_m * 0.3) % 60
    for row in range(5):
        for i in range(-1, 20):
            x = i * 60 - off + (row % 2) * 30; yy = horizon - 250 + row * 52
            c.drawCircle(x, yy, 14, paint(r.choice(SHIRTS))); c.drawCircle(x, yy - 18, 9, paint(r.choice(SKINS)))
    c.drawRect(skia.Rect(0, horizon - 20, W, horizon + 10), paint('#1f6fd6')); line(c, [(0, horizon - 20), (W, horizon - 20)], 5)
    c.drawRect(skia.Rect(0, horizon, W, H), paint('#c8553d'))
    for k in range(lanes + 1):
        yy = lerp(horizon + 30, ground_y + 120, k / lanes)
        line(c, [(0, yy), (W, yy)], 6, '#ffffff', 0.9)
    c.drawRect(skia.Rect(0, ground_y + 130, W, H), paint('#5cb85c')); line(c, [(0, ground_y + 130), (W, ground_y + 130)], 6)
    # distance boards every 10 m
    for m in range(0, 111, 10):
        sx = W / 2 + (m - t_scroll) * px_per_m
        if -100 < sx < W + 100:
            rrect(c, sx - 46, horizon - 110, 92, 64, 10, '#ffffff', lw=5, cel=False)
            text(c, f'{m}', sx, horizon - 78, 38, INK, ink=False)
    if finish_x is not None or True:
        fx = W / 2 + (100 - t_scroll) * px_per_m
        if -50 < fx < W + 50:
            for k in range(14):
                yy = horizon + k * (ground_y + 120 - horizon) / 14
                c.drawRect(skia.Rect(fx - 10, yy, fx + 10, yy + (ground_y + 120 - horizon) / 14), paint('#ffffff' if k % 2 else '#1b1d3a'))
        sx = W / 2 + (0 - t_scroll) * px_per_m
        if -50 < sx < W + 50: line(c, [(sx, horizon + 20), (sx, ground_y + 120)], 10, '#ffffff')


def race_map(c, bolt_m, cheetah_m, head=0.0, t=0, bracket=None, rt=None, y0=1450, y1=360):
    """top-down race view: track runs bottom (0 m) to top (100 m)"""
    vgrad(c, '#2e7d32', '#43a047')
    x0, x1 = 300, 780
    c.drawRect(skia.Rect(x0, y1 - 120, x1, y0 + 120), paint('#c8553d'))
    for xx in (x0, (x0 + x1) / 2, x1): line(c, [(xx, y1 - 120), (xx, y0 + 120)], 6, '#ffffff')
    py = lambda m: lerp(y0, y1, m / 100)
    for m in range(0, 101, 10):
        yy = py(m); line(c, [(x0 - 30, yy), (x0, yy)], 5, '#ffffff')
        text(c, f'{m}', x0 - 70, yy, 36, '#ffffff', lw=6)
    for yy, cc in ((py(0), '#ffffff'), (py(100), '#ffffff')):
        for k in range(12):
            c.drawRect(skia.Rect(x0 + k * (x1 - x0) / 12, yy - 10, x0 + (k + 1) * (x1 - x0) / 12, yy + 10), paint('#ffffff' if k % 2 else '#1b1d3a'))
    text(c, 'FINISH', (x0 + x1) / 2, py(100) - 60, 50, '#ffffff', lw=8)
    if bracket:
        bx = x0 + 60
        line(c, [(bx, py(0)), (bx, py(bracket))], 14, '#ffd400')
        for m in (0, bracket): line(c, [(bx - 30, py(m)), (bx + 30, py(m))], 14, '#ffd400')
        label_pill(c, f'{bracket} m', 170, py(bracket / 2), 50)
    # tokens
    bxp, cxp = (x0 + (x0 + x1) / 2) / 2, ((x0 + x1) / 2 + x1) / 2
    for (m, xx, kind) in ((bolt_m, bxp, 'bolt'), (cheetah_m, cxp, 'cheetah')):
        yy = py(min(m, 104))
        if kind == 'bolt':
            circle(c, xx, yy, 46, '#ffd400', lw=6); circle(c, xx, yy - 6, 28, '#7a4a2e', lw=5, cel=False)
            text(c, 'BOLT', xx + (0), yy + 74, 36, '#ffffff', lw=6)
        else:
            circle(c, xx, yy, 46, '#e8a948', lw=6)
            for dx, dy in ((-16, -10), (14, -16), (0, 12), (20, 14), (-20, 16)): c.drawCircle(xx + dx, yy + dy, 6, paint('#2a1a0a'))
            for ex in (-26, 26): poly(c, [(xx + ex - 12, yy - 34), (xx + ex, yy - 58), (xx + ex + 12, yy - 34)], '#e8a948', lw=4)
            text(c, 'CHEETAH', xx, yy + 74, 36, '#ffffff', lw=6)


def stopwatch(c, x, y, r, value, t=0, hand=None):
    with at(c, x, y):
        rrect(c, -30, -r - 60, 60, 50, 10, '#8d99ae', lw=6, cel=False)
        circle(c, 0, 0, r, '#ffffff', lw=10)
        c.drawCircle(0, 0, r * 0.88, paint('#e9eef7', stroke=6))
        for k in range(12):
            a = k * math.pi / 6; line(c, [(math.sin(a) * r * 0.78, -math.cos(a) * r * 0.78), (math.sin(a) * r * 0.9, -math.cos(a) * r * 0.9)], 6)
        a = (hand if hand is not None else t) * 2 * math.pi
        line(c, [(0, 0), (math.sin(a) * r * 0.7, -math.cos(a) * r * 0.7)], 10, '#ff5964')
        circle(c, 0, 0, 14, INK, ink=False, cel=False)
        text(c, value, 0, r * 0.42, r * 0.32, INK, ink=False)


def cheetah(c, x, y, s=1.0, t=0.0, speed=1.0, flip=False):
    """side-view cartoon cheetah facing +x. speed 0 = standing, >0 = rotary gallop"""
    BODY, BELLY, SPOT = '#e9a640', '#fbe6bf', '#2a1a0a'
    run = speed > 0.1
    ph = t * 2 * math.pi * 2.6 * (speed if run else 0)
    ext = math.cos(ph) if run else 0.0        # +1 stretched, -1 gathered
    bob = (math.sin(ph) * 16 if run else 0)
    with at(c, x, y, s=s):
        if flip: c.scale(-1, 1)
        ground_shadow(c, 0, 4, 190, 18, a=0.22)
        with at(c, 0, -bob - (20 if run else 0)):
            hipx = -95 - ext * 22; chx = 85 + ext * 22; by = -190
            def legs(far):
                d = 0.35 if far else 0.0
                e = math.cos(ph + d) if run else 0.0
                colr = shade(BODY, 0.8) if far else BODY
                def paw(ft):
                    c.drawOval(skia.Rect(ft[0] - 12, ft[1] - 8, ft[0] + 16, ft[1] + 6), paint(colr))
                    c.drawOval(skia.Rect(ft[0] - 12, ft[1] - 8, ft[0] + 16, ft[1] + 6), paint(INK, stroke=4))
                # hind leg: thigh forward-down, shin back-down (hock)
                a = (-e * 0.9 + 0.1) if run else 0.0
                k = (hipx + 10, by + 15)
                kn = (k[0] + math.sin(a + 0.45) * 80, k[1] + math.cos(a + 0.45) * 80)
                ft = (kn[0] + math.sin(a - 0.55) * 100, kn[1] + math.cos(a - 0.55) * 100)
                limb(c, [k, kn, ft], 24 if not far else 20, colr, lw=5); paw(ft)
                # front leg: elbow back, forearm forward when reaching
                a = (e * 0.95 - 0.05) if run else 0.0
                k = (chx + 15, by + 30)
                kn = (k[0] + math.sin(a - 0.25) * 78, k[1] + math.cos(a - 0.25) * 78)
                ft = (kn[0] + math.sin(a + 0.3) * 92, kn[1] + math.cos(a + 0.3) * 92)
                limb(c, [k, kn, ft], 22 if not far else 18, colr, lw=5); paw(ft)
            legs(True)
            # tail
            sw = math.sin(ph * 0.5) * 0.25
            p = skia.Path(); p.moveTo(hipx - 40, by - 15)
            p.cubicTo(hipx - 140, by - 10 + sw * 80, hipx - 200, by + 50 + sw * 60, hipx - 270, by - 10 + sw * 120)
            c.drawPath(p, paint(INK, stroke=30)); c.drawPath(p, paint(BODY, stroke=20))
            for q in (0.55, 0.7, 0.85):
                m = skia.PathMeasure(p, False); pos, _ = m.getPosTan(m.getLength() * q)
                c.drawCircle(pos.x(), pos.y(), 10, paint(SPOT))
            m = skia.PathMeasure(p, False); pos, _ = m.getPosTan(m.getLength())
            c.drawCircle(pos.x(), pos.y(), 12, paint('#ffffff')); c.drawCircle(pos.x(), pos.y(), 12, paint(INK, stroke=4))
            # body: deep chest, thin waist
            body = skia.Op(oval_path(chx, by, 95, 64), oval_path(hipx, by - 8, 75, 54), skia.PathOp.kUnion_PathOp)
            waist = skia.Path(); waist.moveTo(hipx, by - 58); waist.quadTo((hipx + chx) / 2, by - 66, chx, by - 62)
            waist.lineTo(chx, by + 40); waist.quadTo((hipx + chx) / 2, by + 6, hipx, by + 36); waist.close()
            body = skia.Op(body, waist, skia.PathOp.kUnion_PathOp)
            belly = skia.Path(); belly.addRect(skia.Rect(-400, by + 18, 400, by + 200))
            c.drawPath(body, paint(BODY))
            c.save(); c.clipPath(body, doAntiAlias=True)
            c.drawPath(belly, paint(BELLY))
            rr = random.Random(5)
            for i in range(70):
                sx = rr.uniform(hipx - 80, chx + 95); sy = rr.uniform(by - 66, by + 30)
                c.drawCircle(sx, sy, rr.uniform(5, 8.5), paint(SPOT))
            c.restore()
            c.drawPath(body, paint(INK, stroke=6))
            legs(False)
            # neck + head
            hx, hy = chx + 105, by - 60 + (ext * 6 if run else -20)
            neck = path_poly([(chx + 20, by - 55), (hx - 10, hy - 26), (hx + 5, hy + 30), (chx + 40, by + 30)], True, smooth=0.6)
            blob(c, neck, BODY, True, 6)
            for ex, ey in ((-30, -34), (-6, -44)):
                circle(c, hx + ex, hy + ey, 13, BODY, lw=5, cel=False); c.drawCircle(hx + ex, hy + ey, 5, paint(SPOT))
            hd = circle_path(hx, hy, 46)
            c.drawPath(hd, paint(BODY))
            c.drawOval(skia.Rect(hx + 14, hy + 6, hx + 58, hy + 34), paint(BELLY))
            c.drawPath(hd, paint(INK, stroke=6))
            c.drawPath(path_poly([(hx + 40, hy + 4), (hx + 54, hy + 4), (hx + 47, hy + 14)]), paint(INK))
            c.drawOval(skia.Rect(hx + 12, hy - 20, hx + 36, hy + 2), paint('#ffe08a')); c.drawCircle(hx + 28, hy - 9, 6, paint(INK))
            c.drawOval(skia.Rect(hx + 12, hy - 20, hx + 36, hy + 2), paint(INK, stroke=3.5))
            line(c, [(hx + 24, hy + 2), (hx + 30, hy + 34), (hx + 44, hy + 40)], 6, SPOT)   # tear mark
            for i in range(9):
                rr2 = random.Random(i); c.drawCircle(hx - 30 + rr2.uniform(-10, 30), hy - 20 + rr2.uniform(-10, 30), 4, paint(SPOT))


def big_cat(c, x, y, s=1.0, kind='lion', t=0.0, speed=0.0, flip=False):
    """lion / tiger / housecat, built on the cheetah rig"""
    BODY, BELLY, SPOT = dict(lion=('#d9a45a', '#f3dcb0', '#8a5a2a'), tiger=('#f08a24', '#fff3e0', '#1e140c'), housecat=('#9a9aa6', '#e6e6ee', '#5a5a66'))[kind]
    run = speed > 0.1
    ph = t * 2 * math.pi * 2.6 * (speed if run else 0)
    ext = math.cos(ph) if run else 0.0        # +1 stretched, -1 gathered
    bob = (math.sin(ph) * 16 if run else 0)
    with at(c, x, y, s=s):
        if flip: c.scale(-1, 1)
        ground_shadow(c, 0, 4, 190, 18, a=0.22)
        with at(c, 0, -bob - (20 if run else 0)):
            hipx = -95 - ext * 22; chx = 85 + ext * 22; by = -190
            def legs(far):
                d = 0.35 if far else 0.0
                e = math.cos(ph + d) if run else 0.0
                colr = shade(BODY, 0.8) if far else BODY
                def paw(ft):
                    c.drawOval(skia.Rect(ft[0] - 12, ft[1] - 8, ft[0] + 16, ft[1] + 6), paint(colr))
                    c.drawOval(skia.Rect(ft[0] - 12, ft[1] - 8, ft[0] + 16, ft[1] + 6), paint(INK, stroke=4))
                # hind leg: thigh forward-down, shin back-down (hock)
                a = (-e * 0.9 + 0.1) if run else 0.0
                k = (hipx + 10, by + 15)
                kn = (k[0] + math.sin(a + 0.45) * 80, k[1] + math.cos(a + 0.45) * 80)
                ft = (kn[0] + math.sin(a - 0.55) * 100, kn[1] + math.cos(a - 0.55) * 100)
                limb(c, [k, kn, ft], 24 if not far else 20, colr, lw=5); paw(ft)
                # front leg: elbow back, forearm forward when reaching
                a = (e * 0.95 - 0.05) if run else 0.0
                k = (chx + 15, by + 30)
                kn = (k[0] + math.sin(a - 0.25) * 78, k[1] + math.cos(a - 0.25) * 78)
                ft = (kn[0] + math.sin(a + 0.3) * 92, kn[1] + math.cos(a + 0.3) * 92)
                limb(c, [k, kn, ft], 22 if not far else 18, colr, lw=5); paw(ft)
            legs(True)
            # tail
            sw = math.sin(ph * 0.5) * 0.25
            p = skia.Path(); p.moveTo(hipx - 40, by - 15)
            p.cubicTo(hipx - 140, by - 10 + sw * 80, hipx - 200, by + 50 + sw * 60, hipx - 270, by - 10 + sw * 120)
            c.drawPath(p, paint(INK, stroke=30)); c.drawPath(p, paint(BODY, stroke=20))
            m = skia.PathMeasure(p, False); pos, _ = m.getPosTan(m.getLength())
            tip = '#6b3d1a' if kind == 'lion' else (SPOT if kind == 'tiger' else BODY)
            c.drawCircle(pos.x(), pos.y(), 18 if kind == 'lion' else 12, paint(tip)); c.drawCircle(pos.x(), pos.y(), 18 if kind == 'lion' else 12, paint(INK, stroke=4))
            # body: deep chest, thin waist
            body = skia.Op(oval_path(chx, by, 95, 64), oval_path(hipx, by - 8, 75, 54), skia.PathOp.kUnion_PathOp)
            waist = skia.Path(); waist.moveTo(hipx, by - 58); waist.quadTo((hipx + chx) / 2, by - 66, chx, by - 62)
            waist.lineTo(chx, by + 40); waist.quadTo((hipx + chx) / 2, by + 6, hipx, by + 36); waist.close()
            body = skia.Op(body, waist, skia.PathOp.kUnion_PathOp)
            belly = skia.Path(); belly.addRect(skia.Rect(-400, by + 18, 400, by + 200))
            c.drawPath(body, paint(BODY))
            c.save(); c.clipPath(body, doAntiAlias=True)
            c.drawPath(belly, paint(BELLY))
            if kind != 'lion':
                for i in range(9):
                    sx = hipx - 70 + i * 30
                    line(c, [(sx, by - 70), (sx + 8, by - 30), (sx - 4, by + 6)], 10 if kind == 'tiger' else 7, SPOT)
            c.restore()
            c.drawPath(body, paint(INK, stroke=6))
            legs(False)
            # neck + head
            hx, hy = chx + 105, by - 60 + (ext * 6 if run else -20)
            neck = path_poly([(chx + 20, by - 55), (hx - 10, hy - 26), (hx + 5, hy + 30), (chx + 40, by + 30)], True, smooth=0.6)
            blob(c, neck, BODY, True, 6)
            if kind == 'lion':
                for k_ in range(14):
                    a_ = k_ * math.pi / 7; circle(c, hx - 4 + math.cos(a_) * 62, hy + math.sin(a_) * 62, 34, '#8a4a1a', lw=5, cel=False)
            for ex, ey in ((-30, -34), (-6, -44)):
                circle(c, hx + ex, hy + ey, 13, BODY, lw=5, cel=False)
            hd = circle_path(hx, hy, 46)
            c.drawPath(hd, paint(BODY))
            c.drawOval(skia.Rect(hx + 14, hy + 6, hx + 58, hy + 34), paint(BELLY))
            c.drawPath(hd, paint(INK, stroke=6))
            c.drawPath(path_poly([(hx + 40, hy + 4), (hx + 54, hy + 4), (hx + 47, hy + 14)]), paint(INK))
            c.drawOval(skia.Rect(hx + 12, hy - 20, hx + 36, hy + 2), paint('#ffe08a')); c.drawCircle(hx + 28, hy - 9, 6, paint(INK))
            c.drawOval(skia.Rect(hx + 12, hy - 20, hx + 36, hy + 2), paint(INK, stroke=3.5))
            if kind != 'lion':
                for k_ in range(3): line(c, [(hx - 34 + k_ * 14, hy - 44), (hx - 30 + k_ * 14, hy - 26)], 5, SPOT)




# ------------------------------------------------------------------ the Moon
def moon_sky(c, t=0, earth=(820, 420, 120), seed=3):
    rgrad(c, W * 0.5, H * 0.2, H * 1.1, '#1a2160', '#04061a')
    stars(c, 180, seed=seed, rect=(0, 0, W, H * 0.7), t=t)
    if earth: earth_(c, *earth, t)


def earth_(c, x, y, r, t):
    glow(c, x, y, r * 1.8, '#5fb8ff', 0.35)
    earth(c, x, y, r, rot=t * 8, t=t, clouds=True)


def crater(c, x, y, rx, a=1.0):
    ry = rx * 0.32
    c.drawOval(skia.Rect(x - rx, y - ry, x + rx, y + ry), paint('#9aa0ad', a))
    c.drawOval(skia.Rect(x - rx * 0.86, y - ry * 0.7, x + rx * 0.86, y + ry * 0.85), paint('#6f7584', a))
    c.drawOval(skia.Rect(x - rx * 0.86, y - ry * 0.7, x + rx * 0.5, y + ry * 0.2), paint('#5c6170', a))
    c.drawOval(skia.Rect(x - rx, y - ry, x + rx, y + ry), paint(INK, a * 0.7, stroke=4))


def moon_ground(c, y, off=0.0, detail=True, seed=1, far=True):
    """grey lunar ground from y down. off = horizontal scroll (parallax handled by caller)"""
    if far:  # distant ridge
        pts = [(-200 + i * 120 - (off * 0.3) % 120, y - 40 - 30 * abs(math.sin(i * 1.7 + seed))) for i in range(14)]
        p = path_poly(pts, closed=False, smooth=1.0); p.lineTo(W + 200, y + 50); p.lineTo(-200, y + 50); p.close()
        c.drawPath(p, paint('#7d8392')); c.drawPath(path_poly(pts, closed=False, smooth=1.0), paint(INK, 0.6, stroke=4))
    c.drawRect(skia.Rect(-50, y, W + 50, H + 50), paint('#a7adb9'))
    pp = skia.Paint(AntiAlias=True)
    pp.setShader(skia.GradientShader.MakeLinear([(0, y), (0, H)], [col('#b9bfca'), col('#8a909d')]))
    c.drawRect(skia.Rect(-50, y, W + 50, H + 50), pp)
    line(c, [(-50, y), (W + 50, y)], 5, INK, 0.7)
    if detail:
        r = random.Random(seed)
        for i in range(14):
            depth = r.random()
            cx = (r.uniform(-200, W + 200) - off * (0.5 + depth)) % (W + 400) - 200
            cy = y + 40 + depth * (H - y - 80)
            crater(c, cx, cy, 40 + depth * 120)
        for i in range(40):
            depth = r.random(); cx = (r.uniform(0, W + 200) - off * (0.5 + depth)) % (W + 200) - 100
            cy = y + 20 + depth * (H - y); s_ = 4 + depth * 14
            c.drawOval(skia.Rect(cx - s_, cy - s_ * 0.6, cx + s_, cy + s_ * 0.4), paint('#7d8392'))


def football(c, x, y, r, rot=0.0, squash=0.0, a=1.0):
    with at(c, x, y, rot=rot, s=1 + squash, sy=1 - squash):
        circle(c, 0, 0, r, '#ffffff', lw=max(3, r * 0.09), a=a)
        c.save(); c.clipPath(circle_path(0, 0, r), doAntiAlias=True)
        def pent(px, py, pr, rr=0):
            pts = [(px + pr * math.cos(rr + k * 2 * math.pi / 5 - math.pi / 2), py + pr * math.sin(rr + k * 2 * math.pi / 5 - math.pi / 2)) for k in range(5)]
            c.drawPath(path_poly(pts), paint('#1b1d3a', a))
        pent(0, 0, r * 0.32)
        for k in range(5):
            ang = k * 2 * math.pi / 5 - math.pi / 2
            pent(math.cos(ang) * r * 0.82, math.sin(ang) * r * 0.82, r * 0.3, ang + math.pi)
            line(c, [(math.cos(ang) * r * 0.3, math.sin(ang) * r * 0.3), (math.cos(ang) * r * 0.6, math.sin(ang) * r * 0.6)], max(2, r * 0.05), '#1b1d3a', a)
        c.restore()
        c.drawCircle(-r * 0.35, -r * 0.4, r * 0.18, paint('#ffffff', 0.7 * a))
        c.drawCircle(0, 0, r, paint(INK, a, stroke=max(3, r * 0.09)))


def goal(c, x, y, s=1.0, a=1.0):
    with at(c, x, y, s=s):
        for i in range(-300, 301, 40): line(c, [(i, -260), (i * 0.85, -20)], 3, '#ffffff', 0.6 * a)
        for j in range(-260, -10, 40): line(c, [(-300, j), (300, j)], 3, '#ffffff', 0.6 * a)
        limb(c, [(-310, 0), (-310, -280), (310, -280), (310, 0)], 22, '#ffffff', lw=6, a=a)


def flag(c, x, y, s=1.0, t=0):
    with at(c, x, y, s=s):
        limb(c, [(0, 0), (0, -320)], 10, '#d8dde8', lw=4)
        limb(c, [(0, -310), (200, -310)], 8, '#d8dde8', lw=4)
        rrect(c, 0, -310, 200, 120, 4, '#ffffff', lw=5, cel=False)
        c.drawRect(skia.Rect(0, -310, 90, -250), paint('#4361ee'))
        for k in range(6): c.drawRect(skia.Rect(0 if k > 2 else 90, -310 + k * 20, 200, -300 + k * 20), paint('#ef476f'))
        c.drawRect(skia.Rect(0, -310, 200, -190), paint(INK, stroke=5))


def lander(c, x, y, s=1.0):
    with at(c, x, y, s=s):
        for sx in (-1, 1):
            line(c, [(sx * 80, -160), (sx * 170, 0)], 12); line(c, [(sx * 170, 0), (sx * 210, 0)], 14)
        rrect(c, -130, -230, 260, 110, 14, '#e6b422', lw=7)
        poly(c, [(-90, -230), (-110, -330), (-40, -400), (60, -400), (110, -330), (90, -230)], '#d8dde8', lw=7)
        circle(c, 0, -320, 30, '#1b1d3a', lw=5, cel=False)


def astronaut(c, x, y, s=1.0, seed=0, jump=0.0, arms_up=0.0, walk=None):
    person(c, x, y, s, seed=seed, jump=jump, arms_up=arms_up, walk=walk, face=s > 0.5)
    hy = y - jump * 120 * s - 142 * s
    c.drawCircle(x, hy, 36 * s, paint('#bfe8ff', 0.25)); c.drawCircle(x, hy, 36 * s, paint(INK, stroke=max(2, 4 * s)))
    c.drawCircle(x - 12 * s, hy - 14 * s, 5 * s, paint('#ffffff', 0.8))


def moon_stadium(c, base, t=0, cheer=0.0, seed=2):
    """low stands on the Moon packed with astronauts"""
    c.drawRect(skia.Rect(0, base - 420, W, base - 40), paint('#3a3f55'))
    for row in range(4):
        c.drawRect(skia.Rect(0, base - 420 + row * 95, W, base - 410 + row * 95), paint('#2a2e40'))
    r = random.Random(seed)
    for row in range(4):
        for i in range(12):
            x = 40 + i * 92 + (row % 2) * 46; yy = base - 330 + row * 95
            j = max(0, math.sin(t * 7 + i + row)) * 0.3 * cheer
            astronaut(c, x, yy, 0.45, seed=r.randint(0, 999), jump=j, arms_up=cheer)
    c.drawRect(skia.Rect(0, base - 60, W, base), paint('#4361ee')); line(c, [(0, base - 60), (W, base - 60)], 5)
    text(c, 'MOON CUP', W / 2, base - 30, 40, '#ffffff', ink=False)


def golf_club(c, x, y, s=1.0, rot=0):
    with at(c, x, y, rot=rot, s=s):
        line(c, [(0, 0), (0, 300)], 12, '#c0c7d1'); line(c, [(0, 0), (0, 300)], 4, '#ffffff', 0.6)
        rrect(c, -50, 290, 70, 34, 10, '#8d99ae', lw=5, cel=False)


# ------------------------------------------------------------------ ocean
def underwater(c, t=0, top='#1fa3d6', bot='#06324f', rays=True):
    vgrad(c, top, bot)
    if rays:
        for i in range(6):
            x = 120 + i * 180 + math.sin(t * 0.5 + i) * 30
            p = path_poly([(x - 30, 0), (x + 30, 0), (x + 160, H), (x + 40, H)])
            c.drawPath(p, paint('#ffffff', 0.05))
    r = random.Random(4)
    for i in range(24):
        bx = r.uniform(0, W); sp = r.uniform(60, 160)
        by = (r.uniform(0, H) - t * sp) % H
        c.drawCircle(bx + math.sin(t * 2 + i) * 8, by, r.uniform(4, 11), paint('#ffffff', 0.35))
        c.drawCircle(bx + math.sin(t * 2 + i) * 8, by, r.uniform(4, 11), paint('#ffffff', 0.5, stroke=2))


def sea_surface(c, y, t=0, color='#2b9be0'):
    vgrad(c, '#7ec8ff', '#e3f4ff', rect=(0, 0, W, y))
    pts = [(-40 + i * 60, y + math.sin(i * 0.9 + t * 3) * 10) for i in range(22)]
    p = path_poly(pts, closed=False); p.lineTo(W + 40, H + 40); p.lineTo(-40, H + 40); p.close()
    pp = skia.Paint(AntiAlias=True); pp.setShader(skia.GradientShader.MakeLinear([(0, y), (0, H)], [col('#3fb4f0'), col('#0b4f80')]))
    c.drawPath(p, pp); c.drawPath(path_poly(pts, closed=False), paint(INK, stroke=5))


def swimmer(c, x, y, s=1.0, t=0.0, fin=True, flip=False):
    """side view freestyle swimmer heading +x (cap, goggles, monofin)"""
    SK = '#f0c09a'; CAP = '#e8eef7'
    ph = t * 2 * math.pi * 1.4
    with at(c, x, y, s=s):
        if flip: c.scale(-1, 1)
        roll = math.sin(ph) * 6
        # legs together + monofin (dolphin kick)
        k = math.sin(ph * 2) * 0.35
        hip = (-60, 6)
        knee = (hip[0] - 90, hip[1] + math.sin(k) * 40)
        foot = (knee[0] - 90, knee[1] + math.sin(k * 1.6) * 60)
        limb(c, [hip, knee, foot], 40, SK, lw=5)
        if fin:
            with at(c, foot[0], foot[1], rot=math.degrees(k * 1.4)):
                poly(c, [(10, -12), (-110, -70), (-90, 0), (-110, 70), (10, 12)], '#1b1d3a', lw=5, smooth=0.3)
        # body (black suit)
        rrect(c, -80, -30, 190, 66, 32, '#1b1d3a', lw=6, cel=False)
        c.drawRect(skia.Rect(-80, -6, 110, 2), paint('#3ec8f0', 0.8))
        # far arm
        a = ph + math.pi
        ex, ey = 80 + math.cos(a) * 90, math.sin(a) * 70
        limb(c, [(80, -6), (ex, ey), (ex + math.cos(a + 0.6) * 80, ey + math.sin(a + 0.6) * 60)], 26, shade(SK, 0.82), lw=5)
        # head
        with at(c, 145, -4 + roll):
            circle(c, 0, 0, 42, SK, lw=6)
            hp = skia.Path(); hp.addArc(skia.Rect(-44, -44, 44, 44), 170, 200); hp.close()
            c.drawPath(hp, paint(CAP)); c.drawPath(hp, paint(INK, stroke=5))
            rrect(c, 4, -14, 40, 18, 9, '#ffd166', lw=4, cel=False)
        # near arm
        a = ph
        ex, ey = 80 + math.cos(a) * 90, math.sin(a) * 70
        limb(c, [(80, -6), (ex, ey), (ex + math.cos(a + 0.6) * 80, ey + math.sin(a + 0.6) * 60)], 28, SK, lw=5)
        # splash
        for i in range(5):
            q = (t * 3 + i / 5) % 1
            c.drawCircle(150 - q * 300, -50 - math.sin(q * 3) * 30, 10 * (1 - q), paint('#ffffff', 0.7 * (1 - q)))


def shark(c, x, y, s=1.0, t=0.0, holo=False, flip=False, mouth=0.3):
    """side view cartoon great white heading +x. holo=True draws a glowing computer-model version"""
    BODY, BELLY = ('#7f8fa6', '#f2f4f8') if not holo else ('#3ec8f0', '#3ec8f0')
    sw = math.sin(t * 7) * 0.18
    with at(c, x, y, s=s):
        if flip: c.scale(-1, 1)
        a = 0.35 if holo else 1.0
        body = path_poly([(260, 6), (200, -48), (80, -78), (-60, -70), (-200, -34), (-280, -8), (-280, 8), (-200, 30), (-60, 56), (80, 60), (200, 40)], True, smooth=0.8)
        tail = path_poly([(-270, 0), (-380, -110 + sw * 80), (-340, 0), (-370, 90 + sw * 60)], True, smooth=0.2)
        dorsal = path_poly([(20, -70), (-30, -170), (-70, -66)], True, smooth=0.2)
        pec = path_poly([(70, 30), (10, 120), (-10, 40)], True, smooth=0.2)
        for p_ in (tail, dorsal):
            c.drawPath(p_, paint(BODY, a)); c.drawPath(p_, paint(INK if not holo else '#bff3ff', stroke=6))
        c.drawPath(body, paint(BODY, a))
        if not holo:
            c.save(); c.clipPath(body, doAntiAlias=True)
            c.drawPath(path_poly([(280, 10), (100, 0), (-60, 10), (-300, 0), (-300, 120), (300, 120)], True, smooth=0.6), paint(BELLY))
            c.restore()
        else:
            c.save(); c.clipPath(body, doAntiAlias=True)
            for i in range(-300, 300, 34): line(c, [(i, -90), (i + 40, 90)], 2, '#bff3ff', 0.7)
            for j in range(-80, 80, 26): line(c, [(-300, j), (300, j)], 2, '#bff3ff', 0.7)
            c.restore()
        c.drawPath(body, paint(INK if not holo else '#bff3ff', stroke=6))
        c.drawPath(pec, paint(BODY, a)); c.drawPath(pec, paint(INK if not holo else '#bff3ff', stroke=5))
        for gx in (110, 128, 146): arc(c, gx, 0, 12, 26, 250, 40, 4, INK if not holo else '#bff3ff', 0.6)
        c.drawCircle(196, -16, 9, paint(INK if not holo else '#ffffff'))
        # toothy grin
        mp = skia.Path(); mp.moveTo(150, 20); mp.quadTo(210, 28 + 30 * mouth, 252, 12); mp.quadTo(210, 30, 150, 20); mp.close()
        c.drawPath(mp, paint('#7a1d24' if not holo else '#bff3ff', a))
        for i in range(6):
            tx = 160 + i * 15
            c.drawPath(path_poly([(tx, 21), (tx + 6, 32), (tx + 12, 21)]), paint('#ffffff'))
        if holo:
            glow(c, 0, 0, 380, '#3ec8f0', 0.25)


def medal(c, x, y, s=1.0, rot=0):
    with at(c, x, y, rot=rot, s=s):
        poly(c, [(-40, -150), (-10, -150), (20, -40), (-10, -40)], '#ef476f', lw=5)
        poly(c, [(40, -150), (10, -150), (-20, -40), (10, -40)], '#4361ee', lw=5)
        circle(c, 0, 20, 70, '#ffd166', lw=7)
        c.drawCircle(0, 20, 50, paint('#e0a93a', stroke=6))
        text(c, '1', 0, 20, 64, '#b07d1e', ink=False)


def tv(c, x, y, s=1.0, label='2017'):
    with at(c, x, y, s=s):
        rrect(c, -330, -230, 660, 430, 40, '#2b2d42', lw=8)
        line(c, [(-120, -300), (0, -230)], 8); line(c, [(120, -300), (0, -230)], 8)
        rrect(c, -290, -195, 580, 330, 20, '#1fa3d6', lw=5, cel=False)
        label_pill(c, label, 0, 165, 44, '#ff5964', '#ffffff')


def speedo(c, x, y, r, value, vmax=50, unit='km/h', t=0):
    with at(c, x, y):
        circle(c, 0, 0, r, '#ffffff', lw=8, cel=False)
        arc(c, 0, 0, r * 0.82, r * 0.82, 150, 240, r * 0.12, '#e9eef7')
        arc(c, 0, 0, r * 0.82, r * 0.82, 150, 240 * clamp(value / vmax), r * 0.12, '#ff5964')
        a = math.radians(150 + 240 * clamp(value / vmax))
        line(c, [(0, 0), (math.cos(a) * r * 0.7, math.sin(a) * r * 0.7)], 10)
        circle(c, 0, 0, 16, INK, ink=False, cel=False)
        text(c, f'{int(value)}', 0, r * 0.45, r * 0.34, INK, ink=False)
        text(c, unit, 0, r * 0.72, r * 0.14, INK, ink=False)


def bars_compare(c, x, y, items, maxv, k=1.0, h=520):
    """vertical bars: items = [(label, value, colour)]"""
    n = len(items); bw = 170
    for i, (lab, v, colr) in enumerate(items):
        bx = x + (i - (n - 1) / 2) * (bw + 90)
        hh = h * v / maxv * ease_out(k)
        rrect(c, bx - bw / 2, y - hh, bw, max(hh, 4), 20, colr, lw=6)
        text(c, lab, bx, y + 50, 48, '#ffffff')
        text(c, f'{v:g}', bx, y - hh - 50, 60, '#ffd400')


# ------------------------------------------------------------------ road running
def road(c, horizon, t=0, scroll=0.0, sky_top='#7cc6ff', sky_bot='#fff1d6', grass='#7ccf5c', city=False):
    vgrad(c, sky_top, sky_bot, rect=(0, 0, W, horizon))
    if city: skyline(c, horizon, t, lit=0.2, seed=6)
    c.drawRect(skia.Rect(0, horizon, W, H), paint(grass))
    p = path_poly([(W / 2 - 40, horizon), (W / 2 + 40, horizon), (W + 260, H), (-260, H)])
    c.drawPath(p, paint('#5c6370')); c.drawPath(p, paint(INK, stroke=5))
    for i in range(12):
        q = ((i / 12) + scroll * 0.6) % 1
        y0 = horizon + (H - horizon) * q ** 2; y1 = horizon + (H - horizon) * min(1, (q + 0.035)) ** 2
        w0 = 3 + 14 * q ** 2
        c.drawPath(path_poly([(W / 2 - w0, y0), (W / 2 + w0, y0), (W / 2 + w0 * 1.1, y1), (W / 2 - w0 * 1.1, y1)]), paint('#ffffff', 0.85))
    line(c, [(0, horizon), (W, horizon)], 5)


def mile_sign(c, x, y, mile, s=1.0):
    with at(c, x, y, s=s):
        limb(c, [(0, 0), (0, -300)], 16, '#8d99ae', lw=5)
        rrect(c, -150, -470, 300, 190, 26, '#06d6a0', lw=8)
        text(c, 'MILE', 0, -430, 50, '#ffffff', ink=False)
        text(c, str(mile), 0, -345, 104, '#ffffff', ink=False)


def brick_wall(c, x, y, w, h, crack=0.0):
    rrect(c, x, y, w, h, 6, '#c0573d', lw=7, cel=False)
    bh = 60
    for row in range(int(h // bh)):
        yy = y + row * bh
        line(c, [(x, yy), (x + w, yy)], 5, '#8a3b28')
        off = 0 if row % 2 else 60
        for bx in range(int(x + off), int(x + w), 120): line(c, [(bx, yy), (bx, yy + bh)], 5, '#8a3b28')
    if crack > 0:
        cx, cy = x + w / 2, y + h / 2
        for i in range(8):
            a = i * math.pi / 4 + 0.3
            line(c, [(cx, cy), (cx + math.cos(a) * 160 * crack, cy + math.sin(a) * 160 * crack)], 7, INK)


def finish_arch(c, x, y, s=1.0, txt='FINISH'):
    with at(c, x, y, s=s):
        for sx in (-1, 1): rrect(c, sx * 380 - 30, -600, 60, 600, 20, '#ef476f', lw=7)
        rrect(c, -420, -720, 840, 160, 40, '#ef476f', lw=8)
        text(c, txt, 0, -640, 110, '#ffffff', ink=False)


def sweat(c, x, y, s=1.0, t=0, n=3):
    for i in range(n):
        q = (t * 1.5 + i / n) % 1
        dx = x + (i - 1) * 60 * s; dy = y + q * 120 * s
        with at(c, dx, dy, s=s * (1 - q * 0.4)):
            c.drawPath(path_poly([(0, -26), (16, 6), (0, 20), (-16, 6)], True, smooth=0.5), paint('#8fdcff', 1 - q))
            c.drawPath(path_poly([(0, -26), (16, 6), (0, 20), (-16, 6)], True, smooth=0.5), paint(INK, (1 - q) * 0.8, stroke=3))


def puff(c, x, y, t, s=1.0):
    q = (t * 2.2) % 1
    circle(c, x + q * 90 * s, y - q * 30 * s, (20 + q * 40) * s, '#ffffff', lw=4, a=0.8 * (1 - q), cel=False)


# ------------------------------------------------------------------ space weather / power
def sun_flare(c, x, y, r, t=0, flare=0.0):
    glow(c, x, y, r * 2.2, '#ffb347', 0.55)
    for i in range(14):
        a = i * 2 * math.pi / 14 + t * 0.3
        L = r * (1.25 + 0.12 * math.sin(t * 3 + i * 1.7))
        line(c, [(x + math.cos(a) * r * 0.95, y + math.sin(a) * r * 0.95), (x + math.cos(a) * L, y + math.sin(a) * L)], r * 0.12, '#ffcf5c', 0.8)
    pp = skia.Paint(AntiAlias=True)
    pp.setShader(skia.GradientShader.MakeRadial((x - r * 0.3, y - r * 0.3), r * 1.3, [col('#fff3b0'), col('#ffb000'), col('#ff6a00')], [0, 0.5, 1]))
    c.drawCircle(x, y, r, pp); c.drawCircle(x, y, r, paint(INK, stroke=LW))
    for i in range(6):
        rr = random.Random(i)
        c.drawCircle(x + rr.uniform(-0.5, 0.5) * r, y + rr.uniform(-0.5, 0.5) * r, r * rr.uniform(0.05, 0.1), paint('#e05a00', 0.5))
    if flare > 0:   # coronal mass ejection blob heading right
        fx = x + r + flare * 900
        glow(c, fx, y, 160 + flare * 120, '#ff7a00', 0.6)
        circle(c, fx, y, 60 + flare * 70, '#ffb347', ink=False, cel=False, a=0.8)


def magnetosphere(c, x, y, r, t=0, hit=0.0):
    for k in range(4):
        rr = r * (1.4 + k * 0.45)
        squash = 1 - 0.25 * hit
        c.drawOval(skia.Rect(x - rr * squash, y - rr * 0.75, x + rr * 1.3, y + rr * 0.75), paint('#8fdcff', 0.35 - k * 0.06, stroke=6))


def aurora(c, y0, t, k=1.0, colors=('#3cff9e', '#ff4f7b')):
    for band, cc in enumerate(colors):
        for i in range(36):
            x = i * 32 - 40
            h = 380 + 160 * math.sin(i * 0.35 + t * 1.2 + band * 2) + 80 * math.sin(i * 0.9 - t * 2)
            yb = y0 + band * 120 + 60 * math.sin(i * 0.25 + t + band)
            p = skia.Paint(AntiAlias=True)
            p.setShader(skia.GradientShader.MakeLinear([(0, yb - h), (0, yb)], [col(cc, 0), col(cc, 0.55 * k)]))
            c.drawRect(skia.Rect(x, yb - h, x + 34, yb), p)


def night_city(c, base, t=0, lit=1.0, seed=6):
    skyline(c, base, t, lit=lit, seed=seed, palette=('#2b3150', '#343b60', '#262b47', '#3b4370'))
    c.drawRect(skia.Rect(0, base, W, H), paint('#1d2036')); line(c, [(0, base), (W, base)], 5)


def telegraph(c, x, y, s=1.0, t=0, fire=0.0):
    with at(c, x, y, s=s):
        limb(c, [(0, 0), (0, -700)], 34, '#8b5a2b', lw=6)
        limb(c, [(-160, -640), (160, -640)], 20, '#8b5a2b', lw=5)
        for sx in (-130, -50, 50, 130):
            circle(c, sx, -660, 14, '#bfe8ff', lw=4, cel=False)
            line(c, [(sx, -660), (sx + 600, -620)], 4, INK); line(c, [(sx, -660), (sx - 600, -620)], 4, INK)
        if fire > 0:
            for i in range(10):
                rr = random.Random(i + int(t * 10))
                burst(c, rr.uniform(-140, 140), -660, 6, 30 + 40 * fire * rr.random(), 6, '#fff3a0', 0.9, width=4)
            for i in range(3):
                fx = -80 + i * 80; fh = 90 + 30 * math.sin(t * 9 + i)
                poly(c, [(fx - 30, -640), (fx, -640 - fh * fire), (fx + 30, -640)], '#ff8a00', lw=4, smooth=0.6)
                poly(c, [(fx - 14, -640), (fx, -640 - fh * fire * 0.6), (fx + 14, -640)], '#ffd400', lw=0, smooth=0.6)


def torch_beam(c, x, y, ang=-20, length=700, a=0.35):
    with at(c, x, y, rot=ang):
        p = path_poly([(0, -14), (length, -170), (length, 170), (0, 14)])
        pp = skia.Paint(AntiAlias=True)
        pp.setShader(skia.GradientShader.MakeLinear([(0, 0), (length, 0)], [col('#fff6c8', a), col('#fff6c8', 0)]))
        c.drawPath(p, pp)
        rrect(c, -70, -18, 80, 36, 10, '#2b2d42', lw=4, cel=False)


def no_icon(c, x, y, r, kind):
    with at(c, x, y):
        circle(c, 0, 0, r, '#ffffff', lw=8, cel=False)
        if kind == 'wifi':
            for k in range(3): arc(c, 0, r * 0.35, r * (0.3 + k * 0.22), r * (0.3 + k * 0.22), 225, 90, 12, INK)
            c.drawCircle(0, r * 0.35, 12, paint(INK))
        else:
            for k in range(4): rrect(c, -r * 0.5 + k * r * 0.28, r * 0.4 - (k + 1) * r * 0.2, r * 0.18, (k + 1) * r * 0.2, 4, INK, ink=False, cel=False)
        line(c, [(-r * 0.7, -r * 0.7), (r * 0.7, r * 0.7)], 18, '#ff5964')


def tap(c, x, y, s=1.0, t=0, flow=1.0):
    with at(c, x, y, s=s):
        rrect(c, -200, -60, 220, 60, 20, '#c0c7d1', lw=6)
        rrect(c, -10, -60, 60, 160, 20, '#c0c7d1', lw=6)
        rrect(c, -150, -110, 50, 60, 12, '#8d99ae', lw=5, cel=False)
        if flow > 0.05:
            line(c, [(20, 100), (20, 100 + 500 * flow)], 26 * flow, '#5ab8ff', 0.8)
        else:
            q = (t * 0.8) % 1
            if q < 0.6:
                with at(c, 20, 110 + q * 300): c.drawPath(path_poly([(0, -22), (14, 4), (0, 18), (-14, 4)], True, smooth=0.5), paint('#5ab8ff'))


def transformer(c, x, y, s=1.0, t=0, burn=0.0):
    with at(c, x, y, s=s):
        rrect(c, -260, -420, 520, 420, 20, '#8d99ae', lw=8)
        for i in range(9): rrect(c, -240 + i * 56, -380, 26, 340, 8, '#6c7489', lw=4, cel=False)
        for sx in (-150, 0, 150):
            limb(c, [(sx, -420), (sx, -560)], 40, '#e9e2d8', lw=5)
            for k in range(4): c.drawOval(skia.Rect(sx - 34, -440 - k * 34 - 10, sx + 34, -440 - k * 34 + 10), paint('#c9c0b0')); 
        label_pill(c, 'DANGER', 0, -200, 44, '#ffd400')
        if burn > 0:
            for i in range(5):
                q = (t * 0.6 + i / 5) % 1
                circle(c, -120 + i * 60 + q * 40, -560 - q * 400, 50 + q * 80, '#3a3a44', ink=False, cel=False, a=0.7 * (1 - q) * burn)
            for i in range(4):
                fx = -180 + i * 120; fh = 160 + 50 * math.sin(t * 8 + i)
                poly(c, [(fx - 60, -420), (fx, -420 - fh * burn), (fx + 60, -420)], '#ff6a00', lw=5, smooth=0.6)
                poly(c, [(fx - 30, -420), (fx, -420 - fh * burn * 0.6), (fx + 30, -420)], '#ffd400', lw=0, smooth=0.6)


def golf_ball(c, x, y, r=14, a=1.0):
    circle(c, x, y, r, '#ffffff', lw=max(2, r * 0.2), a=a, cel=False)
    if r > 10:
        for i in range(5): c.drawCircle(x - r * 0.35 + (i % 3) * r * 0.35, y - r * 0.2 + (i // 3) * r * 0.4, r * 0.09, paint('#c9ced8', a))


def tee(c, x, y, s=1.0):
    with at(c, x, y, s=s):
        poly(c, [(-14, -20), (14, -20), (4, 40), (-4, 40)], '#ff5964', lw=4)


def photo(c, x, y, w, h, rot=0, label='NASA PHOTO'):
    with at(c, x, y, rot=rot):
        rrect(c, -w / 2 - 24, -h / 2 - 24, w + 48, h + 110, 8, '#ffffff', lw=6, cel=False)
        c.save(); c.clipPath(rrect_path(-w / 2, -h / 2, w, h, 4), doAntiAlias=True)
        c.drawRect(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), paint('#8a909d'))
        r = random.Random(3)
        for i in range(16):
            crater(c, r.uniform(-w / 2, w / 2), r.uniform(-h / 2, h / 2), r.uniform(20, 60), a=0.8)
        c.restore()
        c.drawRect(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), paint(INK, stroke=4))
        text(c, label, 0, h / 2 + 50, 44, INK, ink=False)


# ------------------------------------------------------------------ ice
def ice_lake(c, y, t=0, crack=0.0, hole=None):
    """frozen lake surface from y down; hole=(x, y, rx) open water"""
    vgrad(c, '#bfe6ff', '#eef8ff', rect=(0, 0, W, y))
    pts = [(-100 + i * 140, y - 60 - 40 * abs(math.sin(i * 1.3))) for i in range(11)]
    p = path_poly(pts, closed=False, smooth=1.0); p.lineTo(W + 100, y + 10); p.lineTo(-100, y + 10); p.close()
    c.drawPath(p, paint('#8fb4cf'))
    for x in (120, 300, 860, 990): 
        with at(c, x, y - 20, s=0.7):
            poly(c, [(0, -260), (-70, -60), (-40, -60), (-100, 40), (100, 40), (40, -60), (70, -60)], '#2f6b4f', lw=5)
    pp = skia.Paint(AntiAlias=True); pp.setShader(skia.GradientShader.MakeLinear([(0, y), (0, H)], [col('#dff3ff'), col('#9fd0ef')]))
    c.drawRect(skia.Rect(0, y, W, H), pp); line(c, [(0, y), (W, y)], 5)
    for i in range(10):
        rr = random.Random(i); x0 = rr.uniform(0, W); y0 = rr.uniform(y + 50, H)
        line(c, [(x0, y0), (x0 + rr.uniform(60, 200), y0 + rr.uniform(-10, 10))], 4, '#ffffff', 0.6)
    if crack > 0:
        cx, cy = W / 2, y + 380
        r = random.Random(7)
        for i in range(9):
            a = i * 0.7 + 0.3; L = 420 * crack * r.uniform(0.6, 1.0)
            pts = [(cx, cy)]
            for k in range(1, 5): pts.append((cx + math.cos(a) * L * k / 4 + r.uniform(-20, 20), cy + math.sin(a) * L * k / 4 * 0.45 + r.uniform(-10, 10)))
            line(c, pts, 6, '#3a6f9a')
    if hole:
        hx, hy, rx = hole
        p = path_poly([(hx + math.cos(a) * rx * (1 + 0.12 * math.sin(a * 5)), hy + math.sin(a) * rx * 0.38 * (1 + 0.12 * math.sin(a * 5))) for a in [i * math.pi / 12 for i in range(24)]], True, smooth=0.5)
        c.drawPath(p, paint('#13405e')); c.drawPath(p, paint(INK, stroke=6))
        for i in range(5):
            q = (t * 0.7 + i / 5) % 1
            c.drawOval(skia.Rect(hx - rx * q * 0.8, hy - rx * 0.3 * q, hx + rx * q * 0.8, hy + rx * 0.3 * q), paint('#5ab8ff', (1 - q) * 0.6, stroke=4))


def water_over(c, hx, hy, rx, t):
    """front lip of the ice hole + water surface so a character looks submerged"""
    p = skia.Path(); p.addRect(skia.Rect(hx - rx - 40, hy, hx + rx + 40, H))
    pp = skia.Paint(AntiAlias=True); pp.setShader(skia.GradientShader.MakeLinear([(0, hy), (0, hy + 300)], [col('#13405e', 0.92), col('#0a2638', 0.97)]))
    c.save(); c.clipPath(oval_path(hx, hy, rx, rx * 0.38), doAntiAlias=True); c.restore()
    wave = [(hx - rx + i * rx / 8, hy + math.sin(i + t * 4) * 6) for i in range(17)]
    w = path_poly(wave, closed=False); w.lineTo(hx + rx, hy + rx * 0.38); w.lineTo(hx - rx, hy + rx * 0.38); w.close()
    c.drawPath(w, paint('#13405e', 0.92))
    c.drawPath(path_poly(wave, closed=False), paint('#8fdcff', stroke=5))
    lip = skia.Op(oval_path(hx, hy + 30, rx * 1.4, rx * 0.6), oval_path(hx, hy, rx, rx * 0.38), skia.PathOp.kDifference_PathOp)
    clipr = skia.Path(); clipr.addRect(skia.Rect(hx - rx * 1.5, hy, hx + rx * 1.5, hy + rx))
    lip = skia.Op(lip, clipr, skia.PathOp.kIntersect_PathOp)
    c.drawPath(lip, paint('#dff3ff')); c.drawPath(lip, paint(INK, stroke=5))


def under_ice(c, t):
    vgrad(c, '#0e5f8f', '#031623')
    c.drawRect(skia.Rect(0, 0, W, 300), paint('#cfeaff', 0.85)); line(c, [(0, 300), (W, 300)], 6)
    glow(c, W / 2, 300, 240, '#ffffff', 0.5)
    c.drawOval(skia.Rect(W / 2 - 180, 260, W / 2 + 180, 340), paint('#1b6aa0'))
    r = random.Random(1)
    for i in range(30):
        x = W / 2 + r.uniform(-240, 240); y = (r.uniform(400, H) - t * r.uniform(150, 400)) % (H - 300) + 300
        c.drawCircle(x, y, r.uniform(6, 16), paint('#ffffff', 0.5))


def frost(c, x, y, s, t, k=1.0):
    r = random.Random(3)
    for i in range(16):
        px = x + r.uniform(-220, 220) * s; py = y + r.uniform(-500, -100) * s
        with at(c, px, py, rot=r.uniform(0, 90), s=s * r.uniform(0.5, 1.0) * k):
            for a in range(3): line(c, [(-14, 0), (14, 0)], 4, '#e8f7ff'); c.rotate(60)


def one_ten_one(c, x, y, s=1.0, hi=None):
    with at(c, x, y, s=s):
        for i, (lab, sub) in enumerate((('1', 'MINUTE'), ('10', 'MINUTES'), ('1', 'HOUR'))):
            cx = (i - 1) * 300; on = hi is None or hi == i
            circle(c, cx, 0, 120, '#ffd400' if on else '#4a6a86', lw=8, cel=False)
            text(c, lab, cx, -10, 130, INK if on else '#cfe3f2', ink=False)
            text(c, sub, cx, 160, 50, '#ffffff', lw=7)


# ------------------------------------------------------------------ body / gum
def gum_blob(c, x, y, r, t=0):
    pts = [(x + math.cos(a) * r * (1 + 0.12 * math.sin(a * 3 + t * 3)), y + math.sin(a) * r * 0.8 * (1 + 0.1 * math.cos(a * 2 + t * 2))) for a in [i * math.pi / 8 for i in range(16)]]
    poly(c, pts, '#ff8fc1', lw=6, smooth=1.0)
    c.drawCircle(x - r * 0.3, y - r * 0.3, r * 0.18, paint('#ffffff', 0.7))


def gum_pack(c, x, y, s=1.0, rot=0):
    with at(c, x, y, rot=rot, s=s):
        rrect(c, -170, -90, 340, 180, 20, '#06d6a0', lw=7)
        for i in range(5): rrect(c, -150 + i * 62, -120, 50, 70, 8, '#ffffff', lw=4, cel=False)
        text(c, 'GUM', 0, 20, 80, '#ffffff', ink=False)


def gut_map(c, x, y, s=1.0, t=0, pos=None):
    """cartoon digestive tract; pos 0..1 = where a gum blob is (mouth->stomach->intestines->out)"""
    with at(c, x, y, s=s):
        # torso outline
        rrect(c, -300, -620, 600, 1100, 260, '#ffd9c2', lw=8)
        line(c, [(0, -760), (0, -470)], 40, '#ff9fb5')     # throat
        c.drawPath(path_poly([(0, -470), (120, -440), (180, -340), (120, -230), (-40, -220), (-80, -300), (-40, -420)], True, smooth=0.8), paint('#ff7a9a'))
        c.drawPath(path_poly([(0, -470), (120, -440), (180, -340), (120, -230), (-40, -220), (-80, -300), (-40, -420)], True, smooth=0.8), paint(INK, stroke=6))
        tube = [(-40, -220), (-160, -150), (160, -100), (-160, -40), (160, 20), (-160, 80), (160, 140), (-160, 200), (160, 260), (0, 340), (0, 440)]
        p = path_poly(tube, closed=False, smooth=1.0)
        c.drawPath(p, paint(INK, stroke=58)); c.drawPath(p, paint('#ff9fb5', stroke=46))
        if pos is not None:
            # path: throat -> stomach -> tube
            path = [(0, -760), (0, -470), (60, -340)] + tube
            seg = pos * (len(path) - 1); i = min(int(seg), len(path) - 2); u = seg - i
            gx = lerp(path[i][0], path[i + 1][0], u); gy = lerp(path[i][1], path[i + 1][1], u)
            gum_blob(c, gx, gy, 26, t)


def doctor(c, x, y, s=1.0, t=0):
    person(c, x, y, s, seed=21)
    with at(c, x, y, s=s):
        rrect(c, -30, -118, 60, 70, 14, '#ffffff', lw=4, cel=False)
        arc(c, 0, -100, 16, 20, 0, 180, 3, '#2b2d42')


def toilet(c, x, y, s=1.0):
    with at(c, x, y, s=s):
        rrect(c, -110, -420, 220, 160, 20, '#ffffff', lw=7)
        oval(c, 0, -230, 190, 70, '#ffffff', lw=7)
        c.drawOval(skia.Rect(-140, -260, 140, -200), paint('#bfe8ff'))
        poly(c, [(-110, -200), (110, -200), (70, 0), (-70, 0)], '#ffffff', lw=7, shadow_pts=[(20, -200), (110, -200), (70, 0), (20, 0)])


# ------------------------------------------------------------------ seasons / tilt
def tilted_earth(c, x, y, r, tilt=23.5, t=0, show_angle=True):
    with at(c, x, y, rot=tilt):
        line(c, [(0, -r * 1.45), (0, r * 1.45)], 8, '#ffffff', 0.9)
        earth(c, 0, 0, r, rot=t * 20, t=t)
        line(c, [(0, -r * 1.45), (0, -r)], 8, '#ffffff')
    if show_angle and abs(tilt) > 0.5:
        line(c, [(x, y - r * 1.5), (x, y - r * 1.05)], 6, '#ffd400', 0.9)
        arc(c, x, y, r * 1.25, r * 1.25, -90, tilt, 8, '#ffd400')
        text(c, f'{tilt:.1f}°', x + r * 0.55, y - r * 1.45, 64, '#ffd400')


def day_night_clock(c, x, y, r, t=0):
    with at(c, x, y):
        p = skia.Path(); p.addArc(skia.Rect(-r, -r, r, r), -90, 180); p.lineTo(0, 0); p.close()
        c.drawPath(p, paint('#ffd166'))
        q = skia.Path(); q.addArc(skia.Rect(-r, -r, r, r), 90, 180); q.lineTo(0, 0); q.close()
        c.drawPath(q, paint('#24305e'))
        c.drawCircle(0, 0, r, paint(INK, stroke=8))
        text(c, '12h', r * 0.45, 0, r * 0.3, INK, ink=False); text(c, '12h', -r * 0.45, 0, r * 0.3, '#ffffff', ink=False)
        a = t * 2
        line(c, [(0, 0), (math.cos(a) * r * 0.8, math.sin(a) * r * 0.8)], 10, '#ff5964')


def beach(c, y, t=0):
    sky(c, '#4fb3ff', '#cfeeff', sun=(860, 360))
    water_fill(c, y, t, '#2fa0e8', 0.95)
    dunes(c, y + 140, '#f6d695')
    with at(c, 260, y + 160):
        limb(c, [(0, 0), (0, -340)], 12, '#ffffff', lw=4)
        p = skia.Path(); p.addArc(skia.Rect(-180, -420, 180, -260), 180, 180); p.close()
        c.drawPath(p, paint('#ff5964')); c.drawPath(p, paint(INK, stroke=6))


def snow_scene(c, y, t=0):
    vgrad(c, '#9fb7d6', '#e8f0fa')
    for i in range(70):
        r = random.Random(i); x = (r.uniform(0, W) + math.sin(t + i) * 20) % W; yy = (r.uniform(0, H) + t * r.uniform(60, 140)) % H
        c.drawCircle(x, yy, r.uniform(4, 9), paint('#ffffff'))
    c.drawRect(skia.Rect(0, y, W, H), paint('#ffffff')); line(c, [(0, y), (W, y)], 5)
    with at(c, 760, y + 20):
        for k, (w_, hh) in enumerate(((220, 0), (170, -150), (120, -280))): poly(c, [(-w_, hh), (0, hh - 200), (w_, hh)], '#2f8a4f', lw=6)
        poly(c, [(0, -540), (14, -505), (50, -505), (20, -485), (30, -450), (0, -470), (-30, -450), (-20, -485), (-50, -505), (-14, -505)], '#ffd400', lw=4)
    with at(c, 300, y + 40):
        circle(c, 0, -90, 100, '#ffffff', lw=6); circle(c, 0, -260, 70, '#ffffff', lw=6)
        poly(c, [(0, -260), (60, -250), (0, -240)], '#f78c40', lw=3)
        c.drawCircle(-20, -280, 7, paint(INK)); c.drawCircle(20, -280, 7, paint(INK))


def blossom_tree(c, x, y, s=1.0, k=1.0):
    with at(c, x, y, s=s):
        rrect(c, -16, -200, 32, 205, 12, '#8b5a2b', lw=5)
        for dx, dy, r_ in ((-70, -240, 80), (70, -240, 80), (0, -300, 100), (0, -220, 80)):
            circle(c, dx, dy, r_, '#ffb7d0' if k > 0.5 else '#9bd17f', lw=5)


def apple_tree(c, x, y, s=1.0, wilt=0.0):
    with at(c, x, y, s=s):
        rrect(c, -18, -220, 36, 225, 12, '#8b5a2b', lw=5)
        leaf = '#4caf50' if wilt < 0.5 else '#a3a052'
        for dx, dy, r_ in ((-80, -260, 90), (80, -260, 90), (0, -330, 110), (0, -240, 90)):
            circle(c, dx, dy - wilt * 10, r_ * (1 - wilt * 0.25), leaf, lw=5)
        r = random.Random(2)
        for i in range(int(9 * (1 - wilt)) + 1):
            circle(c, r.uniform(-120, 120), r.uniform(-380, -200), 20, '#ef233c', lw=4)


def scarf(c, x, y, s=1.0):
    """draw a scarf on Max standing at (x,y) feet with scale s"""
    with at(c, x, y, s=s):
        rrect(c, -80, -410, 160, 46, 22, '#ef233c', lw=5, cel=False)
        rrect(c, 30, -380, 44, 150, 16, '#ef233c', lw=5, cel=False)
        for k in range(3): line(c, [(-70 + k * 50, -408), (-60 + k * 50, -368)], 6, '#ffffff', 0.8)


# ------------------------------------------------------------------ football pitch
def pitch(c, horizon=700, night=0.0, t=0):
    top = '#0b1030' if night > 0.5 else '#4fb3ff'; bot = '#1d2a6b' if night > 0.5 else '#cfeeff'
    vgrad(c, top, bot, rect=(0, 0, W, horizon))
    if night > 0.5: stars(c, 60, seed=4, rect=(0, 0, W, horizon - 100), t=t)
    for x in (120, 960):
        rrect(c, x - 10, horizon - 520, 20, 520, 6, '#8d99ae', lw=4, cel=False)
        rrect(c, x - 70, horizon - 580, 140, 70, 10, '#ffffff' if night > 0.5 else '#c0c7d1', lw=5, cel=False)
        if night > 0.5: glow(c, x, horizon - 545, 260, '#fff6c8', 0.45)
    c.drawRect(skia.Rect(0, horizon - 120, W, horizon), paint('#3d4a6b'))
    r = random.Random(1)
    for i in range(40): c.drawCircle(r.uniform(0, W), horizon - r.uniform(20, 110), 10, paint(r.choice(SHIRTS)))
    for i in range(10):
        y0 = horizon + (H - horizon) * (i / 10) ** 1.3; y1 = horizon + (H - horizon) * ((i + 1) / 10) ** 1.3
        c.drawRect(skia.Rect(0, y0, W, y1), paint('#4caf50' if i % 2 else '#5cbf5c'))
    line(c, [(0, horizon), (W, horizon)], 6)
    p = path_poly([(140, horizon + 30), (940, horizon + 30), (1150, H), (-70, H)])
    c.drawPath(p, paint('#ffffff', 0.9, stroke=8))
    c.drawOval(skia.Rect(W / 2 - 240, horizon + 330, W / 2 + 240, horizon + 520), paint('#ffffff', 0.9, stroke=8))
    line(c, [(60, horizon + 425), (W - 60, horizon + 425)], 8, '#ffffff', 0.9)
    if night > 0.5:
        c.drawRect(skia.Rect(0, horizon, W, H), paint('#000020', 0.25))


def player(c, x, y, s=1.0, seed=0, kit='#ef233c', t=0, tired=0.0, run=True):
    person(c, x, y, s, seed=seed, walk=(t * 8 if run else None))
    with at(c, x, y, s=s):
        rrect(c, -24, -118, 48, 64, 18, kit, lw=4, cel=False)
        text(c, str(seed % 20 + 1), 0, -88, 26, '#ffffff', ink=False)
    if tired > 0.3: sweat(c, x, y - 190 * s, s * 0.5, t, n=2)


def scoreboard(c, x, y, s, hours, score='0 - 0'):
    with at(c, x, y, s=s):
        rrect(c, -320, -110, 640, 220, 20, '#1b1d3a', lw=7, cel=False)
        text(c, score, 0, -45, 70, '#ffffff', ink=False)
        h = int(hours); m = int((hours - h) * 60)
        text(c, f'{h:03d}:{m:02d}', 0, 45, 80, '#ffd400', ink=False)


def trophy(c, x, y, s=1.0):
    with at(c, x, y, s=s):
        poly(c, [(-130, -300), (130, -300), (90, -120), (-90, -120)], '#ffd166', lw=7, shadow_pts=[(20, -300), (130, -300), (90, -120), (20, -120)])
        arc(c, -130, -230, 60, 60, 90, 180, 16, '#ffd166'); arc(c, 130, -230, 60, 60, -90, 180, 16, '#ffd166')
        rrect(c, -24, -125, 48, 80, 8, '#ffd166', lw=5, cel=False)
        rrect(c, -110, -50, 220, 50, 10, '#8b5a2b', lw=6, cel=False)


# ------------------------------------------------------------------ water / body
def water_body(c, x, y, s, level, t=0):
    """simple person silhouette filled with water up to `level` (0..1)"""
    with at(c, x, y, s=s):
        body = skia.Path()
        body.addCircle(0, -560, 110)
        body.addRRect(skia.RRect.MakeRectXY(skia.Rect(-170, -440, 170, -40), 90, 90))
        body.addRRect(skia.RRect.MakeRectXY(skia.Rect(-150, -80, -40, 260), 50, 50))
        body.addRRect(skia.RRect.MakeRectXY(skia.Rect(40, -80, 150, 260), 50, 50))
        c.drawPath(body, paint('#ffffff', 0.25))
        c.save(); c.clipPath(body, doAntiAlias=True)
        wy = 260 - (260 + 670) * level
        p = skia.Path(); p.moveTo(-300, wy)
        for i in range(-300, 320, 30): p.lineTo(i, wy + math.sin(i * 0.03 + t * 4) * 10)
        p.lineTo(300, 300); p.lineTo(-300, 300); p.close()
        c.drawPath(p, paint('#3aa0ff', 0.9))
        c.restore()
        c.drawPath(body, paint(INK, stroke=7))


def pee_strip(c, x, y, s=1.0, mark=0):
    cols = ['#fff9c4', '#fff176', '#ffd54f', '#ffb300', '#e08a00', '#b36200']
    with at(c, x, y, s=s):
        for i, cc in enumerate(cols):
            rrect(c, -330 + i * 110, -70, 100, 140, 16, cc, lw=5, cel=False)
        poly(c, [(-280 + mark * 110, -110), (-250 + mark * 110, -150), (-310 + mark * 110, -150)], '#ff5964', lw=4)
        text(c, 'OK', -280, 120, 40, '#06d6a0'); text(c, 'DRINK!', 270, 120, 40, '#ff5964')


def heart(c, x, y, s=1.0, t=0, rate=1.0):
    k = 1 + 0.12 * max(0, math.sin(t * 2 * math.pi * rate)) ** 3
    with at(c, x, y, s=s * k):
        p = skia.Path(); p.moveTo(0, 60)
        p.cubicTo(-160, -40, -90, -170, 0, -90); p.cubicTo(90, -170, 160, -40, 0, 60); p.close()
        blob(c, p, '#ef233c', True, 7, 1.0, (circle_path(60, -60, 60), '#ff6b7a'))


def blood_drop(c, x, y, s=1.0, thick=0.0):
    with at(c, x, y, s=s):
        p = path_poly([(0, -170), (90, 10), (60, 110), (0, 140), (-60, 110), (-90, 10)], True, smooth=0.8)
        blob(c, p, '#9b1022' if thick > 0.5 else '#d7263d', True, 7)
        for i in range(int(12 * thick)):
            r = random.Random(i); c.drawCircle(r.uniform(-50, 50), r.uniform(-60, 100), 10, paint('#6a0a18'))


def kidney(c, x, y, s=1.0, k=1.0):
    with at(c, x, y, s=s):
        p = path_poly([(0, -140), (80, -110), (100, 0), (80, 110), (0, 140), (-40, 60), (-20, 0), (-40, -60)], True, smooth=0.9)
        blob(c, p, lerp_col('#c0392b', '#6c6c78', 1 - k), True, 7)


def lerp_col(a, b, k):
    a = a.lstrip('#'); b = b.lstrip('#')
    ca = [int(a[i:i + 2], 16) for i in (0, 2, 4)]; cb = [int(b[i:i + 2], 16) for i in (0, 2, 4)]
    return '#%02x%02x%02x' % tuple(int(lerp(ca[i], cb[i], clamp(k))) for i in range(3))


def glass(c, x, y, s=1.0, level=1.0, t=0):
    with at(c, x, y, s=s):
        g = path_poly([(-110, -260), (110, -260), (85, 0), (-85, 0)])
        c.drawPath(g, paint('#e8f7ff', 0.6))
        c.save(); c.clipPath(g, doAntiAlias=True)
        wy = -260 * level
        c.drawRect(skia.Rect(-120, wy + math.sin(t * 3) * 4, 120, 10), paint('#3aa0ff', 0.85)); c.restore()
        c.drawPath(g, paint(INK, stroke=7))
        line(c, [(-80, -230), (-60, -30)], 8, '#ffffff', 0.7)


# ------------------------------------------------------------------ asteroid
def asteroid(c, x, y, r, rot=0.0, glow_=False):
    if glow_: glow(c, x, y, r * 2, '#c9a0ff', 0.35)
    with at(c, x, y, rot=rot):
        rr = random.Random(9)
        pts = [(math.cos(a) * r * (0.85 + 0.25 * rr.random()), math.sin(a) * r * (0.7 + 0.2 * rr.random())) for a in [i * math.pi / 9 for i in range(18)]]
        p = path_poly(pts, True, smooth=0.7)
        blob(c, p, '#8a8494', True, 6, 1.0, (skia.Op(circle_path(r * 0.2, r * 0.25, r * 1.1), circle_path(-r * 0.25, -r * 0.25, r), skia.PathOp.kDifference_PathOp), '#6a6474'))
        c.save(); c.clipPath(p, doAntiAlias=True)
        for i in range(6): crater(c, rr.uniform(-r * 0.6, r * 0.6), rr.uniform(-r * 0.4, r * 0.4), r * rr.uniform(0.12, 0.25))
        c.restore()


def satellite(c, x, y, s=1.0, rot=0):
    with at(c, x, y, rot=rot, s=s):
        rrect(c, -110, -16, 80, 32, 4, '#4361ee', lw=3, cel=False); rrect(c, 30, -16, 80, 32, 4, '#4361ee', lw=3, cel=False)
        rrect(c, -30, -26, 60, 52, 8, '#d8dde8', lw=4, cel=False)


def dish(c, x, y, s=1.0):
    with at(c, x, y, s=s):
        p = skia.Path(); p.addArc(skia.Rect(-120, -120, 120, 120), 200, 180); p.close()
        with at(c, 0, 0, rot=-30):
            c.drawPath(p, paint('#e9eef7')); c.drawPath(p, paint(INK, stroke=6))
            line(c, [(0, 0), (0, -150)], 6)
        line(c, [(0, 40), (0, 160)], 12, '#8d99ae')


def telescope(c, x, y, s=1.0, rot=-35):
    with at(c, x, y, s=s):
        line(c, [(0, 0), (-60, 160)], 8); line(c, [(0, 0), (60, 160)], 8); line(c, [(0, 0), (0, 170)], 8)
        with at(c, 0, -10, rot=rot):
            rrect(c, -40, -30, 260, 60, 20, '#ffffff', lw=6)
            rrect(c, 200, -40, 50, 80, 14, '#4361ee', lw=5, cel=False)


# ------------------------------------------------------------------ Christmas
def santa(c, x, y, s=1.0, t=0, wave=False):
    with at(c, x, y, s=s):
        rrect(c, -70, -220, 140, 170, 60, '#d62828', lw=6)
        rrect(c, -74, -120, 148, 26, 8, '#1b1d3a', lw=4, cel=False); rrect(c, -16, -124, 32, 34, 6, '#ffd166', lw=4, cel=False)
        circle(c, 0, -270, 60, '#f3c9a6', lw=6)
        poly(c, [(-60, -260), (60, -260), (50, -200), (0, -170), (-50, -200)], '#ffffff', lw=5, smooth=0.6)
        c.drawCircle(-20, -285, 6, paint(INK)); c.drawCircle(20, -285, 6, paint(INK))
        circle(c, 0, -268, 12, '#ff8a80', lw=3, cel=False)
        poly(c, [(-64, -305), (64, -305), (30, -380), (-10, -400)], '#d62828', lw=5, smooth=0.4)
        rrect(c, -70, -320, 140, 28, 14, '#ffffff', lw=4, cel=False); circle(c, -14, -400, 18, '#ffffff', lw=4, cel=False)
        a = math.sin(t * 8) * 20 if wave else 0
        limb(c, [(60, -190), (110, -260 + a)], 30, '#d62828', lw=5); circle(c, 112, -268 + a, 18, '#ffffff', lw=4, cel=False)


def sleigh(c, x, y, s=1.0, t=0, heat=0.0, reindeer=4):
    with at(c, x, y, s=s):
        if heat > 0:
            glow(c, 0, -60, 420, '#ff6a00', 0.7 * heat)
            for i in range(10):
                q = (t * 3 + i / 10) % 1
                circle(c, -200 - q * 400, -40 + math.sin(i * 2) * 60, 30 * (1 - q) + 6, '#ffb347', ink=False, cel=False, a=heat * (1 - q))
        for i in range(reindeer):
            animal(c, 330 + i * 230, -20, 0.55, 'deer', t * 2, 3)
            if i == reindeer - 1: c.drawCircle(330 + i * 230 + 0.55 * 150, -20 - 0.55 * 200, 14, paint('#ff2b2b'))
        line(c, [(150, -80), (330 + (reindeer - 1) * 230, -80)], 4, '#8b5a2b')
        santa(c, 0, -60, 0.8, t, wave=True)
        poly(c, [(-170, -120), (170, -120), (150, 20), (-130, 20), (-190, -60)], '#b5121b', lw=7, smooth=0.3)
        line(c, [(-200, 50), (200, 50), (240, 10)], 10, '#ffd166')
        rrect(c, -150, -190, 90, 80, 8, '#06d6a0', lw=5, cel=False); rrect(c, -60, -170, 70, 60, 8, '#ffd166', lw=5, cel=False)


def rooftops(c, base, t=0, snow=True, seed=2):
    r = random.Random(seed)
    x = -40
    while x < W + 40:
        w = r.randint(180, 260); h = r.randint(160, 280)
        rrect(c, x, base - h, w, h, 4, r.choice(['#3b4370', '#46507f', '#343b60']), lw=5, cel=False)
        poly(c, [(x - 16, base - h), (x + w / 2, base - h - 110), (x + w + 16, base - h)], '#2b2d42', lw=5)
        if snow: poly(c, [(x - 16, base - h), (x + w / 2, base - h - 110), (x + w + 16, base - h), (x + w / 2, base - h - 80)], '#ffffff', lw=0)
        rrect(c, x + w * 0.65, base - h - 90, 34, 70, 4, '#8a3b28', lw=4, cel=False)
        for k in range(2): rrect(c, x + 30 + k * 80, base - h + 40, 44, 50, 4, '#ffd166', lw=3, cel=False)
        x += w + 10


def dinner_plate(c, x, y, s=1.0, full=1.0):
    with at(c, x, y, s=s):
        oval(c, 0, 0, 330, 140, '#ffffff', lw=7)
        c.drawOval(skia.Rect(-260, -100, 260, 100), paint('#e9eef7', stroke=6))
        if full > 0.05:
            oval(c, -40, -40, 150 * full, 90 * full, '#c98b4a', lw=6)          # turkey
            for i in range(5): circle(c, 120 + (i % 3) * 40, -10 + (i // 3) * 40, 22, '#5cb85c', lw=4, cel=False)   # sprouts
            for i in range(3): oval(c, -150 + i * 50, 50, 40, 26, '#f6c35a', lw=4, cel=False)                         # roasties
            rrect(c, 60, 40, 120, 30, 10, '#f78c40', lw=4, cel=False)                                                  # carrots


def pudding(c, x, y, s=1.0):
    with at(c, x, y, s=s):
        circle(c, 0, 0, 120, '#5a2e1a', lw=7)
        poly(c, [(-110, -40), (-60, -90), (0, -60), (60, -95), (110, -40), (60, -60), (0, -30), (-60, -55)], '#ffffff', lw=5, smooth=0.6)
        for dx in (-20, 20): circle(c, dx, -120, 18, '#d62828', lw=4, cel=False)
        poly(c, [(0, -120), (-50, -150), (-20, -110)], '#2f8a4f', lw=4); poly(c, [(0, -120), (50, -150), (20, -110)], '#2f8a4f', lw=4)


def stomach_balloon(c, x, y, s=1.0, k=0.3, t=0):
    with at(c, x, y, s=s * (0.7 + 0.8 * k)):
        p = path_poly([(0, -170), (120, -140), (180, -40), (120, 70), (-40, 80), (-80, 0), (-40, -120)], True, smooth=0.8)
        blob(c, p, '#ff7a9a', True, 6 / (0.7 + 0.8 * k), 1.0, (circle_path(60, -60, 70), '#ff9fb5'))
        line(c, [(0, -170), (0, -260)], 30 / (0.7 + 0.8 * k), '#ff9fb5')


def sofa(c, x, y, s=1.0):
    with at(c, x, y, s=s):
        rrect(c, -330, -260, 660, 160, 50, '#8e7dff', lw=7)
        rrect(c, -360, -150, 720, 150, 40, '#7a69e8', lw=7)
        for sx in (-360, 300): rrect(c, sx, -220, 60, 220, 30, '#6b5ad0', lw=6)


def fat_blob(c, x, y, s=1.0, label='1 KG'):
    with at(c, x, y, s=s):
        poly(c, [(-120, 40), (-130, -40), (-60, -100), (40, -110), (120, -50), (130, 40)], '#ffe08a', lw=7, smooth=0.9)
        text(c, label, 0, -20, 64, INK, ink=False)


# ------------------------------------------------------------------ goalkeeper
def keeper(c, x, y, s=1.0, t=0, dive=0.0, side=1):
    """goalkeeper person; dive 0..1 tilts him sideways through the air"""
    with at(c, x + side * dive * 260 * s, y - math.sin(dive * math.pi) * 140 * s, rot=side * 70 * dive):
        person(c, 0, 0, s, seed=8, arms_up=1.0 if dive > 0.1 else 0.3)
        with at(c, 0, 0, s=s):
            rrect(c, -24, -118, 48, 64, 18, '#06d6a0', lw=4, cel=False)
            for sx in (-1, 1): circle(c, sx * (38 if dive > 0.1 else 28), -140 if dive > 0.1 else -91, 14, '#ffd166', lw=3, cel=False)


def ball_streak(c, x0, y0, x1, y1, k, r=26, t=0):
    k = clamp(k)
    x, y = lerp(x0, x1, k), lerp(y0, y1, k)
    for i in range(10):
        q = i / 10; tx, ty = lerp(x0, x, q), lerp(y0, y, q)
        c.drawCircle(tx, ty, r * (0.3 + 0.7 * q), paint('#ffffff', 0.08 + 0.3 * q))
    football(c, x, y, r, rot=t * 900)


# ------------------------------------------------------------------ Moon / tides / sea life
def moon(c, x, y, r, a=1.0):
    glow(c, x, y, r * 1.8, '#fff8d8', 0.35 * a)
    circle(c, x, y, r, '#e9e6d8', lw=6, a=a)
    for dx, dy, rr in ((-0.3, -0.2, 0.18), (0.25, 0.1, 0.14), (-0.05, 0.35, 0.12), (0.3, -0.35, 0.09)):
        c.drawCircle(x + dx * r, y + dy * r, rr * r, paint('#cfcabb', a))


def tide_beach(c, level, t, night=True):
    if night: rgrad(c, W / 2, 300, 1400, '#1d2a6b', '#050818'); stars(c, 120, seed=2, rect=(0, 0, W, 900), t=t)
    else: sky(c)
    dunes(c, 1250, '#d9c08a')
    water_fill(c, lerp(1500, 1080, level), t, '#1d5f9a', 0.9)


def coral(c, x, y, s=1.0, t=0, spawn=0.0):
    with at(c, x, y, s=s):
        for i, (dx, h, cc) in enumerate(((-120, 220, '#ff8fab'), (-30, 300, '#ffb347'), (70, 250, '#ff6b9a'), (150, 180, '#c77dff'))):
            line(c, [(dx, 0), (dx + 20, -h * 0.5), (dx - 10, -h)], 26, cc)
            line(c, [(dx + 20, -h * 0.5), (dx + 70, -h * 0.7)], 20, cc)
            circle(c, dx - 10, -h, 22, cc, lw=4, cel=False)
        if spawn > 0:
            r = random.Random(4)
            for i in range(40):
                q = (t * 0.3 + r.random()) % 1
                c.drawCircle(r.uniform(-200, 220), -100 - q * 700, 8, paint('#ffd1dc', spawn * (1 - q)))


def turtle(c, x, y, s=1.0, t=0, rot=0):
    with at(c, x, y, rot=rot, s=s):
        for sx, sy in ((-40, -36), (40, -36), (-40, 36), (40, 36)):
            oval(c, sx + math.sin(t * 8 + sx) * 6, sy, 26, 14, '#5cb85c', lw=4, cel=False)
        circle(c, 70, 0, 26, '#6cc46c', lw=4, cel=False); c.drawCircle(80, -8, 5, paint(INK))
        oval(c, 0, 0, 60, 48, '#2f8a4f', lw=5)
        for i in range(3): c.drawCircle(-20 + i * 20, 0, 10, paint('#3fa060'))


# ------------------------------------------------------------------ Mars athletics
def mars_ground(c, y, t=0):
    vgrad(c, '#d9875a', '#f2c29a', rect=(0, 0, W, y))
    circle(c, 860, 280, 46, '#fff3d6', ink=False, cel=False)
    pts = [(-100 + i * 140, y - 40 - 60 * abs(math.sin(i * 1.1))) for i in range(11)]
    p = path_poly(pts, closed=False, smooth=1.0); p.lineTo(W + 100, y + 10); p.lineTo(-100, y + 10); p.close()
    c.drawPath(p, paint('#b5532a'))
    pp = skia.Paint(AntiAlias=True); pp.setShader(skia.GradientShader.MakeLinear([(0, y), (0, H)], [col('#c8673a'), col('#8a3a1a')]))
    c.drawRect(skia.Rect(0, y, W, H), pp); line(c, [(0, y), (W, y)], 5)
    r = random.Random(3)
    for i in range(12):
        x = r.uniform(0, W); yy = r.uniform(y + 60, H); oval(c, x, yy, r.uniform(20, 60), r.uniform(10, 24), '#9a4422', lw=3, cel=False)


def sandpit(c, x0, y, length, px_per_m, marks=(5, 10, 15, 20, 25)):
    rrect(c, x0, y - 30, length, 60, 20, '#f2d29a', lw=5, cel=False)
    for m in marks:
        x = x0 + m * px_per_m
        if x < x0 + length: line(c, [(x, y - 40), (x, y + 40)], 4, '#ffffff', 0.8); text(c, f'{m}m', x, y + 70, 34, '#ffffff', lw=5)


def high_jump(c, x, y, bar_h_px, s=1.0):
    for sx in (-220, 220): limb(c, [(x + sx, y), (x + sx, y - bar_h_px - 40)], 16, '#d8dde8', lw=4)
    line(c, [(x - 220, y - bar_h_px), (x + 220, y - bar_h_px)], 12, '#ffd400')
    rrect(c, x - 200, y - 40, 400, 60, 20, '#4361ee', lw=5, cel=False)


# ------------------------------------------------------------------ eye
def big_eye(c, x, y, r, t=0, lid=0.0, red=0.0, dry=0.0, look=(0, 0)):
    """lid 0 open .. 1 shut; red/dry 0..1"""
    with at(c, x, y):
        eye = oval_path(0, 0, r, r * 0.62)
        c.drawPath(eye, paint('#ffffff'))
        c.save(); c.clipPath(eye, doAntiAlias=True)
        if red > 0:
            rr = random.Random(5)
            for i in range(14):
                a = rr.uniform(0, 6.28); x0 = math.cos(a) * r; y0 = math.sin(a) * r * 0.62
                line(c, [(x0, y0), (x0 * 0.55 + rr.uniform(-20, 20), y0 * 0.55 + rr.uniform(-20, 20)), (x0 * 0.35, y0 * 0.35)], 4 + 3 * red, '#e63946', red)
            c.drawPath(eye, paint('#ff9aa2', 0.25 * red))
        ix, iy = look[0] * r * 0.2, look[1] * r * 0.1
        c.drawCircle(ix, iy, r * 0.42, paint('#5a3418')); c.drawCircle(ix, iy, r * 0.42, paint(INK, stroke=5))
        c.drawCircle(ix, iy, r * 0.2, paint('#120a05'))
        c.drawCircle(ix - r * 0.12, iy - r * 0.14, r * 0.08, paint('#ffffff', 0.9 * (1 - dry * 0.7)))
        if dry > 0:
            rr = random.Random(9)
            for i in range(10):
                x0 = rr.uniform(-r * 0.6, r * 0.6); y0 = rr.uniform(-r * 0.3, r * 0.3)
                line(c, [(x0, y0), (x0 + rr.uniform(-40, 40), y0 + rr.uniform(-20, 20))], 3, '#c9b8a0', dry * 0.8)
        if lid > 0:
            c.drawRect(skia.Rect(-r, -r, r, -r * 0.62 + lid * r * 1.3), paint('#f0c09a'))
            line(c, [(-r, -r * 0.62 + lid * r * 1.3), (r, -r * 0.62 + lid * r * 1.3)], 7)
        c.restore()
        c.drawPath(eye, paint(INK, stroke=8))
        for i in range(7):
            a = math.pi * (1.1 + i * 0.13); lx = math.cos(a) * r; ly = math.sin(a) * r * 0.62 + lid * r * 1.3 * 0
            line(c, [(lx, ly), (lx * 1.18, ly * 1.35 - 10)], 6)


def germ(c, x, y, s=1.0, t=0):
    with at(c, x, y, rot=t * 60, s=s):
        for k in range(8):
            a = k * math.pi / 4; line(c, [(math.cos(a) * 40, math.sin(a) * 40), (math.cos(a) * 62, math.sin(a) * 62)], 8, '#2f9e44')
        circle(c, 0, 0, 44, '#69db7c', lw=5)
        c.drawCircle(-12, -8, 7, paint(INK)); c.drawCircle(12, -8, 7, paint(INK)); arc(c, 0, 10, 12, 8, 200, 140, 4)


# ------------------------------------------------------------------ batch 24-31
def stumps(c, x, y, s=1.0, hit=0.0):
    with at(c, x, y, s=s):
        for i, dx in enumerate((-36, 0, 36)):
            with at(c, dx, 0, rot=(i - 1) * 40 * hit): rrect(c, -9, -240, 18, 240, 6, '#f2d9a6', lw=4, cel=False)
        for dx in (-18, 18): rrect(c, dx - 20 + hit * dx * 6, -252 - hit * 160, 40, 12, 5, '#c98b4a', lw=3, cel=False)


def cricket_ball(c, x, y, r=22, rot=0):
    circle(c, x, y, r, '#c1121f', lw=4)
    arc(c, x, y, r * 0.95, r * 0.4, rot, 180, 3, '#ffffff')


def cricket_pitch(c, horizon=700, t=0):
    sky(c)
    hills(c, horizon, '#5fb84a', '#86d36a', seed=4)
    c.drawRect(skia.Rect(0, horizon, W, H), paint('#6cc04a'))
    poly(c, [(W / 2 - 120, horizon), (W / 2 + 120, horizon), (W / 2 + 300, H), (W / 2 - 300, H)], '#e3cf94', lw=0)
    line(c, [(W / 2 - 250, H - 260), (W / 2 + 250, H - 260)], 6, '#ffffff')


def ant(c, x, y, s=1.0, t=0, rot=0):
    with at(c, x, y, rot=rot, s=s):
        for i, dx in enumerate((-60, 0, 60)):
            w = math.sin(t * 14 + i * 2) * 14
            line(c, [(dx, 0), (dx - 40 + w, 60), (dx - 60 + w, 90)], 9); line(c, [(dx, 0), (dx + 30 - w, -50), (dx + 50 - w, -60)], 0.1)
        circle(c, -110, -10, 60, '#3a2418', lw=6); circle(c, 0, -10, 42, '#4a2e1f', lw=6); circle(c, 95, -20, 50, '#4a2e1f', lw=6)
        c.drawCircle(115, -32, 9, paint('#ffffff')); c.drawCircle(118, -32, 5, paint(INK))
        line(c, [(110, -60), (150, -130), (185, -135)], 6); line(c, [(90, -62), (100, -140), (130, -160)], 6)


def hippo(c, x, y, s=1.0):
    with at(c, x, y, s=s):
        oval(c, 0, -90, 190, 100, '#9a8fb5', lw=7)
        for dx in (-120, -40, 60, 130): rrect(c, dx - 26, -40, 52, 70, 14, '#8a7fa5', lw=5, cel=False)
        oval(c, 200, -120, 90, 70, '#a99fc2', lw=6)
        for dx in (175, 225): c.drawCircle(dx, -170, 10, paint(INK))
        for dx in (230, 265): c.drawCircle(dx, -110, 7, paint('#5a4f75'))
        circle(c, 150, -185, 16, '#9a8fb5', lw=4, cel=False)


def custard_pool(c, level, t, firm=0.0):
    rrect(c, 40, level - 40, W - 80, H - level + 80, 40, '#c9a76a', lw=7)
    p = skia.Path(); p.moveTo(60, level)
    for i in range(41):
        x = 60 + i * (W - 120) / 40; p.lineTo(x, level + math.sin(i * 0.8 + t * (1 - firm) * 4) * 10 * (1 - firm))
    p.lineTo(W - 60, H); p.lineTo(60, H); p.close()
    c.drawPath(p, paint('#ffd768'))
    for i in range(8): oval(c, 140 + i * 120, level + 120 + (i % 3) * 140, 50, 14, '#ffe9a8', ink=False, cel=False, a=0.6)


def splat(c, x, y, s=1.0, color='#ffd768', k=1.0):
    r = random.Random(3)
    for i in range(12):
        a = r.uniform(0, 6.28); d = r.uniform(40, 140) * k
        circle(c, x + math.cos(a) * d * s, y + math.sin(a) * d * s * 0.6 - k * 40 * s, r.uniform(10, 26) * s, color, lw=3, cel=False)


def flea(c, x, y, s=1.0, t=0, rot=0):
    with at(c, x, y, rot=rot, s=s):
        line(c, [(-20, 20), (-70, 70), (-40, 110)], 10); line(c, [(10, 30), (-10, 90)], 7); line(c, [(40, 25), (50, 85)], 7)
        oval(c, 0, -10, 80, 55, '#7a3b1e', lw=6)
        circle(c, 80, -20, 28, '#8a4a2a', lw=5, cel=False); c.drawCircle(92, -28, 6, paint(INK))
        line(c, [(100, -10), (130, 20)], 5)


def chilli(c, x, y, s=1.0, rot=0, color='#e01e37', glow_=0.0, t=0):
    with at(c, x, y, rot=rot, s=s):
        if glow_ > 0: glow(c, 0, 0, 260, '#ff5a00', 0.6 * glow_)
        poly(c, [(-30, -160), (30, -170), (60, -60), (40, 80), (0, 170), (-30, 90), (-50, -60)], color, lw=7, smooth=0.9)
        poly(c, [(-34, -160), (34, -170), (20, -200), (-20, -200)], '#2f8a4f', lw=5)
        line(c, [(0, -200), (14, -250)], 12, '#2f8a4f')


def flames(c, x, y, s=1.0, t=0, a=1.0):
    with at(c, x, y, s=s):
        for i, (cc, k) in enumerate((('#ff3d00', 1.0), ('#ff9100', 0.72), ('#ffd600', 0.45))):
            w = 120 * k; h = 260 * k * (1 + 0.12 * math.sin(t * 12 + i))
            poly(c, [(-w, 0), (-w * 0.6, -h * 0.5), (-w * 0.2, -h * 0.7), (0, -h), (w * 0.3, -h * 0.6), (w * 0.7, -h * 0.45), (w, 0)], cc, ink=(i == 0), lw=6, smooth=0.8, a=a)


def milk(c, x, y, s=1.0):
    with at(c, x, y, s=s):
        poly(c, [(-70, 0), (70, 0), (70, -200), (40, -260), (-40, -260), (-70, -200)], '#ffffff', lw=6)
        rrect(c, -70, -150, 140, 70, 6, '#4fa3ff', lw=0, cel=False); text(c, 'MILK', 0, -115, 40, '#ffffff', lw=5)


def lungs(c, x, y, s=1.0, k=1.0, co2=0.0):
    with at(c, x, y, s=s):
        line(c, [(0, -260), (0, -120)], 26, '#f3c9a6'); line(c, [(0, -120), (-60, -60)], 18, '#f3c9a6'); line(c, [(0, -120), (60, -60)], 18, '#f3c9a6')
        f = lerp_col('#ff8fa3', '#8a6bb0', co2)
        for sx in (-1, 1):
            oval(c, sx * 120, 0, 100 * (0.8 + 0.2 * k), 180 * (0.8 + 0.2 * k), f, lw=7)
        if co2 > 0:
            r = random.Random(2)
            for i in range(int(20 * co2)): text(c, 'CO2', r.uniform(-200, 200), r.uniform(-120, 160), 26, '#ffffff', lw=4)


def bubbles(c, x, y, t, n=8, a=0.8):
    for i in range(n):
        q = (t * 0.5 + i / n) % 1
        c.drawCircle(x + math.sin(i * 2 + t * 2) * 30, y - q * 600, 10 + 10 * (i % 3), paint('#ffffff', a * (1 - q), stroke=4))


def sneeze_cloud(c, x, y, k, t=0, reach=1.0):
    r = random.Random(7)
    for i in range(60):
        d = r.random() ** 0.7 * 900 * k * reach; a = r.uniform(-0.35, 0.35)
        cx_, cy_, rr_ = x + math.cos(a) * d, y + math.sin(a) * d * 0.7 + d * 0.08, r.uniform(8, 22) * (1 - 0.3 * k)
        c.drawCircle(cx_, cy_, rr_, paint('#7cc6ff', 0.9 * (1 - 0.4 * k))); c.drawCircle(cx_, cy_, rr_, paint('#2b6ea8', 0.6, stroke=3))


def tape_measure(c, x0, y, x1, label, k=1.0):
    x = lerp(x0, x1, k)
    line(c, [(x0, y), (x, y)], 10, '#ffd400'); line(c, [(x0, y - 30), (x0, y + 30)], 6); line(c, [(x, y - 30), (x, y + 30)], 6)
    if k > 0.6: label_pill(c, label, (x0 + x) / 2, y - 70, 54, '#ffd400')


# ------------------------------------------------------------------ The How To Guide
def mark(c, x, y, ok=True, s=1.0, a=1.0):
    with at(c, x, y, s=s):
        circle(c, 0, 0, 70, '#06d6a0' if ok else '#ff5964', lw=7, cel=False, a=a)
        if ok: line(c, [(-32, 2), (-8, 28), (36, -26)], 16, '#ffffff', a)
        else: line(c, [(-28, -28), (28, 28)], 16, '#ffffff', a); line(c, [(28, -28), (-28, 28)], 16, '#ffffff', a)


def dashed(c, pts, w=6, color='#ffffff', a=0.9, dash=26):
    p = path_poly(pts, closed=False, smooth=0.6)
    pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=col(color, a), StrokeCap=skia.Paint.kRound_Cap)
    pt.setPathEffect(skia.DashPathEffect.Make([dash, dash * 0.8], 0)); c.drawPath(p, pt)


def bez(p0, p1, p2, k):
    return ((1 - k) ** 2 * p0[0] + 2 * (1 - k) * k * p1[0] + k * k * p2[0], (1 - k) ** 2 * p0[1] + 2 * (1 - k) * k * p1[1] + k * k * p2[1])


def ice_cream(c, x, y, s=1.0, bite=0.0, rot=0):
    with at(c, x, y, rot=rot, s=s):
        poly(c, [(-70, -20), (70, -20), (0, 200)], '#e0a85a', lw=6)
        for i in range(4): line(c, [(-60 + i * 30, -10), (-10 + i * 25, 120)], 3, '#b07a35')
        circle(c, 0, -80, 85, '#ffb3c7', lw=6)
        circle(c, -40, -150, 60, '#fff1d6', lw=6); circle(c, 40, -150, 60, '#8a5a3c', lw=6)
        if bite > 0: c.drawCircle(70, -170, 40 * bite, paint('#00000000')) 
        circle(c, 0, -215, 18, '#e63946', lw=4, cel=False)


def mug(c, x, y, s=1.0, t=0):
    with at(c, x, y, s=s):
        rrect(c, -80, -150, 160, 150, 20, '#ef476f', lw=7); arc(c, 95, -80, 40, 40, -90, 180, 14)
        for i in range(3):
            q = (t * 0.8 + i / 3) % 1
            line(c, [(-40 + i * 40, -170 - q * 120), (-30 + i * 40 + 12 * math.sin(t * 4 + i), -230 - q * 120)], 8, '#ffffff', 0.7 * (1 - q))


def mouth_diagram(c, x, y, s=1.0, cold=0.0, tongue_up=0.0):
    """side view of a head: palate goes blue with cold, red-warm when the tongue presses up"""
    with at(c, x, y, s=s):
        p = path_poly([(-260, -320), (120, -360), (260, -200), (260, 40), (160, 120), (180, 260), (-100, 300), (-260, 120)], smooth=0.7)
        blob(c, p, '#f3c9a6', True, 7)
        pal = lerp_col('#ff8fa3', '#4fb3ff', cold) if tongue_up < 0.5 else lerp_col('#4fb3ff', '#ff6a3d', min(1, (tongue_up - 0.5) * 2))
        arc(c, 80, 20, 170, 80, 180, 180, 22, pal)
        ty = lerp(120, 40, tongue_up)
        oval(c, 70, ty, 150, 45, '#ff7a9a', lw=5, cel=False)
        c.drawCircle(150, -190, 14, paint(INK))


def vessel(c, x, y, w, squeeze):
    h = lerp(110, 40, squeeze)
    rrect(c, x - w / 2, y - h / 2, w, h, h / 2, '#e63946', lw=6, cel=False)


def shoe(c, x, y, s=1.0, rot=0, lock=False):
    with at(c, x, y, rot=rot, s=s):
        poly(c, [(-170, 40), (-160, -40), (-60, -60), (40, -110), (160, -60), (190, 30), (170, 50)], '#2b2d42', lw=7, smooth=0.6)
        for i in range(4): line(c, [(-20 + i * 32, -70 - i * 4), (10 + i * 32, -50 - i * 4)], 6, '#ffffff')
        rrect(c, -180, 40, 380, 22, 10, '#ffffff', lw=5, cel=False)
        if lock: line(c, [(-150, -60), (-150, -220)], 34, '#f3c9a6'); text(c, 'LOCK', -150, -250, 44, '#ffd400', lw=6)


def footprints(c, x, y, s=1.0, step=0.0):
    with at(c, x, y, s=s):
        oval(c, -60, 0, 36, 80, '#ffffff', lw=5, cel=False)
        oval(c, lerp(60, 160, step), lerp(0, -180, step), 36, 80, '#ffd400', lw=5, cel=False)


def chain(c, x, y, labels, k, s=1.0):
    """power chain: labels light up in order along a whip curve"""
    pts = [(x - 360 + i * 240, y + 120 * math.sin(i * 1.2)) for i in range(len(labels))]
    line(c, pts[:max(1, int(k * len(pts)) + 1)], 14, '#ffd400', 0.9)
    for i, (px, py) in enumerate(pts):
        on = k * len(labels) > i
        label_pill(c, labels[i], px, py, 50, '#ffd400' if on else '#3a3f63', INK if on else '#9aa3c7')


# ------------------------------------------------------------------ New Year
def fireworks(c, t, seed=1, n=5, y0=250, y1=900):
    r = random.Random(seed)
    for i in range(n):
        per = r.uniform(1.4, 2.2); off = r.uniform(0, per); q = ((t + off) % per) / per
        x = r.uniform(140, W - 140); y = r.uniform(y0, y1); colr = r.choice(['#ffd400', '#ff5964', '#06d6a0', '#4fb3ff', '#c77dff', '#ffffff'])
        if q < 0.25:
            k = q / 0.25; c.drawCircle(x, lerp(H * 0.6, y, ease_out(k)), 6, paint(colr))
        else:
            k = (q - 0.25) / 0.75; R = 40 + 220 * ease_out(k)
            for j in range(16):
                a = j * math.pi / 8; c.drawCircle(x + math.cos(a) * R, y + math.sin(a) * R + 60 * k * k, 7 * (1 - k) + 2, paint(colr, 1 - k))
            glow(c, x, y, 160 * (1 - k), colr, 0.25 * (1 - k))


def book_stack(c, x, y, n, s=1.0):
    cols = ['#ef476f', '#06d6a0', '#4fb3ff', '#ffd166', '#c77dff', '#ff8a3c']
    for i in range(n):
        w = 300 + (i % 3) * 30
        rrect(c, x - w / 2 * s + (i % 2) * 14, y - (i + 1) * 46 * s, w * s, 44 * s, 6, cols[i % len(cols)], lw=5, cel=False)
        line(c, [(x - w / 2 * s + 30, y - (i + 1) * 46 * s + 22 * s), (x + w / 2 * s - 30, y - (i + 1) * 46 * s + 22 * s)], 4, '#ffffff', 0.6)


def route_map(c, k, t=0):
    vgrad(c, '#bfe6ff', '#e6f6ff')
    poly(c, [(60, 700), (420, 560), (700, 620), (1020, 520), (1040, 1400), (700, 1500), (300, 1420), (80, 1300)], '#a7dc8f', lw=6, smooth=0.6)
    poly(c, [(110, 980), (210, 900), (250, 1060), (160, 1120)], '#a7dc8f', lw=5, smooth=0.6)
    lx, ly, mx, my = 190, 1010, 900, 820
    dashed(c, [(lx, ly), (lerp(lx, mx, k), lerp(ly, my, k) - 120 * math.sin(k * math.pi))], 9, '#ef476f', 1.0)
    for (x, y, lab) in ((lx, ly, 'LONDON'), (mx, my, 'MOSCOW')):
        circle(c, x, y, 18, '#ef476f', lw=5, cel=False); label_pill(c, lab, x + (60 if lab == 'LONDON' else -40), y + 70, 44, '#ffffff', INK)


def toothbrush(c, x, y, s=1.0, rot=-30):
    with at(c, x, y, rot=rot, s=s):
        rrect(c, -200, -18, 330, 36, 18, '#4fb3ff', lw=5, cel=False)
        rrect(c, 110, -40, 100, 26, 8, '#ffffff', lw=4, cel=False)
        for i in range(6): line(c, [(118 + i * 16, -40), (118 + i * 16, -64)], 6, '#e9eef7')


def cake(c, x, y, s=1.0):
    with at(c, x, y, s=s):
        rrect(c, -150, -140, 300, 140, 20, '#f4a261', lw=6); rrect(c, -150, -170, 300, 50, 20, '#ffffff', lw=6)
        for i in range(5): circle(c, -110 + i * 55, -175, 14, '#e63946', lw=3, cel=False)


def tick_grid(c, x, y, done, cols=7, rows=4, miss=(), s=1.0):
    cw = 120 * s
    for i in range(cols * rows):
        bx = x + (i % cols - (cols - 1) / 2) * cw; by = y + (i // cols) * cw
        rrect(c, bx - cw * 0.42, by - cw * 0.42, cw * 0.84, cw * 0.84, 14, '#ffffff', lw=4, cel=False)
        if i < done:
            if i in miss: line(c, [(bx - 20, by - 20), (bx + 20, by + 20)], 8, '#ff5964'); line(c, [(bx + 20, by - 20), (bx - 20, by + 20)], 8, '#ff5964')
            else: line(c, [(bx - 26, by + 2), (bx - 6, by + 22), (bx + 28, by - 22)], 10, '#06d6a0')


# ------------------------------------------------------------------ Head To Head
BLUE, RED = '#2f6fe0', '#e63946'


def vs_split(c, t, left='#2f6fe0', right='#e63946', k=1.0):
    """diagonal split screen with a VS badge; k animates the badge in"""
    p = skia.Path(); p.moveTo(0, 0); p.lineTo(W / 2 + 90, 0); p.lineTo(W / 2 - 90, H); p.lineTo(0, H); p.close()
    vgrad(c, shade(right, 1.15), shade(right, 0.7)); c.save(); c.clipPath(p, doAntiAlias=True); vgrad(c, shade(left, 1.15), shade(left, 0.7)); c.restore()
    line(c, [(W / 2 + 90, 0), (W / 2 - 90, H)], 14, '#ffd400')


def vs_badge(c, x, y, s=1.0, t=0):
    with at(c, x, y, s=s * (1 + 0.05 * math.sin(t * 8))):
        glow(c, 0, 0, 170, '#ffd400', 0.5)
        poly(c, [(30, -150), (-55, 10), (5, 10), (-30, 150), (60, -25), (0, -25)], '#ffd400', lw=6)
        text(c, 'VS', 0, 45, 150, '#ffffff', lw=14)


def name_tag(c, s, x, y, colr, size=60):
    label_pill(c, s, x, y, size, colr, '#ffffff')


def stat_bar(c, y, label, lv, rv, k=1.0, lfmt=None, rfmt=None, lcol=BLUE, rcol=RED):
    """two bars growing out from the middle"""
    m = max(lv, rv) or 1; k = ease_out(clamp(k))
    text(c, label, W / 2, y - 60, 50, '#ffffff')
    lw_, rw_ = 300 * lv / m * k, 300 * rv / m * k
    rrect(c, W / 2 - 20 - lw_, y - 30, max(lw_, 6), 60, 24, lcol, lw=5, cel=False)
    rrect(c, W / 2 + 20, y - 30, max(rw_, 6), 60, 24, rcol, lw=5, cel=False)
    if k > 0.5:
        text(c, lfmt or f'{lv:g}', W / 2 - 40 - lw_ - 10, y + 18, 46, '#ffd400', align='right')
        text(c, rfmt or f'{rv:g}', W / 2 + 40 + rw_ + 10, y + 18, 46, '#ffd400', align='left')


def winner(c, x, y, s=1.0, t=0, label='WINNER'):
    with at(c, x, y, s=s * back(clamp(t / 0.35)) if t < 0.35 else s, rot=-8):
        poly(c, [(-90, 40), (-110, -60), (-50, -10), (0, -80), (50, -10), (110, -60), (90, 40)], '#ffd400', lw=7)
        label_pill(c, label, 0, 110, 56, '#ffd400')


def crocodile(c, x, y, s=1.0, t=0, mouth=0.3, flip=False):
    with at(c, x, y, s=s):
        if flip: c.scale(-1, 1)
        ground_shadow(c, 0, 10, 300, 24, a=0.2)
        p = path_poly([(-420, -30), (-250, -70), (-60, -90), (120, -80), (200, -60), (200, -20), (-60, 0), (-300, 0)], smooth=0.6)
        blob(c, p, '#4f7d3a', True, 6)
        for i in range(10): poly(c, [(-300 + i * 45, -70 + i * -1), (-280 + i * 45, -100), (-260 + i * 45, -72)], '#3c6a2c', lw=4)
        for lx in (-180, 60): limb(c, [(lx, -20), (lx - 20, 20)], 30, '#4f7d3a', lw=5)
        a = 8 + 30 * mouth
        with at(c, 200, -50, rot=-a):
            poly(c, [(0, -10), (260, -6), (280, 20), (0, 25)], '#5f8f48', lw=6)
            for i in range(7): poly(c, [(30 + i * 34, 24), (42 + i * 34, 44), (54 + i * 34, 24)], '#ffffff', lw=3)
        with at(c, 200, -40, rot=a * 0.4):
            poly(c, [(0, 0), (250, 6), (240, 34), (0, 40)], '#5f8f48', lw=6)
            for i in range(7): poly(c, [(30 + i * 32, 6), (42 + i * 32, -14), (54 + i * 32, 6)], '#ffffff', lw=3)
        circle(c, 230, -78, 16, '#f2e26a', lw=4, cel=False); c.drawCircle(234, -78, 6, paint(INK))


def jupiter(c, x, y, r, t=0):
    glow(c, x, y, r * 1.5, '#f3c48a', 0.3)
    c.save(); c.clipPath(circle_path(x, y, r), doAntiAlias=True)
    cols = ['#e8c9a0', '#c9925a', '#f2dcc0', '#b5784a', '#e9cfa8', '#c48a55', '#f0d9b8', '#a86d42']
    for i in range(8): c.drawRect(skia.Rect(x - r, y - r + i * r / 4, x + r, y - r + (i + 1) * r / 4 + 2), paint(cols[i]))
    oval(c, x + r * 0.3 + math.sin(t * 0.5) * r * 0.05, y + r * 0.35, r * 0.24, r * 0.13, '#c0452c', lw=4, cel=False)
    c.drawCircle(x - r * 0.35, y - r * 0.35, r * 0.95, paint('#ffffff', 0.08)); c.restore()
    c.drawCircle(x, y, r, paint(INK, stroke=6))


def ship(c, x, y, s=1.0, kind='titanic', t=0):
    with at(c, x, y, s=s):
        if kind == 'titanic':
            poly(c, [(-300, -60), (300, -60), (270, 30), (-280, 30)], '#1b1d24', lw=6)
            c.drawRect(skia.Rect(-290, 0, 280, 30), paint('#b3261e')); line(c, [(-288, -60), (298, -60)], 6, '#ffffff')
            rrect(c, -240, -110, 450, 50, 6, '#f2efe6', lw=5, cel=False)
            for i in range(4):
                fx = -170 + i * 110; poly(c, [(fx - 18, -110), (fx + 22, -110), (fx + 30, -200), (fx - 10, -200)], '#e9a23b', lw=5); c.drawRect(skia.Rect(fx - 10, -200, fx + 30, -180), paint(INK))
            for i in range(18): c.drawCircle(-260 + i * 30, -30, 5, paint('#ffe08a'))
        else:
            poly(c, [(-300, -60), (320, -60), (290, 30), (-280, 30)], '#ffffff', lw=6)
            c.drawRect(skia.Rect(-290, 0, 300, 30), paint('#16407a'))
            for k_ in range(6):
                rrect(c, -270 + k_ * 12, -60 - (k_ + 1) * 34, 520 - k_ * 30, 34, 4, '#f6f8fb' if k_ % 2 else '#e6ecf5', lw=4, cel=False)
                for i in range(14): c.drawRect(skia.Rect(-255 + k_ * 12 + i * 34, -52 - (k_ + 1) * 34, -240 + k_ * 12 + i * 34, -40 - (k_ + 1) * 34), paint('#4fb3ff'))
            poly(c, [(150, -270), (200, -270), (215, -320), (160, -320)], '#16407a', lw=5)
            for i in range(4): c.drawCircle(-200 + i * 120, -282, 14, paint(['#ff5964', '#ffd400', '#06d6a0', '#4fb3ff'][i]))


def f1_car(c, x, y, s=1.0, t=0, color='#e63946', flip=False):
    with at(c, x, y, s=s):
        if flip: c.scale(-1, 1)
        poly(c, [(-260, -30), (180, -40), (300, -20), (300, 0), (-260, 0)], color, lw=6)
        rrect(c, -290, -110, 60, 20, 4, color, lw=5, cel=False); line(c, [(-270, -90), (-250, -30)], 10)
        rrect(c, 250, -20, 90, 16, 4, color, lw=5, cel=False)
        oval(c, -40, -60, 60, 30, '#1b1d24', lw=5, cel=False); circle(c, -40, -78, 22, '#ffd400', lw=4, cel=False)
        for wx in (-190, 190):
            circle(c, wx, 0, 56, '#1b1d24', lw=6, cel=False); circle(c, wx, 0, 24, '#8d99ae', lw=4, cel=False)
            line(c, [(wx, 0), (wx + math.cos(t * 30) * 22, math.sin(t * 30) * 22)], 6, '#1b1d24')


def hypercar(c, x, y, s=1.0, t=0, color='#2f6fe0', flip=False):
    with at(c, x, y, s=s):
        if flip: c.scale(-1, 1)
        poly(c, [(-290, -10), (-260, -90), (-80, -150), (90, -140), (250, -70), (300, -30), (300, 0), (-290, 0)], color, lw=6, smooth=0.5)
        poly(c, [(-130, -125), (-60, -145), (80, -135), (140, -90), (-160, -95)], '#1b1d24', lw=4, smooth=0.3)
        for wx in (-180, 180):
            circle(c, wx, 0, 58, '#1b1d24', lw=6, cel=False); circle(c, wx, 0, 30, '#c9cfdc', lw=4, cel=False)
            line(c, [(wx, 0), (wx + math.cos(t * 30) * 28, math.sin(t * 30) * 28)], 6, '#1b1d24')


def nfl_player(c, x, y, s=1.0, t=0, seed=3, run=True):
    player(c, x, y, s, seed=seed, kit='#16407a', t=t, run=run)
    with at(c, x, y, s=s):
        circle(c, 0, -146, 34, '#d9a400', lw=5, cel=False)
        line(c, [(12, -138), (40, -138)], 5, '#8d99ae'); line(c, [(12, -126), (40, -126)], 5, '#8d99ae')
        for sx in (-1, 1): oval(c, sx * 34, -100, 26, 16, '#16407a', lw=4, cel=False)


def depth_section(c, k, t=0):
    """cross-section: Everest dropped into the Mariana Trench. k 0..1 = Everest sinking in"""
    vgrad(c, '#bfe6ff', '#9fd4ff', rect=(0, 0, W, 430))
    water = skia.Path(); water.moveTo(0, 430); water.lineTo(W, 430); water.lineTo(W, H); water.lineTo(0, H); water.close()
    pp = skia.Paint(AntiAlias=True); pp.setShader(skia.GradientShader.MakeLinear([(0, 430), (0, H)], [col('#1d7fc4'), col('#020a2a')])); c.drawPath(water, pp)
    trench = path_poly([(0, 520), (300, 560), (430, 1860), (650, 1860), (780, 560), (W, 520), (W, H), (0, H)], smooth=0.15)
    blob(c, trench, '#3a2f2a', True, 6)
    ey = lerp(430, 1860, k) if k > 0 else 430
    peak = ey - 1460 * (8849 / 10935)
    poly(c, [(540 - 260, ey), (540 - 40, peak + 120), (540, peak), (560, peak + 90), (540 + 250, ey)], '#8d99ae', lw=6)
    poly(c, [(540 - 40, peak + 120), (540, peak), (560, peak + 90), (545, peak + 130)], '#ffffff', lw=0)
    if k > 0.9:
        line(c, [(560, 440), (560, peak - 10)], 8, '#ffd400'); label_pill(c, '2 KM+ OF WATER', 560, (430 + peak) / 2, 50, '#ffd400')
