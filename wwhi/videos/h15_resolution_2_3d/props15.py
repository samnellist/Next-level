"""Part 2 kit: treadmill with a moving belt, gym room, TV with a little space cartoon that only plays while he runs, stacks of weight plates, firework rocket."""
import math, os, sys
import numpy as np, bpy
from mathutils import Vector, Matrix
HERE_ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(1, os.path.join(HERE_, '..', 'h14_resolution_3d'))
from props14 import *
from props14 import disc
DECK = .17; REAR, FRONT = .95, -.95

class Treadmill:
    def __init__(s):
        s.e = S.link(bpy.data.objects.new('tread', None)); fr = S.mat('tframe', (.05, .055, .065), rough=.4, coat=.3); gy = S.mat('tgrey', (.45, .47, .50), rough=.3, metal=.7); bl = S.mat('tbelt', (.018, .018, .02), rough=.85, bump=.6, bscale=300); ln = S.mat('tline', (.80, .80, .80), rough=.8)
        O = [S.box('base', (.86, 2.02, .12), (0, 0, .085), fr, .03), S.box('belt', (.56, 1.90, .02), (0, 0, DECK - .010), bl, .004), S.box('hood', (.86, .30, .20), (0, -1.02, .16), fr, .05)] + [S.box('rail', (.11, 1.92, .035), (x, 0, DECK + .004), gy, .01) for x in (-.36, .36)]
        O += [S.tube('post', [(x, -1.02, .15), (x, -.98, .6), (x, -.90, 1.12)], .028, gy) for x in (-.40, .40)] + [S.box('console', (.80, .10, .26), (0, -.92, 1.17), fr, .04, (-25, 0, 0)), S.box('cs', (.34, .012, .13), (0, -.872, 1.20), S.mat('cscreen', (.05, .55, .75), emit=1.2), .004, (-25, 0, 0))] + [S.tube('grip', [(x, -.90, 1.10), (x, -.70, 1.08), (x, -.48, 1.05)], .020, fr) for x in (-.40, .40)]
        s.L = [S.box('mark', (.54, .035, .003), (0, 0, DECK + .0015), ln) for _ in range(5)]
        for o in O + s.L: o.parent = s.e
        s.O = O + s.L
    def belt(s, d, f):
        """d = metres the belt has moved (towards +Y)"""
        for i, o in enumerate(s.L): o.location.y = -.86 + ((d + i * .38) % 1.9) * .905; o.keyframe_insert('location', frame=f)

