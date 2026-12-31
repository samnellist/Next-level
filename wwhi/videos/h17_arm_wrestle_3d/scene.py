"""How to win an arm wrestle. python scene.py --previs | --stills 0,1.2 | --frames   (needs STUDIO = the studio-3d scripts folder)"""
import sys, os, math
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.environ['STUDIO']); sys.path.insert(1, D)
from props17 import *
from make import at, length
DUR = length(D); T = lambda p, n=0: round(at(D, p, n) * 30) / 30; F = lambda t: round(t * 30)
t_even, t_grip, t_pull, t_bend, t_weak, t_arm, t_lean, t_never, t_twist, t_snap, t_face, t_loop = [T(x) for x in ('Even against', 'Grip high', 'Then pull', 'so their wrist', 'A bent wrist', 'Now keep', 'and lean in', 'But never', 'That twist', 'snap your', 'So face', "And that's")]
S.new(); S.sky((.012, .008, .035), (.030, .016, .06), .7); S.scene.view_settings.exposure = .35; AR_ = arena() + table()
SA, SB = (.60, .30, .185), (.32, .16, .095)
A = Human('kit', name='hero', shirt=(.02, .42, .78), shorts=(.02, .025, .04), socks=(.85, .85, .85), skin=SA, hair=(.09, .04, .018), shoes=(.95, .32, .02), height=1.74); B = Human('kit', name='giant', shirt=(.55, .02, .02), shorts=(.02, .02, .025), socks=(.1, .1, .1), skin=SB, hair=(.012, .009, .007), shoes=(.80, .80, .82), height=2.02)
for h in (A, B): tidy_shorts(h); pronate(h); chop_hand(h); smooth_skin(h)
B.root.scale = (B.k * 1.20, B.k * 1.16, B.k); G = Grip(SA, SB); aa, ab = Arm(A), Arm(B, (40, 5, -10, 100)); ra, rb = Rest(A, (45, 20, 10, 70, -20, 70)), Rest(B, (45, 20, 10, 70, -20, 70)); MISS = {}; WB = Band(.0365, (.95, .32, .02)), Band(.0500, (.80, .80, .82))
EZ = TOP + .062; FA = (V(J['wri']) - V(J['elb'])).length * A.k; FB = (V(J['wri']) - V(J['elb'])).length * B.k * 1.08; HG = .245
BA_ = dict(lean=24, twist=0, head=(-8, 0), thighL=(26, 9), thighR=(-14, 9), kneeL=30, kneeR=12, footL=4, footR=-10, armL=(52, 26, 0), elbowL=62, jaw=.15)
BB_ = dict(lean=30, twist=0, head=(-4, 0), thighL=(30, 10), thighR=(-10, 10), kneeL=46, kneeR=36, footL=12, footR=0, armL=(50, 26, 0), elbowL=60, jaw=.1)
def put(f, pin=0, pull=0, slide=0, tilt=0, hero={}, giant={}, hx=0, hyaw=0, hy=0, gx=0, gyaw=0):
    """pin: degrees the hands have gone over to the giant's side (his pad is at +X). pull: 0..1 hero drags the grip to himself"""
    a = R(pin); c0 = V((0, .055 * pull, 0)); G.at(None, (0, 0, 0)); ax = V((0, 0, EZ)); M = Matrix.Translation(ax) @ Matrix.Rotation(a, 4, 'Y') @ Matrix.Translation(-ax); C_ = M @ (V((0, .055 * pull, EZ + HG + .012 * pull)))
    wa, wb = G.at(f, C_, tilt=tilt, roll=pin, slide=slide)
    def elbow(w, sg, L_, x): dx, dz = 0, 0; q = M.inverted() @ w; dy = math.sqrt(max(.0009, L_ ** 2 - (q.z - EZ) ** 2)); return V((x, q.y + sg * dy, EZ))
    ea, eb = elbow(wa, 1, FA, -.02), elbow(wb, -1, FB, .02); H_ = dict(BA_); H_.update(hero); I_ = dict(BB_); I_.update(giant)
    atA, atB = (.12 + hx, ea.y + .33 + hy), (-.16 + gx, eb.y - .43)
    H_, atA = aa.solve(H_, atA, hyaw, ea, wa); H_ = ra.add(H_, (.385, .275, TOP + .092), (.350, .110, TOP + .066)); A.pose(H_, at=atA, yaw=hyaw, frame=f)
    I_, atB = ab.solve(I_, atB, 180 + gyaw, eb, wb); I_ = rb.add(I_, (-.390, -.300, TOP + .098), (-.350, -.110, TOP + .070)); B.pose(I_, at=atB, yaw=180 + gyaw, frame=f)
    for w_, h_ in zip(WB, (A, B)): w_.at(f, h_.world('elbowR', 0), h_.world('elbowR', 1))
    return dict(A=aa.miss, B=ab.miss, Ae=aa.elb, Be=ab.elb, Al=ra.miss, Bl=rb.miss)
