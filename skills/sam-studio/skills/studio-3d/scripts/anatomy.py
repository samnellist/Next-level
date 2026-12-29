"""Inside-the-body sets (all real scale, metres). Simplified teaching shapes: right place, right order, not a medical model.

    head_cutaway()          head sliced down the middle, seen from +X: brain, skull, nose, mouth, throat
    vessel(length)          blood vessel you look into; .squeeze(k, frame) narrows/widens it, .flow(t0, t1) moves the blood
    chest()                 see-through torso with lungs, heart, stomach; .breathe(k, frame), .beat(k, frame), .glow(part, v, frame)
    nerve(points)           glowing nerve with a pulse: .pulse(u, frame)"""
import math
import bpy, numpy as np
from sdf import *
import stage as S
from human import head_f, hair_f, body_f

SKIN, FAT, FLESH, BONE = (.74, .43, .30), (.86, .62, .30), (.60, .12, .10), (.86, .80, .64)


def emissive(name, col, spec=None):
    """material whose glow can be animated: set_glow(m, v, frame)"""
    m = S.mat(name, col, rough=.35, coat=.4, sss=.15); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = (*(spec or col), 1); b.inputs['Emission Strength'].default_value = 0; return m
def set_glow(m, v, frame=None):
    i = m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; i.default_value = v
    if frame is not None: i.keyframe_insert('default_value', frame=frame)


def head_cutaway(hair=(.12, .05, .02), skin=SKIN, tongue_up=False, res=.0013):
    full = lambda p: smin(head_f(p), cap(p, (0, .012, 1.42), (0, 0, 1.62), .060, .055), .022)
    skull = lambda p: np.where(p[2] > 1.675, np.abs(ell(p, (0, .014, 1.745), (.069, .087, .077))) - .0035, 1)
    brain = lambda p: smin(ell(p, (0, .012, 1.752), (.060, .077, .062)), chain(p, [(0, .020, 1.71), (0, .034, 1.66), (0, .040, 1.40)], [.014, .009, .0065], .01), .012)
    cereb = lambda p: ell(p, (0, .058, 1.700), (.03, .026, .020))
    nose = lambda p: smin(ell(p, (0, -.056, 1.680), (.012, .036, .011)), cap(p, (0, -.03, 1.676), (0, -.004, 1.664), .007), .008)
    tz = 1.645 if tongue_up else 1.632
    mouth = lambda p: smin(ell(p, (0, -.042, 1.641), (.03, .038, .0125)), chain(p, [(0, -.008, 1.655), (0, .006, 1.60), (0, .008, 1.38)], [.009, .010, .010]), .012)
    tongue = lambda p: smin(ell(p, (0, -.036, tz), (.024, .032, .013)), cap(p, (0, -.018, 1.622), (0, -.03, 1.607), .013), .012)
    f = lambda p: np.minimum(cut(cut(full(p), nose(p), .002), mouth(p), .002), np.maximum(tongue(p), full(p) + .004))
    def inner(p):
        n = len(p[0]); c = np.repeat([FLESH], n, 0).astype(float); o = -full(p); c *= (1 + .10 * np.sin(p[1] * 900 + p[2] * 300))[:, None]
        c[o < .0085] = FAT; c[o < .0035] = skin; c[skull(p) < 0] = BONE; sp = (np.abs(p[1] - .022) < .007) & (p[2] < 1.655) & (np.abs(((p[2] * 52) % 1) - .5) < .38); c[sp] = BONE
        c[np.abs(p[2] - 1.6575 - .35 * np.clip(p[1] + .05, 0, .02)) < np.where((p[1] > -.075) & (p[1] < -.025), .0022, -1)] = BONE
        b = np.minimum(brain(p), cereb(p)); g = np.sin(p[1] * 210 + 3.2 * np.sin(p[2] * 130)) * np.sin(p[2] * 190 + 3 * np.sin(p[1] * 110)); g = np.exp(-(g / .20) ** 2)
        k = b < 0; c[k] = (np.array((.80, .42, .38)) * (1 - .6 * g[:, None]) + np.array((.42, .08, .10)) * .6 * g[:, None])[k]; k = (cereb(p) < 0); c[k] = np.where((np.sin(p[2] * 900 + p[1] * 200) > .3)[:, None], (.72, .34, .30), (.55, .20, .18))[k]
        c[tongue(p) < 0] = (.72, .20, .19); c[(np.minimum(nose(p), mouth(p)) < .0022) & (tongue(p) > 0)] = (.80, .27, .24); return c
    f2, c2 = sliced(f, skin, inner, at=.0004, skin=.0035); m = S.mat('cutaway', None, rough=.38, coat=.35, sss=.08)
    h = S.sculpt('headcut', f2, ((-.11, .003), (-.14, .13), (1.43, 1.86)), res, m, c2)
    if hair: S.sculpt('haircut', lambda p: np.maximum(hair_f(p), p[0]), ((-.12, .003), (-.14, .15), (1.62, 1.87)), .0022, S.mat('haircutm', hair, rough=.75, bump=.3, bscale=260, spec=.2))
    return h


