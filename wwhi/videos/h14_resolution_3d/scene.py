"""How to keep your New Year's resolution. python scene.py --previs | --stills 0,1.2 | --frames   (needs STUDIO = the studio-3d scripts folder)"""
import sys, os, math
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.environ['STUDIO']); sys.path.insert(1, D)
from props14 import *
from make import at, length
DUR = length(D); T = lambda p, n=0: round(at(D, p, n) * 30) / 30; F = lambda t: round(t * 30)
t_big, t_quit, t_hab, t_path, t_once, t_spr, t_ev, t_brain, t_tiny, t_two, t_teeth, t_avg, t_miss, t_still, t_loop = [T(x) for x in ("Don't start", "or you'll", 'Because a', 'like a path', 'Walk it once', 'and it springs', 'Walk it every', 'Your brain', 'So start', 'Two press-ups', 'brush your', 'On average', 'Miss one', "The path's", "And that's")]
t_quit += 6 / 30; S.new(); S.scene.view_settings.exposure = .70; S.sky((.05, .20, .60), (.72, .70, .66), .85); SUN = S.sun(44, -112, 5.0, (1, .90, .74), 1.5)
RF = V((300, 0, 0)); BA = V((-300, 0, 0)); BR_ = V((0, 400, 0)); CA = V((300, 200, 1.5)); H = Human('kit', name='you', shirt=(.80, .36, .015), shorts=(.018, .045, .16), socks=(.85, .85, .85), hair=(.045, .022, .012), skin=(.42, .21, .12), shoes=(.85, .85, .86)); tidy_shorts(H); pronate(H)
night = [(0, t_quit), (t_loop, DUR + 1)]; isn = lambda t: any(a <= t < b for a, b in night)
bg = S._bg().inputs[1]
for a in sorted({0, *[F(x) for s in night for x in s], F(t_quit), F(t_hab), F(t_brain), F(t_tiny), F(t_two), F(t_miss), F(t_still)}):
    t = a / 30 + .001; ins = t_brain <= t < t_tiny; cal = t_quit <= t < t_hab or t_miss <= t < t_still; bath = t_two <= t < t_miss; tin = t_tiny <= t < t_two
    bg.default_value = .05 if isn(t) else .10 if ins else .45 if cal or bath or tin else .85; bg.keyframe_insert('default_value', frame=a); SUN.data.energy = .12 if isn(t) else 0 if ins or bath else 2.5 if cal or tin else 5.; SUN.data.keyframe_insert('energy', frame=a); SUN.rotation_euler.z = R(-62 if t >= t_still else -112); SUN.keyframe_insert('rotation_euler', frame=a)
for act in (S.scene.world.node_tree.animation_data.action, SUN.data.animation_data.action, SUN.animation_data.action):
    for c in ([fc for l in act.layers for st in l.strips for cb in st.channelbags for fc in cb.fcurves] if hasattr(act, 'layers') else act.fcurves): [setattr(k, 'interpolation', 'CONSTANT') for k in c.keyframe_points]