STR = dict(jaw=.55, head=(4, 0)); tr = lambda t, k=1: k * (.9 * math.sin(t * 47) + .7 * math.sin(t * 31 + 1))
def state(t):
    u = max(0, 1 - 0)
    if t < t_even:                                                              # hook: about to lose, then slams the giant
        k = ease((t - .30) / .42); e = max(0, t - .72); return dict(pin=-24 + 104 * k ** 1.5 + tr(t, 1 - k) - 5 * math.exp(-e * 9) * math.sin(e * 40) * (e > 0), pull=.5 + .5 * k, tilt=14 + 14 * k, slide=.024, hero=dict(STR, side=-4 + 26 * k, twist=4 + 10 * k, head=(2, -8), jaw=.9 if k > .9 else .6), giant=dict(side=-20 * k, jaw=.25 + .75 * k, head=(-4 - 6 * k, 14 * k)), hx=.02 + .14 * k)
    if t < t_grip: return dict(pin=-14 + tr(t, .6), hero=dict(STR), giant=dict(lean=27, head=(4, -14), jaw=.0))
    if t < t_pull: return dict(pin=-3 + tr(t, .3), slide=.030 * ease((t - t_grip - .30) / .40) - .014)
    if t < t_weak: k = ease((t - t_pull - .35) / 1.1); return dict(pin=tr(t, .4), slide=.016, pull=1.35 * k, tilt=44 * k, hero=dict(lean=24 - 12 * k, jaw=.3), giant=dict(lean=30 + 8 * k, jaw=.2 + .6 * k))
    if t < t_never: k = ease((t - t_lean + .05) / 1.25); q = 1 - k; return dict(pin=4 + 72 * k + tr(t, .5 * q), slide=.016, pull=1, tilt=30, hero=dict(side=20 * k, twist=6 * k, lean=22 + 12 * k, head=(0, -10 * k), jaw=.3 + .3 * k), giant=dict(side=-20 * k, head=(-6, 12 * k), jaw=.3 + .6 * k), hx=.12 * k)
    if t < t_face: k = ease((t - t_never - .25) / .9); return dict(pin=-6 - 26 * k + tr(t, .5), slide=.0, pull=.1, tilt=-6 * k, hero=dict(twist=34 * k, side=10 * k, lean=22, head=(8 * k, 56 * k), jaw=.7), giant=dict(side=6 * k, head=(-4, -8 * k), jaw=.1), hx=.10 * k, hyaw=22 * k)
    if t < t_loop: k = ease((t - t_face - .15) / .8); return dict(pin=-20 + 74 * k + tr(t, .4), slide=.022, pull=.9, tilt=26, hero=dict(STR, side=16 * k, twist=8 * k, head=(4, -8)), giant=dict(side=-16 * k, jaw=.2 + .6 * k), hx=.10 * k)
    k = ease((t - t_loop) / max(.1, DUR - t_loop)); return dict(pin=-12 - 12 * k + tr(t), pull=.5, tilt=14, slide=.024, hero=dict(STR, side=-4, twist=4, head=(2, -8), jaw=.6), giant=dict(jaw=.25), hx=.02)
