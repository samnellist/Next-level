"""How to throw a ball further. python scene.py --previs | --stills 0,1.2 | --frames   (needs STUDIO = the studio-3d scripts folder)"""
import sys, os, math
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.environ['STUDIO']); sys.path.insert(1, D)
from props13 import *
from make import at, length
DUR = length(D); T = lambda p, n=0: round(at(D, p, n) * 30) / 30; F = lambda t: round(t * 30)
t_fast, t_shd, t_deg, t_not, t_plop, t_side, t_step, t_hips, t_arm, t_str, t_sling, t_snap, t_aim, t_loop = [T(x) for x in ('This is the', 'Your shoulder', '9,000', 'But not if', 'use your arm', 'So stand', 'step with', 'Turn your', 'let your', 'That stretches', 'like a', 'Then it', 'Aim up', "And that's")]; t_fly = 19 / 30
S.new(); S.scene.view_settings.exposure = .78; S.day(); beach(); [setattr(flag(-2.6, -d, str(d)), 'scale', (1.7, 1.7, 1.7)) for d in (10, 20, 30, 40, 50)]
H = pronate(Human('kit', name='thr', shirt=(.78, .07, .035), shorts=(.02, .05, .17), socks=(.85, .85, .85), hair=(.045, .022, .012), skin=(.42, .21, .12), shoes=(.85, .85, .86))); tidy_shorts(H)
TH = Thrower(H); bm = S.mat('tball', (.62, .80, .04), rough=.75, bump=.5, bscale=260); ball = S.ball('ball', BR, bm, n=28); HIDE = V((0, 300, 1))
P0 = TH.held(0); el = R(30); fl = S.flight(P0, (0, -27 * math.cos(el), 27 * math.sin(el)), m=.10, r=.036, cd=.42, dur=5)
land = next(i / 100 for i in range(500) if fl(i / 100).z < BR); print('release height', round(P0.z, 2), 'lands', round(-fl(land).y, 1), 'm after', land, 's', flush=True)
FT = {u: [TH.h.pose(**TH.g(u)) or 0, round(-min(H.soles()) * 100, 1)][1] for u in (-1, -.24, -.1, 0, .2)}; print('ground check cm', FT, flush=True)
# ---- arm-only throw: feet and hips never move
SQ = dict(lean=3, head=(2, 0), thighL=(0, 6), thighR=(0, 6), kneeL=4, kneeR=4, armL=(6, 10), elbowL=14)
AO = [(-.55, dict(SQ, armR=(20, 60, 60), elbowR=100, pronR=70)), (-.16, dict(SQ, armR=(0, 84, 118), elbowR=100, pronR=70)), (0, dict(SQ, armR=(24, 96, 62), elbowR=40, pronR=80)), (.22, dict(SQ, armR=(55, 14, 0), elbowR=20, pronR=50)), (.9, dict(SQ, armR=(6, 10, 0), elbowR=14, pronR=0))]
def aseq(u):
    if u <= AO[0][0]: return AO[0][1]
    for (a, p), (b, q) in zip(AO, AO[1:]):
        if u < b: return mix2(p, q, ease((u - a) / (b - a)))
    return AO[-1][1]
XA = V((0, 0, 0)); H.pose(aseq(0)); PA = grip(H); t_a = t_not + .62; fa = S.flight(PA, (0, -5.4, 1.6), m=.10, r=.036, cd=.42, dur=3); la = next(i / 100 for i in range(300) if fa(i / 100).z < BR); 
def plop(u):
    if u < la: return fa(u)
    q = u - la; p = fa(la); z = abs(math.sin(min(1, q / .28) * math.pi)) * .10 if q < .28 else 0; return V((p.x, p.y - 1.1 * (1 - math.exp(-q * 2.6)), BR + z))
# ---- what throw-time each moment shows
SW = lambda t: -.30 + (t - t_fast) * .22                                  # slow motion whip
def clock(t):
    if t < t_fly: return -.105 + t * .55
    if t < t_fast: return None
    if t < t_shd: return SW(t)
    if t < t_side: return None
    if t < t_step: return None
    if t < t_hips: return -.95 + (t - t_step) * .62
    if t < t_arm: return -.30 + (t - t_hips) * .17
    if t < t_str: return -.20 + (t - t_arm) * .105
    if t < t_snap: return None
    if t < t_aim: return -.16 + (t - t_snap) * (.30 if t < t_snap + .75 else .55) if t < t_snap + .75 else .065 + (t - t_snap - .75) * .8
    if t < t_loop: return None
    return -.105 - (DUR - t) * .62
