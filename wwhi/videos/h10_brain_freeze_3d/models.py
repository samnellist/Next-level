"""Sculpts the close-up Max (and his cutaway head) as signed-distance shapes, saved as .npz meshes.
Head centre = origin, face looks along -Y, Z up, about 1 unit = half a head.   python models.py [names]"""
import numpy as np, os, sys
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'build', 'h10_brain_freeze_3d', 'mesh')

def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def smax(a, b, k): return -smin(-a, -b, k)
def L(*v): return np.sqrt(sum(x * x for x in v))
def ell(p, c, r):
    q = [(p[i] - c[i]) for i in range(3)]
    k0 = L(*[q[i] / r[i] for i in range(3)]); k1 = L(*[q[i] / r[i] ** 2 for i in range(3)])
    return k0 * (k0 - 1) / np.maximum(k1, 1e-6)
def cap(p, a, b, ra, rb=None):
    rb = ra if rb is None else rb; a = np.array(a, float); b = np.array(b, float); d = b - a
    t = np.clip(sum((p[i] - a[i]) * d[i] for i in range(3)) / (d @ d), 0, 1)
    return L(*[p[i] - a[i] - t * d[i] for i in range(3)]) - (ra + (rb - ra) * t)
def chain(p, pts, rs, k=.03):
    d = None
    for i in range(len(pts) - 1):
        c = cap(p, pts[i], pts[i + 1], rs[i], rs[i + 1]); d = c if d is None else smin(d, c, k)
    return d
def rbox(p, c, h, r):
    q = [np.abs(p[i] - c[i]) - h[i] + r for i in range(3)]
    return L(*[np.maximum(x, 0) for x in q]) + np.minimum(np.maximum(q[0], np.maximum(q[1], q[2])), 0) - r
def torus(p, c, R, r, tilt=0):
    y, z = p[1] - c[1], p[2] - c[2]; ca, sa = np.cos(tilt), np.sin(tilt); y, z = y * ca + z * sa, -y * sa + z * ca
    return L(L(p[0] - c[0], y) - R, z) - r

EYE = (.36, -.70, .03); ER = .265
def outer(p):
    ax = np.abs(p[0]); q = (ax, p[1], p[2])
    d = ell(p, (0, 0, .1), (.96, .95, .93)); d = smin(d, ell(p, (0, -.14, -.42), (.72, .72, .5)), .3)
    d = smin(d, ell(q, (.44, -.60, -.33), (.30, .28, .26)), .2)
    d = smin(d, ell(p, (0, -.50, -.68), (.36, .33, .25)), .16)
    d = smin(d, ell(p, (0, -.99, -.21), (.135, .13, .115)), .09)
    e = ell(q, (.98, .06, -.1), (.11, .2, .26)); e = smax(e, -ell(q, (1.09, .02, -.09), (.08, .12, .17)), .05)
    d = smin(d, e, .06)
    return smin(d, cap(p, (0, .12, -.6), (0, .18, -2.0), .37), .14)

def mouthcut(p, kind):
    if kind == 'smile': return smax(ell(p, (0, -.86, -.44), (.37, .40, .27)), p[2] + .44 - .25 * p[0] ** 2, .04)
    if kind == 'open': return ell(p, (0, -.86, -.55), (.25, .42, .25))
    if kind == 'grit':  # wavy clenched mouth
        return rbox((p[0], p[1], p[2] + .035 * np.cos(p[0] * 7)), (0, -.86, -.53), (.29, .38, .095), .07)
    if kind == 'calm':  # small closed-lip smile line
        return cap((p[0], p[1], p[2] - .45 * p[0] ** 2), (-.2, -.86, -.53), (.2, -.86, -.53), .022) if False else L(np.maximum(np.abs(p[0]) - .22, 0), p[2] + .54 - .9 * p[0] ** 2, np.maximum(np.abs(p[1] + .86) - .3, 0)) - .022
SKIN = np.array([.93, .56, .40]); BLUSH = np.array([.92, .30, .24]); RED = np.array([.18, .012, .018])

