"""How to hit a knuckleball free kick. python scene.py --previs | --stills 0,1.2 | --frames   (needs STUDIO = the studio-3d scripts folder)"""
import sys, os, math
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.environ['STUDIO']); sys.path.insert(1, D); sys.path.insert(2, os.path.join(D, '..', 'h14_resolution_3d')); sys.path.insert(3, os.path.join(D, '..', 'h12_keepy_uppies_3d'))
from props14 import *
from props12 import XLeg, laces
from make import at, length
DUR = length(D); T = lambda p, n=0: round(at(D, p, n) * 30) / 30; F = lambda t: round(t * 30)
t_fool, t_norm, t_hard, t_air, t_left, t_right, t_whole, t_hit, t_lace, t_ank, t_stop, t_no, t_loop = [T(x) for x in ('The free kick', 'A normal', 'This one', 'So the air', 'left, then', 'right, by', 'by about a', 'Hit just', 'with your laces', 'Keep your', 'Then stop', 'No spin', "And that's")]
S.new(); S.day(); S.scene.view_settings.exposure = .15; S.pitch(goal_y=20); _old = set(bpy.data.objects); S.crowd_wall(29, width=130, rows=11)
for o in set(bpy.data.objects) - _old:                                        # quieter stand, so a white ball stands out in front of it
    if o.type == 'MESH' and 'Col' in o.data.attributes:
        a = o.data.attributes['Col']; n = len(a.data); c = np.empty(n * 4, np.float32); a.data.foreach_get('color', c); c = c.reshape(-1, 4); g = c[:, :3].mean(1, keepdims=True); c[:, :3] = (g * .55 + c[:, :3] * .45) * np.array([.16, .22, .42]); a.data.foreach_set('color', c.ravel())
B0 = V((0, 0, .11)); base, ta = S.aim_flight(B0, (1.55, 20, 1.75), 24.5)
def zig(q):                                                                    # sideways push: left, then right; about a ball each way
    u = max(0, min(1, q / ta)); return .24 * math.sin(2 * math.pi * 1.25 * u) * u ** .5 * -1
def knuck(q):
    q = max(0, q); te = ta + .07
    if q < te: return base(q) + V((zig(q), 0, .05 * math.sin(q * 19) * min(1, q * 3)))
    p = base(te) + V((zig(te), 0, 0)); u = q - te; return V((p.x, p.y + .12 * math.sin(min(u * 9, math.pi)), max(.11, p.z - 4.9 * u * u)))
