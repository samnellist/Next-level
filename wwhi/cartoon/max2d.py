"""Max, the channel mascot, in 2D (matches images/mascot_options.png, upgraded).

draw_max(c, x, y, s, pose, t, expr=None, flip=False)
  x, y  = feet position on screen, s = scale (1.0 ~ 600 px tall)
  pose  = 'stand' 'wave' 'cheer' 'think' 'shocked' 'point' 'run' 'jump' 'flex' 'lift' 'sore' 'tired' 'shrug' 'walk'
  expr  = 'happy' 'grin' 'shocked' 'think' 'sad' 'tired' 'determined' 'wow' (default per pose)
Poses use 2-bone IK on hand/foot targets, so new poses are easy to add.
"""
import math
from toon import *

CYAN = '#3ec8f0'; CYAN_D = '#1f9fd0'; CYAN_L = '#8fe4ff'
SKIN = '#f0c09a'; SKIN_D = '#d99c78'
HAIR = '#4a2b17'; HAIR_D = '#33190b'
NAVY = '#24305e'; NAVY_D = '#18204a'
SHOE = '#f5f7fb'; SOLE = '#3ec8f0'
IRIS = '#5a3418'

UPPER_ARM, LOWER_ARM = 100, 96
UPPER_LEG, LOWER_LEG = 112, 108
HIP_Y = -228
SHOULDER = (66, -392)


def ik(ax, ay, tx, ty, l1, l2, bend=1):
    """2-bone IK in screen coords; returns elbow (x,y) and clamped end."""
    dx, dy = tx - ax, ty - ay; d = math.hypot(dx, dy)
    d = max(1e-3, min(d, l1 + l2 - 1e-3))
    ang = math.atan2(dy, dx)
    cos_a = clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)
    a = ang + bend * math.acos(cos_a)
    ex, ey = ax + math.cos(a) * l1, ay + math.sin(a) * l1
    ux, uy = (tx - ax), (ty - ay); n = math.hypot(ux, uy) or 1
    end = (ax + ux / n * d, ay + uy / n * d)
    return (ex, ey), end


DEFAULT_EXPR = dict(stand='happy', wave='grin', cheer='wow', think='think', shocked='shocked', point='grin', run='determined',
                    jump='wow', kick='determined', flex='determined', lift='determined', sore='sad', tired='tired', shrug='think', walk='happy')


