"""How to not quit your New Year's resolution (part 2). python scene.py --previs | --stills 0,1.2 | --frames   (needs STUDIO = the studio-3d scripts folder)"""
import sys, os, math
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.environ['STUDIO']); sys.path.insert(1, D)
from props15 import *
from make import at, length
DUR = length(D); T = lambda p, n=0: round(at(D, p, n) * 30) / 30; F = lambda t: round(t * 30)
t_fw, t_huge, t_burn, t_dont, t_show, t_only, t_sci, t_stop, t_story, t_back, t_see, t_loop = [T(x) for x in ('Motivation is', 'Huge on', 'then it burns', "So don't", 'Pick a show', 'and only watch', 'When scientists', 'Stop running', 'and the story', 'So you come', 'to see what', "And that's")]
S.new(); S.scene.view_settings.exposure = .70; S.sky((.05, .20, .60), (.72, .70, .66), .30)
RF = V((300, 0, 0)); PL = V((0, 300, 0)); H = Human('kit', name='you', shirt=(.02, .23, .62), shorts=(.018, .022, .035), socks=(.85, .85, .85), hair=(.045, .022, .012), skin=(.42, .21, .12), shoes=(.95, .32, .02)); tidy_shorts(H); pronate(H)
night = [(t_fw, t_show)]; bg = S._bg().inputs[1]
for a, v in ((0, .30), (F(t_fw), .05), (F(t_show), .30)): bg.default_value = v; bg.keyframe_insert('default_value', frame=a)
act = S.scene.world.node_tree.animation_data.action
for c in ([fc for l in act.layers for st in l.strips for cb in st.channelbags for fc in cb.fcurves] if hasattr(act, 'layers') else act.fcurves): [setattr(k, 'interpolation', 'CONSTANT') for k in c.keyframe_points]
# ---- gym
G = gym(); TR = Treadmill(); TV = Show((0, -2.0, 1.78)); VR = 2.9; STR = stride_len(VR) * .82
def runner(t, ph0=0.): ph = ph0 + t * VR / STR; g = gait(ph, VR + 1.2); return g, gait_lift(ph, VR + .8)
t_q = .62; BELT = 1.75                                                         # hook: he stops, the belt does not
SIT = dict(pitch=-24, lean=20, head=(6, 0), thighL=(90, 12), thighR=(84, 14), kneeL=50, kneeR=38, footL=0, footR=0, armL=(-48, 22), armR=(-48, 22), elbowL=12, elbowR=12, handL=-60, handR=-60)
STAND = dict(lean=8, head=(14, 0), thighL=(4, 4), thighR=(-4, 4), kneeL=10, kneeR=8, armL=(6, 12), armR=(6, 12), elbowL=30, elbowR=30)
def ground(p, z): H.pose(p); return -min(H.soles()) * H.k + z
u_e = t_q + (REAR - .02) / BELT; FD = .52
def hook(t):
    if t < t_q: g, l = runner(t); return dict(pose=g, at=(0, 0), z=DECK + l)
    if t < u_e: k = ease((t - t_q) / .22); g, l = runner(t_q); y = (t - t_q) * BELT; w = dict(STAND, armL=(6 + 40 * math.sin(t * 13), 12 + 40 * k), armR=(6 - 40 * math.sin(t * 13), 12 + 40 * k)); return dict(pose=mix(g, w, k), at=(0, y), z=DECK + l * (1 - k))
    k = min(1, (t - u_e) / FD); a = mix(STAND, dict(FALL(t), pitch=-30, thighL=(48, 12), thighR=(44, 14), head=(20, 0), jaw=.6), min(1, k * 1.8)); a = mix(a, SIT, ease((k - .45) / .55)); l0 = ground(STAND, DECK); l1 = -.985 * H.k * .96 + .145; bn = .035 * abs(math.sin(min(1, max(0, t - u_e - FD) / .22) * math.pi)); q = k * k
    return dict(pose=a if k < 1 else mix(SIT, dict(SIT, head=(16 + 4 * math.sin(t * 3), 0)), ease((t - u_e - FD) / .4)), at=(0, REAR - .02 + 1.02 * k), lift=l0 + (l1 - l0) * q + bn)
def story(t):
    """seconds of the show that have been seen; frozen while he stands still"""
    if t < t_sci: return .25 + (t - t_show) * .55
    if t < t_story: return 1.55 + (t - t_stop) / (t_story - t_stop) * .65
    if t < t_back + .35: return 2.2
    return 2.2 + (t - t_back - .35) * .75