# ---- rooftop, fireworks, barbell far too heavy
ro = rooftop(RF); nd = S.ball('nightdome', 1, S.mat('nightd', (.006, .012, .045), rough=1, emit=.9), RF + V((0, 0, -5)), (75, 75, 75), 40); nd.visible_shadow = False
rl = [S.area(RF + V((-2.6, -3.6, 3.4)), RF + V((0, 0, 1.2)), 1.4, 260, (1, .93, .84)), S.area(RF + V((2.8, 2.6, 3.0)), RF + V((0, 0, 1.3)), 1.0, 260, (.55, .72, 1))]
FW = [Firework(RF + V(p), t0, c, r, 84, i) for i, (p, t0, c, r) in enumerate((((-3.6, 26, 11), -.25, (1, .30, .05), 5.6), ((4.6, 30, 14.5), .15, (.15, .55, 1), 6.2), ((.6, 33, 23.5), .40, (1, .75, .12), 6.8), ((-5.2, 32, 21), .95, (.75, .25, 1), 5.4), ((5.4, 27, 9.5), 1.25, (1, .12, .35), 4.8), ((-5, 30, 14), 1.75, (.2, 1, .35), 5.6), ((1.5, 30, 12), 2.3, (1, .5, .1), 5.6), ((-3.6, 26, 11), DUR - .25, (1, .30, .05), 5.6), ((4.6, 30, 14.5), DUR - 1.45, (.15, .55, 1), 6.2), ((.6, 33, 23.5), DUR - 1.35, (1, .75, .12), 6.8)))]
BB = Barbell(); GR = .36
UP = dict(lean=-3, head=(-10, 0), thighL=(6, 13), thighR=(6, 13), kneeL=14, kneeR=14, footL=6, footR=6, armL=(174, 26), armR=(174, 26), elbowL=6, elbowR=6, handL=-45, handR=-45)
def wob(t, a=1): return mix(UP, dict(UP, kneeL=14 + 14 * a, kneeR=14 + 9 * a, thighL=(6 + 9 * a, 13), thighR=(6 + 6 * a, 13), side=5 * a * math.sin(t * 7), lean=-3 + 3 * a * math.sin(t * 5.1), elbowL=6 + 10 * a, elbowR=6 + 10 * a), 1)
LOW = dict(lean=42, head=(-6, 0), thighL=(74, 14), thighR=(74, 14), kneeL=78, kneeR=78, footL=6, footR=6, armL=(40, 14), armR=(40, 14), elbowL=40, elbowR=40)
def palm(): a, b = H.world('handL', 0).lerp(H.world('handL', 1), .45), H.world('handR', 0).lerp(H.world('handR', 1), .45); return a, b
t_drop = t_big + .10
H.pose(**dict(pose=wob(t_drop), at=(RF.x, 0))); a_, b_ = palm(); M0 = (a_ + b_) / 2 + V((0, 0, .03)); BAL = S.ballistic(M0, (0, -1.35, -.2)); tl = next(i / 200 for i in range(400) if BAL(i / 200).z < BB.r + .015)
def bar_free(u):
    if u < tl: return BAL(u)
    q = u - tl; p = BAL(tl); T1 = .22; z = 4 * .07 * (q / T1) * (1 - q / T1) if q < T1 else 0; return V((p.x, p.y - .9 * (1 - math.exp(-q * 2.2)) / 1.5, BB.r + .015 + z))
def lifter(t):
    if t < t_drop: return dict(pose=wob(t, .5 + .5 * min(1, t / 1.6)), at=(RF.x, 0))
    if t < t_quit: u = t - t_drop; return dict(pose=mix(wob(t_drop), LOW, ease(u / .75)), at=(RF.x, .28 * ease(u / .7)))
    k = ease((t - t_loop) / (DUR - t_loop)); q = mix(dict(LOW, armL=(60, 26), armR=(60, 26), elbowL=70, elbowR=70), UP, .60 + .40 * k); return dict(pose=mix(q, wob(0, .5), k), at=(RF.x, 0))
# ---- meadow
MD = Meadow(); WS = 1.45; PASS = (t_brain - t_ev) / 4
def walk(y0, t, ta, v=1.45): d = (t - ta) * v; g = gait(d / stride_len(v) + .1, v); return dict(pose=g, at=(0, y0 - d))
def stroll(t):
    if t < t_path: return dict(pose=dict(idle(t), head=(8, -6 + 12 * math.sin(t * 2))), at=(0, 3.0))
    if t < t_once: return walk(1.6, t, t_path, 1.6)
    if t < t_ev: return walk(1.9, t, t_once)
    if t < t_brain: i = min(3, int((t - t_ev) / PASS)); return walk((.4, -1.2, .6, -.6)[i], t, t_ev + i * PASS, 1.9)
    return walk(-.6, t, t_still, 1.5)