class Show:
    """a TV showing a rocket dodging a meteor. Local: x right, z up, picture faces -Y. Everything is really modelled just in front of the screen"""
    W, H = 1.56, .90
    def __init__(s, at, yaw=180):
        s.e = S.link(bpy.data.objects.new('tv', None)); s.e.location = at; s.e.rotation_euler = (0, 0, R(yaw)); e = lambda n, c, k: S.mat(n, c, rough=1, emit=k); bz = S.mat('bezel', (.012, .012, .015), rough=.3, coat=.4); W, H = s.W, s.H
        fixed = [S.box('case', (W + .08, .05, H + .08), (0, .035, 0), bz, .015), S.tube('stand', [(0, .06, -.4), (0, .06, -1.0), (0, .06, -1.6)], .04, bz), S.box('foot', (.7, .5, .03), (0, .06, -1.6), bz, .01)]
        s.off = [S.box('dark', (W, .004, H), (0, -.030, 0), S.mat('dark', (.008, .009, .012), rough=.12, coat=.6))] + [S.box('pause', (.07, .004, .26), (x, -.034, 0), e('pausem', (.9, .9, .92), 1.1), .004) for x in (-.075, .075)]
        s.on = [S.box('space', (W, .002, H), (0, .004, 0), e('spacem', (.010, .014, .085), 1.3))]; rg = np.random.default_rng(4); s.st = []
        for i in range(34): o = S.box('star', (.012 + .010 * (i % 3), .002, .010), (0, .001, rg.uniform(-H / 2 + .03, H / 2 - .03)), e('starm', (1, 1, .85), 3)); s.st.append((o, rg.uniform(0, 1), .35 + .35 * (i % 3)))
        s.on += [o for o, *_ in s.st]; s.pl = S.ball('planet', .13, e('planetm', (.55, .16, .75), .9), (.58, -.002, .27), (1, .01, 1), 32); s.on.append(s.pl)
        s.ro = S.link(bpy.data.objects.new('rkt', None)); wh, rd, cy, fl, yl = e('rw', (.80, .80, .84), .45), e('rr', (.90, .03, .02), .6), e('rc', (.03, .40, .85), .7), e('rf', (1, .38, .02), 4), e('ry', (1, .85, .2), 6)
        P = [S.ball('body', .10, wh, (0, -.004, 0), (1.9, .03, .72), 28), S.obj('nose', [(.085, -.008, .060), (.085, -.008, -.060), (.225, -.008, 0)], [(0, 1, 2)], rd, smooth=False), S.obj('fin', [(-.08, -.003, .05), (-.20, -.003, .15), (-.17, -.003, .02)], [(0, 1, 2)], rd, smooth=False), S.obj('fin', [(-.08, -.003, -.05), (-.20, -.003, -.15), (-.17, -.003, -.02)], [(0, 1, 2)], rd, smooth=False), S.ball('port', .034, cy, (.02, -.010, .005), (1, .05, 1), 20)]
        s.fl = [S.obj('flame', [(0, 0, .045), (0, 0, -.045), (-.20, 0, 0)], [(0, 1, 2)], fl, smooth=False), S.obj('flame', [(0, -.002, .024), (0, -.002, -.024), (-.11, -.002, 0)], [(0, 1, 2)], yl, smooth=False)]
        for o in P + s.fl: o.parent = s.ro
        for o in s.fl: o.location = (-.175, 0, 0)
        s.me = S.link(bpy.data.objects.new('met', None)); Q = [S.sculpt('rock', lambda p: ell(p, (0, 0, 0), (.17, .17, .16)) + .018 * np.sin(p[0] * 38 + 1) * np.sin(p[2] * 34), ((-.21, .21), (-.21, .21), (-.21, .21)), .012, e('rockm', (.36, .15, .06), .5))]; Q[0].scale.y = .03; Q += [S.ball('crater', q, e('cratm', (.13, .05, .025), .3), (x, -.010, z), (1, .06, .9), 16) for x, z, q in ((-.05, .05, .042), (.06, -.03, .032), (-.03, -.08, .024), (.07, .07, .020))]; Q += [S.obj('trail', [(.10, .002, .13), (.10, .002, -.13), (.40, .002, .05)], [(0, 1, 2)], e('trailm', (1, .22, .01), 1.6), smooth=False)]
        for o in Q: o.parent = s.me
        s.on += P + s.fl + Q; s.fixed = fixed; s.O = fixed + s.off + s.on
        for o in fixed + s.off + s.on[:1] + [o for o, *_ in s.st] + [s.pl, s.ro, s.me]: o.parent = s.e
        s.lt = S.link(bpy.data.objects.new('glow', bpy.data.lights.new('glow', 'AREA')), s.e); s.lt.data.size = 1.2; s.lt.data.color = (.35, .5, 1); s.lt.location = (0, -.06, 0); s.lt.rotation_euler = (R(90), 0, 0)
    def frame(s, f, q, on):
        """q = show time in seconds; at q = 2.2 the meteor is a hair from the nose"""
        for o, u, v in s.st: x = s.W / 2 - .02 - ((u + q * v) % 1) * (s.W - .04); o.location.x = x; o.keyframe_insert('location', index=0, frame=f)
        u = q - 2.2; dodge = ease((u + .02) / .38); s.ro.location = (-.30 + .03 * math.sin(q * 2.2), -.004, -.05 + .02 * math.sin(q * 5) + .27 * dodge - .20 * ease((u - .7) / .8)); s.ro.rotation_euler = (0, -.55 * math.sin(math.pi * max(0, min(1, u / .5))) + .25 * math.sin(math.pi * max(0, min(1, (u - .7) / .8))), 0)
        mx = .115 - (u * .62 if u < 0 else u * .95); s.me.location = (mx, -.006, -.06 - .06 * dodge); s.me.rotation_euler = (0, 0, 0); inside = -.55 < mx < .36; s.me.scale = (1,) * 3 if inside else (.001,) * 3
        for i, o in enumerate(s.fl): o.scale = (1 + .35 * math.sin(q * 47 + i), 1, 1 + .1 * math.sin(q * 39)); o.keyframe_insert('scale', frame=f)
        for o in (s.ro, s.me): o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f); o.keyframe_insert('scale', frame=f)
        for o in s.off: o.hide_render = on; o.keyframe_insert('hide_render', frame=f)
        s.lt.data.energy = 26 if on else 0; s.lt.data.keyframe_insert('energy', frame=f)

