"""How to do more keepy-uppies. python scene.py --previs | --stills 0,1.2 | --frames   (needs STUDIO = the studio-3d scripts folder)"""
import sys, os, math
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.environ['STUDIO']); sys.path.insert(1, D)
from props12 import *
from make import at, length
DUR = length(D); T = lambda p, n=0: round(at(D, p, n) * 30) / 30; F = lambda t: round(t * 30)
t_man, t_yours, t_why, t_flop, t_side, t_lock, t_table, t_toes, t_lace, t_waist, t_high, t_chase, t_one, t_lose, t_loop = [T(x) for x in ('This man', 'But yours', "Here's why", 'A floppy', 'so the ball', 'Lock your', 'your foot works', 'Toes', 'hit it', 'and only', 'Too high', "you'll be", 'Start with', 'Then lose', "And that's")]
S.new(); S.scene.view_settings.exposure = .85; sn = S.day(); S.pitch(goal_y=16, area_=(5, 6)); S.crowd_wall(24, width=120, rows=8)
YOU = Human('kit', name='you', shirt=(.0, .40, .70), shorts=(.85, .85, .87), socks=(.0, .40, .70), hair=(.12, .05, .02), shoes=(.95, .30, .02)); MAN = Human('kit', name='man', shirt=(.90, .58, .02), shorts=(.02, .05, .16), socks=(.90, .58, .02), hair=(.42, .24, .07), shoes=(.05, .05, .06), height=1.84)
[(tidy_shorts(h), laces(h)) for h in (YOU, MAN)]
MP = (0, 0); ball = S.football(); b2 = S.football()
alt = lambda t0, T_, n, first='R': [(t0 + i * T_, 'RL'[(i + (first == 'L')) % 2]) for i in range(n)]
J0 = Juggle(YOU, alt(.10, .60, 3)); JM = Juggle(MAN, alt(t_man + .12, .50, 6)); J3 = Juggle(YOU, alt(t_yours + .20, .50, 3)); JL = Juggle(YOU, alt(t_loop - .53, .60, 4))
JT = Juggle(YOU, [(t_table + .15 + i * .52, 'L') for i in range(4)]); JC = Juggle(YOU, [(0., 'L')]); JW = Juggle(YOU, alt(t_waist + .12, .67, 4, 'L')); JH = Juggle(YOU, [(t_high + .18, 'R')], after=1.9); JF = Juggle(YOU, alt(t_lose + .05, .46, 4))
print('touch heights', [round(p.z, 3) for p in JW.P], 'peak', round(JW.ball(t_waist + .12 + .335).z, 3), flush=True)
HIDE = V((0, -300, 1))
# ---- slow motion for the laces close-up
SL = .16; tc = t_lace + .42; slow = lambda t: (t - tc) * SL
# ---- one bounce between kicks: solve kick -> ground -> foot
tk = t_one + .14; YB = -.30
JB = Juggle(YOU, [(tk, 'R'), (tk + 1.36, 'R')]); p0 = JB.P[0]; up = 3.30; ta_ = (up + math.sqrt(up * up + 2 * G * (p0.z - BR))) / G; gb = V((p0.x, p0.y - .10, BR)); tb = 1.36 - ta_; vz = (p0.z - BR + .5 * G * tb * tb) / tb
print('bounce: falls', round(ta_, 2), 's, comes back', round(tb, 2), 's, speed kept', round(vz / math.sqrt(up * up + 2 * G * (p0.z - BR)), 2), flush=True)
def bounce(t):
    u = t - tk
    if u < 0: return JB.ball(t)
    if u < ta_: return p0.lerp(gb, u / ta_).xy.to_3d() + V((0, 0, p0.z + up * u - .5 * G * u * u))
    if u < 1.36: q = u - ta_; return gb.lerp(p0, q / tb).xy.to_3d() + V((0, 0, BR + vz * q - .5 * G * q * q))
    return JB.ball(t)