def worn(t): return (min(3, int((t - t_ev) / PASS)) + 1) / 4 if t < t_brain else 1
def grass(t):
    if t < t_path: return lambda y: (0, 1)
    if t < t_once: return lambda y: (1, .07)                                     # what a habit looks like when it is finished: a clear path
    if t < t_ev:
        y0 = stroll(t)['at'][1]; rise = ease((t - t_spr) / .55); wv = .10 * math.exp(-max(0, t - t_spr - .45) * 5) * math.sin((t - t_spr) * 16) if t > t_spr + .45 else 0
        return lambda y: (max(0, ease((y - y0 + .34) / .42) * (1 - rise * (y > y0 + .55)) + wv * (y > y0 + .55)), 1)
    k = worn(t); return lambda y: (min(1, .35 + k * .75), 1 - .93 * k ** .9)
# ---- bathroom: press-ups and teeth
ba = bathroom(BA); FL = .024
fe = [('foot' + s, n, (BA.x + x, y, z + FL)) for s, x in (('L', .10), ('R', -.10)) for n, y, z in ((0, .985, .150), (1, .915, .020))]
def hands(y=-.30): return [('hand' + s, n, (BA.x + x + dx, y + dy, z + FL)) for s, x in (('L', .29), ('R', -.29)) for n, dx, dy, z in ((0, 0, 0, .048), (1, 0, -.165, .020))]
base = dict(pitch=70, pronL=85, pronR=85, lean=0, head=(-28, 0), thighL=(0, 0), thighR=(0, 0), kneeL=2, kneeR=2, footL=10, footR=10, armL=(70, 12), armR=(70, 12), elbowL=6, elbowR=6, handL=-70, handR=-70)
free = [(k + s, i) for s in 'LR' for k, i in (('thigh', 0), ('foot', None), ('arm', 0), ('arm', 1), ('elbow', None), ('hand', None), ('pron', None))] + [('pitch', None)]
def fix(b, y, l):
    def sv(h): return solve(h, b, [(n, e, (p[0] - BA.x, p[1], p[2])) for n, e, p in fe + hands()], free, y, l)
    return sv(H)
PU = fix(base, .205, -.50); PD = fix(dict(base, pitch=86, elbowL=95, elbowR=95, armL=(20, 38), armR=(20, 38), handL=-75, handR=-75), .16, -.72); print('press-up miss cm', round(PU[3], 1), round(PD[3], 1), flush=True)
PT = []
for i in range(9): k = i / 8; m = mix(PU[0], PD[0], k); PT.append(solve(H, m, [(n, e, (p[0] - BA.x, p[1], p[2])) for n, e, p in fe + hands()], free, PU[1][1] + (PD[1][1] - PU[1][1]) * k, PU[2] + (PD[2] - PU[2]) * k)[:3])
def press(k): q = max(0, min(1, k)) * 8; i = min(7, int(q)); a, b = PT[i], PT[i + 1]; j = q - i; return dict(pose=mix(a[0], b[0], j), at=(BA.x, a[1][1] + (b[1][1] - a[1][1]) * j), lift=a[2] + (b[2] - a[2]) * j + .024)
TE = dict(lean=4, head=(6, 0), jaw=.35, thighL=(0, 5), thighR=(0, 5), kneeL=4, kneeR=4, footL=0, footR=0, armL=(4, 9), elbowL=16, armR=(48, 30, 30), elbowR=128, handR=0)
H.pose(TE, at=(0, 0)); MOUTH = lambda: Matrix.LocRotScale(H.root.location, H.root.rotation_euler, H.root.scale) @ H._M['head'] @ V((0, -.107, 1.640))
def reach(b, tgt, keys=(('armR', 0), ('armR', 1), ('armR', 2), ('elbowR', None)), at_=(0, 0)):
    """turn the arm until the palm is at tgt(mouth)"""
    x = np.zeros(len(keys)); mk = lambda x: {**b, **{k: (tuple(v + (x[[i for i, q in enumerate(keys) if q == (k, j)][0]] if (k, j) in keys else 0) for j, v in enumerate(b[k])) if hasattr(b[k], '__len__') else b[k] + x[[i for i, q in enumerate(keys) if q[0] == k][0]]) for k in {q[0] for q in keys}}}
    def e(x): H.pose(mk(x), at=at_); p = H.world('handR', 0).lerp(H.world('handR', 1), .55); return np.array([*((p - tgt(MOUTH())) * 100), *(x * .02)])
    for _ in range(40): r0 = e(x); Jm = np.stack([(e(x + np.eye(len(x))[i]) - r0) for i in range(len(x))], 1); x = x + np.clip(np.linalg.solve(Jm.T @ Jm + .02 * np.eye(len(x)), -Jm.T @ r0), -12, 12)
    return mk(x), float(np.abs(e(x)[:3]).max())
