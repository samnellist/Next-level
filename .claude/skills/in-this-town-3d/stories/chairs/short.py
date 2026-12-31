# "In this town, a giant plays Musical Chairs every Saturday." (30.11.2026, built on redlight and simon: same cast, same street, same pace)
CAST = {
    'me': dict(top='tee', top_fab=fab_flat((0.12, 0.45, 0.95), 0.015, 61), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
               shoes='white', hair='horseshoe', hair_rgb=(0.3, 0.14, 0.05), hat='cap', hat_rgb=(0.9, 0.08, 0.06), face='determined', seed=61, skin='light'),
    'bea': dict(top='tee', top_fab=fab_flat((0.98, 0.82, 0.12), 0.015, 65), sleeve='short', pants='track', stripe=(0.1, 0.4, 0.9),
                pants_fab=fab_flat((0.85, 0.85, 0.88), 0.03, 66), shoes='white', hat='beanie', hat_rgb=(0.95, 0.35, 0.6), face='laugh', seed=65, skin='light'),
    'gus': dict(top='tank', top_fab=fab_flat((0.06, 0.06, 0.07), 0.02, 63), trim=(0.9, 0.9, 0.9), under=(0.95, 0.95, 0.95), sleeve='none', pants='track',
                stripe=(0.95, 0.85, 0.1), pants_fab=fab_flat((0.1, 0.1, 0.12), 0.03, 64), shoes='black', hair='messy', hair_rgb=(0.06, 0.045, 0.035),
                face='evil', seed=63, skin='tan'),
    'dad': dict(top='shirt', top_fab=fab_tile('plaid_red', None, 2.2), sleeve='long', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                shoes='brown', hair='horseshoe', hair_rgb=(0.3, 0.14, 0.05), glasses=True, glasses_rgb=(0.05, 0.05, 0.05), face='flat', seed=67, skin='light'),
    'giant': dict(top='tee', top_fab=fab_flat((0.95, 0.42, 0.06), 0.02, 91), sleeve='short', pants='track', stripe=(0.95, 0.95, 0.95),
                  pants_fab=fab_flat((0.08, 0.12, 0.3), 0.03, 92), shoes='white', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), hat='cap',
                  hat_rgb=(0.08, 0.08, 0.09), face='smug', seed=93, skin='brown'),
    'dale': dict(top='sweater', top_fab=fab_knit((0.1, 0.45, 0.45), (0.9, 0.85, 0.7), (0.8, 0.3, 0.1)), rib=(0.08, 0.35, 0.35), sleeve='long', pants='slacks',
                 pants_fab=fab_flat((0.3, 0.3, 0.32), 0.05, 72), shoes='black', face='smile', seed=72, skin='tan'),
    'price': dict(top='sweater', top_fab=fab_flat((0.6, 0.1, 0.45), 0.05, 73), rib=(0.45, 0.06, 0.32), sleeve='long', pants='slacks',
                  pants_fab=fab_flat((0.08, 0.08, 0.1), 0.05, 74), shoes='black', hair='long', hair_rgb=(0.75, 0.25, 0.04), face='smug', seed=73, skin='brown'),
    'mail': dict(top='shirt', top_fab=fab_flat((0.45, 0.62, 0.85), 0.03, 75), sleeve='short', pants='slacks', pants_fab=fab_flat((0.1, 0.15, 0.35), 0.05, 76),
                 shoes='black', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), hat='cap', hat_rgb=(0.1, 0.18, 0.45), face='smile', seed=75, skin='brown'),
    'kim': dict(top='tee', top_fab=fab_flat((0.2, 0.75, 0.35), 0.015, 77), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', (0.8, 0.8, 0.9), 2.6),
                shoes='white', hair='long', hair_rgb=(0.06, 0.045, 0.035), face='happy', seed=77, skin='tan'),
    'otto': dict(top='suit', top_fab=fab_flat((0.45, 0.46, 0.5), 0.03, 78), tie=(0.1, 0.3, 0.8), sleeve='long', pants='slacks',
                 pants_fab=fab_flat((0.4, 0.41, 0.45), 0.03, 79), shoes='black', hair='horseshoe', hair_rgb=(0.88, 0.88, 0.86), glasses=True,
                 glasses_rgb=(0.1, 0.1, 0.1), face='squint', seed=79, skin='light'),
}
SCALE = {'me': 0.78, 'bea': 0.6, 'gus': 0.92, 'kim': 0.85, 'giant': 4.5}
MUSIC = 'playful'
SW = [0, 4, 7, 10, 14, 19, 24, 28, 34, 35, 41, 46, 47, 50, 57, 60, 62, 67, 71, 79, 82, 86, 90, 93, 98, 101, 104, 110, 115, 121, 126,
      129, 131, 133, 137, 142, 148, 152, 156, 160, 163, 166, 171, 175, 181, 185, 186, 188, 189, 192, 198, 202, 206, 209, 211, 213, 217,
      221, 226, 234, 239, 243, 250, 255, 259, 265, 268, 272, 274, 282, 288, 295, 303, 310, 314, 322, 328, 334, 339, 344, 349, 352, 354,
      358, 362, 366, 371, 374, 377, 385, 391, 399, 402, 409, 414, 419, 425, 429, 434, 436]
SHOTS = [0.0] + [w(i) for i in SW[1:]]
MUSIC_OFF = [(w(127) + 0.25, w(156)), (w(207) + 0.25, w(250))]   # "The music stopped." -> the bed really stops
SOUNDS = [
    (w(4), 'boing', -8), (w(23), 'thud', -6), (w(34), 'thud', -4), (w(43), 'thud', -6), (w(46), 'thud', -4), (w(63), 'ding', -10),
    (w(74), 'pop', -10), (w(80), 'ding', -8), (w(117), 'ding', -6), (w(127) + 0.2, 'record_scratch', -6), (w(130), 'thud', -10),
    (w(149), 'whoosh', -8), (w(157), 'pop', -10), (w(161), 'pop', -8), (w(163), 'pop', -8), (w(165), 'pop', -8), (w(168), 'boing', -6),
    (w(171), 'man_laugh', -14), (w(185), 'pop', -10), (w(186), 'pop', -10), (w(188), 'pop', -10), (w(207) + 0.2, 'record_scratch', -6),
    (w(210), 'thud', -10), (w(212), 'thud', -10), (w(221) - 0.2, 'sting', -10), (w(227), 'whoosh', -6), (w(235), 'thud', -4),
    (w(242), 'gasp', -8), (w(253), 'sting', -12), (w(267), 'whoosh', -8), (w(273), 'thud', -10), (w(289), 'whoosh_hat', -6),
    (w(294), 'thud', -6), (w(299), 'thud', -4), (w(307), 'boing', -10), (w(310) - 1.4, 'riser', -10), (w(331), 'ding', -8),
    (w(350), 'whoosh', -10), (w(357), 'thud', -2), (w(357), 'record_scratch', -10), (w(361), 'thud', 0), (w(371), 'ding', -6),
    (w(376), 'pop', -8), (w(379), 'thud', -6), (w(390), 'cheer', -12), (w(401), 'kid_laugh', -10), (w(415), 'boing', -8),
    (w(436), 'ding', -8),
]

# ---------- the wider world (as redlight) ----------
box('ground2', (600, 400, 1), (0, 265.6, -0.5), grass, 0)
for _i, _x in enumerate(range(-80, 130, 14)): inst(oak, ko, lo_, _x + rng.uniform(-3, 3), 84 + rng.uniform(-6, 6), rng.uniform(0, 6.28), rng.uniform(0.8, 1.1))

# ---------- the game ----------
CC = Vector((15.0, 22.0))      # the ring of chairs on the road
R = 4.6                        # chair ring radius (chairs face out)
RM = 7.3                       # the marching circle
SH = 1.5                       # seat height of a kid chair
GX, GY = 36.0, 22.0            # the giant, standing with his radio, facing WEST
GS = (37.0, 21.0)              # the giant sitting on the road, feet towards WEST (on his footstools)
FSP = {'dale': (25.0, 33.0), 'price': (28.5, 33.5), 'mail': (32.0, 33.0)}   # this week's footstools, kneeling by the road
A0 = 0.35                      # angle of chair 0

# ---------- props ----------
_chair_rgb = [(0.9, 0.12, 0.1), (0.12, 0.4, 0.95), (0.98, 0.78, 0.1), (0.15, 0.7, 0.3), (0.98, 0.5, 0.08), (0.55, 0.2, 0.75), (0.1, 0.7, 0.7)]
CH = []
for _j, _c in enumerate(_chair_rgb):
    _m = flat(f'chm{_j}', _c, 0.35); _e = empty(f'chair{_j}', (0, -400, 0))
    box(f'chs{_j}', (1.9, 1.9, 0.3), (0, 0, SH - 0.15), _m, 0.08, _e)
    box(f'chb{_j}', (1.9, 0.3, 2.1), (0, -0.85, SH + 1.05), _m, 0.08, _e)
    for _sx in (-1, 1):
        for _sy in (-1, 1): box(f'chl{_j}{_sx}{_sy}', (0.26, 0.26, SH - 0.3), (_sx * 0.75, _sy * 0.75, (SH - 0.3) / 2), _m, 0.04, _e)
    CH.append(_e)
# the yellow chair breaks under the giant: its pieces
CRK = []
_my = flat('crkm', _chair_rgb[0], 0.35)
for _j, (_sz, _off) in enumerate([((1.9, 1.0, 0.3), (0, 0.45, SH - 0.15)), ((1.9, 0.9, 0.3), (0, -0.5, SH - 0.15)), ((1.9, 0.3, 2.1), (0, -0.85, SH + 1.05)),
                                  ((0.26, 0.26, 1.2), (0.75, 0.75, 0.6)), ((0.26, 0.26, 1.2), (-0.75, 0.75, 0.6)), ((0.26, 0.26, 1.2), (0.75, -0.75, 0.6)),
                                  ((0.26, 0.26, 1.2), (-0.75, -0.75, 0.6))]):
    CRK.append((box(f'crk{_j}', _sz, (0, -400, 0), _my, 0.06), Vector(_off)))
# Dad's own chair: a brown armchair
ARM = empty('armchair', (0, -400, 0)); _am = flat('armm', (0.42, 0.2, 0.09), 0.7); _ac = flat('armc', (0.75, 0.6, 0.4), 0.8)
box('arms', (2.8, 2.6, 0.7), (0, 0, 1.15), _am, 0.2, ARM); box('armcu', (2.4, 2.2, 0.25), (0, 0.05, 1.55), _ac, 0.12, ARM)
box('armb', (2.8, 0.6, 3.0), (0, -1.0, 2.0), _am, 0.25, ARM)
for _s in (-1, 1): box(f'arma{_s}', (0.45, 2.6, 1.1), (_s * 1.4, 0, 1.85), _am, 0.18, ARM)
for _sx in (-1, 1):
    for _sy in (-1, 1): box(f'arml{_sx}{_sy}', (0.3, 0.3, 0.8), (_sx * 1.1, _sy * 1.0, 0.4), _am, 0.05, ARM)
