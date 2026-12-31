# "In this town, a giant granny plays Simon Says every Sunday." (30.11.2026, built on redlight: same cast, same street, same pace)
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
    'granny': dict(top='sweater', top_fab=fab_knit((0.78, 0.32, 0.55), (0.96, 0.9, 0.84), (0.35, 0.55, 0.8)), rib=(0.6, 0.2, 0.42), sleeve='long',
                   pants='slacks', pants_fab=fab_flat((0.42, 0.4, 0.45), 0.05, 82), shoes='brown', hair='perm', hair_rgb=(0.86, 0.86, 0.84),
                   glasses=True, glasses_rgb=(0.75, 0.05, 0.08), face='smug', seed=81, skin='light'),
    'dale': dict(top='sweater', top_fab=fab_knit((0.1, 0.45, 0.45), (0.9, 0.85, 0.7), (0.8, 0.3, 0.1)), rib=(0.08, 0.35, 0.35), sleeve='long', pants='slacks',
                 pants_fab=fab_flat((0.3, 0.3, 0.32), 0.05, 72), shoes='black', face='smile', seed=72, skin='tan'),
    'price': dict(top='sweater', top_fab=fab_flat((0.6, 0.1, 0.45), 0.05, 73), rib=(0.45, 0.06, 0.32), sleeve='long', pants='slacks',
                  pants_fab=fab_flat((0.08, 0.08, 0.1), 0.05, 74), shoes='black', hair='long', hair_rgb=(0.75, 0.25, 0.04), face='smug', seed=73, skin='brown'),
    'mail': dict(top='shirt', top_fab=fab_flat((0.45, 0.62, 0.85), 0.03, 75), sleeve='short', pants='slacks', pants_fab=fab_flat((0.1, 0.15, 0.35), 0.05, 76),
                 shoes='black', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), hat='cap', hat_rgb=(0.1, 0.18, 0.45), face='smile', seed=75, skin='brown'),
}
SCALE = {'me': 0.78, 'bea': 0.6, 'gus': 0.92, 'granny': 4.5}
MUSIC = 'tense'
SW = [0, 4, 7, 11, 15, 20, 27, 35, 38, 41, 46, 47, 50, 54, 58, 62, 66, 70, 73, 74, 79, 84, 86, 89, 91, 95, 100, 104, 108, 112, 116, 120,
      123, 126, 131, 136, 143, 145, 148, 150, 153, 158, 163, 167, 172, 175, 178, 184, 191, 197, 203, 208, 215, 219, 225, 230, 234, 240,
      244, 248, 252, 255, 258, 262, 265, 269, 275, 279, 282, 286, 293, 301, 308, 310, 314, 316, 318, 323, 326, 332, 337, 344, 348, 355,
      359, 363, 370, 374, 378, 385, 387, 391, 392, 399, 405, 409, 415, 420, 424, 429, 432]
SHOTS = [0.0] + [w(i) for i in SW[1:]]
SOUNDS = [
    (w(4), 'thud', -4), (w(22), 'whoosh', -8), (w(33), 'sting', -10), (w(40), 'pop', -8), (w(45), 'record_scratch', -8), (w(46), 'whoosh', -4),
    (w(57), 'boing', -6), (w(60), 'gasp', -10), (w(62), 'whoosh', -4), (w(73), 'whoosh', -4), (w(88), 'ding', -10), (w(111), 'record_scratch', -8),
    (w(128), 'pop', -10), (w(135), 'pop', -8), (w(141), 'thud', -6), (w(144), 'ding', -8), (w(149), 'boing', -6), (w(151), 'boing', -8),
    (w(155), 'sting', -12), (w(165), 'kid_laugh', -12), (w(174), 'sting', -10), (w(201), 'pop', -10), (w(239), 'kid_laugh', -10),
    (w(243), 'boing', -10), (w(256), 'sting', -6), (w(262), 'whistle', -6), (w(272), 'thud', -4), (w(275), 'whoosh', -6),
    (w(301) - 1.4, 'riser', -10), (w(318), 'ding', -6), (w(325), 'record_scratch', -6), (w(347), 'thud', -8), (w(357), 'pop', -6),
    (w(360), 'boing', -6), (w(364), 'boing', -6), (w(371), 'boing', -6), (w(386), 'whoosh', -6), (w(391), 'whoosh', -4),
    (w(408), 'ding', -8), (w(419), 'pop', -8), (w(435), 'ding', -6),
]

# ---------- the wider world (as redlight) ----------
box('ground2', (600, 400, 1), (0, 265.6, -0.5), grass, 0)
for _i, _x in enumerate(range(-80, 130, 14)): inst(oak, ko, lo_, _x + rng.uniform(-3, 3), 84 + rng.uniform(-6, 6), rng.uniform(0, 6.28), rng.uniform(0.8, 1.1))

# ---------- the game: where everyone stands ----------
PX = 12.0                                    # the players' line, facing EAST towards the granny
LANE = {'dale': 13.0, 'me': 17.5, 'bea': 20.0, 'gus': 24.0, 'dad': 28.0, 'price': 31.5}
GX, GY = 40.0, 23.0                          # the granny, facing WEST
G1 = (24.0, 22.0)                            # where she leans in to grab me
G2 = (35.0, 14.0)                            # by her bag, holding me (her left arm, on the -y side, does the holding)
BAGP = (30.0, 9.0)                          # her handbag, on the road on her right

# ---------- props ----------
_lth = flat('bagm', (0.24, 0.05, 0.12), 0.4); _lin = flat('bagin', (0.16, 0.06, 0.12), 0.9); _gold = flat('bagg', (0.95, 0.72, 0.2), 0.25)
BAG = empty('bag', (BAGP[0], BAGP[1], 0.3))
box('bagf', (10, 6.5, 0.5), (0, 0, 0.25), _lth, 0.2, BAG)
box('bagfi', (9.0, 5.5, 0.1), (0, 0, 0.55), _lin, 0.0, BAG)
for _s in (-1, 1):
    box(f'bagw{_s}', (10, 0.5, 8), (0, _s * 3.0, 4), _lth, 0.2, BAG)
    box(f'bagwi{_s}', (9.0, 0.1, 7.4), (0, _s * 2.7, 4), _lin, 0.0, BAG)
    box(f'bags{_s}', (0.5, 6.5, 8), (_s * 4.75, 0, 4), _lth, 0.2, BAG)
    box(f'bagsi{_s}', (0.1, 5.5, 7.4), (_s * 4.45, 0, 4), _lin, 0.0, BAG)
    box(f'bagh{_s}', (0.5, 0.5, 3.4), (_s * 3.0, 0, 9.6), _lth, 0.15, BAG)
box('baghb', (6.5, 0.5, 0.5), (0, 0, 11.3), _lth, 0.15, BAG)
LID = empty('baglidp', (0, 3.25, 8.0), BAG)
box('baglid', (10.3, 6.6, 0.45), (0, -3.25, 0.22), _lth, 0.2, LID)
box('bagclasp', (1.3, 0.3, 1.1), (0, -6.5, -0.3), _gold, 0.08, LID)
_bl = bpy.data.lights.new('baglight', 'POINT'); _bl.energy = 2500; _bl.shadow_soft_size = 2.0; _bl.color = (1.0, 0.9, 0.8)
BAGLIGHT = bpy.data.objects.new('baglight', _bl); link(BAGLIGHT); BAGLIGHT.location = (BAGP[0], BAGP[1], 7.0)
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
LETTER = box('letter', (0.9, 0.05, 0.6), (0, -400, 0), flat('letm', (0.96, 0.94, 0.88), 0.7), 0.01)


# ---------- helpers ----------
def span(t, t0, t1): return min(1.0, max(0.0, (t - t0) / max(1e-3, t1 - t0)))
def cam_at(pos, tgt, lens=32, fstop=1.6): aim(Vector(pos), Vector(tgt), lens=lens, fstop=fstop)
def head(c): return head_pos(c)
def shake(t, k=0.1, f=55): return Vector((math.sin(t * f) * k, 0, math.cos(t * f * 1.3) * k))


def tip(c, i):
    bpy.context.view_layer.update(); return c.arms[i].matrix_world @ Vector((0, 0, -2.0))