CURL, tc = S.aim_flight(B0, (2.75, 20, 2.0), 25, (0, 0, 62), side_guess=8)
K = Human('kit', shirt=(.90, .45, .01), shorts=(.02, .035, .12), socks=(.90, .45, .01), hair=(.05, .025, .012), skin=(.36, .18, .10), shoes=(.92, .92, .95)); tidy_shorts(K); laces(K)
W_ = [Human('kit', name=f'w{i}', shirt=(.02, .10, .55), shorts=(.85, .85, .88), socks=(.02, .10, .55), skin=sk, hair=hr, height=h) for i, (sk, hr, h) in enumerate((((.60, .30, .185), (.05, .025, .012), 1.80), ((.30, .15, .09), (.015, .01, .008), 1.86), ((.48, .24, .14), (.03, .015, .01), 1.77)))]
GK = Human('kit', name='gk', shirt=(.10, .62, .12), shorts=(.02, .02, .025), socks=(.10, .62, .12), skin=(.56, .29, .18), hair=(.16, .08, .03), height=1.88)
for w in (*W_, GK): tidy_shorts(w)
# ---- the kick: laces through the ball, then the leg stops
SHORT = [KICK[0], KICK[1], KICK[2], (0, dict(KICK[3][1], footR=-44)), (.10, dict(lean=14, twist=-8, thighR=(33, 2), kneeR=16, footR=-44, thighL=(-6, 2), kneeL=20, armL=(-20, 62), elbowL=24, armR=(12, 36), elbowR=30, head=(16, 4))), (.75, dict(lean=12, twist=-8, thighR=(30, 2), kneeR=24, footR=-40, thighL=(-6, 2), kneeL=18, armL=(-14, 52), elbowL=26, armR=(10, 32), elbowR=30, head=(12, 4)))]
HK = .06; strike(K, B0, HK, 0, t_fool - 1 / 30, moves=SHORT, run_dir=22)
h2 = t_ank - .28; RT = .10; strike(K, B0, h2, t_hit, t_ank - 1 / 30, moves=SHORT, run_dir=22, slow=lambda t: h2 + (t - h2) * RT if t >= t_lace else h2 - 1.3)
h3 = t_stop + .42; strike(K, B0, h3, t_stop, t_no - 1 / 30, moves=SHORT, run_dir=22, slow=lambda t: t if t < h3 - .05 else h3 - .05 + (t - h3 + .05) * .35)
strike(K, B0, DUR + HK, t_loop, DUR + .1, moves=SHORT, run_dir=22)
arr1 = ta + .02; F0 = t_fool + 1.35; SL = .55                                  # slow the save down: ball reaches the line at F0
def fool_q(t): return ta + (t - F0) * SL
N0 = t_no + .32
def bp(t):
    """ball position, rotation"""
    sl = lambda q: (q * .5, 0, q * .2)
    if t < t_fool: return knuck(t - HK), sl(max(0, t - HK))
    if t < t_norm: return knuck(fool_q(t)), sl(fool_q(t))
    if t < t_hard: q = tc * max(0, min(1, (t - t_norm - .15) / 2.1)); return CURL(q), (0, 0, q * 62)
    if t < t_hit: return C, (.3, 0, .2)
    if t < t_ank: q = max(0, (t - h2) * RT); return knuck(q), sl(q)
    if t < t_stop: return V((0, -60, 1)), (0, 0, 0)
    if t < t_no: q = max(0, t - h3 if t < h3 - .05 else (t - h3) * .35); return knuck(q), sl(q)
    if t < t_loop: return knuck(ta + (t - N0)), sl(ta)
    return B0, (0, 0, 0)
C = V((0, 70, 14)); BL = S.football()
def shove(t):                                                                  # studio: sideways place of the ball, in metres
    a = -.11 * ease((t - t_left + .05) / .30); b = .22 * ease((t - t_right + .05) / .35); return (a + b) if t < t_whole - .02 else .11
for f in range(F(DUR) + 2):
    t = f / 30; p, r_ = bp(t); big = 2.3 if t_norm <= t < t_hard else 1
    if t_air <= t < t_hit: p = C + V((shove(t), .015 * math.sin(t * 9), 0))
    BL.location = p; BL.rotation_euler = r_; BL.scale = (big,) * 3
    for n in ('location', 'rotation_euler', 'scale'): BL.keyframe_insert(n, frame=f)
# ---- wall and keeper
for i, h in enumerate(W_):
    for f in range(F(DUR) + 2):
        t = f / 30; g = dict(idle(t, i * 2), armL=(24, -9, 0), armR=(24, -9, 0), elbowL=52, elbowR=52); kt = HK if t < t_fool else 99 if t < t_stop else h3 if t < t_no else 99; u = t - kt - .16; J_ = max(0, .34 * (1 - ((u - .26) / .26) ** 2)) if 0 < u < .52 else 0; g['kneeL'] = g['kneeR'] = 14 if J_ else 4; g['head'] = (-6, 0)
        h.pose(g, at=(-.85 + i * .52, 9.15), z=J_, frame=f)
