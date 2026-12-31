"""Arm wrestle kit: two hands really gripped together, both arms solved to reach it with the elbow on the table, table, gym, see-through arm, bone that splits in a spiral."""
import math, os, sys
import numpy as np, bpy
from mathutils import Vector, Matrix
HERE_ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(1, os.path.join(HERE_, '..', 'h14_resolution_3d')); sys.path.insert(2, os.path.join(HERE_, '..', 'h13_throw_further_3d'))
from props14 import *
TOP = 1.10                                       # table height
UA, WA = np.array([0, -.7071, .7071]), np.array([0, .7071, .7071])       # hand A: finger direction, thumb-side direction. Palm faces +X
WR_ = .088                                       # wrist is this far back from the middle of the grip

def grip_f(p):
    """right hand of the person standing at +Y, wrapped round the other person's hand"""
    P = lambda x, u, w: tuple(np.array([x, 0, 0]) + UA * u + WA * w)
    d = cap(p, P(-.020, -WR_, .0), P(-.022, -.060, .0), .0290, .0275)                             # wrist: a ball on the joint, so no stub shows when it bends
    for o in (-.027, -.009, .010, .027): d = smin(d, cap(p, P(-.022, -.050, o * .75), P(-.021, .038, o), .0165, .0140), .016)
    d = smin(d, ell(p, P(-.018, -.035, .026), (.017, .026, .026)), .016)                         # thumb pad
    for o, l, r in ((-.029, .88, .0085), (-.0095, .98, .0098), (.0100, 1.0, .0100), (.0290, .95, .0095)):
        a, b, c, e = P(-.021, .040, o), P(-.010, .040 + .044 * l, o * 1.04), P(.032, .040 + .040 * l, o * 1.02), P(.047, .036 + .006 * l, o * .98)
        f = smin(cap(p, a, b, r * 1.22, r * 1.10), cap(p, b, c, r * 1.10, r), .006); f = smin(f, cap(p, c, e, r, r * .86), .005); d = smin(d, f, .007)
    t = smin(cap(p, P(-.018, -.020, .036), P(-.014, .018, .058), .0145, .0120), cap(p, P(-.014, .018, .058), P(.004, .050, .062), .0118, .0092), .008)
    return smin(d, t, .012)

class Grip:
    """the two hands. at(f, centre, tilt, roll, slide): tilt > 0 tips the grip towards A (bends B's wrist back), roll > 0 pins B's hand (towards +X), slide moves A's hand up B's hand"""
    def __init__(s, skA, skB, res=.0026):
        s.e = S.link(bpy.data.objects.new('grip', None)); s.a = S.link(bpy.data.objects.new('gA', None), s.e); s.b = S.link(bpy.data.objects.new('gB', None), s.e); bd = ((-.075, .085), (-.125, .125), (-.125, .115))
        mk = lambda n, c: S.mat(n, c, rough=.5, sss=.12, bump=.25, bscale=160)
        s.oa = S.sculpt('handA', grip_f, bd, res, mk('skA', skA)); s.ob = S.sculpt('handB', lambda p: grip_f([-p[0], -p[1], p[2]]), bd, res, mk('skB', skB)); s.oa.parent = s.a; s.ob.parent = s.b
    def at(s, f, c, tilt=0, roll=0, slide=0):
        s.M = Matrix.Translation(V(c)) @ Matrix.Rotation(R(roll), 4, 'Y') @ Matrix.Rotation(R(-tilt), 4, 'X'); s.e.matrix_world = s.M; s.off = V((0, -.35, 1)).normalized() * slide; s.a.location = s.off
        if f is not None: s.e.keyframe_insert('location', frame=f); s.e.keyframe_insert('rotation_euler', frame=f); s.a.keyframe_insert('location', frame=f)
        wa = s.M @ (s.off + V((-.020, 0, 0)) - V(UA) * WR_); q = V(UA); wb = s.M @ (V((.020, 0, 0)) - V((q.x, -q.y, q.z)) * WR_); return wa, wb