def head(kind):
    def f(p): return smax(outer(p), -mouthcut(p, kind), .045)
    def col(p):
        c = np.repeat(SKIN[None], len(p[0]), 0)
        d = L(np.abs(p[0]) - .55, p[1] + .72, p[2] + .33); w = np.exp(-(d / .19) ** 2)[:, None] * .55
        c = c * (1 - w) + BLUSH * w
        w = np.exp(-(L(p[0], p[1] + 1.1, p[2] + .2) / .14) ** 2)[:, None] * .25; c = c * (1 - w) + BLUSH * w
        m = np.clip((.012 - mouthcut(p, kind)) / .014, 0, 1) * np.clip((-.015 - outer(p)) / .03, 0, 1)
        if kind == 'calm': m = np.clip((.015 - mouthcut(p, kind)) / .014, 0, 1)
        return c * (1 - m[:, None]) + RED * m[:, None]
    return f, col, ((-1.15, 1.15), (-1.2, 1.0), (-1.7, 1.1)), .016

def hairs(p):
    d = smax(ell(p, (0, .06, .17), (1.055, 1.02, .99)), -(p[2] + .28 + .25 * np.clip(p[1], -1, 1) * 0 + .0), .05)
    front = ell(p, (0, -1.15, -.32), (.99, .80, 1.02))           # face opening
    side = smax(np.abs(p[0]) * -1 + .80, smax(-(p[1] + .32), smax(p[1] - .34, p[2] - .20, .05), .05), .05)  # round the ears
    d = smax(d, -front, .06); d = smax(d, -side, .05)
    rng = np.random.default_rng(4); crown = np.array([.12, .12, 1.06])
    for i, a in enumerate(np.linspace(-1.30, 1.22, 9)):         # swept fringe locks from the crown
        end_el = .56 + .03 * np.cos(a * 5) - .20 * abs(a) ** 1.5 + (.05 if i % 2 else -.02)
        a2 = a + .42
        pts = []; rs = []
        for u in np.linspace(0, 1, 7):
            az = a * .75 + (a2 - a * .75) * u; el = 1.45 + (end_el - 1.45) * u
            R = 1.0 + .10 * np.sin(np.pi * min(1, u * 1.05)) + .03
            pts.append((np.sin(az) * np.cos(el) * R, -np.cos(az) * np.cos(el) * R, .14 + np.sin(el) * R * .95))
            rs.append(.05 + .150 * np.sin(np.pi * (.18 + .80 * u)) ** .8 if u < .99 else .025)
        d = smin(d, chain(p, pts, rs), .035)
    # combed grooves + cowlick
    az = np.arctan2(p[0], -p[1]); g = np.abs(np.sin(az * 9 + 1.6 * p[2])); d = d + .012 * np.exp(-(g / .22) ** 2) * np.clip(1.4 - np.abs(p[2] - .2), 0, 1)
    return smin(d, chain(p, [(.1, .1, 1.08), (.16, -.02, 1.3), (.30, -.10, 1.38)], [.12, .08, .02]), .05)
def hair():
    return hairs, lambda p: np.repeat(np.array([[.17, .070, .026]]), len(p[0]), 0), ((-1.35, 1.35), (-1.45, 1.3), (-.5, 1.6)), .017

def hoodie():
    def f(p):
        ax = np.abs(p[0]); q = (ax, p[1], p[2])
        d = cap((p[0] * .72, p[1], p[2]), (0, .2, -2.45), (0, .2, -5.6), .62, .64); d = smin(d, ell(q, (.62, .2, -2.02), (.42, .42, .40)), .25)
        d = smin(d, cap(p, (0, .17, -2.1), (0, .17, -1.62), .60, .50), .15); c = torus(p, (0, .16, -1.42), .47, .19, -.14)
        d = smin(d, c, .03); d = smin(d, ell(p, (0, .72, -1.55), (.55, .36, .42)), .06)
        d = d + .010 * np.sin(p[2] * 9 + 3 * p[0]) * np.clip(ax - .3, 0, 1)
        return smax(d, -cap(p, (0, .15, -.5), (0, .15, -1.50), .385), .05)
    def col(p):
        c = np.repeat(np.array([[.0, .44, .70]]), len(p[0]), 0); return c
    return f, col, ((-1.25, 1.25), (-.8, 1.3), (-4.9, -1.0)), .026

