"""How to start a sprint. python scene.py --previs | --stills 0,1.2 | --frames   (needs STUDIO = the studio-3d scripts folder)"""
import sys, os, math
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.environ['STUDIO']); sys.path.insert(1, D)
from props import *
from make import at, length
DUR = length(D); T = lambda p, n=0: round(at(D, p, n) * 30) / 30; F = lambda t: round(t * 30)
t_run, t_out, t_one, t_brd, t_bang, t_spk, t_ear, t_hair, t_sig, t_body, t_off, t_ten, t_go, t_card, t_guess, t_wait, t_push, t_low, t_loop = [round(x * 30) / 30 for x in (T('This runner'), T('thrown out'), T('for being'), T('thousandth'), T('The bang'), T('a speaker'), T('It shakes'), T('tiny hairs'), T('Then a'), T('your brain') - .1, T('Officials'), T('at least'), T('Go sooner'), T('and you\'re'), T('So don\'t'), T('Wait'), T('push back'), T('stay low'), T('And that\'s'))]
bang = T('bang', 1)
S.new(); S.scene.view_settings.exposure = .85; sn = S.day(); S.track(5); S.crowd_wall(24, width=120, rows=9); X = [S.lane_x(i, 5) for i in range(5)]
LK = [dict(shirt=(.62, .03, .03), shorts=(.03, .03, .04), skin=(.20, .095, .055), hair=(.012, .009, .008), height=1.86), dict(shirt=(.85, .55, .02), shorts=(.02, .05, .02), skin=(.42, .21, .12), hair=(.02, .012, .01), height=1.79), dict(shirt=(.0, .40, .70), shorts=(.012, .02, .06), skin=(.60, .30, .185), hair=(.12, .05, .02), shoes=(.95, .30, .02)), dict(shirt=(.05, .38, .12), shorts=(.7, .7, .7), skin=(.30, .15, .09), hair=(.012, .009, .008), height=1.83), dict(shirt=(.72, .72, .74), shorts=(.45, .03, .05), skin=(.62, .34, .23), hair=(.25, .13, .05), height=1.77)]
RN = [Human('vest', name=f'r{i}', top='tee', **k) for i, k in enumerate(LK)]; A_ = RN[2]; [tidy_shorts(h) for h in RN]
TB = []
for h in RN: P = poses(h); TB.append(start_table(h, P)); print(h.name, 'worst contact error cm', [round(v[3], 1) for v in P.values()], flush=True)
[plane_ for plane_ in (S.plane('startline', 5 * 1.22, .05, (0, -.005, .012), S.LINE()),)]
BL = [blocks(x) for x in X]; SP_ = [speaker(x) for x in X]
OF = Human('kit', name='off', top='tee', shirt=(.80, .80, .82), trousers='jeans', shorts=(.03, .035, .05), skin=(.58, .30, .19), hair=(.35, .34, .33), shoes=(.03, .03, .03), height=1.78)
# ---- who is doing what, frame by frame ------------------------------------------------------------------------------------
def move(i, t):
    """-> start-clock time u for runner i (u<0 = still in 'set')"""
    late = (.05, .09, 0, .07, .11)[i]
    if t < t_run: return .16 + t * .62 - (.16 + late * 1.5 if i != 2 else 0) + (0 if i != 2 else 0)                                # result: he is out first
    if t < t_out: return .78 + (t - t_run) * .85 - (0 if i == 2 else .30 + late)
    if t < t_one: return -1
    if t < t_bang: return (t - t_one - .16) * .20 if i == 2 else -1                                                              # slow motion: he moves first
    if t < t_go: return -1
    if t < t_card: return (t - t_go - .12) * .30 if i == 2 else -1
    if t < t_push: return -1 if t < bang + .10 or i != 2 else -1
    if t < t_low: return -.02 + (t - t_push) * .235 if i == 2 else -.05 + (t - t_push) * .22 - late * .3
    if t < t_loop: return .55 + (t - t_low) * .8 - (0 if i == 2 else .16 + late)
    return .95 + (t - t_loop) * .75 - (0 if i == 2 else .34 + late)
