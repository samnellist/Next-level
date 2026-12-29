"""A posable 3D person for Blender (bpy), built from maths so there is no licence problem and he never changes
between shots. Faces -Y, up is +Z, metres. His own left is +X.

    h = Human(outfit='max')                      # or 'kit', shirt=(r,g,b), shorts=..., hair=..., skin=..., height=1.8
    h.pose(run_pose(phase), at=(x, y), yaw=0)    # one pose now
    h.bake(fn, f0, f1)                           # fn(t) -> dict(pose=..., at=..., yaw=..., lift=..., face=...) keyed per frame

A pose is a dict of degrees; anything left out is 0 (standing straight, arms down):
  lean, twist, side       torso forward lean / turn / side bend          head=(nod, turn)
  thighL/R=(forward, out, twist)   kneeL/R=bend   footL/R=toes up(+)/down(-)
  armL/R=(forward, out, twist)     elbowL/R=bend  fist=0..1   jaw=0..1
Feet are put on the ground automatically (lowest foot touches z=0) unless lift= is given."""
import math
import bpy, numpy as np
from mathutils import Matrix, Vector, Euler
from sdf import *

R = math.radians
J = dict(hip=(0, 0, .96), chest=(0, .005, 1.18), neck=(0, .015, 1.50), head=(0, -.005, 1.60), top=(0, 0, 1.84),
         sho=(.185, .015, 1.44), elb=(.375, .02, 1.215), wri=(.545, -.005, 1.01), fin=(.665, -.02, .865),
         thi=(.095, 0, .93), kne=(.105, -.012, .50), ank=(.110, .015, .085), toe=(.118, -.15, .03))
def _m(p, s): return (p[0] * s, p[1], p[2])

BONES = [('hips', 'hip', 'chest', None), ('chest', 'chest', 'neck', 'hips'), ('neck', 'neck', 'head', 'chest'), ('head', 'head', 'top', 'neck')]
SIDE = [('arm', 'sho', 'elb', 'chest'), ('elbow', 'elb', 'wri', 'arm'), ('hand', 'wri', 'fin', 'elbow'),
        ('thigh', 'thi', 'kne', 'hips'), ('knee', 'kne', 'ank', 'thigh'), ('foot', 'ank', 'toe', 'knee')]
WR = dict(hips=.13, chest=.13, neck=.055, head=.10, arm=.05, elbow=.04, hand=.03, thigh=.075, knee=.05, foot=.04)

PRESETS = dict(
    max=dict(top='hoodie', shirt=(.0, .42, .66), trousers='jeans', shorts=(.035, .07, .16), hair=(.12, .05, .02), shoes=(.85, .85, .85), socks=(.8, .8, .8)),
    kit=dict(top='tee', shirt=(.70, .03, .03), trousers='shorts', shorts=(.85, .85, .85), hair=(.05, .025, .012), shoes=(.95, .35, .02), socks=(.70, .03, .03)),
    vest=dict(top='vest', shirt=(.02, .12, .60), trousers='shorts', shorts=(.02, .03, .09), hair=(.03, .02, .012), shoes=(.9, .75, .05), socks=(.9, .9, .9)),
    wetsuit=dict(top='hoodie', shirt=(.012, .014, .018), trousers='jeans', shorts=(.012, .014, .018), hair=(.05, .025, .012), shoes=(.02, .02, .02), socks=(.02, .02, .02)))


def _limb(p, a, b, c, ra, rm, rb, bulge=0, k=.03):
    return smin(cap(p, a, b, ra, rm), cap(p, b, c, rm + bulge, rb), k)


def body_f(p):
    q = [np.abs(p[0]), p[1], p[2]]
    d = ell(p, (0, .0, 1.30), (.165, .108, .20))                                     # ribcage
    d = smin(d, ell(q, (.075, -.062, 1.365), (.095, .055, .07)), .04)                # chest
    d = smin(d, ell(p, (0, .008, 1.09), (.128, .090, .15)), .06)                     # waist
    d = smin(d, ell(p, (0, .012, .955), (.158, .108, .11)), .06)                     # hips
    d = smin(d, ell(q, (.075, .050, .905), (.080, .070, .088)), .04)                  # glutes
    d = smin(d, cap(q, (.05, .015, 1.475), (.175, .015, 1.445), .055, .062), .05)    # traps to shoulders
    d = smin(d, ell(q, (.182, .012, 1.418), (.058, .060, .070)), .03)                # deltoid
    return smin(d, cap(p, (0, .012, 1.44), (0, .0, 1.60), .062, .056), .035)


def arm_f(p):
    q = [np.abs(p[0]), p[1], p[2]]
    d = cap(q, J['sho'], J['elb'], .056, .041); d = smin(d, ell(q, (.275, .0, 1.335), (.046, .044, .06)), .03)
    f = cap(q, J['elb'], (.43, .012, 1.15), .042, .046); f = smin(f, cap(q, (.43, .012, 1.15), J['wri'], .046, .028), .03)
    return smin(d, f, .02)