def gym():
    """back wall at x -2.6 (behind him in side views), front wall behind the TV at y -3.3"""
    w = S.mat('gwall', (.62, .17, .075), rough=.9); st = S.mat('gstripe', (.88, .84, .78), rough=.9); fl = S.mat('gfloor', (.075, .085, .10), rough=.65, bump=.5, bscale=60); O = [S.box('gf', (14, 16, .1), (2, 1, -.05), fl), S.box('gw1', (.1, 16, 6), (-2.65, 1, 3), w), S.box('gw2', (14, .1, 6), (3, -3.35, 3), w), S.box('gs1', (.02, 16, .16), (-2.59, 1, 2.15), st), S.box('gs2', (14, .02, .16), (3, -3.29, 2.15), st), S.box('gb', (14, .1, 6), (3, 6, 3), w)]
    rk = S.mat('rack', (.03, .03, .035), rough=.5); O += [S.box('shelf', (.42, 2.6, .05), (-2.33, .2, z), rk, .01) for z in (.45, .88)] + [S.box('rleg', (.38, .06, .95), (-2.33, y, .47), rk, .01) for y in (-1.05, 1.45)]; col = ((.95, .55, .04), (.05, .45, .75), (.10, .60, .25), (.80, .05, .05))
    for zi, z in enumerate((.475, .905)):
        for i in range(6):
            m = S.mat(f'db{(i + zi) % 4}', col[(i + zi) % 4], rough=.6); y = -.82 + i * .41; r_ = .085 + .007 * (5 - i if zi else i)
            for dx in (-.10, .10): d = disc(-2.33 + dx, .045, r_, m, 28); d.location = (0, y, z + r_); O.append(d)
            O.append(S.tube('dh', [(-2.43, y, z + r_), (-2.33, y, z + r_), (-2.23, y, z + r_)], .016, S.mat('steel', (.62, .64, .67), rough=.25, metal=.9)))
    L_ = [S.area((1.8, -2.4, 3.6), (0, 0, 1.0), 2.0, 170, (1, .95, .88)), S.area((2.4, 2.8, 3.4), (0, .3, .9), 1.8, 120, (.85, .92, 1)), S.area((-1.2, 0, 4.0), (-2.4, .3, 1), 1.6, 60, (1, .95, .9))]; return O + L_

class Rocket:
    def __init__(s):
        s.e = S.link(bpy.data.objects.new('frocket', None)); O = [S.tube('st', [(0, 0, -.62), (0, 0, -.2), (0, 0, .16)], .008, S.mat('stick', (.55, .36, .16), rough=.8)), S.sculpt('rk', lambda p: smin(cap(p, (.026, 0, .02), (.026, 0, .24), .030, .030), cap(p, (.026, 0, .25), (.026, 0, .34), .034, .002), .006), ((-.02, .08), (-.05, .05), (-.03, .37)), .004, S.mat('rktm', (.85, .04, .05), rough=.4, coat=.3))]; s.O = O
        s.sp = [S.ball('spark', .05, S.mat('sparkm', (1, .62, .18), emit=26), (.026, 0, -.05), (.6, .6, 1.5), 12)]; s.sp += [S.ball('tr', .02, S.mat('trm', (1, .42, .08), emit=12), n=8) for _ in range(26)]
        for o in O + s.sp[:1]: o.parent = s.e