# ---- third touch goes wrong: the foot rolls and the ball flies at the lens
t3 = J3.T[-1][0]; P3 = J3.P[-1]; CAM3 = V((.85, -2.9, .85)); d3 = .62; V3 = (CAM3 + V((-.10, .12, .0)) - P3) / d3 + V((0, 0, .5 * G * d3))
fly = lambda t: P3 + V3 * (t - t3) - V((0, 0, .5 * G * (t - t3) ** 2))
def who_you(t):
    """pose of the main player at time t"""
    if t < t_man: return J0.pose(t)
    if t < t_yours: return dict(pose=STAND, at=(0, -200))
    if t < t_why:
        g = J3.pose(t); u = t - t3
        if u > -.1: sd = J3.T[-1][1]; k = ease((u + .1) / .15) * (1 - ease((u - .25) / .3)); g['pose']['thigh' + sd] = (g['pose']['thigh' + sd][0], 1 + 16 * k, 30 * k)
        if u > .15: k = ease((u - .15) / .3); g['pose'] = mix(g['pose'], dict(STAND, armL=(60, 60, 0), armR=(60, 60, 0), elbowL=60, elbowR=60, head=(-8, -12), jaw=.7), k)
        return g
    if t < t_flop: k = ease((t - t_why) / .4); return dict(pose=mix(dict(STAND, head=(-4, 0)), dict(idle(t), head=(22, 0), armL=(-14, 42, 0), armR=(-14, 42, 0), elbowL=95, elbowR=95), k), at=(0, 0))
    if t < t_table: return dict(pose=STAND, at=(0, -200))
    if t < t_toes: p = stance(JT.T[0][0], JT.T[:1]); s = .5 - .5 * math.cos((t - JT.T[0][0]) / .52 * 2 * math.pi); p['thighL'] = (KICKP['thigh'][0] - 2.0 * s, 1); p['footL'] = KICKP['foot']; return dict(pose=p, at=(0, 0))
    if t < t_lace: k = ease((t - t_toes - .15) / .45); p = stance(0, [(0, 'L')]); p['footL'] = -34 + (KICKP['foot'] + 34 + 2) * k; return dict(pose=p, at=(0, 0))
    if t < t_waist: return dict(pose=stance(slow(t), JC.T), at=(0, 0))
    if t < t_high: return JW.pose(t)
    if t < t_chase: g = JH.pose(t); k = ease((t - t_high - .3) / .4); g['pose']['head'] = (24 - 62 * k, 0); return g
    if t < t_one: return None
    if t < t_lose: return JB.pose(t)
    if t < t_loop: return JF.pose(t)
    return JL.pose(t)
def where_ball(t):
    if t < t_man: return J0.ball(t)
    if t < t_yours: return JM.ball(t)
    if t < t_why: return J3.ball(t) if t < t3 else fly(t)
    if t < t_flop: u = t - t_why; return V((.62 + .55 * u, -1.75 - .75 * u, BR))
    if t < t_table: return xball(t)
    if t < t_toes: return tball(t)
    if t < t_lace: return HIDE
    if t < t_waist: return JC.ball(slow(t))
    if t < t_high: return JW.ball(t)
    if t < t_chase: return high(t)
    if t < t_one: return chase(t)
    if t < t_lose: return bounce(t)
    if t < t_loop: return JF.ball(t)
    return JL.ball(t)
VH = 8.6; high = lambda t: JH.ball(t) if t < JH.T[0][0] else JH.P[0] + V((.25, -1.0, VH)) * (t - JH.T[0][0]) - V((0, 0, .5 * G * (t - JH.T[0][0]) ** 2))
cd = lambda t: 3.6 * (t - t_chase); chase = lambda t: V((.10, -1.45 - 3.6 * (t - t_chase), max(BR, 4.3 - 1.0 * (t - t_chase) - .5 * G * (t - t_chase) ** 2)))
# table shot: the foot and the table bounce their balls together
JP = JT.P[0]; TX = V((JP.x + .44, JP.y, 0)); TZ = JP.z - BR
def tball(t):
    u = (t - JT.T[0][0]) % .52; return JP + V((0, 0, .5 * G * u * (.52 - u)))
