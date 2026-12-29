import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.environ['STUDIO'])
import stage as S, bpy
from human import *
from make import at, length
from mathutils import Vector
D = HERE; DUR = length(D); T = lambda p, n=0: round(at(D, p, n) * 30) / 30
t1, t2, t2b, t3, t4, t4b, t5, t6 = T("Don't"), T('Hit it off'), T('inside'), T('That makes'), T('The spin'), T('pushes'), T('From 20'), T('So aim')
S.new(); S.night((0, 4, 1)); S.pitch(goal_y=20); S.crowd_wall(27, width=130, rows=10)
B0 = Vector((0, 0, .11)); GOOD, ta = S.aim_flight(B0, (2.75, 20, 2.0), 25, (0, 0, 62), side_guess=8); ST, tb = S.aim_flight(B0, (1.05, 9.15, 1.15), 23)
V0 = (GOOD(.02) - GOOD(0)) / .02
def good(t):                                                        # hits the net and drops
    t = max(0, t); te = ta + .075
    if t < te: return GOOD(t)
    p = GOOD(te); u = t - te; return Vector((p.x, p.y + .10 * math.sin(min(u * 9, 3.14)), max(.11, p.z - 4.9 * u * u)))
def blocked(t):
    t = max(0, t)
    if t < tb - .02: return ST(t)
    p = ST(tb - .02); u = t - tb + .02; return Vector((p.x - 1.2 * u, p.y - 5 * u, max(.11, p.z + 1.5 * u - 4.9 * u * u)))
k = Human('kit', shirt=(.0, .42, .66), shorts=(.88, .88, .88), socks=(.0, .42, .66), hair=(.12, .05, .02), shoes=(.95, .35, .02))
wall = [Human('kit', name=f'w{i}', shirt=(.70, .03, .03), shorts=(.05, .05, .06), socks=(.7, .03, .03), skin=sk, hair=hr, height=h) for i, (sk, hr, h) in enumerate((((.60, .30, .185), (.05, .025, .012), 1.80), ((.30, .15, .09), (.015, .01, .008), 1.86), ((.48, .24, .14), (.03, .015, .01), 1.77)))]
ball = S.football(); BALL = dict()
INSIDE, MID = (.075, -.135), (0, -.17)
strike(k, B0, t1 + .62, t1, t2 - 1 / 30, contact=MID, run_dir=20)
R2 = .12; hit2 = t2 + 1.55; strike(k, B0, hit2, t2, t3 - 1 / 30, contact=INSIDE, run_dir=35, slow=lambda t: hit2 + (t - hit2) * R2 if t >= t2 + 1.25 else hit2 - 1.3)   # he waits out of shot until the close-up
strike(k, B0, t6 + .78, t6, DUR, contact=INSIDE, run_dir=35)
strike(k, B0, .06, 0, t1 - 1 / 30, contact=INSIDE, run_dir=35)
for i, h in enumerate(wall):
    for f in range(0, round(DUR * 30) + 1):
        t = f / 30; g = dict(idle(t, i * 2), armL=(24, -9, 0), armR=(24, -9, 0), elbowL=52, elbowR=52); kick = {0: .06, 1: t1 + .62}.get(0 if t < t1 else 1 if t < t2 else 6, t6 + .78); u = t - kick - .22; J_ = max(0, .32 * (1 - ((u - .26) / .26) ** 2)) if 0 < u < .52 else 0
        hd = (12, 0) if (t1 < t < t2 and t > t1 + 1.0) else (-6, 0); g['head'] = hd; g['kneeL'] = g['kneeR'] = 14 if J_ else 4
        h.pose(g, at=(.55 + i * .52, 9.15), z=J_, frame=f)