def on(t): return t_show <= t < t_story or t >= t_back + .35
def who(t):
    if t < t_fw: return hook(t)
    if t < t_show: return look_up(t)
    if t_stop <= t < t_story: k = ease((t - t_stop - .15) / .5); g, l = runner(t); return dict(pose=mix(g, dict(STAND, head=(-6, 0)), k), at=(0, 0), z=DECK + l * (1 - k))
    if t_story <= t < t_back: k = ease((t - t_story - .12) / .25); return dict(pose=mix(dict(STAND, head=(-6, 0)), dict(lean=-6, head=(-10, 0), armL=(120, 42), armR=(120, 42), elbowL=60, elbowR=60, thighL=(4, 6), thighR=(4, 6), kneeL=8, kneeR=8), k), at=(0, 0), z=DECK)
    if t_back <= t < t_back + .35: k = ease((t - t_back) / .35); g, l = runner(t); return dict(pose=mix(dict(STAND, head=(-6, 0)), g, k), at=(0, 0), z=DECK + l * k)
    if t >= t_loop: g, l = runner(t - DUR); return dict(pose=g, at=(0, 0), z=DECK + l)
    g, l = runner(t); g['head'] = (-9, g['head'][1]); return dict(pose=g, at=(0, 0), z=DECK + l)
def look_up(t):
    up = dict(lean=-8, head=(-30, 0), armL=(4, 10), armR=(4, 10), thighL=(2, 6), thighR=(2, 6), kneeL=4, kneeR=4); ch = dict(CHEER(t), head=(-30, 0)); sad = dict(lean=14, head=(26, 0), armL=(8, 5), armR=(8, 5), elbowL=8, elbowR=8, thighL=(3, 5), thighR=(3, 5), kneeL=8, kneeR=8)
    if t < t_huge: g = up
    elif t < t_burn + .25: g = mix(up, ch, ease((t - t_huge - .08) / .22))
    else: g = mix(dict(CHEER(t_burn), head=(-30, 0)), sad, ease((t - t_burn - .25) / .75))
    return dict(pose=g, at=(RF.x, .2), yaw=0)
bd = 0.
for f in range(F(DUR) + 2):
    t = f / 30; g = who(t); H.pose(frame=f, **g); mv = VR if (t < .35 or t_show <= t < t_stop + .2 or t >= t_back + .15) else BELT if t < t_fw else 0; bd += mv / 30; TR.belt(bd, f)
    if t >= t_show - .04: TV.frame(f, story(t), on(t))
    elif f in (0,): TV.frame(f, 0, False)