# ---- cutaway: the same head sliced down the middle (x<0 kept, seen from +X)
def cav_nose(p): return smin(smin(ell(p, (0, -.50, -.165), (.13, .34, .095)), cap(p, (0, -.93, -.33), (0, -.72, -.20), .05), .05), cap(p, (0, -.25, -.17), (0, .02, -.24), .06), .05)
def pal_z(y): return -.355 + .10 * np.exp(-((y + .50) / .24) ** 2) * 1.0       # roof-of-mouth height along y
def cav_mouth(p):
    top = p[2] - pal_z(p[1]); body = ell(p, (0, -.37, -.50), (.42, .42, .255))
    d = smax(body, top, .05);
    return smin(d, chain(p, [(0, .02, -.24), (0, .05, -.5), (0, .05, -1.0), (0, .05, -1.9)], [.06, .08, .09, .09]), .06)
def bone(p):
    sk = np.where(p[2] > -.38, np.abs(braincase(p) - .045) - .032, 1.0)
    pal = smax(np.abs(p[2] - pal_z(p[1]) - .080) - .024, np.abs(p[1] + .53) - .27, .02)
    jaw = ell(p, (0, -.66, -.735), (.2, .075, .11)); mx = ell(p, (0, -.755, -.33), (.2, .045, .07))
    seg = np.abs(((p[2] * 4.4) % 1) - .5) / 4.4 - .088
    sp = np.minimum(np.abs(p[1] - .205) - .045, np.abs(p[1] - .46) - .045); sp = np.maximum(np.maximum(sp, p[2] + .46), seg)
    return np.minimum(np.minimum(np.minimum(sk, pal), np.minimum(jaw, mx)), sp)
def braincase(p): return smin(smin(ell(p, (0, .08, .38), (.80, .76, .53)), ell(p, (0, .50, .0), (.5, .33, .28)), .1), chain(p, [(0, .26, .0), (0, .30, -.4), (0, .33, -1.8)], [.12, .075, .07]), .08)
def outerc(p):  # profile with closed lips
    d = smin(outer(p), ell(p, (0, -.865, -.445), (.30, .075, .055)), .035); d = smin(d, ell(p, (0, -.850, -.545), (.27, .075, .055)), .035)
    return smax(d, -cap(p, (-.3, -.945, -.497), (.3, -.945, -.497), .012), .012)
def cut():
    def f(p):
        d = outerc(p); d = smax(d, -cav_nose(p), .02); d = smax(d, -cav_mouth(p), .02); d = np.maximum(d, -braincase(p) * 1.0)
        return np.maximum(d, p[0])
    def col(p):
        o = -outerc(p); n = len(o); flat = p[0] > -.012
        c = np.repeat(np.array([[.80, .20, .17]]), n, 0)
        mix = lambda c, k, w: c * (1 - np.clip(w, 0, 1)[:, None]) + np.array(k) * np.clip(w, 0, 1)[:, None]
        s = .007
        c = mix(c, [.62, .085, .075], (.5 + .5 * np.sin(p[1] * 70 + p[2] * 25)) * .28)
        face = np.clip((-.76 - p[1]) / .04, 0, 1) * np.clip((-.02 - p[2]) / .05, 0, 1) * np.clip((p[2] + .66) / .05, 0, 1)   # nose and lips: plain skin
        c = mix(c, [.93, .66, .26], (.125 - o) / s * (1 - face)); c = mix(c, SKIN, np.maximum((.06 - o) / s, face * (o < .3) * 1.0))
        c = mix(c, [.90, .82, .64], (-bone(p)) / s * (o > .05))
        lin = np.minimum(np.minimum(cav_nose(p), cav_mouth(p)), 9)
        c = mix(c, [.88, .30, .28], (.022 - lin) / s * (o > .015))
        ins = (~flat) & (o > .02) & (lin < .05); c[ins] = [.72, .16, .15]
        bc = (~flat) & (braincase(p) < .03) & (o > .05); c[bc] = [.42, .10, .10]
        ext = (~flat) & (o < .012); c[ext] = SKIN
        return c
    return f, col, ((-1.15, .03), (-1.2, 1.0), (-1.66, 1.1)), (.012, .0055, .0055)