READY = dict(lean=24, thighL=(34, 16), thighR=(34, 16), kneeL=48, kneeR=48, footL=0, footR=0, armL=(38, 42), armR=(38, 42), elbowL=50, elbowR=50, head=(-22, 0))
WRONG = dict(lean=16, side=-26, thighL=(20, 34), thighR=(30, 26), kneeL=18, kneeR=62, footL=-10, armL=(96, 60), armR=(70, 104), elbowL=20, elbowR=12, head=(-10, -16), jaw=.3)
LATE = dict(lean=4, side=-8, thighL=(12, 22), thighR=(22, 20), kneeL=14, kneeR=34, armL=(150, 54), armR=(50, 70), elbowL=22, elbowR=30, head=(-14, 48), jaw=.7)
SADK = dict(lean=30, thighL=(8, 9), thighR=(8, 9), kneeL=14, kneeR=14, armL=(34, 6), armR=(34, 6), elbowL=20, elbowR=20, head=(26, 0))
LOST = dict(lean=-4, thighL=(4, 9), thighR=(4, 9), kneeL=8, kneeR=8, armL=(142, 34, 0), armR=(142, 34, 0), elbowL=118, elbowR=118, head=(-4, 0), jaw=.5)
for f in range(F(DUR) + 2):
    t = f / 30
    if t < t_fool: u = t - HK - ta * .62; g = mix(READY, WRONG, ease(u / .22)); x = .35 - .55 * ease(u / .3)
    elif t < t_norm: u = (t - F0) * SL; g = mix(READY, WRONG, ease((u + .34) / .20)); g = mix(g, LATE, ease((u + .06) / .16)); x = .35 - .70 * ease((u + .34) / .26)
    elif t < t_no: g = READY; x = .35
    elif t < t_loop: g = mix(LATE, LOST, ease((t - N0 - .10) / .45)); x = -.35
    else: g = READY; x = .35
    GK.pose(g, at=(x, 19.3), frame=f)
# ---- overhead: the normal one bends one smooth way
path = [CURL(tc * i / 60) for i in range(61)]; V0 = (CURL(.02) - CURL(0)) / .02; line = [B0 + V((V0.x, V0.y, 0)) * (path[-1].y / V0.y) * i / 60 for i in range(61)]
def trail(name, P_, col, w, z): return S.tube(name, [(p.x, p.y, z) for p in P_], w, S.mat(name, col, rough=.6, emit=1.1))
tr = trail('curve', path, (1, .55, 0), .10, .32); sl_ = trail('straight', line, (.85, .88, .95), .05, .29)
for o, a, b in ((tr, t_norm + .15, t_norm + 2.25), (sl_, t_norm + .05, t_norm + .7)): m = o.modifiers.new('b', 'BUILD'); m.frame_start = F(a); m.frame_duration = F(b - a)
# ---- studio: air sliding round a ball that is not spinning (seen from above, ball flying up the screen)
dm = S.ball('dome', 1, S.mat('domem', (.012, .055, .11), rough=1, emit=.75), C, (7, 7, 7), 40); dm.visible_shadow = False; am = S.mat('air', (.30, .75, 1), rough=.4, emit=1.3); air = []
sl2 = [S.area(C + V((-1.2, -1.2, 1.9)), C, .7, 95, (1, .95, .88)), S.area(C + V((1.5, 1.2, .8)), C, .6, 55, (.6, .82, 1))]
lanes = (-.44, -.34, -.25, -.16, .16, .25, .34, .44); NP = 5
for j, x0 in enumerate(lanes):
    for q in range(NP): air.append((S.ball('puff', .010, am, n=8), x0, (q + j * .37) / NP))
def stream(x0, u, k):
    """u 1 = ahead of the ball, -1 = behind. k = -1..1, which side the wake is thrown to"""
    s = math.copysign(1, x0); w = 1 / (1 + math.exp((u + .02) / .055)); b = math.exp(-(u / .22) ** 2); near = .16 / abs(x0); return x0 + s * .062 * b * near + w * k * .20 * min(1, max(0, (-u + .05) * 2.2)) * (.45 + .55 * near) + w * .03 * math.sin(u * 16 + x0 * 9) * near
def side_k(t):                                                                 # the wake goes the opposite way to the push
    if t < t_hit and t >= t_air: return ease((t - t_left + .12) / .25) - 2 * ease((t - t_right + .12) / .28)
    return .35 * math.sin((t - t_hard) * 7)
for f in range(F(t_hard) - 1, F(t_whole) + 1):
    t = f / 30; k = side_k(t); bx = shove(t) if t >= t_air else 0
    for o, x0, ph in air:
        u = 1 - 2 * (((t - t_hard) * .9 + ph) % 1); a, b = stream(x0, u, k), stream(x0, u - .02, k); o.location = C + V((bx + a, u * .75, 0)); o.rotation_euler = (0, 0, math.atan2(-.015, b - a)); e = min(1, (1 - abs(u)) * 5); o.scale = (6 * e + .001, .55 * e + .001, .55 * e + .001)
        for c in ('location', 'rotation_euler', 'scale'): o.keyframe_insert(c, frame=f)