def point_arm(c, i, target):
    """Turn arm i so it points straight at a world position (arms have no elbows)."""
    bpy.context.view_layer.update()
    S = c.arms[i].matrix_world.translation; inv = c.torso_p.matrix_world.to_3x3().normalized().inverted()
    d = (inv @ (Vector(target) - S)).normalized()
    f = math.atan2(d.y, math.sqrt(d.x ** 2 + d.z ** 2)); cf = math.cos(f)
    b = math.atan2(-d.x / max(cf, 1e-4), -d.z / max(cf, 1e-4))
    c.arms[i].rotation_euler = (f, b, 0)


def lid(open_k):
    LID.rotation_euler = (-1.95 * sm(open_k), 0, 0)


def bagc(z=0.0): return Vector((BAGP[0], BAGP[1], 0.3 + z))


def line_up(t, who, faces=None):
    faces = faces or {}
    for k in who:
        place(C[k], PX, LANE[k], EAST); stand(C[k], t, faces.get(k, CAST[k]['face']), arms=((0.05, 0.1), (0.05, 0.1)))


def granny_at(t, face=None, x=GX, y=GY, yaw=WEST, arms=((0.05, 0.1), (0.05, 0.1)), head=(0.15, 0), lean=0.0):
    g = C['granny']; place(g, x, y, yaw); stand(g, t, face, arms=arms, head=head, lean=lean)


def g_head(): return head(C['granny'])


def g_low(t, t0, t1, face, arms=((0.05, 0.1), (0.05, 0.1)), lean=0.0, head=(0.3, 0), x=GX, y=GY, side=0.0, d=(26, 22), z=2.0):
    """The granny from the players' side, low, looking up at her."""
    granny_at(t, face, x=x, y=y, arms=arms, lean=lean, head=head)
    hp = g_head(); cam_at(push(t, t0, t1, (x - d[0], y + side, z), (x - d[1], y + side * 0.9, z + 0.6)), hp + Vector((0, 0, -2.5)), lens=24, fstop=4)


def g_face(t, t0, t1, face, side=3.0, dist=(15, 13), lens=34, **kw):
    """Close on the granny's face (she faces WEST, so the camera stands west of her head)."""
    granny_at(t, face, **kw); hp = g_head()
    cam_at(push(t, t0, t1, hp + Vector((-dist[0], side, -1.5)), hp + Vector((-dist[1], side * 0.85, -1.2))), hp, lens=lens, fstop=2.2)


def lifted(c, t, t0, x, y, yaw, face='scream', up=34.0):
    """Snatched from above: whoosh up and out of the shot (the granny's hand is off screen)."""
    u = ease_out(span(t, t0 + 0.18, t0 + 0.63)); place(c, x, y, yaw); c.root.location.z = 0.3 + up * u * u
    stand(c, t, face, arms=((2.9 * u, 0.4), (2.9 * u, 0.4)), head=(-0.3 * u, 0)); c.root.rotation_euler = (0.25 * u, 0.0, yaw)


def sit(c, t, face, arms=((0.3, 0.12), (0.3, 0.12)), head=(0, 0), k=1.0):
    """Sitting on the ground, legs straight out in front."""
    stand(c, t, face, arms=arms, head=head)
    for L in c.legs: L.rotation_euler = (1.55 * k, 0, 0)
    c.root.location.z = 0.3 - 1.45 * c.root.scale.x * k


def hop(c, t, t0, dur=0.5, h=2.2):
    """A jump: up and down once, legs tucked at the top."""
    u = span(t, t0, t0 + dur)
    if 0 < u < 1:
        s = math.sin(math.pi * u); c.root.location.z += h * s * c.root.scale.x
        for L, sg in zip(c.legs, (1, -1)): L.rotation_euler = (0.5 * s, 0, 0)


def toes(c, t, face, k):
    """Bending down to touch the toes."""
    stand(c, t, face, arms=((lerp(0.05, 0.55, k), 0.08), (lerp(0.05, 0.55, k), 0.08)), head=(0.3 * k, 0), lean=1.15 * k)


def hand_to(c, i, target, k):
    """Blend arm i from where it is towards pointing at target (a hand on the head, the nose, the tummy)."""
    if k <= 0: return
    r0 = c.arms[i].rotation_euler.copy(); point_arm(c, i, target); r1 = c.arms[i].rotation_euler.copy()
    c.arms[i].rotation_euler = (lerp(r0.x, r1.x, k), lerp(r0.y, r1.y, k), lerp(r0.z, r1.z, k))


def fwd_of(c):
    yaw = c.root.rotation_euler.z; return Vector((-math.sin(yaw), math.cos(yaw), 0))


def scratch(c, t, k, spot='head', i=1):
    """Hand to the top of the head ('head'), the nose ('nose') or the tummy ('tummy'), rubbing a little."""
    bpy.context.view_layer.update(); hp = head(c); s = c.root.scale.x; f = fwd_of(c)
    rub = 0.12 * math.sin(t * 22) * s
    if spot == 'head': tg = hp + Vector((0, 0, 1.6 * s + rub))
    elif spot == 'nose': tg = hp + f * (1.2 * s) + Vector((0, 0, -0.1 * s + rub))
    else: tg = hp + f * (1.6 * s) + Vector((rub, 0, -3.0 * s))
    hand_to(c, i, tg, k)


def chicken(c, t, face, k=1.0, speed=13):
    """The chicken dance: elbows-out flapping, a little bob."""
    fl = 0.5 + 0.45 * math.sin(t * speed)
    stand(c, t, face, arms=((0.35 * k, (0.2 + fl) * k), (0.35 * k, (0.2 + fl) * k)), head=(0.15 * math.sin(t * speed * 0.5), 0), lean=0.1 * k)
    c.root.location.z = 0.3 + abs(math.sin(t * speed * 0.5)) * 0.25 * c.root.scale.x * k


def fall_over(c, t, t0, face, k_dur=0.35):
    """Topples sideways and lands flat."""
    u = ease_out(span(t, t0, t0 + k_dur)); c.root.rotation_euler = (math.pi / 2 * u, 0, c.root.rotation_euler.z)
    c.root.location.z = lerp(0.3, 0.5 * c.root.scale.x + 0.05, u)
    if face: c.set_face(face)


def in_bag(c, dx, dy, t, face, arms=((0.05, 0.1), (0.05, 0.1)), sitting=False, yaw=SOUTH, head=(0, 0)):
    place(c, BAGP[0] + dx, BAGP[1] + dy, yaw, z=0.85)
    if sitting: sit(c, t, face, arms=arms, head=head); c.root.location.z += 0.55
    else: stand(c, t, face, arms=arms, head=head)


def climb_out(c, t, t_jump, land, yaw=WEST, face='laugh'):
    """Pops out over the bag's rim and lands on the road."""
    j = span(t, t_jump - 0.05, t_jump + 0.6)
    if t < t_jump - 0.05: in_bag(c, 0, 0, t, 'nervous'); c.root.location.z = 0.85 - 3.0; return
    start = bagc(3.0); end = Vector((land[0], land[1], 0.3)); p = start.lerp(end, j)
    place(c, p.x, p.y, yaw); c.root.location.z = lerp(start.z, 0.3, j) + 7.5 * math.sin(math.pi * j)
    act(c, t, 'cheer', face, k=1 - 0.6 * j)


def lift_at(lv, lean_g=0.0):
    """The granny (at G2) holds me at her right hand; lv 0 = just above the road, 1 = high over the bag."""
    g = C['granny']; hp = g_head()
    low = Vector((21.0, 17.5, 6.0)); high = bagc(17.0)
    point_arm(g, 0, low.lerp(high, lv)); T = tip(g, 0); return T


def hang(me, T, t, face, yaw=WEST):
    place(me, T.x, T.y, yaw); me.root.location.z = T.z - 2.3 - 4.7 * me.root.scale.x  # just under her hand block
    act(me, t, 'panic', face); me.legs[0].rotation_euler = (0.35 * math.sin(t * 9), 0, 0); me.legs[1].rotation_euler = (-0.35 * math.sin(t * 9), 0, 0)


def bea_spot(): return (PX + 1.6, LANE['bea'] - 1.0)


