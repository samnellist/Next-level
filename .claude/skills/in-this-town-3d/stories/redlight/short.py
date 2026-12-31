# "In this town, a giant plays Red Light, Green Light every Sunday." (29.11.2026, built to the 105-Short teardown)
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
    'giant': dict(top='shirt', top_fab=fab_tile('plaid_green', None, 2.6), sleeve='long', pants='slacks', pants_fab=fab_flat((0.35, 0.25, 0.15), 0.05, 71),
                  shoes='brown', hair='horseshoe', hair_rgb=(0.85, 0.85, 0.82), face='flat', seed=71, skin='pale'),
    'dale': dict(top='sweater', top_fab=fab_knit((0.1, 0.45, 0.45), (0.9, 0.85, 0.7), (0.8, 0.3, 0.1)), rib=(0.08, 0.35, 0.35), sleeve='long', pants='slacks',
                 pants_fab=fab_flat((0.3, 0.3, 0.32), 0.05, 72), shoes='black', face='smile', seed=72, skin='tan'),
    'price': dict(top='sweater', top_fab=fab_flat((0.6, 0.1, 0.45), 0.05, 73), rib=(0.45, 0.06, 0.32), sleeve='long', pants='slacks',
                  pants_fab=fab_flat((0.08, 0.08, 0.1), 0.05, 74), shoes='black', hair='long', hair_rgb=(0.75, 0.25, 0.04), face='smug', seed=73, skin='brown'),
    'mail': dict(top='shirt', top_fab=fab_flat((0.45, 0.62, 0.85), 0.03, 75), sleeve='short', pants='slacks', pants_fab=fab_flat((0.1, 0.15, 0.35), 0.05, 76),
                 shoes='black', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), hat='cap', hat_rgb=(0.1, 0.18, 0.45), face='smile', seed=75, skin='brown'),
}
SCALE = {'me': 0.78, 'bea': 0.6, 'gus': 0.92, 'giant': 4.5}
MUSIC = 'tense'
IDX = [0, 8, 12, 16, 19, 26, 34, 39, 40, 44, 45, 51, 52, 59, 64, 67, 74, 80, 85, 91, 96, 101, 103, 108, 112, 114, 116, 118, 120, 122,
       126, 130, 133, 142, 145, 149, 151, 159, 161, 165, 171, 174, 180, 184, 186, 192, 196, 201, 205, 213, 216, 219, 227, 233, 238, 243,
       246, 252, 256, 260, 264, 268, 274, 279, 284, 289, 295, 299, 301, 306, 309, 313, 317, 320, 327, 330, 333, 338, 344, 349, 354, 360,
       366, 371, 375, 379, 383, 392, 398, 404, 412, 420, 425, 427, 432]
SHOTS = [0.0] + [w(i) for i in IDX[1:]]
SOUNDS = [
    (w(4), 'thud', -4), (w(25), 'pop', -6), (w(36), 'gasp', -8), (w(39), 'whoosh', -6), (w(42), 'ding', -8), (w(44), 'whoosh', -6),
    (w(51), 'whoosh', -6), (w(66), 'boing', -8), (w(82), 'thud', -8), (w(112), 'whistle', -6), (w(116), 'record_scratch', -8),
    (w(125), 'boing', -10), (w(131), 'thud', -8), (w(158), 'pop', -8), (w(176), 'pop', -6), (w(187), 'whoosh', -12), (w(204), 'ding', -8),
    (w(244), 'whoosh', -6), (w(247), 'thud', -2), (w(255), 'gasp', -6), (w(266), 'thud', -6), (w(275) - 1.3, 'riser', -10), (w(296), 'whoosh', -8),
    (w(303), 'sting', -8), (w(310), 'whoosh_hat', -6), (w(330), 'ding', -6), (w(347), 'boing', -6), (w(352), 'boing', -4), (w(376), 'pop', -4),
    (w(380), 'pop', -4), (w(393), 'ding', -8), (w(412), 'whoosh', -6), (w(421), 'kid_laugh', -10), (w(435), 'ding', -6),
]

# ---------- the wider world: grass and trees on the far side of the road (the camera looks along the street) ----------
box('ground2', (600, 400, 1), (0, 265.6, -0.5), grass, 0)
for _i, _x in enumerate(range(-80, 130, 14)): inst(oak, ko, lo_, _x + rng.uniform(-3, 3), 84 + rng.uniform(-6, 6), rng.uniform(0, 6.28), rng.uniform(0.8, 1.1))

# ---------- props ----------
MAIL = empty('mailbox', (0, -400, 0))
box('mpost', (0.3, 0.3, 3.0), (0, 0, 1.5), flat('mpostm', (0.4, 0.28, 0.15), 0.8), 0.04, MAIL)
box('mbox', (0.9, 1.7, 0.9), (0, 0, 3.3), flat('mboxm', (0.75, 0.08, 0.06), 0.35), 0.15, MAIL)
box('mflag', (0.08, 0.5, 0.5), (0.5, -0.4, 3.7), flat('mflagm', (0.95, 0.8, 0.1), 0.4), 0.02, MAIL)
NUT = ellipsoid('nut', (0.32, 0.25, 0.38), (0, -400, 0), flat('nutm', (0.42, 0.24, 0.1), 0.6))
PHONE = empty('phone', (0, -400, 0))
box('phb', (0.42, 0.08, 0.8), (0, 0, 0), flat('phm', (0.03, 0.03, 0.04), 0.2), 0.04, PHONE)
_scr = flat('phs', (0.3, 0.6, 1.0), 0.1); box('phs', (0.36, 0.02, 0.7), (0, 0.05, 0), _scr, 0.0, PHONE)
_scr.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (0.3, 0.6, 1.0, 1)
_scr.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 2.0
LETTER = box('letter', (0.9, 0.05, 0.6), (0, -400, 0), flat('letm', (0.96, 0.94, 0.88), 0.7), 0.01)
SHOE = empty('shoe', (0, -400, 0))
box('shoeu', (0.55, 1.0, 0.38), (0, 0, 0.19), flat('shoeum', (0.95, 0.95, 0.95), 0.5), 0.12, SHOE)
box('shoes', (0.58, 1.04, 0.1), (0, 0, 0.05), flat('shoesm', (0.9, 0.2, 0.3), 0.6), 0.03, SHOE)
FLY = empty('fly', (0, -400, 0))
ellipsoid('flyb', (0.05, 0.07, 0.045), (0, 0, 0), flat('flym', (0.02, 0.02, 0.03), 0.3), FLY)
_wing = flat('flyw', (0.85, 0.9, 1.0), 0.2)
WINGS = [ellipsoid(f'flyw{_s}', (0.07, 0.035, 0.01), (_s * 0.06, 0, 0.04), _wing, FLY) for _s in (-1, 1)]

# ---------- the game: lanes, green lights, who is where ----------
GX, GY = 40.0, 25.5                       # the giant's spot at the end of the street
LANE = {'me': 18.5, 'bea': 25.5, 'gus': 22.0, 'dad': 29.5, 'dale': 14.5, 'price': 33.0}
END_T = 103.85
GREEN = [(w(112), w(116)), (w(149), w(159)), (w(180), w(184)), (54.0, w(238))]  # the last one is not narrated (Gus's lines)
KEYX = {'me': [-10, -4, 2, 5, 12], 'bea': [-10, -2, 6, 9.5, 17.2], 'gus': [-10, -4.5, 1.5, 5, 15.6], 'dad': [-10, -5, 0, 2.5, 8]}
for _k in ('dale', 'price'): KEYX[_k] = [-10] * 5