TT = [reach(TE, lambda m, d=d: m + V((-.135 + d, -.055, -.022))) for d in (-.018, .018)]; print('brush hand miss cm', [round(q[1], 1) for q in TT], flush=True)
BRU = brush(); foam = S.ball('foam', .011, S.mat('foam', (.95, .97, .98), rough=.6, bump=.6, bscale=300), sc=(1.6, .6, .8), n=14)
DB = Days(BA + V((-1.50, -.55, .72)), 90, .92)
def who(t):
    if isn(t): return lifter(t)
    if t_hab <= t < t_brain or t_still <= t < t_loop: return stroll(t)
    if t_two <= t < t_teeth: return press(.5 - .5 * math.cos((t - t_two) / (t_teeth - t_two) * 4 * math.pi))
    if t_teeth <= t < t_avg: a = mix(TT[0][0], TT[1][0], .5 + .5 * math.sin(t * 24)); a['jaw'] = .35; return dict(pose=a, at=(BA.x, 0))
    if t_avg <= t < t_miss: return press(.5 - .5 * math.cos((t - t_avg) / .42 * 2 * math.pi)) if t < t_avg + 1.68 else press(0)
    return dict(pose={}, at=(0, 300))
BN = Brain(BR_); print('brain at', BN.ctr[:], flush=True)
for f in range(F(DUR) + 2):
    t = f / 30; g = who(t); H.pose(frame=f, **g)
    if isn(t):
        a, b = palm(); m = (a + b) / 2 + V((0, 0, .03))
        if t < t_drop or t >= t_loop: BB.at(m, f, (0, -math.degrees(math.atan2(a.z - b.z, a.x - b.x)), 0))
        else: BB.at(bar_free(t - t_drop), f, ((t - t_drop) * 60, 0, 0))
        [w.frame(t, f) for w in FW]
    if t_hab <= t < t_brain or t_still <= t < t_loop: MD.frame(f, grass(t))
    if t_teeth <= t < t_avg:
        p = H.world('handR', 0).lerp(H.world('handR', 1), .55); q = MOUTH() + V((-.014 + .018 * math.sin(t * 24), -.010, -.004)); d = (p + V((.0, .0, .015)) - q); BRU.location = q; BRU.rotation_mode = 'QUATERNION'; x = d.normalized(); y = V((0, 1, 0)); y = (y - x * y.dot(x)).normalized(); BRU.rotation_quaternion = Matrix((x, y, x.cross(y))).transposed().to_quaternion(); BRU.keyframe_insert('location', frame=f); BRU.keyframe_insert('rotation_quaternion', frame=f); foam.location = q + V((.004, .004, -.006)); foam.keyframe_insert('location', frame=f)
    if t_brain - .04 <= t < t_tiny: BN.frame(f, min(.99, max(0, (t - t_brain - .10) / 1.05)), t)
    if t_avg - .04 <= t < t_miss: n = max(1, min(66, int(1 + 65 * ease((t - t_avg) / 1.62) + .5))); DB.day(n, f, 'g' if n >= 66 else 'w')
