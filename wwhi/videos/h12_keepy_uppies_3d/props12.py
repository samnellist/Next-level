"""Keepy-uppy kit: a player whose laces really meet the ball, ballistic ball between touches, see-through lower leg, table, hour board."""
import math, os, sys
import numpy as np, bpy
from mathutils import Vector, Matrix
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'h11_sprint_start_3d'))
import stage as S
from human import *
from sdf import *
from props import Board, ghost_mat, tidy_shorts
R = math.radians; G = 9.81; BR = .11; V = Vector

STAND = dict(lean=9, head=(24, 0), armL=(14, 38, 0), armR=(14, 38, 0), elbowL=38, elbowR=38, thighL=(9, 3), thighR=(9, 3), kneeL=15, kneeR=15, footL=6, footR=6)
KICKP = dict(thigh=(43, 1), knee=30, foot=9)                       # at the touch: toes slightly up
def stance(t, touches, amp=1., wob=0., kick=KICKP):
    """standing, with whichever foot is due coming up under the ball. touches = [(time, 'L'/'R')]"""
    p = dict(STAND); s = math.sin(t * 5.2); p['armL'] = (14 + 6 * s, 38 + 5 * s, 0); p['armR'] = (14 - 6 * s, 38 - 5 * s, 0)
    for T, sd in touches:
        u = t - T
        if -.24 < u < .30:
            k = ease((u + .24) / .24) if u < 0 else 1 - ease(u / .30); q = 1 + .10 * math.sin(max(0, min(1, u / .10)) * math.pi)
            for n in ('thigh', 'knee', 'foot'):
                a, b = STAND[n + sd], kick[n]; p[n + sd] = tuple(x + (y * (q if i == 0 else 1) - x) * k * amp for i, (x, y) in enumerate(zip(a, b))) if hasattr(b, '__len__') else a + (b - a) * k * amp
            p['lean'] = 9 + 3 * k; sg = 1 if sd == 'L' else -1; p['side'] = 2.5 * k * sg; p['arm' + ('R' if sd == 'L' else 'L')] = (26 * k + 14, 38 + 14 * k, 0)
    return p

def ball_on(h, sd, y0=-.112):
    """centre of a ball resting on the laces in the pose h has now (touching the shoe exactly)"""
    M = Matrix.LocRotScale(h.root.location, h.root.rotation_euler, h.root.scale) @ h._M['foot' + sd]; n = (M.to_3x3().inverted() @ V((0, -.10, 1))).normalized(); sg = 1 if sd == 'L' else -1; a = V((.116 * sg, y0, .04)); r = BR / h.k; lo, hi = .0, .4
    for _ in range(30): m = (lo + hi) / 2; q = a + n * m; d = float(shoe_f([np.array([q.x]), np.array([q.y]), np.array([q.z])])[0]); lo, hi = (m, hi) if d < r else (lo, m)
    return M @ (a + n * hi)

class Juggle:
    """touches = [(t, foot)] at a spot; ball(t) is a true parabola between touches. scale time outside for slow motion"""
    def __init__(s, h, touches, at=(0, 0), yaw=0, kick=KICKP, before=.62, after=.62):
        s.h, s.T, s.at, s.yaw, s.kick = h, touches, at, yaw, kick; s.P = []
        for t, sd in touches: h.pose(stance(t, touches, kick=kick), at=at, yaw=yaw); s.P.append(ball_on(h, sd))
        s.K = [(touches[0][0] - before, s.P[0])] + [(t, p) for (t, _), p in zip(touches, s.P)] + [(touches[-1][0] + after, s.P[-1])]
    def pose(s, t): return dict(pose=stance(t, s.T, kick=s.kick), at=s.at, yaw=s.yaw)
    def ball(s, t):
        for (a, p), (b, q) in zip(s.K, s.K[1:]):
            if t <= b or b == s.K[-1][0]: break
        D = b - a; u = t - a; v = (q - p) / D + V((0, 0, .5 * G * D)); return p + v * u - V((0, 0, .5 * G * u * u))