tb_ = table(TX, TZ, .36); S.visible(tb_, [(t_table, t_toes)], DUR)
# see-through leg
XC = V((0, 60, 0)); X = XLeg(XC + V((-.11, 0, .42))); X.set(0, 0, 22); PC = X.rest(); TL = 42; tf1 = t_flop + 1.42; tf2 = t_side + .42; PD = .84; two = lambda t: tf2 if t < tf2 + PD * .5 else tf2 + PD; tl = t_lock + .72; X.set(0, TL, 6); PT = X.rest(); XS = .32
def tilt(t):
    if t < t_lock:
        c = tf1 if t < t_side else two(t); u = (t - c); w = 7 * math.sin(t * 7.5) * (1 - ease((u + .35) / .3)); return w + TL * ease(u / .22), 22 - 16 * ease(u / .22) + 4 * math.sin(t * 5.1) * (1 - ease((u + .35) / .3)), 0
    k = ease((t - t_lock - .05) / .22); return 16 * (1 - k), 8 + 14 * k, 1 if t > t_lock + .20 else 0
def xball(t):
    if t < t_lock:
        c, s = (tf1, XS) if t < t_side else (two(t), .55); u = (t - c) * s
        if u < 0: return PC + V((0, 0, 0)) - V((0, 0, .5 * G * u * u)) + V((0, 0, -2.6 * u))
        k = min(1, u / (.10 * s)); return PC.lerp(PT, ease(u / (.22 * s))) + V((3.0 * max(0, u - .05 * s), -.35 * u, max(0, u - .05 * s) * 1.0 - .5 * G * u * u * .5))
    u = (t - tl) * .55; return PC + V((0, 0, 3.0 * abs(u) - .5 * G * u * u))
for f in range(F(t_flop) - 1, F(t_table) + 1): a, b, c = tilt(f / 30); X.set(f, a, b, c)
for o in X.O:
    if o.name.split('.')[0] in ('tibant', 'achil', 'peron'): continue
    S.visible(o, [(t_flop, t_table)], DUR)
for o, *_ in X.C:
    for f in (0, F(t_flop) - 1, F(t_table)): o.hide_render = True; o.keyframe_insert('hide_render', frame=f)
dm = S.ball('dome', 7, S.mat('dome', (.008, .045, .11), rough=1, emit=.9), XC, n=40); dm.visible_shadow = False; S.visible(dm, [(t_flop, t_table)], DUR); XA = [S.area(XC + V(a), XC + V((0, 0, .5)), s, p, c) for a, s, p, c in (((-1.3, -1.5, 1.7), .8, 40, (1, .95, .88)), ((1.6, 1.0, 1.0), .7, 45, (.6, .82, 1)))]; [S.visible(o, [(t_flop, t_table)], DUR) for o in XA]
# ---- everyone, frame by frame
rl = 0.
for f in range(F(DUR) + 2):
    t = f / 30; g = who_you(t)
    if g is None: d = cd(t); ph = d / stride_len(3.6) + .1; q = gait(ph, 4.2); q['head'] = (-40 + 62 * ease((t - t_chase - .42) / .4), 0); q['armL'] = (q['armL'][0], 22, 0); q['armR'] = (q['armR'][0], 22, 0); YOU.pose(q, at=(0, -d), z=gait_lift(ph, 3.6), frame=f)
    else: YOU.pose(frame=f, **g)
    if t_man <= t < t_yours:
        g = JM.pose(t); k = ease((t - t_man - .9) / 1.2); g['pose']['lean'] += 9 * k; g['pose']['head'] = (24 + 8 * k, 6 * math.sin(t * 3) * k); g['pose']['armL'] = (g['pose']['armL'][0], 38 - 22 * k, 0); g['pose']['armR'] = (g['pose']['armR'][0], 38 - 22 * k, 0); MAN.pose(frame=f, **g)
    p = where_ball(t); ball.location = p; rl += .06; ball.rotation_euler = (rl * (.35 if not t_why <= t < t_flop else -4), .3, rl * .1) if not (t3 <= t < t_why) else (rl + (t - t3) * 14, 0, (t - t3) * 6)
    b2.location = tball(t) + V((.44, 0, 0)) if t_table <= t < t_toes else HIDE; b2.rotation_euler = (.4, .2, 0)
    for o in (ball, b2): o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