def chop_hand(h):
    """remove the right hand past the wrist: the sculpted grip takes its place"""
    import bmesh
    me = h.parts['hands'].data; w, f = np.array(J['wri']), np.array(J['fin']); u = (f - w) / np.linalg.norm(f - w); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.x < 0 and ((-v.co.x - w[0]) * u[0] + (v.co.y - w[1]) * u[1] + (v.co.z - w[2]) * u[2]) > .004], context='VERTS'); bm.to_mesh(me); bm.free()

def smooth_skin(h):
    """a hard-bent elbow flips tiny sliver triangles (they rendered as dark specks): average them with their neighbours, elbows only, so the hand keeps its detail"""
    o = h.parts['hands']; g = o.vertex_groups.new(name='elbow_smooth'); e, w = np.array(J['elb']), np.array(J['wri']); L_ = np.linalg.norm(w - e); u = (w - e) / L_
    for v in o.data.vertices:
        c = np.array([abs(v.co.x), v.co.y, v.co.z]); a = float((c - e) @ u) / L_; k = min(1, max(0, (.92 - a) / .15))
        if k > 0: g.add([v.index], k, 'REPLACE')
    m = o.modifiers.new('sm', 'SMOOTH'); m.factor = .5; m.iterations = 10; m.vertex_group = 'elbow_smooth'

class Band:
    """towelling sweatband over the join between arm and sculpted hand"""
    def __init__(s, r, col, hl=.030):
        q = .009
        def f(p): d = np.sqrt(p[0] ** 2 + p[1] ** 2) - (r - q) - .0012 * np.cos(p[2] * 520); e = np.abs(p[2]) - (hl - q); return np.minimum(np.maximum(d, e), 0) + np.sqrt(np.maximum(d, 0) ** 2 + np.maximum(e, 0) ** 2) - q
        s.o = S.sculpt('band', f, ((-r - .01, r + .01), (-r - .01, r + .01), (-hl - .01, hl + .01)), .0022, S.mat('band%d' % int(r * 1e4), col, rough=.95, bump=.5, bscale=260))
    def at(s, f, elb, wri):
        u = (V(elb) - V(wri)).normalized(); s.o.rotation_mode = 'QUATERNION'; q = u.to_track_quat('Z', 'Y'); q.make_compatible(s.o.rotation_quaternion); s.o.rotation_quaternion = q; s.o.location = V(wri) + u * .020
        if f is not None: s.o.keyframe_insert('location', frame=f); s.o.keyframe_insert('rotation_quaternion', frame=f)

class Arm:
    """puts the right wrist exactly on the grip and the elbow on its pad: turns shoulder and elbow and lets the body step and lean a little. Keeps the last answer so the motion stays smooth"""
    def __init__(s, h, start=(35, 5, -10, 95)): s.h = h; s.x = np.r_[np.array(start, float), 0., 0., 0.]; s.x0 = s.x.copy()
    def solve(s, base, at, yaw, elb, wri, n=6):
        h = s.h; tg = np.r_[np.array(elb), np.array(wri)]; W = np.array([60, 25, 90, 200, 200, 200.]); I_ = np.eye(7); St = np.array([.5, .5, .5, .5, .5, .5, .5])
        def mk(x): return dict(base, armR=tuple(x[:3]), elbowR=x[3], lean=base.get('lean', 0) + x[6])
        def go(x): h.pose(mk(x), at=(at[0] + x[4] * .01, at[1] + x[5] * .01), yaw=yaw); return np.r_[np.array(h.world('elbowR', 0)), np.array(h.world('elbowR', 1))]
        def err(x): return np.r_[(go(x) - tg) * W, (x[:4] - s.x[:4]) * .01, x[4:6] * .05, x[6] * .08]
        x = s.x.copy()
        for _ in range(n):
            e = err(x); Jm = np.stack([(err(x + I_[i] * .5) - e) / .5 for i in range(7)], 1); x = x + np.clip(np.linalg.solve(Jm.T @ Jm + .01 * I_, -Jm.T @ e), -15, 15)
        d = (go(x) - tg) * 100; s.miss = float(np.linalg.norm(d[3:])); s.elb = float(np.linalg.norm(d[[0, 2]])); s.x = x; return mk(x), (at[0] + x[4] * .01, at[1] + x[5] * .01)

