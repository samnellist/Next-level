"""New Year kit: long grass that bends and wears into a path, fireworks, barbell, wall calendar, bathroom, see-through brain with a habit path, DAYS board."""
import math, os, sys, copy
import numpy as np, bpy
from mathutils import Vector, Matrix
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'h11_sprint_start_3d')); sys.path.insert(2, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'h12_keepy_uppies_3d'))
import stage as S
from human import *
from sdf import *
from props import solve, tidy_shorts, ghost_mat, Board, Ghost
sys.path.insert(3, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'h13_throw_further_3d'))
from props13 import pronate
R = math.radians; V = Vector

# ------------------------------------------------ long grass
def blades(n, x0, x1, y0, y1, seed, hr=(.42, .74)):
    rg = np.random.default_rng(seed); x = rg.uniform(x0, x1, n); y = rg.uniform(y0, y1, n); a = rg.uniform(0, 6.28, n); h = rg.uniform(*hr, n); w = rg.uniform(.0035, .0065, n); dx, dy = np.cos(a) * w, np.sin(a) * w; lx, ly = rg.normal(0, .10, n), rg.normal(-.03, .10, n)
    def mk(mx, my, mz, tx, ty, tz): return np.stack([np.c_[x - dx, y - dy, 0 * x], np.c_[x + dx, y + dy, 0 * x], np.c_[mx - dx * .8, my - dy * .8, mz], np.c_[mx + dx * .8, my + dy * .8, mz], np.c_[tx, ty, tz]], 1).reshape(-1, 3)
    up = mk(x + lx * .3, y + ly * .3, h * .55, x + lx, y + ly, h); s = rg.normal(0, .16, n); z = rg.uniform(.02, .10, n); fl = mk(x + s * .5, y - h * .45, z + .04, x + s, y - h * .92, z)
    f = (np.array([[0, 1, 3], [0, 3, 2], [2, 3, 4]])[None] + 5 * np.arange(n)[:, None, None]).reshape(-1, 3); t = rg.uniform(.65, 1.25, n)[:, None]; base = np.where(rg.random(n)[:, None] < .16, (.42, .33, .10), (.115, .300, .040)) * t; c = np.stack([base * .5, base * .5, base * .9, base * .9, base * 1.5], 1).reshape(-1, 3)
    return up, fl, f, c