class nerve:
    def __init__(s, pts, r=.0016, col=(1, .72, .08), n=90):
        s.P = S.spline(pts, n); s.o = S.tube('nerve', s.P, r, S.mat('nerve', col, rough=.35, emit=.35)); s.b = S.ball('pulse', r * 2.1, S.mat('pulse', (1, .85, .35), emit=9))
    def pulse(s, u, frame):
        u = max(0, min(1, u)); s.b.location = s.P[int(u * (len(s.P) - 1))]; s.b.scale = (1, 1, 1) if 0 < u < 1 else (.001,) * 3; s.b.keyframe_insert('location', frame=frame); s.b.keyframe_insert('scale', frame=frame)


class vessel:
    """a vessel cut open along its length, x = along, camera looks from -Y. Big scale (1 unit = shown size), centred on the origin."""
    def __init__(s, length=7.0, r=1.0, cells=70, seed=2):
        n, k = 90, 40; x = np.linspace(-length / 2, length / 2, n); a = np.radians(np.linspace(-52, 232, k)); s.L = length; s.r = r; V = []; base = []   # open towards the camera (-Y)
        wall = .16; X, A = np.meshgrid(x, a, indexing='ij'); s.mid = np.exp(-(X / (length * .17)) ** 2)
        s.X, s.A, s.wall = X, A, wall; f = lambda o: np.array([(o + i * k + j, o + i * k + j + 1, o + (i + 1) * k + j + 1, o + (i + 1) * k + j) for i in range(n - 1) for j in range(k - 1)]); N = n * k
        rim = [q for i in range(n - 1) for q in ((i * k, (i + 1) * k, N + (i + 1) * k, N + i * k), (i * k + k - 1, N + i * k + k - 1, N + (i + 1) * k + k - 1, (i + 1) * k + k - 1))]
        s.N = N; F = np.concatenate([f(0), f(N)[:, ::-1], np.array(rim)]); s.m = emissive('vessel', (.62, .10, .09), (1, .10, .04)); s.o = S.obj('vessel', s._v(1), F, s.m); s.o.shape_key_add(name='Basis')
        for nm, v in (('tight', .42), ('wide', 1.38)): kb = s.o.shape_key_add(name=nm); kb.data.foreach_set('co', s._v(v).astype(np.float32).ravel())
        rg = np.random.default_rng(seed); m = S.mat('cell', (.60, .015, .015), rough=.35, coat=.3, sss=.2)
        def rbc(p): q = L(p[0], p[1]); t = .050 * np.sqrt(np.clip(1 - (q / .17) ** 2, 0, 1)) * (.60 + 1.7 * (q / .17) ** 2 * (1 - .45 * (q / .17) ** 2)); return np.maximum(np.abs(p[2]) - t, q - .17) * .8
        v, t, _ = mesh(rbc, ((-.2, .2), (-.2, .2), (-.09, .09)), .012); s.c = []; me = None; pos = []
        while len(pos) < cells:                                       # spaced out so cells never start inside each other
            q = np.array([rg.uniform(-length / 2, length / 2), *(rg.uniform(-.66, .66, 2))]); w = q - np.array(pos) if pos else np.zeros((0, 3))
            if L(q[1], q[2]) < .70 and (not pos or np.min(L(np.minimum(np.abs(w[:, 0]), length - np.abs(w[:, 0])), w[:, 1], w[:, 2])) > .355 * (70 / max(cells, 70)) ** .33): pos.append(q)
            elif rg.random() < .0004: break
        for q in pos:
            if me is None: o = S.obj('rbc', v, t, m); me = o.data
            else: o = S.link(bpy.data.objects.new('rbc', me))
            s.c.append((o, q, rg.uniform(0, 6.28, 3), rg.uniform(-.7, .7, 3)))
    def _v(s, q):
        rad = s.r * (1 + (q - 1) * s.mid); out = []
        for e in (0, s.wall): out.append(np.stack([s.X, (rad + e) * np.cos(s.A - math.pi / 2), (rad + e) * np.sin(s.A - math.pi / 2)], -1).reshape(-1, 3))
        return np.concatenate(out)
    def set(s, q, t, frame, speed=1.0):
        """q = width (0.42 squeezed .. 1 normal .. 1.38 swollen); t = seconds; the blood is squeezed with the wall"""
        K = s.o.data.shape_keys.key_blocks; K['tight'].value = max(0, min(1, (1 - q) / .58)); K['wide'].value = max(0, min(1, (q - 1) / .38))
        for n in ('tight', 'wide'): K[n].keyframe_insert('value', frame=frame)
        for o, p, r, w in s.c:
            raw = p[0] + speed * t + s.L / 2; x = raw % s.L - s.L / 2; m = 1 + (q - 1) * math.exp(-(x / (s.L * .17)) ** 2); o.location = (x, p[1] * m, p[2] * m); o.rotation_euler = [a + b * t for a, b in zip(r, w)]; k = min(1, .35 + .65 * m) * min(1, max(.001, (s.L / 2 - abs(x)) * 4)); o.scale = (k,) * 3
            for c in ('location', 'rotation_euler', 'scale'): o.keyframe_insert(c, frame=frame)