def hand_f(p):
    q = [np.abs(p[0]), p[1], p[2]]; w = np.array(J['wri']); u = np.array(J['fin']) - w; u /= np.linalg.norm(u)
    side = np.array([0, -1., 0]); d = cap(q, w - u * .02, w + u * .055, .027, .032)
    for i, (o, ln) in enumerate(((-.030, .070), (-.010, .080), (.010, .076), (.029, .060))):
        a = w + u * .070 + side * -o * 1.0; b = a + u * ln * .55 + np.array([-.006, 0, -.006]); c = b + u * ln * .45 + np.array([-.018, 0, -.004])
        d = smin(d, chain(q, [a, b, c], [.0125, .0115, .009], .004), .009)
    a = w + u * .025 + side * .022; return smin(d, chain(q, [a, a + u * .035 + side * .030, a + u * .070 + side * .036], [.016, .0135, .010], .005), .014)


def one_leg(q):
    d = cap(q, J['thi'], J['kne'], .090, .054); d = smin(d, ell(q, (.10, -.030, .70), (.066, .058, .17)), .04)
    s = cap(q, J['kne'], J['ank'], .052, .036); s = smin(s, ell(q, (.108, .036, .36), (.047, .045, .12)), .03)
    return smin(d, s, .03)
def leg_f(p): return one_leg([np.abs(p[0]), p[1], p[2]])


def shoe_f(p):
    q = [np.abs(p[0]), p[1], p[2]]
    d = smin(cap(q, (.112, .045, .045), (.120, -.145, .035), .043, .040), ell(q, (.114, .02, .075), (.042, .055, .045)), .03)
    d = smin(d, ell(q, (.120, -.11, .036), (.046, .075, .034)), .02)
    return both(d, -(p[2] - .004), .008)


HC = (0, -.012, 1.695)
def head_f(p):
    q = [np.abs(p[0]), p[1], p[2]]
    d = ell(p, (0, .012, 1.735), (.079, .098, .092))                                 # skull
    d = smin(d, ell(p, (0, -.022, 1.665), (.064, .073, .080)), .035)                 # face
    d = smin(d, ell(p, (0, -.066, 1.610), (.031, .026, .020)), .024)                 # chin
    d = smin(d, cap(q, (.052, .010, 1.655), (.022, -.060, 1.606), .018, .017), .022) # jaw line
    d = smin(d, ell(q, (.040, -.066, 1.678), (.022, .018, .016)), .020)              # cheekbones
    d = smin(d, ell(q, (.030, -.083, 1.727), (.026, .012, .008)), .014)              # brow ridge
    d = cut(d, ell(q, (.031, -.100, 1.707), (.017, .018, .011)), .012)               # eye sockets
    n = cap(p, (0, -.090, 1.712), (0, -.113, 1.672), .0075, .0115); n = smin(n, ell(q, (.0105, -.100, 1.667), (.0085, .010, .0075)), .006)
    d = smin(d, n, .010)
    d = smin(d, ell(p, (0, -.0885, 1.6465), (.021, .0085, .0055)), .005)             # upper lip
    d = smin(d, ell(p, (0, -.0870, 1.6350), (.019, .0085, .0062)), .005)             # lower lip
    d = cut(d, ell(p, (0, -.090, 1.6408), (.0225, .020, .0014)), .0015)              # mouth line
    e = ell(q, (.083, .012, 1.692), (.012, .020, .031)); e = cut(e, ell(q, (.091, .004, 1.695), (.008, .011, .019)), .004)
    return smin(d, e, .008)


def lids_f(p):  # eyelids hug the eyeball and leave an almond opening
    q = [np.abs(p[0]), p[1], p[2]]; s = L(q[0] - .031, p[1] + .0815, p[2] - 1.707); shell = np.abs(s - .0142) - .0013
    op = ell(q, (.031, -.098, 1.7060), (.0128, .020, .0040)); return cut(shell, op, .0012)


def hair_f(p):
    d = both(head_f(p) - .013, ell(p, (0, .022, 1.752), (.098, .112, .096)), .012)
    face = ell(p, (0, -.125, 1.690), (.074, .068, .082)); d = cut(d, face, .008); d = np.maximum(d, -(p[2] - 1.655 + .25 * np.clip(-p[1] - .0, 0, .1)))
    d = cut(d, ell([np.abs(p[0]), p[1], p[2]], (.088, .004, 1.690), (.02, .026, .036)), .006)
    top = ell(p, (.006, -.020, 1.822), (.072, .088, .026)); d = smin(d, top, .02)
    a = np.arctan2(p[0], p[1] + .02); return d + .0015 * np.sin(a * 23 + 60 * (p[2] - 1.7) + 2 * np.sin(a * 5)) + .0010 * np.sin(p[0] * 210 + p[1] * 80)