# the giant's radio
RADIO = empty('radio', (0, -400, 0)); _rm = flat('radm', (0.85, 0.1, 0.12), 0.35); _rk = flat('radk', (0.04, 0.04, 0.05), 0.5)
_rs = flat('rads', (0.75, 0.75, 0.78), 0.25)
box('radb', (6.2, 2.4, 3.6), (0, 0, 0), _rm, 0.3, RADIO)
for _s in (-1, 1):
    box(f'radsp{_s}', (2.1, 0.3, 2.1), (_s * 1.8, 1.25, -0.2), _rk, 0.3, RADIO)
    box(f'radsc{_s}', (0.8, 0.35, 0.8), (_s * 1.8, 1.3, -0.2), _rs, 0.2, RADIO)
    box(f'radh{_s}', (0.4, 0.4, 1.4), (_s * 2.0, 0, 2.4), _rk, 0.1, RADIO)
box('radht', (4.4, 0.45, 0.45), (0, 0, 3.1), _rk, 0.1, RADIO)
box('radd', (1.2, 0.3, 0.6), (0, 1.25, 1.2), _rs, 0.1, RADIO)
# a dog (whose?)
DOG = empty('dog', (0, -400, 0))
_dm = flat('dogm', (0.6, 0.36, 0.16), 0.8); _dk = flat('dogd', (0.32, 0.17, 0.07), 0.8)
_blk = flat('dogb', (0.02, 0.02, 0.02), 0.3); _wht = flat('dogw', (0.95, 0.95, 0.95), 0.3); _pnk = flat('dogt', (0.9, 0.35, 0.45), 0.5)
box('dbody', (1.0, 1.7, 0.9), (0, 0, 1.0), _dm, 0.12, DOG)
DOGHEAD = empty('doghead', (0, 0.95, 1.7), DOG)
box('dhead', (0.95, 0.85, 0.85), (0, 0, 0), _dm, 0.15, DOGHEAD)
box('dsnout', (0.55, 0.45, 0.38), (0, 0.55, -0.15), _dm, 0.1, DOGHEAD)
box('dnose', (0.22, 0.12, 0.16), (0, 0.8, -0.05), _blk, 0.04, DOGHEAD)
box('dtongue', (0.18, 0.08, 0.25), (0, 0.72, -0.42), _pnk, 0.03, DOGHEAD)
for _s in (-1, 1):
    box(f'dew{_s}', (0.2, 0.05, 0.22), (_s * 0.22, 0.43, 0.15), _wht, 0.03, DOGHEAD)
    box(f'deb{_s}', (0.1, 0.05, 0.12), (_s * 0.22, 0.46, 0.14), _blk, 0.02, DOGHEAD)
    box(f'dear{_s}', (0.22, 0.4, 0.6), (_s * 0.55, -0.1, 0.05), _dk, 0.06, DOGHEAD)
    for _fy in (0.6, -0.6): box(f'dleg{_s}{_fy}', (0.3, 0.3, 0.7), (_s * 0.3, _fy, 0.35), _dm, 0.06, DOG)
DOGTAIL = box('dtail', (0.16, 0.16, 0.7), (0, -0.95, 1.55), _dk, 0.05, DOG)
SOCK = box('sock', (0.45, 0.9, 0.35), (0, -400, 0), flat('sockm', (0.95, 0.3, 0.55), 0.8), 0.1)
COOKIE = box('cookie', (0.5, 0.15, 0.5), (0, -400, 0), flat('cookm', (0.65, 0.4, 0.15), 0.8), 0.08)


# ---------- helpers ----------
def span(t, t0, t1): return min(1.0, max(0.0, (t - t0) / max(1e-3, t1 - t0)))
def cam_at(pos, tgt, lens=32, fstop=1.6): aim(Vector(pos), Vector(tgt), lens=lens, fstop=fstop)
def head(c): return head_pos(c)
def shake(t, k=0.1, f=55): return Vector((math.sin(t * f) * k, 0, math.cos(t * f * 1.3) * k))
def fwd_of(c): yaw = c.root.rotation_euler.z; return Vector((-math.sin(yaw), math.cos(yaw), 0))
def V(x, y, z=0.0): return Vector((x, y, z))


def tip(c, i):
    bpy.context.view_layer.update(); return c.arms[i].matrix_world @ Vector((0, 0, -2.0))


def foot(c, i):
    bpy.context.view_layer.update(); return c.legs[i].matrix_world @ Vector((0, 0, -2.0))


def point_arm(c, i, target):
    """Turn arm i so it points straight at a world position (arms have no elbows)."""
    bpy.context.view_layer.update()
    S = c.arms[i].matrix_world.translation; inv = c.torso_p.matrix_world.to_3x3().normalized().inverted()
    d = (inv @ (Vector(target) - S)).normalized()
    f = math.atan2(d.y, math.sqrt(d.x ** 2 + d.z ** 2)); cf = math.cos(f)
    b = math.atan2(-d.x / max(cf, 1e-4), -d.z / max(cf, 1e-4))
    c.arms[i].rotation_euler = (f, b, 0)


def chair_spot(j, k, a0=A0):
    a = a0 + 2 * math.pi * j / k; return CC + Vector((math.cos(a), math.sin(a))) * R, yaw_to(math.cos(a), math.sin(a))


def chairs(k, a0=A0, skip=()):
    """Show k chairs around the ring (the rest go away). skip: chair numbers that are elsewhere this shot."""
    for j, o in enumerate(CH):
        if j in skip: continue
        if j < k: p, yw = chair_spot(j, k, a0); o.location = (p.x, p.y, 0.3); o.rotation_euler = (0, 0, yw)
        else: o.location = (0, -400, 0)


def chair_at(j, x, y, yaw, z=0.3, tilt=(0, 0)):
    CH[j].location = (x, y, z); CH[j].rotation_euler = (tilt[0], tilt[1], yaw)


def sit_on(c, t, x, y, yaw, face=None, arms=((0.35, 0.12), (0.35, 0.12)), head=(0, 0), seat=SH, lean=0.0):
    """Sitting on a seat of height `seat`, legs straight out (the hits' block-figure sit)."""
    place(c, x, y, yaw); stand(c, t, face, arms=arms, head=head, lean=lean)
    for L in c.legs: L.rotation_euler = (1.55, 0, 0)
    s = c.root.scale.x; c.root.location.z = seat - 1.5 * s; b = fwd_of(c) * (-0.25 * s); c.root.location.x += b.x; c.root.location.y += b.y


def sit_chair(c, t, j, k, face=None, a0=A0, **kw):
    p, yw = chair_spot(j, k, a0); sit_on(c, t, p.x, p.y, yw, face, **kw)


def sit_ground(c, t, face, arms=((0.3, 0.12), (0.3, 0.12)), head=(0, 0), k=1.0):
    stand(c, t, face, arms=arms, head=head)
    for L in c.legs: L.rotation_euler = (1.55 * k, 0, 0)
    c.root.location.z = 0.3 - 1.45 * c.root.scale.x * k


def march_pos(a): return CC + Vector((math.cos(a), math.sin(a))) * RM


def march(c, t, a0, face=None, om=0.32, period=0.62, t_start=0.0, k=1.0):
    """Marching around the chairs (counter-clockwise), knees up, arms swinging."""
    a = a0 + om * (t - t_start); p = march_pos(a); place(c, p.x, p.y, yaw_to(-math.sin(a), math.cos(a)))
    ph = t * 2 * math.pi / period; s_ = math.sin(ph) * 0.75 * k
    c.pose(arms=((-s_ * 0.9, 0.08), (s_ * 0.9, 0.08)), legs=(s_, -s_), head=(0, 0), lean=0.02)
    c.root.location.z = 0.3 + abs(math.cos(ph)) * 0.12 * c.root.scale.x * k
    if face: c.set_face(face)
    return a


def allfours(c, x, y, yaw, face=None, head=-1.1, t=0.0, wob=0.0):
    """On hands and knees (a footstool). (x, y) is the middle of the back; the back is flat and on top."""
    s = c.root.scale.x; f = Vector((-math.sin(yaw), math.cos(yaw), 0))
    place(c, x - f.x * 3.0 * s, y - f.y * 3.0 * s, yaw)
    c.pose(arms=((1.57, 0.02), (1.57, 0.02)), legs=(1.57, 1.57), head=(head + wob * math.sin(t * 3), 0), lean=0.0)
    c.root.rotation_euler = (-math.pi / 2, 0, yaw); c.root.location.z = 0.3 + 2.0 * s
    if face: c.set_face(face)


def back_top(c, yaw=None):
    """World point on the middle of a kneeling figure's back."""
    s = c.root.scale.x; yw = c.root.rotation_euler.z if yaw is None else yaw; f = Vector((-math.sin(yw), math.cos(yw), 0))
    return c.root.location + f * 3.0 * s + Vector((0, 0, 0.5 * s))


def giant_at(t, face=None, x=GX, y=GY, yaw=WEST, arms=None, head=(0.15, 0), lean=0.0, radio=True):
    g = C['giant']; place(g, x, y, yaw)
    stand(g, t, face, arms=arms or ((0.05, 0.1), (1.05, -0.12)), head=head, lean=lean)
    if radio: hold_radio()
    else: RADIO.location = (0, -400, 0)


def hold_radio():
    g = C['giant']; T = tip(g, 1); yw = g.root.rotation_euler.z
    RADIO.matrix_world = Matrix.Translation(T + Vector((0, 0, -3.0))) @ Euler((0, 0, yw)).to_matrix().to_4x4()


def radio_pos(): return RADIO.matrix_world.translation.copy()


def giant_sit(t, face=None, x=GS[0], y=GS[1], yaw=WEST, leg=1.89, inward=0.0, arms=((0.25, 0.25), (0.25, 0.25)), head=(0.35, 0), lean=-0.05, k=1.0, leg_b=None):
    """The giant sitting on the road, legs raised a little: his feet rest at the height of a kneeling grown-up's back."""
    g = C['giant']; place(g, x, y, yaw); stand(g, t, face, arms=arms, head=head, lean=lean)
    for L, sg, lg in zip(g.legs, (-1, 1), (leg, leg if leg_b is None else leg_b)): L.rotation_euler = (lerp(0, lg, k), 0, sg * inward * k)
    g.root.location.z = 0.3 - 1.45 * g.root.scale.x * k
    RADIO.location = (0, -400, 0)


def stool_at(c, F, yaw, face=None, t=0.0, head=-1.1):
    """On all fours under the end of a foot at F, facing away from the giant: the foot rests on the back, the head is clear of it."""
    s = c.root.scale.x; f = Vector((-math.sin(yaw), math.cos(yaw), 0)); P = F + f * (0.9 - s)
    allfours(c, P.x, P.y, yaw, face, t=t, head=head)


def stool_under(c, foot_i, yaw, face=None, t=0.0, head=-1.1):
    stool_at(c, foot(C['giant'], foot_i), yaw, face, t, head)


def g_head(): return head(C['giant'])