# ---- the firework: up, one huge burst, then a dead stick
ro = rooftop(RF); nd = S.ball('nightdome', 1, S.mat('nightd', (.006, .012, .045), rough=1, emit=.9), RF + V((0, 0, -5)), (75, 75, 75), 40); nd.visible_shadow = False
rl = [S.area(RF + V((-2.6, -3.6, 3.4)), RF + V((0, 0, 1.2)), 1.4, 170, (1, .93, .84)), S.area(RF + V((2.8, 2.6, 3.0)), RF + V((0, 0, 1.3)), 1.0, 230, (.55, .72, 1))]
B0 = RF + V((1.05, 1.6, .7)); B1 = RF + V((.6, 24, 13.0)); RK = Rocket(); t_go = t_fw + .30
def rk(t): u = max(0, min(1, (t - t_go) / (t_huge - t_go))); return B0.lerp(B1, u ** 1.7) + V((0, 0, 3.2 * math.sin(math.pi * u ** 1.4) * .6))
BIG = Firework(B1, t_huge, (1, .52, .10), 9.5, 170, 3); B2_ = Firework(B1 + V((0, -.4, 0)), t_huge + .03, (1, .10, .20), 5.6, 90, 8)
stand_ = S.tube('tubeb', [B0 + V((0, 0, -.70)), B0 + V((0, 0, -.5)), B0 + V((0, 0, -.25))], .045, S.mat('tubem', (.25, .27, .30), rough=.5))
t_l = t_dont + .30; DS = S.link(bpy.data.objects.new('deadE', None)); ch_ = S.mat('char', (.035, .03, .028), rough=.95, bump=1, bscale=120); do = [S.tube('ds', [(0, 0, -.62), (0, 0, -.2), (0, 0, .16)], .008, S.mat('stickb', (.16, .10, .055), rough=.9)), S.sculpt('drk', lambda p: cut(smin(cap(p, (.026, 0, .02), (.026, 0, .24), .030, .030), cap(p, (.026, 0, .25), (.026, 0, .30), .030, .02), .006), ell(p, (.045, -.02, .27), (.035, .035, .05)), .006), ((-.02, .08), (-.05, .05), (-.03, .37)), .004, ch_)]
for o in do: o.parent = DS
SP_ = [S.ball('ember', .004, S.mat('emberm', (1, .30, .03), emit=14), n=8) for _ in range(9)]
for f in range(F(t_fw) - 1, F(t_show) + 2):
    t = f / 30; p, p2 = rk(t), rk(t + .02); d = (p2 - p); RK.e.location = p; RK.e.rotation_mode = 'QUATERNION'; RK.e.rotation_quaternion = d.to_track_quat('Z', 'Y') if d.length > 1e-5 else (1, 0, 0, 0); RK.e.keyframe_insert('location', frame=f); RK.e.keyframe_insert('rotation_quaternion', frame=f)
    RK.sp[0].scale = ((.6, .6, 1.5 + .6 * math.sin(t * 60)) if t > t_go - .1 else (.001,) * 3); RK.sp[0].keyframe_insert('scale', frame=f); far = 1 + (p - B0).length * .10
    for i, o in enumerate(RK.sp[1:]): q = t - .018 * (i + 1); o.location = rk(q) + V((math.sin(i * 7) * .02, 0, -.12 - i * .01)) * 1; k = far * (1 - i / 27) if q > t_go else .001; o.scale = (k,) * 3; o.keyframe_insert('location', frame=f); o.keyframe_insert('scale', frame=f)
    [w.frame(t, f) for w in (BIG, B2_)]
    q = t - t_l; z = .034 + max(0, -q) * 5.6 if q < 0 else .034 + (.13 * math.sin(min(1, q / .24) * math.pi) if q < .24 else 0); k = max(0, min(1, (q + .02) / .24)); DS.location = RF + V((.10 + .10 * k, -1.05, z)); DS.rotation_euler = (R(90 if q >= .24 else 40 + 50 * k), 0, R(58 + 8 * k)); DS.keyframe_insert('location', frame=f); DS.keyframe_insert('rotation_euler', frame=f)
    for i, o in enumerate(SP_): r_ = max(0, q); a = i * 2.4; w = .05 + .05 * (i % 3); o.location = RF + V((.14 + math.cos(a) * r_ * (.5 + w * 4), -1.05 + math.sin(a) * r_ * (.5 + w * 4), max(.004, .05 + (1.0 + w * 5) * r_ - 4.9 * r_ ** 2))); o.scale = (max(.001, 1 - r_ * 1.4),) * 3 if q > 0 else (.001,) * 3; o.keyframe_insert('location', frame=f); o.keyframe_insert('scale', frame=f)
# ---- plate stacks: 10 against 15 (51% more, rounded to whole plates)
pf = [S.box('pf', (30, 30, .1), PL + V((0, 0, -.05)), S.mat('pfm', (.05, .16, .26), rough=.55)), S.box('pw', (30, .1, 16), PL + V((0, 6, 7)), S.mat('pwm', (.05, .19, .31), rough=.9))]; pl = [S.area(PL + V((-2.6, -3.6, 3.6)), PL + V((0, 0, .8)), 1.6, 250, (1, .95, .88)), S.area(PL + V((2.8, 1.6, 2.6)), PL + V((0, 0, .8)), 1.0, 150, (.6, .8, 1))]; ST = []
t_j = T('jumped'); PH = .118
for sx, n, cs in ((-.46, 10, ((.32, .34, .37), (.20, .21, .24))), (.46, 15, ((.95, .50, .03), (.80, .05, .05)))):
    for i in range(n):
        o = disc(0, PH / 2 * .94, .33, S.mat(f'st{cs[i % 2]}', cs[i % 2], rough=.45, coat=.2)); h = disc(0, PH / 2 * 1.0, .07, S.mat('steel', None, rough=.25, metal=.9), 30); h.parent = o; o.rotation_euler = (0, R(90), R(i * 9)); o.location = PL + V((sx, 0, PH * (i + .5))); ta = t_sci + .10 + i * .055 if i < 10 else t_j + .02 + (i - 10) * .11; ST += [o, h]
        for f in range(F(t_sci) - 1, F(t_stop) + 1): u = f / 30 - ta; z = max(0, 2.6 * (1 - ((u + .22) / .22) ** 2)) if u < 0 else 0; o.location.z = PL.z + PH * (i + .5) + (z if u > -.22 else 60); o.keyframe_insert('location', index=2, frame=f)