def arena():
    """dark hall, spotlit table, spectators on three sides"""
    out = []; fl = S.mat('afloor', (.035, .025, .06), rough=.28); out.append(S.box('floor', (40, 40, .1), (0, 0, -.05), fl))
    for yaw, d in ((90, 5.2), (180, 5.6), (0, 5.6), (-90, 5.2)):
        old = set(bpy.data.objects); S.crowd_wall(d, width=20, rows=6, z0=.75, seed=int(yaw) + 93); e = S.link(bpy.data.objects.new('stand', None)); e.rotation_euler = (0, 0, R(yaw))
        for o in set(bpy.data.objects) - old - {e}:
            o.parent = e; out.append(o)
            if o.type == 'MESH' and 'Col' in o.data.attributes:
                a = o.data.attributes['Col']; c = np.empty(len(a.data) * 4, np.float32); a.data.foreach_get('color', c); c = c.reshape(-1, 4); g = c[:, :3].mean(1, keepdims=True); c[:, :3] = (g * .5 + c[:, :3] * .5) * np.array([.34, .20, .52]); a.data.foreach_set('color', c.ravel())
    out += [S.area((-1.6, 1.0, 3.6), (0, 0, 1.2), 1.0, 150, (1, .94, .84)), S.area((2.2, -1.0, 3.2), (0, 0, 1.2), 1.1, 120, (1, .96, .90)), S.area((-2.4, -2.2, 2.6), (0, -.5, 1.4), .7, 90, (.45, .55, 1)), S.area((2.2, 2.4, 2.6), (0, .5, 1.3), .7, 90, (1, .40, .55)), S.area((0, 0, 7), (0, 0, 0), 9, 260, (.55, .45, 1))]; return out

def table():
    st = S.mat('tsteel', (.55, .57, .60), rough=.28, metal=.85); tp = S.mat('ttop', (.02, .022, .028), rough=.5); pd = S.mat('tpad', (.75, .03, .03), rough=.55, bump=.3, bscale=90); O = [S.box('ttop', (.92, .66, .05), (0, 0, TOP - .045), tp, .012), S.tube('tleg', [(0, 0, .02), (0, 0, .5), (0, 0, TOP - .06)], .055, st), S.box('tbase', (.75, .60, .035), (0, 0, .018), tp, .01)]
    O += [S.box('elbowpad', (.22, .19, .04), (x, y, TOP), pd, .012) for x, y in ((-.06, .215), (.06, -.225))] + [S.box('pinpad', (.13, .34, .07), (x, 0, TOP + .015), S.mat('tpad2', (.03, .16, .60), rough=.55), .015) for x in (-.36, .36)]
    return O

