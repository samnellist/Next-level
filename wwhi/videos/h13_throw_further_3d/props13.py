"""Throwing kit: a full-body throw with the hips leading, ball in the hand, beach, see-through shoulder, slingshot."""
import math, os, sys
import numpy as np, bpy
from mathutils import Vector, Matrix
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'h11_sprint_start_3d'))
import stage as S
from human import *
from sdf import *
from props import ghost_mat, tidy_shorts
R = math.radians; V = Vector; BR = .040

def pronate(h):
    """adds pose keys pronL/pronR: turn the forearm so the palm can face the target"""
    old = h._rot
    def rot(p):
        o = old(p)
        for sd, sg in (('L', 1), ('R', -1)):
            a = p.get('pron' + sd, 0)
            if a: u = (V((J['wri'][0] * sg, *J['wri'][1:])) - V((J['elb'][0] * sg, *J['elb'][1:]))).normalized(); o['elbow' + sd] = o['elbow' + sd] @ Matrix.Rotation(R(a * sg), 3, u)
            o['foot' + sd] = Matrix.Rotation(R(tuple(p.get('thigh' + sd, (0, 0, 0)))[1] * sg), 3, 'Y') @ o['foot' + sd]   # ankles roll so the shoes stay flat when the legs are apart
        return o
    me = h.parts['shoes'].data; vs = np.array([v.co[:] for v in me.vertices]); vs = vs[vs[:, 2] < .05][::3]; SV = {'L': vs[vs[:, 0] > 0], 'R': vs[vs[:, 0] < 0]}
    def soles(): return [float((np.array(h._M['foot' + sd])[2, :3] @ SV[sd].T + h._M['foot' + sd][2][3]).min()) for sd in 'LR']   # the real shoe surface, not its corners
    h.soles = soles; h._rot = rot; return h

# throw toward -Y, right-handed. yaw = hips, twist = chest on top of the hips. time 0 = ball leaves the hand
K = [(-1.6, -90, dict(lean=2, twist=0, head=(0, 62), thighL=(0, 9), thighR=(0, 9), kneeL=10, kneeR=10, footL=5, footR=5, armL=(38, 8, 0), armR=(38, 8, 0), elbowL=95, elbowR=95)),
     (-.62, -92, dict(lean=0, twist=-8, side=-3, head=(0, 66), thighL=(62, 14), thighR=(4, 6), kneeL=72, kneeR=16, footL=-8, footR=8, armL=(45, 25, 0), armR=(20, 40, 20), elbowL=70, elbowR=60)),
     (-.24, -66, dict(lean=2, twist=-34, side=-7, head=(0, 74), thighL=(28, 34), thighR=(-6, 26), kneeL=26, kneeR=26, footL=4, footR=-6, armL=(20, 84, 0), armR=(0, 86, 72), elbowL=22, elbowR=84, pronR=40)),
     (-.12, -22, dict(lean=6, twist=-34, side=-5, head=(0, 48), thighL=(34, 14), thighR=(-16, 20), kneeL=22, kneeR=30, footL=0, footR=-24, armL=(16, 58, 0), armR=(0, 92, 128), elbowL=70, elbowR=94, pronR=70)),
     (-.05, 0, dict(lean=14, twist=-6, side=8, head=(-4, 12), thighL=(36, 6), thighR=(-24, 14), kneeL=16, kneeR=34, footL=-2, footR=-34, armL=(6, 36, 0), armR=(0, 96, 168), elbowL=95, elbowR=88, pronR=80)),
     (0, 8, dict(lean=24, twist=12, side=14, head=(-8, -10), thighL=(40, 4), thighR=(-28, 10), kneeL=12, kneeR=34, footL=-6, footR=-38, armL=(-8, 28, 0), armR=(18, 112, 88), elbowL=100, elbowR=24, pronR=85)),
     (.10, 14, dict(lean=38, twist=26, side=8, head=(-20, -22), thighL=(52, 4), thighR=(-26, 10), kneeL=16, kneeR=40, footL=-6, footR=-34, armL=(-24, 24, 0), armR=(74, 46, 10), elbowL=90, elbowR=14, pronR=85)),
     (.34, 22, dict(lean=48, twist=34, head=(-34, -28), thighL=(66, 4), thighR=(-6, 12), kneeL=30, kneeR=62, footL=0, footR=-20, armL=(-34, 24, 0), armR=(58, -24, 0), elbowL=80, elbowR=26, pronR=60)),
     (.95, 4, dict(lean=10, twist=4, head=(-10, 0), thighL=(12, 5), thighR=(12, 7), kneeL=16, kneeR=20, footL=4, footR=4, armL=(10, 16, 0), armR=(14, 14, 0), elbowL=40, elbowR=40, pronR=20))]