def g_low(t, t0, t1, face, side=0.0, d=(26, 22), z=2.0, **kw):
    """The giant from the ring's side, low, looking up at him."""
    giant_at(t, face, **kw); g = C['giant']; x, y = g.root.location.x, g.root.location.y
    hp = g_head(); cam_at(push(t, t0, t1, (x - d[0], y + side, z), (x - d[1], y + side * 0.9, z + 0.6)), hp + Vector((0, 0, -2.5)), lens=24, fstop=4)


def g_face(t, t0, t1, face, side=3.0, dist=(15, 13), lens=34, **kw):
    """Close on the giant's face (he faces WEST, so the camera stands west of his head)."""
    giant_at(t, face, **kw); hp = g_head(); g = C['giant']; f = fwd_of(g); r = Vector((f.y, -f.x, 0))
    cam_at(push(t, t0, t1, hp + f * dist[0] + r * side + Vector((0, 0, -1.5)), hp + f * dist[1] + r * side * 0.85 + Vector((0, 0, -1.2))), hp, lens=lens, fstop=2.2)


def lifted(c, t, t0, x, y, yaw, face='scream', up=34.0):
    """Snatched from above: whoosh up and out of the shot."""
    u = ease_out(span(t, t0 + 0.18, t0 + 0.63)); place(c, x, y, yaw); c.root.location.z = 0.3 + up * u * u
    stand(c, t, face, arms=((2.9 * u, 0.4), (2.9 * u, 0.4)), head=(-0.3 * u, 0)); c.root.rotation_euler = (0.25 * u, 0.0, yaw)


def footstools(t, faces=None, skip=()):
    faces = faces or {}
    for k, (x, y) in FSP.items():
        if k in skip: continue
        allfours(C[k], x, y, WEST, faces.get(k, 'sad'), t=t, wob=0.08)


def dad_chair(t, face='smug', sleep=False):
    """Dad in his armchair in the middle of the ring, facing WEST."""
    d = C['dad']; ARM.location = (CC.x, CC.y, 0.3); ARM.rotation_euler = (0, 0, WEST)
    sit_on(d, t, CC.x, CC.y, WEST, face, arms=((0.55, 0.32), (0.55, 0.32)), seat=1.8,
           head=((0.55 + 0.06 * math.sin(t * 1.3), 0.25) if sleep else (0, 0)))


def bea_snail(t, x0, y0, x1, y1, t0, t1, face='happy'):
    """Bea's slow walk: half the speed of a normal step."""
    walk(C['bea'], t, x0, y0, x1, y1, t0, t1, face, speed_phase=0.45, swing=0.45)