def cuthair():
    def f(p): return np.maximum(smax(hairs(p), -(outer(p) - .004), .004), p[0] - .015)
    return f, hair()[1], ((-1.35, .05), (-1.45, 1.3), (-.5, 1.6)), (.015, .010, .010)
def cuthood():
    h, c, b, r = hoodie()
    def f(p):
        body = np.minimum(h(p), np.maximum(cap(p, (0, .17, -2.6), (0, .17, -1.5), .62, .55), p[2] + 1.60))     # solid below the neck
        return np.maximum(np.maximum(body, -np.maximum(outer(p) - .004, -1.60 - p[2])), p[0])
    def col(p):
        cc = c(p); fl = (p[0] > -.015); cc[fl] = [.0, .30, .50]; return cc
    return f, col, ((-1.2, .05), b[1], b[2]), .02
def gyri(p):
    x, y, z = p; S = np.sin
    n = S(9 * x + 2.2 * S(5 * y + .4)) + S(9.5 * y + 2.2 * S(5.5 * z + 1)) + S(9 * z + 2.2 * S(5 * x + 2 + 3 * y))
    return np.exp(-(n / .42) ** 2)
def brain():
    def f(p):
        c = ell(p, (-.05, .08, .385), (.42, .705, .475)); c = smax(c, -(p[2] - .05 + .10 * np.clip(p[1] + .1, 0, 1)), .12)
        c = c + .052 * gyri(p)
        cb = ell(p, (-.03, .51, -.02), (.32, .28, .20)) + .016 * np.exp(-(np.sin(p[2] * 48 + 6 * p[1]) / .5) ** 2)
        st = chain(p, [(0, .16, .12), (0, .19, -.06), (0, .28, -.36), (0, .33, -1.75)], [.11, .125, .062, .05], .04)
        return np.maximum(smin(smin(c, cb, .02), st, .03), -1.62 - p[2])
    def col(p):
        g = gyri(p)[:, None]; b = np.array([.86, .42, .40]) * (1 - .62 * g) + np.array([.34, .05, .06]) * .62 * g
        cb = ell(p, (-.03, .51, -.02), (.32, .28, .20)); w = np.clip((.03 - cb) / .03, 0, 1)[:, None]; b = b * (1 - w) + np.array([.70, .30, .27]) * w
        w = np.clip((.03 - p[2]) / .06, 0, 1)[:, None] * (cb > .035)[:, None]; return b * (1 - w) + np.array([.90, .66, .46]) * w
    return f, col, ((-.6, .5), (-.75, .95), (-1.72, .98)), .0095
# ---- hand (grips a cone standing on the Z axis at the origin), ice cream, bitten ice cream
def hand():
    def f(p):
        d = ell(p, (.30, .16, -.05), (.17, .22, .25))
        for i, z in enumerate((.13, .0, -.13, -.25)):
            r = .072 - .006 * i; pts = [(np.cos(a) * (.27 - .02 * i), np.sin(a) * (.27 - .02 * i), z) for a in np.linspace(-.1, -2.5, 6)]
            d = smin(d, chain(p, [(.34, .12, z)] + pts, [r] * 6 + [r * .85]), .022)
        th = chain(p, [(.27, .24, .06), (.10, .30, .15), (-.10, .25, .19), (-.2, .15, .2)], [.085, .08, .07, .06]); d = smin(d, th, .04)
        return smin(d, cap(p, (.33, .2, -.15), (.50, .35, -.48), .13, .12), .08)
    return f, lambda p: np.repeat(SKIN[None], len(p[0]), 0), ((-.45, .75), (-.45, .6), (-.7, .42)), .011