_lin = lambda k: k
def action(u):
    """-> (yaw, pose) at throw time u"""
    if u <= K[0][0]: return K[0][1], K[0][2]
    for (a, y, p), (b, z, q) in zip(K, K[1:]):
        if u < b: k = (u - a) / (b - a); k = ease(k) if (a < -.3 or a > .09) else k; return y + (z - y) * k, mix2(p, q, k)
    return K[-1][1], K[-1][2]
def mix2(a, b, k): o = mix(a, b, k); o['pronR'] = a.get('pronR', 0) + (b.get('pronR', 0) - a.get('pronR', 0)) * k; return o

class Thrower:
    """feet stay put: right foot is the anchor until the left foot lands (u = -.24), then the left foot is"""
    PL = -.24
    def __init__(s, h, at=(0, 0)):
        s.h = h; f = lambda u, sd: s._foot(u, sd); s.lockR = V((at[0], at[1], 0)) + (f(-1.6, 'R') - V((0, 0, 0))); r = s.lockR - f(s.PL, 'R'); s.lockL = r + f(s.PL, 'L')
    def _foot(s, u, sd): y, p = action(u); s.h.pose(p, at=(0, 0), yaw=y); q = s.h.world('foot' + sd, 0).lerp(s.h.world('foot' + sd, 1), .6); return V((q.x, q.y, 0))
    def g(s, u):
        y, p = action(u); a = s.lockR - s._foot(u, 'R') if u < s.PL else s.lockL - s._foot(u, 'L'); return dict(pose=p, yaw=y, at=(a.x, a.y))
    def held(s, u): s.h.pose(**s.g(u)); return grip(s.h)

def grip(h, sd='R', r=BR):
    """centre of a ball held in the fingers, in the pose h has now"""
    M = Matrix.LocRotScale(h.root.location, h.root.rotation_euler, h.root.scale) @ h._M['hand' + sd]; sg = 1 if sd == 'L' else -1; w, f = V((J['wri'][0] * sg, *J['wri'][1:])), V((J['fin'][0] * sg, *J['fin'][1:])); u = (f - w).normalized(); n = V((-sg, 0, 0)); n = (n - u * n.dot(u)).normalized(); return M @ (w + u * .118 + n * (r / h.k + .012) + V((0, -.004, 0)))

def beach(sea_x=9):
    S.sand(); m = S.mat('sea', (.012, .16, .24), rough=.10, bump=.55, bscale=1.2, spec=.5); S.plane('sea', 400, 700, (sea_x + 200, -150, .02), m); S.plane('wet', 2.2, 700, (sea_x - .8, -150, .012), S.mat('wet', (.24, .17, .10), rough=.35)); S.plane('foam', .5, 700, (sea_x + .1, -150, .03), S.mat('foam', (.85, .90, .92), rough=.9, bump=.8, bscale=6))
    rg = np.random.default_rng(5); C = ((.75, .06, .05), (.02, .30, .60), (.90, .60, .04), (.05, .45, .25), (.80, .25, .45)); wm = S.mat('uwhite', (.88, .88, .86), rough=.8)
    for i in range(16):
        y = 8 - i * 6.5 + rg.uniform(-1.5, 1.5); x = -5.2 - rg.uniform(0, 4.5) if i % 3 else 6.2 + rg.uniform(0, 1.3); umbrella((x, y, 0), C[i % 5], wm, i)
        S.box('towel', (.8, 1.7, .02), (x + 1.1, y + .3, .012), S.mat(f'towel{(i + 2) % 5}', C[(i + 2) % 5], rough=.95), .008, (0, 0, rg.uniform(-20, 20)))