def aimt(t): return (t - t_aim - .12)
def who(t):
    u = clock(t)
    if u is not None: return TH.g(u)
    if t < t_fast: return dict(TH.g(.2))
    if t_not <= t < t_side: return dict(pose=aseq(t - t_a), at=(0, 0), yaw=0)
    if t_side <= t < t_step:                                                     # turns from facing the target to side-on
        k = ease((t - t_side - .12) / .55); y, p = action(-1.6); g = mix2(dict(SQ, armL=(38, 8, 0), armR=(38, 8, 0), elbowL=95, elbowR=95), p, k); lift_ = math.sin(math.pi * k) * 26; g['thighL'] = (g['thighL'][0] + lift_, g['thighL'][1]); g['kneeL'] += lift_ * 1.6; return dict(pose=g, at=(0, 0), yaw=-90 * k)
    if t_aim <= t < t_loop: return TH.g(aimt(t) * .9)
    return dict(pose=SQ, at=(0, 200))
def bpos(t):
    u = clock(t)
    if u is not None: return grip(H) if u < 0 else fl(u)
    if t < t_fast: return fl(.25 + (t - t_fly) * 1.25)
    if t_not <= t < t_side: return grip(H) if t < t_a else plop(t - t_a)
    if t_side <= t < t_step: return grip(H)
    if t_aim <= t < t_loop: q = aimt(t); return grip(H) if q < 0 else fl(q * 2.2)
    return HIDE
X = Shoulder(); XT = Thrower(X.h, (0, 0)); LS = []
def xpose(t):
    """the arm starts slack (hand forward), is wound back until the straps are tight, then whips"""
    g = XT.g(xu(t)); a = t_shd if t < t_not else t_str; k = ease((t - a - .12) / (.62 if t < t_not else .80)); p = g['pose']
    if t < t_deg or t >= t_str: p['armR'] = (0, p['armR'][1], 15 + (p['armR'][2] - 15) * k)
    return g
def xu(t):
    if t < t_deg: return -.052
    if t < t_not: q = (t - t_deg) / (t_not - t_deg); return -.052 + .075 * (q ** 1.3)
    return -.052
for f in range(F(DUR) + 2):
    t = f / 30; g = who(t); H.pose(frame=f, **g); p = bpos(t); ball.location = p; ball.rotation_euler = (t * 9, t * 3, 0); ball.keyframe_insert('location', frame=f); ball.keyframe_insert('rotation_euler', frame=f)
    if t_shd <= t < t_not or t_str <= t < t_sling: X.h.pose(frame=f, **xpose(t)); L_ = X.frame(f); LS.append((round(t, 2), round(L_ * 100, 1)))
print('strap cm', LS[::9], flush=True)
XS = [(t_shd, t_not), (t_str, t_sling)]; S.visible(X.h.root, XS, DUR)
for o, a, b, k in X.C:
    for q in (0, F(t_not), F(t_sling)): o.hide_render = True; o.keyframe_insert('hide_render', frame=q)
S.visible(H.root, [(0, t_fly), (t_fast, t_shd), (t_not, t_str), (t_snap, DUR + 1)], DUR)
dm = S.ball('dome', 6, S.mat('dome', (.07, .012, .035), rough=1, emit=.7), (0, 0, 1), n=40); dm.visible_shadow = False; S.visible(dm, XS, DUR); xl = [S.area(a, (0, 0, 1.4), s, p, c) for a, s, p, c in (((-2.2, -2.2, 2.6), 1, 70, (1, .95, .88)), ((1.8, 1.8, 2.0), .8, 80, (.6, .82, 1)))]; [S.visible(o, XS, DUR) for o in xl]
# ---- the swept angle: a dial round the elbow of the turn, drawn as the arm whips
XT.h.pose(**XT.g(xu(t_deg + .8))); SH = X.h.world('armR', 0); EL = X.h.world('armR', 1)
# ---- slingshot
SP = V((0, 0, .55)); SG = Sling(SP); b2 = S.ball('ball2', .046, bm, n=28)
for f in range(F(t_sling) - 1, F(t_snap) + 2):
    t = f / 30; k = ease((t - t_sling) / .62); y = .06 + .52 * k + (.006 * math.sin(t * 60) if k >= 1 else 0); c = SP + V((0, y, .63 - .16 * k)); SG.set(c, f); b2.location = c + V((0, -.050, 0)); b2.keyframe_insert('location', frame=f)