def pose_targets(pose, t):
    """returns dict: hands (l, r) targets, feet (l, r), bends, body offsets"""
    b = math.sin(t * 2.2) * 4  # breathing
    P = dict(hl=(-92, -205), hr=(92, -205), fl=(-36, 0), fr=(36, 0), bend_l=1, bend_r=-1, lean=0.0, dy=b * 0.5, tilt=0.0,
             leg_bend_l=1, leg_bend_r=-1, lift_l=0, lift_r=0)
    if pose == 'stand':
        P['hl'] = (-94, -200 + b); P['hr'] = (94, -200 + b); P['tilt'] = math.sin(t * 1.3) * 2
    elif pose == 'walk':
        ph = t * 7; sw = math.sin(ph)
        P['fl'] = (-30 + 40 * sw, -max(0, math.cos(ph)) * 22); P['fr'] = (30 - 40 * sw, -max(0, -math.cos(ph)) * 22)
        P['hl'] = (-92 - 30 * sw, -205); P['hr'] = (92 + 30 * sw, -205); P['dy'] = -abs(math.cos(ph)) * 8
    elif pose == 'wave':
        w = math.sin(t * 9) * 26
        P['hr'] = (150 + w, -585); P['bend_r'] = 1; P['hl'] = (-94, -205); P['tilt'] = -4
    elif pose == 'cheer':
        hop = abs(math.sin(t * 6)); P['dy'] = -hop * 40
        P['hl'] = (-215, -585 - hop * 15); P['hr'] = (215, -585 - hop * 15); P['bend_l'] = -1; P['bend_r'] = 1
        P['fl'] = (-40, -hop * 30); P['fr'] = (40, -hop * 30)
    elif pose == 'think':
        P['hr'] = (34, -455); P['bend_r'] = 1; P['hl'] = (40, -290); P['bend_l'] = -1; P['tilt'] = 8 + math.sin(t * 1.5) * 2
    elif pose == 'shocked':
        tr = math.sin(t * 40) * 2
        P['hl'] = (-108 + tr, -470); P['hr'] = (108 - tr, -470); P['bend_l'] = -1; P['bend_r'] = 1; P['dy'] = -6
    elif pose == 'point':
        P['hr'] = (225, -430 + math.sin(t * 3) * 6); P['bend_r'] = 1; P['hl'] = (-60, -230); P['tilt'] = -3
    elif pose == 'shrug':
        P['hl'] = (-165, -330); P['hr'] = (165, -330); P['bend_l'] = -1; P['bend_r'] = 1; P['tilt'] = 6
    elif pose == 'run':
        ph = t * 11; sw = math.sin(ph)
        P['fl'] = (-20 + 75 * sw, -max(0, math.cos(ph)) * 70); P['fr'] = (20 - 75 * sw, -max(0, -math.cos(ph)) * 70)
        P['leg_bend_l'] = -1; P['leg_bend_r'] = -1
        P['hl'] = (-70 - 60 * sw, -290 - abs(sw) * 40); P['hr'] = (70 + 60 * sw, -290 - abs(sw) * 40)
        P['dy'] = -abs(math.cos(ph)) * 22; P['lean'] = 6
    elif pose == 'jump':
        k = (math.sin(t * 5) + 1) / 2; P['dy'] = -k * 120
        P['hl'] = (-210, -575); P['hr'] = (210, -575); P['bend_l'] = -1; P['bend_r'] = 1
        P['fl'] = (-50, -k * 120 + 20 * (1 - k)); P['fr'] = (50, -k * 120 + 20 * (1 - k))
    elif pose == 'flex':
        pump = math.sin(t * 5) * 8
        P['hl'] = (-185, -545 - pump); P['hr'] = (185, -545 - pump); P['bend_l'] = 1; P['bend_r'] = -1
        P['fl'] = (-55, 0); P['fr'] = (55, 0)
    elif pose == 'lift':
        k = (math.sin(t * 3.2) + 1) / 2
        P['hl'] = (-175, -440 - 180 * k); P['hr'] = (175, -440 - 180 * k); P['bend_l'] = -1; P['bend_r'] = 1
        P['fl'] = (-60, 0); P['fr'] = (60, 0); P['dy'] = 6 * (1 - k)
    elif pose == 'sore':
        P['hr'] = (75, -260); P['bend_r'] = -1; P['hl'] = (-110, -150); P['lean'] = 14; P['tilt'] = 10; P['dy'] = 18
        P['fl'] = (-50, 0); P['fr'] = (40, 0)
    elif pose == 'kick':
        k = (t % 1.4) / 1.4   # 0-0.45 wind-up, 0.45-0.6 strike, then follow-through
        if k < 0.45: u = ease(k / 0.45); fx, fy = lerp(36, -70, u), lerp(0, -150, u); lean = lerp(0, -10, u)
        elif k < 0.6: u = ease_out((k - 0.45) / 0.15); fx, fy = lerp(-70, 190, u), lerp(-150, -230, u); lean = lerp(-10, 12, u)
        else: u = ease((k - 0.6) / 0.4); fx, fy = lerp(190, 36, u), lerp(-230, 0, u); lean = lerp(12, 0, u)
        P['fr'] = (fx, fy); P['leg_bend_r'] = -1 if fx < 0 else 1
        P['hl'] = (-200, -360); P['hr'] = (130, -250); P['bend_l'] = -1; P['lean'] = lean; P['fl'] = (-50, 0)
    elif pose == 'swing':   # two-handed golf swing; t drives the phase (see swing_angle)
        a = swing_angle(t)
        hx, hy = 0 + math.cos(a) * 200, -392 + math.sin(a) * 200
        P['hl'] = (hx - 10, hy); P['hr'] = (hx + 10, hy); P['bend_l'] = -1; P['bend_r'] = 1
        P['fl'] = (-60, 0); P['fr'] = (60, 0); P['lean'] = math.cos(a) * 6; P['tilt'] = 8
    elif pose == 'bowl':   # fast-bowling windmill: right arm circles over the top
        a = -math.pi / 2 + (t * 7) % (2 * math.pi)
        P['hr'] = (math.cos(a) * 230, -440 + math.sin(a) * 230); P['bend_r'] = 1
        P['hl'] = (-200, -420); P['bend_l'] = -1; P['lean'] = 10 + 6 * math.sin(a); P['fl'] = (-60, 0); P['fr'] = (70, -30)
        DEFAULT_EXPR.setdefault('bowl', 'determined')
    elif pose == 'throw':   # overarm throw: arm cocks back, then whips forward and up
        k = (t % 1.4) / 1.4
        if k < 0.5: u = ease(k / 0.5); hx, hy = lerp(92, -230, u), lerp(-205, -420, u)
        elif k < 0.65: u = ease_out((k - 0.5) / 0.15); hx, hy = lerp(-230, 230, u), lerp(-420, -520, u)
        else: u = ease((k - 0.65) / 0.35); hx, hy = lerp(230, 92, u), lerp(-520, -205, u)
        P['hr'] = (hx, hy); P['bend_r'] = 1; P['hl'] = (160, -380); P['bend_l'] = -1
        P['lean'] = -8 if k < 0.5 else 10; P['fl'] = (-70, 0); P['fr'] = (60, 0)
    elif pose == 'squat':   # deep squat, arms hanging
        P['dy'] = 130; P['fl'] = (-80, 0); P['fr'] = (80, 0); P['hl'] = (-100, -70); P['hr'] = (100, -70); P['lean'] = 6
    elif pose == 'tired':
        P['hl'] = (-80, -160); P['hr'] = (80, -160); P['lean'] = 10; P['tilt'] = 14 + math.sin(t * 1.2) * 3; P['dy'] = 22
    return P