def shot(t):
    i = max(k for k, s0 in enumerate(SHOTS[:-1]) if s0 <= t + 1e-6); t0, t1 = SHOTS[i], SHOTS[i + 1]; n = SW[i]
    me, bea, gus, dad, g = C['me'], C['bea'], C['gus'], C['dad'], C['granny']
    dale, price, mail = C['dale'], C['price'], C['mail']
    for o in (DOG, LETTER): o.location = (0, -400, 0)
    DOG.rotation_euler = (0, 0, 0); DOGHEAD.rotation_euler = (0, 0, 0)
    for c in (me, bea, gus, dad, g, dale, price, mail): c.neck.scale = (1, 1, 1)
    lid(1.0 if n < 275 or n >= 355 else (ramp(t, w(282), 0.5) if 282 <= n < 344 else 0.0))
    _bl.energy = 400 if n == 27 else 2500
    BAG.location = (BAGP[0], BAGP[1], 0.3)
    ALL = ['me', 'bea', 'gus', 'dad', 'dale', 'price']
    # ================= ACT 1: the rule =================
    if n == 0:  # In this town, a giant: whip from behind the line onto her
        hide_all_but(ALL + ['granny']); line_up(t, ALL, {'me': 'determined', 'bea': 'laugh', 'gus': 'evil', 'dad': 'flat', 'dale': 'nervous', 'price': 'squint'})
        granny_at(t, 'smug', arms=((0.05, 0.1), (lerp(0.05, 2.7, ramp(t, 0.5, 0.5)), 0.4)))
        u = ease_out(span(t, t0, t1)); hp = g_head()
        cam_at(Vector((-14, 25.5, 2.2)).lerp(Vector((14, 22, 12)), u), Vector((PX, 22, 4)).lerp(hp, min(1, u * 1.3)), lens=22, fstop=4)
    elif n == 4:  # granny plays: low on her, she pushes up her glasses
        hide_all_but(['granny']); g_low(t, t0, t1, 'smug', arms=((0.05, 0.1), (lerp(0.05, 2.75, ramp(t, t0, 0.3)), -0.2)), side=-6)
    elif n == 7:  # Simon Says every Sunday: my face
        hide_all_but(['me', 'bea', 'granny']); line_up(t, ['me', 'bea'], {'me': 'determined', 'bea': 'laugh'}); granny_at(t, 'smug')
        stand(me, t, 'determined', head=(-0.15, 0.15 - 0.2 * span(t, t0, t1))); close_up(me, t, t0, t1, side=-0.5, dist=(5.4, 4.6), lens=34)
    elif n == 11:  # With the whole street: along the line
        hide_all_but(ALL + ['granny']); line_up(t, ALL, {'me': 'determined', 'bea': 'laugh', 'gus': 'evil', 'dad': 'flat', 'dale': 'smile', 'price': 'smug'})
        granny_at(t, 'flat')
        cam_at(push(t, t0, t1, (PX + 9, 7.5, 3.6), (PX + 8, 9.0, 3.8)), (PX, 24, 3.4), lens=24, fstop=4)
    elif n == 15:  # Do anything Simon didn't say: she wags a finger
        hide_all_but(['granny']); g_low(t, t0, t1, 'angry', arms=((0.05, 0.1), (2.0 + 0.12 * math.sin(t * 12), -0.25)), lean=0.08, side=5)
    elif n == 20:  # and she drops you in her handbag: push on the bag, her hand pats it
        hide_all_but(['granny']); granny_at(t, 'evil', x=BAGP[0] + 8, y=BAGP[1] + 6, yaw=WEST + 0.5, lean=0.35, head=(0.45, 0))
        point_arm(g, 1, bagc(11.5 + 0.8 * abs(math.sin(t * 7))))
        cam_at(push(t, t0, t1, bagc(4) + Vector((-27, 11, 2)), bagc(4) + Vector((-24, 9.5, 2.5))), bagc(10), lens=24, fstop=5)
    elif n == 27:  # Nobody has ever come out of the handbag: down into the dark
        hide_all_but([]); u = span(t, t0, t1)
        cam_at(bagc(9 + 9 * (1 - u)) + Vector((0, -3.5 * (1 - u) - 0.5, 0)), bagc(0.5), lens=24, fstop=3)
    elif n == 35:  # "Simon says wave."
        hide_all_but(['granny']); g_low(t, t0, t1, 'smug', arms=((0.05, 0.1), (2.75 + 0.25 * math.sin(t * 13), 0.55)), side=-4)
    elif n == 38:  # Mr. Dale waved.
        hide_all_but(['dale', 'me']); line_up(t, ['dale', 'me']); act(dale, t, 'wave', 'happy', wiggle=1.0)
        close_up(dale, t, t0, t1, side=-0.6, dist=(5.4, 4.6), lens=32)
    elif n == 41:  # Then he scratched his nose.
        hide_all_but(['dale']); line_up(t, ['dale']); act(dale, t, 'wave', 'smile', k=1 - ramp(t, t0, 0.25))
        sc_ = ramp(t, w(43), 0.25); scratch(dale, t, sc_, 'nose', 0)
        dale.set_face('shock' if t > w(45) else ('happy' if sc_ > 0.5 else 'smile'))
        close_up(dale, t, t0, t1, side=0.7, dist=(4.8, 4.2), lens=34)
    elif n == 46:  # Handbag.
        hide_all_but(['dale', 'me']); line_up(t, ['me'], {'me': 'shock'}); lifted(dale, t, t0, PX, LANE['dale'], EAST)
        cam_at((PX + 9, LANE['dale'] + 4, 2.4), (PX, LANE['dale'], 4.5), lens=24, fstop=3)
    elif n == 47:  # "Simon says sit."
        hide_all_but(ALL + ['granny']); granny_at(t, 'smug', arms=((0.05, 0.1), (1.2 - 0.5 * ramp(t, t0, 0.3), 0.0)))
        for k in ['me', 'bea', 'gus', 'dad', 'price']:
            place(C[k], PX, LANE[k], EAST); sit(C[k], t, 'flat', k=ramp(t, w(49), 0.25))
        cam_at(push(t, t0, t1, (PX + 14, 37, 6), (PX + 13, 35.5, 5.5)), (PX, 24, 1.8), lens=24, fstop=4)
    elif n == 50:  # Mrs. Price sat down.
        hide_all_but(['price']); place(price, PX, LANE['price'], EAST); k = ramp(t, w(52), 0.3)
        sit(price, t, 'smug', k=k); DOG.location = (PX + 0.4, LANE['price'] + 0.1, 0.3); DOG.rotation_euler = (0, 0, EAST)
        price.root.location.z += 1.3 * k * price.root.scale.x
        close_up(price, t, t0, t1, side=1.2, dist=(6.5, 5.6), lens=28)
    elif n == 54:  # Right on her dog.
        hide_all_but(['price']); place(price, PX, LANE['price'], EAST); sit(price, t, 'shock'); price.root.location.z += 1.3 * price.root.scale.x
        DOG.location = (PX + 0.4, LANE['price'] + 0.1, 0.3); DOG.rotation_euler = (0, 0, EAST); DOGHEAD.rotation_euler = (0.3 * math.sin(t * 9), 0, 0.3)
        dp = Vector(DOG.location); cam_at(push(t, t0, t1, dp + Vector((5.0, -2.5, 1.2)), dp + Vector((4.2, -2.1, 1.3))), dp + Vector((0, 0, 1.8)), lens=28, fstop=2.4)
    elif n == 58:  # The dog stood up.
        hide_all_but(['price']); place(price, PX, LANE['price'], EAST); u = ease_out(span(t, w(59), w(59) + 0.5))
        sit(price, t, 'scream' if u > 0.3 else 'shock', arms=((0.3 + 2.4 * u, 0.5 * u), (0.3 + 2.4 * u, 0.5 * u))); price.root.location.z += (1.3 + 1.6 * u) * price.root.scale.x
        DOG.location = (PX + 0.4, LANE['price'] + 0.1, 0.3 + 1.6 * u); DOG.rotation_euler = (0, 0, EAST)
        pp = price.root.location.copy(); cam_at(push(t, t0, t1, pp + Vector((8, 3.5, 2.5)), pp + Vector((7, 3.0, 2.8))), pp + Vector((0, 0, 2.6)), lens=26, fstop=3)
    elif n == 62:  # Handbag. Both of them.
        hide_all_but(['price', 'dad']); line_up(t, ['dad'], {'dad': 'flat'})
        lifted(price, t, t0, PX, LANE['price'], EAST); price.root.location.z += 1.6
        u = ease_out(span(t, t0 + 0.18, t0 + 0.63)); DOG.location = (PX + 0.4, LANE['price'] + 0.1, 1.9 + 34 * u * u); DOG.rotation_euler = (0.4 * u, 0, EAST)
        cam_at((PX + 8, LANE['price'] + 5, 2.2), (PX, LANE['price'], 4.5), lens=24, fstop=3)
    elif n in (66, 70):  # The mailman was just delivering a letter.
        hide_all_but(['mail']); walk(mail, t, PX - 14, 1.0, PX - 2, 1.0, w(66) - 0.4, w(73) + 0.6, 'happy'); mail.arms[1].rotation_euler = (1.1, 0.1, 0)
        bpy.context.view_layer.update(); LETTER.matrix_world = Matrix.Translation(tip(mail, 1) + Vector((0, 0.3, 0.3))) @ Euler((0, 0, EAST)).to_matrix().to_4x4()
        mc = mail.root.location.copy()
        if n == 66: cam_at(push(t, t0, t1, mc + Vector((6.0, 7.0, 3.0)), mc + Vector((5.0, 6.0, 2.8))), mc + Vector((0, 0, 4.3)), lens=30, fstop=2.2)
        else: close_up(mail, t, t0, t1, side=0.8, dist=(5.0, 4.4), lens=32)
    elif n == 73:  # Handbag.
        hide_all_but(['mail']); x = PX - 14 + 12 * span(w(73), w(66) - 0.4, w(73) + 0.6)
        lifted(mail, t, t0, x, 1.0, EAST); toss(LETTER, t, t0 + 0.1, (x, 1.0, 5.5), (0.5, 1.0, 2.0))
        cam_at((x + 6, 8, 2.2), (x, 1.0, 4.5), lens=24, fstop=3)
    elif n == 74:  # My dad has played for thirty years
        hide_all_but(['dad', 'gus', 'granny']); line_up(t, ['dad', 'gus']); granny_at(t, 'flat')
        stand(dad, t, 'flat', head=(-0.05, 0.1)); close_up(dad, t, t0, t1, side=0.7, dist=(5.4, 4.6), lens=34)
    elif n == 79:  # and never lost. His trick?
        hide_all_but(['dad', 'gus', 'granny']); line_up(t, ['dad', 'gus']); granny_at(t, 'squint')
        stand(dad, t, 'smug' if t < w(84) else 'wink', head=(0, -0.3))
        dp = dad.root.location; cam_at(push(t, t0, t1, dp + Vector((5.5, -4.5, 3.5)), dp + Vector((4.8, -4.0, 3.6))), dp + Vector((0, 0, 4.4)), lens=30, fstop=2.4)
    elif n == 84:  # He doesn't listen.
        hide_all_but(['dad']); line_up(t, ['dad'], {'dad': 'flat'})
        stand(dad, t, 'flat', head=(0, 0.35 * math.sin(t * 1.5)), breath=False); close_up(dad, t, t0, t1, side=-0.4, dist=(4.6, 4.1), lens=34)
    elif n == 86:  # To anything. The granny shouts down at him, nothing
        hide_all_but(['granny', 'dad']); line_up(t, ['dad'], {'dad': 'flat'})
        granny_at(t, 'angry', x=PX + 12, y=LANE['dad'] + 1, lean=0.55, head=(0.55, 0), arms=((0.05, 0.1), (1.6 + 0.15 * math.sin(t * 14), -0.1)))
        dp = dad.root.location.copy(); cam_at(push(t, t0, t1, dp + Vector((3.5, -12.0, 2.6)), dp + Vector((3.0, -11.0, 3.0))), dp + Vector((5.5, 0, 9.0)), lens=18, fstop=6)
    elif n in (89, 91, 95):  # Mom says he trained his whole life for this. (dad, unmoved, three angles)
        hide_all_but(['dad']); line_up(t, ['dad'], {'dad': 'flat'}); stand(dad, t, 'flat', breath=False, head=(0.08, 0))
        side, dist = {89: (0.9, (4.4, 3.9)), 91: (-1.1, (5.6, 4.9)), 95: (0.2, (3.7, 3.3))}[n]
        close_up(dad, t, t0, t1, side=side, dist=dist, lens=34)
    elif n in (100, 104):  # Last year the granny told him to sit.
        hide_all_but(['granny', 'dad']); line_up(t, ['dad'], {'dad': 'flat'})
        if n == 100: g_face(t, t0, t1, 'angry', side=-4, arms=((0.05, 0.1), (0.9, -0.1)), lean=0.2, head=(0.4, 0))
        else:
            granny_at(t, 'angry', x=PX + 14, y=LANE['dad'] + 2, lean=0.45, head=(0.5, 0)); point_arm(g, 1, Vector((PX, LANE['dad'], 0.5)))
            dp = dad.root.location.copy(); cam_at(push(t, t0, t1, dp + Vector((-6, -10, 3.5)), dp + Vector((-5, -9, 4.0))), dp + Vector((6, 1, 8)), lens=20, fstop=5)
    elif n == 108:  # He was already sitting.
        hide_all_but(['dad']); place(dad, PX, LANE['dad'], EAST); sit(dad, t, 'flat', arms=((0.2, 0.15), (0.2, 0.15)))
        dp = Vector((PX, LANE['dad'], 0.3)); cam_at(push(t, t0, t1, dp + Vector((7.5, 2.5, 3.2)), dp + Vector((6.5, 2.0, 2.8))), dp + Vector((0.5, 0, 1.6)), lens=28, fstop=2.4)
    # ================= ACT 2: Bea =================
    elif n in (112, 116):  # This Sunday was my little sister's first game
        hide_all_but(['bea', 'me', 'granny']); line_up(t, ['me'], {'me': 'smile'})
        place(bea, PX, LANE['bea'], EAST - 0.3); act(bea, t, 'panic', 'laugh', wiggle=0.6); bounce(bea, t, 0.35, 9); granny_at(t, 'flat')
        bp = bea.root.location.copy()
        if n == 112: cam_at(push(t, t0, t1, bp + Vector((8, -5, 3.2)), bp + Vector((6.8, -4.2, 2.6))), bp + Vector((0, 0, 2.2)), lens=26, fstop=2.6)
        else: close_up(bea, t, t0, t1, side=-0.6, dist=(6.4, 5.4), lens=32)
    elif n == 120:  # Bea is five
        hide_all_but(['bea']); place(bea, PX, LANE['bea'], EAST + 0.5); act(bea, t, 'flex', 'starry'); bounce(bea, t, 0.12, 6)
        close_up(bea, t, t0, t1, side=0.3, dist=(5.8, 4.8), lens=34)
    elif n in (123, 126, 131, 136, 143):  # Bea copies everything / yawn / sneeze / fall over / on purpose
        hide_all_but(['me', 'bea']); place(me, PX, LANE['me'], EAST); place(bea, PX, LANE['bea'], EAST); touch('me', 'bea')
        lag = 0.35
        for c, tt in ((me, t), (bea, t - lag)):
            if n == 123:
                stand(c, tt, 'squint', head=(0, 0.5 * math.sin(max(0, tt - t0) * 4)))
            elif n == 126:
                y_ = pulse(tt, w(128) - 0.1, w(130) + 0.2, 0.3); stand(c, tt, 'scream' if y_ > 0.4 else 'flat', arms=((2.6 * y_, 0.5 * y_), (2.6 * y_, 0.5 * y_)), head=(-0.3 * y_, 0))
            elif n == 131:
                s_ = pulse(tt, w(133) - 0.05, w(133) + 0.15, 0.12); b_ = ramp(tt, w(133) + 0.12, 0.1) * (1 - ramp(tt, w(133) + 0.5, 0.3))
                stand(c, tt, 'scream' if s_ > 0.3 else ('shock' if b_ > 0.3 else 'nervous'), head=(-0.35 * s_ + 0.45 * b_, 0))
            else:
                stand(c, tt, 'shock' if c is me else ('wink' if n == 143 else 'laugh')); fall_over(c, tt, w(138), None)
        if n == 143:  # On purpose: on the ground, Bea winks at the camera
            hp = head(bea); cam_at(push(t, t0, t1, hp + Vector((1.4, -1.0, 3.8)), hp + Vector((1.1, -0.8, 3.2))), hp, lens=30, fstop=2.0)
        else:
            mid = (Vector((PX, LANE['me'], 0)) + Vector((PX, LANE['bea'], 0))) / 2
            dz = 2.4 if n != 136 else 1.8
            cam_at(push(t, t0, t1, mid + Vector((9.5, -1.0 + (n % 3) * 0.8, dz + 0.6)), mid + Vector((8.3, -0.8 + (n % 3) * 0.7, dz + 0.4))), mid + Vector((0, 0, dz)), lens=28, fstop=3)
    # ================= ACT 3: the game =================
    elif n == 145:  # "Simon says jump."
        hide_all_but(['granny']); g_low(t, t0, t1, 'happy', arms=((2.85, 0.6), (2.85, 0.6)), side=-7, d=(22, 19))
        hop(g, t, w(147) - 0.1, 0.6, 0.35)
    elif n == 148:  # Everybody jumped.
        hide_all_but(ALL + ['granny']); line_up(t, ALL, {'me': 'determined', 'bea': 'laugh', 'gus': 'evil', 'dad': 'flat', 'dale': 'happy', 'price': 'smug'})
        place(dale, 0, -400, 0); place(price, 0, -400, 0)
        for j, k in enumerate(['me', 'bea', 'gus', 'dad']): hop(C[k], t, w(149) - 0.15 + 0.04 * j, 0.55, 1.6)
        granny_at(t, 'smug')
        cam_at(push(t, t0, t1, (PX + 11, 14, 3.0), (PX + 10, 15, 3.2)), (PX, 23, 3.2), lens=24, fstop=4)
    elif n == 150:  # Bea jumped twice.
        hide_all_but(['bea', 'me']); line_up(t, ['me', 'bea'], {'me': 'flat', 'bea': 'laugh'})
        hop(me, t, w(150) - 0.4, 0.55, 1.6); hop(bea, t, w(150) - 0.2, 0.45, 1.6); hop(bea, t, w(152) - 0.15, 0.45, 1.8)
        bp = Vector((PX, LANE['bea'], 0.3)); cam_at(push(t, t0, t1, bp + Vector((7, 2.5, 2.0)), bp + Vector((6.2, 2.0, 2.0))), bp + Vector((0, 0, 2.6)), lens=28, fstop=2.6)
    elif n == 153:  # The granny squinted at her.
        hide_all_but(['granny']); g_face(t, t0, t1, 'squint', side=-3.5, lean=0.25 * ramp(t, t0, 0.6), head=(0.45, -0.15))
    elif n == 158:  # "Simon says touch your toes."
        hide_all_but(ALL + ['granny']); granny_at(t, 'smug', lean=0.35 * ramp(t, w(160), 0.5), head=(0.3, 0))
        for k in ['me', 'bea', 'gus', 'dad', 'dale', 'price']: place(C[k], PX, LANE[k], EAST); toes(C[k], t, 'flat', ramp(t, w(161), 0.4))
        cam_at(push(t, t0, t1, (PX + 11, 13.5, 4.5), (PX + 10, 14.5, 4.2)), (PX, 22, 2.0), lens=24, fstop=4)
    elif n == 163:  # Bea touched my toes.
        hide_all_but(['me', 'bea']); touch('me', 'bea'); place(me, PX, LANE['me'], EAST); toes(me, t, 'shock', 1.0)
        place(bea, PX + 0.9, LANE['me'] + 1.6, yaw_to(-0.4, -1.0)); toes(bea, t, 'laugh', 0.8 * ramp(t, w(164), 0.35))
        mp = Vector((PX + 0.5, LANE['me'] + 0.8, 0.3)); cam_at(push(t, t0, t1, mp + Vector((6.0, 3.5, 2.4)), mp + Vector((5.2, 3.0, 2.1))), mp + Vector((0, 0, 1.4)), lens=28, fstop=2.4)
    elif n == 167:  # The granny let it go.
        hide_all_but(['granny']); g_face(t, t0, t1, 'squint' if t < w(169) else 'flat', side=4, lean=0.25 * (1 - ramp(t, w(169), 0.5)), head=(0.35, 0.2 * ramp(t, w(169), 0.5)))
    elif n == 172:  # Then Gus noticed.
        hide_all_but(['gus', 'bea']); line_up(t, ['gus', 'bea'], {'gus': 'squint', 'bea': 'laugh'})
        stand(gus, t, 'squint', head=(0.1, 0.45 * ramp(t, w(173), 0.3))); close_up(gus, t, t0, t1, side=-0.8, dist=(5.0, 4.4), lens=34)
    elif n == 175:  # Gus is twelve.
        hide_all_but(['gus']); place(gus, PX, LANE['gus'], EAST - 0.8); act(gus, t, 'flex', 'evil')
        gp = gus.root.location.copy(); cam_at(push(t, t0, t1, gp + Vector((4.5, -6.5, 2.0)), gp + Vector((4.0, -5.6, 2.2))), gp + Vector((0, 0, 4.2)), lens=28, fstop=2.4)
    elif n == 178:  # He has never lost a Sunday.
        hide_all_but(['gus']); place(gus, PX, LANE['gus'], EAST); act(gus, t, 'akimbo', 'smug')
        gp = gus.root.location.copy(); cam_at(push(t, t0, t1, gp + Vector((7.0, 1.5, 0.8)), gp + Vector((6.0, 1.3, 0.9))), gp + Vector((0, 0, 4.6)), lens=22, fstop=3)
    elif n == 184:  # He has also never had a friend: everyone steps away from him
        hide_all_but(['gus', 'dale', 'price', 'dad']); place(gus, PX, LANE['gus'], EAST); act(gus, t, 'rest', 'sad' if t > w(189) else 'flat')
        u = ease_out(span(t, t0, t1))
        for k, dy in (('dale', -1), ('price', 1), ('dad', 1)):
            c = C[k]; place(c, PX, LANE['gus'] + dy * (3.0 + 4.0 * u), yaw_to(0, dy)); stand(c, t, 'flat')
        gp = gus.root.location.copy(); cam_at(push(t, t0, t1, gp + Vector((7.0, 0, 3.0)), gp + Vector((11.0, 0, 4.5))), gp + Vector((0, 0, 3.4)), lens=20, fstop=4)
    elif n == 191:  # And he knew Bea copies everything.
        hide_all_but(['gus', 'bea']); line_up(t, ['gus', 'bea'], {'bea': 'laugh'}); stand(gus, t, 'evil', head=(0.1, 0.45))
        close_up(gus, t, t0, t1, side=-0.9, dist=(4.6, 4.0), lens=34)
    elif n == 197:  # So he scratched his head. Slowly.
        hide_all_but(['gus', 'bea']); line_up(t, ['gus', 'bea']); stand(gus, t, 'evil', head=(0.05, 0.35))
        scratch(gus, t, ramp(t, w(199), 0.9), 'head', 1)
        gp = gus.root.location.copy(); cam_at(push(t, t0, t1, gp + Vector((6.5, 3.0, 3.6)), gp + Vector((5.8, 2.4, 3.8))), gp + Vector((0, 0, 4.4)), lens=30, fstop=2.2)
    elif n == 203:  # Bea's hand started to rise.
        hide_all_but(['bea']); line_up(t, ['bea'], {'bea': 'nervous'}); scratch(bea, t, 0.85 * ramp(t, w(205), 0.9), 'head', 1)
        close_up(bea, t, t0, t1, side=0.9, dist=(6.0, 5.2), lens=32)
    elif n == 208:  # I grabbed it and held it down.
        hide_all_but(['bea', 'me']); touch('me', 'bea'); line_up(t, ['me', 'bea'], {'me': 'determined', 'bea': 'nervous'})
        down = ramp(t, w(212), 0.4); scratch(bea, t, 0.85 * (1 - down), 'head', 1)
        bpy.context.view_layer.update(); hand_to(me, 0, tip(bea, 1), ramp(t, w(209), 0.15))
        mid = Vector((PX, (LANE['me'] + LANE['bea']) / 2, 0.3)); cam_at(push(t, t0, t1, mid + Vector((8.0, 1.5, 3.4)), mid + Vector((7.0, 1.2, 3.2))), mid + Vector((0, 0, 2.8)), lens=28, fstop=2.6)
    elif n == 215:  # Gus rubbed his tummy.
        hide_all_but(['gus']); line_up(t, ['gus'], {'gus': 'evil'}); scratch(gus, t, ramp(t, w(216), 0.3), 'tummy', 0)
        close_up(gus, t, t0, t1, side=-0.6, dist=(6.4, 5.6), lens=30)
    elif n == 219:  # Bea's other hand started to rise.
        hide_all_but(['bea', 'me']); touch('me', 'bea'); line_up(t, ['me', 'bea'], {'me': 'nervous', 'bea': 'nervous'})
        bpy.context.view_layer.update(); hand_to(me, 0, tip(bea, 1), 1.0); scratch(bea, t, 0.8 * ramp(t, w(221), 0.8), 'tummy', 0)
        close_up(bea, t, t0, t1, side=-0.9, dist=(5.6, 4.8), lens=30)
    elif n == 225:  # I grabbed that one too.
        hide_all_but(['bea', 'me']); touch('me', 'bea'); place(me, PX - 1.4, LANE['bea'] - 0.4, EAST + 0.25); stand(me, t, 'determined')
        place(bea, PX, LANE['bea'], EAST); stand(bea, t, 'nervous', arms=((0.15, 0.12), (0.15, 0.12)))
        bpy.context.view_layer.update(); k = ramp(t, w(226), 0.2); hand_to(me, 0, tip(bea, 1), k); hand_to(me, 1, tip(bea, 0), k)
        bp = bea.root.location.copy(); cam_at(push(t, t0, t1, bp + Vector((6.5, -3.0, 2.6)), bp + Vector((5.6, -2.6, 2.4))), bp + Vector((-0.6, 0, 2.6)), lens=28, fstop=2.4)
    elif n == 230:  # Gus smiled at me.
        hide_all_but(['gus']); line_up(t, ['gus']); stand(gus, t, 'evil', head=(0.05, -0.4)); close_up(gus, t, t0, t1, side=-1.0, dist=(4.4, 3.9), lens=36)
    elif n == 234:  # And he did the chicken dance.
        hide_all_but(['gus', 'dad', 'price']); line_up(t, ['dad', 'price'], {'dad': 'flat', 'price': 'shock'})
        place(gus, PX, LANE['gus'], EAST - 0.3); chicken(gus, t, 'laugh', ramp(t, w(236), 0.3))
        gp = gus.root.location.copy(); cam_at(push(t, t0, t1, gp + Vector((8.0, -2.5, 2.6)), gp + Vector((7.0, -2.0, 2.6))), gp + Vector((0, 0, 3.2)), lens=26, fstop=3)
    elif n == 240:  # Bea's elbows started flapping.
        hide_all_but(['bea', 'me']); touch('me', 'bea'); place(bea, PX, LANE['bea'], EAST); chicken(bea, t, 'laugh', ramp(t, w(242), 0.3), speed=15)
        place(me, PX - 1.4, LANE['bea'] - 0.4, EAST + 0.25); stand(me, t, 'scream'); bpy.context.view_layer.update()
        hand_to(me, 0, tip(bea, 1), 1.0); hand_to(me, 1, tip(bea, 0), 1.0)
        close_up(bea, t, t0, t1, side=0.6, dist=(6.6, 5.8), lens=30)
    elif n in (244, 248, 252):  # I hugged her as tight as I could. She couldn't move.
        hide_all_but(['bea', 'me', 'granny']); touch('me', 'bea'); granny_at(t, 'flat', yaw=WEST + 0.5)
        place(bea, PX, LANE['bea'], EAST); stand(bea, t, 'shock' if n == 252 else 'laugh', arms=((0.1, 0.05), (0.1, 0.05)))
        place(me, PX - 1.1, LANE['bea'], EAST); stand(me, t, 'determined' if n < 252 else 'nervous', arms=((1.4, -0.35), (1.4, -0.35)))
        sq = 1 + 0.04 * math.sin(t * 20) if n == 248 else 1.0; bea.torso_p.scale = (sq, 1, 1)
        if n == 244: bp = bea.root.location.copy(); cam_at(push(t, t0, t1, bp + Vector((7.5, 3.0, 2.5)), bp + Vector((6.5, 2.5, 2.4))), bp + Vector((-0.5, 0, 2.4)), lens=28, fstop=2.4)
        elif n == 248: close_up(me, t, t0, t1, side=-1.6, dist=(4.8, 4.2), lens=32)
        else: close_up(bea, t, t0, t1, side=0.2, dist=(4.6, 4.0), lens=34)
    elif n == 255:  # But I could.
        hide_all_but(['bea', 'me']); bea.torso_p.scale = (1, 1, 1); touch('me', 'bea')
        place(bea, PX, LANE['bea'], EAST); stand(bea, t, 'shock'); place(me, PX - 1.1, LANE['bea'], EAST)
        stand(me, t, 'shock', arms=((1.4, -0.35), (1.4, -0.35)), head=(0, -0.35 * ramp(t, w(256), 0.3)))
        close_up(me, t, t0, t1, side=-1.5, dist=(4.0, 3.5), up=1.4, lens=34)
    elif n == 258:  # The granny turned around.
        hide_all_but(['granny']); u = ramp(t, w(259), 0.5)
        granny_at(t, 'flat' if u < 0.5 else 'angry', yaw=WEST + 0.9 * (1 - u), head=(0.25, 0))
        hp = g_head(); cam_at(push(t, t0, t1, (GX - 24, GY - 6, 2.2), (GX - 21, GY - 5.5, 2.6)) + shake(t, 0.2 * pulse(t, w(260), w(261), 0.08)), hp, lens=26, fstop=4)
    elif n == 262:  # "You," she said.
        hide_all_but(['granny', 'me', 'bea']); place(me, PX - 1.1, LANE['bea'], EAST); stand(me, t, 'shock', arms=((1.4, -0.35), (1.4, -0.35)))
        place(bea, PX, LANE['bea'], EAST); stand(bea, t, 'shock')
        granny_at(t, 'angry', lean=0.3, head=(0.5, -0.1)); point_arm(g, 1, head(me))
        cam_at(push(t, t0, t1, (PX - 4.5, LANE['bea'] - 3.0, 1.6), (PX - 4.0, LANE['bea'] - 2.8, 1.8)), g_head() + Vector((0, 0, -5)), lens=20, fstop=5)
    elif n == 265:  # "Simon never said hug."
        hide_all_but(['me', 'bea']); place(me, PX - 1.1, LANE['bea'], EAST); stand(me, t, 'nervous', arms=((1.4 * (1 - ramp(t, t0, 0.4)), -0.2), (1.4 * (1 - ramp(t, t0, 0.4)), -0.2)), head=(-0.35, 0))
        place(bea, PX, LANE['bea'], EAST); stand(bea, t, 'nervous'); touch('me', 'bea')
        close_up(me, t, t0, t1, side=1.4, dist=(4.6, 4.0), lens=34)
    elif n == 269:  # Her huge hand came down: at the camera
        hide_all_but(['granny', 'me']); place(me, PX - 1.1, LANE['bea'], EAST); stand(me, t, 'scream', head=(-0.4, 0))
        granny_at(t, 'evil', x=G1[0], y=G1[1], lean=0.75, head=(0.5, 0)); k = ease_out(span(t, t0, t1))
        mp = me.root.location.copy(); point_arm(g, 0, mp + Vector((0, 0, 9 - 4.5 * k)))
        cam_at(mp + Vector((-3.5, -3.0, 1.0)), tip(g, 0) * 0.6 + mp * 0.4, lens=18, fstop=5)
    elif n == 275:  # and lifted me up. Higher.
        hide_all_but(['granny', 'me', 'bea']); place(bea, PX, LANE['bea'], EAST); stand(bea, t, 'shock', head=(-0.5, 0))
        lv = 0.55 * ease_out(span(t, t0, t1)); granny_at(t, 'flat', x=G2[0], y=G2[1], lean=0.6 * (1 - lv), head=(0.45, 0))
        T = lift_at(lv); hang(me, T, t, 'scream')
        mp = me.root.location.copy(); cam_at(push(t, t0, t1, mp + Vector((-10, 3.0, 0.5)), mp + Vector((-11, 3.5, 2.0))), mp + Vector((3.0, -1.0, 4.0)), lens=22, fstop=5)
    elif n in (279, 282):  # Over the street. Over the open handbag.
        hide_all_but(['granny', 'me']); lv = lerp(0.55, 1.0, ease_out(span(t, w(279), w(285))))
        granny_at(t, 'smug', x=G2[0], y=G2[1], lean=0.0, head=(0.4, 0)); T = lift_at(lv); hang(me, T, t, 'scream')
        mp = me.root.location.copy()
        if n == 279: cam_at(push(t, t0, t1, Vector((mp.x - 13, mp.y + 4, 1.5)), Vector((mp.x - 12, mp.y + 3.5, 2.0))), mp + Vector((0, 0, 2.5)), lens=22, fstop=5)
        else:
            u = span(t, t0, t1); cam_at(bagc(5) + Vector((-9.0, -15.0 + 1.5 * u, 0)), mp.lerp(bagc(6), 0.55), lens=22, fstop=5)
    elif n == 286:  # It smelled like peppermints and old cat.
        hide_all_but(['granny', 'me']); granny_at(t, 'smug', x=G2[0], y=G2[1], head=(0.4, 0)); T = lift_at(1.0); hang(me, T, t, 'squint')
        me.set_face('squint' if t < w(291) else 'cry'); stand(me, t, None, arms=((2.9, 0.4), (2.9, 0.4)), head=(0.2, 0)); me.root.location.z = T.z - 2.3 - 4.7 * me.root.scale.x
        close_up(me, t, t0, t1, side=0.6, dist=(4.6, 4.0), up=0.8, lens=32)
    elif n == 293:  # I could see Mr. Dale in there, waving.
        hide_all_but(['dale', 'price', 'mail']); in_bag(dale, -1.6, -0.6, t, 'happy', arms=((0.05, 0.1), (2.9 + 0.25 * math.sin(t * 13), 0.5)), yaw=NORTH, head=(-0.5, 0))
        in_bag(price, 2.0, -0.8, t, 'flat', sitting=True, yaw=WEST); in_bag(mail, 2.4, 1.6, t, 'flat', sitting=True, yaw=WEST + 0.8)
        DOG.location = bagc(0.55) + Vector((-0.2, -1.8, 0)); DOG.rotation_euler = (0, 0, 0.5)
        u = span(t, t0, t1); cam_at(bagc(17.0 - 1.5 * u) + Vector((-1.5, -4.5, 0)), head(dale) + Vector((0.3, 0, -0.8)), lens=26, fstop=3)
    # ================= ACT 4: Bea copies the granny =================
    elif n == 301:  # Then Bea did what she always does.
        hide_all_but(['bea']); place(bea, *bea_spot(), EAST - 0.25); stand(bea, t, 'determined', head=(-0.45, 0))
        close_up(bea, t, t0, t1, side=-0.4, dist=(5.0, 4.2), up=-0.6, lens=32)
    elif n in (308, 310):  # She copied. She copied the granny. (same pose: one arm up holding nobody, one arm back)
        hide_all_but(['bea', 'granny', 'me']); granny_at(t, 'squint', x=G2[0], y=G2[1], arms=((0.05, 0.1), (-0.25, 0.55)), head=(0.35, 0))
        T = lift_at(1.0); hang(me, T, t, 'nervous')
        k = ramp(t, w(309) if n == 308 else t0, 0.35); place(bea, *bea_spot(), EAST - 0.25)
        stand(bea, t, 'squint', arms=((lerp(0.05, -0.25, k), lerp(0.1, 0.55, k)), (lerp(0.05, 2.5, k), lerp(0.1, -0.1, k))), head=(-0.3, 0))
        if n == 308: close_up(bea, t, t0, t1, side=0.6, dist=(8.5, 7.5), lens=26)
        else:
            bp = bea.root.location.copy(); cam_at(push(t, t0, t1, bp + Vector((-3.2, 2.6, 0.6)), bp + Vector((-2.8, 2.3, 0.8))), g_head() + Vector((0, 0, -6)), lens=15, fstop=8)
    elif n == 314:  # Same squint.
        hide_all_but(['bea']); place(bea, *bea_spot(), EAST - 0.25)
        stand(bea, t, 'squint', arms=((-0.25, 0.55), (2.5, -0.1)), head=(-0.35, 0)); close_up(bea, t, t0, t1, side=0.2, dist=(3.8, 3.4), up=-0.4, lens=36)
    elif n == 316:  # Same voice.
        hide_all_but(['granny', 'me']); g_face(t, t0, t1, 'squint', x=G2[0], y=G2[1], side=5, arms=((0.05, 0.1), (-0.25, 0.55)), head=(0.35, 0))
        T = lift_at(1.0); hang(me, T, t, 'nervous')
    elif n == 318:  # "Simon says put him down."
        hide_all_but(['bea', 'granny', 'me']); granny_at(t, 'squint', x=G2[0], y=G2[1], head=(0.4, 0)); T = lift_at(1.0); hang(me, T, t, 'nervous')
        place(bea, *bea_spot(), EAST - 0.25); stand(bea, t, 'angry', arms=((-0.25, 0.55), (lerp(0.05, 2.6, ramp(t, w(319), 0.2)), 0.0)), head=(-0.5, 0))
        bp = bea.root.location.copy(); cam_at(push(t, t0, t1, bp + Vector((-3.0, -2.2, 0.8)), bp + Vector((-2.6, -1.9, 0.8))), g_head() + Vector((0, 0, -3)), lens=18, fstop=6)
    elif n == 323:  # The granny froze.
        hide_all_but(['granny', 'me']); granny_at(t, 'shock', x=G2[0], y=G2[1], head=(0.4, 0))
        T = lift_at(1.0); hang(me, T, t, 'shock')
        hp = g_head(); cam_at(push(t, t0, t1, hp + Vector((-11, -4, -1)), hp + Vector((-9.5, -3.5, -0.8))) + shake(t, 0.15 * pulse(t, t0, t0 + 0.35, 0.05)), hp, lens=34, fstop=2.2)
    elif n in (326, 332):  # For thirty years, nobody had ever said Simon says to her.
        hide_all_but(['granny', 'me']); granny_at(t, 'shock' if n == 326 else 'nervous', x=G2[0], y=G2[1], head=(0.4, 0)); T = lift_at(1.0); hang(me, T, t, 'shock')
        if n == 326: g.neck.scale = (1 + 0.015 * math.sin(t * 30),) * 3
        hp = g_head(); side = -5 if n == 326 else 4
        cam_at(push(t, t0, t1, hp + Vector((-14, side, -2.5)), hp + Vector((-12, side * 0.85, -2.0))), hp, lens=32, fstop=2.2)
    elif n == 337:  # And she always plays by the rules.
        hide_all_but(['granny', 'me']); nod = 0.25 * pulse(t, w(339), w(342), 0.25); granny_at(t, 'flat', x=G2[0], y=G2[1], head=(0.4 + nod, 0))
        T = lift_at(1.0); hang(me, T, t, 'nervous')
        hp = g_head(); cam_at(push(t, t0, t1, hp + Vector((-20, 8, -8)), hp + Vector((-18, 7, -7))), hp + Vector((0, 0, -3)), lens=28, fstop=4)
    elif n == 344:  # She put me down.
        hide_all_but(['granny', 'me', 'bea']); u = ease_out(span(t, t0, t1 - 0.1))
        granny_at(t, 'flat', x=G2[0], y=G2[1], lean=0.6 * u, head=(0.45, 0)); place(bea, *bea_spot(), EAST - 0.25); stand(bea, t, 'determined', arms=((-0.25, 0.55), (0.05, 0.1)))
        T = lift_at(1.0); land = Vector((PX + 4.0, LANE['me'] - 1.0, 0.3))
        p = Vector((T.x, T.y, T.z - 2.3 - 4.7 * me.root.scale.x)).lerp(land, u); place(me, p.x, p.y, WEST); me.root.location.z = p.z
        act(me, t, 'panic', 'shock'); point_arm(g, 0, head(me) + Vector((0, 0, 3.0)))
        mp = me.root.location.copy(); cam_at(push(t, t0, t1, (PX - 6, LANE['me'] - 10, 3), (PX - 5, LANE['me'] - 9.5, 3.2)), mp + Vector((0, 0, 3)), lens=24, fstop=4)
    elif n == 348:  # "Simon says open your handbag," said Bea.
        hide_all_but(['bea', 'me']); place(bea, *bea_spot(), EAST - 0.25); place(me, PX + 4.0, LANE['me'] - 1.0, WEST + 0.6); stand(me, t, 'shock')
        stand(bea, t, 'angry' if t < w(353) else 'smug', arms=((-0.25, 0.55), (lerp(0.05, 1.5, ramp(t, w(349), 0.25)), 0.0)), head=(-0.3, 0))
        close_up(bea, t, t0, t1, side=-0.5, dist=(5.2, 4.4), lens=32)
    elif n == 355:  # The granny opened it.
        hide_all_but(['granny']); lid(ramp(t, w(357), 0.5)); granny_at(t, 'nervous', x=BAGP[0] + 8, y=BAGP[1] + 6, yaw=WEST + 0.5, lean=0.35, head=(0.45, 0))
        point_arm(g, 1, bagc(10.5 + 3.0 * ramp(t, w(357), 0.5)))
        cam_at(push(t, t0, t1, bagc(4) + Vector((-26, 12, 2)), bagc(4) + Vector((-23, 10.5, 2.5))), bagc(10), lens=24, fstop=5)
    elif n in (359, 363, 370, 374):  # Out climbed Mr. Dale / Mrs. Price and her dog / the mailman, still holding his letter
        hide_all_but(['dale', 'price', 'mail']); land = {'dale': (BAGP[0] - 7, BAGP[1] + 4), 'price': (BAGP[0] - 6, BAGP[1] + 8), 'mail': (BAGP[0] - 9, BAGP[1] + 6.5)}
        climb_out(dale, t, w(360), land['dale'], face='laugh'); climb_out(price, t, w(364), land['price'], face='happy'); climb_out(mail, t, w(371), land['mail'], face='happy')
        if t > w(364) - 0.05:
            j = span(t, w(364) + 0.1, w(364) + 0.7); s0 = bagc(3.0); e0 = Vector((land['price'][0] + 1.5, land['price'][1] - 1.0, 0.3)); p = s0.lerp(e0, j)
            DOG.location = (p.x, p.y, lerp(s0.z, 0.3, j) + 6 * math.sin(math.pi * j)); DOG.rotation_euler = (0, 0, WEST)
        if t > w(371) - 0.05:
            bpy.context.view_layer.update(); LETTER.matrix_world = Matrix.Translation(tip(mail, 1) + Vector((0, 0, 0.4))) @ Euler((0, 0, WEST)).to_matrix().to_4x4()
        foc = {359: 'dale', 363: 'price', 370: 'mail', 374: 'mail'}[n]; fp = Vector((land[foc][0], land[foc][1], 3.0))
        if n == 374: close_up(mail, t, t0, t1, side=-0.6, dist=(5.0, 4.4), lens=32)
        else: cam_at(push(t, t0, t1, fp + Vector((-9, 5, 1.5)), fp + Vector((-8, 4.4, 2.0))), fp.lerp(bagc(5), 0.45), lens=24, fstop=4)
    elif n == 378:  # "Simon says pick up Gus," said Bea.
        hide_all_but(['bea', 'gus']); place(bea, *bea_spot(), EAST - 0.25); stand(bea, t, 'evil' if t > w(382) else 'angry', arms=((-0.25, 0.55), (0.05, 0.1)), head=(-0.2, 0))
        hand_to(bea, 1, Vector((PX, LANE['gus'], 3.0)), ramp(t, w(380), 0.2))
        line_up(t, ['gus'], {'gus': 'shock'}); stand(gus, t, 'shock', head=(0, -0.6))
        bp = bea.root.location.copy(); cam_at(push(t, t0, t1, bp + Vector((5.0, -5.0, 2.4)), bp + Vector((4.2, -4.4, 2.4))), bp + Vector((-1.5, 1.8, 2.4)), lens=26, fstop=3)
    elif n in (385, 387):  # Gus ran. He didn't get far.
        hide_all_but(['gus']); x = lerp(PX, PX - 16, span(t, w(385), w(391))); place(gus, x, LANE['gus'], WEST)
        ph = t * 2 * math.pi / 0.4; a = math.sin(ph) * 0.85
        gus.pose(arms=((-a * 0.9 + 0.3, 0.12), (a * 0.9 + 0.3, 0.12)), legs=(a, -a), head=(0, 0), lean=0.15); gus.set_face('scream'); gus.root.location.z = 0.3 + abs(math.cos(ph)) * 0.18
        gp = gus.root.location.copy()
        if n == 385: cam_at(gp + Vector((-7.0, -3.5, 2.6)), gp + Vector((0, 0, 3.4)), lens=26, fstop=3)
        else: cam_at(gp + Vector((-4.0, 5.5, 1.0)), gp + Vector((0, 0, 4.0)), lens=22, fstop=4)
    elif n == 391:  # Handbag.
        hide_all_but(['gus']); x = PX - 16; lifted(gus, t, t0, x, LANE['gus'], WEST)
        cam_at((x - 8, LANE['gus'] + 3, 2.2), (x, LANE['gus'], 4.5), lens=24, fstop=3)
    # ================= ACT 5: now =================
    elif n in (392, 399):  # Now, every Sunday, a giant granny plays Simon Says with the whole street. (Bea on the bag, the granny in the line)
        lid(0.0); hide_all_but(['bea', 'granny', 'me', 'dad', 'dale', 'price'])
        place(bea, BAGP[0], BAGP[1] - 2.0, WEST); bea.root.location.z = 8.85; act(bea, t, 'akimbo', 'smug')
        for k in ('me', 'dad', 'dale', 'price'): place(C[k], PX, LANE[k], EAST); stand(C[k], t, {'me': 'happy', 'dad': 'flat', 'dale': 'smile', 'price': 'smug'}[k])
        granny_at(t, 'nervous', x=PX - 4, y=36, yaw=EAST)
        if n == 392:
            bp = bea.root.location.copy(); cam_at(push(t, t0, t1, bp + Vector((-5.5, -4.5, -3.5)), bp + Vector((-4.8, -4.0, -3.0))), bp + Vector((0, 0, 2.0)), lens=24, fstop=4)
        else:
            cam_at(push(t, t0, t1, (PX + 22, 18, 9), (PX + 20, 19, 8)), (PX - 2, 28, 8), lens=20, fstop=6)
    elif n == 405:  # But Bea is Simon.
        lid(0.0); hide_all_but(['bea']); place(bea, BAGP[0], BAGP[1] - 2.0, WEST); bea.root.location.z = 8.85; act(bea, t, 'akimbo', 'smug')
        close_up(bea, t, t0, t1, side=0.6, dist=(5.4, 4.6), up=-0.8, lens=30)
    elif n in (409, 415):  # The granny is terrible at it. She keeps scratching her nose.
        lid(0.0); hide_all_but(['granny', 'dad'])
        granny_at(t, 'nervous', x=PX - 4, y=36, yaw=EAST, head=(0.1, 0))
        if n == 415:
            k = ramp(t, w(416), 0.3); scratch(g, t, k, 'nose', 0); g.set_face('shock' if t > w(419) else 'happy')
        hp = g_head(); cam_at(push(t, t0, t1, hp + Vector((14, -3, -2)), hp + Vector((12, -2.5, -1.6))), hp, lens=32, fstop=2.4)
    elif n in (420, 424):  # Gus has been in the handbag for three Sundays.
        hide_all_but(['gus']); in_bag(gus, 0.0, 0.0, t, 'sad', sitting=True, arms=((0.6, 0.1), (0.6, 0.1)), yaw=NORTH + 0.3, head=(-0.55, 0))
        u = span(t, t0, t1)
        if n == 420: cam_at(bagc(15 - 2 * u) + Vector((-1.5, -3.5, 0)), head(gus), lens=26, fstop=3)
        else: hp = head(gus); cam_at(push(t, t0, t1, hp + Vector((0.8, -2.2, 4.6)), hp + Vector((0.6, -2.0, 4.0))), hp, lens=24, fstop=2.4)
    elif n == 429:  # And my dad?
        hide_all_but(['me']); place(me, PX, LANE['me'], EAST - 0.4); stand(me, t, 'squint', head=(0, -0.4))
        close_up(me, t, t0, t1, side=0.5, dist=(4.6, 4.0), lens=34)
    else:  # He still hasn't noticed. (dad, still sitting, the street going on around him)
        hide_all_but(['dad', 'bea']); place(dad, PX, LANE['dad'], EAST); sit(dad, t, 'flat', arms=((0.2, 0.15), (0.2, 0.15)))
        place(bea, BAGP[0], BAGP[1] - 2.0, WEST); bea.root.location.z = 8.85; act(bea, t, 'cheer', 'laugh', wiggle=0.5); lid(0.0)
        dp = Vector((PX, LANE['dad'], 0.3)); cam_at(push(t, t0, t1, dp + Vector((6.5, -3.0, 2.4)), dp + Vector((5.0, -2.2, 2.0))), dp + Vector((0.4, 0, 1.6)), lens=30, fstop=2.0)