def spin(t, r=62): return (0, 0, t * r)
def bp(t):
    if t < t1: return good(t - .06), spin(max(0, t - .06))
    if t < t2: return blocked(t - t1 - .62), (-(max(0, t - t1 - .62)) * 25, 0, 0)
    if t < t3: q = max(0, (t - hit2) * R2); return good(q), spin(q)
    if t < t4: return Vector((0, 40, 3)), spin(t - t3, 11)           # close-up studio, slowed so the panels read
    if t < t5: return Vector((0, 40, 3)), spin(t - t3, 11)
    if t < t6: q = ta * min(1, max(0, (t - t5 - .25) / 1.5)); return GOOD(q) if q < ta else good(q), spin(q)
    return good(t - t6 - .78), spin(max(0, t - t6 - .78))
for f in range(round(DUR * 30) + 1):
    p, r = bp(f / 30); ball.location = p; ball.rotation_euler = r; c = 1.9 if t5 <= f / 30 < t6 else 1; ball.scale = (c,) * 3
    for n in ('location', 'rotation_euler', 'scale'): ball.keyframe_insert(n, frame=f)
# ---- where to hit: a red spot on the right-hand side, seen from behind
spot = S.ball('spot', .017, S.mat('spot', (.95, .03, .03), rough=.3, emit=1.4), B0 + Vector((.075, -.080, 0)), (1, .5, 1)); spot.rotation_euler[2] = .75; S.visible(spot, [(t2, t2 + 1.30)], DUR)
mid = S.ball('mid', .017, S.mat('spot', None), B0 + Vector((0, -.110, 0)), (1, .4, 1)); S.visible(mid, [(t1, t1 + .50)], DUR)
# ---- air round the ball, seen from above (ball flies +Y; it is pushed to -X)
C = Vector((0, 40, 3)); am = S.mat('air', (.35, .75, 1), rough=.4, emit=.9); air = []
for j, x0 in enumerate((-.42, -.33, -.25, -.17, .17, .25, .33, .42)):
    pts = []; s = math.copysign(1, x0)
    for u in np.linspace(1, -1, 60): b = math.exp(-(u / .22) ** 2); w = 1 / (1 + math.exp((u + .02) / .055)); pts.append((C.x + x0 + s * .055 * b * (.17 / abs(x0)) + w * .17 * min(1, (-u + .05) * 2.2) * (.5 + .5 * (.17 / abs(x0))), C.y + u * .75, C.z))
    P = np.array(pts); n = 3
    for q in range(n): o = S.ball('puff', .010, am, (0, 0, 0), n=8); air.append((o, P, (q + j * .37) / n))
for f in range(round(t4 * 30), round(t5 * 30) + 1):
    for o, P, ph in air:
        u = ((f / 30 - t4) * .75 + ph) % 1; i = u * (len(P) - 2); a = Vector(P[int(i)]).lerp(Vector(P[int(i) + 1]), i % 1); dv = Vector(P[int(i) + 1]) - Vector(P[int(i)]); o.location = a; o.rotation_euler = (0, 0, math.atan2(dv.y, dv.x)); e = min(1, u * 8, (1 - u) * 8); o.scale = (6 * e + .001, .55 * e + .001, .55 * e + .001)
        for c in ('location', 'rotation_euler', 'scale'): o.keyframe_insert(c, frame=f)