def _garments(o):
    fold = lambda p: .0022 * np.sin(p[2] * 41 + 14 * p[0] + 2.2 * np.sin(p[1] * 31)) * np.sin(p[0] * 27 + 3 * np.sin(p[2] * 19)) + .0012 * np.sin(p[2] * 73 + p[1] * 50 + 20 * p[0])
    def top(p):
        q = [np.abs(p[0]), p[1], p[2]]; hoody = o['top'] == 'hoodie'; th = .021 if hoody else .011
        b = (smin(body_f(p), leg_f(p), .05) if hoody else body_f(p)) - th; b = np.maximum(b, .965 - p[2]) if not hoody else np.maximum(b, .90 - p[2])
        if o['top'] != 'vest':
            u = (np.array(J['wri']) - np.array(J['sho'])); u = u / np.linalg.norm(u); along = sum((q[i] - J['sho'][i]) * u[i] for i in range(3))
            sl = arm_f(p) - (.017 if hoody else .012); sl = np.maximum(sl, along - (.545 if hoody else .175)); b = smin(b, sl, .022)
        b = b + fold(p) * (1.2 if hoody else .8)
        b = np.maximum(b, p[2] - (1.52 if hoody else 1.56 if o['top'] == 'tee' else 1.50))
        b = cut(b, cap(p, (0, .0, 1.475), (0, -.03, 1.70), .050 if hoody else .060 if o['top'] != 'vest' else .085, .078 if not hoody else .09), .006)
        if o['top'] == 'vest': b = cut(b, ell(q, (.212, .012, 1.405), (.062, .13, .125)), .008)
        if hoody:
            t = [p[0], p[1], p[2] + .45 * p[1]]; b = smin(b, torus(t, (0, .008, 1.500), .078, .025), .014)          # rolled hood round the neck
            b = smin(b, ell(p, (0, .118, 1.450), (.092, .045, .080)), .03)                                         # hood hanging behind
            b = smin(b, ell(p, (0, -.098, .99), (.105, .030, .055)), .012)                                         # front pocket
            b = smin(b, torus([p[0] * .80, p[1] * 1.10, p[2]], (0, .008, .915), .130, .012), .01)                  # hem
        return b
    lng = o['trousers'] == 'jeans'
    def pelvis(p):                                                       # hips only; the legs turn in it like ball joints
        q = [np.abs(p[0]), p[1], p[2]]; b = smin(np.maximum(body_f(p), p[2] - 1.02), ell(q, (.070, .008, .915), (.088, .092, .078)), .03) - (.013 if lng else .022)
        return np.maximum(b, p[2] - 1.0) + fold(p) * .7
    def trouser(sg):
        def f(p):
            q = [p[0] * sg, p[1], p[2]]; d = one_leg(q); d = smin(d, ell(q, (.088, .014, .915), (.092, .096, .083)), .04) - (.013 if lng else .015 + .050 * np.clip(.86 - p[2], 0, .3))
            return np.maximum(np.maximum(d, (.075 if lng else .60) - p[2]), p[2] - .955) + fold(p) * .8
        return f
    def sock(p): return np.maximum(np.maximum(leg_f(p) - .005, p[2] - (.40 if o.get('long_socks') else .17)), .05 - p[2])
    return top, pelvis, trouser, sock