HOLD = dict(lean=6, armL=(150, 34, 0), armR=(150, 34, 0), elbowL=128, elbowR=128, head=(14, 0), jaw=.7, thighL=(4, 7), thighR=(4, 7), kneeL=6, kneeR=6)
for f in range(F(DUR) + 1):
    t = f / 30
    for i, h in enumerate(RN):
        u = move(i, t); g = TB[i](max(0, u), X[i])
        if u < 0: g['pose'] = mix(g['pose'], {}, 0); g['pose']['head'] = (g['pose']['head'][0] + .8 * math.sin(t * 2 + i), 1.5 * math.sin(t * 1.3 + i * 2)); g['lift'] += .004 * math.sin(t * 5 + i)
        if t_out <= t < t_one and i == 2: k = ease((t - t_out) / .35); g = dict(pose=mix(dict(armL=(20, 20), armR=(20, 20), head=(-10, 0)), HOLD, k), at=(X[2], -6.0), lift=None)
        if t_out <= t < t_one and i != 2: g = dict(pose=dict(idle(t, i), head=(4, (30 if i < 2 else -30) * ease((t - t_out) / .5))), at=(X[i], -2.2 - i * .3), lift=None)
        h.pose(frame=f, **g)
    k = ease((t - t_out - .05) / .30); up = dict(idle(t), armR=(20 + 128 * k, 6 + 10 * k, 0), elbowR=30 * (1 - k) + 12, handR=0); OF.pose(up, at=(X[2] + .80, -6.75), yaw=150, frame=f)
    if t_out <= t < t_one:
        w = OF.world('handR', 1); 
        if f == F(t_out): card = S.link(bpy.data.objects.new('card', None))
        card.location = w + Vector((0, 0, .035)); card.rotation_euler = (0, 0, R(0)); card.keyframe_insert('location', frame=f); card.keyframe_insert('rotation_euler', frame=f)
