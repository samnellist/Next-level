"""Shared 3D kit for the WWHI videos."""
import sys; sys.path.insert(0, '/home/claude/vids'); sys.path.insert(0, '/home/claude/vids/r3d')
from kit import *
from models import *
import models as MD
import r3d

# ---------------- overlays ----------------
def banner(f, text, cy, col=GRN, size=46, cx=W / 2, a=1.0):
    fn = font(ANTON, size); tw = fn.getlength(text)
    lay = Image.new('RGBA', (int(tw) + 60, int(size * 1.6)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([0, 0, lay.width - 1, lay.height - 1], lay.height // 2, fill=(10, 14, 30, 200))
    d.text((30, size * 0.12), text, font=fn, fill=col)
    center(f, lay, cy, cx=cx, a=a)
def bignum(f, text, cy, col=WHITE, size=150, pop=1.0, a=1.0):
    center(f, big_num(text, size, col), cy, s=1 + 0.35 * (1 - ease_out(pop)), a=a)
def flash(im, q, dur=0.15, amt=0.7):
    if 0 <= q < dur: return Image.blend(im, Image.new('RGB', (W, H), WHITE), amt * (1 - q / dur))
    return im
def tag(f, cam, p, text, col=YEL, size=34):
    q = cam.project(p, W, H)
    if q and 0 < q[0] < W and 0 < q[1] < H: banner(f, text, q[1], col, size, cx=q[0])

# ---------------- skies ----------------
SKY_DAY = r3d.sky_bg((95, 150, 225), (200, 222, 245), sun=(250, 300, 500, (60, 50, 20)))
SKY_DUSK = r3d.sky_bg((40, 50, 110), (250, 150, 90), sun=(540, 900, 600, (90, 60, 10)))
SKY_NIGHT = r3d.sky_bg((4, 6, 20), (20, 26, 60))
SKY_STORM = r3d.sky_bg((70, 78, 92), (140, 148, 160))
SKY_DESERT = r3d.sky_bg((240, 140, 80), (255, 210, 140), sun=(540, 760, 420, (80, 60, 20)))
def starry(base, n=260, seed=3):
    a = base.copy(); r = np.random.default_rng(seed)
    for _ in range(n):
        x, y = r.integers(0, W), r.integers(0, H); v = r.integers(120, 255); s = r.integers(1, 3)
        a[y:y + s, x:x + s] = v
    return a
SKY_SPACE = starry(r3d.sky_bg((2, 3, 10), (6, 8, 22)), 420)
SKY_NIGHTSTARS = starry(SKY_NIGHT, 220, 5)

L_DAY = dict(d=(0.35, 0.8, -0.5), amb=0.6, fog=(0.8, 0.87, 0.96), fs=60, fe=320, fmax=0.55)
L_NIGHT = dict(d=(0.3, 0.7, -0.4), amb=0.28, sky=(0.5, 0.6, 1.0), sun=(0.35, 0.4, 0.6), fog=(0.05, 0.07, 0.15), fs=40, fe=260, fmax=0.7)
L_DUSK = dict(d=(-0.2, 0.35, -0.9), amb=0.55, sky=(0.8, 0.7, 0.9), sun=(1.0, 0.7, 0.45), fog=(0.9, 0.6, 0.45), fs=60, fe=300, fmax=0.6)
L_SPACE = dict(d=(-0.6, 0.4, -0.7), amb=0.25, sky=(0.6, 0.7, 1.0), sun=(1.1, 1.05, 1.0), fog=(0, 0, 0), fs=1e5, fe=2e5, fmax=0, shadows=0)
L_STORM = dict(d=(0.3, 0.8, -0.4), amb=0.7, sky=(0.75, 0.8, 0.9), sun=(0.5, 0.52, 0.55), fog=(0.55, 0.58, 0.63), fs=20, fe=140, fmax=0.75)
L_INDOOR = dict(d=(0.3, 0.9, -0.3), amb=0.7, sky=(1.0, 0.97, 0.92), sun=(0.6, 0.58, 0.55), fog=(0.2, 0.2, 0.24), fs=30, fe=90, fmax=0.4)
L_DESERT = dict(d=(-0.4, 0.45, -0.6), amb=0.6, sky=(1.0, 0.85, 0.7), sun=(1.1, 0.85, 0.6), fog=(1.0, 0.8, 0.6), fs=80, fe=400, fmax=0.5)

def shot(parts, cam, L=L_DAY, bg=SKY_DAY, focus=(0, 0, 0), ext=10, ss=1.25):
    lt = Light(**L); lt.sc = focus; lt.ext = ext
    return r3d.render(join(parts), cam, lt, bg=bg, ss=ss)

# ---------------- props ----------------
def ground(c=(80, 150, 70), size=600, y=0.0): return quad(size, size, c).tf(T(0, y - 0.01, 0)).flag(2)
_WIN = {}
def building(x, z, w, d, h, c=(120, 125, 140), win=(255, 215, 130), lit=0.0, seed=0, winc=(60, 70, 95), roof=None):
    """box building with window strips on +z and -x/+x faces. lit: fraction of windows glowing (night)."""
    r = random.Random(seed); parts = [box(w, h, d, c).tf(T(x, h / 2, z))]
    if roof: parts.append(box(w * 0.4, h * 0.12, d * 0.4, roof).tf(T(x, h + h * 0.06, z)))
    rows = max(1, int(h / 3.2)); cols = max(1, int(w / 2.4))
    wins_l, wins_d = [], []
    for i in range(rows):
        for j in range(cols):
            wx = x - w / 2 + (j + 0.5) * w / cols; wy = 1.6 + i * (h - 2) / rows
            on = r.random() < lit
            q = box(w / cols * 0.55, 1.4, 0.05, win if on else winc).tf(T(wx, wy, z - d / 2 - 0.03))
            (wins_l if on else wins_d).append(q)
            q2 = box(w / cols * 0.55, 1.4, 0.05, win if on else winc).tf(T(wx, wy, z + d / 2 + 0.03))
            (wins_l if on else wins_d).append(q2)
    m = join(parts + wins_d)
    if wins_l: m = m + join(wins_l).flag(1 | 2)
    return m
def city(seed=1, n=26, lit=0.0, spread=60, depth=(25, 70), cols=None, z_sign=1, avoid=None):
    r = random.Random(seed); parts = []
    pal = cols or [(120, 128, 145), (150, 150, 160), (100, 110, 130), (170, 160, 150), (90, 100, 120)]
    for i in range(n):
        x = r.uniform(-spread, spread); z = z_sign * r.uniform(*depth)
        w, d, h = r.uniform(6, 12), r.uniform(6, 12), r.uniform(10, 45)
        parts.append(building(x, z, w, d, h, r.choice(pal), lit=lit, seed=seed * 100 + i))
    return join(parts)
def road(length=300, width=10, x=0, z=0, rot=0.0):
    m = quad(length, width, (55, 58, 66)) + join([quad(4, 0.25, (240, 240, 240)).tf(T(-length / 2 + k * 10, 0.01, 0)) for k in range(int(length / 10))])
    return m.tf(T(x, 0.005, z) @ Ry(rot)).flag(2)
def car(x, z, c, rot=0.0, s=1.0):
    m = box(4.2, 1.0, 1.9, c).tf(T(0, 0.75, 0)) + box(2.4, 0.8, 1.7, tuple(int(v * 0.85) for v in c)).tf(T(-0.2, 1.6, 0))
    m = m + box(2.2, 0.6, 1.75, (150, 200, 240)).tf(T(-0.2, 1.6, 0))
    for wx in (-1.4, 1.4):
        for wz in (-0.95, 0.95): m = m + cyl(0.38, 0.3, (25, 25, 30), 10).tf(T(wx, 0.38, wz) @ Rx(math.pi / 2) @ T(0, -0.15, 0))
    return m.tf(T(x, 0, z) @ Ry(rot) @ S(s))
def lamp(x, z, h=6, bend=0.0):
    return cyl(0.12, h, (60, 64, 76), 8).tf(T(x, 0, z) @ Rz(bend)) + box(1.2, 0.3, 0.5, (60, 64, 76)).tf(T(x, 0, z) @ Rz(bend) @ T(0.5, h, 0)) + \
        box(0.8, 0.15, 0.4, (255, 240, 180)).flag(1).tf(T(x, 0, z) @ Rz(bend) @ T(0.6, h - 0.2, 0))
def bush(x, z, s=1.0, c=(60, 150, 70)): return sphere(1.0 * s, c, 8, 6).tf(T(x, 0.7 * s, z) @ S(1, 0.7, 1))
def house(x, z, rot=0.0, tilt=0.0, c=(170, 115, 70), roof=(130, 60, 45), s=1.0):
    m = box(6, 4, 5, c).tf(T(0, 2, 0))
    m = m + cyl(4.4, 2.5, roof, 4, 0.0, True).tf(T(0, 4, 0) @ Ry(math.pi / 4) @ S(1.0, 1, 0.8))
    m = m + box(1.2, 2.2, 0.1, (90, 55, 35)).tf(T(0, 1.1, 2.55)) + box(1.2, 1.0, 0.1, (150, 200, 230)).tf(T(-2, 2.4, 2.55)) + box(1.2, 1.0, 0.1, (150, 200, 230)).tf(T(2, 2.4, 2.55))
    for k in range(5): m = m + box(6.05, 0.08, 5.05, tuple(int(v * 0.85) for v in c)).tf(T(0, 0.6 + k * 0.7, 0))
    return m.tf(T(x, 0, z) @ Ry(rot) @ Rz(tilt) @ S(s))
def deer(x, z, face=0.0, ph=0.0, walk=True, s=1.0, c=(150, 100, 60)):
    """deer built on the cheetah rig proportions (local +x forward)"""
    parts = []; sw = math.sin(ph) if walk else 0
    by = 1.05
    parts.append(ellip(0.62, 0.3, 0.26, c).tf(T(0, by, 0)))
    parts.append(ellip(0.25, 0.12, 0.2, (235, 225, 210)).tf(T(-0.55, by + 0.02, 0)))  # white rump
    nk0 = np.array([0.45, by + 0.15, 0]); hd = np.array([0.75, by + 0.75, 0])
    parts.append(limb(nk0, hd, 0.14, c, 8, 0.09))
    parts.append(ellip(0.22, 0.12, 0.12, c, 10, 6).tf(T(hd[0] + 0.1, hd[1], 0) @ Rz(-0.4)))
    parts.append(sphere(0.04, (20, 20, 20), 6, 4).tf(T(hd[0] + 0.3, hd[1] - 0.08, 0)))
    for sz in (-1, 1):
        parts.append(ellip(0.1, 0.04, 0.05, c, 6, 4).tf(T(hd[0] - 0.05, hd[1] + 0.12, sz * 0.12) @ Rx(sz * 0.6)))
        a0 = np.array([hd[0], hd[1] + 0.12, sz * 0.06]); a1 = a0 + (0.05, 0.4, sz * 0.15)
        parts.append(limb(a0, a1, 0.025, (120, 95, 70), 5))
        parts.append(limb(a1 + (0, -0.15, 0), a1 + (0.2, 0.05, sz * 0.05), 0.02, (120, 95, 70), 5))
        parts.append(limb(a1 + (0, -0.05, 0), a1 + (-0.18, 0.12, sz * 0.03), 0.02, (120, 95, 70), 5))
        parts.append(sphere(0.03, (15, 15, 15), 6, 4).tf(T(hd[0] + 0.12, hd[1] + 0.03, sz * 0.09)))
    for (lx, sz, off) in ((0.4, 0.14, 0), (0.4, -0.14, math.pi), (-0.45, 0.14, math.pi), (-0.45, -0.14, 0)):
        a = math.sin(ph + off) * 0.45 * (1 if walk else 0)
        top = np.array([lx, by - 0.1, sz]); k = top + 0.48 * np.array([math.sin(a), -math.cos(a), 0])
        foot = k + 0.48 * np.array([math.sin(a * 0.5), -math.cos(a * 0.5), 0])
        parts.append(limb(top, k, 0.07, c, 6, 0.05)); parts.append(limb(k, foot, 0.04, c, 6, 0.035))
        parts.append(box(0.08, 0.06, 0.07, (40, 30, 25)).tf(T(*foot)))
    return join(parts).tf(T(x, 0, z) @ Ry(face) @ S(s))
def wolf(x, z, face=0.0, ph=0.0, s=1.0):
    m = cheetah3d(0, 0, math.pi / 2, ph, True)
    m.C[:] = m.C * 0 + hexc((120, 120, 128))
    return m.tf(T(x, 0, z) @ Ry(face) @ S(s))
def pyramid(x, z, b, h, c=(214, 170, 100)):
    m = cyl(b * 0.7071, h, c, 4, 0.0, True).tf(T(x, 0, z) @ Ry(math.pi / 4))
    for k in range(1, 8):
        m = m + cyl(b * 0.7071 * (1 - k / 8) + 0.05, 0.08, tuple(int(v * 0.88) for v in c), 4, None, False).tf(T(x, h * k / 8, z) @ Ry(math.pi / 4))
    return m
def bottle(x, y, z, rot=0.0, s=1.0):
    m = cyl(0.35, 1.4, (180, 225, 250), 12) + cyl(0.35, 0.4, (180, 225, 250), 12, 0.14).tf(T(0, 1.4, 0)) + cyl(0.15, 0.25, (40, 120, 220), 10).tf(T(0, 1.8, 0))
    m = m + cyl(0.36, 0.5, (230, 70, 70), 12, None, False).tf(T(0, 0.55, 0))
    return m.tf(T(x, y, z) @ Rz(rot) @ S(s))
def earth(cx, cy, cz, R, rot=0.0, tilt=0.4, night=False):
    """icosphere globe, land from a direction noise"""
    global _EARTH
    try: base = _EARTH
    except NameError: base = None
    if base is None:
        t = (1 + 5 ** 0.5) / 2
        v = [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]
        v = [np.array(p) / np.linalg.norm(p) for p in v]
        f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
        tris = [[v[a], v[b], v[c]] for a, b, c in f]
        for _ in range(4):
            nt = []
            for a, b, c in tris:
                ab = (a + b); ab /= np.linalg.norm(ab); bc = (b + c); bc /= np.linalg.norm(bc); ca = (c + a); ca /= np.linalg.norm(ca)
                nt += [[a, ab, ca], [ab, b, bc], [ca, bc, c], [ab, bc, ca]]
            tris = nt
        V = np.array(tris, np.float32); cen = V.mean(1); cen /= np.linalg.norm(cen, axis=1)[:, None]
        n = (np.sin(cen[:, 0] * 3.1 + 1) + np.sin(cen[:, 1] * 2.3 + cen[:, 2] * 2.9) + np.sin(cen[:, 2] * 4.2 - cen[:, 0] * 1.7) * 0.7 + np.sin(cen[:, 0] * 7 + cen[:, 1] * 5) * 0.3)
        land = n > 0.55; ice = np.abs(cen[:, 1]) > 0.86
        C = np.where(land[:, None], np.array([70, 150, 70]) / 255, np.array([30, 90, 190]) / 255)
        C = np.where((land & (n > 1.3))[:, None], np.array([150, 130, 80]) / 255, C)
        C = np.where(ice[:, None], np.array([240, 245, 250]) / 255, C)
        _EARTH = (V, C.astype(np.float32), land)
        base = _EARTH
    V, C, land = base
    Cc = C.copy()
    if night: Cc = np.where(land[:, None], np.array([255, 200, 110]) / 255 * (np.random.default_rng(1).random((len(C), 1)) < 0.25) * 0.9 + 0.05, C * 0.25).astype(np.float32)
    m = Mesh(V, Cc, np.full(len(V), 1 if night else 0, np.int32))
    return m.tf(T(cx, cy, cz) @ Rz(tilt) @ Ry(rot) @ S(R))
def clouds(seed=2, n=14, y=(18, 28), spread=120):
    r = random.Random(seed); parts = []
    for i in range(n):
        x, z, yy = r.uniform(-spread, spread), r.uniform(-spread, spread), r.uniform(*y)
        for k in range(3): parts.append(sphere(r.uniform(3, 5), (250, 250, 252), 8, 6).tf(T(x + k * 3.5, yy + r.uniform(-0.5, 1), z) @ S(1, 0.55, 1)))
    return join(parts).flag(2)
def jet(x, y, z, rot=0.0, s=1.0):
    m = ellip(6, 0.9, 0.9, (235, 238, 245), 12, 8) + ellip(1.2, 0.5, 6.5, (200, 205, 215), 8, 4).tf(T(0.5, -0.1, 0))
    m = m + ellip(0.9, 1.6, 0.15, (200, 205, 215), 8, 4).tf(T(-5.2, 1.0, 0)) + ellip(0.8, 0.12, 2.2, (200, 205, 215), 8, 4).tf(T(-5.2, 0.2, 0))
    for sz in (-2.5, 2.5): m = m + cyl(0.45, 1.6, (150, 155, 165), 10).tf(T(0.8, -0.6, sz) @ Rz(math.pi / 2) @ T(0, -0.8, 0))
    return m.tf(T(x, y, z) @ Ry(rot) @ S(s))
def water(xc, zc, size, y, t, amp=0.6, c=(40, 110, 190), n=40, wave_x=None):
    xs = np.linspace(-size / 2, size / 2, n); tris = []
    def h(px, pz):
        v = y + amp * math.sin(px * 0.15 + t * 2) * math.cos(pz * 0.12 + t * 1.3)
        if wave_x is not None: v += 6 * math.exp(-((px - wave_x) / 8) ** 2)
        return v
    for i in range(n - 1):
        for j in range(n - 1):
            a = (xs[i], h(xs[i], xs[j]), xs[j]); b = (xs[i + 1], h(xs[i + 1], xs[j]), xs[j]); c_ = (xs[i + 1], h(xs[i + 1], xs[j + 1]), xs[j + 1]); d = (xs[i], h(xs[i], xs[j + 1]), xs[j + 1])
            tris += [[a, b, c_], [a, c_, d]]
    V = np.array(tris, np.float32); V[..., 0] += xc; V[..., 2] += zc
    return Mesh(V, np.tile(hexc(c), (len(V), 1)), np.full(len(V), 2, np.int32))
def crowd_people(xs, zs, seed=1, jump=0.0, scale=1.0, face=0.0):
    r = random.Random(seed); parts = []
    cols = [(220, 60, 60), (60, 120, 220), (240, 200, 60), (240, 240, 240), (60, 180, 90), (230, 120, 40), (150, 80, 200)]
    for x in xs:
        for z in zs:
            jx, jz = x + r.uniform(-0.4, 0.4), z + r.uniform(-0.4, 0.4); y = jump * r.uniform(0.7, 1.0)
            c = r.choice(cols); sk = r.choice([(236, 190, 150), (200, 150, 110), (140, 95, 65), (250, 210, 180)])
            parts.append(box(0.5, 0.75, 0.32, c).tf(T(jx, y + 1.15 * scale, jz)))
            parts.append(box(0.4, 0.8, 0.28, (40, 45, 70)).tf(T(jx, y + 0.4 * scale, jz)))
            parts.append(box(0.32, 0.34, 0.32, sk).tf(T(jx, y + 1.72 * scale, jz)))
    return join(parts).tf(Ry(face))

HOOKS = {
    'earth': ('GUESS HOW FAST YOU ARE MOVING', 'COULD *YOU* SURVIVE IT? *YES* OR *NO?*'),
    'jump': ('WOULD EARTH MOVE? GUESS FIRST', 'WOULD *YOU* JOIN THE JUMP? *YES* OR *NO?*'),
    'humans': ('GUESS WHAT LASTS THE LONGEST', 'WHAT ELSE WOULD *STILL BE HERE?*'),
    'money': ('WHAT WOULD YOU TRADE FIRST?', 'WHAT WOULD BE THE *NEW MONEY?*'),
    'workout': ('DAY 30: STRONGER OR WEAKER?', 'HOW MANY *REST DAYS* DO YOU TAKE?'),
    'bolt': ('WHO WINS? BOLT OR CHEETAH', 'HOW BIG A *HEAD START* WOULD YOU GIVE BOLT?'),
}
def make_short(key, starts, scenes, name):
    S, PT, C = build(key, starts, scenes, [None] * len(scenes), name)
    S.bgs = [lambda lt: np.zeros((8, 8, 3), np.float32)] * len(scenes)
    groups, P = load_align(key)
    S.vend = groups[-1][1]; S.dur = S.vend + 2.6
    S.hook_q, S.end_q = HOOKS[key]
    a, b, txt = S.caps.beats[-1]; S.caps.beats[-1] = (a, S.vend + 0.15, txt)
    return S, PT, C
def clock2d(f, cx, cy, R, ang, col=(150, 210, 255)):
    d = ImageDraw.Draw(f, 'RGBA')
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(14, 20, 40, 220), outline=col + (255,), width=10)
    for i in range(12):
        a = i / 12 * 2 * math.pi; d.line([cx + math.sin(a) * (R - 34), cy - math.cos(a) * (R - 34), cx + math.sin(a) * (R - 12), cy - math.cos(a) * (R - 12)], fill=WHITE, width=5)
    d.line([cx, cy, cx + math.sin(ang) * (R - 50), cy - math.cos(ang) * (R - 50)], fill=YEL, width=10)

def crowd_mesh(xs, zs, seed=1, cols=None):
    """returns (Mesh, pid per triangle, n people) for fast per-person offsets"""
    r = random.Random(seed); parts = []; pids = []
    cols = cols or [(220, 60, 60), (60, 120, 220), (240, 200, 60), (240, 240, 240), (60, 180, 90), (230, 120, 40), (150, 80, 200)]
    k = 0; pos = []
    for x in xs:
        for z in zs:
            jx, jz = x + r.uniform(-0.45, 0.45), z + r.uniform(-0.45, 0.45)
            c = r.choice(cols); sk = r.choice([(236, 190, 150), (200, 150, 110), (140, 95, 65), (250, 210, 180)])
            m = box(0.5, 0.75, 0.32, c).tf(T(jx, 1.15, jz)) + box(0.4, 0.8, 0.28, (40, 45, 70)).tf(T(jx, 0.4, jz)) + box(0.32, 0.34, 0.32, sk).tf(T(jx, 1.72, jz))
            parts.append(m); pids += [k] * len(m.V); pos.append((jx, jz)); k += 1
    return join(parts), np.array(pids), np.array(pos)
def crowd_offset(cm, dy=None, dxz=None):
    m, pid, pos = cm
    V = m.V.copy()
    if dy is not None: V[:, :, 1] += dy[pid][:, None]
    if dxz is not None:
        V[:, :, 0] += dxz[pid, 0][:, None]; V[:, :, 2] += dxz[pid, 1][:, None]
    return Mesh(V, m.C, m.F)