class chest:
    """glassy torso with solid organs. Viewer's left = the person's right, as in every anatomy picture."""
    def __init__(s, skin=(.35, .60, .80)):
        import human
        g = bpy.data.materials.new('ghost'); g.use_nodes = True; N = g.node_tree.nodes; lk = g.node_tree.links.new; b = N['Principled BSDF']; b.inputs['Base Color'].default_value = (*skin, 1); b.inputs['Roughness'].default_value = .3; b.inputs['Emission Color'].default_value = (*skin, 1)
        w = N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .30; r = N.new('ShaderNodeMapRange'); lk(w.outputs[1], r.inputs[0]); r.inputs[3].default_value = .05; r.inputs[4].default_value = .75; lk(r.outputs[0], b.inputs['Alpha']); b.inputs['Emission Strength'].default_value = .25
        fb = lambda p: smin(smin(body_f(p), human.arm_f(p), .03), smin(head_f(p), human.leg_f(p), .001), .03); s.body = S.sculpt('ghost', fb, ((-.42, .42), (-.17, .2), (.80, 1.86)), .0055, g); s.M = {}
        def org(n, f, b, col, res=.0028, glow=None): s.M[n] = emissive('org_' + n, col, glow); o = S.sculpt(n, f, b, res, s.M[n]); return o
        lung = lambda sg: (lambda p: cut(smin(ell(p, (.076 * sg, .004, 1.315), (.056, .066, .115)), ell(p, (.060 * sg, .006, 1.40), (.036, .044, .050)), .03), ell(p, (.018, -.028, 1.285), (.056 if sg > 0 else .03, .055, .065)), .012) + .0010 * np.sin(p[0] * 260) * np.sin(p[2] * 240) * np.sin(p[1] * 250))
        B = lambda x: ((x - .075, x + .075), (-.09, .09), (1.17, 1.47)); s.lungs = [org('lungL', lung(1), B(.075), (.80, .36, .34), glow=(1, .25, .2)), org('lungR', lung(-1), B(-.075), (.80, .36, .34), glow=(1, .25, .2))]
        heart = lambda p: smin(smin(cap(p, (.012, -.030, 1.305), (.044, -.050, 1.245), .036, .017), ell(p, (-.010, -.026, 1.312), (.026, .026, .030)), .015), np.minimum(chain(p, [(.004, -.022, 1.33), (.002, -.014, 1.372), (.020, .004, 1.385), (.030, .024, 1.36)], [.013, .012, .011, .010]), cap(p, (-.020, -.020, 1.32), (-.024, -.012, 1.39), .009)), .008)
        s.heart = org('heart', heart, ((-.06, .08), (-.09, .05), (1.21, 1.41)), (.55, .03, .03), .002, (1, .05, .02)); s.stomach = org('stomach', lambda p: smin(chain(p, [(.0, .0, 1.215), (.030, -.006, 1.18), (.062, -.018, 1.145), (.050, -.030, 1.095), (.005, -.034, 1.072), (-.030, -.026, 1.082)], [.010, .026, .034, .030, .020, .011], .02), cap(p, (0, .010, 1.45), (0, .0, 1.215), .008), .01), ((-.06, .11), (-.08, .04), (1.03, 1.47)), (.80, .45, .30), .0026, (1, .35, .05))
        s.trachea = org('trachea', lambda p: np.minimum(cap(p, (0, .004, 1.60), (0, .002, 1.41), .010) + .0010 * np.sin(p[2] * 700), smin(cap(p, (0, .002, 1.41), (.045, .004, 1.355), .008, .006), cap(p, (0, .002, 1.41), (-.045, .004, 1.355), .008, .006), .006)), ((-.06, .06), (-.02, .03), (1.34, 1.62)), (.88, .80, .70), .002)
        for o, c in ((s.heart, (.02, -.035, 1.29)), (s.lungs[0], (.075, .0, 1.31)), (s.lungs[1], (-.075, .0, 1.31))): s._origin(o, c)
    @staticmethod
    def _origin(o, c):
        v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3) - np.array(c, np.float32); o.data.vertices.foreach_set('co', v.ravel()); o.location = c
    def breathe(s, k, frame):
        """0 = out, 1 = full breath"""
        for o in s.lungs: o.scale = (.93 + .12 * k, .93 + .14 * k, .95 + .09 * k); o.keyframe_insert('scale', frame=frame)
    def beat(s, t, bpm, frame):
        """call every frame; two-part heartbeat at a real rate"""
        u = (t * bpm / 60) % 1; q = 1 - .10 * math.exp(-((u - .12) / .06) ** 2) + .045 * math.exp(-((u - .34) / .08) ** 2); s.heart.scale = (q,) * 3; s.heart.keyframe_insert('scale', frame=frame)
    def glow(s, part, v, frame=None):
        for n in s.M:
            if n.startswith(part): set_glow(s.M[n], v, frame)