def make_card(parent, k=1.):
    r, b = S.mat('cardr', (.62, .0, .004), rough=.5), S.mat('cardb', (.012, .012, .014), rough=.4); w, h, d = .105 * k, .150 * k, .003 * k
    for m, q in ((r, [(-w, -h), (-w, h), (w, h)]), (b, [(-w, -h), (w, h), (w, -h)])):
        v = [(x / 1.4, y_, z / 1.4) for y_ in (-d, d) for x, z in q]; o = S.obj('cardp', v, [(0, 2, 1), (3, 4, 5)] , m, parent, smooth=False)
        S.obj('carde', v, [(0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], m, parent, smooth=False)
make_card(card, 1.35); S.visible(card, [(t_out, t_one)], DUR); S.visible(OF.root, [(t_out, t_one)], DUR)
# ---- timing board -----------------------------------------------------------------------------------------------------------
BD = Board((0, -40, 0)); BDf = [(t_brd, t_bang), (t_ten, t_go)]; 
for f, p, k in ((F(t_brd) - 1, (0, -300, 0), 1), (F(t_brd), (0, -40, 0), 1), (F(t_bang) - 1, (0, -40, 0), 1), (F(t_bang), (0, -300, 0), 1), (F(t_ten) - 1, (0, -300, 0), 1), (F(t_ten), (X[2], 3.4, .72), 1.0), (F(t_go) - 1, (X[2], 3.4, .72), 1.0), (F(t_go), (0, -300, 0), 1)):
    BD.e.location = p; BD.e.keyframe_insert('location', frame=f)
for x in (-.7, .7): S.visible(S.box('leg2', (.066, .066, .74), (X[2] + x, 3.43, .37), S.mat('bframe', None), .01), [(t_ten, t_go)], DUR)
for f in range(F(DUR) + 1):
    t = f / 30
    if t_brd <= t < t_bang: v = min(.099, max(0, .099 * (t - t_brd) / .42)); BD.set(v, 'r' if v >= .099 else 'w', f)
    if t_ten <= t < t_go: v = min(.100, .100 * max(0, (t - t_ten - .05) / .92)); BD.set(v, 'g' if v >= .0999 else 'w', f)
# ---- starting gun, high in the air ---------------------------------------------------------------------------------------------
GN, fl = gun_hand(); GP = Vector((0, -60, 4)); GN.location = GP; GN.scale = (.11,) * 3; GN.rotation_euler = (0, R(-62), 0); tf = t_bang + .45
for f in range(F(t_bang) - 1, F(t_spk) + 1): q = f / 30 - tf; fl.scale = (.4, 1, 1) if 0 <= q < .14 else (.001,) * 3; fl.keyframe_insert('scale', frame=f); GN.rotation_euler = (0, R(-62 - 2.5 * math.sin(max(0, q) * 9) * math.exp(-max(0, q) * 7) * (q > 0)), 0); GN.keyframe_insert('rotation_euler', frame=f)
S.visible(GN, [(t_bang, t_spk)], DUR)
# ---- speakers: cones really pump when the bang plays, rings are the sound spreading (slowed) ------------------------------------
def pump(t):
    for a in (tf + .30, t_off + .25, bang + .02):
        if a <= t < a + 1.0: return .030 * math.sin((t - a) * 60) * math.exp(-(t - a) * 6)
    return 0
for e, c in SP_:
    for f in range(F(DUR) + 1): c.location = (0, -.128 - pump(f / 30), .175); c.keyframe_insert('location', index=1, frame=f)
WV = waves((X[2], 1.70, .30), t_spk + .06, t_ear, speed=2.4, gap=.16, n=5, rmax=2.0); [S.visible(o, [(t_spk, t_ear)], DUR) for o in WV]
for x in X:
    for o in waves((x, 1.70, .5), t_off + .15, t_ten, speed=1.55, gap=.20, n=4, axis='z', rmax=1.95, th=.010, arc=(-116, -64), start=.05): S.visible(o, [(t_off, t_ten)], DUR)
W2 = waves((X[2], 1.70, .175), bang, t_push, speed=2.6, gap=.09, n=3, rmax=1.4, th=.010); [S.visible(o, [(bang, t_push)], DUR) for o in W2]
# ---- inside the ear -------------------------------------------------------------------------------------------------------------
EC = Vector((0, 60, 40)); ear, bend = hair_cells(EC); S.visible(ear, [(t_hair, t_sig)], DUR)
for f in range(F(t_hair) - 1, F(t_sig) + 1): t = f / 30; bend(f, t, 3 + 17 * ease((t - t_hair) / .3))
bk = S.plane('earback', 60, 40, EC + Vector((0, 12, 0)), S.mat('earbk', (.10, .012, .05), rough=1, emit=.35), (90, 0, 0)); S.visible(bk, [(t_hair, t_sig)], DUR); el = S.area(EC + Vector((-3, -2, 4)), EC, 2, 260, (1, .8, .7)); e2 = S.area(EC + Vector((3.5, 3, 2.5)), EC, 1.5, 240, (.55, .55, 1)); [S.visible(o, [(t_hair, t_sig)], DUR) for o in (el, e2)]
# ---- see-through runner in the same 'set' position ---------------------------------------------------------------------------------
GH = Ghost(TB[2](0, X[2])); gh = [GH.h.root, *GH.O, *[b for q in GH.P for b in q]]
for o in gh: S.visible(o, [(t_sig, t_off)], DUR)
def pu(t): return .02 + .30 * (t - t_sig) / (t_body - t_sig) if t < t_body else .25 + .80 * (t - t_body) / (t_off - t_body)
for f in range(F(t_sig) - 1, F(t_off) + 1): GH.pulse(pu(f / 30), f)
dk = S.ball('nightdome', 9, S.mat('ndome', (.006, .03, .10), rough=1, emit=.9), n=40); dk.visible_shadow = False; S.visible(dk, [(t_sig, t_off)], DUR)
NO = [(t_brd, t_spk), (t_hair, t_off), (t_card, t_guess)]; ON = [(0, t_brd), (t_spk, t_hair), (t_off, t_card), (t_guess, DUR + 1)]; [S.visible(h.root, ON, DUR) for h in RN]
# ---- the block feels him go too soon -------------------------------------------------------------------------------------------------
lr = S.mat('warn', (1, .0, .0), emit=1.1); lg = S.mat('okled', (.03, .9, .15), emit=3); lp = (X[2] + .0, .30, .062); S.box('ledbox', (.16, .09, .055), (X[2], .27, .045), S.mat('spk', None), .008); a = S.box('ledr', (.10, .05, .02), (X[2], .27, .076), lr, .006); b = S.box('ledg', (.10, .05, .02), (X[2], .27, .076), lg, .006); tr = t_go + .42
S.visible(a, [(tr, t_guess)], DUR); S.visible(b, [(0, tr), (t_guess, DUR + 1)], DUR)
CC = Vector((0, -80, 3)); c2 = S.link(bpy.data.objects.new('card2', None)); make_card(c2, 3.2); S.bake(c2, lambda t: dict(location=CC + Vector((0, 0, -.62 + .62 * S.smooth((t - t_card) / .16))), rotation_euler=(R(6 * math.sin(t * 5)), 0, R(5 * math.sin(t * 4)))), t_card, t_guess); S.visible(c2, [(t_card, t_guess)], DUR)
# ---- cameras -------------------------------------------------------------------------------------------------------------------------
cam = S.camera(45); x2 = X[2]; ry = lambda t: TB[2](max(0, move(2, t)), x2)['at'][1]; V = Vector
S.shot(cam, 0, t_run, lambda t: (V((x2 + 1.15, ry(t) - 3.3, .62)), V((x2 + .10, ry(t) + .1, .78))), lens=38)
S.shot(cam, t_run, t_out, lambda t: (V((x2 - 3.3, ry(t) - 1.7, .75)), V((x2, ry(t) - .15, .95))), lens=42)
S.shot(cam, t_out, t_one, ((x2 + .45, -11.3, 1.55), (x2 + .60, -6.5, 1.32)), ((x2 + .55, -10.8, 1.60), (x2 + .62, -6.5, 1.38)), lens=45)
S.shot(cam, t_one, t_brd, ((x2 + 1.55, -1.25, .42), (x2 + .1, .35, .42)), ((x2 + 1.35, -1.05, .36), (x2 + .1, .35, .44)), lens=42)
S.shot(cam, t_brd, t_bang, ((.5, -45.2, .85), (0, -40, .86)), ((.2, -44.3, .95), (0, -40, .88)), lens=42)
S.shot(cam, t_bang, t_spk, (GP + V((.10, -.62, -.10)), GP + V((.015, 0, .015))), (GP + V((.03, -.52, -.05)), GP + V((.02, 0, .025))), lens=50)
S.shot(cam, t_spk, t_ear, ((x2 + .62, -1.9, .85), (x2 + .05, 1.0, .42)), ((x2 + .58, -1.3, .78), (x2 + .05, 1.0, .40)), lens=40)
hd = Vector(A_.world('head', 0)); A_.pose(**TB[2](0, x2)); er = A_.world('head', 0).lerp(A_.world('head', 1), .38) + V((.07, 0, 0))
cn = S.ball('canal', .0075, S.mat('canal', (.05, .008, .006), rough=.9), er + V((.013, -.002, .004)), (.5, 1, 1.2)); S.visible(cn, [(t_ear, t_hair)], DUR)
S.shot(cam, t_ear, t_hair, (er + V((.70, .34, .13)), er), (er + V((.24, .09, .03)), er), lens=50)
S.shot(cam, t_hair, t_sig, (EC + V((-.6, -3.9, 2.1)), EC + V((0, .5, .30))), (EC + V((.4, -2.9, 1.7)), EC + V((.1, .5, .33))), lens=38)
gc = GH.ear
S.shot(cam, t_sig, t_body, (gc + V((.75, -.48, .10)), gc + V((-.06, .02, .0))), (gc + V((.70, -.30, .12)), gc + V((-.06, .06, .01))), lens=50)
S.shot(cam, t_body, t_off, ((x2 + 3.0, -.7, 1.05), (x2, .26, .56)), ((x2 + 3.4, .3, .95), (x2, .36, .50)), lens=45)
S.shot(cam, t_off, t_ten, ((0, .1, 9.4), (0, .75, 0)), ((0, .4, 8.4), (0, .78, 0)), lens=45)
S.shot(cam, t_ten, t_go, ((x2 - .45, -5.0, .75), (x2, 1.2, .86)), ((x2 - .10, -4.3, .70), (x2, 1.2, .90)), lens=58)
S.shot(cam, t_go, t_card, ((x2 + .85, -.62, .40), (x2 + .02, .50, .16)), ((x2 + .72, -.52, .34), (x2 + .02, .48, .16)), lens=42)
S.shot(cam, t_card, t_guess, (CC + V((.02, -1.9, -.05)), CC), (CC + V((0, -1.55, -.03)), CC), lens=50)
S.shot(cam, t_guess, t_wait, ((x2 - .95, -1.55, .42), (x2 + .02, .10, .62)), ((x2 - .75, -1.35, .42), (x2 + .02, .10, .62)), lens=48)
S.shot(cam, t_wait, t_push, ((x2 + .55, .80, .52), (x2, 1.75, .26)), ((x2 + .32, .98, .36), (x2, 1.75, .24)), lens=40, shake=0)
S.shot(cam, t_push, t_low, ((x2 + .62, 2.5, .50), (x2 - .02, .55, .40)), ((x2 + .60, 1.75, .42), (x2 - .02, .30, .50)), lens=40)
S.shot(cam, t_low, t_loop, lambda t: (V((x2 + 3.4, ry(t) - .5, .42)), V((x2, ry(t) - .1, .80))), lens=42)
S.shot(cam, t_loop, DUR, lambda t: (V((x2 + .9, ry(t) - 3.6, .55)), V((x2 + .05, ry(t), .92))), lens=40)
import json; json.dump({k: v for k, v in dict(t_run=t_run, t_out=t_out, t_one=t_one, t_brd=t_brd, t_bang=t_bang, tf=tf, t_spk=t_spk, t_ear=t_ear, t_hair=t_hair, t_sig=t_sig, t_body=t_body, t_off=t_off, t_ten=t_ten, t_go=t_go, tr=tr, t_card=t_card, t_guess=t_guess, t_wait=t_wait, bang=bang, t_push=t_push, t_low=t_low, t_loop=t_loop, dur=DUR).items()}, open(D + '/times.json', 'w'))
S.cli(DUR, D)