class Meadow:
    W = .36; Y0, Y1, D = -17., 7., .4
    def __init__(s):
        s.O = []; m = S.mat('long', None, rough=.65, spec=.2)
        s.O.append(S._ground('meadow', lambda N, lk, p: S._noisemix(N, lk, p, (.055, .165, .022), (.100, .225, .036), 3), bump=.8, bscale=12))
        for x0, x1, k, n in ((-7, -s.W, 1, 34000), (s.W, 7, 2, 34000)): u, _, f, c = blades(n, x0, x1, s.Y0, s.Y1, k); s.O.append(S.obj('field', u, f, m, None, c, smooth=False))
        for x0, x1, k in ((-1.15, -s.W, 4), (s.W, 1.15, 5)): u, _, f, c = blades(6500, x0, x1, s.Y0, s.Y1, k); s.O.append(S.obj('edge', u, f, m, None, c, smooth=False))
        rg = np.random.default_rng(9); ys = np.linspace(s.Y0 + .3, s.Y1, 160); e = lambda: .33 + .05 * np.convolve(rg.normal(0, 1, 160), np.ones(5) / 5, 'same'); a, b = e(), e(); vv = np.concatenate([np.c_[-a, ys, 0 * ys + .012], np.c_[b, ys, 0 * ys + .012]]); ff = [(i, i + 160, i + 161, i + 1) for i in range(159)]; s.O.append(S.obj('dirt', vv, ff, S.mat('dirt', (.25, .145, .070), rough=.95, bump=1., bscale=30), smooth=False))
        s.C = []
        for i in range(int((s.Y1 - s.Y0) / s.D)):
            y = s.Y0 + i * s.D; u, fl, f, c = blades(210, -s.W, s.W, 0, s.D, 100 + i); o = S.obj('strip', u, f, m, None, c, smooth=False); o.location.y = y; o.shape_key_add(name='b'); k = o.shape_key_add(name='flat'); k.data.foreach_set('co', fl.astype(np.float32).ravel()); s.C.append((o, k, y + s.D / 2)); s.O.append(o)
        for x, y, r in ((-46, -90, 30), (30, -110, 42), (75, -80, 26), (-85, -70, 28), (0, -125, 34)): s.O.append(S.ball('hill', 1, S.mat('hill', (.045, .13, .035), rough=.95, bump=.6, bscale=.6), (x, y, -4), (r, r * .8, r * .26), 40))
        for i in range(26):
            x = rg.uniform(9, 45) * (1 if i % 2 else -1); y = rg.uniform(-62, -18); h = rg.uniform(3.6, 6.5); s.O.append(S.tube('trunk', [(x, y, 0), (x + .05, y, h * .3), (x, y, h * .6)], [.18, .15, .10], S.mat('bark', (.12, .07, .04), rough=.9)))
            lf = S.mat('leaf', (.035, .15, .028), rough=.9, bump=1., bscale=3); s.O.append(S.ball('leaf', 1, lf, (x, y, h * .74), (h * .22, h * .22, h * .21), 20))
            for j in range(13): z_ = 1 - 2 * (j + .5) / 13; a_ = j * 2.4 + i; w_ = math.sqrt(1 - z_ * z_); q_ = h * rg.uniform(.10, .145); s.O.append(S.ball('leaf', 1, lf, (x + h * .19 * w_ * math.cos(a_), y + h * .19 * w_ * math.sin(a_), h * (.74 + .17 * z_)), (q_, q_, q_ * .9), 12))
    def frame(s, f, fn):
        """fn(y) -> (bend 0..1, height 0..1)"""
        for o, k, y in s.C: b, h = fn(y); k.value = b; k.keyframe_insert('value', frame=f); o.scale.z = h; o.keyframe_insert('scale', index=2, frame=f)

# ------------------------------------------------ gym props
def disc(x, w, r, m, k=56):
    a = np.linspace(0, 2 * np.pi, k, endpoint=False); b = r * .035; rings = [(-w, r - b), (-w + b, r), (w - b, r), (w, r - b)]; vv = np.concatenate([np.c_[np.full(k, x + dx), rr * np.cos(a), rr * np.sin(a)] for dx, rr in rings] + [[[x - w, 0, 0], [x + w, 0, 0]]]); F_ = [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(3) for j in range(k)] + [(4 * k, (j + 1) % k, j, j) for j in range(k)] + [(4 * k + 1, 3 * k + j, 3 * k + (j + 1) % k, 3 * k + (j + 1) % k) for j in range(k)]
    T_ = np.array(F_); tri = np.vstack([T_[:, [0, 1, 2]], T_[:3 * k][:, [0, 2, 3]]]); return S.obj('disc', vv, tri, m, smooth=False)
class Barbell:
    """axis along x"""
    def __init__(s, r=.36, n=3, half=.86, bar=.017, col=(.80, .03, .03)):
        s.e = S.link(bpy.data.objects.new('barbell', None)); st = S.mat('steel', (.62, .64, .67), rough=.25, metal=.9); rb = S.mat('plate' + str(col), col, rough=.45, coat=.2); bk = S.mat('plateb', (.03, .03, .035), rough=.6); s.r = r
        O = [S.tube('bar', [(-half + 2 * half * i / 9, 0, 0) for i in range(10)], bar, st)]
        for sg in (-1, 1):
            for j in range(n):
                x = sg * (half - .30 * half + j * .075 * half); rr = r * (1 - .10 * (j == n - 1)); w = .031 * half; m = rb if j % 2 == 0 else bk
                O += [disc(x, w, rr, m), disc(x, w * 1.15, rr * .82, bk if m is rb else rb), disc(x, w * 1.35, rr * .28, st)]
        for o in O: o.parent = s.e
    def at(s, p, f, rot=(0, 0, 0)): s.e.location = p; s.e.rotation_euler = [R(a) for a in rot]; s.e.keyframe_insert('location', frame=f); s.e.keyframe_insert('rotation_euler', frame=f)