def laces(h):
    m = S.mat('lace', (.93, .93, .93), rough=.8)
    for sd, sg in (('L', 1), ('R', -1)):
        def top(x, y):
            z = .16
            while z > .02 and float(shoe_f([np.array([x]), np.array([y]), np.array([z])])[0]) > 0: z -= .001
            return z
        for i, y in enumerate((-.045, -.065, -.085, -.105, -.125)):
            P = [(sg * (.117 + dx), y + .004 * (1 if (i % 2) else -1) * dx / .024, top(.117 + dx, y) + .0015) for dx in np.linspace(-.024, .024, 9)]; h._stick(S.tube('lace', P, .0030, m, k=8), 'foot' + sd)
        for d in (-1, 1): L_ = [(sg * .117, -.045, top(.117, -.045) + .004), (sg * (.117 + d * .014), -.036, top(.117, -.045) + .012), (sg * (.117 + d * .026), -.040, top(.117, -.045) + .002)]; h._stick(S.tube('bow', S.spline(L_, 14), .0026, m, k=8), 'foot' + sd)

class XLeg:
    """see-through lower leg (his left): shin fixed, foot turning at the ankle. set(f, tilt, toes, tight)"""
    def __init__(s, at, yaw=0):
        s.e = S.link(bpy.data.objects.new('xleg', None)); s.e.location = at; s.e.rotation_euler = (R(-12), 0, R(yaw)); s.piv = V(J['ank']); s.f = S.link(bpy.data.objects.new('xfoot', None), s.e); s.f.location = s.piv; gm = ghost_mat(); bn = S.bone_mat(); s.O = []
        def add(o, foot): o.parent = s.f if foot else s.e; o.location = (V(o.location) - s.piv) if foot else o.location; s.O.append(o); return o
        g = add(S.sculpt('xshin', lambda p: np.maximum(np.maximum(one_leg(p), p[2] - .62), .10 - p[2]), ((.02, .20), (-.12, .12), (.08, .64)), .004, gm), 0); g.visible_shadow = False
        g = add(S.sculpt('xshoe', shoe_f, ((.05, .185), (-.21, .11), (-.005, .13)), .003, gm), 1); g.visible_shadow = False
        tib = lambda p: smin(smin(cap(p, (.104, -.004, .47), (.106, .010, .115), .015, .012), ell(p, (.105, 0, .478), (.036, .028, .022)), .03), ell(p, (.103, .012, .118), (.021, .019, .014)), .02)
        add(S.sculpt('tibia', tib, ((.06, .15), (-.04, .05), (.09, .51)), .003, bn), 0); add(S.sculpt('fibula', lambda p: smin(cap(p, (.136, .022, .44), (.133, .022, .10), .0065, .007), ell(p, (.134, .022, .095), (.009, .011, .017)), .01), ((.11, .16), (0, .05), (.06, .46)), .003, bn), 0)
        add(S.sculpt('knee', lambda p: ell(p, (.103, -.036, .515), (.022, .012, .024)), ((.07, .14), (-.06, -.01), (.48, .55)), .003, bn), 0)
        def ft(p):
            d = smin(ell(p, (.108, .012, .082), (.021, .026, .017)), ell(p, (.111, .052, .046), (.019, .036, .023)), .008); d = smin(d, ell(p, (.110, -.030, .064), (.028, .022, .015)), .006)
            for i in range(5): x0, x1 = .092 + i * .009, .086 + i * .0165; y1 = -.108 + i * .006; d = np.minimum(d, smin(cap(p, (x0, -.045, .060 - i * .004), (x1, y1, .034), .0065, .0060), ell(p, (x1, y1, .034), (.0085, .009, .008)), .004)); d = np.minimum(d, cap(p, (x1 + .0005, y1 - .013, .032), (x1 + .002, y1 - (.045 - i * .004), .025), .0065, .0055))
            return d
        add(S.sculpt('footbones', ft, ((.07, .175), (-.18, .10), (.01, .11)), .0024, bn), 1)
        s.loose = S.mat('loose', (.95, .10, .06), rough=.35, emit=.5); s.tight = S.mat('tight', (.06, .85, .30), rough=.35, emit=.5); s.C = []
        for nm, a, b, r in (('tibant', (.092, -.030, .40), (.100, -.045, .078), .0075), ('achil', (.112, .052, .36), (.112, .082, .056), .0095), ('peron', (.146, .020, .36), (.146, .006, .062), .0055)):
            for mt, k in ((s.loose, 0), (s.tight, 1)): o = S.ball(nm, 1, mt, n=16); o.parent = s.e; s.O.append(o); s.C.append((o, V(a), V(b) - s.piv, r, k))
    def set(s, f, tilt=0, toes=22, tight=0, t=0):
        """tilt = sideways roll of the foot, toes = degrees up from flat"""
        M = Matrix.Rotation(R(-(toes - 12)), 3, 'X') @ Matrix.Rotation(R(tilt), 3, 'Y'); s.f.rotation_euler = M.to_euler(); s.f.keyframe_insert('rotation_euler', frame=f)
        for o, a, b, r, k in s.C:
            q = s.piv + M @ b; d = q - a; w = r * (1.25 if tight else .8); o.location = (a + q) / 2 + V((0, 0, 0)); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); o.scale = (w, w, d.length / 2 * 1.02); on = bool(tight) == bool(k); o.hide_render = not on
            for n in ('location', 'rotation_quaternion', 'scale', 'hide_render'): o.keyframe_insert(n, frame=f)
    def rest(s):
        """world centre of a ball sitting on the laces now, and the way it leaves (surface normal)"""
        bpy.context.view_layer.update(); M = s.e.matrix_world @ s.f.matrix_basis @ Matrix.Translation(-s.piv); n = (M.to_3x3().inverted() @ V((0, -.10, 1))).normalized(); a = V((.116, -.112, .04)); lo, hi = 0, .4
        for _ in range(30): m = (lo + hi) / 2; q = a + n * m; d = float(shoe_f([np.array([q.x]), np.array([q.y]), np.array([q.z])])[0]); lo, hi = (m, hi) if d < BR else (lo, m)
        return M @ (a + n * hi)