class Human:
    def __init__(s, outfit='max', name='human', height=1.80, head=1.0, detail=1.0, badge=None, **over):
        import stage
        o = dict(skin=(.60, .30, .185), iris=(.085, .038, .014), **PRESETS[outfit]); o.update(over); s.o = o; s.k = height / 1.84; s.name = name; s.hs = head
        s.root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(s.root); s.root.scale = (s.k,) * 3
        s._armature(); r = .0075 / detail; W = ((-.70, .70), (-.24, .22), (0, 1.60))
        top, pelvis, trouser, sock = _garments(o); sk = o['skin']; M = stage.mat
        def skincol(p):
            c = np.repeat([sk], len(p[0]), 0).astype(float); w = np.exp(-(L(np.abs(p[0]) - .043, p[1] + .075, p[2] - 1.668) / .017) ** 2) * .28 + np.exp(-(L(p[0], p[1] + .115, p[2] - 1.672) / .012) ** 2) * .25
            lip = np.clip(1 - L(p[0] / .0215, (p[2] - 1.6408) / .0098), 0, .30) / .30 * (p[1] < -.07); c = c * (1 - w[:, None]) + np.array([.72, .20, .15]) * w[:, None]
            c = c * (1 - .55 * lip[:, None]) + np.array([.60, .20, .17]) * .55 * lip[:, None]
            stub = np.clip((1.652 - p[2]) / .02, 0, 1) * np.clip((-.02 - p[1]) / .03, 0, 1) * np.clip((p[2] - 1.585) / .01, 0, 1) * o.get('stubble', .12); return c * (1 - stub[:, None]) + np.array([.12, .07, .05]) * stub[:, None]
        skin = M(name + '_skin', None, rough=.48, sss=.12, bump=.05, bscale=220)
        cloth = lambda n, c, b=.25: M(f'{name}_{n}', c, rough=.88, bump=b, bscale=420, sheen=.3)
        arms = lambda p: smin(arm_f(p), hand_f(p), .012)
        s.parts = {}
        def add(n, f, b, res, m, col=None, only=None):
            v, t, c = mesh(f, b, res, col if col else (.8, .8, .8)); s.parts[n] = s._skin(n, v, t, c if col else None, m, only)
        bare_arm = o['top'] != 'hoodie'; bare_leg = o['trousers'] == 'shorts'
        add('hands', (lambda p: smin(smin(arms(p), body_f(p), .03), body_f(p), .01)) if o['top'] == 'vest' else (lambda p: np.maximum(arms(p), (.225 if bare_arm else .50) - np.abs(p[0]))), ((-.70, .70), (-.16, .16), (.80, 1.60)), .0055 / detail, skin, skincol)
        for sd, sg in (('L', 1), ('R', -1)):
            bx = lambda a, b: (a, b) if sg > 0 else (-b, -a); own = ('thigh' + sd, 'knee' + sd, 'foot' + sd)
            if bare_leg: add('leg' + sd, lambda p: one_leg([p[0] * sg, p[1], p[2]]), (bx(-.03, .22), (-.14, .14), (.05, 1.04)), r, skin, skincol, own)
            add('trouser' + sd, trouser(sg), (bx(-.04, .24), (-.18, .2), (.05, 1.04)), .0065 / detail, cloth('bottom', o['shorts']), None, own)
        add('head', lambda p: smin(head_f(p), cap(p, (0, .012, 1.44), (0, .0, 1.62), .060, .055), .022), ((-.11, .11), (-.14, .13), (1.43, 1.86)), .0024 / detail, skin, skincol, ('head', 'neck', 'chest'))
        add('lids', lids_f, ((-.05, .05), (-.10, -.05), (1.685, 1.73)), .00075, skin, skincol, ('head',))
        if o['hair'] is not None: add('hair', hair_f, ((-.12, .12), (-.14, .15), (1.62, 1.87)), .0026 / detail, M(name + '_hair', o['hair'], rough=.72, bump=.35, bscale=260, spec=.18), None, ('head',))
        add('top', top, ((-.66, .66), (-.2, .22), (.86, 1.62)), .0065 / detail, cloth('top', o['shirt'], .35 if o['top'] == 'hoodie' else .2))
        add('pelvis', pelvis, ((-.24, .24), (-.18, .2), (.78, 1.04)), .0065 / detail, cloth('bottom', o['shorts']), None, ('hips',))
        if bare_leg: add('socks', sock, ((-.2, .2), (-.12, .12), (.04, .42)), .006 / detail, cloth('socks', o['socks']))
        add('shoes', shoe_f, ((-.19, .19), (-.21, .11), (-.005, .13)), .0045 / detail, M(name + '_shoe', o['shoes'], rough=.45, coat=.2), None, ('footL', 'footR'))
        s._face(M); s.badge(badge if badge is not None else ('?' if outfit == 'max' else ''))
        s.pose({})

    # ---- rig
    def _armature(s):
        a = bpy.data.armatures.new(s.name + '_rig'); s.rig = bpy.data.objects.new(s.name + '_rig', a); bpy.context.scene.collection.objects.link(s.rig); s.rig.parent = s.root
        bpy.context.view_layer.objects.active = s.rig; bpy.ops.object.mode_set(mode='EDIT'); s.seg = {}
        def nb(n, h, t, par):
            b = a.edit_bones.new(n); b.head, b.tail = h, t; b.parent = a.edit_bones[par] if par else None; s.seg[n] = (np.array(h), np.array(t))
        for n, h, t, par in BONES: nb(n, J[h], J[t], par)
        for sd, sg in (('L', 1), ('R', -1)):
            for n, h, t, par in SIDE: nb(n + sd, _m(J[h], sg), _m(J[t], sg), par if par in ('chest', 'hips') else par + sd)
        nb('jaw', (0, .0, 1.665), (0, -.085, 1.615), 'head'); bpy.ops.object.mode_set(mode='OBJECT')
        s.rest = {b.name: b.matrix_local.to_3x3() for b in a.bones}
        for b in s.rig.pose.bones: b.rotation_mode = 'QUATERNION'

    def _weights(s, v, only):
        names = [n for n in (only or s.seg) if n != 'jaw']; P = [v[:, 0], v[:, 1], v[:, 2]]; W = []
        for n in names:
            a, b = s.seg[n]; base = n.rstrip('LR') if n not in s.seg or n[-1] in 'LR' else n; d = cap(P, a, b, WR.get(base, .05)); w = np.exp(-np.maximum(d, -.03) / .016)
            if not only and n[-1] == 'L' and n[:-1] in WR: w = w * (v[:, 0] > -.002)
            if not only and n[-1] == 'R' and n[:-1] in WR: w = w * (v[:, 0] < .002)
            if n[:-1] in ('elbow', 'hand') : w = w * (np.abs(v[:, 0]) > .22)
            if not only and n[:-1] in ('thigh',): w = w * np.clip((1.02 - v[:, 2]) / .12, 0, 1)
            if n[:-1] in ('knee', 'foot'): w = w * (v[:, 2] < .75)
            if n[:-1] == 'arm': w = w * np.clip((np.abs(v[:, 0]) - .115) / .11, 0, 1) ** 1.3
            if n in ('hips', 'chest'): w = w * (1 - np.clip((np.abs(v[:, 0]) - .235) / .05, 0, 1)) + 1e-9
            if n == 'hips': c = np.exp(-(np.abs(v[:, 0]) / .034) ** 2) * np.clip((v[:, 2] - .72) / .12, 0, 1) * (v[:, 2] < 1.0); w = w + 60 * c ** 1.5   # crotch follows the hips, so striding legs can't pull a strand out of the shorts
            W.append(w)
        W = np.array(W) + 1e-12; W /= W.sum(0); W[W < .015] = 0; return names, W / W.sum(0)

    def _skin(s, n, v, t, c, m, only=None):
        import stage
        o = stage.obj(f'{s.name}_{n}', v, t, m, s.rig, c); names, W = s._weights(v, only)
        jaw = np.zeros(len(v))
        if n == 'head':
            jaw = np.clip((1.6408 - v[:, 2]) / .004, 0, 1) * np.clip((-.005 - v[:, 1]) / .05, 0, 1) * np.clip((v[:, 2] - 1.545) / .03, 0, 1); W = W * (1 - jaw)
        for nm, w in list(zip(names, W)) + ([('jaw', jaw)] if n == 'head' else []):
            g = o.vertex_groups.new(name=nm); q = np.round(w * 60).astype(int)          # quantised: one call per weight level
            for lv in np.unique(q[q > 0]): g.add(np.nonzero(q == lv)[0].tolist(), lv / 60, 'REPLACE')
        md = o.modifiers.new('rig', 'ARMATURE'); md.object = s.rig; md.use_deform_preserve_volume = n not in ('top',); return o

    def _stick(s, o, bone):
        """glue an object (placed in rest-pose coordinates) to a bone"""
        o.parent = s.rig; o.parent_type = 'BONE'; o.parent_bone = bone; b = s.rig.data.bones[bone]
        o.matrix_parent_inverse = (b.matrix_local @ Matrix.Translation((0, b.length, 0))).inverted(); return o

    def _face(s, M):
        import stage
        w = M('eyewhite', (.86, .85, .83), rough=.08, coat=.8); ir = M(s.name + '_iris', s.o['iris'], rough=.15, coat=1); pu = M('pupil', (.004, .004, .004), rough=.05, coat=1); s.eyes = []
        inside = M('mouth_in', (.10, .012, .012), rough=.5); s._stick(stage.ball('mouth', 1, inside, (0, -.062, 1.640), (.020, .020, .010)), 'head')
        s._stick(stage.ball('teeth', 1, M('teeth', (.85, .83, .77), rough=.2, coat=.5), (0, -.0735, 1.6455), (.0155, .010, .0045)), 'head')
        for x in (1, -1):
            e = bpy.data.objects.new('eye', None); bpy.context.scene.collection.objects.link(e); e.location = (.031 * x, -.0815, 1.707); s._stick(e, 'head'); s.eyes.append(e)
            for r, mm, y, sc in ((.0131, w, 0, 1), (.0080, ir, -.0082, .66), (.0042, pu, -.0122, .30)):
                b = stage.ball('eb', r, mm, (0, y, 0), (1, sc if r < .013 else 1, 1), n=24); b.parent = e
        s.brows = []; hc = s.o['hair'] or (.1, .06, .04); bm = M(s.name + '_brow', tuple(c * .8 for c in hc), rough=.8)
        for x in (1, -1):
            u = np.linspace(-1, 1, 14); P = np.c_[x * (.032 + u * .0165), -.1005 + .012 * (u * .5 + .5) ** 2, 1.7315 + .004 * (1 - u ** 2)]
            s.brows.append(s._stick(stage.tube('brow', P, .0038 * (1 - .5 * u ** 2), bm), 'head'))
        s._facekeys = 0

    def badge(s, txt, size=.13):
        """text printed on the chest"""
        if not txt: return
        import stage
        t = stage.text(txt, size, stage.mat('badge', (.92, .92, .92), rough=.8), (0, -.1345, 1.245), extrude=.002); s._stick(t, 'chest'); return t

    # ---- posing
    def _rot(s, pose):
        X = lambda a: Matrix.Rotation(R(a), 3, 'X'); Y = lambda a: Matrix.Rotation(R(a), 3, 'Y'); Z = lambda a: Matrix.Rotation(R(a), 3, 'Z')
        g = lambda k, d=0: pose.get(k, d); out = {}
        ln, tw, sd = g('lean'), g('twist'), g('side')
        out['hips'] = X(g('pitch')) @ Y(g('roll'))
        out['chest'] = Z(tw) @ X(ln) @ Y(sd); nod, turn = g('head', (0, 0)); out['neck'] = X(nod * .4) @ Z(turn * .4); out['head'] = Z(turn * .6) @ X(nod * .6); out['jaw'] = X(g('jaw') * 22)
        for S_, sg in (('L', 1), ('R', -1)):
            f, o, t = (tuple(g('thigh' + S_, (0, 0, 0))) + (0, 0, 0))[:3]; out['thigh' + S_] = X(-f) @ Y(-o * sg) @ Z(t * sg); out['knee' + S_] = X(g('knee' + S_)); out['foot' + S_] = X(-g('foot' + S_))
            f, o, t = (tuple(g('arm' + S_, (0, 6, 0))) + (0, 0, 0))[:3]; d0 = (Vector(_m(J['elb'], sg)) - Vector(_m(J['sho'], sg))).normalized()
            H = d0.rotation_difference(Vector((0, 0, -1))).to_matrix(); out['arm' + S_] = X(-f) @ Y(-o * sg) @ Z(t * sg) @ H
            ax = d0.cross(Vector((0, -1, 0))).normalized(); out['elbow' + S_] = Matrix.Rotation(R(g('elbow' + S_, 8)), 3, ax); out['hand' + S_] = Matrix.Rotation(R(g('hand' + S_, 0)), 3, ax)
        return out

    def _fk(s, rot):
        """model-space point of every bone tail/head for a pose (used for ground contact and checks)"""
        Mx = {}; pts = {}; par = {n: p for n, _, _, p in BONES}
        for S_ in 'LR':
            for n, _, _, p in SIDE: par[n + S_] = p if p in ('chest', 'hips') else p + S_
        for n in par:
            a, b = s.seg[n]; T = Matrix.Translation(Vector(a)) @ rot.get(n, Matrix.Identity(3)).to_4x4() @ Matrix.Translation(-Vector(a)); Mx[n] = (Mx[par[n]] @ T) if par[n] else T
            pts[n] = (Mx[n] @ Vector(a), Mx[n] @ Vector(b))
        s._M = Mx; return pts

    def soles(s):
        out = []
        for S_, sg in (('L', 1), ('R', -1)):
            for c in ((.112, .088, .004), (.122, -.185, .004), (.075, -.12, .004), (.16, -.10, .004)): out.append((s._M['foot' + S_] @ Vector(_m(c, sg))).z)
        return out

    def pose(s, pose, at=(0, 0), yaw=0, lift=None, z=0, tilt=(0, 0), frame=None, look=None):
        """lift=None puts the lowest foot on the ground (z). lift=h puts the hips h metres above their standing height (jumps, falls, swimming)."""
        rot = s._rot(pose); s.pts = s._fk(rot)
        for n, m in rot.items():
            b = s.rig.pose.bones[n]; r = s.rest[n]; b.rotation_quaternion = (r.inverted() @ m @ r).to_quaternion()
            if frame is not None:
                b.keyframe_insert('rotation_quaternion', frame=frame)
        dz = -min(s.soles()) * s.k if lift is None else lift; s.root.location = (at[0], at[1], z + dz); s.root.rotation_mode = 'XYZ'; s.root.rotation_euler = (R(tilt[0]), R(tilt[1]), R(yaw))
        if look is not None:
            for e in s.eyes: e.rotation_euler = (R(-look[1]), 0, R(look[0]))
        if frame is not None:
            s.root.keyframe_insert('location', frame=frame); s.root.keyframe_insert('rotation_euler', frame=frame)
            if look is not None: [e.keyframe_insert('rotation_euler', frame=frame) for e in s.eyes]

    def world(s, bone, end=1):
        """world position of a bone's end after pose() (e.g. put a ball at h.world('footR'))"""
        return Matrix.LocRotScale(s.root.location, s.root.rotation_euler, s.root.scale) @ s.pts[bone][end]

    def bake(s, fn, f0, f1, fps=30):
        for f in range(f0, f1 + 1): s.pose(frame=f, **fn(f / fps))

    def hide(s, on):
        for o in [s.root, *s.root.children_recursive]: o.hide_render = on; o.hide_viewport = on