if __name__ == '__main__' or True:
    cuts = [t_even, t_grip, t_pull, t_weak, t_never, t_face, t_loop]
    for f in range(F(DUR) + 2):
        t = f / 30
        if f == 0 or any(F(c) == f for c in cuts): [put(None, **state(t)) for _ in range(4)]
        m = put(f, **state(t)); sh = sum(F(c) <= f for c in cuts); MISS[sh] = {k: max(v, MISS.get(sh, {}).get(k, 0)) for k, v in m.items()}
    for k, v in MISS.items(): print('miss cm, shot', k, {a: round(b, 1) for a, b in v.items()})
# ---- arrow for the pull
ym = S.mat('yellow', (1, .55, .0), rough=.4, emit=1.0); AW = S.link(bpy.data.objects.new('arrow', None)); q = S.box('shaft', (.025, .13, .035), (0, -.065, 0), ym, .006); q.parent = AW; q = S.obj('tip', [(-.0125, 0, -.045), (-.0125, 0, .045), (-.0125, .075, 0), (.0125, 0, -.045), (.0125, 0, .045), (.0125, .075, 0)], [(0, 1, 2), (3, 5, 4), (0, 3, 4), (0, 4, 1), (1, 4, 5), (1, 5, 2), (2, 5, 3), (2, 3, 0)], ym, AW, smooth=False)
for f in range(F(t_pull) - 1, F(t_weak) + 1): t = f / 30; k = S.smooth((t - t_pull - .05) / .2); AW.location = (.02, .12 + .02 * math.sin(t * 9), EZ + HG + .17); AW.scale = (k * .85 + .001,) * 3; AW.keyframe_insert('location', frame=f); AW.keyframe_insert('scale', frame=f)
# ---- see-through forearm, and the bone
XP, BP = V((60, 0, 1)), V((0, 60, 1)); dmm = S.mat('domem', (.010, .050, .10), rough=1, emit=.75); X = XFore(XP); bn = Bone(BP); E_ = {}
for n, p in (('x', XP + V((0, 0, .2))), ('b', BP)):
    d = S.ball('dome', 1, dmm, p, (5, 5, 5), 40); d.visible_shadow = False; E_[n] = [d, S.area(p + V((-1.3, -1.6, 1.5)), p, .7, 55, (1, .95, .88)), S.area(p + V((1.6, .9, .8)), p, .6, 45, (.55, .78, 1)), S.area(p + V((.3, -2.2, -.3)), p, 1.0, 14, (.8, .9, 1))]
for f in range(F(t_weak) - 1, F(t_arm) + 2): t = f / 30; X.set(f, ease((t - t_weak - .18) / .40), t)
rm = S.mat('twist', (.95, .10, .04), rough=.4, emit=1.3); RG = [S.link(bpy.data.objects.new('ring', None)) for _ in range(2)]
for e, z, sg in zip(RG, (.27, -.30), (1, -1)):
    e.location = BP + V((0, 0, z)); a = np.linspace(-2.5, 1.2, 40) * sg; o = S.tube('arc', [(.19 * math.cos(q), .19 * math.sin(q), 0) for q in a], .011, rm); o.parent = e; q, c = a[-1], .19; tx, ty = -math.sin(q) * sg, math.cos(q) * sg; o = S.obj('arct', [(c * math.cos(q) * .84, c * math.sin(q) * .84, 0), (c * math.cos(q) * 1.16, c * math.sin(q) * 1.16, 0), (c * math.cos(q) + tx * .075, c * math.sin(q) + ty * .075, 0), (c * math.cos(q), c * math.sin(q), .03), (c * math.cos(q), c * math.sin(q), -.03)], [(0, 1, 2), (3, 4, 2), (0, 3, 4), (1, 4, 3)], rm, e, smooth=False)