S.visible(MAN.root, [(t_man, t_yours)], DUR); S.visible(YOU.root, [(0, t_man), (t_yours, t_flop), (t_table, DUR + 1)], DUR)
# ---- 28 hours: the sun goes round, the board counts
H = Hours((0, 2.2, 1.98), k=.95); poles = [S.box('pole', (.06, .06, 2.2), (x, .03, -1.0), S.mat('bframe', None), .01) for x in (-.7, .7)]; [setattr(o, 'parent', H.e) for o in poles]; S.visible_ = None
[setattr(o, "scale", (1.35, 1.35, 1)) for o in H.O if o.type == "FONT"]
hr = lambda t: min(28, 28 * max(0, (t - t_man - .05) / 1.95)); ramp = [n for n in S.scene.world.node_tree.nodes if n.type == 'VALTORGB'][0].color_ramp.elements; DAY = ((.40, .62, .90), (.035, .16, .58)); NIGHT = ((.05, .085, .20), (.008, .016, .07)); DUSK = ((1.0, .42, .14), (.10, .12, .36)); r0 = tuple(sn.rotation_euler); e0 = sn.data.energy; c0 = tuple(sn.data.color)
for f in range(F(t_man) - 1, F(t_yours) + 1):
    t = f / 30; on = t_man <= t < t_yours - .001; h_ = hr(t); hod = (11 + h_) % 24; el = math.sin((hod - 6) / 12 * math.pi); d = S.smooth((el + .05) / .45); n = S.smooth((-el + .05) / .25); w = max(0, 1 - d - n)
    for i in (0, 1):
        c = [DAY[i][j] * d + NIGHT[i][j] * n + DUSK[i][j] * w for j in range(3)] if on else DAY[i]; ramp[i].color = (*c, 1); ramp[i].keyframe_insert('color', frame=f)
    if on: day = el > 0; a = (hod - 6) / 12 if day else ((hod - 18) % 24) / 12; sn.rotation_euler = (R(62 - 34 * math.sin(a * math.pi)), 0, R(-95 + 150 * a)); sn.data.energy = e0 * min(1, abs(el) * 2.2) if day else 1.7 * min(1, abs(el) * 3); sn.data.color = (1, .94 - .35 * w, .84 - .5 * w) if day else (.55, .70, 1)
    else: sn.rotation_euler = r0; sn.data.energy = e0; sn.data.color = c0
    sn.keyframe_insert('rotation_euler', frame=f); sn.data.keyframe_insert('energy', frame=f); sn.data.keyframe_insert('color', frame=f)
    if on: H.hour(int(h_), f, 'g' if h_ >= 28 else 'w')
for f, p in ((0, HIDE), (F(t_man) - 1, HIDE), (F(t_man), V((0, 2.2, 1.98))), (F(t_yours) - 1, V((0, 2.2, 1.98))), (F(t_yours), HIDE)): H.e.location = p; H.e.keyframe_insert('location', frame=f)
# ---- waist line
ln = [S.box('dash', (.085, .012, .022), (x, -.36, 1.03), S.mat('wline', (1, .62, 0), rough=.5, emit=1.2), .004) for x in np.arange(-.52, .53, .13)]; [setattr(o, 'visible_shadow', False) for o in ln]; [S.visible(o, [(t_waist + .25, t_high)], DUR) for o in ln]
# ---- cameras
cam = S.camera(45); L0 = lambda t: (V((.62, -2.35, .40)), V((0, -.10, .82)))
S.shot(cam, 0, t_man, ((.42, -1.72, .24), (0, -.10, .80)), ((.30, -1.62, .26), (0, -.10, .82)), lens=24)
S.shot(cam, t_man, t_yours, ((-.55, -4.0, .75), (0, .3, 1.38)), ((-.25, -3.6, .75), (0, .3, 1.42)), lens=31)
for o_ in [ball, *ball.children_recursive]:   # the ball reaches the lens at frame 175: gone past, never inside the camera (that frame was black)
    for f_, h_ in ((0, False), (F(t_why) - 2, True), (F(t_why), False)): o_.hide_render = h_; o_.keyframe_insert('hide_render', frame=f_)