# ------------------------------------------------------------------ moves (degrees); every one is a function of time or phase
def mix(a, b, k):
    k = max(0, min(1, k)); D = dict(arm=(0, 6, 0), thigh=(0, 0, 0), head=(0, 0), elbow=8); out = {}
    for n in set(a) | set(b):
        base = n[:-1] if n[-1] in 'LR' else n; d = D.get(base, D.get(n, 0)); x, y = a.get(n, d), b.get(n, d)
        if hasattr(d, '__len__'): x, y = (tuple(x) + (0, 0, 0))[:len(d)], (tuple(y) + (0, 0, 0))[:len(d)]; out[n] = tuple(p + (q - p) * k for p, q in zip(x, y))
        else: out[n] = x + (y - x) * k
    return out


def ease(k): k = max(0, min(1, k)); return k * k * (3 - 2 * k)


def seq(t, keys):
    """keys = [(time, pose), ...] -> eased pose at t. This is how to build any custom move."""
    if t <= keys[0][0]: return keys[0][1]
    for (a, p), (b, q) in zip(keys, keys[1:]):
        if t < b: return mix(p, q, ease((t - a) / (b - a)))
    return keys[-1][1]


def idle(t, seed=0): return dict(lean=1.5 + math.sin(t * 1.7 + seed), twist=2 * math.sin(t * .6 + seed), head=(1.5 * math.sin(t * .9 + seed), 5 * math.sin(t * .5 + seed)), armL=(3 + 2 * math.sin(t * 1.7), 9), armR=(2 - 2 * math.sin(t * 1.5), 9), elbowL=14, elbowR=16, thighL=(0, 4), thighR=(0, 4))