def _hand(c, x, y, r=18):
    circle(c, x, y, r, SKIN, lw=5)


def _shoe(c, x, y, flip=1):
    with at(c, x, y):
        rrect(c, -30 * flip - (0 if flip > 0 else 0), -20, 60, 26, 13, SHOE, lw=5, cel=False)
        line(c, [(-26, 4), (26, 4)], 5, SOLE)


def swing_angle(t):
    """club/hands angle (radians, screen coords) over a 2.2 s swing loop: back-swing, strike, follow-through"""
    k = (t % 2.2) / 2.2
    if k < 0.45: return math.radians(lerp(90, 210, ease(k / 0.45)))           # wind up over the right shoulder
    if k < 0.6: return math.radians(lerp(210, 60, ease_in((k - 0.45) / 0.15)))  # fast strike down through the ball
    if k < 0.8: return math.radians(lerp(60, -30, ease_out((k - 0.6) / 0.2)))   # follow through
    return math.radians(lerp(-30, 90, ease((k - 0.8) / 0.2)))


TALK = None   # set to a function t -> mouth openness 0..1 to make Max speak (lip-sync)


def draw_max(c, x, y, s=1.0, pose='stand', t=0.0, expr=None, flip=False, look=(0, 0), blink=True, helmet=False, talk=True, tg=None, bib=None, medal_=False):
    expr = expr or DEFAULT_EXPR.get(pose, 'happy')
    P = pose_targets(pose, t)
    with at(c, x, y, s=s, sy=s):
        if flip: c.scale(-1, 1)
        ground_shadow(c, 0, 4, 120, 18, a=0.25)
        with at(c, 0, P['dy']):
            hip = (0, HIP_Y)
            # legs (behind torso)
            for side, fx_, fy_, bend, lift in (('l', *P['fl'], P['leg_bend_l'], P['lift_l']), ('r', *P['fr'], P['leg_bend_r'], P['lift_r'])):
                hx = -30 if side == 'l' else 30
                tx, ty = fx_, fy_ - 10 - P['dy']
                knee, end = ik(hx, HIP_Y, tx, ty, UPPER_LEG, LOWER_LEG, bend)
                limb(c, [(hx, HIP_Y), knee, end], 40, NAVY, lw=5)
                _shoe(c, end[0] + (8 if side == 'r' else -8), end[1] + 8, 1)
            with at(c, 0, HIP_Y, rot=P['lean']):
                if helmet:  # life-support backpack
                    rrect(c, -110, -190, 220, 170, 30, '#d8dde8', lw=6)
                    rrect(c, 70, -230, 26, 60, 8, '#8d99ae', lw=4, cel=False)
                # torso hoodie
                torso = path_poly([(-86, 20), (-92, -120), (-70, -172), (70, -172), (92, -120), (86, 20)], True, smooth=0.0)
                tp = skia.Path(); tp.addRRect(skia.RRect.MakeRectXY(skia.Rect(-90, -176, 90, 24), 40, 40))
                shadow = skia.Path(); shadow.addRect(skia.Rect(40, -200, 120, 40))
                blob(c, tp, CYAN, True, 6, 1.0, (shadow, CYAN_D))
                # pocket + hem
                pk = skia.Path(); pk.addRRect(skia.RRect.MakeRectXY(skia.Rect(-58, -36, 58, 8), 16, 16))
                c.drawPath(pk, paint(CYAN_D)); c.drawPath(pk, paint(INK, stroke=4))
                line(c, [(-86, 6), (86, 6)], 4, INK, 0.5)
                # "?" logo
                text(c, '?', 0, -92, 92, '#ffffff', ink=True, lw=7)
                if bib is not None:   # race number pinned over the pocket
                    rrect(c, -56, -52, 112, 66, 8, '#ffffff', lw=5, cel=False)
                    text(c, str(bib), 0, -19, 44, INK, ink=False)
                if medal_:
                    line(c, [(-40, -172), (0, -110)], 10, '#ef476f'); line(c, [(40, -172), (0, -110)], 10, '#4361ee')
                    circle(c, 0, -90, 30, '#ffd166', lw=5)
                # strings
                line(c, [(-18, -168), (-22, -128)], 5, '#ffffff'); line(c, [(18, -168), (22, -128)], 5, '#ffffff')
                # head
                with at(c, 0, -300, rot=P['tilt']):
                    mo = TALK(tg if tg is not None else t) if (talk and TALK) else None
                    draw_head(c, expr, t, look, blink, mouth_open=mo)
                    if helmet:
                        c.drawCircle(0, 0, 172, paint('#bfe8ff', 0.16))
                        arc(c, 0, 0, 150, 150, 200, 60, 14, '#ffffff', 0.55)
                        c.drawCircle(-90, -90, 12, paint('#ffffff', 0.7))
                        c.drawCircle(0, 0, 172, paint(INK, stroke=6))
                        c.drawCircle(0, 0, 166, paint('#e8f7ff', 0.5, stroke=4))
                # arms (in torso space, shoulders)
                for side in ('l', 'r'):
                    sx = -SHOULDER[0] if side == 'l' else SHOULDER[0]; sy = SHOULDER[1] - HIP_Y
                    hx, hy = P['h' + side]; hy = hy - HIP_Y
                    elbow, hand = ik(sx, sy, hx, hy, UPPER_ARM, LOWER_ARM, P['bend_' + side])
                    limb(c, [(sx, sy), elbow, hand], 34, CYAN, lw=5)
                    circle(c, hand[0], hand[1] - 2, 15, CYAN_D, lw=4, cel=False)
                    _hand(c, hand[0], hand[1] + 10, 18)