ym = S.mat('yellow', (1, .55, .0), rough=.4, emit=1.0); AR = S.link(bpy.data.objects.new('arrow', None)); q = S.box('shaft', (.17, .045, .02), (.085, 0, 0), ym, .006); q.parent = AR; q = S.obj('tip', [(.17, -.055, -.01), (.17, .055, -.01), (.27, 0, -.01), (.17, -.055, .01), (.17, .055, .01), (.27, 0, .01)], [(0, 2, 1), (3, 4, 5), (0, 1, 4), (0, 4, 3), (1, 2, 5), (1, 5, 4), (2, 0, 3), (2, 3, 5)], ym, AR, smooth=False)
for f in range(F(t_left) - 2, F(t_whole) + 1):
    t = f / 30; R_ = t >= t_right - .06; g = S.smooth((t - (t_right if R_ else t_left) + .06) / .18); sg = 1 if R_ else -1; AR.location = C + V((shove(t) - sg * (.40 - .02 * math.sin(f * .5)), 0, .05)); AR.rotation_euler = (0, 0, 0 if R_ else math.pi); AR.scale = (g * .85 + .001,) * 3
    for n in ('location', 'rotation_euler', 'scale'): AR.keyframe_insert(n, frame=f)
# one whole ball sideways: where it was heading, and where it is
gm = ghost_mat((.55, .78, 1)); gb = S.ball('ghostball', .11, gm, C + V((-.11, 0, 0)), n=40); gb.visible_shadow = False
mk = [S.tube('rule', [C + V((x0, y0, .0)), C + V(((x0 + x1) / 2, (y0 + y1) / 2, .0)), C + V((x1, y1, .0))], .0045, ym) for x0, y0, x1, y1 in ((-.11, .17, .11, .17), (-.11, .13, -.11, .21), (.11, .13, .11, .21))]
# ---- where to hit: just below the middle, seen from behind the ball
dv = V((0, -.985, -.17)).normalized(); spot = S.ball('spot', .016, S.mat('spot', (.95, .03, .03), rough=.3, emit=1.6), B0 + dv * .110, (1, .35, 1)); ring = S.ball('ring', 1, S.mat('spotr', (1, .55, 0), rough=.3, emit=1.4), n=8); bpy.data.objects.remove(ring)
# ---- see-through foot with the ankle locked
XP = V((0, -60, 14)); X = XLeg(XP + V((0, 0, .42)), 0); xdm = S.ball('xdome', 1, S.mat('domem', None), XP + V((0, 0, .7)), (6, 6, 6), 40); xdm.visible_shadow = False; xl = [S.area(XP + V((-1.3, -1.6, 2.0)), XP + V((.1, 0, .75)), .8, 60, (1, .95, .88)), S.area(XP + V((1.6, 1.1, 1.2)), XP + V((.1, 0, .7)), .7, 45, (.6, .82, 1))]
for f in range(F(t_ank) - 1, F(t_stop) + 2):
    t = f / 30; k = ease((t - t_ank - .28) / .22); wb = (1 - k); X.set(f, tilt=wb * 15 * math.sin((t - t_ank) * 17), toes=-26 - 8 * k + wb * 10 * math.sin((t - t_ank) * 12), tight=int(t > t_ank + .40), t=t)
# ---- who is on screen when
def vis(L_, sp):
    for o in L_: S.visible(o, sp, DUR)
vis([tr, sl_], [(t_norm, t_hard)]); vis([dm, *sl2], [(t_hard, t_hit)]); vis([o for o, *_ in air], [(t_hard, t_whole)]); vis([AR], [(t_left - .06, t_whole)]); vis([gb, *mk], [(t_whole, t_hit)]); vis([spot], [(t_hit, t_lace + .12)]); vis([xdm, *xl], [(t_ank, t_stop)])
XH = [(o, o.animation_data) for o in X.O]
for o in X.O:
    tendon = any(o is c[0] for c in X.C)
    if not tendon: S.visible(o, [(t_ank, t_stop)], DUR)
    else:
        for f in (0, F(t_ank) - 2, F(t_stop)): o.hide_render = True; o.keyframe_insert('hide_render', frame=f)