def table(at, z, w=.42):
    m = S.mat('wood', (.42, .20, .075), rough=.5, bump=.4, bscale=25, coat=.2); e = S.link(bpy.data.objects.new('table', None)); e.location = at; O = [S.box('ttop', (w, w, .035), (0, 0, z - .0175), m, .008)] + [S.box('tleg', (.04, .04, z - .03), (x, y, (z - .03) / 2), m, .005) for x in (-w / 2 + .04, w / 2 - .04) for y in (-w / 2 + .04, w / 2 - .04)] + [S.box('tr', (w - .08, .02, .05), (0, y, z - .06), m, .004) for y in (-w / 2 + .04, w / 2 - .04)]
    for o in O: o.parent = e
    return e

class Hours(Board):
    """the same trackside board, showing whole hours"""
    def __init__(s, at, yaw=0, k=1.):
        super().__init__(at, yaw, k, title='HOURS', limit=False)
        for G_ in (s.dig[0], s.dig[3]):
            for M in G_.values(): [setattr(o, 'hide_render', True) for o in M.values()]
        for o in s.dot.values(): o.hide_render = True
        s.dig = s.dig[1:3]; s.last = None
        for G_, dx in zip(s.dig, (-.02, .03)):
            for M in G_.values():
                for o in M.values(): o.location.x += dx
    def hour(s, n, f, col='w'):
        from props import SEG
        if (n, col) == s.last: return
        s.last = (n, col)
        for ch, G_ in zip(f'{n:02d}', s.dig):
            for q, M in G_.items():
                for c, o in M.items():
                    if c != 'off': o.hide_render = not (c == col and q in SEG[ch]); o.keyframe_insert('hide_render', frame=f)