def span(t, t0, t1): return min(1.0, max(0.0, (t - t0) / max(1e-3, t1 - t0)))


def field_x(name, t):
    xs = KEYX[name]
    for k, (a, b) in enumerate(GREEN):
        if t < a: return xs[k]
        if t <= b: return lerp(xs[k], xs[k + 1], span(t, a, b))
    return xs[-1]


def running(t):
    return any(a < t < b for a, b in GREEN)


def runner(c, t, name, face=None, fast=1.0):
    """A player on their lane: runs during green, frozen mid-stride on red (the hits' funniest picture)."""
    x = field_x(name, t); ly = LANE[name] + (2.4 * span(t, 54.0, w(238)) if name == 'gus' else 0.0); place(c, x, ly, EAST)
    tt = t
    for a, b in GREEN:
        if t > b: tt = b          # frozen: keep the stride of the moment the light turned red
        if a <= t <= b: tt = t; break
    ph = tt * 2 * math.pi / 0.42 * fast; a = math.sin(ph) * 0.85
    c.pose(arms=((-a * 0.9 + 0.3, 0.12), (a * 0.9 + 0.3, 0.12)), legs=(a, -a), head=(0, 0), lean=0.12)
    c.root.location.z = 0.3 + (abs(math.cos(ph)) * 0.18 * c.root.scale.x if running(t) else 0)
    if face: c.set_face(face)


def giant_yaw(t):
    """Back turned (EAST) during green, whipped round (WEST, towards the players) on red."""
    y = WEST
    for a, b in GREEN:
        if a - 0.05 < t < b + 0.3: y = lerp(WEST, EAST + math.radians(360), ramp(t, a - 0.05, 0.3)) if t < b else lerp(EAST + math.radians(360), WEST + math.radians(360), ramp(t, b, 0.22))
    return y


def giant_at(t, face=None, x=GX, y=GY, yaw=None, arms=((0.05, 0.1), (0.05, 0.1)), head=(0.1, 0), lean=0.0):
    g = C['giant']; place(g, x, y, giant_yaw(t) if yaw is None else yaw); stand(g, t, face, arms=arms, head=head, lean=lean)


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


def pocket(c, top=False):
    bpy.context.view_layer.update(); return c.torso_p.matrix_world @ Vector((-0.49, 0.6, 1.38 if top else 1.17))


def lifted(c, t, t0, x, y, yaw, face='scream', up=34.0):
    """Snatched from above: whoosh up and out of the shot (the giant's hand is off screen)."""
    u = ease_out(span(t, t0, t0 + 0.45)); place(c, x, y + 0 * u, yaw); c.root.location.z = 0.3 + up * u * u
    stand(c, t, face, arms=((2.9 * u, 0.4), (2.9 * u, 0.4)), head=(-0.3 * u, 0)); c.root.rotation_euler = (0.25 * u, 0.0, yaw)


def lie(c, x, y, yaw, t, face, arms=((0.0, 0.25), (0.0, 0.25))):
    place(c, x, y, yaw); c.root.rotation_euler = (math.pi / 2, 0, yaw); c.root.location.z = 0.5 * c.root.scale.x + 0.05
    stand(c, t, face, arms=arms)


def shake(t, k=0.1, f=55): return Vector((math.sin(t * f) * k, 0, math.cos(t * f * 1.3) * k))


def cam_at(pos, tgt, lens=32, fstop=1.6): aim(Vector(pos), Vector(tgt), lens=lens, fstop=fstop)


def head(c): return head_pos(c)


def start_line(t, who, faces=None):
    faces = faces or {}
    for k in who:
        place(C[k], -10, LANE[k], EAST); stand(C[k], t, faces.get(k, CAST[k]['face']), arms=((0.05, 0.12), (0.05, 0.12)))