# ---- tiny weight beside the giant one
TW = V((300, 100, 0)); tf = [S.box('gym', (30, 30, .1), TW + V((0, 0, -.05)), S.mat('gymf', (.10, .30, .36), rough=.6)), S.box('gymw', (30, .1, 14), TW + V((0, 5, 7)), S.mat('gymw', (.12, .36, .42), rough=.9))]; B2 = Barbell(); B2.at(TW + V((.30, .95, .36)), 0); tiny = Barbell(.046, 1, .115, .0125, (.95, .12, .38)); tiny.at(TW + V((-.05, -.70, .046)), 0, (0, 0, 22)); tl2 = [S.area(TW + V((-1.8, -2.6, 2.6)), TW, 1.2, 90, (1, .95, .88))]
# ---- calendars
C1 = Calendar(CA); C2 = Calendar(CA + V((0, 60, 0)))
for d in range(1, 32):
    C1.show(d, 't' if d <= 3 else 'x', [(0 if d <= 3 else t_quit + .10 + (d - 4) * .10 if d <= 6 else 99, 100)] if d <= 6 else [], DUR); C2.show(d, 't' if d != 13 else 'z', [(0, 100)], DUR)
cw = [S.box('cwall', (20, .1, 12), CA + V((0, y + .09, 0)), S.mat('cwallm', (.10, .24, .36), rough=.9)) for y in (0, 60)]; cl = [S.area(CA + V((-1.6, y - 2.4, 1.6)), CA + V((0, y, 0)), 1.2, 105, (1, .96, .92)) for y in (0, 60)]
x13, z13 = C2.cell[13]; ring = S.tube('ring', [(CA.x + x13 + .150 * math.cos(q), CA.y + 60 - .03, CA.z + z13 + .125 * math.sin(q)) for q in np.linspace(0, 6.4, 50)], .009, S.mat('ringm', (.95, .50, .02), rough=.6, emit=.2), k=8)
# ---- brain room
dm = S.ball('dome', 2.4, S.mat('dome', (.012, .030, .085), rough=1, emit=.8), BN.ctr, n=40); dm.visible_shadow = False; bl = [S.area(BN.ctr + V(a), BN.ctr, s, p, c) for a, s, p, c in (((-1.2, -1.3, .8), .8, 20, (1, .94, .86)), ((1.1, 1.0, .7), .6, 26, (.6, .82, 1)))]
# ---- who is on screen when
def vis(L_, sp):
    for o in L_: S.visible(o, sp, DUR)
vis([*ro, nd, *rl, BB.e, *[w.e for w in FW]], night); vis(MD.O, [(t_hab, t_brain), (t_still, t_loop)]); vis([*ba], [(t_two, t_miss)]); vis([BRU, foam], [(t_teeth, t_avg)]); vis([BN.h.root, dm, *bl, *[o for o in BN.O if o not in BN.T]], [(t_brain, t_tiny)])
for o in BN.T:
    for q in (0, F(t_tiny)): o.hide_render = True; o.keyframe_insert('hide_render', frame=q)
vis([*tf, B2.e, tiny.e, *tl2], [(t_tiny, t_two)]); vis([*[o for o in C1.O if 'mark' not in o], cw[0], cl[0]], [(t_quit, t_hab)]); vis([*[o for o in C2.O if 'mark' not in o], cw[1], cl[1], ring], [(t_miss, t_still)])
dead = set(DB.dead); segs = {o for G_ in DB.dig for M in G_.values() for c, o in M.items() if c != 'off'}; vis([o for o in DB.O if o not in dead and o not in segs], [(t_avg, t_miss)])
for o in segs:
    o.hide_render = True; [o.keyframe_insert('hide_render', frame=q) for q in (0, F(t_miss))]