wt = S.mat('stxt', (.95, .95, .95), emit=.5); sb = S.mat('sbd', (.02, .025, .035), rough=.6); tx = []
for x, w_ in ((-.46, 'NORMAL'), (.46, 'WITH SHOW')): tx += [S.box('sign', (.84, .04, .28), PL + V((x, -.62, .155)), sb, .015, (-14, 0, 0)), S.text(w_, .17, wt, PL + V((x, -.655, .158)), rot=(76, 0, 0))]
# ---- who is on screen when
def vis(L_, sp):
    for o in L_: S.visible(o, sp, DUR)
gs = [(0, t_fw), (t_show, t_sci), (t_stop, DUR + 1)]; vis([*G, TR.e], gs); vis([o for o in TV.fixed + TV.on] + [TV.lt], gs); vis([*ro, nd, *rl, stand_], night); vis([BIG.e, B2_.e], [(t_huge, t_dont)]); vis([RK.e, *RK.sp[1:]], [(t_fw, t_huge)]); vis([DS, *SP_], [(t_dont, t_show)]); vis([*pf, *pl, *ST[::1], *tx], [(t_sci, t_stop)])
for o in TV.on: o.keyframe_insert('hide_render', frame=0)
S.visible(H.root, [(0, t_show), (t_only, t_sci), (t_stop, t_see), (t_loop, DUR + 1)], DUR)
# ---- cameras
cam = S.camera(45); r = lambda *p: RF + V(p); tv = lambda x, y, z: V((-x, -2.0 - y, 1.78 + z)); p_ = lambda *p: PL + V(p)
S.shot(cam, 0, t_fw, ((3.55, .95, 1.10), (0, .28, .98)), ((3.65, 1.75, .85), (0, 1.22, .66)), lens=29)
S.shot(cam, t_fw, t_huge, lambda t: (r(-.75, -3.1, .75), r(.12, .2, 1.40).lerp(r(.30, 6, 4.2), ease((t - t_go - .45) / 1.1))), lens=25)
S.shot(cam, t_huge, t_burn, (r(-.35, -3.3, .50), r(.12, 3, 2.75)), (r(-.30, -3.0, .50), r(.12, 3, 2.85)), lens=25)
S.shot(cam, t_burn, t_dont, (r(-.30, -3.0, .60), r(.10, 3, 2.75)), (r(-.18, -2.5, 1.05), r(.02, 1, 1.45)), lens=27)
S.shot(cam, t_dont, t_show, (r(-.50, -3.35, .62), r(.06, -.3, .78)), (r(-.40, -3.0, .50), r(.06, -.3, .74)), lens=27)
S.shot(cam, t_show, t_only, (tv(-.30, -2.75, .10), tv(0, 0, -.03)), (tv(-.10, -2.36, .08), tv(0, 0, -.03)), lens=30)
S.shot(cam, t_only, t_sci, ((1.35, 2.75, 1.75), (-.10, -.75, 1.38)), ((1.05, 2.55, 1.70), (-.08, -.85, 1.40)), lens=29)
S.shot(cam, t_sci, t_stop, (p_(-.55, -4.4, 1.55), p_(0, 0, .72)), (p_(-.15, -4.1, 1.50), p_(0, 0, .92)), lens=30)
S.shot(cam, t_stop, t_story, ((1.35, -.10, .55), (0, .02, .42)), ((1.25, .10, .50), (0, .02, .40)), lens=30)
S.shot(cam, t_story, t_back, ((-.75, 2.35, 1.72), (-.02, -1.0, 1.55)), ((-.60, 2.05, 1.72), (0, -1.0, 1.58)), lens=29)
S.shot(cam, t_back, t_see, ((2.6, -.75, 1.35), (0, -.12, 1.16)), ((2.4, -.95, 1.35), (0, -.12, 1.20)), lens=31)
S.shot(cam, t_see, t_loop, (tv(.16, -2.62, .10), tv(0, 0, -.03)), (tv(.08, -2.36, .08), tv(0, 0, -.03)), lens=30)
S.shot(cam, t_loop, DUR, ((3.70, .62, 1.16), (0, .10, 1.02)), ((3.56, .93, 1.10), (0, .27, .98)), lens=30)
import json; json.dump({k: v for k, v in globals().items() if (k.startswith('t_') or k == 'u_e') and isinstance(v, (int, float))} | dict(dur=DUR), open(D + '/times.json', 'w'))
S.cli(DUR, D)