def scoop(p):
    b = L(p[0], p[1], p[2] - .30) - .36
    b = b +   .012 * np.sin(11 * p[0] + 3 * np.sin(6 * p[2])) * np.sin(9 * p[1] + 1) + .010 * np.sin(23 * p[2] + 9 * p[0])
    a = np.arctan2(p[1], p[0]); sk = torus(p, (0, 0, .08), .30, .085) + .025 * np.sin(a * 7)
    dr = smin(cap(p, (.27, -.17, .07), (.24, -.16, -.13), .06), cap(p, (-.20, -.24, .07), (-.18, -.215, -.08), .055), .03)
    return smin(smin(b, sk, .05), dr, .05)
def icecol(p): return np.repeat(np.array([[.93, .33, .45]]), len(p[0]), 0)
def ice(): return scoop, icecol, ((-.5, .5), (-.5, .5), (-.25, .75)), .011
def bitten():
    def f(p):
        # bite faces the mouth (local +Y): three scallops
        b = np.minimum(np.minimum(ell(p, (0, .34, .60), (.17, .33, .27)), ell(p, (.21, .30, .55), (.15, .33, .25))), ell(p, (-.21, .30, .55), (.15, .33, .25)))
        return smax(scoop(p), -b, .02)
    return f, icecol, ((-.5, .5), (-.5, .5), (-.25, .75)), .011
def chunk():
    def f(p):
        return ell(p, (0, 0, 0), (.20, .21, .115)) + .014 * np.sin(19 * p[0] + 1) * np.sin(17 * p[1]) + .004 * np.sin(31 * p[2] + 11 * p[1])
    return f, icecol, ((-.27, .27), (-.27, .27), (-.18, .18)), .007
def rbc():
    def f(p):
        r = L(p[0], p[1]); t = .055 * np.sqrt(np.clip(1 - (r / .2) ** 2, 0, 1)) * (.62 + 1.7 * (r / .2) ** 2 * (1 - .45 * (r / .2) ** 2))
        return np.maximum(np.abs(p[2]) - np.maximum(t, 0), r - .2) * .8
    return f, lambda p: np.repeat(np.array([[.72, .015, .02]]), len(p[0]), 0), ((-.24, .24), (-.24, .24), (-.1, .1)), .009

M = dict(head_smile=lambda: head('smile'), head_open=lambda: head('open'), head_grit=lambda: head('grit'), head_calm=lambda: head('calm'), hair=hair, hoodie=hoodie,
         cut=cut, cuthair=cuthair, cuthood=cuthood, brain=brain, hand=hand, ice=ice, bitten=bitten, chunk=chunk, rbc=rbc)

def make(name):
    f, col, b, res = M[name](); res = np.array(res if hasattr(res, '__len__') else (res,) * 3); ax = [np.arange(lo, hi + q, q, dtype=np.float32) for (lo, hi), q in zip(b, res)]
    # evaluate in slabs to keep memory low
    V = []
    for i in range(0, len(ax[0]), 24): V.append(f(np.meshgrid(ax[0][i:i + 24], ax[1], ax[2], indexing='ij')).astype(np.float32))
    V = np.concatenate(V); V = np.pad(V, 1, constant_values=1.0) if name != 'x' else V
    v, t, _, _ = marching_cubes(V, 0.0); v = (v - 1) * res + np.array([a[0] for a in ax])
    c = np.clip(col([v[:, 0], v[:, 1], v[:, 2]]), 0, 1)
    os.makedirs(OUT, exist_ok=True); np.savez(os.path.join(OUT, name + '.npz'), v=v.astype(np.float32), f=t[:, ::-1].astype(np.int32), c=c.astype(np.float32))
    return name, len(v)

if __name__ == '__main__':
    names = sys.argv[1:] or list(M)
    with ProcessPoolExecutor(3) as ex:
        for r in ex.map(make, names): print(*r, flush=True)