def umbrella(at, col, wm, i):
    m = S.mat(f'umb{i % 5}', col, rough=.8); n = 8; r, z0, z1 = 1.15, 1.75, 2.25; T = [(r * math.cos(2 * math.pi * j / n), r * math.sin(2 * math.pi * j / n), z0) for j in range(n)] + [(.55 * r * math.cos(2 * math.pi * j / n), .55 * r * math.sin(2 * math.pi * j / n), z0 + .36) for j in range(n)] + [(0, 0, z1)]; e = S.link(bpy.data.objects.new('umbrella', None)); e.location = at; e.rotation_euler = (R(8), R(6 if i % 2 else -6), i)
    for k, mm in ((0, m), (1, wm)): S.obj('canopy', T, [(j, (j + 1) % n, n + (j + 1) % n) for j in range(k, n, 2)] + [(j, n + (j + 1) % n, n + j) for j in range(k, n, 2)] + [(n + j, n + (j + 1) % n, 2 * n) for j in range(k, n, 2)], mm, e, smooth=False)
    S.box('upole', (.045, .045, 2.25), (0, 0, 1.12), wm).parent = e
def flag(x, y, txt, col=(.85, .06, .04)):
    e = S.link(bpy.data.objects.new('flag', None)); e.location = (x, y, 0); O = [S.box('fp', (.05, .05, 1.9), (0, 0, .95), S.mat('fpole', (.9, .9, .9), rough=.4)), S.box('fl', (1.05, .03, .62), (.55, 0, 1.58), S.mat('fcloth', col, rough=.8), .01), S.text(txt, .46, S.mat('ftxt', (.95, .95, .95), emit=.3), (.55, .024, 1.58), rot=(90, 0, 180)), S.text(txt, .46, S.mat('ftxt', None), (.55, -.024, 1.58))]
    for o in O: o.parent = e
    return e