for o in [o for o in S.scene.objects if o.name.startswith(('umbrella', 'towel'))]: S.visible(o, [(0, t_sling), (t_snap, DUR + 1)], DUR)   # an umbrella corner poked into the slingshot shot
for o in [*SG.O, b2]: S.visible(o, [(t_sling, t_snap)], DUR)
# ---- three angles
AR = []; cols = ((8, (.95, .10, .06)), (30, (.10, .85, .25)), (66, (.95, .10, .06))); vs = {8: 27, 30: 27, 66: 24}; res = {}
for i, (a, c) in enumerate(cols):
    f_ = S.flight(P0, (0, -vs[a] * math.cos(R(a)), vs[a] * math.sin(R(a))), m=.10, r=.036, cd=.42, dur=7); te = next(i_ / 100 for i_ in range(700) if f_(i_ / 100).z < BR); res[a] = round(-f_(te).y, 1); P = [f_(te * j / 80) for j in range(81)]; o = S.tube(f'path{a}', [(p.x + (0, 0, 0)[i], p.y, max(.06, p.z)) for p in P], .20 if a == 30 else .15, S.mat(f'path{a}', c, rough=.6, emit=.9)); o.visible_shadow = False; m = o.modifiers.new('b', 'BUILD'); m.frame_start = F(t_aim + (.75, .12, .75)[i]); m.frame_duration = (12, 22, 12)[i]; S.visible(o, [(t_aim, t_loop)], DUR); AR.append(o)
print('distance by angle', res, flush=True)
# ---- cameras
cam = S.camera(45)
S.shot(cam, 0, t_fly, ((-1.35, -2.35, 1.0), (-.06, -.25, 1.18)), ((-1.05, -2.45, 1.0), (-.03, -.42, 1.16)), lens=29)
S.shot(cam, t_fly, t_fast, lambda t: (bpos(t) + V((.22, .80, .20)), bpos(t) + V((-.05, -1.5, -.18))), lens=30)
S.shot(cam, t_fast, t_shd, ((-2.3, -1.5, 1.45), (0, -.30, 1.30)), ((-1.6, -2.2, 1.45), (0, -.45, 1.32)), lens=36)
hs = lambda t: X.h.world('armR', 0)
XT.h.pose(**XT.g(-.1)); s0 = X.h.world('armR', 0)
S.shot(cam, t_shd, t_deg, (s0 + V((-.75, -1.55, .25)), s0 + V((-.04, 0, .02))), (s0 + V((-.45, -1.25, .18)), s0 + V((-.06, 0, .04))), lens=40)
S.shot(cam, t_deg, t_not, (s0 + V((-1.35, -.55, .10)), s0 + V((-.05, -.10, .10))), (s0 + V((-1.20, -.75, .10)), s0 + V((-.05, -.20, .08))), lens=38)
S.shot(cam, t_not, t_plop, ((1.0, -3.2, 1.0), (0, 0, 1.02)), ((.85, -2.9, 1.0), (0, 0, 1.04)), lens=36)
S.shot(cam, t_plop, t_side, ((PA.x + .55, plop(3).y - 1.35, .30), (PA.x + .16, plop(3).y + 1.0, .46)), ((PA.x + .42, plop(3).y - 1.05, .24), (PA.x + .14, plop(3).y + 1.0, .36)), lens=33)
S.shot(cam, t_side, t_step, ((.35, -3.7, 1.15), (0, 0, .92)), ((.20, -3.4, 1.15), (0, 0, .94)), lens=38)
lf = TH.lockL
S.shot(cam, t_step, t_hips, ((-2.3, -2.3, .30), (0, -.30, .80)), ((-2.0, -2.5, .28), (0, -.45, .76)), lens=32)
S.shot(cam, t_hips, t_arm, ((-.35, -2.6, 1.05), (0, -.2, 1.0)), ((-.10, -2.3, 1.05), (0, -.2, 1.0)), lens=38)
S.shot(cam, t_arm, t_str, ((-1.6, 1.3, 1.65), (-.15, -.25, 1.38)), ((-1.75, .75, 1.60), (-.15, -.30, 1.40)), lens=40)
S.shot(cam, t_str, t_sling, (s0 + V((-.55, -1.30, .16)), s0 + V((-.02, 0, .0))), (s0 + V((-.35, -.92, .12)), s0 + V((.0, 0, -.01))), lens=44)
S.shot(cam, t_sling, t_snap, (SP + V((.95, -.75, .72)), SP + V((0, .16, .50))), (SP + V((1.05, -.45, .66)), SP + V((0, .24, .50))), lens=36)
S.shot(cam, t_snap, t_aim, ((-1.5, -2.5, 1.15), (0, -.35, 1.28)), ((-1.35, -2.4, 1.1), (0, -.45, 1.22)), lens=34)
S.shot(cam, t_aim, t_loop, ((16, 14, 8.5), (0, -12.4, 7.0)), ((16.5, 13.5, 9), (0, -13.4, 7.2)), lens=27)
S.shot(cam, t_loop, DUR, ((-1.70, -2.45, 1.0), (-.06, -.15, 1.16)), ((-1.38, -2.36, 1.0), (-.06, -.24, 1.18)), lens=29)
import json; json.dump({k: v for k, v in globals().items() if (k.startswith('t_') or k in ('land', 'la')) and isinstance(v, (int, float))} | dict(dur=DUR), open(D + '/times.json', 'w'))
S.cli(DUR, D)