def shot(t):
    i = max(k for k, s0 in enumerate(SHOTS[:-1]) if s0 <= t + 1e-6); t0, t1 = SHOTS[i], SHOTS[i + 1]; n = SW[i]
    me, bea, gus, dad, g = C['me'], C['bea'], C['gus'], C['dad'], C['giant']
    dale, price, mail, kim, otto = C['dale'], C['price'], C['mail'], C['kim'], C['otto']
    for o in (DOG, SOCK, COOKIE, ARM, RADIO): o.location = (0, -400, 0)
    for o, _ in CRK: o.location = (0, -400, 0)
    DOG.rotation_euler = (0, 0, 0); DOGHEAD.rotation_euler = (0, 0, 0)
    chairs(0)
    for c in C.values(): c.torso_p.scale = (1, 1, 1)
    for o in CH: o.scale = (1, 1, 1)
    if n != 217: glow(gus, 0.0)
    ALL5 = ['me', 'bea', 'gus', 'kim', 'otto']
    IDX = {'me': 0, 'bea': 1, 'gus': 2, 'kim': 3, 'otto': 4}
    BX, BY = GS[0] - 9.5, GS[1] - 7.5             # where Bea brings the chair
    CX, CY = BX + 1.5, BY + 0.5                   # where the giant sits on it
    BB = (CX + 4.0, CY - 7.5); BYAW = yaw_to(-5.2, 7.5)   # Bea watching him sit
    # ================= ACT 1: the rule =================
    if n == 0:  # In this town, a giant: whip from behind the marching ring onto him
        hide_all_but(ALL5 + ['giant', 'dad']); chairs(5); dad_chair(t, 'flat')
        for j, k in enumerate(ALL5): march(C[k], t, 0.9 + j * 1.25, {'me': 'determined', 'bea': 'laugh', 'gus': 'evil', 'kim': 'happy', 'otto': 'squint'}[k])
        giant_at(t, 'smug')
        u = ease_out(span(t, t0, t1)); hp = g_head()
        cam_at(V(-6, 24, 2.4).lerp(V(20, 22, 12), u), V(CC.x, CC.y, 3).lerp(hp, min(1, u * 1.3)), lens=22, fstop=4)
    elif n == 4:  # giant plays Musical Chairs: low on him, he lifts the radio
        hide_all_but(['giant']); lv = ramp(t, t0, 0.4)
        g_low(t, t0, t1, 'smug', side=-6, arms=((0.05, 0.1), (lerp(1.05, 2.2, lv), -0.15)))
    elif n == 7:  # every Saturday: my face
        hide_all_but(['me', 'bea', 'giant']); march(me, t, 2.0, 'determined', om=0.12); march(bea, t, 1.4, 'laugh', om=0.12)
        giant_at(t, 'smug'); stand(me, t, 'determined', head=(-0.1, 0.25)); close_up(me, t, t0, t1, side=-0.5, dist=(5.4, 4.6), lens=34)
    elif n == 10:  # With the whole street: high over the ring
        hide_all_but(ALL5 + ['giant', 'dad']); chairs(5); dad_chair(t, 'flat')
        for j, k in enumerate(ALL5): march(C[k], t, 0.9 + j * 1.25)
        giant_at(t, 'happy')
        cam_at(push(t, t0, t1, (CC.x - 14, CC.y - 13, 16), (CC.x - 12, CC.y - 11, 14)), (CC.x + 6, CC.y + 1, 1.0), lens=20, fstop=6)
    elif n == 14:  # Get left without a chair: he wags a finger
        hide_all_but(['giant']); g_low(t, t0, t1, 'angry', side=5, arms=((2.0 + 0.12 * math.sin(t * 12), -0.25), (1.05, -0.12)), lean=0.08)
    elif n == 19:  # and you become his footstool: the giant sitting, feet up on Dale and Price
        hide_all_but(['giant', 'dale', 'price']); touch('giant', 'dale'); touch('giant', 'price')
        giant_sit(t, 'smug'); stool_under(dale, 0, WEST, 'sad', t); stool_under(price, 1, WEST, 'nervous', t)
        gp = V(GS[0], GS[1], 0); cam_at(push(t, t0, t1, gp + V(-19, -15, 2.4), gp + V(-17, -13.5, 2.8)), gp + V(-7, -1, 3.5), lens=22, fstop=5)
    elif n == 24:  # For a whole week: Dale's face, under the foot
        hide_all_but(['giant', 'dale']); touch('giant', 'dale'); giant_sit(t, 'smug'); stool_under(dale, 0, WEST, 'cry', t)
        hp = head(dale); cam_at(push(t, t0, t1, hp + V(-4.4, 1.6, 0.5), hp + V(-3.8, 1.3, 0.5)), hp + V(0, 0, 0.6), lens=28, fstop=2.0)
    elif n == 28:  # Mr. Dale sat down too early. (the others still marching)
        hide_all_but(['dale', 'me', 'kim', 'giant']); chairs(5); giant_at(t, 'flat')
        march(me, t, 3.4, 'shock', om=0.25); march(kim, t, 2.6, 'shock', om=0.25)
        k_ = ramp(t, w(30), 0.3); p, yw = chair_spot(0, 5)
        if k_ <= 0.01: march(dale, t, 0.9, 'happy', om=0.25)
        else:
            sit_chair(dale, t, 0, 5, 'smug' if t < w(33) else 'nervous'); dale.root.location.z += 1.6 * (1 - k_)
        cp = p.to_3d(); o = (cp - CC.to_3d()).normalized(); rr = Vector((o.y, -o.x, 0))
        cam_at(push(t, t0, t1, cp + o * 9 + rr * 3 + V(0, 0, 2.8), cp + o * 8 + rr * 2.6 + V(0, 0, 2.8)), cp + V(0, 0, 2.6) - o * 1.5, lens=26, fstop=3)
    elif n == 34:  # Footstool. (the giant's foot comes down on him)
        hide_all_but(['giant', 'dale']); touch('giant', 'dale'); u = ease_out(span(t, t0, t0 + 0.3))
        giant_sit(t, 'evil', leg=lerp(2.35, 1.89, u)); stool_under(dale, 0, WEST, 'scream' if u < 0.9 else 'cry', t)
        dp = head(dale); cam_at(dp + V(-5.0, -5.5, 1.6) + shake(t, 0.25 * pulse(t, t0 + 0.28, t0 + 0.4, 0.05)), dp + V(0, 0, 1.2), lens=24, fstop=3)
    elif n == 35:  # Mrs. Price sat on the mailman.
        hide_all_but(['price', 'mail']); touch('price', 'mail'); chairs(5, skip=(1,)); p, yw = chair_spot(1, 5); chair_at(1, p.x, p.y, yw)
        sit_chair(mail, t, 1, 5, 'shock'); u = ramp(t, w(37), 0.3)
        sit_chair(price, t, 1, 5, 'smug', seat=SH + 1.0); price.root.location.z += 1.8 * (1 - u); _fp = fwd_of(price) * 1.6; price.root.location.x += _fp.x; price.root.location.y += _fp.y
        cp = p.to_3d(); f = Vector((math.cos(A0 + 2 * math.pi / 5), math.sin(A0 + 2 * math.pi / 5), 0))
        cam_at(push(t, t0, t1, cp + f * 7.5 + V(0, 0, 3.0), cp + f * 6.5 + V(0, 0, 3.0)), cp + V(0, 0, 3.2), lens=28, fstop=2.6)
    elif n == 41:  # The mailman sat on nothing. (no chair under him: he hangs, then drops)
        hide_all_but(['mail']); a = A0 + 2 * math.pi * 1 / 5 + 0.6; p = CC + Vector((math.cos(a), math.sin(a))) * R
        yw = yaw_to(math.cos(a), math.sin(a)); dr = ease_out(span(t, w(45), w(45) + 0.3))
        sit_on(mail, t, p.x, p.y, yw, 'happy' if dr < 0.1 else 'shock', seat=lerp(SH, 0.3 + 0.05, dr))
        f = Vector((math.cos(a), math.sin(a), 0)); cp = p.to_3d()
        cam_at(push(t, t0, t1, cp + f * 7.5 + V(0, 0, 3.6), cp + f * 6.6 + V(0, 0, 3.4)), cp + V(0, 0, 2.6 - 1.2 * dr), lens=28, fstop=2.4)
    elif n in (46, 47):  # Footstool. Both of them.
        hide_all_but(['giant', 'price', 'mail']); touch('giant', 'price'); touch('giant', 'mail'); u = ease_out(span(t, t0, t0 + 0.3))
        giant_sit(t, 'evil' if n == 46 else 'smug', leg=lerp(2.35, 1.89, u) if n == 46 else 1.89)
        stool_under(price, 0, WEST, 'cry', t); stool_under(mail, 1, WEST, 'sad', t)
        if n == 46:
            gp = V(GS[0], GS[1], 0); cam_at(gp + V(-18, -9, 2.5) + shake(t, 0.25 * pulse(t, t0 + 0.28, t0 + 0.4, 0.05)), gp + V(-7, 0, 3.0), lens=22, fstop=5)
        else:
            mp = (head(price) + head(mail)) / 2; cam_at(push(t, t0, t1, mp + V(-7.0, 2.5, 0.8), mp + V(-6.0, 2.1, 0.8)), mp + V(0, 0, 0.5), lens=26, fstop=2.6)
    elif n in (50, 57, 60):  # My dad has played for thirty years and never lost. His trick?
        hide_all_but(['dad', 'giant']); dad_chair(t, {50: 'flat', 57: 'smug', 60: 'wink'}[n]); giant_at(t, 'flat')
        if n == 57: stand(dad, t, 'smug', arms=((0.55, 0.32), (0.55, 0.32)), head=(0, -0.3)); [setattr(L, 'rotation_euler', (1.55, 0, 0)) for L in dad.legs]
        side, dist = {50: (0.8, (5.4, 4.6)), 57: (-1.2, (6.0, 5.2)), 60: (0.3, (4.2, 3.7))}[n]
        close_up(dad, t, t0, t1, side=side, dist=dist, lens=34)
    elif n == 62:  # He brings his own chair. (dad walks in carrying the armchair over his head)
        hide_all_but(['dad']); walk(dad, t, CC.x - 9, CC.y + 3, CC.x - 1, CC.y + 0.5, t0 - 0.3, t1 + 0.3, 'smug')
        for a_ in dad.arms: a_.rotation_euler = (1.25, 0, 0)
        bpy.context.view_layer.update(); dp = dad.root.location.copy(); fd = fwd_of(dad)
        ARM.location = (dp.x + fd.x * 2.4, dp.y + fd.y * 2.4, dp.z + 0.25 + 0.1 * math.sin(t * 9)); ARM.rotation_euler = (0, 0, dad.root.rotation_euler.z + math.pi)
        cam_at(push(t, t0, t1, dp + V(6.0, -6.5, 6.0), dp + V(5.3, -5.8, 5.8)), dp + V(0.8, 0, 3.6), lens=24, fstop=3)
    elif n == 67:  # Nobody has ever checked. (the giant squints at the armchair, dad smug)
        hide_all_but(['dad', 'giant']); dad_chair(t, 'smug'); giant_at(t, 'squint', x=CC.x + 12, y=CC.y + 1, lean=0.35, head=(0.5, 0))
        dp = dad.root.location.copy(); cam_at(push(t, t0, t1, dp + V(-6.0, -6.0, 1.6), dp + V(-5.4, -5.4, 1.8)), dp.lerp(g_head(), 0.45), lens=20, fstop=5)
    elif n == 71:  # Last year he fell asleep in round one.
        hide_all_but(['dad', 'me', 'gus']); dad_chair(t, 'flat', sleep=True); chairs(5)
        march(me, t, 2.2, 'shock', om=0.3); march(gus, t, 1.4, 'squint', om=0.3)
        dp = dad.root.location.copy(); cam_at(push(t, t0, t1, dp + V(-3.6, 1.0, 4.4), dp + V(-3.2, 0.9, 4.3)), dp + V(0, 0, 3.9), lens=26, fstop=2.6)
    elif n == 79:  # He still won. (everyone else is a footstool, dad asleep, the giant hands him a trophy-wink)
        hide_all_but(['dad', 'giant', 'me', 'gus', 'kim']); dad_chair(t, 'flat', sleep=True); touch('giant', 'me'); touch('giant', 'gus')
        giant_sit(t, 'shock', x=CC.x + 15, y=CC.y - 1); stool_under(me, 0, WEST, 'sad', t); stool_under(gus, 1, WEST, 'angry', t)
        dp = dad.root.location.copy(); cam_at(push(t, t0, t1, dp + V(-9.0, -7.0, 3.5), dp + V(-8.0, -6.2, 3.2)), dp + V(5.0, 0, 2.6), lens=22, fstop=5)
    # ================= ACT 2: Bea =================
    elif n in (82, 86):  # This Saturday was my little sister's first game.
        hide_all_but(['bea', 'me', 'giant']); giant_at(t, 'flat'); chairs(5); touch('me', 'bea')
        place(me, CC.x - 9.5, CC.y - 1.6, EAST - 0.4); stand(me, t, 'smile'); place(bea, CC.x - 9.0, CC.y + 0.4, EAST - 0.6)
        act(bea, t, 'cheer', 'laugh', wiggle=0.5); bounce(bea, t, 0.3, 8)
        bp = bea.root.location.copy()
        if n == 82: cam_at(push(t, t0, t1, bp + V(8, -4.5, 2.8), bp + V(7, -4.0, 2.6)), bp + V(-0.2, -0.8, 2.4), lens=26, fstop=2.6)
        else: close_up(bea, t, t0, t1, side=-0.6, dist=(6.4, 5.4), lens=32)
    elif n == 90:  # Bea is five.
        hide_all_but(['bea']); place(bea, CC.x - 9.0, CC.y + 0.4, EAST - 0.2); act(bea, t, 'flex', 'starry'); bounce(bea, t, 0.12, 6)
        close_up(bea, t, t0, t1, side=0.3, dist=(5.8, 4.8), lens=34)
    elif n == 93:  # Bea is slow at everything.
        hide_all_but(['bea', 'me']); touch('me', 'bea'); place(me, CC.x - 9.5, CC.y - 1.6, EAST - 0.4); stand(me, t, 'flat', head=(0, 0.4))
        place(bea, CC.x - 9.0, CC.y + 0.4, EAST - 0.2); stand(bea, t, 'happy', head=(0, 0.35 * math.sin(t * 0.8)))
        mid = V(CC.x - 9.2, CC.y - 0.6, 0); cam_at(push(t, t0, t1, mid + V(8.0, -3.0, 2.6), mid + V(7.0, -2.6, 2.4)), mid + V(0, 0, 2.3), lens=28, fstop=2.6)
    elif n == 98:  # She walks slow. (a snail would pass her)
        hide_all_but(['bea', 'me']); bea_snail(t, CC.x - 14, CC.y - 4, CC.x - 4, CC.y - 4, t0 - 4, t0 + 16)
        walk(me, t, CC.x - 16, CC.y - 6, CC.x + 2, CC.y - 6, t0 - 1.0, t1 + 0.4, 'flat')
        bp = bea.root.location.copy(); cam_at(push(t, t0, t1, bp + V(7.0, 3.0, 1.8), bp + V(6.0, 2.6, 1.8)), bp + V(0, 0, 2.0), lens=26, fstop=3)
    elif n == 101:  # She eats slow. (one cookie, one tiny bite)
        hide_all_but(['bea']); place(bea, CC.x - 9.0, CC.y + 0.4, EAST - 0.2)
        nib = 0.25 * pulse(t, w(102), w(103) + 0.2, 0.25); stand(bea, t, 'smile', arms=((0.05, 0.1), (lerp(1.65, 1.85, nib), -0.35)), head=(0.05, 0))
        COOKIE.matrix_world = Matrix.Translation(tip(bea, 1) + Vector((0, 0, 0.25))) @ Euler((0, 0, bea.root.rotation_euler.z)).to_matrix().to_4x4()
        close_up(bea, t, t0, t1, side=0.9, dist=(5.2, 4.6), lens=34)
    elif n in (104, 110):  # She once took a whole afternoon to put on one sock.
        hide_all_but(['bea']); place(bea, CC.x - 9.0, CC.y + 0.4, EAST - 0.2)
        k_ = 0.5 + 0.08 * math.sin(t * 1.2)
        sit_ground(bea, t, 'squint' if n == 104 else 'sad', arms=((lerp(0.3, 1.2, k_), 0.0), (lerp(0.3, 1.2, k_), 0.0)), head=(0.45, 0))
        stand(bea, t, None, arms=((1.15, 0.05), (1.15, 0.05)), head=(0.45, 0), lean=0.25)
        for L in bea.legs: L.rotation_euler = (1.55, 0, 0)
        bpy.context.view_layer.update(); SOCK.matrix_world = Matrix.Translation(foot(bea, 1) + fwd_of(bea) * 0.15) @ Euler((0, 0, bea.root.rotation_euler.z)).to_matrix().to_4x4()
        bp = bea.root.location.copy() + V(0, 0, 1.0)
        if n == 104: cam_at(push(t, t0, t1, bp + V(5.5, 4.5, 2.4), bp + V(4.8, 3.9, 2.2)), bp + V(0.6, 0.2, 0.4), lens=28, fstop=2.4)
        else: close_up(bea, t, t0, t1, side=-0.7, dist=(5.4, 4.8), up=-1.6, lens=30)
    # ================= ACT 3: the game =================
    elif n == 115:  # The giant turned on his radio.
        hide_all_but(['giant']); bpy.context.view_layer.update(); k_ = ramp(t, w(117), 0.3)
        giant_at(t, 'happy' if k_ > 0.6 else 'smug'); point_arm(g, 0, radio_pos() + Vector((0, 0, 1.0 - 1.0 * k_)) + fwd_of(g) * 1.6)
        rp = radio_pos(); cam_at(push(t, t0, t1, rp + V(-24, -8, -5), rp + V(-21, -7, -4.5)), rp.lerp(g_head(), 0.5), lens=26, fstop=4)
    elif n == 121:  # Everybody marched around the chairs.
        hide_all_but(ALL5 + ['giant', 'dad']); chairs(5); dad_chair(t, 'flat')
        for j, k in enumerate(ALL5): march(C[k], t, 1.0 + j * 1.25, {'me': 'happy', 'bea': 'laugh', 'gus': 'evil', 'kim': 'happy', 'otto': 'flat'}[k])
        giant_at(t, 'happy', head=(0.15 + 0.08 * math.sin(t * 9), 0))
        cam_at(push(t, t0, t1, (CC.x - 12, CC.y - 9, 3.0), (CC.x - 10.5, CC.y - 8, 2.8)), (CC.x, CC.y, 2.2), lens=20, fstop=5)
    elif n == 126:  # The music stopped. (his finger on the button, the camera jolts)
        hide_all_but(['giant']); giant_at(t, 'evil'); k_ = ramp(t, w(127) + 0.1, 0.12)
        point_arm(g, 0, radio_pos() + Vector((0, 0, 1.6 - 0.5 * k_)) + fwd_of(g) * 1.4)
        rp = radio_pos(); cam_at(push(t, t0, t1, rp + V(-17, 6, -3), rp + V(-15, 5.5, -2.6)) + shake(t, 0.2 * pulse(t, w(127) + 0.2, w(127) + 0.4, 0.05)), rp.lerp(g_head(), 0.45), lens=28, fstop=4)
    elif n == 129:  # Everybody sat. (everybody, at once)
        hide_all_but(['me', 'gus', 'kim', 'otto', 'bea', 'dad']); chairs(5); dad_chair(t, 'flat'); k_ = ramp(t, w(130) - 0.15, 0.18)
        for k, j in (('me', 1), ('gus', 2), ('kim', 3), ('otto', 4)):
            sit_chair(C[k], t, j, 5, 'determined'); C[k].root.location.z += 1.4 * (1 - k_)
        march(bea, t, 0.4, 'happy', om=0.12, period=1.1)
        cam_at(push(t, t0, t1, (CC.x + 1, CC.y - 15, 6.0), (CC.x + 1, CC.y - 13.5, 5.6)), (CC.x, CC.y, 1.4), lens=22, fstop=5)
    elif n in (131, 133):  # Except Bea. She was still marching.
        hide_all_but(['me', 'gus', 'kim', 'otto', 'bea']); chairs(5)
        for k, j in (('me', 1), ('gus', 2), ('kim', 3), ('otto', 4)): sit_chair(C[k], t, j, 5, 'shock', head=(0, 0.3))
        a = march(bea, t, 0.4, 'laugh', om=0.12, period=1.1, t_start=w(129))
        if n == 131: bp = bea.root.location.copy(); f = fwd_of(bea); cam_at(push(t, t0, t1, bp + f * 9 + V(0, 0, 2.2), bp + f * 8 + V(0, 0, 2.0)), bp + V(0, 0, 2.0), lens=26, fstop=3)
        else: close_up(bea, t, t0, t1, side=0.8, dist=(6.2, 5.4), lens=32)
    elif n == 137:  # The giant looked at her.
        hide_all_but(['giant']); g_face(t, t0, t1, 'squint', side=-3.5, lean=0.25 * ramp(t, t0, 0.6), head=(0.45, -0.15))
    elif n == 142:  # Then at the last empty chair.
        hide_all_but(['me']); chairs(5); sit_chair(me, t, 1, 5, 'nervous', head=(0, -0.5)); p, yw = chair_spot(0, 5); cp = p.to_3d()
        f = Vector((-math.sin(yw), math.cos(yw), 0)); cam_at(push(t, t0, t1, cp + f * 6.5 + V(1.5, 0, 5.0), cp + f * 5.5 + V(1.2, 0, 4.0)), cp + V(0, 0, 1.4), lens=30, fstop=2.4)
    elif n in (148, 152):  # He pushed it under her with one finger. (the chair slides under Bea, she plops down)
        hide_all_but(['giant', 'bea', 'me', 'gus']); chairs(5, skip=(0,))
        for k, j in (('me', 1), ('gus', 2)): sit_chair(C[k], t, j, 5, 'shock')
        a = A0 + 0.12 * (w(148) - w(129)) + 0.4 - 0.25; bp = march_pos(a)
        sl = ease_out(span(t, w(149), w(155))); p0, yw = chair_spot(0, 5); cp = p0.lerp(bp, sl)
        chair_at(0, cp.x, cp.y, lerp(yw, yaw_to(math.cos(a), math.sin(a)), sl))
        if sl < 0.95: place(bea, bp.x, bp.y, yaw_to(-math.sin(a), math.cos(a))); stand(bea, t, 'shock')
        else: sit_on(bea, t, bp.x, bp.y, yaw_to(math.cos(a), math.sin(a)), 'happy')
        giant_at(t, 'smug', x=bp.x + 13, y=bp.y + 2, lean=0.85, head=(0.6, 0), radio=False); point_arm(g, 0, CH[0].location + V(1.2, 0, 1.6))
        o = Vector((math.cos(a), math.sin(a), 0)); bp3 = bp.to_3d()
        if n == 148: cam_at(push(t, t0, t1, bp3 + o * 7 + V(0, 0, 15), bp3 + o * 6 + V(0, 0, 13.5)), bp3 + V(1.5, 0, 0.5), lens=22, fstop=6)
        else: bh = head(bea); cam_at(push(t, t0, t1, bh + o * 5.0 + V(0, 0, 0.6), bh + o * 4.3 + V(0, 0, 0.6)), bh + V(0, 0, -0.4), lens=28, fstop=2.4)
    elif n == 156:  # I started breathing again.
        hide_all_but(['me']); chairs(5); sit_chair(me, t, 1, 5, 'shock' if t < w(158) else 'happy', head=(0, 0))
        me.torso_p.scale = (1 + 0.05 * pulse(t, w(158), w(159), 0.2), 1, 1); close_up(me, t, t0, t1, side=0.6, dist=(5.0, 4.4), up=0.4, lens=32)
    elif n in (160, 163):  # Round after round, the chairs disappeared. (chairs pop away, kim and otto drop out)
        k = 5 - (1 if t > w(161) else 0) - (1 if t > w(163) else 0) - (1 if t > w(165) else 0)
        who = ['me', 'bea', 'gus'] + (['kim'] if t < w(163) else []) + (['otto'] if t < w(165) else [])
        hide_all_but(who + ['giant']); chairs(max(k, 2)); giant_at(t, 'happy')
        for kk in who: march(C[kk], t, 1.0 + IDX[kk] * 1.25, 'nervous' if kk in ('kim', 'otto') else None)
        cam_at(push(t, t0, t1, (CC.x - 1, CC.y + 1, 22), (CC.x - 0.5, CC.y + 0.5, 19)) if n == 160 else push(t, t0, t1, (CC.x - 14, CC.y - 9, 6), (CC.x - 12.5, CC.y - 8, 5.5)),
               (CC.x + 0.5, CC.y, 0.5), lens=24 if n == 160 else 22, fstop=6)
    elif n in (166, 171):  # A dog won a chair. Nobody knows whose dog.
        hide_all_but(['me', 'gus', 'bea'] if n == 171 else []); chairs(3)
        p, yw = chair_spot(2, 3); DOG.location = (p.x, p.y, SH - 0.3); DOG.rotation_euler = (0, 0, yw); DOGHEAD.rotation_euler = (0.25 * math.sin(t * 6), 0, 0.3 * math.sin(t * 2))
        dp = Vector(DOG.location); f = Vector((-math.sin(yw), math.cos(yw), 0))
        if n == 166: cam_at(push(t, t0, t1, dp + f * 5.0 + V(0, 0, 1.6), dp + f * 4.2 + V(0, 0, 1.6)), dp + V(0, 0, 1.6), lens=28, fstop=2.2)
        else:
            for j, kk in enumerate(['me', 'bea', 'gus']):
                pp = dp + f * (3.5 + 0.0 * j) + Vector((f.y, -f.x, 0)) * (j - 1) * 2.4; place(C[kk], pp.x, pp.y, yaw_to(-f.x, -f.y)); act(C[kk], t, 'shrug', 'flat')
            touch('me', 'bea'); touch('bea', 'gus'); cam_at(push(t, t0, t1, dp + f * -4.5 + V(0, 0, 7.0), dp + f * -4.0 + V(0, 0, 6.5)), dp + f * 3.0 + V(0, 0, 2.2), lens=24, fstop=4)
    elif n in (175, 181):  # Soon there were two chairs left. And three of us.
        hide_all_but(['me', 'bea', 'gus', 'giant', 'dad'] if n == 181 else ['giant', 'dad']); chairs(2, a0=0.0); dad_chair(t, 'flat', sleep=True); giant_at(t, 'evil')
        if n == 181:
            for j, kk in enumerate(['me', 'bea', 'gus']): march(C[kk], t, 1.3 + j * 2.1, {'me': 'determined', 'bea': 'happy', 'gus': 'evil'}[kk], om=0.3)
            cam_at(push(t, t0, t1, (CC.x - 13, CC.y - 6, 3.4), (CC.x - 11.5, CC.y - 5.4, 3.0)), (CC.x, CC.y, 2.0), lens=22, fstop=5)
        else:
            cam_at(push(t, t0, t1, (CC.x - 8.5, CC.y - 3.5, 1.6), (CC.x - 7.5, CC.y - 3.0, 1.8)), (CC.x, CC.y, 2.0), lens=22, fstop=4)
    elif n in (185, 186, 188):  # Me. Bea. And Gus.
        c = {185: me, 186: bea, 188: gus}[n]; nm = {185: 'me', 186: 'bea', 188: 'gus'}[n]; hide_all_but([nm]); chairs(2, a0=0.0)
        march(c, t, {185: 1.3, 186: 3.4, 188: 5.5}[n], {185: 'determined', 186: 'laugh', 188: 'evil'}[n], om=0.3)
        close_up(c, t, t0, t1, side={185: -0.5, 186: 0.6, 188: -0.8}[n], dist=(4.8, 4.2), lens=34)
    elif n == 189:  # Gus is twelve.
        hide_all_but(['gus']); place(gus, CC.x - 9, CC.y + 2, EAST - 0.8); act(gus, t, 'flex', 'evil')
        gp = gus.root.location.copy(); cam_at(push(t, t0, t1, gp + V(4.5, -6.5, 2.0), gp + V(4.0, -5.6, 2.2)), gp + V(0, 0, 4.2), lens=28, fstop=2.4)
    elif n == 192:  # He has never lost a Saturday.
        hide_all_but(['gus']); place(gus, CC.x - 9, CC.y + 2, EAST); act(gus, t, 'akimbo', 'smug')
        gp = gus.root.location.copy(); cam_at(push(t, t0, t1, gp + V(7.0, 1.5, 0.8), gp + V(6.0, 1.3, 0.9)), gp + V(0, 0, 4.6), lens=22, fstop=3)
    elif n in (198, 202):  # He has never let anyone else win either.
        hide_all_but(['gus', 'me', 'bea']); chairs(2, a0=0.0)
        for j, kk in enumerate(['me', 'bea', 'gus']): march(C[kk], t, 1.3 + j * 2.1, {'me': 'nervous', 'bea': 'happy', 'gus': 'evil'}[kk], om=0.3)
        if n == 198: close_up(gus, t, t0, t1, side=0.9, dist=(4.6, 4.0), lens=34)
        else: gp = gus.root.location.copy(); f = fwd_of(gus); cam_at(push(t, t0, t1, gp + f * 7 + V(0, 0, 1.0), gp + f * 6 + V(0, 0, 1.2)), gp + V(0, 0, 4.0), lens=24, fstop=3)
    elif n == 206:  # The music stopped.
        hide_all_but(['giant']); giant_at(t, 'evil'); k_ = ramp(t, w(207) + 0.1, 0.12)
        point_arm(g, 0, radio_pos() + Vector((0, 0, 1.6 - 0.5 * k_)) + fwd_of(g) * 1.4)
        hp = g_head(); cam_at(push(t, t0, t1, hp + V(-16, -6, -6), hp + V(-14, -5.5, -5.5)) + shake(t, 0.2 * pulse(t, w(207) + 0.2, w(207) + 0.4, 0.05)), hp + V(0, 0, -4.5), lens=28, fstop=3)
    elif n in (209, 211):  # I sat. Bea sat.
        hide_all_but(['me', 'bea', 'gus']); chairs(2, a0=0.0); k1 = ramp(t, w(210) - 0.15, 0.18); k2 = ramp(t, w(212) - 0.15, 0.18)
        sit_chair(me, t, 0, 2, 'determined', a0=0.0); me.root.location.z += 1.4 * (1 - k1)
        sit_chair(bea, t, 1, 2, 'happy', a0=0.0); bea.root.location.z += 1.4 * (1 - k2)
        place(gus, CC.x, CC.y + RM, WEST); stand(gus, t, 'shock')
        c = me if n == 209 else bea; close_up(c, t, t0, t1, side=-0.7 if n == 209 else 0.7, dist=(5.6, 4.8), up=0.2, lens=30)
    elif n == 213:  # Gus was left standing.
        hide_all_but(['me', 'bea', 'gus']); chairs(2, a0=0.0); sit_chair(me, t, 0, 2, 'smug', a0=0.0); sit_chair(bea, t, 1, 2, 'laugh', a0=0.0)
        place(gus, CC.x - 0.5, CC.y + RM - 1.0, SOUTH + 0.4); stand(gus, t, 'shock', head=(0, 0.4 * math.sin(t * 5)))
        gp = gus.root.location.copy(); cam_at(push(t, t0, t1, gp + V(-3, 11, 5), gp + V(-2.5, 9.5, 4.6)), gp + V(0, -3, 1.5), lens=24, fstop=4)
    elif n == 217:  # His face went red.
        hide_all_but(['gus']); place(gus, CC.x - 0.5, CC.y + RM - 1.0, SOUTH + 0.4); stand(gus, t, 'angry')
        glow(gus, 0.6 * ramp(t, w(219), 0.4), rgb=(1.0, 0.1, 0.05)); close_up(gus, t, t0, t1, side=0.4, dist=(4.4, 3.8), lens=36)
    elif n in (221, 226):  # Then he grabbed Bea's chair. And pulled it right out from under her.
        glow(gus, 0.0); hide_all_but(['me', 'bea', 'gus']); chairs(2, a0=0.0, skip=(1,)); sit_chair(me, t, 0, 2, 'shock', a0=0.0)
        p, yw = chair_spot(1, 2, a0=0.0); f = Vector((-math.sin(yw), math.cos(yw), 0))
        yank = ease_out(span(t, w(227), w(227) + 0.35)) if n == 226 else 0.0
        cp = p.to_3d() - f * 1.6 * yank; chair_at(1, cp.x, cp.y, yw, tilt=(-0.3 * yank, 0))
        gp = p.to_3d() - f * (2.6 + 1.6 * yank); place(gus, gp.x, gp.y, yaw_to(f.x, f.y)); stand(gus, t, 'evil', arms=((1.45, -0.1), (1.45, -0.1)), lean=-0.25 * yank)
        fall = ease_out(span(t, w(229), w(229) + 0.3)) if n == 226 else 0.0
        sit_on(bea, t, p.x, p.y, yw, 'laugh' if n == 221 else ('shock' if fall < 0.5 else 'scream'), seat=lerp(SH, 0.35, fall))
        if n == 221: cam_at(push(t, t0, t1, p.to_3d() + f * 6 + V(-3, 0, 2.0), p.to_3d() + f * 5.2 + V(-2.6, 0, 2.0)), p.to_3d() - f * 1.4 + V(0, 0, 2.4), lens=26, fstop=3)
        else: rr = Vector((f.y, -f.x, 0)); cam_at(push(t, t0, t1, p.to_3d() + f * 7.5 + rr * 4 + V(0, 0, 2.2), p.to_3d() + f * 6.6 + rr * 3.5 + V(0, 0, 2.2)), p.to_3d() - f * 1.2 + V(0, 0, 1.6), lens=24, fstop=3)
    elif n == 234:  # Bea landed on the road.
        hide_all_but(['bea']); p, yw = chair_spot(1, 2, a0=0.0); place(bea, p.x, p.y, yw)
        sit_ground(bea, t, 'cry', arms=((0.4, 0.3), (0.4, 0.3)), head=(-0.2, 0)); close_up(bea, t, t0, t1, side=0.5, dist=(5.4, 4.6), up=-0.4, lens=32)
    elif n == 239:  # The whole street gasped. (the footstools look up, dad wakes)
        hide_all_but(['dale', 'price', 'mail', 'dad']); footstools(t, {'dale': 'shock', 'price': 'shock', 'mail': 'shock'}); dad_chair(t, 'shock')
        mp = V(FSP['price'][0], FSP['price'][1], 1.5); cam_at(push(t, t0, t1, mp + V(-12, -3, 1.5), mp + V(-10.5, -2.6, 1.6)), mp + V(0, 0, 0.6), lens=24, fstop=4)
    elif n == 243:  # Gus sat down and crossed his arms.
        hide_all_but(['gus', 'bea']); chairs(2, a0=0.0, skip=(1,)); p, yw = chair_spot(1, 2, a0=0.0); f = Vector((-math.sin(yw), math.cos(yw), 0))
        cp = p.to_3d() - f * 1.6; chair_at(1, cp.x, cp.y, yw); k_ = ramp(t, w(244), 0.25)
        sit_on(gus, t, cp.x, cp.y, yw, 'smug', arms=((lerp(0.3, 1.25, ramp(t, w(247), 0.3)), lerp(0.1, -0.75, ramp(t, w(247), 0.3))),) * 2)
        gus.root.location.z += 1.5 * (1 - k_); place(bea, p.x, p.y, yw); sit_ground(bea, t, 'cry', arms=((0.4, 0.3), (0.4, 0.3)))
        close_up(gus, t, t0, t1, side=-0.9, dist=(6.2, 5.4), up=0.6, lens=30)
    elif n == 250:  # The giant reached for Bea.
        hide_all_but(['giant', 'bea']); p, yw = chair_spot(1, 2, a0=0.0); place(bea, p.x, p.y, yw); sit_ground(bea, t, 'scream', head=(-0.5, 0))
        u = ease_out(span(t, t0, t1)); giant_at(t, 'flat', x=p.x + 12, y=p.y + 1, lean=0.75 * u, head=(0.55, 0), radio=False)
        point_arm(g, 0, head(bea) + V(0, 0, lerp(16, 4, u)))
        bp = head(bea); cam_at(bp + V(-4.0, 3.0, -0.8), bp.lerp(tip(g, 0), 0.6), lens=18, fstop=6)
    elif n in (255, 259):  # So I did the dumbest thing I have ever done.
        hide_all_but(['me']); chairs(2, a0=0.0); sit_chair(me, t, 0, 2, 'nervous' if n == 255 else 'determined', a0=0.0, head=(0, 0.3 if n == 255 else 0))
        close_up(me, t, t0, t1, side=-0.9 if n == 255 else 0.6, dist=(5.0, 4.4) if n == 255 else (4.2, 3.7), up=0.4, lens=34)
    elif n == 265:  # I stood up.
        hide_all_but(['me', 'giant']); chairs(2, a0=0.0); k_ = ramp(t, w(266), 0.3); p, yw = chair_spot(0, 2, a0=0.0)
        f = Vector((-math.sin(yw), math.cos(yw), 0))
        if k_ < 0.5: sit_chair(me, t, 0, 2, 'determined', a0=0.0); me.root.location.z += 1.0 * k_
        else: place(me, p.x + f.x * 1.0, p.y + f.y * 1.0, yw); stand(me, t, 'determined')
        giant_at(t, 'shock', x=CC.x + 16, y=CC.y + 9, lean=0.5, head=(0.5, 0), radio=False)
        mp = me.root.location.copy(); cam_at(push(t, t0, t1, mp + f * 5.5 + V(0, 0, 1.0), mp + f * 4.8 + V(0, 0, 1.2)), mp + V(0, 0, 3.0), lens=26, fstop=2.6)
    elif n in (268, 272):  # "Take my chair, Bea." She sat.
        hide_all_but(['me', 'bea']); chairs(2, a0=0.0, skip=(1,)); CH[1].location = (0, -400, 0); p, yw = chair_spot(0, 2, a0=0.0)
        f = Vector((-math.sin(yw), math.cos(yw), 0)); r = Vector((f.y, -f.x, 0))
        place(me, p.x + f.x * 2.2 + r.x * 1.8, p.y + f.y * 2.2 + r.y * 1.8, yaw_to(-r.x + f.x * 0.9, -r.y + f.y * 0.9)); stand(me, t, 'smile', arms=((0.05, 0.1), (1.2, 0.35)))
        if n == 268: place(bea, p.x + f.x * 2.4 - r.x * 0.2, p.y + f.y * 2.4 - r.y * 0.2, yaw_to(r.x + f.x * 0.9, r.y + f.y * 0.9)); stand(bea, t, 'sad')
        else:
            k_ = ramp(t, w(273) - 0.1, 0.25); sit_chair(bea, t, 0, 2, 'happy', a0=0.0); bea.root.location.z += 1.2 * (1 - k_)
        mp = (head(me) + head(bea)) / 2; cam_at(push(t, t0, t1, mp + f * 7 + r * 1.0 + V(0, 0, 0.6), mp + f * 6 + r * 0.8 + V(0, 0, 0.6)), mp + V(0, 0, -0.5), lens=26, fstop=2.6)
    elif n == 274:  # And I was the only one left standing.
        hide_all_but(['me', 'bea', 'gus', 'giant', 'dad']); chairs(2, a0=0.0, skip=(1,)); p1, yw1 = chair_spot(1, 2, a0=0.0)
        f1 = Vector((-math.sin(yw1), math.cos(yw1), 0)); cp = p1.to_3d() - f1 * 1.6; chair_at(1, cp.x, cp.y, yw1); sit_on(gus, t, cp.x, cp.y, yw1, 'smug')
        sit_chair(bea, t, 0, 2, 'nervous', a0=0.0); dad_chair(t, 'shock'); touch('gus', 'dad')
        place(me, CC.x - 6.5, CC.y - 1.0, EAST); stand(me, t, 'nervous'); giant_at(t, 'evil', radio=False, x=CC.x + 13)
        cam_at(push(t, t0, t1, (CC.x - 16, CC.y - 4, 1.4), (CC.x - 14, CC.y - 3.5, 1.6)), (CC.x + 2, CC.y, 6.0), lens=20, fstop=6)
    elif n == 282:  # The giant's huge hand came down: at the camera
        hide_all_but(['giant', 'me']); place(me, CC.x - 6.5, CC.y - 1.0, EAST); stand(me, t, 'scream', head=(-0.4, 0))
        giant_at(t, 'evil', x=CC.x + 4.5, y=CC.y - 1.0, lean=0.75, head=(0.5, 0), radio=False); k = ease_out(span(t, t0, t1))
        mp = me.root.location.copy(); point_arm(g, 0, mp + V(0, 0, 9 - 4.5 * k))
        cam_at(mp + V(-3.5, -3.0, 1.0), tip(g, 0) * 0.6 + mp * 0.4, lens=18, fstop=5)
    elif n == 288:  # He flipped me over like a pancake. (up, one full flip, lands on all fours)
        hide_all_but(['me']); u = span(t, w(289), w(289) + 0.75); x0, y0 = CC.x - 6.5, CC.y - 1.0; s = me.root.scale.x
        if u < 1:
            e = ease_out(u); place(me, x0, y0, NORTH); stand(me, t, 'scream', arms=((2.9, 0.6), (2.9, 0.6)))
            me.root.rotation_euler = (lerp(0, -math.pi / 2 - 2 * math.pi, e), 0, NORTH)
            me.root.location.z = lerp(0.3, 0.3 + 2.0 * s, e) + 7.0 * math.sin(math.pi * u)
        else: allfours(me, x0, y0 + 3.0 * s, NORTH, 'shock')
        cam_at(push(t, t0, t1, (x0 - 7, y0 - 3.5, 2.6), (x0 - 6.2, y0 - 3.0, 2.8)), (x0, y0 + 1.0, 3.2), lens=22, fstop=4)
    elif n == 295:  # And he put his feet on my back.
        hide_all_but(['giant', 'me']); touch('giant', 'me'); u = ease_out(span(t, w(297), w(299) + 0.1))
        giant_sit(t, 'smug', leg=1.83, leg_b=1.55); Fm = foot(g, 0); giant_sit(t, 'smug', leg=lerp(2.35, 1.83, u), leg_b=1.55)
        stool_at(me, Fm, WEST, 'shock' if u < 0.9 else 'cry', t)
        mp = back_top(me); cam_at(push(t, t0, t1, mp + V(-6.0, -9.0, 2.6), mp + V(-5.2, -8.0, 2.8)) + shake(t, 0.25 * pulse(t, w(299) + 0.05, w(299) + 0.2, 0.05)), mp + V(3, 0, 2.0), lens=22, fstop=4)
    elif n == 303:  # They smelled like old cheese and thunder.
        hide_all_but(['giant', 'me']); touch('giant', 'me'); giant_sit(t, 'smug', leg=1.83, leg_b=1.55); Fm = foot(g, 0)
        stool_at(me, Fm, WEST, 'squint' if t < w(308) else 'cry', t, head=-1.25)
        hp = head(me); cam_at(push(t, t0, t1, hp + V(-4.4, -1.4, 0.5), hp + V(-3.8, -1.1, 0.6)), hp + V(0, 0, 0.5), lens=28, fstop=2.0)
    # ================= ACT 4: the chair =================
    elif n == 310:  # Then Bea got up.
        hide_all_but(['bea']); chairs(2, a0=0.0); CH[1].location = (0, -400, 0); k_ = ramp(t, w(312), 0.3); p, yw = chair_spot(0, 2, a0=0.0)
        f = Vector((-math.sin(yw), math.cos(yw), 0))
        if k_ < 0.5: sit_chair(bea, t, 0, 2, 'determined', a0=0.0); bea.root.location.z += 0.8 * k_
        else: place(bea, p.x + f.x * 0.9, p.y + f.y * 0.9, yw); stand(bea, t, 'determined')
        close_up(bea, t, t0, t1, side=-0.4, dist=(5.2, 4.4), up=0.4, lens=32)
    elif n in (314, 322):  # She dragged her little chair across the road. All the way to the giant.
        hide_all_but(['bea', 'giant', 'me']); touch('giant', 'me'); giant_sit(t, 'flat', leg=1.83, leg_b=1.55); Fm = foot(g, 0)
        stool_at(me, Fm, WEST, 'shock', t, head=-1.2)
        x0, y0, x1, y1 = CC.x + 3.5, CC.y - 3.0, GS[0] - 9.5, GS[1] - 7.5
        bea_snail(t, x0, y0, x1, y1, w(314), w(328) + 0.5, 'determined'); bp = bea.root.location.copy(); f = fwd_of(bea)
        for a_ in bea.arms: a_.rotation_euler = (-0.55, 0, 0)
        chair_at(0, bp.x - f.x * 2.0, bp.y - f.y * 2.0, bea.root.rotation_euler.z + math.pi)
        if n == 314: cam_at(push(t, t0, t1, bp + f * 6 + V(3.5, 0, 1.6), bp + f * 5.2 + V(3.0, 0, 1.6)), bp + V(0, 0, 1.6) - f * 1.0, lens=26, fstop=3)
        else: cam_at(push(t, t0, t1, bp + V(-11, -6, 1.2), bp + V(-10, -5.5, 1.4)), bp.lerp(g_head(), 0.5), lens=18, fstop=6)
    elif n == 328:  # "You can sit too," she said.
        hide_all_but(['bea']); bx, by = BX, BY; yb = yaw_to(GS[0] - bx, GS[1] - by)
        place(bea, bx, by, yb); stand(bea, t, 'happy', arms=((0.05, 0.1), (lerp(0.05, 1.3, ramp(t, w(329), 0.3)), 0.3)), head=(-0.45, 0))
        f = fwd_of(bea); chair_at(0, bx + f.x * 1.8 + f.y * 1.5, by + f.y * 1.8 - f.x * 1.5, yb + math.pi)
        close_up(bea, t, t0, t1, side=0.7, dist=(5.4, 4.6), up=-0.6, lens=30)
    elif n in (334, 339, 344):  # The giant stared at her. For thirty years, nobody had ever offered him a chair.
        hide_all_but(['giant', 'me']); touch('giant', 'me'); fc = {334: 'shock', 339: 'sad', 344: 'cry'}[n]
        giant_sit(t, fc, leg=1.83, leg_b=1.55, head=(0.45, 0.35)); Fm = foot(g, 0); stool_at(me, Fm, WEST, 'nervous', t)
        hp = g_head(); side = {334: -5, 339: 5, 344: -2}[n]; d0 = {334: 14, 339: 12, 344: 10}[n]
        cam_at(push(t, t0, t1, hp + V(-d0, side - 4, -3.0), hp + V(-d0 + 2, side * 0.85 - 3.5, -2.5)), hp, lens=32, fstop=2.2)
    elif n in (349, 352):  # He sat down. Very carefully. (the giant lowers himself onto the tiny chair)
        hide_all_but(['giant', 'bea', 'me']); bx, by = BX, BY; cx, cy = CX, CY
        chair_at(0, cx, cy, WEST); allfours(me, GS[0] - 8.3, GS[1] - 1.0, WEST, 'shock', t=t)
        u = sm(span(t, w(349), w(354)))
        place(bea, BB[0], BB[1], BYAW); stand(bea, t, 'happy', head=(-0.5, 0))
        place(g, cx - 1.2, cy, EAST); stand(g, t, 'nervous', arms=((0.9, 0.5), (0.9, 0.5)), head=(0.45, 0), lean=0.35 * (1 - u))
        for L in g.legs: L.rotation_euler = (1.55 * u, 0, 0)
        hip_z = lerp(9.0 + 0.3, SH + 0.5 * 4.5, u); g.root.location.z = hip_z - 2 * 4.5
        cp = V(cx, cy, 0)
        if n == 349: cam_at(push(t, t0, t1, cp + V(17, -11, 3.0), cp + V(15, -9.5, 3.4)), cp + V(0, 0, 7.0), lens=20, fstop=6)
        else: cam_at(push(t, t0, t1, cp + V(-5.5, -6.5, 0.8), cp + V(-4.8, -5.8, 1.0)), cp + V(0, 0, 1.6 + 2.5 * (1 - u)), lens=22, fstop=4)
    elif n == 354:  # The chair went crack. (the pieces fly, the giant hangs in the air for a beat)
        hide_all_but(['giant', 'bea']); bx, by = BX, BY; cx, cy = CX, CY; tc = w(357)
        place(bea, BB[0], BB[1], BYAW); stand(bea, t, 'shock')
        if t < tc: chair_at(0, cx, cy, WEST); CH[0].scale = (1, 1, 1 - 0.12 * ramp(t, tc - 0.35, 0.3))
        else:
            CH[0].location = (0, -400, 0)
            for j, (o, off) in enumerate(CRK):
                a = j * 0.9 + 0.4; toss(o, t, tc, (cx + off.x, cy + off.y, 0.3 + off.z), (math.cos(a) * 7, math.sin(a) * 7, 6 + j % 3 * 2), spin=(6, 3, 2))
        place(g, cx - 1.2, cy, EAST); stand(g, t, 'shock', arms=((0.9, 0.5), (0.9, 0.5)), head=(0.3, 0))
        for L in g.legs: L.rotation_euler = (1.55, 0, 0)
        g.root.location.z = SH + 0.5 * 4.5 - 2 * 4.5 - 0.25 * ramp(t, tc - 0.35, 0.3)
        cp = V(cx, cy, 0); cam_at(push(t, t0, t1, cp + V(-4.5, -6.0, 0.6), cp + V(-4.0, -5.4, 0.7)), cp + V(0, 0, 1.4), lens=22, fstop=4)
    elif n == 358:  # The giant went boom.
        hide_all_but(['giant', 'bea']); bx, by = BX, BY; cx, cy = CX, CY; tc = w(357)
        for j, (o, off) in enumerate(CRK):
            a = j * 0.9 + 0.4; toss(o, t, tc, (cx + off.x, cy + off.y, 0.3 + off.z), (math.cos(a) * 7, math.sin(a) * 7, 6 + j % 3 * 2), spin=(6, 3, 2))
        place(bea, BB[0], BB[1], BYAW); stand(bea, t, 'shock')
        d = ease_out(span(t, w(361) - 0.2, w(361) + 0.05)) ** 2
        place(g, cx - 1.2, cy, EAST); stand(g, t, 'scream', arms=((2.4 * (1 - d) + 0.4, 0.8), (2.4 * (1 - d) + 0.4, 0.8)), head=(0.1, 0), lean=-0.15)
        for L in g.legs: L.rotation_euler = (1.65, 0, 0)
        g.root.location.z = lerp(SH + 0.5 * 4.5 - 2 * 4.5 - 0.25, 0.3 - 1.45 * 4.5, d)
        cp = V(cx, cy, 0); cam_at(push(t, t0, t1, cp + V(21, -9, 2.4), cp + V(19, -8, 2.6)) + shake(t, 0.6 * pulse(t, w(361), w(361) + 0.35, 0.05)), cp + V(0, 0, 7.0), lens=20, fstop=6)
    elif n in (362, 366):  # And he was the only one without a chair.
        hide_all_but(['giant', 'gus', 'dad', 'bea', 'me']); bx, by = BX, BY; cx, cy = CX, CY
        for j, (o, off) in enumerate(CRK):
            a = j * 0.9 + 0.4; toss(o, 99.0, 0.0, (cx + off.x, cy + off.y, 0.3 + off.z), (math.cos(a) * 7, math.sin(a) * 7, 6 + j % 3 * 2), spin=(6, 3, 2))
            o.location = (cx + off.x + math.cos(a) * 4.5, cy + off.y + math.sin(a) * 4.5, 0.5)
        place(g, cx - 1.2, cy, EAST); sit_ground(g, t, 'nervous', arms=((0.3, 0.3), (0.3, 0.3)), head=(0.25, 0.3 * math.sin(t * 2.5)))
        p1, yw1 = chair_spot(1, 2, a0=0.0); f1 = Vector((-math.sin(yw1), math.cos(yw1), 0))
        cp1 = p1.to_3d() - f1 * 1.6; chair_at(1, cp1.x, cp1.y, yw1); sit_on(gus, t, cp1.x, cp1.y, yw1, 'smug'); allfours(me, GS[0] - 8.3, GS[1] - 1.0, WEST, 'shock', t=t)
        dad_chair(t, 'flat', sleep=True); place(bea, BB[0], BB[1], BYAW); stand(bea, t, 'smug'); touch('giant', 'me')
        if n == 362: cam_at(push(t, t0, t1, (cx + 18, cy - 12, 15), (cx + 16, cy - 10.5, 13.5)), (cx - 6, cy + 3, 1.5), lens=20, fstop=6)
        else: hp = g_head(); cam_at(push(t, t0, t1, hp + V(13, -5, -2.5), hp + V(11.5, -4.4, -2.2)), hp, lens=30, fstop=2.4)
    elif n == 371:  # "Footstool," said Bea.
        hide_all_but(['bea']); bx, by = GS[0] - 9.5, GS[1] - 7.5; place(bea, BB[0], BB[1], BYAW)
        stand(bea, t, 'smug', arms=((0.05, 0.1), (lerp(0.05, 1.5, ramp(t, w(371), 0.25)), 0.0)), head=(-0.35, 0))
        close_up(bea, t, t0, t1, side=-0.6, dist=(5.2, 4.4), up=-0.4, lens=32)
    elif n == 374:  # The giant sighed.
        hide_all_but(['giant']); bx, by = BX, BY; cx, cy = CX, CY
        place(g, cx - 1.2, cy, EAST); sit_ground(g, t, 'sad', arms=((0.2, 0.2), (0.2, 0.2)), head=(0.35 + 0.15 * pulse(t, w(376), w(377), 0.3), 0))
        g.torso_p.scale = (1, 1, 1 - 0.04 * pulse(t, w(376), w(377), 0.3)); hp = g_head()
        cam_at(push(t, t0, t1, hp + V(12, 3, -2.0), hp + V(10.5, 2.6, -1.8)), hp, lens=32, fstop=2.4)
    elif n == 377:  # He got down on his hands and knees.
        g.torso_p.scale = (1, 1, 1); hide_all_but(['giant', 'bea']); bx, by = BX, BY; cx, cy = CX, CY
        u = ease_out(span(t, w(378), w(384) + 0.2)); place(bea, BB[0], BB[1], BYAW); stand(bea, t, 'smug')
        if u < 1:
            place(g, cx - 1.2, cy, WEST); sit_ground(g, t, 'sad', k=1 - u); g.root.rotation_euler = (lerp(0, -math.pi / 2, u), 0, WEST)
            for a_ in g.arms: a_.rotation_euler = (1.57 * u, 0, 0)
            for L in g.legs: L.rotation_euler = (1.57 * u, 0, 0)
            g.root.location.z = lerp(0.3 - 1.45 * 4.5, 0.3 + 9.0, u)
        else: allfours(g, cx - 1.2 - 13.5, cy, WEST, 'sad', head=-0.9)
        cam_at(push(t, t0, t1, (cx - 36, cy - 16, 5.0), (cx - 33, cy - 14.5, 5.5)), (cx - 11, cy, 7.0), lens=20, fstop=6)
    elif n in (385, 391):  # Mr. Dale stood up and stretched. Mrs. Price and the mailman stood up too.
        hide_all_but(['dale', 'price', 'mail']); u1 = ramp(t, w(387), 0.35); u2 = ramp(t, w(396), 0.35)
        for k, uu in (('dale', u1), ('price', u2), ('mail', u2)):
            x, y = FSP[k]
            if uu < 0.5: allfours(C[k], x, y, WEST, 'sad', t=t); C[k].root.location.z += 1.5 * uu
            else:
                place(C[k], x, y, WEST); act(C[k], t, 'cheer', 'laugh' if k == 'dale' else 'happy', k=min(1, (uu - 0.5) * 2))
                if k == 'dale': C[k].torso_p.scale = (1, 1, 1 + 0.06 * pulse(t, w(390), w(391), 0.3))
        foc = 'dale' if n == 385 else 'price'; fp = V(*FSP[foc], 2.6)
        cam_at(push(t, t0, t1, fp + (V(-7, 5.5, 1.0) if n == 391 else V(-9, -4, 1.0)), fp + (V(-6.2, 4.9, 1.2) if n == 391 else V(-8, -3.5, 1.2))), fp + (V(1.6, 0, 0) if n == 391 else V(0, 0, 0)), lens=24, fstop=3)
    elif n == 399:  # I was free.
        hide_all_but(['me']); x0, y0 = GS[0] - 8.3, GS[1] - 1.0; u = ramp(t, w(400), 0.35)
        if u < 0.5: allfours(me, x0, y0, WEST, 'shock', t=t); me.root.location.z += u
        else: place(me, x0, y0, WEST + 0.3); act(me, t, 'cheer', 'laugh'); bounce(me, t, 0.3, 8)
        hp = V(x0, y0, 3.0); cam_at(push(t, t0, t1, hp + V(-7, -2.5, 0.4), hp + V(-6, -2.2, 0.6)), hp, lens=28, fstop=2.4)
    # ================= ACT 5: now =================
    elif n in (402, 409):  # Now, every Saturday, a giant plays Musical Chairs with the whole street. (the giant on all fours in the ring)
        hide_all_but(['giant', 'bea', 'me', 'gus', 'dale', 'price', 'mail', 'dad']); dad_chair(t, 'flat', sleep=True)
        touch('bea', 'giant'); allfours(g, CC.x, CC.y + 1.5, WEST, 'flat', head=-0.9); bt = back_top(g, WEST); sit_on(bea, t, bt.x, bt.y, SOUTH, 'smug', seat=bt.z)
        ARM.location = (CC.x - 9.0, CC.y - 8.0, 0.3)
        dad.root.location = (CC.x - 9.0, CC.y - 8.0, dad.root.location.z)
        for j, k in enumerate(['me', 'gus', 'dale', 'price', 'mail']): march(C[k], t, 0.6 + j * 1.25, 'happy' if k != 'gus' else 'angry', om=0.3)
        for k in ['me', 'gus', 'dale', 'price', 'mail']:
            c = C[k]; p = c.root.location; d_ = Vector((p.x - CC.x, p.y - CC.y, 0)); d_.normalize(); np_ = CC.to_3d() + d_ * 13.0
            c.root.location.x, c.root.location.y = np_.x, np_.y
        if n == 402: cam_at(push(t, t0, t1, (CC.x - 6, CC.y + 26, 12), (CC.x - 5, CC.y + 23, 11)), (CC.x, CC.y + 1.5, 7.0), lens=22, fstop=6)
        else: cam_at(push(t, t0, t1, (CC.x - 16, CC.y + 19, 3.0), (CC.x - 14.5, CC.y + 17, 3.4)), (CC.x, CC.y + 1.5, 8.0), lens=20, fstop=6)
    elif n in (414, 419):  # But he is the chair. Bea sits on him every time.
        hide_all_but(['giant', 'bea']); touch('bea', 'giant'); allfours(g, CC.x, CC.y + 1.5, WEST, 'flat' if n == 414 else 'smile', head=-0.9)
        bt = back_top(g, WEST); sit_on(bea, t, bt.x, bt.y, SOUTH, 'smug' if n == 414 else 'laugh', seat=bt.z)
        if n == 414: cam_at(push(t, t0, t1, bt + V(3, 13, 2.5), bt + V(2.6, 11.5, 2.4)), bt + V(0, 0, 0.8), lens=26, fstop=4)
        else: close_up(bea, t, t0, t1, side=0.5, dist=(5.4, 4.6), lens=32)
    elif n in (425, 429):  # She is still slow. She never has to hurry.
        hide_all_but(['giant', 'bea', 'me', 'gus']); touch('bea', 'giant'); allfours(g, CC.x, CC.y + 1.5, WEST, 'flat', head=-0.9); bt = back_top(g, WEST)
        if n == 425:  # Bea climbing up slowly: lifted step by step
            wv = 0.5 + 0.5 * math.sin((t - t0) * 2.2 - 1.6)   # a very slow wave
            sit_on(bea, t, bt.x, bt.y, SOUTH, 'smile', arms=((0.35, 0.12), (lerp(0.35, 2.6, wv), 0.4)), seat=bt.z)
            close_up(bea, t, t0, t1, side=0.8, dist=(6.4, 5.6), lens=30)
        else:
            sit_on(bea, t, bt.x, bt.y, SOUTH, 'happy', arms=((-0.25, 0.55), (-0.25, 0.55)), seat=bt.z)
            for j, k in enumerate(['me', 'gus']): march(C[k], t, 4.0 + j * 1.5, 'happy' if k == 'me' else 'angry', om=0.5)
            for k in ['me', 'gus']:
                c = C[k]; p = c.root.location; d_ = Vector((p.x - CC.x, p.y - CC.y, 0)); d_.normalize(); np_ = CC.to_3d() + d_ * 13.0
                c.root.location.x, c.root.location.y = np_.x, np_.y
            close_up(bea, t, t0, t1, side=-0.6, dist=(6.0, 5.2), lens=30)
    elif n == 434:  # And Gus?
        hide_all_but(['me']); place(me, CC.x - 10, CC.y - 5, EAST - 0.4); stand(me, t, 'squint', head=(0, -0.4))
        close_up(me, t, t0, t1, side=0.5, dist=(4.6, 4.0), lens=34)
    else:  # Gus is still looking for a chair. (every seat taken: Bea on the giant, dad in his armchair, the dog on a chair)
        hide_all_but(['gus', 'giant', 'bea', 'dad']); touch('bea', 'giant'); allfours(g, CC.x, CC.y + 1.5, WEST, 'flat', head=-0.9); bt = back_top(g, WEST)
        sit_on(bea, t, bt.x, bt.y, SOUTH, 'laugh', seat=bt.z); dad_chair(t, 'flat', sleep=True); ARM.location = (CC.x - 9.0, CC.y - 8.0, 0.3)
        dad.root.location = (CC.x - 9.0, CC.y - 8.0, dad.root.location.z)
        chair_at(3, CC.x - 13, CC.y + 6, WEST); DOG.location = (CC.x - 13, CC.y + 6, SH - 0.3); DOG.rotation_euler = (0, 0, WEST)
        walk(gus, t, CC.x - 6, CC.y + 12, CC.x - 16, CC.y + 12, t0 - 0.2, t1 + 0.6, 'sad')
        gp = gus.root.location.copy(); cam_at(push(t, t0, t1, gp + V(-7, 5, 2.6), gp + V(-6.2, 4.4, 2.8)), gp + V(1, -3, 3.0), lens=22, fstop=3)