S.visible(K.root, [(0, t_fool), (t_lace, t_ank), (t_stop, t_no), (t_loop, DUR + 1)], DUR); S.visible(BL, [(0, t_ank), (t_stop, DUR + 1)], DUR)
for w in W_: S.visible(w.root, [(0, t_fool), (t_norm, t_hard), (t_stop, t_no), (t_loop, DUR + 1)], DUR)
# ---- cameras
S.area((2.0, -1.8, 1.3), (0, 0, .2), 1.0, 45, (1, .95, .88))
cam = S.camera(45); r = lambda *p: V(p); c_ = lambda *p: C + V(p); x_ = lambda *p: XP + V(p)
P0, A0 = r(-1.05, -3.45, .85), r(-.08, .6, .84)
def fly(t):
    k = ease((t - .06) / 1.10); p = P0.lerp(r(-2.3, 2.0, 1.9), min(1, k * 2)) if k < .5 else r(-2.3, 2.0, 1.9).lerp(r(-.1, 13.2, 2.3), 2 * k - 1); a = P0.lerp(r(-2.6, 3.4, 3.3), k).lerp(r(-.1, 13.2, 2.75), k); return a
def look(t): b_ = knuck(t - HK); return A0.lerp(b_.lerp(r(.75, 20, 1.45), .35), ease((t - .02) / .30))
S.shot(cam, 0, t_fool, (fly, look), lens=31)
S.shot(cam, t_fool, t_norm, (r(.75, 14.4, 1.20), r(.38, 19.3, 1.22)), (r(.60, 15.0, 1.20), r(.38, 19.3, 1.22)), lens=33)
S.shot(cam, t_norm, t_hard, ((1.2, 1.0, 25), (1.45, 9.9, 0)), ((1.4, 3.0, 24), (1.5, 10.4, 0)), lens=31)
S.shot(cam, t_hard, t_air, (c_(.42, -.95, .40), c_(0, 0, 0)), (c_(.20, -.78, .55), c_(0, 0, 0)), lens=34)
S.shot(cam, t_air, t_whole, (c_(0, -.42, 1.75), c_(0, -.02, 0)), (c_(0, -.22, 1.70), c_(0, -.02, 0)), lens=36)
S.shot(cam, t_whole, t_hit, (c_(0, -.62, 1.02), c_(0, .02, 0)), (c_(0, -.50, .92), c_(0, .02, 0)), lens=36)
S.shot(cam, t_hit, t_lace, ((.12, -1.05, .30), (0, 0, .11)), ((.05, -.72, .20), (0, 0, .11)), lens=40)
S.shot(cam, t_lace, t_ank, ((1.02, -.78, .30), (-.02, -.12, .20)), ((.92, -.62, .26), (-.02, -.04, .19)), lens=36)
S.shot(cam, t_ank, t_stop, (x_(1.72, -.96, .95), x_(.105, -.02, .54)), (x_(1.56, -.96, .88), x_(.105, -.03, .53)), lens=40)
S.shot(cam, t_stop, t_no, ((-3.7, -.7, .95), (.0, -.10, 1.20)), ((-3.2, -.1, .85), (.0, .10, 1.10)), lens=33)
S.shot(cam, t_no, t_loop, ((-1.5, 15.7, 1.35), (.45, 19.6, 1.25)), ((-1.1, 16.4, 1.35), (.30, 19.5, 1.22)), lens=31)
S.shot(cam, t_loop, DUR, (r(-1.25, -4.7, 1.05), r(-.15, .3, .94)), (P0, A0), lens=31)
import json; json.dump({k: v for k, v in globals().items() if k.startswith(('t_', 'h2', 'h3', 'F0', 'N0')) and isinstance(v, (int, float))} | dict(dur=DUR, ta=ta), open(D + '/times.json', 'w'))
S.cli(DUR, D)