def gait(phase, speed=6.0):
    """walk/jog/sprint at `speed` m/s; phase = strides completed (0..1 is left+right). Use stride_len(speed) to stop feet sliding."""
    k = max(0, min(1, (speed - 1.4) / 7)); out = dict(lean=4 + 9 * k, pitch=0)
    for S_, off in (('L', 0), ('R', .5)):
        a = 2 * math.pi * (phase + off); sw = math.sin(a); lifted = max(0, math.cos(a))
        out['thigh' + S_] = ((24 + 26 * k) * sw + 5 + 13 * k, 1); out['knee' + S_] = 8 + 8 * k + (48 + 62 * k) * lifted ** 1.3 * (.75 + .25 * max(0, sw)) + 8 * k * max(0, -sw); out['foot' + S_] = 4 - (18 + 10 * k) * max(0, -sw)
        out['arm' + S_] = (-(22 + 32 * k) * sw - 4, 8, 0); out['elbow' + S_] = 16 + 74 * k + 14 * k * -sw
    out['twist'] = -(5 + 5 * k) * math.sin(2 * math.pi * phase); out['head'] = (-(3 + 7 * k), -out['twist'] * .8); return out


def stride_len(speed): return 1.45 + (4.7 - 1.45) * max(0, min(1, (speed - 1.4) / 9)) ** .85   # metres per full stride (2 steps)
def gait_lift(phase, speed): k = max(0, min(1, (speed - 2.2) / 6)); return .075 * k * abs(math.sin(2 * math.pi * phase + .2)) ** 1.5   # flight phase