_tube = S.tube
def _flat(name, path, rad, m, parent=None, k=14):
    """same pipe, but the ends are square instead of tapering to a point along the whole last section"""
    P = np.asarray(path, float); rr = np.array(np.broadcast_to(rad, len(P)), float); e = lambda a, b: a + (b - a) / (np.linalg.norm(b - a) + 1e-9) * 1e-3
    return _tube(name, np.vstack([P[:1], e(P[0], P[1])[None], P[1:-1], e(P[-1], P[-2])[None], P[-1:]]), np.concatenate([rr[:1], rr[:1], rr[1:-1], rr[-1:], rr[-1:]]), m, parent, k)
S.tube = _flat

class Firework:
    def __init__(s, at, t0, col, r=5.5, n=80, seed=1):
        rg = np.random.default_rng(seed); s.m = bpy.data.materials.new('fw'); s.m.use_nodes = True; b = s.m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Emission Color'].default_value = (*col, 1); s.e = S.link(bpy.data.objects.new('fire', None)); s.e.location = at; Vv, Ff = [], []; k = 0
        for i in range(n):
            z = 1 - 2 * (i + .5) / n; q = i * 2.39996; d = np.array([math.sqrt(1 - z * z) * math.cos(q), math.sqrt(1 - z * z) * math.sin(q), z]) + rg.normal(0, .05, 3); L_ = rg.uniform(.85, 1.05); p = np.cross(d, (0, 0, 1.)); p /= np.linalg.norm(p) + 1e-6; q2 = np.cross(d, p); a, c = d * .52 * L_, d * L_ + np.array([0, 0, -.06])
            for w in (p, q2): Vv += [a, c + w * .013, c + d * .03, c - w * .013]; Ff.append((k, k + 1, k + 2, k + 3)); k += 4
        o = S.obj('streaks', Vv, Ff, s.m, s.e, smooth=False); o.visible_shadow = False; s.L = bpy.data.lights.new('fl', 'POINT'); s.L.color = col; s.L.shadow_soft_size = 1; l = S.link(bpy.data.objects.new('fl', s.L), s.e); s.t0 = t0; s.at = V(at); s.r = r; s.b = b
    def frame(s, t, f):
        u = t - s.t0; on = u > 0; k = 1 - math.exp(-max(0, u) * 4.2); g = max(0, 1 - max(0, u - .35) / 1.15) ** 1.5 if on else 0; s.e.scale = (max(.001, s.r * k) if g > .05 else .001,) * 3; s.e.location = s.at + V((0, 0, -.9 * max(0, u - .3) ** 2)); s.b.inputs['Emission Strength'].default_value = 9 * g; s.L.energy = 5200 * g
        s.e.keyframe_insert('scale', frame=f); s.e.keyframe_insert('location', frame=f); s.b.inputs['Emission Strength'].keyframe_insert('default_value', frame=f); s.L.keyframe_insert('energy', frame=f)