class Shoulder:
    """see-through thrower: arm bones, shoulder blade, ribs and the straps across the front of the shoulder that stretch when the arm lies back"""
    def __init__(s):
        h = s.h = pronate(Human('vest', name='ghost', hair=None)); g = ghost_mat(); s.O = []
        for n, o in list(h.parts.items()):
            o.data.materials.clear(); o.data.materials.append(g); o.visible_shadow = False
            if n in ('top', 'trouserL', 'trouserR', 'socks', 'lids', 'pelvis'): bpy.data.objects.remove(o)
        for o in list(h.rig.children):
            if o.name.split('.')[0] in ('mouth', 'teeth', 'brow'): bpy.data.objects.remove(o)
        for e in h.eyes: [bpy.data.objects.remove(c) for c in list(e.children)]
        bn = S.bone_mat(); st = lambda o, b: (h._stick(o, b), s.O.append(o))
        for sg, sd in ((1, 'L'), (-1, 'R')):
            m = lambda p: (p[0] * sg, p[1], p[2]); sho, elb, wri, fin = (V(J[q]) for q in ('sho', 'elb', 'wri', 'fin')); mir = lambda f: (lambda p: f([p[0] * sg, p[1], p[2]])); bx = lambda a, b: (a, b) if sg > 0 else (-b, -a)
            hu = lambda p: smin(smin(cap(p, sho.lerp(elb, .06), elb.lerp(sho, .06), .0135, .0125), ell(p, tuple(sho + V((-.006, 0, .004))), (.027, .026, .027)), .02), cap(p, elb + V((0, -.022, 0)), elb + V((0, .022, 0)), .014, .014), .012)
            st(S.sculpt('humerus', mir(hu), (bx(.14, .42), (-.05, .06), (1.17, 1.49)), .004, bn), 'arm' + sd)
            fo = lambda p: np.minimum(smin(cap(p, elb + V((0, -.010, 0)), wri + V((0, -.014, 0)), .0085, .0095), ell(p, tuple(wri + V((0, -.014, 0))), (.013, .012, .013)), .01), smin(cap(p, elb + V((0, .012, .008)), wri + V((0, .013, 0)), .0105, .0065), ell(p, tuple(elb + V((-.008, .016, .010))), (.014, .015, .015)), .012)); st(S.sculpt('forearm', mir(fo), (bx(.34, .57), (-.05, .05), (.98, 1.26)), .004, bn), 'elbow' + sd)
            u = (fin - wri).normalized()
            def hb(p):
                d = ell(p, tuple(wri + u * .018), (.018, .022, .013))
                for i, y in enumerate((-.026, -.009, .009, .025)): a = wri + u * .035 + V((0, y * .6, 0)); b = wri + u * .085 + V((0, y, 0)); c = wri + u * (.150 - abs(i - 1.3) * .008) + V((-.012, y * 1.05, 0)); d = np.minimum(d, smin(cap(p, a, b, .0055, .005), cap(p, b + u * .008, c, .005, .004), .002))
                return d
            st(S.sculpt('handbones', mir(hb), (bx(.52, .68), (-.05, .05), (.84, 1.04)), .003, bn), 'hand' + sd)
            sc = lambda p: smin(np.maximum(ell(p, (.105, .085, 1.36), (.052, .020, .085)), -ell(p, (.10, .060, 1.36), (.06, .022, .09))), cap(p, (.075, .098, 1.42), (.175, .045, 1.478), .009, .010), .012); st(S.sculpt('scapula', mir(sc), (bx(.03, .21), (.02, .13), (1.25, 1.51)), .004, bn), 'chest')
            st(S.tube('clavicle', S.spline([m((.018, -.068, 1.462)), m((.07, -.062, 1.482)), m((.125, -.015, 1.492)), m((.172, .018, 1.486))], 24), .0085, bn), 'chest')
            for i in range(9):
                z = 1.445 - i * .033; w = .085 + .055 * math.sin(min(1, (i + 1.2) / 6) * math.pi / 2); d = .068 + .03 * min(1, i / 4); a = np.linspace(math.pi / 2, -math.pi / 2 + .12, 26); st(S.tube('rib', [m((w * math.cos(q) + .008, .010 + d * math.sin(q), z - .045 * (1 - math.sin(q)) / 2 * 1.2)) for q in a], .0058, bn, k=8), 'chest')
        st(S.sculpt('sternum', lambda p: smin(cap(p, (0, -.082, 1.45), (0, -.090, 1.30), .013, .010), ell(p, (0, -.080, 1.455), (.022, .010, .018)), .01), ((-.04, .04), (-.11, -.06), (1.27, 1.49)), .004, bn), 'chest')
        for i in range(17): z = 1.02 + i * .032; st(S.ball('vert', .019, bn, (0, .070 - .02 * math.sin((z - 1.0) * 6), z), (1.05, 1, .62), n=12), 'chest' if z > 1.18 else 'hips')
        st(S.sculpt('skull', lambda p: smin(cut(smin(ell(p, (0, .012, 1.74), (.070, .088, .082)), ell(p, (0, -.030, 1.665), (.046, .048, .058)), .03), ell([np.abs(p[0]), p[1], p[2]], (.029, -.074, 1.706), (.0205, .040, .0190)), .006), ell(p, (0, -.055, 1.615), (.030, .024, .016)), .02) + 0 * p[0], ((-.09, .09), (-.12, .12), (1.58, 1.84)), .004, bn), 'head')
        s.sm = [S.mat('strap0', (.95, .42, .05), rough=.35, coat=.3, emit=.45), S.mat('strap1', (1, .16, .02), rough=.35, coat=.3, emit=.9)]; s.C = []
        for a, b in (((-.105, -.050, 1.462), (-.012, -.028, -.020)), ((-.100, -.058, 1.432), (-.016, -.027, -.042)), ((-.100, -.062, 1.400), (-.022, -.025, -.066)), ((-.108, -.055, 1.370), (-.030, -.022, -.090))):
            for k in (0, 1): o = S.ball('strap', 1, s.sm[k], n=14); s.C.append((o, V(a), V(b), k)); s.O.append(o)
        s.L0 = None
    def frame(s, f):
        """straps follow the bones in the pose h has now; returns their stretch (1 = slack)"""
        W = Matrix.LocRotScale(s.h.root.location, s.h.root.rotation_euler, s.h.root.scale); Mc, Ma = W @ s.h._M['chest'], W @ s.h._M['armR']; sho, elb = V((-J['sho'][0], *J['sho'][1:])), V((-J['elb'][0], *J['elb'][1:])); ax = (elb - sho).normalized(); fr = V((0, -1, 0)); out = []
        for o, a, b, k in s.C:
            p = Mc @ a; q = Ma @ (sho + ax * (-b.z) * 1.1 + fr * .027); d = q - p; L_ = d.length; o['L'] = L_; out.append(L_); st = max(0, min(1, (L_ - .13) / .035)); w = .0135 - .0070 * st; o.location = (p + q) / 2; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); o.scale = (w, w, L_ / 2 * 1.05); o.hide_render = (st > .55) != (k == 1)
            for n in ('location', 'rotation_quaternion', 'scale', 'hide_render'): o.keyframe_insert(n, frame=f)
        return sum(out) / len(out)