for o, _, _ in air: S.visible(o, [(t4, t5)], DUR)
arr = bpy.data.objects.new('arrow', None); S.link(arr); ym = S.mat('yellow', (1, .62, .0), rough=.4, emit=1.0)
sh = S.box('shaft', (.17, .045, .02), (-.085, 0, 0), ym, .006); sh.parent = arr; hd = S.obj('tip', [(-.17, -.055, -.01), (-.17, .055, -.01), (-.27, 0, -.01), (-.17, -.055, .01), (-.17, .055, .01), (-.27, 0, .01)], [(0, 1, 2), (3, 5, 4)], ym, arr, smooth=False)
for f in range(round(t4b * 30) - 1, round(t5 * 30) + 1): g = S.smooth((f / 30 - t4b) / .25); arr.location = C + Vector((-.13 - .015 * math.sin(f * .35), 0, .05)); arr.scale = (g * .72 + .001,) * 3; [arr.keyframe_insert(n, frame=f) for n in ('location', 'scale')]
S.visible(arr, [(t4b, t5)], DUR)
bd = S.plane('studiofloor', 9, 9, C + Vector((0, 0, -1.6)), S.mat('dark', (.012, .045, .085), rough=.9)); S.area(C + Vector((-1.2, -1.2, 1.9)), C, .7, 120, (1, .95, .88)); S.area(C + Vector((1.5, 1.2, .8)), C, .6, 70, (.6, .82, 1)); S.visible(bd, [(t3, t5)], DUR)
bk = S.plane('studioback', 9, 9, C + Vector((0, 3.2, 0)), S.mat('dark', None), (90, 0, 0)); S.visible(bk, [(t3, t4)], DUR)
# ---- path lines for the overhead shot
path = [GOOD(ta * i / 60) for i in range(61)]; line = [B0 + Vector((V0.x, V0.y, 0)) * (path[-1].y / V0.y) * i / 60 for i in range(61)]
def trail(name, P, col, w): o = S.tube(name, [(p.x, p.y, .30) for p in P], w, S.mat(name, col, rough=.6, emit=1.2)); return o
tr = trail('curve', path, (1, .62, 0), .085); sl = trail('straight', line, (.75, .80, .88), .05)
for o in (tr, sl): S.visible(o, [(t5, t6)], DUR)
for o, a, b in ((tr, t5 + .25, t5 + 1.75), (sl, t5 + .1, t5 + .8)):  # draw the line on
    m = o.modifiers.new('b', 'BUILD'); m.frame_start = round(a * 30); m.frame_duration = max(1, round((b - a) * 30))
bend = path[-1].x - line[-1].x; gap = S.tube('gap', [(path[-1].x + (line[-1].x - path[-1].x) * i / 9, 20, .32) for i in range(10)], .10, S.mat('gapm', (.95, .05, .05), emit=1.4)); S.visible(gap, [(t5 + 1.8, t6)], DUR); print('BEND', round(bend, 2), 'm, flight', round(ta, 2), 's')
# ---- cameras
cam = S.camera(45, fstop=5.6)
S.shot(cam, 0, t1, (lambda t: Vector((3.4, -2.6, .75)).lerp(Vector((4.6, 9.5, 2.3)), S.smooth(t / 1.1)), lambda t: good(t - .06)), lens=36)
S.shot(cam, t1, t1 + .74, ((.75, -1.55, .42), (0, .0, .30)), ((.55, -1.35, .36), (0, .05, .28)), lens=42); S.shot(cam, t1 + .74, t2, ((-1.6, 3.2, 1.0), (1.05, 9.1, 1.25)), ((-1.1, 4.4, 1.1), (1.05, 9.1, 1.15)), lens=50)
S.shot(cam, t2, t2 + 1.25, ((.10, -1.00, .34), (.01, 0, .12)), ((.16, -.68, .27), (.02, 0, .115)), lens=50); S.shot(cam, t2 + 1.25, t3, lambda t: (Vector((.95, -.62, .33)), good(max(0, (t - hit2) * R2)) + Vector((0, 0, .06))), lens=50)
S.shot(cam, t3, t4, (C + Vector((.10, -.95, .32)), C), (C + Vector((-.12, -.72, .22)), C), lens=50)
S.shot(cam, t4, t5, (C + Vector((0, -.35, 1.45)), C), (C + Vector((0, -.12, 1.35)), C + Vector((-.06, 0, 0))), lens=50)
S.shot(cam, t5, t6, ((1.6, 2.5, 26), (1.8, 9.8, 0)), ((1.9, 4.5, 23), (2.2, 11.5, 0)), lens=33)
S.shot(cam, t6, t6 + .92, ((-3.3, -3.2, 1.0), (.0, -.5, .85)), ((-2.7, -2.7, .8), (.1, .0, .75)), lens=36)
S.shot(cam, t6 + .92, DUR, (lambda t: Vector((3.2, -1.6, 1.0)).lerp(Vector((4.6, 11.5, 2.2)), S.smooth((t - t6 - .92) / 1.15)), lambda t: good(t - t6 - .78)), lens=38)
S.cli(DUR, D)