class Bone:
    """upper arm bone standing up, made of two parts that meet on a spiral. set(f, twist, gap)"""
    def __init__(s, at):
        s.e = S.link(bpy.data.objects.new('bone', None)); s.e.location = at; bm = S.bone_mat(); H = .30
        def bone(p):
            d = cap(p, (0, 0, -.40), (0, 0, .36), .058, .062); d = smin(d, ell(p, (-.045, 0, .45), (.115, .105, .105)), .07); d = smin(d, ell(p, (.060, -.02, .42), (.055, .065, .075)), .05); d = smin(d, ell(p, (0, 0, -.47), (.130, .058, .070)), .07); return smin(d, cap(p, (-.10, 0, -.47), (.10, 0, -.47), .062, .056), .03)
        def g(p): th = (np.arctan2(p[1], p[0]) + math.pi / 2) % (2 * math.pi); return (p[2] - H * (th / (2 * math.pi) - .5) + .006 * np.sin(p[0] * 130) + .005 * np.sin(p[2] * 170 + p[1] * 90)) * .42
        bd = ((-.19, .16), (-.13, .13), (-.57, .58)); s.up = S.sculpt('boneU', lambda p: np.maximum(bone(p), -g(p) + .0006), bd, .0052, bm); s.lo = S.sculpt('boneL', lambda p: np.maximum(bone(p), g(p) + .0006), bd, .0052, bm); s.whole = S.sculpt('boneW', bone, bd, .006, bm)
        s.sh = [S.ball('chip', .010 + .004 * (i % 3), bm, sc=(1, .6, .8), n=8) for i in range(12)]
        for o in (s.up, s.lo, s.whole, *s.sh): o.parent = s.e
    def set(s, f, twist, k, u):
        """k 0 whole, >0 opened; u seconds since the snap"""
        s.whole.hide_render = k > 0; s.up.hide_render = s.lo.hide_render = k <= 0
        for o in (s.up, s.lo, s.whole): o.keyframe_insert('hide_render', frame=f)
        s.whole.rotation_euler = (0, 0, R(twist)); s.up.rotation_euler = (0, R(-5 * k), R(twist)); s.lo.rotation_euler = (0, R(4 * k), R(twist - 16 * k)); s.up.location = (-.014 * k, 0, .034 * k); s.lo.location = (.014 * k, 0, -.034 * k)
        for o in (s.up, s.lo, s.whole): o.keyframe_insert('rotation_euler', frame=f); o.keyframe_insert('location', frame=f)
        for i, o in enumerate(s.sh): a = i * 2.4; q = max(0, u); r = .07 + q * (.35 + .1 * (i % 4)); o.location = (r * math.cos(a), r * math.sin(a), -.1 + .02 * i + q * .25 - 1.2 * q * q); o.scale = ((1 if 0 < u < 1.3 else .001),) * 3; o.keyframe_insert('location', frame=f); o.keyframe_insert('scale', frame=f)