t_cr = t_snap + .12
for f in range(F(t_twist) - 1, F(t_face) + 2):
    t = f / 30; k = max(0, min(1, (t - t_twist) / (t_cr - t_twist))); u = t - t_cr; o = 0 if u < 0 else min(1, .55 + .45 * (1 - math.exp(-u * 9))) ; bn.set(f, -14 * k + (tr(t, .5 * k) if u < 0 else 0), o, u)
    for e, sg in zip(RG, (1, -1)): e.rotation_euler = (0, 0, sg * (t - t_twist) * 1.5); e.keyframe_insert('rotation_euler', frame=f)
# ---- who is on screen when
def vis(L_, sp):
    for o in L_: S.visible(o, sp, DUR)
AL = [(0, t_weak), (t_arm, t_twist), (t_face, DUR + 1)]; vis([*AR_, A.root, B.root, G.e, *[w.o for w in WB]], AL); vis([AW], [(t_pull, t_weak)]); vis([*E_['x'], X.e], [(t_weak, t_arm)]); vis([*E_['b'], *RG, *bn.sh], [(t_twist, t_face)])
for o in (bn.up, bn.lo, bn.whole):
    for f in (0, F(t_twist) - 2, F(t_face)): o.hide_render = True; o.keyframe_insert('hide_render', frame=f)
# ---- cameras
cam = S.camera(45); GZ = EZ + HG; r = lambda *p: V(p)
S.shot(cam, 0, t_even, (r(2.25, 1.05, 1.95), r(0, -.02, 1.26)), (r(2.05, .80, 1.78), r(.06, -.04, 1.22)), lens=33)
S.shot(cam, t_even, t_grip, (r(-1.20, .72, 1.20), r(-.02, -.32, 1.50)), (r(-1.02, .60, 1.14), r(-.04, -.36, 1.53)), lens=30)
S.shot(cam, t_grip, t_pull, (r(-.80, .22, GZ + .20), r(0, 0, GZ - .03)), (r(-.62, .24, GZ + .15), r(0, 0, GZ - .01)), lens=38)
S.shot(cam, t_pull, t_weak, (r(1.25, -.10, GZ + .12), r(0, .03, GZ - .02)), (r(1.02, .02, GZ + .08), r(0, .06, GZ + .01)), lens=36)
S.shot(cam, t_weak, t_arm, (XP + V((.26, -.98, .34)), XP + V((-.02, 0, .185))), (XP + V((.12, -.84, .32)), XP + V((-.03, 0, .195))), lens=38)
S.shot(cam, t_arm, t_lean, (r(1.15, -1.15, 1.72), r(.08, .30, 1.30)), (r(1.05, -1.02, 1.66), r(.08, .32, 1.30)), lens=32)
S.shot(cam, t_lean, t_never, (r(.95, -1.95, 1.98), r(.06, 0, 1.24)), (r(1.15, -1.70, 1.80), r(.12, .02, 1.20)), lens=31)
S.shot(cam, t_never, t_twist, (r(-1.35, 1.75, 1.95), r(.02, .30, 1.30)), (r(-1.05, 1.90, 1.90), r(.04, .32, 1.30)), lens=33)
S.shot(cam, t_twist, t_face, (BP + V((.25, -2.05, .25)), BP), (BP + V((-.20, -1.72, .15)), BP), lens=38)
S.shot(cam, t_face, t_loop, (r(-1.42, -.06, 1.62), r(.02, .16, 1.36)), (r(-1.22, -.10, 1.56), r(.08, .14, 1.32)), lens=33)
S.shot(cam, t_loop, DUR, (r(2.55, 1.40, 2.10), r(0, 0, 1.28)), (r(2.25, 1.05, 1.95), r(0, -.02, 1.26)), lens=33)
import json; json.dump({k: v for k, v in globals().items() if k.startswith('t_') and isinstance(v, (int, float))} | dict(dur=DUR), open(D + '/times.json', 'w'))
S.cli(DUR, D)