S.shot(cam, t_yours, t_why, (CAM3 + V((.10, -.45, .02)), (.05, 0, .80)), (CAM3, (.05, 0, .82)), lens=40)
S.shot(cam, t_why, t_flop, ((1.35, -3.6, .34), (.25, 0, .72)), ((1.25, -3.3, .32), (.25, 0, .72)), lens=42)
XT = XC + V((0, -.08, .56))
S.shot(cam, t_flop, t_side, (XT + V((.80, -.95, .22)), XT + V((0, 0, .06))), (XT + V((.45, -1.02, .16)), XT + V((0, 0, .03))), lens=48)
S.shot(cam, t_side, t_lock, (XT + V((.10, -1.35, .06)), XT + V((.10, 0, .0))), (XT + V((.14, -1.30, .06)), XT + V((.14, 0, .0))), lens=44)
S.shot(cam, t_lock, t_table, (XT + V((.88, -.78, .20)), XT + V((0, 0, .03))), (XT + V((.70, -.84, .18)), XT + V((0, 0, .08))), lens=48)
S.shot(cam, t_table, t_toes, ((.75, -2.25, .72), (JP.x + .20, -.2, .36)), ((.62, -2.05, .66), (JP.x + .20, -.2, .37)), lens=37)
fp = JP - V((0, 0, .13))
S.shot(cam, t_toes, t_lace, (fp + V((.78, -.30, .10)), fp + V((0, .05, .02))), (fp + V((.70, -.38, .14)), fp + V((0, .03, .03))), lens=46)
S.shot(cam, t_lace, t_waist, (JP + V((.50, -.55, .22)), JP + V((0, .02, -.02))), (JP + V((.40, -.58, .18)), JP + V((0, .02, .0))), lens=42)
S.shot(cam, t_waist, t_high, ((-.30, -3.1, 1.0), (0, 0, .80)), ((-.15, -2.7, 1.0), (0, 0, .82)), lens=42)
S.shot(cam, t_high, t_chase, lambda t: (V((.35, -1.1, max(3.0, high(t).z + 1.35))), V((.10, -.35, max(.6, high(t).z * .55)))), lens=30)
S.shot(cam, t_chase, t_one, lambda t: (V((.9, -cd(t) - 4.0, .45)), V((.05, -cd(t) - .4, 1.25))), lens=33)
S.shot(cam, t_one, t_lose, ((-1.55, -2.5, .42), (-.05, -.15, .74)), ((-1.2, -2.6, .42), (-.05, -.15, .74)), lens=36)
S.shot(cam, t_lose, t_loop, ((1.7, -1.9, .95), (0, -.1, .74)), ((1.4, -1.9, .85), (0, -.1, .76)), lens=36)
S.shot(cam, t_loop, DUR, ((.55, -1.86, .24), (0, -.10, .80)), ((.44, -1.74, .24), (0, -.10, .80)), lens=24)
import json; json.dump({k: v for k, v in globals().items() if k.startswith(('t_', 'tf', 'tk', 't3', 'tl', 'ta_', 'tb')) and isinstance(v, float)} | dict(J0=[a for a, _ in J0.T], JM=[a for a, _ in JM.T], J3=[a for a, _ in J3.T], JT=[a for a, _ in JT.T], JW=[a for a, _ in JW.T], JF=[a for a, _ in JF.T], JL=[a for a, _ in JL.T], tc=tc, dur=DUR), open(D + '/times.json', 'w'))
S.cli(DUR, D)