def rooftop(c):
    c = V(c); O = [S.box('roof', (11, 12, .3), c + V((0, 2, -.15)), S.mat('conc', (.20, .20, .22), rough=.85, bump=.5, bscale=20)), S.box('parapet', (11, .25, .55), c + V((0, 7.9, .27)), S.mat('para', (.26, .26, .28), rough=.8)), S.box('gmat', (3.3, 2.2, .03), c + V((0, 0, .0)), S.mat('gmat', (.04, .05, .07), rough=.9), .01)]; rg = np.random.default_rng(3); VV, FF = [], []; k = 0
    for i in range(24):
        w = rg.uniform(3, 6); h = rg.uniform(9, 24); x = -46 + i * 4; y = 36 + rg.uniform(0, 12); O.append(S.box('tower', (w, w, h), c + V((x, y, h / 2 - 13)), S.mat('tower', (.018, .024, .045), rough=.7)))
        for a in range(int(w / .8)):
            for b in range(int(h / 1.2)):
                if rg.random() < .42: px, pz = x - w / 2 + .5 + a * .8, h - 13.8 - b * 1.2; VV += [c + V((px + dx, y - w / 2 - .03, pz + dz)) for dx, dz in ((-.2, -.3), (.2, -.3), (.2, .3), (-.2, .3))]; FF.append((k, k + 1, k + 2, k + 3)); k += 4
    O.append(S.obj('windows', VV, FF, S.mat('win', (1, .66, .25), emit=1.6), smooth=False)); return O