KICK = [(-.75, gait(.18, 4)), (-.32, dict(lean=-4, twist=22, thighR=(-34, 12), kneeR=92, footR=-30, thighL=(26, 4), kneeL=20, armL=(18, 72), elbowL=25, armR=(-38, 28), elbowR=40, head=(16, -12))),
        (-.08, dict(lean=6, twist=8, thighR=(8, 9), kneeR=78, footR=-34, thighL=(4, 3), kneeL=26, armL=(-5, 80), elbowL=20, armR=(-10, 32), elbowR=35, head=(22, 0))),
        (0, dict(lean=10, twist=-4, thighR=(24, 4), kneeR=22, footR=-36, thighL=(-5, 2), kneeL=22, armL=(-22, 72), elbowL=22, armR=(14, 34), elbowR=30, head=(20, 4))),
        (.28, dict(lean=2, twist=-26, thighR=(72, -14), kneeR=14, footR=-30, thighL=(-10, 2), kneeL=8, footL=-22, armL=(30, 40), elbowL=30, armR=(-26, 44), elbowR=22, head=(6, 10))), (.75, gait(.05, 2))]
JUMP = [(-.55, dict()), (-.22, dict(lean=34, thighL=(72, 5), thighR=(72, 5), kneeL=92, kneeR=92, footL=22, footR=22, armL=(-58, 14), armR=(-58, 14), elbowL=12, elbowR=12, head=(-18, 0))),
        (0, dict(lean=2, thighL=(-4, 3), thighR=(-4, 3), kneeL=3, kneeR=3, footL=-42, footR=-42, armL=(165, 8), armR=(165, 8), elbowL=14, elbowR=14, head=(-14, 0))),
        (.35, dict(lean=4, thighL=(18, 4), thighR=(6, 4), kneeL=38, kneeR=30, footL=-28, footR=-28, armL=(172, 10), armR=(140, 18), elbowL=12, elbowR=20, head=(-20, 0)))]