def draw_head(c, expr, t, look=(0, 0), blink=True, mouth_open=None):
    # hood ring
    hood = circle_path(0, 0, 138)
    blob(c, hood, CYAN, True, 6, 1.0, (circle_path(30, 36, 150), CYAN_D))
    c.drawPath(circle_path(0, 4, 116), paint(CYAN_D))
    # face
    face = circle_path(0, 6, 112)
    sh = skia.Op(circle_path(0, 6, 140), circle_path(-14, -6, 112), skia.PathOp.kIntersect_PathOp)
    sh = skia.Op(circle_path(0, 6, 112), circle_path(-16, -4, 110), skia.PathOp.kDifference_PathOp)
    blob(c, face, SKIN, True, 5, 1.0, (sh, SKIN_D))
    # hair: fringe over the top of the face, inside the hood
    c.save(); c.clipPath(face, doAntiAlias=True)
    hp = skia.Path(); hp.moveTo(-130, -40)
    pts = [(-112, -52), (-88, -38), (-70, -62), (-40, -44), (-12, -66), (18, -46), (46, -68), (72, -48), (96, -60), (120, -36)]
    for i, (px, py) in enumerate(pts):
        hp.quadTo(px - 12, py - 10, px, py)
    hp.lineTo(130, -140); hp.lineTo(-130, -140); hp.close()
    c.drawPath(hp, paint(HAIR))
    hh = skia.Path(); hh.addRect(skia.Rect(-130, -140, 130, -100)); c.drawPath(hh, paint(HAIR_D, 0.5))
    c.drawPath(hp, paint(INK, stroke=5))
    c.restore()
    c.drawPath(face, paint(INK, stroke=5))
    # blush
    for sx in (-66, 66):
        c.drawOval(skia.Rect(sx - 20, 40, sx + 20, 56), paint('#ff8a80', 0.45))
    # eyes
    bl = blink and (t % 3.7) < 0.12
    lx, ly = look
    for sx in (-40, 40):
        ex, ey = sx, 0
        if expr == 'sleep':
            arc(c, ex, ey - 4, 18, 12, 20, 140, 7); continue
        if expr in ('wow', 'cheer') and not bl:
            arc(c, ex, ey + 8, 20, 16, 200, 140, 7)  # happy closed ^ ^
            continue
        if bl:
            line(c, [(ex - 18, ey + 2), (ex + 18, ey + 2)], 6); continue
        rx, ry = (22, 27) if expr != 'shocked' else (26, 32)
        c.drawOval(skia.Rect(ex - rx, ey - ry, ex + rx, ey + ry), paint('#ffffff'))
        ir = 14 if expr != 'shocked' else 10
        ix, iy = ex + lx * 6, ey + 4 + ly * 6
        c.drawCircle(ix, iy, ir, paint(IRIS)); c.drawCircle(ix, iy, ir * 0.55, paint('#120a05'))
        c.drawCircle(ix - ir * 0.35, iy - ir * 0.4, ir * 0.32, paint('#ffffff'))
        c.drawOval(skia.Rect(ex - rx, ey - ry, ex + rx, ey + ry), paint(INK, stroke=4.5))
        if expr == 'tired':  # heavy lids
            lid = skia.Path(); lid.addRect(skia.Rect(ex - rx - 2, ey - ry - 2, ex + rx + 2, ey + 2))
            c.save(); c.clipPath(oval_path(ex, ey, rx, ry), doAntiAlias=True); c.drawPath(lid, paint(SKIN_D)); c.restore()
            line(c, [(ex - rx, ey + 1), (ex + rx, ey + 1)], 5)
    # brows
    by = -44
    if expr in ('shocked', 'wow'): by = -56
    for sx, sg in ((-40, -1), (40, 1)):
        if expr == 'determined': a0, a1 = (sg * -4, 8), (sg * 22, -4)
        elif expr in ('sad', 'tired'): a0, a1 = (sg * -4, -6), (sg * 22, 6)
        elif expr == 'think': a0, a1 = ((sg * -4, 0), (sg * 22, -6)) if sg > 0 else ((sg * -4, 6), (sg * 22, 6))
        else: a0, a1 = (sg * -2, 0), (sg * 22, -4)
        line(c, [(sx + a0[0] - sg * 10, by + a0[1]), (sx + a1[0] - sg * 10, by + a1[1])], 8, HAIR_D)
    # mouth
    my = 56
    m = skia.Path()
    if mouth_open is not None and expr not in ('shocked', 'sleep', 'wow'):
        o = clamp(mouth_open)
        if o < 0.08:  # closed: expression line
            if expr in ('sad', 'tired'): arc(c, 0, my + 18, 22, 14, 200, 140, 6)
            else: arc(c, 0, my - 14, 26, 18, 30, 120, 6)
            return
        w = 22 + 14 * o; h = 8 + 30 * o
        m.addOval(skia.Rect(-w, my - h * 0.35, w, my + h * 0.65))
        c.drawPath(m, paint('#7a1d24'))
        c.save(); c.clipPath(m, doAntiAlias=True)
        c.drawRect(skia.Rect(-w, my - h * 0.35, w, my - h * 0.35 + 7), paint('#ffffff'))
        c.drawOval(skia.Rect(-w * 0.6, my + h * 0.25, w * 0.6, my + h * 0.9), paint('#ff7a85')); c.restore()
        c.drawPath(m, paint(INK, stroke=4.5))
        return
    if expr in ('happy',):
        m.moveTo(-30, my - 6); m.quadTo(0, my + 26, 30, my - 6); m.quadTo(0, my + 6, -30, my - 6); m.close()
        c.drawPath(m, paint('#7a1d24')); c.drawPath(m, paint(INK, stroke=4.5))
    elif expr in ('grin', 'wow', 'determined'):
        w = 38 if expr != 'determined' else 30
        m.moveTo(-w, my - 8); m.lineTo(w, my - 8); m.quadTo(w * 0.9, my + 30, 0, my + 32); m.quadTo(-w * 0.9, my + 30, -w, my - 8); m.close()
        c.drawPath(m, paint('#7a1d24'))
        c.save(); c.clipPath(m, doAntiAlias=True)
        c.drawRect(skia.Rect(-w, my - 10, w, my + 2), paint('#ffffff'))
        c.drawOval(skia.Rect(-18, my + 12, 18, my + 40), paint('#ff7a85')); c.restore()
        c.drawPath(m, paint(INK, stroke=4.5))
    elif expr == 'shocked':
        c.drawOval(skia.Rect(-18, my - 14, 18, my + 26), paint('#7a1d24')); c.drawOval(skia.Rect(-18, my - 14, 18, my + 26), paint(INK, stroke=4.5))
    elif expr == 'think':
        line(c, [(-14, my + 4), (22, my - 4)], 6)
    elif expr in ('sad', 'tired'):
        arc(c, 0, my + 18, 22, 14, 200, 140, 6)
    elif expr == 'sleep':
        c.drawOval(skia.Rect(-10, my - 4, 10, my + 14), paint('#7a1d24')); c.drawOval(skia.Rect(-10, my - 4, 10, my + 14), paint(INK, stroke=4))