class XFore:
    """see-through forearm and hand standing upright: wrist straight = tight cord, wrist bent back = slack cord. set(f, bend 0..1)"""
    def __init__(s, at):
        gm = ghost_mat(); bn = S.bone_mat(); s.e = S.link(bpy.data.objects.new('xf', None)); s.e.location = at; s.h = S.link(bpy.data.objects.new('xh', None), s.e); s.h.location = (0, 0, .30); s.O = []
        def add(o, hand): o.parent = s.h if hand else s.e; s.O.append(o); return o
        fa = lambda p: smin(cap(p, (0, 0, -.06), (0, 0, .12), .046, .047), cap(p, (0, 0, .12), (0, 0, .30), .046, .028), .03); add(S.sculpt('xfa', lambda p: np.maximum(fa(p), p[2] - .303), ((-.07, .07), (-.07, .07), (-.12, .32)), .004, gm), 0).visible_shadow = False
        fing = [(-.030, .078), (-.010, .090), (.010, .086), (.030, .068)]
        def hd(p):
            d = cap(p, (0, 0, -.012), (0, 0, .06), .028, .034)
            for y, l in fing: d = smin(d, chain(p, [(0, y, .07), (.004, y * 1.08, .07 + l * .55), (.022, y * 1.1, .07 + l)], [.0135, .0120, .0095], .004), .010)
            return smin(d, chain(p, [(0, -.022, .02), (.010, -.056, .06), (.018, -.066, .095)], [.016, .0135, .010], .005), .014)
        add(S.sculpt('xhd', lambda p: np.maximum(hd(p), -.004 - p[2]), ((-.05, .06), (-.09, .06), (-.02, .18)), .003, gm), 1).visible_shadow = False
        for y0, y1, r0, r1 in ((-.018, -.014, .010, .012), (.018, .013, .011, .008)): add(S.sculpt('xb', lambda p, y0=y0, y1=y1, r0=r0, r1=r1: smin(cap(p, (-.006, y0, -.05), (-.004, y1, .285), r0, r1), ell(p, (-.006, y0, -.05), (.016, .015, .018)), .012), ((-.03, .03), (-.05, .05), (-.08, .31)), .0032, bn), 0)
        def hb(p):
            d = ell(p, (-.002, 0, .012), (.013, .023, .016))
            for y, l in fing: d = np.minimum(d, smin(cap(p, (-.002, y * .7, .03), (-.002, y, .068), .0058, .0055), cap(p, (0, y * 1.02, .078), (.004, y * 1.08, .07 + l * .5), .0055, .0045), .002)); d = np.minimum(d, cap(p, (.006, y * 1.08, .075 + l * .56), (.020, y * 1.1, .066 + l), .0042, .0034))
            return np.minimum(d, chain(p, [(.004, -.024, .024), (.010, -.050, .056), (.017, -.063, .088)], [.0062, .0055, .0042], .002))
        add(S.sculpt('xhb', hb, ((-.03, .05), (-.09, .06), (-.02, .18)), .0024, bn), 1)
        s.mt = [S.mat('cord0', (.05, .85, .28), rough=.35, emit=.5, coat=.3), S.mat('cord1', (.95, .08, .05), rough=.35, emit=.6, coat=.3)]; s.C = [[S.tube('cord', [(0, 0, 0), (0, 0, .5), (0, 0, 1)], .01, m) for m in s.mt] for _ in range(3)]
        for o in sum(s.C, []): bpy.data.objects.remove(o)
        s.keys = []; s.N = 9; s.B = []
        for i, y in enumerate((-.012, .002, .015)):
            row = []
            for k in range(2): L_ = []; [L_.append(add(S.ball('cb', 1, s.mt[k], n=10), 0)) for _ in range(s.N * 3)]; row.append(L_)
            s.B.append((y, row))
    def set(s, f, b, t):
        s.h.rotation_euler = (0, R(-62 * b), 0); s.h.keyframe_insert('rotation_euler', frame=f); Rm = Matrix.Rotation(R(-62 * b), 3, 'Y')
        for y, row in s.B:
            a = V((.026, y * 1.4, .02)); c = V((.0275, y * 1.0, .29)); e = V((0, 0, .30)) + Rm @ V((.016, y * 1.2, .055)); n = s.N * 3; wv = b * .010
            pts = [a.lerp(c, i / (n * .72)) if i < n * .72 else c.lerp(e, (i - n * .72) / (n * .28)) for i in range(n)]
            for k in (0, 1):
                on = (b > .5) == (k == 1)
                for i, o in enumerate(row[k]):
                    p = pts[i]; u = i / (n - 1); w = (.0085 + .0035 * math.sin(math.pi * min(1, u * 1.6)) * (1 - .4 * b)) if u < .7 else .0045; o.location = p + V((wv * math.sin(i * 1.1 + t * 9), wv * .6 * math.cos(i * .9 + t * 7), 0)); o.scale = ((w, w, .021) if on else (.0001,) * 3); o.keyframe_insert('location', frame=f); o.keyframe_insert('scale', frame=f)

class Rest:
    """left hand laid flat on the table: shoulder, elbow, wrist and forearm turn solved together"""
    def __init__(s, h, start): s.h = h; s.x = np.array(start, float); s.x0 = s.x.copy()
    def add(s, base, wri, fin, n=6):
        h = s.h; tg = np.r_[np.array(wri), np.array(fin)]; n_ = V((-1, 0, 0)); u = (V(J['fin']) - V(J['wri'])).normalized(); n_ = (n_ - u * n_.dot(u)).normalized()
        def mk(x): return dict(base, armL=tuple(x[:3]), elbowL=x[3], handL=x[4], pronL=x[5])
        def err(x):
            h.pts = h._fk(h._rot(mk(x))); M = Matrix.LocRotScale(h.root.location, h.root.rotation_euler, h.root.scale) @ h._M['handL']; d = (M.to_3x3() @ n_).normalized() - V((0, 0, -1))
            return np.r_[(np.r_[np.array(h.world('handL', 0)), np.array(h.world('handL', 1))] - tg) * 100, np.array(d) * 4, (x - s.x0) * .010]
        x = s.x.copy(); I_ = np.eye(6)
        for _ in range(n):
            e = err(x); Jm = np.stack([(err(x + I_[i] * .5) - e) / .5 for i in range(6)], 1); x = x + np.clip(np.linalg.solve(Jm.T @ Jm + .02 * I_, -Jm.T @ e), -15, 15)
        s.miss = float(np.abs(err(x)[:6]).max()); s.x = x; return mk(x)