def shot(t):
    i = max(k for k, s0 in enumerate(SHOTS[:-1]) if s0 <= t + 1e-6); t0, t1 = SHOTS[i], SHOTS[i + 1]; n = i + 1
    me, bea, gus, dad, g = C['me'], C['bea'], C['gus'], C['dad'], C['giant']
    dale, price, mail = C['dale'], C['price'], C['mail']
    for o in (MAIL, NUT, PHONE, LETTER, SHOE, FLY): o.location = (0, -400, 0)
    g.torso_p.scale = (1, 1, 1)
    gs = C['giant'].base
    # ================= ACT 1: the rule =================
    if n == 1:   # In this town, a giant plays Red Light, Green Light: whip from behind the players onto the giant
        hide_all_but(['giant', 'me', 'bea', 'gus', 'dad', 'dale', 'price'])
        start_line(t, ['me', 'bea', 'gus', 'dad', 'dale', 'price'], {'me': 'determined', 'bea': 'nervous', 'gus': 'evil', 'dad': 'flat', 'dale': 'nervous', 'price': 'squint'})
        giant_at(t, 'smug', yaw=WEST, arms=((0.05, 0.1), (lerp(0.05, 1.55, ramp(t, 0.9, 0.5)), 0.0)))
        u = ease_out(span(t, t0, t1)); hp = head(g)
        cam_at(Vector((-34, 26.5, 2.4)).lerp(Vector((4, 27.5, 13)), u), Vector((-8, 25.5, 4)).lerp(hp, min(1, u * 1.3)), lens=22, fstop=4)
    elif n == 2:  # Green Light every Sunday: my face
        hide_all_but(['me', 'bea', 'giant']); start_line(t, ['me', 'bea'], {'me': 'determined', 'bea': 'laugh'}); giant_at(t, 'smug', yaw=WEST)
        stand(me, t, 'determined', head=(-0.08, -0.25 + 0.2 * span(t, t0, t1)))
        close_up(me, t, t0, t1, side=-0.5, dist=(5.4, 4.6), lens=34)
    elif n == 3:  # With the whole street: side view of the line-up
        hide_all_but(['giant', 'me', 'bea', 'gus', 'dad', 'dale', 'price'])
        start_line(t, ['me', 'bea', 'gus', 'dad', 'dale', 'price'], {'me': 'determined', 'bea': 'laugh', 'gus': 'evil', 'dad': 'flat', 'dale': 'smile', 'price': 'smug'})
        giant_at(t, 'flat', yaw=WEST)
        cam_at(push(t, t0, t1, (5, 11, 3.4), (3.5, 12, 3.6)), (-10, 24, 3.4), lens=24, fstop=4)
    elif n == 4:  # Move on red: the giant points, from below
        hide_all_but(['giant']); giant_at(t, 'angry', yaw=WEST, arms=((0.05, 0.1), (1.45 + 0.1 * math.sin(t * 9), 0.0)), lean=0.08)
        hp = head(g); cam_at(push(t, t0, t1, (GX - 22, GY + 5, 2.5), (GX - 18, GY + 4, 3.0)), hp + Vector((0, 0, -2)), lens=26, fstop=3)
    elif n == 5:  # and he puts you in his pocket: he taps the pocket
        hide_all_but(['giant']); giant_at(t, 'evil', yaw=WEST)
        P = pocket(g); hp = head(g); cam_at(push(t, t0, t1, P + Vector((-26, 6, 3)), P + Vector((-22, 5, 3))), (P + hp) / 2, lens=34, fstop=3)
    elif n == 6:  # Nobody has ever come out of the pocket: low push up the giant
        hide_all_but(['giant']); giant_at(t, 'evil', yaw=WEST, head=(0.25, 0))
        hp = head(g); cam_at(push(t, t0, t1, (GX - 9, GY - 6, 1.0), (GX - 7, GY - 5, 1.0)), hp, lens=20, fstop=4)
    elif n == 7:  # Mr. Dale sneezed on red
        hide_all_but(['dale', 'price', 'giant']); start_line(t, ['dale', 'price']); giant_at(t, 'squint', yaw=WEST)
        sn = pulse(t, w(36) - 0.25, w(36) + 0.05, 0.12); bang = ramp(t, w(36) + 0.05, 0.08)
        stand(dale, t, 'scream' if sn > 0.3 and bang < 0.5 else ('shock' if bang > 0.5 else 'nervous'), head=(-0.35 * sn + 0.45 * bang * (1 - ramp(t, w(36) + 0.3, 0.3)), 0))
        close_up(dale, t, t0, t1, side=0.6, dist=(5.2, 4.6), lens=34)
    elif n == 8:  # Pocket.
        hide_all_but(['dale', 'price']); start_line(t, ['price'], {'price': 'shock'}); lifted(dale, t, t0, -10, LANE['dale'], EAST)
        cam_at((-1, LANE['dale'] + 6, 2.4), (-10, LANE['dale'], 4.5), lens=24, fstop=3)
    elif n == 9:  # Mrs. Price's phone rang
        hide_all_but(['price']); start_line(t, ['price'])
        r = ramp(t, w(42), 0.1); stand(price, t, 'nervous' if r > 0.5 else 'smug', arms=((0.05, 0.12), (lerp(0.05, 1.2, r), -0.1)), head=(0.25 * r, 0.3 * r))
        bpy.context.view_layer.update(); P = tip(price, 1) + Vector((0, 0, 0.2)) + shake(t, 0.06 * r, 70)
        PHONE.location = P; PHONE.rotation_euler = (0.3, 0, 1.3)
        close_up(price, t, t0, t1, side=-0.9, dist=(5.0, 4.4), lens=32)
    elif n == 10:  # Pocket.
        hide_all_but(['price']); lifted(price, t, t0, -10, LANE['price'], EAST)
        cam_at((-2, LANE['price'] + 6, 2.2), (-10, LANE['price'], 4.5), lens=24, fstop=3)
    elif n == 11:  # The mailman was just delivering mail
        hide_all_but(['mail', 'giant']); walk(mail, t, -26, 0.5, -18, 0.5, t0 - 0.3, t1 + 0.5, 'happy'); mail.arms[1].rotation_euler = (1.1, 0.1, 0)
        bpy.context.view_layer.update(); LETTER.matrix_world = Matrix.Translation(tip(mail, 1) + Vector((0, 0.3, 0.3))) @ Euler((0, 0, EAST)).to_matrix().to_4x4()
        mc = mail.root.location; cam_at(push(t, t0, t1, mc + Vector((5.5, 7.5, 3.0)), mc + Vector((4.5, 6.2, 2.8))), mc + Vector((0, 0, 4.3)), lens=30, fstop=2.2)
        giant_at(t, 'squint', yaw=WEST)
    elif n == 12:  # Pocket.
        hide_all_but(['mail']); lifted(mail, t, t0, -18, 0.5, EAST)
        toss(LETTER, t, t0 + 0.1, (-18, 0.5, 5.5), (0.5, 1.0, 2.0))
        cam_at((-12, 8, 2.2), (-18, 0.5, 4.5), lens=24, fstop=3)
    elif n == 13:  # My dad has played for thirty years
        hide_all_but(['dad', 'me', 'giant']); start_line(t, ['dad', 'me']); giant_at(t, 'flat', yaw=WEST)
        stand(dad, t, 'smug', head=(-0.05, 0.15)); close_up(dad, t, t0, t1, side=0.7, dist=(5.4, 4.6), lens=34)
    elif n == 14:  # and never lost. His trick?
        hide_all_but(['dad', 'me', 'giant']); start_line(t, ['dad', 'me']); giant_at(t, 'squint', yaw=WEST)
        stand(dad, t, 'wink' if t > w(62) else 'smug', arms=((0.05, 0.12), (lerp(0.05, 2.0, ramp(t, w(62), 0.3)), -0.45)))
        dp = dad.root.location; cam_at(push(t, t0, t1, dp + Vector((6.5, -3.5, 3.5)), dp + Vector((5.6, -3.0, 3.6))), dp + Vector((0, 0, 4.4)), lens=30, fstop=2.4)
    elif n in (15, 16):  # "Be a mailbox." He really does look like a mailbox.
        hide_all_but(['dad']); place(dad, -10, LANE['dad'], EAST); stand(dad, t, 'flat', arms=((0, 0.0), (0, 0.0)), breath=False)
        MAIL.location = (-10, LANE['dad'] - 2.8, 0.3); MAIL.rotation_euler = (0, 0, math.pi / 2)
        if n == 15:
            cam_at(push(t, t0, t1, (0.5, LANE['dad'] - 1.6, 3.6), (-0.5, LANE['dad'] - 1.6, 3.6)), (-10, LANE['dad'] - 1.5, 3.4), lens=30, fstop=3)
        else:
            stand(dad, t, 'flat', arms=((0, 0.0), (0, 0.0)), breath=False, head=(0, -0.25 * ramp(t, w(70), 0.4)))
            cam_at(push(t, t0, t1, (-1.0, LANE['dad'] - 5.5, 3.2), (-2.0, LANE['dad'] - 5.0, 3.2)), (-10, LANE['dad'] - 1.5, 3.3), lens=28, fstop=3)
    elif n == 17:  # Last year a squirrel tried to mail a nut in him
        hide_all_but(['dad']); place(dad, -10, LANE['dad'], EAST); stand(dad, t, 'flat', arms=((0, 0.0), (0, 0.0)), breath=False)
        MAIL.location = (-10, LANE['dad'] - 2.8, 0.3); MAIL.rotation_euler = (0, 0, math.pi / 2)
        toss(NUT, t, w(79), (-4, LANE['dad'] + 3, 2.0), (-6.0 / 0.5, -3.0 / 0.5, 7.5), floor=-5)
        if t > w(79) + 0.5: NUT.location = (0, -400, 0)
        close_up(dad, t, t0, t1, side=1.6, dist=(6.0, 5.2), lens=30)
    elif n == 18:  # ...in him. (bonk)
        hide_all_but(['dad']); place(dad, -10, LANE['dad'], EAST)
        hit = ramp(t, t0 + 0.1, 0.06); stand(dad, t, 'shock' if hit > 0.5 else 'flat', arms=((0, 0.0), (0, 0.0)), head=(-0.3 * hit * (1 - ramp(t, t0 + 0.4, 0.3)), 0), breath=False)
        hp = head(dad); NUT.location = hp + Vector((1.2 * (1 - hit), 0.62, -0.15)) if hit < 1 else hp + Vector((0.6, 1.2 + 2 * span(t, t0 + 0.2, t1), -1.0 - 2.5 * span(t, t0 + 0.2, t1)))
        close_up(dad, t, t0, t1, side=0.3, dist=(4.6, 4.2), lens=34)
    # ================= ACT 2: Bea =================
    elif n == 19:  # This Sunday was my little sister's first game
        hide_all_but(['bea', 'me', 'dad', 'giant']); start_line(t, ['me', 'dad'], {'me': 'smile', 'dad': 'flat'})
        place(bea, -10, LANE['bea'], EAST + 0.6); act(bea, t, 'panic', 'laugh', wiggle=0.6); bounce(bea, t, 0.35, 9); giant_at(t, 'flat', yaw=WEST)
        bp = bea.root.location; cam_at(push(t, t0, t1, bp + Vector((7, 1.5, 2.6)), bp + Vector((5.5, 1.2, 2.2))), bp + Vector((0, 0, 2.4)), lens=28, fstop=2.4)
    elif n == 20:  # Bea is five
        hide_all_but(['bea', 'giant']); place(bea, -10, LANE['bea'], EAST + 0.9); act(bea, t, 'flex', 'starry'); bounce(bea, t, 0.12, 6); giant_at(t, 'flat', yaw=WEST)
        close_up(bea, t, t0, t1, side=0.2, dist=(6.0, 5.0), lens=34)
    elif n == 21:  # Bea cannot stand still for three seconds
        hide_all_but(['bea', 'me']); start_line(t, ['me'], {'me': 'nervous'})
        place(bea, -10 + 0.6 * math.sin(t * 7), LANE['bea'], EAST + 0.9 + 0.5 * math.sin(t * 5)); act(bea, t, 'panic', 'laugh', wiggle=1.0); bounce(bea, t, 0.3, 11)
        bp = Vector((-10, LANE['bea'], 0.3)); cam_at(push(t, t0, t1, bp + Vector((6.5, 3.5, 2.4)), bp + Vector((5.5, 3.0, 2.2))), bp + Vector((0, 0, 2.2)), lens=26, fstop=2.6)
    elif n == 22:  # (three) seconds: me, facepalm
        hide_all_but(['me']); place(me, -10, LANE['me'], EAST + 1.0); act(me, t, 'facepalm', 'nervous', k=ramp(t, t0, 0.2))
        close_up(me, t, t0, t1, side=-1.4, dist=(5.4, 4.8), lens=32)
    elif n == 23:  # She moves in her sleep
        hide_all_but(['bea']); lie(bea, -6, -14, EAST, t, 'happy', arms=((0.3 * math.sin(t * 9), 0.6), (-0.3 * math.sin(t * 8), 0.6)))
        bea.legs[0].rotation_euler = (0.4 * math.sin(t * 10), 0, 0); bea.legs[1].rotation_euler = (-0.4 * math.sin(t * 10), 0, 0)
        bea.root.location.x += 0.25 * math.sin(t * 6)
        mid = bea.root.location * 0.25 + head(bea) * 0.75; cam_at(push(t, t0, t1, mid + Vector((0.5, 5.0, 3.5)), mid + Vector((0.4, 4.2, 3.0))), mid, lens=28, fstop=2.2)
    elif n == 24:  # She moves in photos: Dad holds up his phone, Bea won't stay in the picture
        hide_all_but(['bea', 'dad']); place(dad, -16, LANE['bea'] - 5, yaw_to(6, 4)); stand(dad, t, 'nervous', arms=((1.45, -0.15), (1.45, -0.15)))
        bpy.context.view_layer.update(); PHONE.location = (tip(dad, 0) + tip(dad, 1)) / 2 + Vector((0, 0, 0.4)); PHONE.rotation_euler = (0, 0, yaw_to(6, 4))
        place(bea, -10 + 2.2 * math.sin(t * 6), LANE['bea'] - 1, math.radians(-150)); act(bea, t, 'cheer', 'wink' if math.sin(t * 6) > 0 else 'laugh', wiggle=0.8); bounce(bea, t, 0.5, 10)
        cam_at(push(t, t0, t1, (-4.0, LANE['bea'] - 13, 4.0), (-4.8, LANE['bea'] - 12.2, 3.8)), (-13.5, LANE['bea'] - 3.0, 3.0), lens=24, fstop=4)
    # ================= ACT 3: the game =================
    elif n == 25:  # "Green light!": the giant turns his back
        hide_all_but(['giant']); giant_at(t, 'smug')
        hp = head(g); cam_at(push(t, t0, t1, (GX - 16, GY - 8, 6), (GX - 14, GY - 7, 7)), hp + Vector((0, 0, -3)), lens=24, fstop=4)
    elif n == 26:  # Everybody ran
        hide_all_but(['me', 'bea', 'gus', 'dad', 'giant']); giant_at(t, 'smug')
        for k, f in (('me', 'determined'), ('bea', 'laugh'), ('gus', 'evil'), ('dad', 'flat')): runner(C[k], t, k, f, 1.15 if k == 'bea' else 1.0)
        x = field_x('me', t); cam_at((x + 9, 13.5, 3.0), (x + 1, 24, 2.6), lens=24, fstop=4)
    elif n == 27:  # "Red light!": he whips round
        hide_all_but(['giant']); giant_at(t, 'angry')
        hp = head(g); cam_at(push(t, t0, t1, (GX - 13, GY + 2, 4), (GX - 11, GY + 2, 4.5)) + shake(t, 0.2 * pulse(t, t0 + 0.15, t0 + 0.5, 0.05)), hp, lens=24, fstop=4)
    elif n == 28:  # Everybody froze
        hide_all_but(['me', 'bea', 'gus', 'dad', 'giant']); giant_at(t, 'squint')
        for k, f in (('me', 'shock'), ('bea', 'nervous'), ('gus', 'flat'), ('dad', 'flat')): runner(C[k], t, k, f)
        cam_at(push(t, t0, t1, (6, 22, 3.2), (5, 22.4, 3.0)), (-4, 24.5, 2.8), lens=26, fstop=3)
    elif n == 29:  # Except Bea.
        hide_all_but(['bea', 'me']); runner(me, t, 'me', 'shock'); runner(bea, t, 'bea', 'nervous')
        bea.root.rotation_euler.y = 0.18 * math.sin(t * 13); bea.root.location.x += 0.15 * math.sin(t * 11)
        close_up(bea, t, t0, t1, side=0.6, dist=(5.2, 4.4), lens=34)
    elif n == 30:  # She wobbled like jelly
        hide_all_but(['bea', 'me', 'gus']); runner(me, t, 'me', 'squint'); runner(gus, t, 'gus', 'flat'); runner(bea, t, 'bea', 'nervous')
        bea.root.rotation_euler.y = 0.3 * math.sin(t * 16); bea.torso_p.rotation_euler.x = 0.25 * math.sin(t * 13); bea.neck.rotation_euler.y = 0.3 * math.sin(t * 15)
        bp = bea.root.location.copy(); cam_at(push(t, t0, t1, bp + Vector((5.5, -4.5, 2.2)), bp + Vector((4.6, -3.8, 2.2))), bp + Vector((0, 0, 2.0)), lens=28, fstop=2.2)
    elif n in (31, 32):  # The giant turned around. He leaned down.
        hide_all_but(['giant', 'bea']); runner(bea, t, 'bea', 'nervous'); bea.root.rotation_euler.y = 0.2 * math.sin(t * 15)
        ln = 0.55 * ramp(t, w(131), 0.6) if n == 32 else 0.0
        giant_at(t, 'squint', yaw=WEST + (0.15 if n == 31 else 0.0) * (1 - ramp(t, t0, 0.5)), lean=ln, head=(0.4, 0))
        if n == 31: hp = head(g); cam_at(push(t, t0, t1, (GX - 12, GY - 9, 3), (GX - 11, GY - 8, 3.5)), hp, lens=26, fstop=4)
        else:
            bp = bea.root.location.copy(); hp = head(g); cam_at(bp + Vector((-2.5, -2.0, 1.4)), hp + Vector((0, 0, -2)) * (1 - 0.3 * span(t, t0, t1)), lens=18, fstop=5)
    elif n == 33:  # He stared at her for a very long time
        hide_all_but(['giant', 'bea']); runner(bea, t, 'bea', 'nervous'); giant_at(t, 'squint', yaw=WEST, lean=0.55, head=(0.45, 0))
        hp = head(g); cam_at(push(t, t0, t1, hp + Vector((-12, 3, -1.5)), hp + Vector((-9.5, 2.4, -1.2))), hp, lens=30, fstop=2.0)
    elif n == 34:  # I stopped breathing
        hide_all_but(['me', 'giant']); runner(me, t, 'me', 'nervous'); giant_at(t, 'squint', yaw=WEST, lean=0.55)
        me.neck.scale = (1 + 0.06 * ramp(t, w(143), 0.3),) * 3
        close_up(me, t, t0, t1, side=-0.8, dist=(4.4, 3.9), lens=36)
    elif n == 35:  # Then he turned back
        hide_all_but(['giant', 'me', 'bea', 'gus', 'dad']); me.neck.scale = (1, 1, 1)
        for k in ('me', 'bea', 'gus', 'dad'): runner(C[k], t, k, 'flat')
        u = ramp(t, w(147), 0.5); giant_at(t, 'flat', yaw=lerp(WEST, EAST + 2 * math.pi, u), lean=0.55 * (1 - u))
        cam_at(push(t, t0, t1, (-14, 30, 3.5), (-13, 29.5, 3.6)), (GX - 10, GY, 12), lens=30, fstop=5)
    elif n == 36:  # "Green light!"
        hide_all_but(['giant', 'me', 'bea', 'gus', 'dad']); giant_at(t, 'smug')
        for k in ('me', 'bea', 'gus', 'dad'): runner(C[k], t, k, 'determined', 1.3 if k == 'bea' else 1.0)
        x = field_x('bea', t); cam_at((x + 8, 31, 2.6), (x, 23, 2.4), lens=24, fstop=4)
    elif n == 37:  # Bea ran so fast she lost a shoe
        hide_all_but(['bea', 'gus']); runner(bea, t, 'bea', 'laugh', 1.5); runner(gus, t, 'gus', 'shock')
        bp = bea.root.location.copy()
        if t > w(156): toss(SHOE, t, w(156), (field_x('bea', w(156)), LANE['bea'] + 0.3, 0.7), (6.0, 0.5, 6.0), floor=0.0)
        cam_at(bp + Vector((5.5, 6.0, 1.6)), bp + Vector((0, 0, 1.4)), lens=24, fstop=3)
    elif n == 38:  # "Red light!"
        hide_all_but(['giant']); giant_at(t, 'angry')
        hp = head(g); cam_at(push(t, t0, t1, (GX - 16, GY - 11, 3), (GX - 15, GY - 10, 3.5)) + shake(t, 0.2 * pulse(t, t0 + 0.1, t0 + 0.45, 0.05)), hp, lens=22, fstop=4)
    elif n == 39:  # The shoe kept rolling
        hide_all_but(['bea', 'giant']); runner(bea, t, 'bea', 'shock'); giant_at(t, 'squint')
        x0 = field_x('bea', w(156)) + 6.0 * 1.0; k = span(t, t0 - 0.6, t1 + 0.4)
        SHOE.location = (x0 + 7 * (1 - (1 - k) ** 2), LANE['bea'] + 0.8, 0.0); SHOE.rotation_euler = (0, 0, -math.pi / 2 + 4 * k)
        sp = Vector(SHOE.location); cam_at(sp + Vector((-3.5, 2.5, 0.6)), sp + Vector((0.6, 0, 0.3)), lens=30, fstop=1.6)
    elif n in (40, 41):  # The giant looked at the shoe. Then at Bea.
        hide_all_but(['giant', 'bea']); runner(bea, t, 'bea', 'nervous')
        SHOE.location = (field_x('bea', w(156)) + 13, LANE['bea'] + 0.8, 0.0); SHOE.rotation_euler = (0, 0, 1.2)
        if n == 40:
            giant_at(t, 'squint', yaw=WEST, head=(0.55, 0), lean=0.2); hp = head(g)
            cam_at(push(t, t0, t1, hp + Vector((-13, -7, -2)), hp + Vector((-11.5, -6.2, -1.8))), hp, lens=30, fstop=2.0)
        else:
            giant_at(t, 'evil', yaw=WEST, head=(0.4, -0.3 * ramp(t, t0, 0.2)), lean=0.2)
            close_up(bea, t, t0, t1, side=0.4, dist=(5.0, 4.4), lens=34)
    elif n == 42:  # The shoe went in the pocket
        hide_all_but(['giant']); giant_at(t, 'smug', yaw=WEST)
        P = pocket(g, True); u = ease_out(span(t, t0, t0 + 0.6)); d = ramp(t, t0 + 0.75, 0.25)
        point_arm(g, 1, P + Vector((0, 2.0, 1.5)))
        SHOE.location = P + Vector((0, 0.6, 1.2)) * (1 - d) + Vector((0, 0, -0.8 * d)); SHOE.rotation_euler = (0.5, 0.3, 1.2)
        if d >= 1: SHOE.location = (0, -400, 0)
        cam_at(push(t, t0, t1, P + Vector((-9, 3, 1)), P + Vector((-7.5, 2.5, 0.6))), P, lens=34, fstop=2.0)
    elif n == 43:  # "Green light!" We ran.
        hide_all_but(['giant', 'me', 'bea', 'gus', 'dad']); giant_at(t, 'flat')
        for k in ('me', 'bea', 'gus', 'dad'): runner(C[k], t, k, 'determined')
        x = field_x('me', t); cam_at((x - 7, 27, 2.4), (x + 6, 22, 3.0), lens=24, fstop=4)
    elif n == 44:  # "Red light!"
        hide_all_but(['giant', 'me', 'bea', 'gus', 'dad']); giant_at(t, 'angry')
        for k in ('me', 'bea', 'gus', 'dad'): runner(C[k], t, k, 'shock')
        cam_at(push(t, t0, t1, (GX - 30, GY + 10, 3), (GX - 31, GY + 10, 3)), (GX, GY, 14), lens=22, fstop=5)
    elif 45 <= n <= 48:  # A fly landed on Bea's nose / face went red / tears / did not sneeze
        hide_all_but(['bea']); runner(bea, t, 'bea', None)
        face = {45: 'shock', 46: 'angry', 47: 'cry', 48: 'determined'}[n]
        stand(bea, t, face, arms=((0.3, 0.12), (0.3, 0.12)), breath=False); runner(bea, t, 'bea', face)
        hp = head(bea); s_ = bea.root.scale.x
        nose = hp + Vector((0.5, 0, -0.12)) * s_
        if n == 45: k = ease_out(span(t, t0, t0 + 0.9)); FLY.location = nose + Vector((1.6 * (1 - k) * math.cos(t * 9), 1.4 * (1 - k) * math.sin(t * 9), 0.9 * (1 - k)))
        elif n < 48: FLY.location = nose
        else: k = span(t, t0 + 0.35, t1); FLY.location = nose + Vector((2.0 * k, 0.8 * k * math.sin(t * 9), 1.5 * k))
        FLY.rotation_euler = (0, 0, t * 3); 
        for wg in WINGS: wg.rotation_euler = (0, 0.6 * math.sin(t * 90), 0)
        if n == 46: bea.neck.scale = (1 + 0.05 * math.sin(t * 25),) * 3
        else: bea.neck.scale = (1, 1, 1)
        close_up(bea, t, t0, t1, side={45: 0.3, 46: -0.5, 47: 0.5, 48: 0.0}[n], dist=(3.9, 3.4), lens=38)
    elif n == 49:  # I have never been so proud of anyone
        hide_all_but(['me']); bea.neck.scale = (1, 1, 1); runner(me, t, 'me', 'starry'); close_up(me, t, t0, t1, side=0.6, dist=(4.8, 4.2), lens=34)
    elif n == 50:  # Then Gus noticed
        hide_all_but(['gus', 'bea']); runner(bea, t, 'bea', 'determined'); runner(gus, t, 'gus', 'squint')
        gus.neck.rotation_euler = (0, 0, 0.35)
        close_up(gus, t, t0, t1, side=-0.9, dist=(5.4, 4.6), lens=34)
    elif n == 51:  # Gus is twelve
        hide_all_but(['gus']); place(gus, field_x('gus', t), LANE['gus'], EAST + 1.0); act(gus, t, 'flex', 'evil')
        gp = gus.root.location.copy(); cam_at(push(t, t0, t1, gp + Vector((2.5, 7.5, 2.0)), gp + Vector((2.2, 6.5, 2.2))), gp + Vector((0, 0, 4.2)), lens=28, fstop=2.4)
    elif n == 52:  # He is the biggest kid on our street
        hide_all_but(['gus', 'me', 'bea']); x = field_x('gus', t)
        place(gus, x, LANE['gus'], EAST + 1.0); act(gus, t, 'akimbo', 'smug'); place(me, x + 1.5, LANE['gus'] - 2.8, EAST + 0.8); stand(me, t, 'nervous')
        place(bea, x + 2.6, LANE['gus'] + 2.6, EAST + 1.2); stand(bea, t, 'shock')
        gp = gus.root.location.copy(); cam_at(push(t, t0, t1, gp + Vector((7.5, 1.0, 0.8)), gp + Vector((6.5, 1.0, 0.9))), gp + Vector((0, 0, 4.6)), lens=22, fstop=3)
    elif n == 53:  # He has never lost a Sunday (green: he runs)
        hide_all_but(['gus', 'giant']); giant_at(t, 'flat'); runner(gus, t, 'gus', 'determined', 1.2)
        gp = gus.root.location.copy(); cam_at(gp + Vector((6.0, -3.0, 2.2)), gp + Vector((0, 0, 3.8)), lens=26, fstop=2.4)
    elif n == 54:  # And Bea was beating him
        hide_all_but(['gus', 'bea', 'giant']); giant_at(t, 'flat'); runner(bea, t, 'bea', 'laugh', 1.4); runner(gus, t, 'gus', 'angry', 1.2)
        bp = bea.root.location.copy(); cam_at(bp + Vector((5.5, 6.5, 2.0)), bp + Vector((-1.2, -1, 2.4)), lens=24, fstop=3)
    elif n == 55:  # On the next red light
        hide_all_but(['giant', 'gus', 'bea']); giant_at(t, 'angry'); runner(bea, t, 'bea', 'shock'); runner(gus, t, 'gus', 'evil')
        hp = head(g); cam_at(push(t, t0, t1, (GX - 18, GY - 6, 4), (GX - 16, GY - 6, 5)) + shake(t, 0.15 * pulse(t, t0, t0 + 0.4, 0.05)), hp + Vector((0, 0, -4)), lens=22, fstop=4)
    elif n == 56:  # Gus pushed her
        hide_all_but(['gus', 'bea']); touch('gus', 'bea'); runner(bea, t, 'bea', 'shock'); runner(gus, t, 'gus', 'evil')
        u = pulse(t, w(244) - 0.05, t1 + 0.2, 0.12); stand(gus, t, 'evil', arms=((1.5 * u + 0.1, 0.0), (1.5 * u + 0.1, 0.0)), lean=0.25 * u)
        bea.root.rotation_euler.y = 0.0; bea.root.location.x += 0.4 * ramp(t, w(244), 0.15)
        gp = gus.root.location.copy(); cam_at(push(t, t0, t1, gp + Vector((4.0, -8.0, 2.8)), gp + Vector((3.6, -7.2, 2.8))), gp + Vector((1.5, 1.6, 2.6)), lens=26, fstop=3)
    elif n == 57:  # Bea fell flat on the sidewalk
        hide_all_but(['bea', 'gus']); runner(gus, t, 'gus', 'smug')
        x = field_x('bea', t) + 1.2; u = ease_out(span(t, t0 - 0.05, t0 + 0.35))
        place(bea, x + 1.4 * u, LANE['bea'], EAST); stand(bea, t, 'cry' if u > 0.9 else 'scream', arms=((2.6 * u, 0.4), (2.6 * u, 0.4)))
        bea.root.rotation_euler = (-math.pi / 2 * u, 0, EAST); bea.root.location.z = 0.3 + 0.2 * u
        bp = Vector((x + 1.6, LANE['bea'], 0.3)); cam_at(push(t, t0, t1, bp + Vector((4.5, 3.0, 1.4)), bp + Vector((4.0, 2.6, 1.3))) + shake(t, 0.12 * pulse(t, t0 + 0.3, t0 + 0.5, 0.05)), bp + Vector((0, 0, 0.6)), lens=26, fstop=2.2)
    elif n == 58:  # The whole street gasped
        hide_all_but(['me', 'dad', 'gus', 'bea', 'giant']); giant_at(t, 'squint')
        for k in ('me', 'dad', 'gus'): runner(C[k], t, k, 'shock')
        BEA_DOWN(t)
        cam_at(push(t, t0, t1, (30, 16, 3.5), (29, 16.5, 3.5)), (12, 24, 3), lens=26, fstop=4)
    elif n == 59:  # Well, not out loud
        hide_all_but(['dad']); runner(dad, t, 'dad', 'shock'); close_up(dad, t, t0, t1, side=0.6, dist=(4.6, 4.0), lens=34)
    elif n == 60:  # That would be moving: my eyes slide to the giant
        hide_all_but(['me']); runner(me, t, 'me', 'squint'); close_up(me, t, t0, t1, side=-0.4, dist=(4.2, 3.8), lens=36)
    elif n == 61:  # The giant turned around: he steps forward
        hide_all_but(['giant', 'bea']); BEA_DOWN(t)
        gx = GX - 9 * ease_out(span(t, t0, t1 + 0.6)); giant_at(t, 'angry', x=gx, yaw=WEST)
        ph = span(t, t0, t1 + 0.6) * math.pi * 2; g.legs[0].rotation_euler = (0.35 * math.sin(ph), 0, 0); g.legs[1].rotation_euler = (-0.35 * math.sin(ph), 0, 0)
        cam_at(Vector((GX - 26, GY + 2, 0.8)) + shake(t, 0.25 * abs(math.sin(ph))), (gx, GY, 16), lens=20, fstop=5)
    elif n == 62:  # He saw Bea on the ground
        hide_all_but(['giant', 'bea']); BEA_DOWN(t); giant_at(t, 'evil', x=GX - 9, yaw=WEST, lean=0.35, head=(0.5, 0))
        hp = head(g); cam_at(push(t, t0, t1, hp + Vector((-15, 6, -3)), hp + Vector((-13, 5.2, -2.6))), hp, lens=30, fstop=2.2)
    elif n == 63:  # He reached down for her: the hand comes down at the camera
        hide_all_but(['giant', 'bea']); BEA_DOWN(t); giant_at(t, 'evil', x=GX - 9, yaw=WEST, lean=0.7, head=(0.5, 0))
        bp = BEA_POS(); k = ease_out(span(t, t0, t1)); point_arm(g, 1, bp + Vector((0, 0, 9 - 4 * k)))
        cam_at(bp + Vector((-3.5, -3.5, 1.0)), tip(g, 1) * 0.6 + bp * 0.4, lens=18, fstop=5)
    # ================= ACT 4: me =================
    elif n in (64, 65):  # So I did the dumbest thing I have ever done
        hide_all_but(['me', 'giant']); runner(me, t, 'me', 'nervous' if n == 64 else 'determined'); giant_at(t, 'evil', x=GX - 9, yaw=WEST, lean=0.7)
        close_up(me, t, t0, t1, side=-0.6 if n == 64 else 0.5, dist=(4.6, 3.6) if n == 65 else (5.0, 4.4), lens=34)
    elif 66 <= n <= 69:  # I jumped in front of her / waved my arms / danced / "Take me instead!"
        hide_all_but(['me', 'bea', 'giant']); BEA_DOWN(t); bp = BEA_POS()
        giant_at(t, 'evil' if n < 69 else 'shock', x=GX - 9, yaw=WEST, lean=0.7, head=(0.5, 0)); point_arm(g, 1, bp + Vector((0, 0, 5.2 + 0.3 * math.sin(t * 2))))
        dst = bp + Vector((2.2, 0, 0)); src = Vector((field_x('me', t), LANE['me'], 0.3))
        u = ease_out(span(t, w(290) - 0.1, w(290) + 0.45)) if n == 66 else 1.0
        p = src.lerp(dst, u); place(me, p.x, p.y, EAST - 0.4); me.root.location.z = 0.3 + 2.2 * math.sin(math.pi * u) * (u < 1)
        if n == 66: stand(me, t, 'determined', arms=((2.0 * u, 0.5), (2.0 * u, 0.5)))
        elif n == 67: act(me, t, 'panic', 'scream', wiggle=1.0)
        elif n == 68: act(me, t, 'cheer', 'laugh', wiggle=1.2); bounce(me, t, 0.6, 12); me.root.rotation_euler.z = EAST - 0.4 + 0.5 * math.sin(t * 9)
        else: act(me, t, 'cheer', 'scream')
        mp = me.root.location.copy()
        if n == 66: cam_at(push(t, t0, t1, mp + Vector((5, 7.5, 2.2)), mp + Vector((4.5, 6.8, 2.4))), mp + Vector((0, 0, 2.6)), lens=24, fstop=3)
        elif n in (67, 68): cam_at(push(t, t0, t1, (mp.x + 7.0, mp.y - 3.0, 2.4), (mp.x + 6.2, mp.y - 2.6, 2.4)), mp + Vector((0, 0, 2.8)), lens=26, fstop=2.6)
        else: cam_at(mp + Vector((-3.0, -2.6, 1.2)), head(g), lens=20, fstop=5)
    elif 70 <= n <= 74:  # The giant stopped. He picked me up. Higher. Past his belt. Past his pocket. All the way up to his face.
        hide_all_but(['me', 'giant', 'bea']); BEA_DOWN(t); bp = BEA_POS()
        lift = {70: 0.0, 71: 0.15, 72: 0.4, 73: 0.65, 74: 1.0}[n]; lift0 = {70: 0.0, 71: 0.0, 72: 0.15, 73: 0.4, 74: 0.65}[n]
        lv = lerp(lift0, lift, ease_out(span(t, t0, t1)))
        giant_at(t, 'shock' if n == 70 else ('flat' if n < 74 else 'smug'), x=GX - 9, yaw=WEST, lean=0.7 * (1 - lv), head=(0.5 * (1 - lv), 0))
        hp = head(g); low = bp + Vector((2.2, 0, 5.2)); high = hp + Vector((-6.5, 0, -0.5))
        point_arm(g, 1, low.lerp(high, lv)); T = tip(g, 1)
        place(me, T.x, T.y, WEST); me.root.location.z = T.z - 4.4 * me.root.scale.x; act(me, t, 'panic', 'scream' if n < 74 else 'shock')
        mp = me.root.location.copy()
        if n == 70: cam_at(push(t, t0, t1, mp + Vector((-6, 4, 3)), mp + Vector((-5.5, 3.5, 3.4))), (mp + T) / 2, lens=24, fstop=3)
        elif n in (71, 72, 73): cam_at(mp + Vector((-8.5, 5.5, 2.5)), mp + Vector((3.0, 0, 2.0)), lens=24, fstop=4)
        else: cam_at(push(t, t0, t1, mp + Vector((-4.5, 3.5, 4.0)), mp + Vector((-4.0, 3.0, 4.5))), hp, lens=26, fstop=4)
    elif 75 <= n <= 78:  # And he smiled. "Finally," he said. "Thirty years... move for someone else."
        hide_all_but(['me', 'giant']); giant_at(t, {75: 'smile', 76: 'happy', 77: 'smile', 78: 'wink'}[n], x=GX - 9, yaw=WEST, head=(0, 0))
        hp = head(g); point_arm(g, 1, hp + Vector((-6.5, 0, -0.5))); T = tip(g, 1)
        place(me, T.x, T.y, EAST); me.root.location.z = T.z - 4.4 * me.root.scale.x; act(me, t, 'cheer', 'shock' if n < 78 else 'starry')
        mp = me.root.location.copy()
        if n in (75, 76, 78): cam_at(push(t, t0, t1, hp + Vector((-14, -3, -1.5)), hp + Vector((-12.5, -2.5, -1.2))), hp, lens=34, fstop=2.4)
        else: close_up(me, t, t0, t1, side=0.4, dist=(3.0, 2.6), lens=24)
    # ================= ACT 5: the swap =================
    elif n in (79, 80):  # Then he started to shrink. And I started to grow.
        hide_all_but(['me', 'giant']); u = ease_out(span(t, w(346), w(360)))
        size(g, lerp(1.0, 1.0 / gs, u)); giant_at(t, 'happy', x=GX - 9, yaw=WEST)
        grow = ease_out(span(t, w(351), w(360))); size(me, lerp(1.0, 4.5 / me.base, grow))
        place(me, GX - 13, GY + 11, EAST + 0.6); act(me, t, 'flex', 'starry' if n == 80 else 'shock')
        cam_at(push(t, t0, t1, (GX - 48, GY + 14, 7), (GX - 46, GY + 13.5, 7.5)), (GX - 11, GY + 5, 5 + 7 * grow), lens=26, fstop=6)
    elif n == 81:  # When his feet touched the sidewalk
        hide_all_but(['giant', 'me']); size(g, 1.0 / gs); size(me, 4.5 / me.base)
        place(me, GX - 13, GY + 11, EAST + 0.6); stand(me, t, 'starry')
        k = ease_out(span(t, t0, t0 + 0.5)); giant_at(t, 'flat', x=GX - 9, yaw=WEST); g.root.location.z = 0.3 + 1.2 * (1 - k)
        cam_at(push(t, t0, t1, (GX - 13, GY + 3.5, 0.6), (GX - 12.5, GY + 3.2, 0.6)), (GX - 9, GY, 0.8), lens=26, fstop=2.0)
    elif n in (82, 83):  # he was just an old man. In a very big shirt.
        hide_all_but(['giant', 'me']); size(g, 1.0 / gs); size(me, 4.5 / me.base); place(me, GX - 13, GY + 11, EAST + 0.6); stand(me, t, 'starry')
        giant_at(t, 'smile' if n == 82 else 'nervous', x=GX - 9, yaw=WEST + 0.3)
        if n == 83: b = ease_out(span(t, t0, t0 + 0.3)); g.torso_p.scale = (1 + 0.7 * b, 1 + 0.9 * b, 1 + 0.15 * b)
        close_up(g, t, t0, t1, side=0.8, dist=(7.5, 6.5) if n == 83 else (6.0, 5.2), lens=30)
    elif n in (84, 85, 86, 87):  # He opened his pocket. Out jumped Mr. Dale. Out jumped Mrs. Price. Asleep the whole time.
        hide_all_but(['giant', 'dale', 'price']); size(g, 1.0 / gs); g.torso_p.scale = (1.7, 1.9, 1.15)
        giant_at(t, 'smile', x=GX - 9, yaw=WEST + 0.3, arms=((0.05, 0.12), (1.2, -0.35)))
        P = pocket(g, True)
        for k_, (c, t_jump) in enumerate(((dale, w(376)), (price, w(380)))):
            j = span(t, t_jump - 0.05, t_jump + 0.55)
            if t < t_jump - 0.05: place(c, 0, -400, 0); continue
            land = P + Vector((-2.5 - 2.5 * k_, 1.0 + 1.5 * k_, 0)); land.z = 0.3
            p = P.lerp(land, j); place(c, p.x, p.y, WEST + 0.2 * k_); c.root.location.z = lerp(P.z - 2.0, 0.3, j) + 3.0 * math.sin(math.pi * j)
            size(c, lerp(0.15, 1.0, ease_out(min(1, j * 1.5))))
            sleepy = n == 87
            if sleepy: act(c, t, 'cheer', 'flat' if math.sin(t * 2 + k_) > 0 else 'happy', k=pulse(t, t0, t1, 0.4))
            else: act(c, t, 'panic', 'laugh', k=1 - j * 0.5)
        if n == 84: cam_at(push(t, t0, t1, P + Vector((-4.5, -1.5, 0.6)), P + Vector((-3.6, -1.2, 0.5))), P, lens=34, fstop=2.0)
        elif n in (85, 86): cam_at(push(t, t0, t1, P + Vector((-10, 3, 0.8)), P + Vector((-9, 2.6, 0.8))), P + Vector((-2.5, 0.8, -1.4)), lens=26, fstop=3)
        else: cam_at(push(t, t0, t1, (GX - 34, GY + 12, 4.2), (GX - 32.5, GY + 11.4, 4.2)), (GX - 13, GY + 1.5, 3.4), lens=30, fstop=4)
    elif n == 88:  # "Your turn," the old man said.
        hide_all_but(['giant', 'me']); size(g, 1.0 / gs); g.torso_p.scale = (1.7, 1.9, 1.15); size(me, 4.5 / me.base)
        place(me, GX - 13, GY + 11, EAST + 0.6); stand(me, t, 'shock', head=(0.5, 0))
        giant_at(t, 'wink', x=GX - 9, yaw=WEST + 0.9); point_arm(g, 1, head(me))
        close_up(g, t, t0, t1, side=1.8, dist=(7.0, 6.0), lens=28)
    # ================= ACT 6: now =================
    elif n in (89, 90):  # So now, every Sunday, I play Red Light, Green Light with the whole street.
        hide_all_but(['me', 'bea', 'gus', 'dad', 'dale', 'price']); size(me, 4.5 / me.base)
        place(me, GX, GY, WEST); stand(me, t, 'smug', head=(0.15, 0))
        start_line(t, ['bea', 'gus', 'dad', 'dale', 'price'], {'bea': 'laugh', 'gus': 'nervous', 'dad': 'flat', 'dale': 'smile', 'price': 'smug'})
        if n == 89:
            hp = head(me); cam_at(push(t, t0, t1, (GX - 22, GY - 9, 3.0), (GX - 20, GY - 8.5, 3.4)), hp, lens=24, fstop=5)
        else:
            u = ease_out(span(t, t0, t1)); hp = head(me)
            cam_at(Vector((GX - 16, GY + 12, 22)).lerp(Vector((-2, GY + 3, 5)), u), hp.lerp(Vector((-10, GY, 3)), u), lens=24, fstop=5)
    elif n == 91:  # Gus is always the first one I catch
        hide_all_but(['gus', 'bea', 'dad']); start_line(t, ['bea', 'dad'], {'bea': 'shock', 'dad': 'flat'})
        lifted(gus, t, t0 + 0.35, -10, LANE['gus'], EAST, face='scream')
        if t < t0 + 0.35: stand(gus, t, 'nervous')
        cam_at(push(t, t0, t1, (-2, LANE['gus'] - 6, 2.2), (-2.5, LANE['gus'] - 5.5, 2.2)), (-10, LANE['gus'], 3.6), lens=24, fstop=3)
    elif n == 92:  # He sneezes a lot now
        hide_all_but(['gus']); place(gus, -10, LANE['gus'], EAST); sn = pulse(t, t0 + 0.25, t0 + 0.55, 0.1)
        stand(gus, t, 'scream' if sn > 0.3 else 'nervous', head=(-0.4 * sn, 0)); close_up(gus, t, t0, t1, side=0.6, dist=(5.0, 4.4), lens=34)
    elif n == 93:  # And Bea? (my giant face, an eyebrow up)
        hide_all_but(['me']); size(me, 4.5 / me.base); place(me, GX, GY, WEST); stand(me, t, 'squint', head=(0.2, 0))
        close_up(me, t, t0, t1, side=0.6, dist=(6.0, 5.2), lens=34)
    elif n == 94:  # Bea still can't stand still
        hide_all_but(['bea', 'dad']); start_line(t, ['dad'], {'dad': 'flat'})
        place(bea, -10 + 0.5 * math.sin(t * 7), LANE['bea'], EAST + 0.6 * math.sin(t * 5)); act(bea, t, 'panic', 'laugh', wiggle=1.0); bounce(bea, t, 0.35, 11)
        close_up(bea, t, t0, t1, side=0.4, dist=(6.5, 5.5), lens=30)
    else:  # I just never see her move: my giant face turns away, eyes shut, smiling
        hide_all_but(['me']); size(me, 4.5 / me.base); place(me, GX, GY, WEST)
        u = ramp(t, w(434), 0.5); stand(me, t, 'wink' if u < 0.5 else 'happy', head=(0.1, -0.5 * u))
        hp = head(me); cam_at(push(t, t0, t1, hp + Vector((-12, 3, -2)), hp + Vector((-10.5, 2.5, -1.8))), hp, lens=32, fstop=2.4)


def BEA_POS():
    return Vector((field_x('bea', w(246)) + 2.6, LANE['bea'], 0.3))


def BEA_DOWN(t):
    b = C['bea']; p = BEA_POS(); place(b, p.x, p.y, EAST); stand(b, t, 'cry', arms=((2.6, 0.4), (2.6, 0.4)))
    b.root.rotation_euler = (-math.pi / 2, 0, EAST); b.root.location.z = 0.5
