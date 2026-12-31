# "In this town, a snowman plays tag every winter." (30.11.2026, built on statue: an enforcer, a change that crawls up, a little sister, Gus, a sacrifice, a twist)
CAST = {
    'me': dict(top='tee', top_fab=fab_flat((0.12, 0.45, 0.95), 0.015, 61), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
               shoes='white', hair='horseshoe', hair_rgb=(0.3, 0.14, 0.05), hat='cap', hat_rgb=(0.9, 0.08, 0.06), face='determined', seed=61, skin='light'),
    'bea': dict(top='tee', top_fab=fab_flat((0.98, 0.82, 0.12), 0.015, 65), sleeve='short', pants='track', stripe=(0.1, 0.4, 0.9),
                pants_fab=fab_flat((0.85, 0.85, 0.88), 0.03, 66), shoes='white', hat='beanie', hat_rgb=(0.95, 0.35, 0.6), face='laugh', seed=65, skin='light'),
    'gus': dict(top='tank', top_fab=fab_flat((0.06, 0.06, 0.07), 0.02, 63), trim=(0.9, 0.9, 0.9), under=(0.95, 0.95, 0.95), sleeve='none', pants='track',
                stripe=(0.95, 0.85, 0.1), pants_fab=fab_flat((0.1, 0.1, 0.12), 0.03, 64), shoes='black', hair='messy', hair_rgb=(0.06, 0.045, 0.035),
                face='evil', seed=63, skin='tan'),
    'dad': dict(top='sweater', top_fab=fab_flat((0.42, 0.26, 0.12), 0.06, 68), rib=(0.3, 0.18, 0.08), sleeve='long', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                shoes='brown', hair='horseshoe', hair_rgb=(0.3, 0.14, 0.05), glasses=True, glasses_rgb=(0.05, 0.05, 0.05), face='smug', seed=67, skin='light'),
    'snow': dict(top='sweater', top_fab=fab_flat((0.95, 0.95, 0.97), 0.05, 95), rib=(0.9, 0.9, 0.93), sleeve='long', pants='slacks',
                 pants_fab=fab_flat((0.95, 0.95, 0.97), 0.05, 96), shoes='white', face='grin', seed=95, skin='pale'),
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
SCALE = {'me': 0.78, 'bea': 0.6, 'gus': 0.92, 'kim': 0.85, 'snow': 3.0}
MUSIC = 'tense'
SW = [0, 4, 7, 9, 13, 17, 22, 28, 34, 39, 40, 47, 50, 51, 56, 58, 63, 69, 70, 77, 81, 83, 87, 95, 99, 108, 113, 118, 124, 127, 130,
      136, 142, 145, 151, 155, 159, 161, 166, 170, 175, 180, 185, 189, 192, 197, 205, 210, 214, 219, 225, 229, 232, 234, 240, 244, 250,
      256, 259, 262, 268, 273, 276, 282, 288, 289, 296, 300, 303, 307, 315, 318, 321, 325, 332, 336, 340, 345, 349, 355, 359, 363, 370,
      378, 386, 393, 399, 406, 409, 416, 423, 427, 430, 435, 436]
SHOTS = [0.0] + [w(i) for i in SW[1:]]
SOUNDS = [
    (w(4), 'boing', -8), (w(15), 'pop', -8), (w(19), 'ding', -10), (w(36), 'pop', -10), (w(39), 'pop', -4), (w(42), 'whoosh_hat', -6),
    (w(48), 'pop', -8), (w(50), 'pop', -4), (w(53), 'boing', -10), (w(56), 'pop', -4), (w(69), 'pop', -4), (w(85), 'boing', -8),
    (w(98), 'man_laugh', -14), (w(103), 'pop', -6), (w(109), 'record_scratch', -10), (w(131), 'kid_laugh', -12), (w(144), 'boing', -8),
    (w(150), 'ding', -10), (w(151), 'whistle', -6), (w(156), 'whoosh', -6), (w(159), 'record_scratch', -8), (w(162), 'kid_laugh', -12),
    (w(171), 'whoosh', -8), (w(182), 'whoosh', -6), (w(207), 'sting', -10), (w(212), 'whoosh', -8), (w(228), 'sting', -8),
    (w(233), 'pop', -10), (w(251), 'whoosh', -6), (w(256), 'whistle', -12), (w(260), 'sting', -6), (w(263), 'riser', -12),
    (w(283), 'pop', -2), (w(288), 'record_scratch', -8), (w(289) - 1.4, 'riser', -10), (w(297), 'ding', -8), (w(305), 'ding', -6),
    (w(323), 'cheer', -12), (w(338), 'thud', -8), (w(356), 'ding', -6), (w(360), 'riser', -12), (w(368), 'pop', -8), (w(372), 'pop', -8),
    (w(380), 'pop', -8), (w(389), 'whoosh', -10), (w(397), 'boing', -8), (w(401), 'pop', -6), (w(406), 'ding', -6), (w(410), 'pop', -4),
    (w(416), 'cheer', -12), (w(432), 'kid_laugh', -12), (w(440), 'ding', -8),
]

# ---------- the wider world (as redlight) ----------
box('ground2', (600, 400, 1), (0, 265.6, -0.5), grass, 0)
for _i, _x in enumerate(range(-80, 130, 14)): inst(oak, ko, lo_, _x + rng.uniform(-3, 3), 84 + rng.uniform(-6, 6), rng.uniform(0, 6.28), rng.uniform(0.8, 1.1))

# ---------- where things are ----------
SNH = (32.0, 22.0)                    # the snowman's spot, facing WEST
DRIFT = (6.0, 31.0)                   # Dale's snowdrift
PRICE_P = (17.0, 26.0)                # where Price throws from (she freezes there)
MAIL_A, MAIL_B = (4.0, 15.5), (16.0, 15.5)   # the mailman's walk (he freezes at MAIL_B)
DADP = (12.0, 21.0)                   # Dad in his five coats, facing SOUTH (+y, the camera side)
COATP = (17.5, 20.0)                  # last year's coat on a stand
MINIS = [(3.0, 9.5), (6.5, 9.5), (10.0, 9.5), (13.5, 9.5)]   # Bea's four snowmen ("Gerald")
MAILBOX_P = (19.0, 3.0)
GUSP = (8.5, 19.5)                    # Gus with Bea held up in front, facing EAST
CONF_SN = (19.0, 19.5)                # the snowman reaching for Bea
ME_FRZ = (12.4, 19.7)                 # where I jump in and freeze
SNOW_RGB = (1.22, 1.25, 1.32)

# ---------- props ----------
_snowm = flat('snowm', (0.93, 0.95, 0.99), 0.55); _coal = flat('coal', (0.02, 0.02, 0.025), 0.6); _carm = flat('carrot', (0.98, 0.42, 0.05), 0.5)
_stick = flat('stick', (0.28, 0.16, 0.07), 0.8); _red = flat('scarf', (0.85, 0.08, 0.08), 0.8); _hatm = flat('tophat', (0.04, 0.04, 0.05), 0.4)
_water = flat('water', (0.55, 0.75, 0.95), 0.05)


def carrot(name):
    e = empty(name, (0, -400, 0)); box(name + 'c', (0.36, 1.1, 0.36), (0, 0.55, 0), _carm, 0.12, e); return e


NOSE = carrot('snose'); MYNOSE = carrot('mynose'); GUSNOSE = carrot('gusnose')
HAT = empty('tophat', (0, -400, 0)); box('hatb', (1.9, 1.9, 0.12), (0, 0, 0), _hatm, 0.05, HAT); box('hatc', (1.25, 1.25, 1.3), (0, 0, 0.7), _hatm, 0.05, HAT)
box('hatr', (1.28, 1.28, 0.22), (0, 0, 0.25), _red, 0.03, HAT)
SCARF = empty('scarf', (0, -400, 0)); box('scfa', (2.3, 1.3, 0.45), (0, 0, 0), _red, 0.15, SCARF); box('scfb', (0.45, 0.3, 1.4), (0.55, 0.7, -0.6), _red, 0.1, SCARF)
BUTTONS = empty('buttons', (0, -400, 0))
for _j, _z in enumerate((0.45, 1.0, 1.55)): box(f'btn{_j}', (0.3, 0.15, 0.3), (0, 0.55, _z), _coal, 0.06, BUTTONS)
SNOWBALL = box('snowball', (0.7, 0.7, 0.7), (0, -400, 0), _snowm, 0.3)
LETTER = box('letter', (0.9, 0.05, 0.6), (0, -400, 0), flat('letm', (0.96, 0.94, 0.88), 0.7), 0.01)
DRIFTO = empty('drift', (0, -400, 0)); box('drb', (6.5, 5.0, 2.2), (0, 0, 1.1), _snowm, 1.0, DRIFTO); box('drt', (4.2, 3.4, 1.6), (0.3, 0.2, 2.4), _snowm, 0.75, DRIFTO)
PUDDLE = box('puddle', (1, 1, 0.06), (0, -400, 0), _water, 0.03)
DROPS = [box(f'drop{_j}', (0.22, 0.22, 0.32), (0, -400, 0), _water, 0.1) for _j in range(10)]
# a coat on a stand
COAT = empty('coat', (0, -400, 0)); _cm = flat('coatm', (0.42, 0.26, 0.12), 0.8)
box('coatpole', (0.25, 0.25, 6.0), (0, 0, 3.0), _stick, 0.04, COAT); box('coatbody', (2.2, 1.1, 2.6), (0, 0.15, 4.3), _cm, 0.2, COAT)
for _s in (-1, 1): box(f'coatarm{_s}', (0.8, 0.9, 2.4), (_s * 1.5, 0.15, 4.2), _cm, 0.15, COAT)
COAT_SNOW = empty('coatsnow', (0, -400, 0))
box('coatsb', (2.3, 1.2, 2.7), (0, 0.15, 4.3), _snowm, 0.35, COAT_SNOW)
for _s in (-1, 1): box(f'coatsa{_s}', (0.9, 1.0, 2.5), (_s * 1.5, 0.15, 4.2), _snowm, 0.3, COAT_SNOW)
box('coatsp', (0.25, 0.25, 6.0), (0, 0, 3.0), _stick, 0.04, COAT_SNOW); box('coatsn', (0.3, 0.9, 0.3), (0, 0.9, 5.2), _carm, 0.1, COAT_SNOW)


def mini(name):
    """A small snowman Bea hugs (three snowballs, coal eyes, carrot, stick arms)."""
    e = empty(name, (0, -400, 0))
    for nm, sz, z in (('a', 2.2, 1.1), ('b', 1.7, 2.9), ('c', 1.3, 4.3)): box(name + nm, (sz, sz, sz), (0, 0, z), _snowm, sz * 0.42, e)
    for _s in (-1, 1):
        box(name + f'e{_s}', (0.16, 0.1, 0.16), (_s * 0.28, 0.63, 4.45), _coal, 0.04, e)
        box(name + f'k{_s}', (1.6, 0.14, 0.14), (_s * 1.4, 0, 3.1), _stick, 0.03, e)
    box(name + 'n', (0.2, 0.7, 0.2), (0, 0.9, 4.25), _carm, 0.07, e)
    return e


MINI = [mini(f'mini{_j}') for _j in range(4)]
MAILBOX = empty('mailbox', (0, -400, 0)); _mb = flat('mbox', (0.12, 0.25, 0.65), 0.4)
box('mbpost', (0.35, 0.35, 3.2), (0, 0, 1.6), _stick, 0.04, MAILBOX); box('mbbox', (1.2, 2.0, 1.2), (0, 0, 3.6), _mb, 0.35, MAILBOX)
box('mbflag', (0.12, 0.5, 0.9), (0.66, -0.4, 3.9), _red, 0.03, MAILBOX)
# a dog
DOG = empty('dog', (0, -400, 0))
_dm = flat('dogm', (0.6, 0.36, 0.16), 0.8); _dk = flat('dogd', (0.32, 0.17, 0.07), 0.8)
_blk = flat('dogb', (0.02, 0.02, 0.02), 0.3); _wht = flat('dogw', (0.95, 0.95, 0.95), 0.3); _pnk = flat('dogt', (0.9, 0.35, 0.45), 0.5)
DOGPARTS = []
DOGPARTS.append(box('dbody', (1.0, 1.7, 0.9), (0, 0, 1.0), _dm, 0.12, DOG))
DOGHEAD = empty('doghead', (0, 0.95, 1.7), DOG)
DOGPARTS.append(box('dhead', (0.95, 0.85, 0.85), (0, 0, 0), _dm, 0.15, DOGHEAD))
DOGPARTS.append(box('dsnout', (0.55, 0.45, 0.38), (0, 0.55, -0.15), _dm, 0.1, DOGHEAD))
box('dnose', (0.22, 0.12, 0.16), (0, 0.8, -0.05), _blk, 0.04, DOGHEAD)
DOGTONGUE = box('dtongue', (0.18, 0.08, 0.25), (0, 0.72, -0.42), _pnk, 0.03, DOGHEAD)
for _s in (-1, 1):
    box(f'dew{_s}', (0.2, 0.05, 0.22), (_s * 0.22, 0.43, 0.15), _wht, 0.03, DOGHEAD)
    box(f'deb{_s}', (0.1, 0.05, 0.12), (_s * 0.22, 0.46, 0.14), _blk, 0.02, DOGHEAD)
    DOGPARTS.append(box(f'dear{_s}', (0.22, 0.4, 0.6), (_s * 0.55, -0.1, 0.05), _dk, 0.06, DOGHEAD))
    for _fy in (0.6, -0.6): DOGPARTS.append(box(f'dleg{_s}{_fy}', (0.3, 0.3, 0.7), (_s * 0.3, _fy, 0.35), _dm, 0.06, DOG))
DOGTAIL = box('dtail', (0.16, 0.16, 0.7), (0, -0.95, 1.55), _dk, 0.05, DOG); DOGPARTS.append(DOGTAIL)
_DOGMAT = {o.name: o.active_material for o in DOGPARTS}
SOLIDS = [COAT, MAILBOX, DOG] + MINI


# ---------- helpers ----------
def span(t, t0, t1): return min(1.0, max(0.0, (t - t0) / max(1e-3, t1 - t0)))
def cam_at(pos, tgt, lens=32, fstop=1.6): aim(Vector(pos), Vector(tgt), lens=lens, fstop=fstop)
def head(c): return head_pos(c)
def shake(t, k=0.1, f=55): return Vector((math.sin(t * f) * k, 0, math.cos(t * f * 1.3) * k))
def V(x, y, z=0.0): return Vector((x, y, z))
def fwd_of(c): yaw = c.root.rotation_euler.z; return Vector((-math.sin(yaw), math.cos(yaw), 0))


def tip(c, i):
    bpy.context.view_layer.update(); return c.arms[i].matrix_world @ Vector((0, 0, -2.0))


def point_arm(c, i, target):
    bpy.context.view_layer.update()
    S = c.arms[i].matrix_world.translation; inv = c.torso_p.matrix_world.to_3x3().normalized().inverted()
    d = (inv @ (Vector(target) - S)).normalized()
    f = math.atan2(d.y, math.sqrt(d.x ** 2 + d.z ** 2)); cf = math.cos(f)
    b = math.atan2(-d.x / max(cf, 1e-4), -d.z / max(cf, 1e-4))
    c.arms[i].rotation_euler = (f, b, 0)


def on_head(o, c, off=(0, 0, 0), rot=(0, 0, 0)):
    """Stick a prop to someone's head (it follows the head and the size)."""
    bpy.context.view_layer.update(); o.matrix_world = c.head.matrix_world @ Matrix.Translation(Vector(off)) @ Euler(rot).to_matrix().to_4x4()


def dress_snowman():
    s = C['snow']; on_head(HAT, s, (0, -0.05, 0.62), (-0.08, 0, 0)); on_head(NOSE, s, (0, 0.6, 0.1))
    bpy.context.view_layer.update()
    SCARF.matrix_world = s.torso_p.matrix_world @ Matrix.Translation(Vector((0, 0, 1.95)))
    BUTTONS.matrix_world = s.torso_p.matrix_world.copy()


def snowman(t, face='grin', x=SNH[0], y=SNH[1], yaw=WEST, arms=((0.05, 0.1), (0.05, 0.1)), head_=(0.15, 0), lean=0.0, s=1.0):
    """The snowman stands (s: size against his full size, 1 = 3x a grown-up)."""
    c = C['snow']; place(c, x, y, yaw); stand(c, t, face, arms=arms, head=head_, lean=lean)
    if s != 1.0: size(c, s)
    stone(c, 1.0, SNOW_RGB); dress_snowman()


def snowman_glide(t, x0, y0, x1, y1, t0, t1, face='grin', arms=((0.35, 0.2), (0.35, 0.2))):
    """He doesn't walk, he glides with a little bob."""
    k = sm(span(t, t0, t1)); x = lerp(x0, x1, k); y = lerp(y0, y1, k)
    snowman(t, face, x, y, yaw_to(x1 - x0, y1 - y0) if (x1 - x0) ** 2 + (y1 - y0) ** 2 > 0.01 else WEST, arms=arms, lean=0.12)
    C['snow'].root.location.z = 0.3 + 0.35 * abs(math.sin(t * 5)) * (1 if 0 < k < 1 else 0)
    dress_snowman()


def run_pose(c, t, ph_speed=0.42, frozen_at=None, face=None, lean=0.14, arms_open=0.0):
    tt = t if frozen_at is None else min(t, frozen_at)
    ph = tt * 2 * math.pi / ph_speed; a = math.sin(ph) * 0.85
    ar = ((-a * 0.9 + 0.3, 0.12), (a * 0.9 + 0.3, 0.12)) if arms_open <= 0 else ((1.5, 0.9), (1.5, 0.9))
    c.pose(arms=ar, legs=(a, -a), head=(0, 0), lean=lean)
    moving = frozen_at is None or t < frozen_at
    c.root.location.z = 0.3 + (abs(math.cos(ph)) * 0.18 * c.root.scale.x if moving else 0)
    if face: c.set_face(face)


def run(c, t, x0, y0, x1, y1, t0, t1, face=None, frozen_at=None, arms_open=0.0):
    tt = t if frozen_at is None else min(t, frozen_at)
    k = span(tt, t0, t1); place(c, lerp(x0, x1, k), lerp(y0, y1, k), yaw_to(x1 - x0, y1 - y0))
    run_pose(c, t, frozen_at=frozen_at, face=face, arms_open=arms_open)


def frozen(c, x, y, yaw, face, ph=0.33):
    """Caught mid-stride."""
    place(c, x, y, yaw); a = math.sin(ph * 2 * math.pi) * 0.85
    c.pose(arms=((-a * 0.9 + 0.3, 0.12), (a * 0.9 + 0.3, 0.12)), legs=(a, -a), head=(-0.08, 0), lean=0.16); c.set_face(face)


def crouch(c, x, y, yaw, t, face, k=1.0, arms=((0.25, 0.15), (0.25, 0.15)), head_=(0, 0)):
    place(c, x, y, yaw); stand(c, t, face, arms=arms, head=head_); c.root.location.z = 0.3 - 1.9 * c.root.scale.x * k


def snow_k(t, t_on, t_off=None, dur=0.35):
    k = ramp(t, t_on, dur) if t_on is not None else 1.0
    if t_off is not None: k *= 1 - ramp(t, t_off, 0.6)
    return k


def dog_snow(k):
    for o in DOGPARTS: o.active_material = _snowm if k > 0.5 else _DOGMAT[o.name]


def dad_coats(t, face='smug', x=DADP[0], y=DADP[1], yaw=SOUTH, arms=None, head_=(0, 0)):
    """Dad in five coats: the same dad, much wider."""
    d = C['dad']; place(d, x, y, yaw); stand(d, t, face, arms=arms or ((0.15, 0.35), (0.15, 0.35)), head=head_)
    d.root.scale = (1.55, 1.55, 1.05)


def drips(t, c, t0, k=1.0, n=10, spread=None):
    """Water drops falling off someone (they melt)."""
    if k <= 0: return
    bpy.context.view_layer.update(); hp = head(c); s = c.root.scale.x; sp = spread or 1.4 * s
    for j, d in enumerate(DROPS[:n]):
        ph = ((t - t0) * 1.6 + j * 0.37) % 1.0; ang = j * 2.39
        d.location = (hp.x + math.cos(ang) * sp * 0.8, hp.y + math.sin(ang) * sp * 0.8, lerp(hp.z + 0.4 * s, 0.35, ph))


def frozen_bg(t, who=('dale', 'price', 'mail'), wake=None):
    """The snow people stand where they were caught; wake = {name: time they melt}."""
    wake = wake or {}
    for k in who:
        c = C[k]; tw = wake.get(k)
        if k == 'dale': frozen(c, DRIFT[0] + 3.0, DRIFT[1] - 3.5, EAST + 0.3, 'shock')
        if k == 'price': frozen(c, *PRICE_P, EAST, 'shock', 0.7); c.arms[1].rotation_euler = (2.6, -0.3, 0)
        if k == 'mail': frozen(c, *MAIL_B, EAST, 'scream', 0.15)
        stone(c, 1.0 if tw is None else 1 - ramp(t, tw, 0.6), SNOW_RGB)


def gerald_row():
    for j, (x, y) in enumerate(MINIS): MINI[j].location = (x, y, 0.3); MINI[j].rotation_euler = (0, 0, SOUTH + 0.15 * (j - 1.5))


def shot(t):
    i = max(k for k, s0 in enumerate(SHOTS[:-1]) if s0 <= t + 1e-6); t0, t1 = SHOTS[i], SHOTS[i + 1]; n = SW[i]
    me, bea, gus, dad, sn = C['me'], C['bea'], C['gus'], C['dad'], C['snow']
    dale, price, mail, kim, otto = C['dale'], C['price'], C['mail'], C['kim'], C['otto']
    for o in [NOSE, MYNOSE, GUSNOSE, HAT, SCARF, BUTTONS, SNOWBALL, LETTER, DRIFTO, PUDDLE, COAT, COAT_SNOW, MAILBOX, DOG] + DROPS + MINI:
        o.location = (0, -400, 0)
    DOG.rotation_euler = (0, 0, 0); DOGHEAD.rotation_euler = (0, 0, 0); DOGTAIL.rotation_euler = (0, 0, 0); dog_snow(0)
    for c in C.values():
        if c is not sn: stone(c, 0.0, SNOW_RGB)
        c.torso_p.scale = (1, 1, 1)
    # ================= ACT 1: the rule =================
    if n == 0:  # In this town, a snowman: whip from behind the kids onto him
        hide_all_but(['snow', 'me', 'bea', 'gus', 'kim', 'otto']); snowman(t, 'grin', arms=((0.05, 0.1), (lerp(0.05, 2.7, ramp(t, 0.5, 0.5)), 0.4)))
        for j, (k, fc) in enumerate((('me', 'determined'), ('bea', 'laugh'), ('gus', 'evil'), ('kim', 'nervous'), ('otto', 'squint'))):
            place(C[k], 14.0 + (j % 2) * 1.5, 14.0 + j * 3.2, EAST); stand(C[k], t, fc)
        u = ease_out(span(t, t0, t1)); hp = head(sn)
        cam_at(V(4, 22, 2.4).lerp(V(19, 21, 13), u), V(15, 20, 3).lerp(hp, min(1, u * 1.3)), lens=22, fstop=4)
    elif n == 4:  # snowman plays tag: low on him, he spreads his arms
        hide_all_but(['snow']); lv = ramp(t, t0, 0.4); snowman(t, 'grin', arms=((lerp(0.05, 2.4, lv), 0.7), (lerp(0.05, 2.4, lv), 0.7)))
        hp = head(sn); cam_at(push(t, t0, t1, (SNH[0] - 19, SNH[1] - 5, 2.0), (SNH[0] - 16, SNH[1] - 4.5, 2.6)), hp + V(0, 0, -2.5), lens=24, fstop=4)
    elif n == 7:  # every winter: my face
        hide_all_but(['me', 'snow']); place(me, 14, 20, EAST); stand(me, t, 'determined', head=(-0.1, 0.25)); snowman(t)
        close_up(me, t, t0, t1, side=-0.5, dist=(5.4, 4.6), lens=34)
    elif n == 9:  # With the whole street: high and wide
        hide_all_but(['snow', 'me', 'bea', 'gus', 'kim', 'otto', 'dad']); snowman(t, 'happy'); dad_coats(t, 'flat')
        for j, k in enumerate(('me', 'bea', 'gus', 'kim', 'otto')): place(C[k], 16.0 + (j % 2) * 2.0, 14.0 + j * 3.2, EAST); stand(C[k], t, None)
        cam_at(push(t, t0, t1, (6, 46, 17), (7, 43, 15.5)), (23, 21, 4.0), lens=20, fstop=6)
    elif n == 13:  # If he tags you: his finger on Otto's shoulder
        hide_all_but(['snow', 'otto']); place(otto, SNH[0] - 7.0, SNH[1] + 0.5, EAST + 0.5); stand(otto, t, 'shock')
        snowman(t, 'evil', lean=0.3, head_=(0.5, 0)); point_arm(sn, 1, head(otto) + V(0, -0.9, -0.3) + V(0, 0, 1.5 * (1 - ramp(t, w(15), 0.3))))
        op = head(otto); fo = fwd_of(otto); cam_at(push(t, t0, t1, op + fo * 6.5 + V(0, 0, 1.0), op + fo * 5.6 + V(0, 0, 1.2)), op + V(1.2, 0, 1.0), lens=26, fstop=3)
    elif n == 17:  # you turn into a snowman: the white crawls up Otto
        hide_all_but(['otto']); place(otto, SNH[0] - 7.0, SNH[1] + 0.5, EAST + 0.5); stand(otto, t, 'shock' if t < w(20) else 'scream')
        stone(otto, span(t, t0 - 0.1, w(21) + 0.2), SNOW_RGB)
        op = otto.root.location.copy(); fo = fwd_of(otto); cam_at(push(t, t0, t1, op + fo * 7.0 + V(0, 0, 2.6), op + fo * 6.0 + V(0, 0, 3.0)), op + V(0, 0, 3.0), lens=26, fstop=2.8)
    elif n == 22:  # Nobody has ever tagged him back.
        hide_all_but(['snow']); snowman(t, 'smug', head_=(0.3, 0.25 * math.sin(t * 1.5)))
        hp = head(sn); cam_at(push(t, t0, t1, hp + V(-15, 3, -1.5), hp + V(-13, 2.6, -1.2)), hp, lens=34, fstop=2.2)
    elif n in (28, 34):  # Mr. Dale hid in a snowdrift. He was already halfway there.
        hide_all_but(['dale']); DRIFTO.location = (DRIFT[0], DRIFT[1], 0.3)
        crouch(dale, DRIFT[0] + 0.4, DRIFT[1] + 2.3, SOUTH, t, 'nervous', k=0.78, head_=(0, 0.3 * math.sin(t * 2.0)))
        if n == 34: stone(dale, 0.6 + 0.04 * math.sin(t * 3), SNOW_RGB)
        hp = head(dale)
        if n == 28: cam_at(push(t, t0, t1, hp + V(-4, 9, 1.5), hp + V(-3.4, 8, 1.4)), hp + V(0, 0, -0.8), lens=26, fstop=3)
        else: cam_at(push(t, t0, t1, hp + V(-1.2, 4.2, 0.2), hp + V(-1.0, 3.6, 0.2)), hp, lens=30, fstop=2.0)
    elif n == 39:  # Snowman. (one tap on the head)
        hide_all_but(['dale', 'snow']); DRIFTO.location = (DRIFT[0], DRIFT[1], 0.3)
        crouch(dale, DRIFT[0] + 0.4, DRIFT[1] + 2.3, SOUTH, t, 'shock', k=0.78); stone(dale, ramp(t, w(39) + 0.1, 0.25), SNOW_RGB)
        snowman(t, 'smug', x=DRIFT[0] + 9, y=DRIFT[1] - 1.5, lean=0.4, head_=(0.5, 0)); point_arm(sn, 0, head(dale) + V(0, 0, 0.9))
        hp = head(dale); cam_at(push(t, t0, t1, hp + V(-6, 9, 3), hp + V(-5.4, 8, 3.2)), hp + V(2, 0, 1.5), lens=22, fstop=4)
    elif n == 40:  # Mrs. Price threw a snowball at him.
        hide_all_but(['price']); place(price, *PRICE_P, EAST); thr = ramp(t, w(42) - 0.15, 0.2)
        stand(price, t, 'angry', arms=((0.05, 0.1), (lerp(2.9, 1.2, thr), lerp(-0.2, 0.0, thr))), lean=0.15 * thr)
        if thr < 0.5: on_head(SNOWBALL, price, (0.6, -0.6, 1.4))
        else: toss(SNOWBALL, t, w(42) - 0.05, head(price) + V(1.2, 0, 0.6), (14, -1.0, 9), g=10, floor=-50)
        pp = head(price); cam_at(push(t, t0, t1, pp + V(5.5, 5.0, 0.3), pp + V(4.8, 4.4, 0.4)), pp + V(1.0, 0, -0.3), lens=28, fstop=2.4)
    elif n == 47:  # He ate it.
        hide_all_but(['snow']); snowman(t, 'grin' if t < w(48) else 'happy', head_=(0.1 + 0.08 * math.sin(t * 18) * ramp(t, w(48), 0.1), 0))
        hp = head(sn); u = ease_out(span(t, t0 - 0.3, w(48)))
        if u < 1: SNOWBALL.location = hp.lerp(V(PRICE_P[0], PRICE_P[1], 6), 1 - u) + V(0, 0, -0.9)
        cam_at(push(t, t0, t1, hp + V(-12, 4, -1.0), hp + V(-10.5, 3.5, -0.8)), hp, lens=32, fstop=2.4)
    elif n == 50:  # Snowman. (Price, mid-throw)
        hide_all_but(['price']); frozen_bg(t, ('price',)); stone(price, ramp(t, w(50), 0.3), SNOW_RGB)
        pp = head(price); cam_at(push(t, t0, t1, pp + V(5.0, 5.5, 0.0), pp + V(4.4, 4.8, 0.2)), pp + V(0, 0, -0.8), lens=26, fstop=2.6)
    elif n in (51, 56, 58):  # Her dog licked his leg. Snow dog. He seems happier that way.
        hide_all_but(['snow']); snowman(t, 'shock' if n == 51 else 'happy'); f = fwd_of(sn)
        dp = V(SNH[0], SNH[1], 0) + f * 3.4 + V(0, 1.3, 0); DOG.location = (dp.x, dp.y, 0.3); DOG.rotation_euler = (0, 0, yaw_to(-f.x, -f.y))
        DOGHEAD.rotation_euler = (0.3 * math.sin(t * 14) if n == 51 else 0, 0, 0); DOGTAIL.rotation_euler = (0, 0.6 * math.sin(t * 12), 0)
        dog_snow(1 if n > 51 or t > w(55) + 0.2 else 0)
        if n == 51: cam_at(push(t, t0, t1, dp + V(-5, 4.5, 1.6), dp + V(-4.4, 4.0, 1.6)), dp + V(1.5, -0.5, 2.0), lens=24, fstop=3)
        elif n == 56: cam_at(push(t, t0, t1, dp + V(-1.5, 4.6, 1.0), dp + V(-1.3, 4.0, 1.0)), dp + V(0, 0, 1.4), lens=28, fstop=2.2)
        else: cam_at(push(t, t0, t1, dp + V(-3.2, -2.0, 0.6), dp + V(-2.8, -1.7, 0.6)), dp + V(0, 0.4, 1.5), lens=28, fstop=2.0)
    elif n in (63, 69):  # The mailman was just delivering mail. Snowman.
        hide_all_but(['mail'] + (['snow'] if n == 69 else [])); fz = w(69) + 0.05
        walk(mail, min(t, fz) if n == 69 else t, MAIL_A[0], MAIL_A[1], MAIL_B[0], MAIL_B[1], w(63) - 0.6, fz, 'happy' if t < fz else 'scream')
        mail.arms[1].rotation_euler = (1.1, 0.1, 0); stone(mail, ramp(t, fz, 0.25) if n == 69 else 0, SNOW_RGB)
        bpy.context.view_layer.update()
        if n == 63 or t < fz + 0.2: LETTER.matrix_world = Matrix.Translation(tip(mail, 1) + V(0, 0, 0.3)) @ Euler((0, 0, EAST)).to_matrix().to_4x4()
        else: toss(LETTER, t, fz + 0.2, tip(mail, 1) + V(0, 0, 0.3), (1.0, 0.5, 2.0))
        mp = mail.root.location.copy()
        if n == 63: cam_at(push(t, t0, t1, mp + V(6.0, 6.5, 3.0), mp + V(5.2, 5.6, 2.8)), mp + V(0, 0, 4.2), lens=28, fstop=2.4)
        else:
            snowman(t, 'smug', x=MAIL_B[0] + 9, y=MAIL_B[1] + 1.5, lean=0.35, head_=(0.45, 0)); point_arm(sn, 0, head(mail) + V(0, 0, 0.9))
            cam_at(push(t, t0, t1, mp + V(6, 9, 3.0), mp + V(5.3, 8, 3.0)), mp + V(2.5, 0, 4.5), lens=22, fstop=4)
    # ================= ACT 1b: Dad =================
    elif n in (70, 77, 81):  # My dad has played for twenty years and never been tagged. His trick?
        hide_all_but(['dad']); dad_coats(t, {70: 'flat', 77: 'smug', 81: 'wink'}[n], head_=(0, -0.25) if n == 77 else (0, 0))
        side, dist = {70: (0.8, (5.6, 4.8)), 77: (-1.2, (6.2, 5.4)), 81: (0.3, (4.4, 3.9))}[n]
        close_up(dad, t, t0, t1, side=side, dist=dist, lens=34)
    elif n == 83:  # He wears five coats. (the whole round dad, low)
        hide_all_but(['dad']); dad_coats(t, 'smug', arms=((0.2, 0.55), (0.2, 0.55))); dad.torso_p.scale = (1 + 0.04 * math.sin(t * 3), 1, 1)
        dp = V(*DADP); cam_at(push(t, t0, t1, dp + V(2.5, 10, 1.0), dp + V(2.2, 8.8, 1.2)), dp + V(0, 0, 3.4), lens=24, fstop=3)
    elif n == 87:  # The snowman can't tell which one is him. (he squints, dad between the coat stand and a snowman)
        hide_all_but(['dad', 'snow']); dad_coats(t, 'flat'); COAT.location = (COATP[0], COATP[1], 0.3)
        snowman(t, 'squint', x=DADP[0] + 13, y=DADP[1] + 6, lean=0.3, head_=(0.4, 0.3 * math.sin(t * 2.5)))
        dp = V(*DADP); cam_at(push(t, t0, t1, dp + V(-5, 20, 6.0), dp + V(-4.5, 18, 6.0)), dp + V(6, 2, 7.0), lens=20, fstop=6)
    elif n == 95:  # Neither can my mom. (dad shrugs)
        hide_all_but(['dad']); dad_coats(t, 'nervous', arms=((0.55, 0.95), (0.55, 0.95)) if t > w(97) else None)
        close_up(dad, t, t0, t1, side=-0.6, dist=(6.4, 5.6), lens=30)
    elif n == 99:  # Last year the snowman tagged one of the coats.
        hide_all_but(['snow']); k_ = ramp(t, w(103), 0.2)
        (COAT_SNOW if k_ > 0.5 else COAT).location = (COATP[0], COATP[1], 0.3)
        snowman(t, 'evil', x=COATP[0] + 9, y=COATP[1] + 1.5, lean=0.4, head_=(0.45, 0)); point_arm(sn, 0, V(COATP[0], COATP[1], 5.5 + 1.5 * (1 - ramp(t, w(102), 0.3))))
        cp = V(COATP[0], COATP[1], 4.0); cam_at(push(t, t0, t1, cp + V(-5, 10, 0.5), cp + V(-4.4, 9, 0.8)), cp + V(2.5, 0, 1.5), lens=24, fstop=3.5)
    elif n == 108:  # Dad wasn't even in it.
        hide_all_but(['dad']); COAT_SNOW.location = (COATP[0], COATP[1], 0.3); dad_coats(t, 'smug', x=DADP[0] + 0.5, y=DADP[1] + 1.0, yaw=SOUTH - 0.5)
        mp = V(DADP[0] + 2.8, DADP[1] + 0.5, 3.6); cam_at(push(t, t0, t1, mp + V(0.5, 11, 0.6), mp + V(0.4, 9.8, 0.7)), mp, lens=26, fstop=3)
    # ================= ACT 2: Bea =================
    elif n in (113, 118):  # This winter, my little sister Bea played for the first time.
        hide_all_but(['bea', 'me']); touch('me', 'bea'); place(me, 9.0, 18.0, EAST - 0.5); stand(me, t, 'smile')
        place(bea, 9.6, 19.9, EAST - 0.7); act(bea, t, 'cheer', 'laugh', wiggle=0.5); bounce(bea, t, 0.3, 8)
        bp = bea.root.location.copy()
        if n == 113: cam_at(push(t, t0, t1, bp + V(8, 4.5, 2.8), bp + V(7, 4.0, 2.6)), bp + V(-0.2, -0.8, 2.4), lens=26, fstop=2.6)
        else: close_up(bea, t, t0, t1, side=-0.6, dist=(6.4, 5.4), lens=32)
    elif n == 124:  # Bea is five.
        hide_all_but(['bea']); place(bea, 9.6, 19.9, EAST - 0.4); act(bea, t, 'flex', 'starry'); bounce(bea, t, 0.12, 6)
        close_up(bea, t, t0, t1, side=0.3, dist=(5.8, 4.8), lens=34)
    elif n in (127, 130):  # Bea loves snowmen. She hugs every snowman she sees. (Gerald)
        hide_all_but(['bea']); touch('bea', 'bea'); m = MINI[0]; mx, my = MINIS[0][0] + 1.0, MINIS[0][1] + 4.0
        m.location = (mx, my, 0.3); m.rotation_euler = (0, 0, SOUTH)
        if n == 127:
            place(bea, mx + 4.5, my + 3.0, yaw_to(-1, -0.6)); stand(bea, t, 'starry', head=(0, 0.2 * math.sin(t * 3)))
            bp = bea.root.location.copy(); cam_at(push(t, t0, t1, bp + V(-5.4, -7.6, 2.2), bp + V(-5.0, -6.9, 2.0)), bp.lerp(V(mx, my, 2), 0.35) + V(0, 0, 1.4), lens=22, fstop=3.5)
        else:
            k_ = ease_out(span(t, t0, w(131) + 0.2)); bx, by = lerp(mx + 4.5, mx + 0.1, k_), lerp(my + 3.0, my + 2.2, k_)
            if k_ < 1: run(bea, t, mx + 4.5, my + 3.0, mx + 0.1, my + 2.2, t0, w(131) + 0.2, 'laugh', arms_open=1)
            else: place(bea, bx, by, NORTH); stand(bea, t, 'laugh', arms=((1.3, -0.45), (1.3, -0.45)), head=(0.1, 0)); bounce(bea, t, 0.05, 5)
            # over the snowman's right shoulder, above its stick arm: Bea's face, not the snowman's back
            bp = V(mx + 0.1, my + 2.2, 2.9)
            cam_at(push(t, t0, t1, bp + V(6.2, -4.6, 1.7), bp + V(5.4, -4.0, 1.5)), bp + V(-0.3, -0.7, 0.0), lens=28, fstop=2.8)
    elif n == 136:  # This week she hugged four snowmen. (dolly along the row to Bea)
        hide_all_but(['bea']); gerald_row(); x3, y3 = MINIS[3]
        place(bea, x3 + 3.3, y3 + 0.4, SOUTH + 0.35); u = ramp(t, t0, 0.3)
        stand(bea, t, 'laugh', arms=((0.1, lerp(0.1, 1.2, u)), (0.05, 0.1)), head=(0, 0.15 * math.sin(t * 5))); bounce(bea, t, 0.1, 6)
        cam_at(push(t, t0, t1, (MINIS[0][0] + 2, 19.0, 4.6), (x3 + 3.0, 18.0, 4.0)),
               push(t, t0, t1, (MINIS[0][0] + 2, 9.5, 2.4), (x3 + 2.4, 9.8, 2.7)), lens=24, fstop=5)
    elif n == 142:  # And a mailbox.
        hide_all_but(['bea']); MAILBOX.location = (MAILBOX_P[0], MAILBOX_P[1], 0.3); MAILBOX.rotation_euler = (0, 0, SOUTH)
        place(bea, MAILBOX_P[0], MAILBOX_P[1] + 1.7, NORTH); stand(bea, t, 'laugh', arms=((1.55, -0.6), (1.55, -0.6)))
        bp = V(MAILBOX_P[0], MAILBOX_P[1], 2.2); cam_at(push(t, t0, t1, bp + V(5.0, -2.5, 0.8), bp + V(4.3, -2.1, 0.8)), bp + V(0, 1.2, 0.4), lens=26, fstop=2.8)
    elif n == 145:  # She calls all of them Gerald.
        hide_all_but(['bea']); MAILBOX.location = (MAILBOX_P[0], MAILBOX_P[1], 0.3); MAILBOX.rotation_euler = (0, 0, SOUTH)
        place(bea, MAILBOX_P[0] + 0.6, MAILBOX_P[1] + 1.6, SOUTH - 0.3); stand(bea, t, 'happy', arms=((0.05, 0.1), (1.6 + 0.15 * math.sin(t * 6), 0.6)))
        close_up(bea, t, t0, t1, side=-0.6, dist=(5.4, 4.6), lens=32)
    # ================= ACT 3: the game =================
    elif n == 151:  # "Tag!" said the snowman.
        hide_all_but(['snow']); u = ramp(t, t0, 0.25); snowman(t, 'evil', arms=((lerp(0.05, 2.8, u), 0.6), (lerp(0.05, 2.8, u), 0.6)), lean=-0.05)
        hp = head(sn); cam_at(push(t, t0, t1, hp + V(-13, -4, -3.5), hp + V(-10.5, -3.5, -2.8)) + shake(t, 0.25 * pulse(t, t0, t0 + 0.3, 0.05)), hp, lens=26, fstop=3)
    elif n == 155:  # The whole street ran.
        hide_all_but(['snow', 'me', 'gus', 'kim', 'otto']); snowman(t, 'grin')
        for k, y0, x0 in (('me', 13.0, 16.0), ('gus', 18.0, 17.5), ('kim', 23.0, 16.5), ('otto', 28.0, 18.0)): run(C[k], t, x0, y0, x0 - 14.0, y0 + 1.0, t0 - 0.2, t0 + 3.5, 'scream')
        cam_at(push(t, t0, t1, (-2, 26, 3.0), (0, 25, 3.2)), (10, 20, 3.0), lens=22, fstop=5)
    elif n in (159, 161, 166):  # Except Bea. Bea ran straight at him with her arms open.
        hide_all_but(['bea', 'snow']); snowman(t, 'shock' if n == 166 else 'grin')
        if n == 159: place(bea, 14.0, 20.5, EAST); stand(bea, t, 'starry', head=(-0.2, 0)); close_up(bea, t, t0, t1, side=0.6, dist=(5.4, 4.6), lens=32)
        else:
            run(bea, t, 14.0, 20.5, 26.0, 21.5, w(161), w(161) + 6.0, 'laugh', arms_open=1); bp = bea.root.location.copy()
            if n == 161: cam_at(push(t, t0, t1, bp + V(5.5, 2.5, 1.4), bp + V(4.8, 2.2, 1.4)), bp + V(0, 0, 2.0), lens=26, fstop=2.8)
            else: cam_at(push(t, t0, t1, bp + V(-5.5, 3.5, 1.2), bp + V(-4.8, 3.0, 1.3)), bp + V(6, 0, 3.5), lens=20, fstop=5)
    elif n in (170, 175):  # I grabbed her scarf and pulled her behind Dad's coats.
        hide_all_but(['bea', 'me', 'dad']); touch('me', 'bea'); dad_coats(t, 'shock' if n == 175 else 'flat')
        k_ = ease_out(span(t, w(171), w(179)))
        bx, by = lerp(17.0, DADP[0] + 0.6, k_), lerp(20.8, DADP[1] - 2.6, k_); mx, my = lerp(15.6, DADP[0] - 1.0, k_), lerp(20.4, DADP[1] - 2.9, k_)
        place(bea, bx, by, yaw_to(1, 0.3) if k_ < 0.9 else SOUTH); stand(bea, t, 'shock', arms=((1.5, 0.9), (1.5, 0.9)), lean=-0.25 * (1 - k_))
        place(me, mx, my, yaw_to(bx - mx, by - my) if k_ < 0.9 else SOUTH); stand(me, t, 'determined')
        if k_ < 0.95: point_arm(me, 1, head(bea) + V(0, 0, -0.6))
        if n == 170: cam_at(push(t, t0, t1, (bx + 5, by + 7, 3.0), (bx + 4.4, by + 6.2, 3.0)), (bx - 0.8, by, 2.4), lens=24, fstop=3)
        else: cam_at(push(t, t0, t1, (DADP[0] + 7, DADP[1] - 8, 3.4), (DADP[0] + 6.2, DADP[1] - 7, 3.4)), (DADP[0], DADP[1] - 1.5, 3.0), lens=24, fstop=3)
    elif n == 180:  # The snowman slid past us. (we peek round dad)
        hide_all_but(['bea', 'me', 'dad', 'snow']); touch('me', 'bea'); dad_coats(t, 'flat', head_=(0, 0.4 * math.sin(t * 1.5)))
        place(bea, DADP[0] + 0.6, DADP[1] - 2.6, SOUTH + 0.4); stand(bea, t, 'nervous', lean=0.1)
        place(me, DADP[0] - 1.0, DADP[1] - 2.9, SOUTH - 0.3); stand(me, t, 'nervous', lean=0.1)
        snowman_glide(t, 30, 27.5, -4, 27.5, w(180), w(184) + 1.0, 'squint')
        cam_at(push(t, t0, t1, (DADP[0] + 2, DADP[1] - 13, 3.0), (DADP[0] + 1.6, DADP[1] - 11.5, 3.0)), (DADP[0], DADP[1] + 3, 5.0), lens=20, fstop=6)
    elif n == 185:  # Then Gus saw us.
        hide_all_but(['gus']); place(gus, GUSP[0] - 1.0, GUSP[1] + 2.5, SOUTH + 0.8); stand(gus, t, 'squint', head=(0.1, -0.5 * ramp(t, w(186), 0.3)))
        close_up(gus, t, t0, t1, side=-0.8, dist=(5.0, 4.4), lens=34)
    elif n == 189:  # Gus is twelve.
        hide_all_but(['gus']); place(gus, GUSP[0] - 1.0, GUSP[1] + 2.5, EAST - 0.8); act(gus, t, 'flex', 'evil')
        gp = gus.root.location.copy(); fg = fwd_of(gus); cam_at(push(t, t0, t1, gp + fg * 7.0 + V(0, 0, 2.0), gp + fg * 6.0 + V(0, 0, 2.2)), gp + V(0, 0, 4.2), lens=28, fstop=2.4)
    elif n == 192:  # He has never been tagged.
        hide_all_but(['gus']); place(gus, GUSP[0] - 1.0, GUSP[1] + 2.5, EAST); act(gus, t, 'akimbo', 'smug')
        gp = gus.root.location.copy(); cam_at(push(t, t0, t1, gp + V(7.0, 1.5, 0.8), gp + V(6.0, 1.3, 0.9)), gp + V(0, 0, 4.6), lens=22, fstop=3)
    elif n == 197:  # And he has never shared a hiding spot. (he shoves Kim out of the snowdrift)
        hide_all_but(['gus']); gx, gy = GUSP[0] - 1.0, GUSP[1] + 2.5
        place(gus, gx, gy, EAST - 0.4); act(gus, t, 'stop', 'smug'); close_up(gus, t, t0, t1, side=1.0, dist=(6.2, 5.4), lens=30)
    elif n == 205:  # The snowman turned towards him.
        hide_all_but(['snow']); u = ramp(t, w(207), 0.5); snowman(t, 'evil' if u > 0.5 else 'squint', x=CONF_SN[0] + 6, y=CONF_SN[1] + 3, yaw=lerp(SOUTH + 0.8, WEST, u))
        hp = head(sn); cam_at(push(t, t0, t1, hp + V(-14, 3, -4), hp + V(-12, 2.6, -3.4)), hp, lens=28, fstop=3)
    elif n in (210, 214, 219):  # So Gus grabbed Bea. And held her up in front of him like a shield.
        hide_all_but(['gus', 'bea']); touch('gus', 'bea'); lift = ramp(t, w(215), 0.35) if n >= 214 else 0.0
        place(gus, *GUSP, EAST); stand(gus, t, 'evil', arms=((lerp(0.6, 1.35, lift), -0.25), (lerp(0.6, 1.35, lift), -0.25)), lean=-0.1 * lift)
        bx = GUSP[0] + lerp(1.3, 1.55, lift); place(bea, bx, GUSP[1], EAST); bea.root.location.z = 0.3 + 2.0 * lift
        stand(bea, t, 'shock' if n == 210 else 'nervous', arms=((0.45, 0.5), (0.45, 0.5)))
        for L in bea.legs: L.rotation_euler = (0.25 * math.sin(t * 9) * lift, 0, 0)
        if n == 210: gp = head(gus); cam_at(push(t, t0, t1, gp + V(5.5, 4.5, 0.2), gp + V(4.8, 4.0, 0.2)), gp + V(0.8, 0, -0.8), lens=28, fstop=2.6)
        elif n == 214: mp = V(GUSP[0] + 0.8, GUSP[1], 3.8); cam_at(push(t, t0, t1, mp + V(8, 5, -1.5), mp + V(7, 4.4, -1.3)), mp, lens=26, fstop=3)
        else: close_up(gus, t, t0, t1, side=1.6, dist=(5.4, 4.8), up=0.4, lens=30)
    elif n in (225, 229):  # The snowman's icy hand reached for her.
        hide_all_but(['gus', 'bea', 'snow']); touch('gus', 'bea'); place(gus, *GUSP, EAST); stand(gus, t, 'evil', arms=((1.35, -0.25), (1.35, -0.25)), lean=-0.1)
        place(bea, GUSP[0] + 1.55, GUSP[1], EAST); bea.root.location.z = 2.3; stand(bea, t, 'nervous', arms=((0.45, 0.5), (0.45, 0.5)))
        u = ease_out(span(t, w(225), w(231))); snowman(t, 'evil', x=CONF_SN[0], y=CONF_SN[1], lean=0.35, head_=(0.5, 0))
        point_arm(sn, 1, head(bea) + V(lerp(5.0, 1.6, u), 0, 0.2))
        if n == 225: cam_at(push(t, t0, t1, V(GUSP[0] - 4, GUSP[1] - 6, 3.2), V(GUSP[0] - 3.5, GUSP[1] - 5.4, 3.4)), V(CONF_SN[0] - 3, CONF_SN[1], 7), lens=20, fstop=6)
        else: bp = head(bea); cam_at(push(t, t0, t1, bp + V(4.6, 2.8, 0.2), bp + V(4.0, 2.4, 0.2)), bp + V(0.6, 0, 0.2), lens=26, fstop=2.6)
    elif n in (232, 234):  # Bea smiled. She thought it was a hug.
        hide_all_but(['gus', 'bea']); touch('gus', 'bea'); place(gus, *GUSP, EAST); stand(gus, t, 'evil', arms=((1.35, -0.25), (1.35, -0.25)), lean=-0.1)
        place(bea, GUSP[0] + 1.55, GUSP[1], EAST); bea.root.location.z = 2.3
        op = ramp(t, w(235), 0.3) if n == 234 else 0.0; stand(bea, t, 'happy' if n == 232 else 'starry', arms=((lerp(0.45, 1.5, op), lerp(0.5, 0.9, op)),) * 2)
        close_up(bea, t, t0, t1, side=0.4 if n == 232 else -0.7, dist=(4.6, 4.0) if n == 232 else (5.8, 5.0), lens=32)
    elif n in (240, 244):  # So I did the dumbest thing I have ever done.
        hide_all_but(['me']); place(me, ME_FRZ[0] - 2.0, ME_FRZ[1] + 3.5, EAST - 0.6); stand(me, t, 'nervous' if n == 240 else 'determined', head=(0, 0.3 if n == 240 else 0))
        close_up(me, t, t0, t1, side=-0.9 if n == 240 else 0.6, dist=(5.0, 4.4) if n == 240 else (4.2, 3.7), lens=34)
    elif n == 250:  # I jumped in front of her.
        hide_all_but(['me', 'bea', 'gus', 'snow']); touch('gus', 'bea'); place(gus, *GUSP, EAST); stand(gus, t, 'shock', arms=((1.35, -0.25), (1.35, -0.25)))
        place(bea, GUSP[0] + 1.55, GUSP[1], EAST); bea.root.location.z = 2.3; stand(bea, t, 'happy', arms=((1.5, 0.9), (1.5, 0.9)))
        u = ease_out(span(t, w(251), w(251) + 0.55)); p = V(ME_FRZ[0] - 2.0, ME_FRZ[1] + 3.5).lerp(V(*ME_FRZ), u)
        place(me, p.x, p.y, EAST + 0.5 * (1 - u)); stand(me, t, 'determined', arms=((2.6 * (1 - u) + 0.3, 0.6), (2.6 * (1 - u) + 0.3, 0.6)))
        me.root.location.z = 0.3 + 2.4 * math.sin(math.pi * u)
        snowman(t, 'shock', x=CONF_SN[0], y=CONF_SN[1], lean=0.35, head_=(0.5, 0)); point_arm(sn, 1, head(bea) + V(2.6, 0, 0.2))
        cam_at(push(t, t0, t1, V(ME_FRZ[0] + 7, ME_FRZ[1] - 5, 2.6), V(ME_FRZ[0] + 6.2, ME_FRZ[1] - 4.4, 2.6)), V(ME_FRZ[0] - 1.5, ME_FRZ[1], 2.6), lens=22, fstop=4)
    elif n == 256:  # "Tag me instead!"
        hide_all_but(['me']); place(me, *ME_FRZ, EAST); stand(me, t, 'angry', arms=((1.2, 1.1), (1.2, 1.1)), head=(-0.15, 0))
        close_up(me, t, t0, t1, side=-0.3, dist=(4.6, 4.0), lens=34)
    elif n == 259:  # He tagged me.
        hide_all_but(['me', 'snow']); place(me, *ME_FRZ, EAST); stand(me, t, 'shock', arms=((1.2, 1.1), (1.2, 1.1)))
        snowman(t, 'evil', x=CONF_SN[0], y=CONF_SN[1], lean=0.4, head_=(0.5, 0)); u = ramp(t, w(260), 0.25)
        point_arm(sn, 1, head(me) + V(0, 0, lerp(3.0, 1.0, u)))
        hp = head(me); cam_at(push(t, t0, t1, hp + V(3.6, -3.0, 0.4), hp + V(3.1, -2.6, 0.5)), hp + V(0, 0, 1.2), lens=24, fstop=3)
    elif n in (262, 268, 273, 276):  # The cold started in my feet / crawled up my legs / up my arms / all the way to my face
        hide_all_but(['me']); place(me, *ME_FRZ, EAST); stand(me, t, 'shock' if n < 276 else 'scream', arms=((1.2, 1.1), (1.2, 1.1)), breath=False)
        stone(me, span(t, w(263), w(281) + 0.3), SNOW_RGB); mp = me.root.location.copy(); s = me.root.scale.x
        if n == 262: cam_at(push(t, t0, t1, mp + V(4.0, 3.5, 0.6), mp + V(3.5, 3.0, 0.6)), mp + V(0, 0, 0.6), lens=26, fstop=2.4)
        elif n == 268: cam_at(push(t, t0, t1, mp + V(4.5, -3.0, 1.6), mp + V(3.9, -2.6, 1.9)), mp + V(0, 0, 1.8), lens=26, fstop=2.4)
        elif n == 273: cam_at(push(t, t0, t1, mp + V(4.2, 4.2, 3.6), mp + V(3.6, 3.6, 3.6)), mp + V(0, 0, 3.4), lens=26, fstop=2.4)
        else: close_up(me, t, t0, t1, side=0.4, dist=(4.6, 3.9), lens=34)
    elif n in (282, 288):  # My nose turned into a carrot. Snowman.
        hide_all_but(['me'] + (['bea', 'gus', 'snow'] if n == 288 else [])); place(me, *ME_FRZ, EAST); stand(me, t, 'scream', arms=((1.2, 1.1), (1.2, 1.1)), breath=False)
        stone(me, 1.0, SNOW_RGB); grow = ease_out(span(t, w(284), w(287))) if n == 282 else 1.0
        on_head(MYNOSE, me, (0, 0.6, 0.06)); MYNOSE.scale = (1, max(0.05, grow), 1)
        if n == 282: close_up(me, t, t0, t1, side=-0.9, dist=(4.4, 3.8), lens=34)
        else:
            touch('gus', 'bea'); place(gus, *GUSP, EAST); stand(gus, t, 'shock', arms=((1.35, -0.25), (1.35, -0.25)))
            place(bea, GUSP[0] + 1.55, GUSP[1], EAST); bea.root.location.z = 2.3; stand(bea, t, 'shock'); snowman(t, 'smug', x=CONF_SN[0] + 2, y=CONF_SN[1])
            cam_at(push(t, t0, t1, V(ME_FRZ[0] + 4, ME_FRZ[1] + 8, 3.0), V(ME_FRZ[0] + 3.5, ME_FRZ[1] + 7, 3.0)), V(ME_FRZ[0] - 1.5, ME_FRZ[1], 2.6), lens=22, fstop=4)
    # ================= ACT 4: the hug =================
    elif n == 289:  # Then Bea did what she always does. (she wriggles down)
        hide_all_but(['bea', 'gus']); touch('gus', 'bea'); place(gus, *GUSP, EAST); stand(gus, t, 'shock', arms=((lerp(1.35, 0.4, ramp(t, w(291), 0.4)), -0.25),) * 2)
        dn = ramp(t, w(291), 0.4); place(bea, GUSP[0] + 1.55 + 0.6 * dn, GUSP[1], EAST); bea.root.location.z = 2.3 * (1 - dn) + 0.3 * dn
        stand(bea, t, 'determined'); close_up(bea, t, t0, t1, side=-0.4, dist=(5.0, 4.2), up=-0.6, lens=32)
    elif n in (296, 300):  # She hugged a snowman. She hugged me.
        hide_all_but(['me', 'bea']); touch('me', 'bea'); place(me, *ME_FRZ, EAST); stand(me, t, 'scream', arms=((1.2, 1.1), (1.2, 1.1)), breath=False)
        stone(me, 1.0, SNOW_RGB); on_head(MYNOSE, me, (0, 0.6, 0.06)); MYNOSE.scale = (1, 1, 1)
        k_ = ease_out(span(t, w(296), w(297) + 0.3)) if n == 296 else 1.0
        place(bea, lerp(ME_FRZ[0] - 2.5, ME_FRZ[0] - 0.95, k_), ME_FRZ[1] + 0.1, EAST); stand(bea, t, 'laugh', arms=((1.45, -0.5), (1.45, -0.5)))
        if n == 296: cam_at(push(t, t0, t1, V(ME_FRZ[0] - 1, ME_FRZ[1] + 7.5, 2.4), V(ME_FRZ[0] - 1, ME_FRZ[1] + 6.6, 2.4)), V(ME_FRZ[0] - 0.6, ME_FRZ[1], 2.3), lens=26, fstop=2.8)
        else: hp = head(me); cam_at(push(t, t0, t1, hp + V(2.6, 3.8, -0.4), hp + V(2.3, 3.3, -0.3)), hp + V(-0.8, 0, -0.9), lens=28, fstop=2.2)
    elif n in (303, 307, 315, 318):  # And something warm happened. The snow on my face started to drip. Then my arms. Then my legs.
        hide_all_but(['me', 'bea']); touch('me', 'bea'); place(me, *ME_FRZ, EAST)
        place(bea, ME_FRZ[0] - 0.95, ME_FRZ[1] + 0.1, EAST); stand(bea, t, 'happy', arms=((1.45, -0.5), (1.45, -0.5)))
        gk = pulse(t, w(304), w(320) + 0.4, 0.4); glow(bea, 0.7 * gk, (1.0, 0.7, 0.35)); glow(me, 0.5 * gk, (1.0, 0.7, 0.35))
        # melting goes the other way: face first, then arms, then legs (stone k counts legs->body->head)
        mk = 1 - span(t, w(307) + 0.1, w(320) + 0.4)
        stand(me, t, 'shock' if mk > 0.5 else 'happy', arms=((1.2, 1.1), (1.2, 1.1)), breath=False); stone(me, mk, SNOW_RGB)
        if mk > 0.66: on_head(MYNOSE, me, (0, 0.6, 0.06)); MYNOSE.scale = (1, 1, 1)
        drips(t, me, w(307), k=1.0 if n >= 307 else 0.0, n=6)
        if n == 303: hp = head(me); cam_at(push(t, t0, t1, hp + V(5.0, 4.5, 0.5), hp + V(4.4, 4.0, 0.5)), hp + V(-0.6, 0, -0.9), lens=26, fstop=2.4)
        elif n == 307: close_up(me, t, t0, t1, side=0.6, dist=(4.4, 3.8), lens=34)
        else: mp = me.root.location.copy(); cam_at(push(t, t0, t1, mp + V(5.0, 4.0, 2.0), mp + V(4.4, 3.5, 2.0)), mp + V(0, 0, 1.8 if n == 318 else 3.0), lens=26, fstop=2.6)
    elif n == 321:  # I could move again.
        hide_all_but(['me', 'bea']); touch('me', 'bea'); place(me, *ME_FRZ, EAST - 0.4); act(me, t, 'cheer', 'laugh'); bounce(me, t, 0.3, 8)
        place(bea, ME_FRZ[0] - 1.6, ME_FRZ[1] + 1.2, EAST + 0.5); stand(bea, t, 'laugh')
        close_up(me, t, t0, t1, side=-0.6, dist=(5.6, 4.8), lens=30)
    elif n in (325, 332):  # Bea looked up at the big snowman. She opened her arms.
        hide_all_but(['bea', 'snow']); place(bea, ME_FRZ[0] + 1.2, ME_FRZ[1] - 0.6, EAST); op = ramp(t, w(333), 0.3) if n == 332 else 0.0
        stand(bea, t, 'happy', arms=((lerp(0.05, 1.5, op), lerp(0.1, 0.9, op)),) * 2, head=(-0.45, 0)); snowman(t, 'squint', x=CONF_SN[0] + 2, y=CONF_SN[1], head_=(0.45, 0))
        bp = bea.root.location.copy()
        if n == 325: cam_at(push(t, t0, t1, bp + V(-3.0, -2.5, 0.8), bp + V(-2.6, -2.2, 0.9)), bp.lerp(head(sn), 0.7), lens=18, fstop=6)
        else: close_up(bea, t, t0, t1, side=0.7, dist=(5.6, 4.8), up=-0.6, lens=30)
    elif n == 336:  # The snowman stepped back.
        hide_all_but(['snow']); u = ease_out(span(t, w(337), w(339) + 0.3)); snowman(t, 'nervous', x=CONF_SN[0] + 2 + 3.0 * u, y=CONF_SN[1], lean=-0.15 * u, head_=(0.4, 0))
        hp = head(sn); cam_at(push(t, t0, t1, hp + V(-16, -5, -6), hp + V(-14, -4.5, -5.5)) + shake(t, 0.15 * pulse(t, w(338), w(338) + 0.3, 0.05)), hp + V(0, 0, -3), lens=26, fstop=4)
    elif n in (340, 345):  # For twenty years, everybody had run away from him.
        hide_all_but(['snow'] + (['kim', 'otto', 'gus'] if n == 345 else [])); snowman(t, 'sad', x=CONF_SN[0] + 5, y=CONF_SN[1], head_=(0.35, 0.3))
        if n == 340: hp = head(sn); cam_at(push(t, t0, t1, hp + V(-12, 5, -1.5), hp + V(-10.5, 4.4, -1.2)), hp, lens=32, fstop=2.4)
        else:
            for k, y0 in (('kim', 14.0), ('otto', 24.0), ('gus', 27.5)): run(C[k], t, CONF_SN[0] - 2, y0, CONF_SN[0] - 16, y0 + 1.5, t0 - 0.4, t0 + 2.5, 'scream')
            cam_at(push(t, t0, t1, (CONF_SN[0] + 5, CONF_SN[1] + 22, 6), (CONF_SN[0] + 4, CONF_SN[1] + 20, 6)), (CONF_SN[0] - 4, CONF_SN[1], 4), lens=22, fstop=6)
    elif n == 349:  # Nobody had ever run towards him. (Bea, low, running at him)
        hide_all_but(['bea', 'snow']); snowman(t, 'shock', x=CONF_SN[0] + 5, y=CONF_SN[1], head_=(0.45, 0))
        run(bea, t, ME_FRZ[0] + 1.2, ME_FRZ[1] - 0.6, CONF_SN[0] + 5 - 2.05, CONF_SN[1] - 0.3, w(349), w(355), 'laugh', arms_open=1)
        bp = bea.root.location.copy(); cam_at(push(t, t0, t1, bp + V(-4.0, 3.0, 0.4), bp + V(-3.6, 2.6, 0.5)), bp + V(5, 0, 5), lens=18, fstop=6)
    elif n in (355, 359):  # Bea hugged him anyway. He started to drip.
        hide_all_but(['bea', 'snow']); touch('bea', 'snow'); sx = CONF_SN[0] + 5
        snowman(t, 'shock' if n == 355 and t < w(357) else 'happy', x=sx, y=CONF_SN[1], head_=(0.55, 0), arms=((0.05, 0.1), (0.05, 0.1)) if n == 355 else ((0.5, 0.25), (0.5, 0.25)))
        place(bea, sx - 2.05, CONF_SN[1] - 0.3, EAST); stand(bea, t, 'laugh', arms=((1.45, -0.55), (1.45, -0.55)), head=(-0.35, 0))
        if n == 359:
            drips(t, sn, w(359), n=10); PUDDLE.location = (sx, CONF_SN[1], 0.32); PUDDLE.scale = (6 * ramp(t, w(360), 1.5) + 0.01, 5 * ramp(t, w(360), 1.5) + 0.01, 1)
            glow(bea, 0.6, (1.0, 0.7, 0.35))
        if n == 355: cam_at(push(t, t0, t1, V(sx - 9, CONF_SN[1] + 7, 2.0), V(sx - 8, CONF_SN[1] + 6.2, 2.4)), V(sx - 1, CONF_SN[1], 5.5), lens=20, fstop=5)
        else: hp = head(sn); cam_at(push(t, t0, t1, hp + V(-12, 4, -2), hp + V(-10.5, 3.5, -1.8)), hp + V(0, 0, -1.5), lens=28, fstop=3)
    elif n == 363:  # Mr. Dale dripped too, and woke up.
        hide_all_but(['dale']); frozen_bg(t, ('dale',), wake={'dale': w(365)}); u = ramp(t, w(368), 0.4)
        if u > 0: act(dale, t, 'cheer', 'laugh', k=u)
        drips(t, dale, w(365), k=1 - ramp(t, w(368) + 0.4, 0.3), n=6)
        dp = head(dale); cam_at(push(t, t0, t1, dp + V(5.5, 5.0, 0.3), dp + V(4.8, 4.4, 0.4)), dp + V(0, 0, -0.6), lens=26, fstop=2.6)
    elif n == 370:  # Mrs. Price woke up and hugged her dog.
        hide_all_but(['price']); frozen_bg(t, ('price',), wake={'price': w(371)}); u = ramp(t, w(374), 0.35)
        f = fwd_of(price); dp = V(*PRICE_P) + f * 3.2 + V(0, 0.9, 0)
        DOG.location = (dp.x, dp.y, 0.3); DOG.rotation_euler = (0, 0, yaw_to(-f.x, -f.y)); dog_snow(1 if t < w(372) else 0); DOGTAIL.rotation_euler = (0, 0.6 * math.sin(t * 12), 0)
        if u > 0: stand(price, t, 'laugh', arms=((lerp(0.3, 1.1, u), -0.3), (lerp(0.3, 1.1, u), -0.3)), lean=0.55 * u)
        pp = V(*PRICE_P, 2.6); cam_at(push(t, t0, t1, pp + V(5.5, 6.0, 0.6), pp + V(4.8, 5.3, 0.6)), pp + V(0.8, 0, -0.6), lens=26, fstop=2.8)
    elif n == 378:  # The mailman woke up and finished his mail.
        hide_all_but(['mail']); fz = w(380)
        if t < fz + 0.3: frozen_bg(t, ('mail',), wake={'mail': fz - 0.2})
        else: walk(mail, t, MAIL_B[0], MAIL_B[1], MAIL_B[0] + 6, MAIL_B[1] - 6, fz + 0.3, fz + 3.5, 'happy'); mail.arms[1].rotation_euler = (1.1, 0.1, 0)
        bpy.context.view_layer.update(); LETTER.matrix_world = Matrix.Translation(tip(mail, 1) + V(0, 0, 0.3)) @ Euler((0, 0, EAST)).to_matrix().to_4x4()
        mp = mail.root.location.copy(); cam_at(push(t, t0, t1, mp + V(6.0, 6.5, 3.0), mp + V(5.2, 5.6, 2.8)), mp + V(0, 0, 4.0), lens=28, fstop=2.4)
    elif n == 386:  # The big snowman got smaller and smaller.
        hide_all_but(['snow', 'bea']); touch('bea', 'snow'); sx = CONF_SN[0] + 5; s_ = lerp(1.0, 0.45, sm(span(t, w(387), w(392) + 0.6)))
        snowman(t, 'happy', x=sx, y=CONF_SN[1], s=s_, head_=(0.3, 0)); drips(t, sn, t0, n=8)
        PUDDLE.location = (sx, CONF_SN[1], 0.32); PUDDLE.scale = (6, 5, 1)
        place(bea, sx - 2.05 - 2.5, CONF_SN[1] - 0.3, EAST); stand(bea, t, 'starry', head=(-0.3, 0))
        cam_at(push(t, t0, t1, V(sx - 14, CONF_SN[1] + 12, 4.0), V(sx - 12, CONF_SN[1] + 10.5, 3.6)), V(sx - 2, CONF_SN[1], 3.0), lens=22, fstop=5)
    elif n == 393:  # Until he was just Bea's size.
        hide_all_but(['snow', 'bea']); sx = CONF_SN[0] + 5; snowman(t, 'happy', x=sx, y=CONF_SN[1], s=0.2, head_=(0, 0))
        PUDDLE.location = (sx, CONF_SN[1], 0.32); PUDDLE.scale = (6, 5, 1)
        place(bea, sx - 2.4, CONF_SN[1] - 0.2, EAST); stand(bea, t, 'laugh')
        mp = V(sx - 1.2, CONF_SN[1], 2.0); cam_at(push(t, t0, t1, mp + V(0.5, 7.5, 0.3), mp + V(0.4, 6.6, 0.3)), mp, lens=28, fstop=2.4)
    elif n in (399, 406):  # Then he tapped Gus on the shoulder. "Tag," he said.
        hide_all_but(['snow', 'gus']); touch('gus', 'snow'); gx, gy = CONF_SN[0] - 4, CONF_SN[1] + 3
        place(gus, gx, gy, SOUTH + 0.6); stand(gus, t, 'smug' if t < w(402) else 'shock')
        snowman(t, 'evil' if n == 406 else 'grin', x=gx - 1.9, y=gy - 1.6, yaw=yaw_to(1.9, 1.6), s=0.2)
        if n == 399: point_arm(sn, 1, head(gus) + V(0.4, 0.3, -1.6 + 0.3 * pulse(t, w(401), w(402), 0.1)))
        if n == 399: mp = V(gx - 1, gy - 0.8, 2.4); cam_at(push(t, t0, t1, mp + V(-1.5, 7.5, 0.6), mp + V(-1.3, 6.6, 0.6)), mp, lens=26, fstop=2.6)
        else: stand(gus, t, 'shock', head=(0, -0.35)); close_up(gus, t, t0, t1, side=-1.0, dist=(5.0, 4.4), lens=32)
    elif n == 409:  # Gus didn't even have time to run.
        hide_all_but(['gus']); gx, gy = CONF_SN[0] - 4, CONF_SN[1] + 3; place(gus, gx, gy, SOUTH + 0.6); frozen(gus, gx, gy, SOUTH + 0.6, 'scream', 0.1)
        stone(gus, span(t, w(409), w(412)), SNOW_RGB)
        if t > w(412): on_head(GUSNOSE, gus, (0, 0.6, 0.06)); GUSNOSE.scale = (1, ease_out(span(t, w(412), w(413))) + 0.01, 1)
        close_up(gus, t, t0, t1, side=-0.9, dist=(6.6, 5.8), up=0.3, lens=30)
    # ================= ACT 5: now =================
    elif n in (416, 423):  # Now, every winter, a snowman plays tag with the whole street. (a small one, everyone running and laughing)
        hide_all_but(['snow', 'me', 'bea', 'kim', 'otto', 'dale', 'price', 'mail', 'dad'])
        a = (t - t0) * 0.8; snowman(t, 'laugh', x=14 + 4 * math.cos(a), y=20 + 4 * math.sin(a), yaw=yaw_to(-math.sin(a), math.cos(a)), s=0.2)
        for j, k in enumerate(('me', 'bea', 'kim', 'otto', 'dale', 'price')):
            aa = a + 0.9 + j * 0.85; R_ = 8.5 + (j % 2) * 2.0; place(C[k], 14 + R_ * math.cos(aa), 20 + R_ * math.sin(aa), yaw_to(-math.sin(aa), math.cos(aa)))
            run_pose(C[k], t + j * 0.11, face='laugh')
        dad_coats(t, 'smile', x=4, y=30, yaw=SOUTH + 0.6); frozen(mail, 24, 30, WEST, 'happy'); stand(mail, t, 'happy', arms=((0.05, 0.1), (2.7, 0.5)))
        if n == 416: cam_at(push(t, t0, t1, (14, 46, 18), (14, 42, 16)), (14, 20, 1.0), lens=22, fstop=6)
        else: cam_at(push(t, t0, t1, (33, 41, 4.0), (31, 39, 4.0)), (14, 20, 2.0), lens=22, fstop=6)
    elif n == 427:  # A small one.
        hide_all_but(['snow']); snowman(t, 'laugh', x=14, y=20, yaw=SOUTH, s=0.2); bounce(sn, t, 0.25, 7); dress_snowman()
        close_up(sn, t, t0, t1, side=0.4, dist=(5.4, 4.6), lens=32)
    elif n == 430:  # Bea always lets him win. (she slows down on purpose, he taps her, she flops in the snow laughing)
        hide_all_but(['snow', 'bea']); touch('bea', 'snow'); u = span(t, w(430), w(434))
        bx = lerp(14, 18, u); place(bea, bx, 22, EAST)
        if u < 0.85: run_pose(bea, t, ph_speed=0.9, face='laugh');
        else: sit_k = ramp(t, w(433), 0.3); stand(bea, t, 'laugh', arms=((2.6, 0.6), (2.6, 0.6))); bea.root.rotation_euler = (math.pi / 2 * 0.9 * sit_k, 0, EAST); bea.root.location.z = 0.3 + 0.25 * sit_k
        snowman(t, 'laugh', x=bx - 3.4, y=22, yaw=EAST, s=0.2); point_arm(sn, 1, head(bea) + V(-0.3, 0, -0.8))
        mp = V(bx - 1.3, 22, 1.8); cam_at(push(t, t0, t1, mp + V(1.0, 8.0, 1.0), mp + V(0.9, 7.0, 1.0)), mp, lens=26, fstop=2.6)
    elif n == 435:  # And Gus?
        hide_all_but(['me']); place(me, 10, 26, SOUTH + 0.3); stand(me, t, 'squint', head=(0, -0.4)); close_up(me, t, t0, t1, side=0.5, dist=(4.6, 4.0), lens=34)
    else:  # Gus has been a snowman since Tuesday. (white, carrot nose, only his eyes move)
        hide_all_but(['gus', 'bea']); gx, gy = CONF_SN[0] - 4, CONF_SN[1] + 3; frozen(gus, gx, gy, SOUTH + 0.6, 'nervous', 0.1); stone(gus, 1.0, SNOW_RGB)
        on_head(GUSNOSE, gus, (0, 0.6, 0.06)); GUSNOSE.scale = (1, 1, 1); on_head(HAT, gus, (0, -0.05, 0.62), (-0.08, 0, 0)); HAT.scale = (0.85, 0.85, 0.85)
        place(bea, gx + 2.6, gy + 1.2, yaw_to(-2.6, -1.2)); stand(bea, t, 'laugh', arms=((0.05, 0.1), (2.2 + 0.2 * math.sin(t * 8), 0.3)))
        close_up(gus, t, t0, t1, side=0.8, dist=(5.6, 4.8), lens=30)