THROW = [(-.70, dict(twist=0, armR=(40, 20), elbowR=90)), (-.30, dict(lean=-8, twist=-52, thighL=(38, 6), kneeL=34, thighR=(-14, 8), kneeR=22, armR=(28, 96), elbowR=78, armL=(82, 18), elbowL=18, head=(0, 45))),
         (-.06, dict(lean=12, twist=12, thighL=(24, 4), kneeL=16, thighR=(-24, 6), kneeR=28, footR=-26, armR=(120, 72), elbowR=64, armL=(-20, 26), elbowL=70, head=(4, -8))),
         (.02, dict(lean=20, twist=30, thighL=(22, 4), kneeL=14, thighR=(-28, 6), kneeR=26, footR=-34, armR=(150, 34), elbowR=8, armL=(-32, 24), elbowL=80, head=(6, -20))),
         (.32, dict(lean=38, twist=48, thighL=(34, 4), kneeL=30, thighR=(-22, 6), kneeR=30, footR=-36, armR=(48, -18), elbowR=12, armL=(-30, 30), elbowL=70, head=(-12, -30)))]
CHEER = lambda t: dict(lean=-5, armL=(168 + 8 * math.sin(t * 9), 22), armR=(168 - 8 * math.sin(t * 9), 22), elbowL=20, elbowR=20, head=(-12, 0), jaw=.8, thighL=(3, 7), thighR=(3, 7), kneeL=5, kneeR=5)
FALL = lambda t: dict(lean=-16, armL=(70 + 35 * math.sin(t * 7), 80), armR=(70 + 35 * math.sin(t * 7 + 2), 80), elbowL=35, elbowR=35, thighL=(38 + 26 * math.sin(t * 5), 14), thighR=(38 + 26 * math.sin(t * 5 + 2.4), 14), kneeL=55, kneeR=70, head=(18, 0), jaw=1)
THINK = lambda t: dict(armR=(62, 4, 30), elbowR=128, armL=(26, 6, 40), elbowL=95, head=(4, 10 + 3 * math.sin(t)), thighL=(0, 5), thighR=(0, 5))
SQUAT = lambda k: mix({}, dict(lean=30, thighL=(98, 12), thighR=(98, 12), kneeL=112, kneeR=112, footL=22, footR=22, armL=(88, 6), armR=(88, 6), head=(-22, 0)), k)


def run(h, dist, t0, t1, x=0, speed=None, start_y=0, seed=0):
    """make h run toward -Y following dist(t) metres (e.g. stage.race_pos(9.58)); feet match the ground speed so they don't slide"""
    f0, f1 = round(t0 * 30), round(t1 * 30); ph = seed; last = dist(t0)
    for f in range(f0, f1 + 1):
        t = f / 30; d = dist(t); v = speed or max(1.4, (dist(t + .05) - dist(max(0, t - .05))) / .1); ph += (d - last) / stride_len(v); last = d
        moving = min(1, d / 1.5) if d < 1.5 else 1
        h.pose(mix(idle(t, seed), gait(ph, v), moving), at=(x, start_y - d), z=gait_lift(ph, v) * moving, frame=f)


def strike(h, ball, t_hit, t0, t1, yaw=180, contact=(-.055, -.10), moves=KICK, run_dir=None, v=3.4, slow=None, foot='R'):
    """bake a kick whose foot really meets the ball: at t_hit the kicking foot is at ball + contact (x right, y towards the kick, seen from behind),
    and the standing foot stays planted on one spot. contact=(+.09,-.09) = inside-of-the-foot curl. run_dir = run-up direction in degrees from the
    kick direction (default 30, coming from the side). slow = fn(video time) -> action time, for slow motion."""
    c, s_ = math.cos(R(yaw + 180)), math.sin(R(yaw + 180)); rot = lambda x, y: Vector((c * x - s_ * y, s_ * x + c * y, 0)); st = 'L' if foot == 'R' else 'R'
    def foot_at(tt, S_): h.pose(seq(tt, moves), at=(0, 0), yaw=yaw); a, b = h.world('foot' + S_, 0), h.world('foot' + S_, 1); return a.lerp(b, .55)
    hit = Vector(ball) + rot(*contact) - foot_at(0, foot); lock = hit + foot_at(0, st); PL, PR = -.17, .13
    d = rot(math.sin(R(run_dir if run_dir is not None else 30)), math.cos(R(run_dir if run_dir is not None else 30)))
    def root(tt): q = max(PL, min(PR, tt)); p = lock - foot_at(q, st); return p + d * v * min(0, tt - PL) + rot(0, 1) * 1.1 * (1 - math.exp(-max(0, tt - PR) * 2.2))
    sg = slow or (lambda t: t); L_ = stride_len(v + .8)
    for f in range(round(t0 * 30), round(t1 * 30) + 1):
        tt = sg(f / 30) - t_hit; p = root(tt); pose = seq(tt, moves)
        if tt < -.40: pose = mix(gait(.18 + (tt + .75) * v / L_, v + .8), pose, ease((tt + .75) / .35)); 
        if tt > .45: pose = mix(pose, idle(tt), ease((tt - .45) / .5))
        h.pose(pose, at=(p.x, p.y), yaw=yaw, frame=f)