S.visible(H.root, [(0, t_quit), (t_hab, t_brain), (t_two, t_miss), (t_still, DUR + 1)], DUR)
# ---- cameras
cam = S.camera(45); r = lambda *p: RF + V(p); b = lambda *p: BA + V(p)
S.shot(cam, 0, t_big, (r(-.50, -3.65, .60), r(.03, 0, 1.52)), (r(-.28, -3.2, .60), r(.0, 0, 1.56)), lens=27)
S.shot(cam, t_big, t_quit, (r(-3.0, -3.1, .75), r(0, -.35, 1.12)), (r(-2.8, -3.0, .62), r(0, -.45, .90)), lens=29)
S.shot(cam, t_quit, t_hab, (CA + V((-.35, -3.55, .10)), CA + V((.0, 0, -.02))), (CA + V((-.12, -3.15, .10)), CA + V((.0, 0, .0))), lens=34)
S.shot(cam, t_hab, t_path, ((-1.5, 6.6, 2.05), (.1, -1.0, .72)), ((-1.1, 6.0, 1.95), (.05, -1.0, .72)), lens=30)
S.shot(cam, t_path, t_once, lambda t: ((.42 - .30 * (t - t_path) / (t_once - t_path), stroll(t)['at'][1] + 3.1, .85 + .75 * ease((t - t_path) / (t_once - t_path))), (.02, stroll(t)['at'][1] - .6, .80)), lens=28)
S.shot(cam, t_once, t_ev, ((1.05, 4.7, 2.15), (-.02, -.2, .42)), ((.95, 4.3, 2.35), (0, -.4, .35)), lens=33)
S.shot(cam, t_ev, t_brain, ((-1.5, 4.3, 3.0), (.05, -1.7, .25)), ((-1.2, 4.0, 3.3), (.05, -1.9, .20)), lens=30)
S.shot(cam, t_brain, t_tiny, (BN.ctr + V((.50, -.38, .05)), BN.ctr + V((0, .005, -.025))), (BN.ctr + V((.33, -.19, .035)), BN.ctr + V((0, .005, -.010))), lens=42)
S.shot(cam, t_tiny, t_two, (TW + V((-.40, -2.3, .50)), TW + V((.0, 0, -.02))), (TW + V((-.22, -1.65, .36)), TW + V((-.02, 0, -.06))), lens=32)
S.shot(cam, t_two, t_teeth, (b(1.75, -2.45, .62), b(-.05, .02, .42)), (b(1.55, -2.35, .55), b(-.05, .02, .42)), lens=29)
S.shot(cam, t_teeth, t_avg, (b(-.10, -1.55, 1.62), b(-.02, 0, 1.47)), (b(-.02, -1.25, 1.62), b(-.02, 0, 1.50)), lens=38)
S.shot(cam, t_avg, t_miss, (b(2.65, -2.75, 1.25), b(-.62, -.08, .92)), (b(2.45, -2.55, 1.25), b(-.68, -.12, .96)), lens=28)
S.shot(cam, t_miss, t_still, (CA + V((.05, 58.1, .05)), CA + V((x13 * .5, 60, .05))), (CA + V((.02, 58.7, .05)), CA + V((x13 * .8, 60, .06))), lens=34)
S.shot(cam, t_still, t_loop, lambda t: ((.12, stroll(t)['at'][1] - 3.5, 1.05), (0, stroll(t)['at'][1], .88)), lens=30)
S.shot(cam, t_loop, DUR, (r(-.72, -4.0, .60), r(.05, 0, 1.46)), (r(-.51, -3.67, .60), r(.03, 0, 1.52)), lens=27)
import json; json.dump({k: v for k, v in globals().items() if (k.startswith('t_') or k == 'tl') and isinstance(v, (int, float))} | dict(dur=DUR), open(D + '/times.json', 'w'))
S.cli(DUR, D)