# ------------------------------------------------ calendar
TICK, CROSS = S.mat, S.mat
class Calendar:
    """January 2027: the 1st is a Friday. faces -Y"""
    def __init__(s, at, k=1.):
        s.e = S.link(bpy.data.objects.new('cal', None)); pap = S.mat('paper', (.86, .85, .81), rough=.9); red = S.mat('chead', (.62, .03, .03), rough=.7); ink = S.mat('ink', (.05, .055, .07), rough=.8); ln = S.mat('cline', (.55, .55, .55), rough=.9); g = S.mat('tick', (.02, .50, .10), rough=.6); r = S.mat('cross', (.80, .02, .02), rough=.6); w = S.mat('cwhite', (.95, .95, .93), emit=.1)
        O = [S.box('page', (1.96, .03, 1.86), (0, 0, 0), pap, .01), S.box('head', (1.96, .036, .36), (0, 0, .75), red, .01), S.text('JANUARY', .27, w, (0, -.022, .745), extrude=.003)]; s.cell = {}; s.M = {}
        for i in range(8): O.append(S.box('v', (.006, .004, 1.40), (-.91 + i * .26, -.016, -.16), ln))
        for j in range(7): O.append(S.box('h', (1.82, .004, .006), (0, -.016, .54 - j * .233), ln))
        for d in range(1, 32):
            q = d - 1 + 4; x = -.78 + (q % 7) * .26; z = .423 - (q // 7) * .233; s.cell[d] = (x, z); O.append(S.text(str(d), .075, ink, (x - .085, -.018, z + .068), extrude=.001))
            a = S.tube('tick', [(x - .055, -.026, z - .03), (x - .015, -.026, z - .072), (x - .012, -.026, z - .072), (x + .075, -.026, z + .035)], .0125, g, k=8); c = [S.tube('x', [(x - .055 + .11 * i / 5, -.026, z + b * (.055 - .11 * i / 5) - .02) for i in range(6)], .0125, r, k=8) for b in (-1, 1)]; s.M[d] = (a, c); O += [a, *c]
            for o in (a, *c): o['mark'] = 1
        for o in O: o.parent = s.e
        s.O = O; s.e.location = at; s.e.scale = (k,) * 3
    def show(s, d, kind, spans, dur):
        for n, os_ in (('t', [s.M[d][0]]), ('x', s.M[d][1])): [S.visible(o, spans if n == kind else [], dur) for o in os_]

class Days(Board):
    def __init__(s, at, yaw=0, k=1.):
        super().__init__(at, yaw, k, title='DAYS', limit=False)
        for G_ in (s.dig[0], s.dig[3]):
            for M in G_.values(): [setattr(o, 'hide_render', True) for o in M.values()]
        for o in s.dot.values(): o.hide_render = True
        for o in s.O:
            if o.name.startswith('leg'): o.hide_render = True
        for o in s.O:
            if o.type == 'FONT': o.scale = (1.35, 1.35, 1)
        s.dead = [o for G_ in (s.dig[0], s.dig[3]) for M in G_.values() for o in M.values()] + list(s.dot.values()) + [o for o in s.O if o.name.startswith('leg')]; s.dig = s.dig[1:3]; s.last = None
        for G_, dx in zip(s.dig, (-.02, .03)):
            for M in G_.values():
                for o in M.values(): o.location.x += dx
    def day(s, n, f, col='w'):
        from props import SEG
        if (n, col) == s.last: return
        s.last = (n, col)
        for ch, G_ in zip(f'{n:02d}', s.dig):
            for q, M in G_.items():
                for c, o in M.items():
                    if c != 'off': o.hide_render = not (c == col and q in SEG[ch]); o.keyframe_insert('hide_render', frame=f)

# ------------------------------------------------ bathroom: back wall at y +1.15, side wall at x -1.55
def tiles(w, h, s, m, place):
    V_, F_ = [], []; k = 0; g = .004
    for i in range(int(w / s)):
        for j in range(int(h / s)):
            x0, z0 = i * s + g, j * s + g; x1, z1 = (i + 1) * s - g, (j + 1) * s - g; b = .006
            V_ += [place(*p) for p in ((x0, z0, 0), (x1, z0, 0), (x1, z1, 0), (x0, z1, 0), (x0 + b, z0 + b, b), (x1 - b, z0 + b, b), (x1 - b, z1 - b, b), (x0 + b, z1 - b, b))]; F_ += [(k + 4, k + 5, k + 6, k + 7)] + [(k + a, k + (a + 1) % 4, k + 4 + (a + 1) % 4, k + 4 + a) for a in range(4)]; k += 8
    return S.obj('tiles', V_, F_, m, smooth=False)
def bathroom(c):
    c = V(c); gr = S.mat('grout', (.55, .60, .62), rough=.9); ti = S.mat('tile', (.30, .56, .62), rough=.18, coat=.4); fl = S.mat('ftile', (.62, .62, .60), rough=.35); wh = S.mat('ceramic', (.90, .90, .89), rough=.12, coat=.6); ch = S.mat('chrome', (.8, .8, .82), rough=.12, metal=1)
    O = [S.box('wallb', (5, .1, 5), c + V((.8, 1.20, 2.5)), gr), S.box('walls', (.1, 6, 5), c + V((-1.60, -1.8, 2.5)), gr), S.box('floorb', (6, 7, .1), c + V((1.2, -2.0, -.056)), gr)]
    O += [tiles(5, 5, .2, ti, lambda a, b, d: c + V((-1.6 + a, 1.15 - d, b))), tiles(6, 5, .2, ti, lambda a, b, d: c + V((-1.55 + d, 1.2 - a, b))), tiles(6, 7, .4, fl, lambda a, b, d: c + V((-1.6 + a, 1.2 - b, d - .006)))]
    sk = lambda p: cut(smin(box(p, (0, 0, .82), (.27, .21, .075), .06), cap(p, (0, .05, .0), (0, .05, .74), .10, .085), .05), ell(p, (0, -.02, .93), (.205, .15, .13)), .02); q = S.sculpt('sink', sk, ((-.3, .3), (-.25, .25), (-.02, .92)), .009, wh); q.location = c + V((-1.27, .62, 0)); q.rotation_euler = (0, 0, R(90)); O.append(q)
    O.append(S.tube('tap', S.spline([c + V((-1.46, .62, .89)), c + V((-1.46, .62, 1.02)), c + V((-1.40, .62, 1.06)), c + V((-1.30, .62, 1.02))], 24), .013, ch)); O += [S.box('mframe', (.03, .62, .82), c + V((-1.53, .62, 1.62)), S.mat('mfr', (.88, .88, .86), rough=.3), .01), S.box('mir', (.034, .54, .74), c + V((-1.53, .62, 1.62)), S.mat('mir', (.85, .90, .92), rough=.03, metal=1))]
    O.append(S.box('rug', (1.0, 2.35, .022), c + V((0, -.10, .011)), S.mat('rug', (.80, .30, .12), rough=1, bump=1, bscale=200), .01))
    lt = S.area(c + V((1.2, -2.2, 2.9)), c + V((-.1, 0, .6)), 1.6, 95, (1, .96, .90)); l2 = S.area(c + V((-.8, -2.6, 2.2)), c + V((0, 0, 1.2)), 1.2, 30, (.85, .93, 1)); return O + [lt, l2]

def brush(col=(.02, .30, .85)):
    """toothbrush along +X: bristle end at the origin, bristles point +Y"""
    e = S.link(bpy.data.objects.new('brush', None)); m = S.mat('bhand', col, rough=.3, coat=.4); w = S.mat('bris', (.93, .95, .97), rough=.7); O = [S.tube('bh', S.spline([(-.012, 0, 0), (.02, 0, 0), (.055, 0, 0), (.09, 0, .002), (.13, 0, .003), (.175, 0, .001)], 30), [.0055] * 9 + [.0040] * 5 + [.0062] * 16, m, k=12)]; O += [S.box('br', (.0045, .012, .0045), (x, .010, z), w, .001) for x in np.linspace(-.010, .018, 5) for z in (-.003, .003)]
    for o in O: o.parent = e
    return e

class Brain:
    """see-through head with a brain you can look into, and one pathway in it that gets thicker"""
    def __init__(s, c):
        s.g = Ghost(dict(pose=dict(armL=(0, 8), armR=(0, 8)), at=(c[0], c[1]), yaw=0)); s.O = list(s.g.O) + [b for L_ in s.g.P for b in L_]
        for o in s.O: bpy.data.objects.remove(o)
        s.g.O = s.g.P = []; h = s.g.h; bm = ghost_mat((.95, .42, .40)); bm.name = 'pinkghost'; N = bm.node_tree.nodes; mr = next(n for n in N if n.type == 'MAP_RANGE'); mr.inputs[3].default_value = .16; mr.inputs[4].default_value = .85; N['Principled BSDF'].inputs['Emission Strength'].default_value = .22
        for o in h.rig.children:
            if o.name.startswith('gbrain'): o.data.materials.clear(); o.data.materials.append(bm); o.visible_shadow = False
        W = lambda p: Matrix.LocRotScale(h.root.location, h.root.rotation_euler, h.root.scale) @ V(p)
        s.P = [W(p) for p in S.spline([(.030, -.050, 1.735), (.026, -.030, 1.752), (.022, -.008, 1.748), (.020, .012, 1.756), (.026, .030, 1.778), (.028, .046, 1.768), (.026, .062, 1.752)], 90)]; pm = S.mat('hpath', (1, .62, .04), rough=.35, emit=1.5); s.T = [S.tube('hp', s.P, r, pm, k=12) for r in (.0009, .0017, .0026, .0037, .0050)]; s.pl = [S.ball('pls', .0052, S.mat('hpulse', (1, .95, .7), emit=16), n=12) for _ in range(4)]; s.O = [*s.T, *s.pl]; rg = np.random.default_rng(2); fm = S.mat('faint', (.85, .52, .40), rough=.5, emit=.35)
        for i in range(16):
            a = V(s.P[rg.integers(4, 86)]); d = V(rg.normal(0, .020, 3)); s.O.append(S.tube('twig', S.spline([a, a + d * .4 + V(rg.normal(0, .004, 3)), a + d], 16), .0006, fm, k=6))
        s.ctr = V(s.P[45]); s.h = h
    def frame(s, f, k, t):
        i = min(4, int(k * 5)); 
        for j, o in enumerate(s.T): o.hide_render = j != i; o.keyframe_insert('hide_render', frame=f)
        for j, b in enumerate(s.pl): u = (t * (.55 + .5 * k) + j / 4) % 1; b.location = s.P[int(u * 89)]; sc = (.5 + .75 * k) if j < 1 + int(k * 3.5) else .001; b.scale = (sc,) * 3; b.keyframe_insert('location', frame=f); b.keyframe_insert('scale', frame=f)