class Sling:
    def __init__(s, at):
        s.at = V(at); wd = S.mat('swood', (.30, .13, .045), rough=.55, bump=.5, bscale=30); f = lambda p: smin(cap(p, (0, 0, -.1), (0, 0, .34), .034, .030), smin(cap(p, (0, 0, .34), (.13, 0, .52), .030, .024), cap(p, (.13, 0, .52), (.145, 0, .66), .024, .022), .02), .03); s.O = [S.sculpt('fork', lambda p: f([np.abs(p[0]), p[1], p[2]]), ((-.2, .2), (-.06, .06), (-.14, .70)), .006, wd)]; s.O[0].location = at
        bm = S.mat('band', (.80, .10, .04), rough=.45, coat=.2, emit=.15); s.B = [(S.ball('band', 1, bm, n=14), x) for x in (-.145, .145)]; s.O += [o for o, _ in s.B]; s.O += [S.tube('wrap', [(at[0] + x + .025 * math.cos(q), at[1] + .025 * math.sin(q), at[2] + .62 + .0015 * q) for q in np.linspace(0, 18, 60)], .006, S.mat('wrap', (.85, .82, .72), rough=.9), k=8) for x in (-.145, .145)]; s.p = S.ball('pouch', .055, S.mat('leather', (.12, .05, .02), rough=.7), sc=(1.0, .35, .7)); s.O.append(s.p)
    def set(s, c, f):
        """c = pouch centre"""
        c = V(c); s.p.location = c; s.p.keyframe_insert('location', frame=f)
        for o, x in s.B:
            a = s.at + V((x, 0, .63)); b = c + V((math.copysign(.04, x), 0, 0)); d = b - a; w = max(.006, .0125 - .008 * min(1, d.length / .6)); o.location = (a + b) / 2; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); o.scale = (w * 1.3, w, d.length / 2 * 1.01); [o.keyframe_insert(n, frame=f) for n in ('location', 'rotation_quaternion', 'scale')]
