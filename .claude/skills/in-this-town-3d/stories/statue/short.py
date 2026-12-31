# "In this town, a statue plays hide and seek every Saturday." (29.11.2026, same cast style as redlight)
CAST = {
    'me': dict(top='tee', top_fab=fab_flat((0.12, 0.45, 0.95), 0.015, 61), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
               shoes='white', hair='horseshoe', hair_rgb=(0.3, 0.14, 0.05), hat='cap', hat_rgb=(0.9, 0.08, 0.06), face='determined', seed=61, skin='light'),
    'leo': dict(top='tee', top_fab=fab_flat((0.2, 0.75, 0.35), 0.015, 81), sleeve='short', pants='track', stripe=(0.95, 0.95, 0.95),
                pants_fab=fab_flat((0.15, 0.25, 0.6), 0.03, 82), shoes='white', hair='messy', hair_rgb=(0.95, 0.28, 0.03), face='happy', seed=81, skin='light'),
    'gus': dict(top='tank', top_fab=fab_flat((0.06, 0.06, 0.07), 0.02, 63), trim=(0.9, 0.9, 0.9), under=(0.95, 0.95, 0.95), sleeve='none', pants='track',
                stripe=(0.95, 0.85, 0.1), pants_fab=fab_flat((0.1, 0.1, 0.12), 0.03, 64), shoes='black', hair='messy', hair_rgb=(0.06, 0.045, 0.035),
                face='evil', seed=63, skin='tan'),
    'dad': dict(top='shirt', top_fab=fab_tile('plaid_red', None, 2.2), sleeve='long', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                shoes='brown', hair='horseshoe', hair_rgb=(0.3, 0.14, 0.05), glasses=True, glasses_rgb=(0.05, 0.05, 0.05), face='smug', seed=67, skin='light'),
    'statue': dict(top='suit', top_fab=fab_flat((0.55, 0.55, 0.55), 0.05, 91), tie=(0.35, 0.35, 0.35), sleeve='long', pants='slacks',
                   pants_fab=fab_flat((0.5, 0.5, 0.5), 0.05, 92), shoes='black', hair='horseshoe', hair_rgb=(0.5, 0.5, 0.5), hat='police', face='flat',
                   seed=91, skin='pale'),
    'dale': dict(top='sweater', top_fab=fab_knit((0.1, 0.45, 0.45), (0.9, 0.85, 0.7), (0.8, 0.3, 0.1)), rib=(0.08, 0.35, 0.35), sleeve='long', pants='slacks',
                 pants_fab=fab_flat((0.3, 0.3, 0.32), 0.05, 72), shoes='black', face='smile', seed=72, skin='tan'),
    'price': dict(top='sweater', top_fab=fab_flat((0.6, 0.1, 0.45), 0.05, 73), rib=(0.45, 0.06, 0.32), sleeve='long', pants='slacks',
                  pants_fab=fab_flat((0.08, 0.08, 0.1), 0.05, 74), shoes='black', hair='long', hair_rgb=(0.75, 0.25, 0.04), face='smug', seed=73, skin='brown'),
    'mail': dict(top='shirt', top_fab=fab_flat((0.45, 0.62, 0.85), 0.03, 75), sleeve='short', pants='slacks', pants_fab=fab_flat((0.1, 0.15, 0.35), 0.05, 76),
                 shoes='black', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), hat='cap', hat_rgb=(0.1, 0.18, 0.45), face='smile', seed=75, skin='brown'),
}
SCALE = {'me': 0.78, 'leo': 0.56, 'gus': 0.92, 'statue': 3.2}
MUSIC = 'tense'
SW = [0, 6, 11, 15, 19, 23, 27, 33, 37, 41, 43, 44, 51, 54, 59, 62, 63, 69, 72, 79, 83, 89, 95, 101, 104, 110, 116, 121, 124, 129,
      135, 139, 143, 144, 149, 153, 156, 162, 165, 171, 173, 177, 180, 186, 191, 197, 200, 204, 211, 218, 224, 228, 235, 237, 244,
      250, 255, 258, 262, 268, 269, 273, 275, 280, 286, 291, 296, 300, 306, 308, 312, 318, 320, 328, 333, 336, 342, 345, 350, 352,
      358, 361, 365, 369, 375, 381, 388, 396, 401, 406, 409, 413, 420, 430, 438, 443, 450, 452, 458, 461]
SHOTS = [0.0] + [w(i) for i in SW[1:]]
SOUNDS = [
    (w(4), 'thud', -6), (w(17), 'sting', -8), (w(43), 'thud', -2), (w(55), 'boing', -6), (w(62), 'thud', -2), (w(65), 'whoosh_hat', -6),
    (w(71), 'thud', -2), (w(80), 'ding', -10), (w(108), 'ding', -8), (w(135), 'riser', -12), (w(143), 'pop', -8), (w(167), 'whoosh', -6),
    (w(171), 'sting', -6), (w(177), 'thud', 0), (w(178), 'thud', 0), (w(179), 'thud', 0), (w(196), 'pop', -2), (w(199), 'record_scratch', -8),
    (w(200), 'pop', -2), (w(211), 'pop', -2), (w(229), 'whoosh', -6), (w(238), 'whoosh', -4), (w(245), 'thud', -4), (w(268) - 1.2, 'riser', -10),
    (w(277), 'whoosh', -6), (w(293), 'sting', -6), (w(306), 'record_scratch', -8), (w(318), 'gasp', -6), (w(329), 'whoosh', -10),
    (w(333), 'whoosh', -10), (w(344), 'thud', -2), (w(348), 'thud', -6), (w(407), 'pop', -4), (w(414), 'pop', -4), (w(417), 'kid_laugh', -12),
    (w(438), 'pop', -4), (w(446), 'ding', -8), (w(461), 'boing', -8),
]

# ---------- the wider world: grass and trees across the road ----------
box('ground2', (600, 400, 1), (0, 265.6, -0.5), grass, 0)
for _i, _x in enumerate(range(-80, 130, 14)): inst(oak, ko, lo_, _x + rng.uniform(-3, 3), 84 + rng.uniform(-6, 6), rng.uniform(0, 6.28), rng.uniform(0.8, 1.1))

# ---------- set: the park pedestal, the thin tree, the trash can, the bushes ----------
PED = (90.0, -4.0); PED_TOP = 3.0
_stm = flat('pedm', (0.6, 0.58, 0.54), 0.85)
box('ped', (11, 11, 3.0), (PED[0], PED[1], 1.5), _stm, 0.15)
box('pedtop', (12, 12, 0.4), (PED[0], PED[1], 3.0), _stm, 0.1)
PED2 = empty('ped2', (0, -400, 0))
box('ped2b', (6, 6, 2.2), (0, 0, 1.1), _stm, 0.12, PED2); box('ped2t', (6.6, 6.6, 0.3), (0, 0, 2.2), _stm, 0.08, PED2)
GUS_PED = (PED[0] - 14.0, PED[1] + 1.0); MID = Vector((PED[0] - 7.0, PED[1], 0))
THIN = (-14.0, -10.0)
_bark = flat('barkm', (0.3, 0.18, 0.09), 0.9); _leaf = flat('leafm', (0.18, 0.42, 0.12), 0.8)
rounded_cyl('thin', 0.24, 10.5, (THIN[0], THIN[1], 5.25), _bark, 0.05)
ellipsoid('thinc', (1.6, 1.6, 2.2), (THIN[0], THIN[1], 11.5), _leaf)
CAN = (-28.0, 2.6)
_met = flat('canm', (0.42, 0.45, 0.48), 0.35)
rounded_cyl('can', 2.2, 3.4, (CAN[0], CAN[1], 1.7), _met, 0.12)
for _k in range(4): rounded_cyl(f'canrib{_k}', 2.26, 0.12, (CAN[0], CAN[1], 0.5 + _k * 0.8), _met, 0.04)
LID = empty('lid', (CAN[0], CAN[1], 3.5))
rounded_cyl('lidc', 2.35, 0.25, (0, 0, 0), _met, 0.08, LID); box('lidh', (1.0, 0.25, 0.3), (0, 0, 0.25), _met, 0.06, LID)
BUSH = (12.0, -9.0)
_bm = flat('bushm', (0.12, 0.36, 0.1), 0.85); _bm2 = flat('bushm2', (0.16, 0.44, 0.12), 0.85)
BUSHES = [ellipsoid(f'bush{_k}', r, (BUSH[0] + dx, BUSH[1] + dy, z), _bm if _k % 2 else _bm2) for _k, (dx, dy, z, r) in enumerate((
    (-2.4, 0.0, 1.6, (2.0, 1.7, 1.9)), (0.0, 0.2, 2.0, (2.3, 1.9, 2.3)), (2.4, -0.1, 1.7, (2.0, 1.7, 2.0)),
    (-1.2, -0.5, 3.3, (1.6, 1.4, 1.5)), (1.3, -0.4, 3.5, (1.5, 1.3, 1.4))))]
BUSH_HOME = [b.location.copy() for b in BUSHES]
OAK = (29.0, -15.0)   # the town's oak (town_lib); Gus hides on the road side of it

# ---------- props: the dog, letters ----------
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
_let = flat('letm', (0.96, 0.94, 0.88), 0.7)
LETTERS = [box(f'letter{_k}', (0.9, 0.05, 0.6), (0, -400, 0), _let, 0.01) for _k in range(7)]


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


def lie(c, x, y, yaw, t, face, arms=((0.0, 0.25), (0.0, 0.25)), up=0.0):
    """Lying on the back, head towards -y for yaw 0. up lifts the upper body (sitting up)."""
    place(c, x, y, yaw); stand(c, t, face, arms=arms)
    c.root.rotation_euler = (math.pi / 2 - up, 0, yaw); c.root.location.z = 0.5 * c.root.scale.x + 0.05


def run_pose(c, t, ph_speed=0.42, frozen_at=None, face=None, lean=0.14):
    tt = t if frozen_at is None else min(t, frozen_at)
    ph = tt * 2 * math.pi / ph_speed; a = math.sin(ph) * 0.85
    c.pose(arms=((-a * 0.9 + 0.3, 0.12), (a * 0.9 + 0.3, 0.12)), legs=(a, -a), head=(0, 0), lean=lean)
    moving = frozen_at is None or t < frozen_at
    c.root.location.z = 0.3 + (abs(math.cos(ph)) * 0.18 * c.root.scale.x if moving else 0)
    if face: c.set_face(face)


def run(c, t, x0, y0, x1, y1, t0, t1, face=None, frozen_at=None):
    """Run from (x0, y0) at t0 to (x1, y1) at t1 (stride and all); frozen_at freezes the whole body mid-stride."""
    tt = t if frozen_at is None else min(t, frozen_at)
    k = span(tt, t0, t1); place(c, lerp(x0, x1, k), lerp(y0, y1, k), yaw_to(x1 - x0, y1 - y0))
    run_pose(c, t, frozen_at=frozen_at, face=face)


def frozen(c, x, y, yaw, face, ph=0.33):
    """The stone pose: caught mid-stride."""
    place(c, x, y, yaw); a = math.sin(ph * 2 * math.pi) * 0.85
    c.pose(arms=((-a * 0.9 + 0.3, 0.12), (a * 0.9 + 0.3, 0.12)), legs=(a, -a), head=(-0.08, 0), lean=0.16); c.set_face(face)


def crouch(c, x, y, yaw, t, face, arms=((0.25, 0.15), (0.25, 0.15)), head=(0, 0), k=1.0):
    """Hiding in the bush: sunk 1.25 legs into the grass (the bush covers it)."""
    place(c, x, y, yaw); stand(c, t, face, arms=arms, head=head); c.root.location.z = 0.3 - 1.25 * c.root.scale.x * k


# stone timelines
def k_dale(t): return ramp(t, w(43), 0.22) * (1 - ramp(t, w(406) - 0.05, 0.4)) if t > w(41) else 0.0
def k_price(t): return ramp(t, w(62), 0.22) * (1 - ramp(t, w(413) - 0.05, 0.4)) if t > w(54) else 0.0
def k_mail(t): return ramp(t, w(71), 0.22) if t > w(63) else 0.0
def k_gus(t): return span(t, w(328), w(343) + 0.2)


DALE_STONE = (-20.0, -6.0); PRICE_STONE = (-36.0, 2.0); MAIL_STONE = (-48.0, 0.6); DAD_SPOT = (-4.0, -12.0)
GUS_HIDE = (29.0, -10.6); ME_HIDE = (10.6, -6.0); LEO_HIDE = (13.2, -6.2)
ST_FINAL = (12.0, -22.5); LEO_FALL = (12.0, -12.2); ME_FRONT = (12.9, -16.3)


def stones_bg(t, who=('dale', 'price', 'mail')):
    """The stone people stand where they were caught (Dale and Price wake up near the end)."""
    for k in who:
        c = C[k]
        if k == 'dale': frozen(c, *DALE_STONE, WEST + 0.3, 'scream'); stone(c, k_dale(t) if t > w(41) else 1.0)
        if k == 'price': frozen(c, *PRICE_STONE, WEST - 0.2, 'shock', 0.7); stone(c, k_price(t) if t > w(54) else 1.0)
        if k == 'mail': frozen(c, *MAIL_STONE, WEST, 'scream', 0.15); stone(c, 1.0)


def dad_monument(t, face='flat', k=1.0):
    d = C['dad']; place(d, *DAD_SPOT, SOUTH)
    stand(d, t, face, arms=((0.05, 0.08), (lerp(0.05, 2.95, k), lerp(0.08, 0.35, k))), head=(-0.18 * k, 0), breath=False)


def statue_on_ped(t, face='flat', arms=((0.05, 0.1), (0.05, 0.1)), head=(0.15, 0), yaw=SOUTH, lean=0.0):
    s = C['statue']; place(s, PED[0], PED[1], yaw, z=0.3 + PED_TOP); stand(s, t, face, arms=arms, head=head, lean=lean, breath=False)


def cover_eyes(c, k=1.0):
    """Both hands over the face (block arms aimed at the eyes); k blends from the arms' current pose."""
    if k <= 0: return
    bpy.context.view_layer.update(); yaw = c.root.rotation_euler.z; sc = c.root.scale.x; hp = head(c)
    fwd = Vector((-math.sin(yaw), math.cos(yaw), 0)); right = Vector((math.cos(yaw), math.sin(yaw), 0))
    for i, sg in ((0, -1), (1, 1)):
        r0 = c.arms[i].rotation_euler.copy(); point_arm(c, i, hp + fwd * 1.2 * sc + right * (-sg * 0.1 * sc) + Vector((0, 0, 0.4 * sc)))
        r1 = c.arms[i].rotation_euler.copy(); c.arms[i].rotation_euler = (lerp(r0.x, r1.x, k), lerp(r0.y, r1.y, k), lerp(r0.z, r1.z, k))


def counting(k=1.0, f=2.65, o=-0.38): return ((lerp(0.05, f, k), lerp(0.1, o, k)), (lerp(0.05, f, k), lerp(0.1, o, k)))


def statue_search(t, face='squint'):
    """The search, one continuous path: steps off the pedestal, walks west behind the oak and the bush, stops,
    turns round and comes back straight at the bush."""
    s = C['statue']
    if t < w(173): statue_on_ped(t, face); return
    if t < 42.0:   # steps down
        k = ease_out(span(t, w(173), 42.0)); place(s, lerp(PED[0], 80, k), lerp(PED[1], -21, k), WEST + 0.4, z=0.3 + PED_TOP * (1 - k * k) + 1.2 * math.sin(k * math.pi))
        stand(s, t, face, arms=((0.6, 0.2), (-0.4, 0.2)), head=(0.15, 0)); return
    if t < 45.0: walk(s, t, 80, -21, 11, -21, 42.0, 45.0, face, speed_phase=0.75, swing=0.5); return
    if t < w(198) + 0.1:
        k = ease_out(span(t, 45.0, w(198) + 0.1)); walk(s, t, 11, -21, 11 - 9 * k, -21, 45.0, 45.1, face); place(s, 11 - 9 * k, -21, WEST)
        ph = (t - 45.0) * 2 * math.pi / 0.72 * 0.75 * (1 - k); a = math.sin(ph) * 0.5 * (1 - k)
        s.pose(arms=((-a * 0.9, 0.06), (a * 0.9, 0.06)), legs=(a, -a), head=(0.15, 0)); s.set_face(face); return
    turn = ramp(t, w(202), 0.45); yaw = lerp(WEST, yaw_to(10, 3), turn)
    if t < w(219):
        place(s, 2, -21, yaw); stand(s, t, face, head=(0.2, 0.25 * (1 - turn)), breath=False); return
    if t < w(223) + 0.3:
        walk(s, t, 2, -21, ST_FINAL[0], ST_FINAL[1], w(219), w(223) + 0.3, face, speed_phase=0.75, swing=0.5); return
    place(s, *ST_FINAL, SOUTH); stand(s, t, face, head=(0.35, 0), breath=False)


def gus_path(t, face='evil'):
    g = C['gus']
    if t < w(229):
        place(g, *GUS_HIDE, SOUTH + 0.5); stand(g, t, face, arms=((0.3, 0.2), (0.3, 0.2)), head=(0, -0.5)); return
    if t < w(238):  # out from behind the oak, west along the lawn edge to the bush
        k = ease_out(span(t, w(229), w(229) + 0.25)); run(g, t, GUS_HIDE[0], GUS_HIDE[1] + 2 * k, 15.5, -4.4, w(229), w(238), face); return
    if t < 59.0:    # shoves past us, out to the road
        run(g, t, 15.5, -4.4, 8.0, 4.0, w(238), 59.0, face); return
    run(g, t, 8.0, 4.0, 8.0, 4.0 + 2.2 * (75.34 - 59.0), 59.0, 75.34, face, frozen_at=w(318) + 0.35)


def gus_y(t): return 4.0 + 2.2 * (min(t, w(318) + 0.35) - 59.0)


def bush_shake(t, k):
    for b, h in zip(BUSHES, BUSH_HOME):
        b.location = h + Vector((math.sin(t * 40 + h.x) * 0.12 * k, math.cos(t * 37 + h.y) * 0.08 * k, 0))


def hic(t, times=(w(196), w(200), w(211), w(438))):
    return max(pulse(t, a - 0.02, a + 0.12, 0.06) for a in times)


def shot(t):
    i = max(k for k, s0 in enumerate(SHOTS[:-1]) if s0 <= t + 1e-6); t0, t1 = SHOTS[i], SHOTS[i + 1]; n = SW[i]
    me, leo, gus, dad, s = C['me'], C['leo'], C['gus'], C['dad'], C['statue']
    dale, price, mail = C['dale'], C['price'], C['mail']
    DOG.location = (0, -400, 0); DOG.rotation_euler = (0, 0, 0); DOGHEAD.rotation_euler = (0, 0, 0)
    for L in LETTERS: L.location = (0, -400, 0)
    LID.location = (CAN[0], CAN[1], 3.5); LID.rotation_euler = (0, 0, 0)
    PED2.location = (0, -400, 0); bush_shake(t, 0)
    for c in C.values(): stone(c, 0.0)
    stone(s, 1.0)
    u = span(t, t0, t1)
    # ================= ACT 1: the rule =================
    if n == 0:    # In this town, a statue plays: fast push up to the statue on its pedestal
        hide_all_but(['statue']); statue_on_ped(t, 'flat', head=(0.15 - 0.2 * ramp(t, 0.8, 0.5), 0.35 * ramp(t, 0.8, 0.5)))
        e = ease_out(u); hp = head(s)
        cam_at(Vector((PED[0] - 35, PED[1] + 38, 2.2)).lerp(Vector((PED[0] - 9, PED[1] + 12, 9)), e), Vector((PED[0], PED[1], 6)).lerp(hp, min(1, e * 1.4)), lens=22, fstop=4)
    elif n == 6:  # hide and seek every Saturday: my face, peeking from the bush
        hide_all_but(['me', 'leo']); crouch(me, *ME_HIDE, SOUTH - 0.3, t, 'nervous', head=(0, 0.4 * math.sin(t * 3)))
        crouch(leo, *LEO_HIDE, SOUTH + 0.3, t, 'happy')
        close_up(me, t, t0, t1, side=-0.6, dist=(5.4, 4.6), lens=34)
    elif n == 11:  # With the whole street: everybody runs to hide
        hide_all_but(['me', 'leo', 'gus', 'dad'])
        run(me, t, 2, 2, 8, -3, t0 - 0.4, t1 + 0.4, 'nervous'); run(leo, t, 0, 2.5, 6, -2.5, t0 - 0.4, t1 + 0.4, 'laugh')
        run(gus, t, 24, 2, 28, -6, t0 - 0.3, t1 + 0.5, 'evil'); run(dad, t, -8, 1, -5, -8, t0 - 0.3, t1 + 0.6, 'smug')
        cam_at(push(t, t0, t1, (8, 20, 5.5), (7, 18.5, 5)), (8, -4, 3), lens=22, fstop=4)
    elif n == 15:  # If he finds you,
        hide_all_but(['statue']); statue_on_ped(t, 'evil', arms=((0.05, 0.1), (lerp(0.05, 1.45, ramp(t, t0, 0.3)), -0.15)), head=(0.25, 0))
        hp = head(s); cam_at(push(t, t0, t1, (PED[0] - 5, PED[1] + 22, 3.0), (PED[0] - 4, PED[1] + 19, 3.6)), hp + Vector((0, 0, -1.5)), lens=26, fstop=3)
    elif n == 19:  # you turn to stone: stone Dale, mid-scream
        hide_all_but(['dale']); stones_bg(t, ('dale',)); stone(dale, 1.0)
        close_up(dale, t, t0, t1, side=1.2, dist=(5.6, 4.4), lens=32)
    elif n == 23:  # He has never lost.
        hide_all_but(['statue']); statue_on_ped(t, 'smug', arms=((-0.25, 0.55), (-0.25, 0.55)), head=(0.05, 0))
        hp = head(s); cam_at(push(t, t0, t1, (PED[0] + 12, PED[1] + 16, 2.0), (PED[0] + 9, PED[1] + 15, 2.8)), hp + Vector((0, 0, -3)), lens=24, fstop=3)
    elif n == 27:  # Mr. Dale hid behind a tree.
        hide_all_but(['dale']); place(dale, THIN[0] + 0.3 * math.sin(t * 2), THIN[1] - 1.6, SOUTH); stand(dale, t, 'smug', arms=((0.05, 0.05), (0.05, 0.05)))
        cam_at(push(t, t0, t1, (THIN[0] + 6, THIN[1] + 15, 4.5), (THIN[0] + 5, THIN[1] + 12.5, 4.3)), (THIN[0], THIN[1] - 1, 4.2), lens=26, fstop=3)
    elif n == 33:  # A very thin tree.
        hide_all_but(['dale']); place(dale, THIN[0] + 0.55, THIN[1] - 1.6, SOUTH + 0.15); stand(dale, t, 'nervous', arms=((0.0, 0.0), (0.0, 0.0)), head=(0, 0.35 * math.sin(t * 4)))
        cam_at(push(t, t0, t1, (THIN[0], THIN[1] + 9.5, 4.4), (THIN[0], THIN[1] + 8.0, 4.4)), (THIN[0], THIN[1] - 1.6, 4.0), lens=34, fstop=2.4)
    elif n == 37:  # When the statue came,
        hide_all_but(['dale', 'statue']); place(dale, THIN[0], THIN[1] - 1.6, SOUTH + 2.4); stand(dale, t, 'shock', head=(-0.45, 0))
        walk(s, t, 4, -22, -10, -22, t0 - 0.5, t1 + 1.0, 'squint', speed_phase=0.75, swing=0.5)
        cam_at(push(t, t0, t1, (THIN[0] + 2.5, THIN[1] + 4, 1.6), (THIN[0] + 2.0, THIN[1] + 3.0, 1.8)), head(s) + Vector((0, 0, -4)), lens=20, fstop=4)
    elif n == 41:  # he ran.
        hide_all_but(['dale']); run(dale, t, THIN[0], THIN[1] - 1.6, *DALE_STONE, t0, t1 + 0.15, 'scream')
        dp = dale.root.location; cam_at(push(t, t0, t1, (-10, 4, 3.5), (-12, 3.5, 3.5)), dp + Vector((0, 0, 4)), lens=26, fstop=3)
    elif n == 43:  # Stone.
        hide_all_but(['dale']); stones_bg(t, ('dale',))
        close_up(dale, t, t0, t1, side=-1.0, dist=(5.4, 3.6), lens=30)
    elif n == 44:  # Mrs. Price hid in a trash can
        hide_all_but(['price']); place(price, CAN[0], CAN[1], SOUTH + 0.2, z=-0.95 + 0.25 * ramp(t, t0 + 0.2, 0.3)); stand(price, t, 'nervous', arms=((0.0, 0.0), (0.0, 0.0)), head=(0, 0.3 * math.sin(t * 3)))
        LID.location = (CAN[0], CAN[1] + 0.3, 3.5 + 1.3 * ramp(t, t0 + 0.2, 0.3)); LID.rotation_euler = (-0.25 * ramp(t, t0 + 0.2, 0.3), 0, 0)
        cam_at(push(t, t0, t1, (CAN[0] + 3, CAN[1] + 9, 3.8), (CAN[0] + 2.5, CAN[1] + 7.5, 3.8)), (CAN[0], CAN[1], 3.6), lens=30, fstop=2.4)
    elif n == 51:  # with her dog.
        hide_all_but(['price']); place(price, CAN[0] - 0.7, CAN[1], SOUTH + 0.2, z=-1.15); stand(price, t, 'nervous', arms=((0.0, 0.0), (0.0, 0.0)), head=(0, 0.3))
        LID.location = (CAN[0], CAN[1] + 0.3, 4.8); LID.rotation_euler = (-0.25, 0, 0)
        DOG.location = (CAN[0] + 0.9, CAN[1] + 0.2, 1.2 + 0.7 * ramp(t, t0 + 0.05, 0.2)); DOG.rotation_euler = (0, 0, 0.4)
        DOGHEAD.rotation_euler = (0, 0.3 * math.sin(t * 8), 0)
        cam_at(push(t, t0, t1, (CAN[0] + 2.5, CAN[1] + 7, 3.9), (CAN[0] + 2.2, CAN[1] + 6.2, 3.9)), (CAN[0] + 0.3, CAN[1], 3.6), lens=32, fstop=2.4)
    elif n == 54:  # She jumped out and ran.
        hide_all_but(['price']); j = span(t, t0, t0 + 0.45)
        if j < 1:
            place(price, lerp(CAN[0] - 0.7, CAN[0] - 3.5, j), CAN[1] - 0.4, WEST, z=lerp(-1.15, 0.3, j) + 3.2 * math.sin(j * math.pi)); stand(price, t, 'scream', arms=((2.8, 0.6), (2.8, 0.6)))
        else: run(price, t, CAN[0] - 3.5, CAN[1] - 0.4, *PRICE_STONE, t0 + 0.45, t1 + 0.4, 'scream')
        toss(LID, t, t0, (CAN[0], CAN[1] + 0.3, 4.8), (2.0, 1.5, 4.0), floor=0.45, spin=(2.0, 5.0, 1.0))
        DOG.location = (CAN[0] + 0.9, CAN[1] + 0.2, 1.9); DOG.rotation_euler = (0, 0, 0.4 - 1.2 * ramp(t, t0 + 0.2, 0.4))
        cam_at(push(t, t0, t1, (CAN[0] + 1, CAN[1] + 13, 3.6), (CAN[0] - 1, CAN[1] + 12, 3.6)), (CAN[0] - 3.5, CAN[1], 3.2), lens=24, fstop=3)
    elif n == 59:  # The dog stayed.
        hide_all_but([]); toss(LID, 99, 0, (CAN[0] + 3.4, CAN[1] + 3.0, 0.45), (0, 0, 0), floor=0.45, spin=(0, 0, 0))
        DOG.location = (CAN[0], CAN[1], 1.9); DOG.rotation_euler = (0, 0, 0.1); DOGHEAD.rotation_euler = (0, 0.35 * ramp(t, t0 + 0.3, 0.3), 0)
        DOGTAIL.rotation_euler = (-0.6, 0.5 * math.sin(t * 18), 0)
        cam_at(push(t, t0, t1, (CAN[0] + 1.2, CAN[1] + 6.5, 4.2), (CAN[0] + 1.0, CAN[1] + 5.2, 4.0)), (CAN[0], CAN[1] + 1, 3.7), lens=34, fstop=2.0)
    elif n == 62:  # Stone.
        hide_all_but(['price']); stones_bg(t, ('price',))
        close_up(price, t, t0, t1, side=0.9, dist=(5.4, 3.8), lens=30)
    elif n == 63:  # The mailman dropped all his letters
        hide_all_but(['mail', 'statue']); walk(mail, t, -54, 0.6, -49, 0.6, t0 - 0.4, w(65), 'smile')
        sp = ramp(t, w(65) - 0.1, 0.12); stand(mail, t, 'shock' if sp > 0.5 else 'smile', arms=((lerp(1.1, 2.6, sp), 0.1), (lerp(1.1, 2.6, sp), 0.1)), head=(-0.2 * sp, 0)) if t > w(65) - 0.1 else None
        for k_, L in enumerate(LETTERS):
            if t < w(65): L.matrix_world = Matrix.Translation(Vector((mail.root.location.x + 1.2, 1.9, 3.6 + 0.12 * k_))) @ Euler((0, 0, EAST)).to_matrix().to_4x4()
            else: toss(L, t, w(65), (-48.6, 1.9, 3.8 + 0.1 * k_), (math.sin(k_ * 2.1) * 3, 1.5 + math.cos(k_ * 1.7) * 2, 6 + k_ * 0.6), floor=0.35, spin=(5, 3 + k_, 2))
        statue_on_ped(t)
        mp = mail.root.location; cam_at(push(t, t0, t1, mp + Vector((6.5, 8, 3.2)), mp + Vector((5.2, 6.8, 3.0))), mp + Vector((0, 0, 4.2)), lens=28, fstop=2.4)
    elif n == 69:  # and ran. Stone.
        hide_all_but(['mail']); run(mail, t, -49, 0.6, *MAIL_STONE, t0, w(71), 'scream', frozen_at=w(71)); stone(mail, k_mail(t))
        for k_, L in enumerate(LETTERS): toss(L, t, w(65), (-48.6, 1.9, 3.8 + 0.1 * k_), (math.sin(k_ * 2.1) * 3, 1.5 + math.cos(k_ * 1.7) * 2, 6 + k_ * 0.6), floor=0.35, spin=(5, 3 + k_, 2))
        mp = mail.root.location; cam_at(push(t, t0, t1, (-43, 9, 3.4), (-44.5, 7.5, 3.6)), mp + Vector((0, 0, 4.0)), lens=28, fstop=2.6)
    elif n == 72:  # My dad has played for twenty years
        hide_all_but(['dad']); place(dad, *DAD_SPOT, SOUTH + 0.25); stand(dad, t, 'smug', head=(-0.05, 0.1))
        close_up(dad, t, t0, t1, side=0.8, dist=(5.4, 4.6), lens=34)
    elif n == 79:  # and never been found.
        hide_all_but(['dad']); place(dad, *DAD_SPOT, SOUTH - 0.2); stand(dad, t, 'wink' if t > w(80) + 0.1 else 'smug', arms=((0.05, 0.1), (lerp(0.05, 1.9, ramp(t, w(80), 0.3)), -0.45)))
        close_up(dad, t, t0, t1, side=-1.2, dist=(6.4, 5.6), lens=30)
    elif n == 83:  # He just stands on the lawn
        hide_all_but(['dad']); dad_monument(t, 'flat', ramp(t, t0, 0.35))
        cam_at(push(t, t0, t1, (DAD_SPOT[0] + 8, 10, 3.2), (DAD_SPOT[0] + 6.5, 8.5, 3.2)), (DAD_SPOT[0], DAD_SPOT[1], 4.5), lens=24, fstop=3.5)
    elif n == 89:  # and pretends to be a statue.
        hide_all_but(['dad']); dad_monument(t, 'flat')
        close_up(dad, t, t0, t1, side=-0.5, dist=(6.4, 5.2), up=-0.6, lens=32)
    elif n == 95:  # The statue walks right past him.
        hide_all_but(['dad', 'statue']); dad_monument(t, 'flat')
        walk(s, t, 10, -21, -14, -21, t0 - 0.2, t1 + 0.6, 'squint', speed_phase=0.75, swing=0.5)
        cam_at(push(t, t0, t1, (DAD_SPOT[0] + 4, DAD_SPOT[1] + 9, 1.5), (DAD_SPOT[0] + 3, DAD_SPOT[1] + 8, 1.7)), (DAD_SPOT[0] - 1, DAD_SPOT[1] - 6, 8.5), lens=20, fstop=5)
    elif n == 101:  # Every single time.
        hide_all_but(['dad', 'statue']); dad_monument(t, 'nervous')
        walk(s, t, 10, -21, -14, -21, w(95) - 0.2, w(101) + 1.8, 'squint', speed_phase=0.75, swing=0.5)
        close_up(dad, t, t0, t1, side=1.0, dist=(4.8, 4.2), up=-0.4, lens=34)
    elif n == 104:  # I think he's just being polite.
        hide_all_but(['statue', 'dad']); dad_monument(t, 'flat')
        place(s, -12, -21, lerp(WEST, yaw_to(8, 9), ramp(t, t0, 0.4))); stand(s, t, 'wink' if t > w(107) else 'squint', head=(0.3, 0), breath=False)
        hp = head(s); cam_at(push(t, t0, t1, hp + Vector((6.5, 7.5, -2.2)), hp + Vector((5.6, 6.4, -2.0))), hp + Vector((0, 0, -0.5)), lens=32, fstop=2.2)
    # ================= ACT 2: Leo =================
    elif n == 110:  # This Saturday, my little brother Leo
        hide_all_but(['leo', 'me']); place(leo, 1.5, 1.0, SOUTH + 0.3); act(leo, t, 'cheer', 'happy', wiggle=0.4); bounce(leo, t, 0.3, 9)
        place(me, -1.5, 0.6, SOUTH - 0.3); stand(me, t, 'smile')
        close_up(leo, t, t0, t1, side=0.4, dist=(6.6, 5.4), lens=32)
    elif n == 116:  # played for the first time.
        hide_all_but(['leo', 'me']); place(leo, 1.5, 1.0, SOUTH + 0.3); stand(leo, t, 'grin'); bounce(leo, t, 0.12, 7)
        place(me, -1.0, 0.6, SOUTH - 0.4); stand(me, t, 'smile', head=(0.15, -0.35)); point_arm(me, 1, head(leo) + Vector((0, 0, 0.5))); touch('me', 'leo')
        mid = (head(me) + head(leo)) / 2; cam_at(push(t, t0, t1, mid + Vector((1.0, 9.5, 0.4)), mid + Vector((0.8, 8.2, 0.3))), mid, lens=30, fstop=2.0)
    elif n == 121:  # Leo is six.
        hide_all_but(['leo']); place(leo, 1.5, 1.0, SOUTH - 0.2); act(leo, t, 'flex', 'starry'); bounce(leo, t, 0.1, 6)
        close_up(leo, t, t0, t1, side=-0.3, dist=(6.4, 5.4), lens=32)
    elif n == 124:  # When we play at home,
        hide_all_but(['leo', 'me']); place(leo, 1.8, -9.0, SOUTH + 0.2); stand(leo, t, 'laugh'); cover_eyes(leo, ramp(t, t0 + 0.2, 0.3))
        place(me, -0.9, -8.6, SOUTH + 0.6); stand(me, t, 'smile', arms=counting(ramp(t, t0, 0.3)))
        cam_at(push(t, t0, t1, (0.6, 4.0, 3.2), (0.5, 2.8, 3.0)), (0.4, -9, 2.6), lens=26, fstop=3)
    elif n == 129:  # he hides behind his own hands.
        hide_all_but(['leo', 'me']); place(leo, 1.8, -9.0, SOUTH + 0.2); stand(leo, t, 'laugh'); cover_eyes(leo, 1.0); bounce(leo, t, 0.06, 8)
        place(me, -0.9, -8.6, SOUTH + 0.6); stand(me, t, 'flat', arms=((0.05, 0.1), (0.05, 0.1)), head=(0.1, -0.6 * ramp(t, t0 + 0.3, 0.3)))
        close_up(leo, t, t0, t1, side=-1.6, dist=(6.6, 5.6), lens=28)
    # ================= ACT 3: the game =================
    elif n == 135:  # "One," said the statue.
        hide_all_but(['statue']); statue_on_ped(t, 'flat', arms=counting(ramp(t, t0, 0.4)), head=(0.2, 0))
        hp = head(s); cam_at(push(t, t0, t1, (PED[0] - 9, PED[1] + 20, 2.0), (PED[0] - 7, PED[1] + 17, 3.0)), hp + Vector((0, 0, -2.5)), lens=24, fstop=3)
    elif n == 139:  # The whole street ran.
        hide_all_but(['me', 'leo', 'gus', 'dad'])
        run(me, t, 4, 1, 9, -4, t0 - 0.2, t1 + 0.6, 'shock'); run(leo, t, 2, 1.5, 7, -3, t0 - 0.1, t1 + 0.7, 'laugh')
        run(gus, t, 20, 1, 27, -7, t0, t1 + 0.5, 'evil'); run(dad, t, -9, 1, -5, -9, t0, t1 + 0.6, 'smug')
        cam_at(push(t, t0, t1, (4, 22, 7), (5, 20, 6)), (6, -3, 2.5), lens=20, fstop=4)
    elif n == 143:  # "Fifty."
        hide_all_but(['statue']); statue_on_ped(t, 'flat', arms=counting(1.0), head=(0.2, 0))
        hp = head(s); cam_at(push(t, t0, t1, hp + Vector((7, 10, -2.0)), hp + Vector((6, 8.5, -1.6))), hp, lens=30, fstop=2.2)
    elif n == 144:  # Gus took the best spot,
        hide_all_but(['gus']); run(gus, t, 21, 0, GUS_HIDE[0] - 0.5, GUS_HIDE[1], t0 - 0.2, t1 - 0.1, 'evil')
        gp = gus.root.location; cam_at(push(t, t0, t1, gp + Vector((7, -3, 3.0)), gp + Vector((6, -2.5, 2.8))), gp + Vector((0, 0, 3.5)), lens=26, fstop=2.6)
    elif n == 149:  # behind the big oak.
        hide_all_but(['gus']); place(gus, *GUS_HIDE, SOUTH + 0.5); stand(gus, t, 'smug', head=(0, -0.4))
        cam_at(push(t, t0, t1, (OAK[0] - 8, 16, 2.0), (OAK[0] - 7, 14, 2.5)), (OAK[0], OAK[1], 8.0), lens=20, fstop=5)
    elif n == 153:  # Gus is twelve.
        hide_all_but(['gus']); place(gus, *GUS_HIDE, SOUTH + 0.3); stand(gus, t, 'evil', head=(0, -0.2))
        close_up(gus, t, t0, t1, side=0.6, dist=(5.4, 4.6), lens=34)
    elif n == 156:  # He always takes the best spot.
        hide_all_but(['gus']); place(gus, *GUS_HIDE, SOUTH - 0.4); act(gus, t, 'akimbo', 'smug', lean=-0.1)
        gp = gus.root.location; cam_at(push(t, t0, t1, gp + Vector((-5, 8.5, 2.6)), gp + Vector((-4.2, 7.2, 2.4))), gp + Vector((0, 0, 4.2)), lens=28, fstop=2.4)
    elif n == 162:  # I grabbed Leo
        hide_all_but(['me', 'leo']); place(me, 6, -1.5, EAST + 0.4); stand(me, t, 'determined'); point_arm(me, 0, head(leo) + Vector((0, 0, -1.4)))
        place(leo, 8.2, -2.4, WEST - 0.6); stand(leo, t, 'shock' if t > t0 + 0.2 else 'happy'); touch('me', 'leo')
        mid = (head(me) + head(leo)) / 2; cam_at(push(t, t0, t1, mid + Vector((-1.5, 7.5, 0.2)), mid + Vector((-1.2, 6.4, 0.2))), mid, lens=30, fstop=2.2)
    elif n == 165:  # and we dove into the bushes.
        hide_all_but(['me', 'leo']); d = span(t, w(167), w(167) + 0.55)
        for c, home, x0 in ((me, ME_HIDE, 7.0), (leo, LEO_HIDE, 9.0)):
            if t < w(167): run(c, t, x0 - 2, -0.5, x0, -2.5, t0 - 0.3, w(167), 'shock')
            else:
                place(c, lerp(x0, home[0], d), lerp(-2.5, home[1], d), NORTH + 0.2); stand(c, t, 'scream', arms=((2.9, 0.3), (2.9, 0.3)))
                c.root.location.z = 0.3 + 2.4 * math.sin(d * math.pi) - 1.25 * c.root.scale.x * d * d; c.root.rotation_euler = (0.5 * d, 0, NORTH + 0.2)
        bush_shake(t, pulse(t, w(167) + 0.4, w(167) + 0.8, 0.1))
        cam_at(push(t, t0, t1, (2, 9, 4.0), (3, 8, 3.8)), (11, -5, 2.2), lens=24, fstop=3)
    elif n == 171:  # "One hundred."
        hide_all_but(['statue']); k = 1 - ramp(t, w(172), 0.3); statue_on_ped(t, 'angry' if k < 0.5 else 'flat', arms=counting(k), head=(0.25, 0))
        hp = head(s); cam_at(push(t, t0, t1, hp + Vector((-3, 10, -1.5)), hp + Vector((-2, 7.5, -1.0))), hp, lens=32, fstop=2)
    elif n == 173:  # The ground started shaking.
        hide_all_but(['statue', 'me', 'leo']); statue_search(t, 'angry')
        crouch(me, *ME_HIDE, SOUTH, t, 'nervous', head=(-0.2, 0.6)); crouch(leo, *LEO_HIDE, SOUTH, t, 'shock', head=(-0.2, 0.4))
        cam_at(Vector((PED[0] - 22, 18, 4)) + shake(t, 0.25 * ramp(t, t0 + 0.3, 0.2)), (PED[0] - 4, PED[1], 10), lens=22, fstop=5)
    elif n == 177:  # Thud. Thud. Thud.
        hide_all_but(['statue']); statue_search(t, 'squint')
        bump = max(pulse(t, w(j), w(j) + 0.1, 0.04) for j in (177, 178, 179))
        sp = s.root.location; cam_at(Vector((sp.x - 7, -8, 0.8)) + shake(t, 0.35 * bump, 60), Vector((sp.x, -21, 3.5)), lens=18, fstop=5)
    elif n == 180:  # The statue walked past the oak.
        hide_all_but(['statue', 'gus']); statue_search(t, 'squint'); place(gus, *GUS_HIDE, SOUTH + 0.3); stand(gus, t, 'nervous', arms=((0.0, 0.0), (0.0, 0.0)), head=(0, 0.2 * math.sin(t * 3)))
        cam_at(push(t, t0, t1, (OAK[0] + 4, 3, 3.2), (OAK[0] + 3, 2.2, 3.4)), (OAK[0], OAK[1] - 2, 6.5), lens=22, fstop=4)
    elif n == 186:  # He walked past the bushes.
        hide_all_but(['statue', 'me', 'leo']); statue_search(t, 'squint')
        crouch(me, *ME_HIDE, SOUTH + 0.3, t, 'nervous', head=(-0.35, 0.5)); crouch(leo, *LEO_HIDE, SOUTH - 0.3, t, 'shock', head=(-0.35, -0.5))
        cam_at(push(t, t0, t1, (BUSH[0], 3.5, 2.3), (BUSH[0], 2.5, 2.4)), (BUSH[0], BUSH[1] - 6, 6.5), lens=20, fstop=5)
    elif n == 191:  # Then Leo got the hiccups. Hic.
        hide_all_but(['leo', 'me']); h = hic(t)
        crouch(leo, *LEO_HIDE, SOUTH - 0.2, t, 'shock' if h > 0.3 else 'nervous', head=(-0.25 * h, 0)); leo.root.location.z += 0.5 * h
        crouch(me, *ME_HIDE, SOUTH + 0.3, t, 'nervous')
        close_up(leo, t, t0, t1, side=0.5, dist=(6.4, 5.6), lens=32)
    elif n == 197:  # The statue stopped.
        hide_all_but(['statue']); statue_search(t, 'squint')
        hp = head(s); cam_at(push(t, t0, t1, hp + Vector((-13, 8, -9)), hp + Vector((-11.5, 7, -8.5))), hp, lens=26, fstop=3)
    elif n == 200:  # Hic. He turned around.
        hide_all_but(['statue', 'me', 'leo']); statue_search(t, 'angry'); h = hic(t)
        crouch(leo, *LEO_HIDE, SOUTH, t, 'shock'); leo.root.location.z += 0.7 * h; crouch(me, *ME_HIDE, SOUTH, t, 'scream'); bush_shake(t, h)
        cam_at(push(t, t0, t1, (BUSH[0] + 12, 12, 4.5), (BUSH[0] + 10, 11, 4.6)), (6, -12, 6), lens=20, fstop=5)
    elif n == 204:  # I put my hand over Leo's mouth.
        hide_all_but(['me', 'leo']); crouch(leo, LEO_HIDE[0] - 0.9, LEO_HIDE[1], SOUTH + 0.4, t, 'shock')
        crouch(me, ME_HIDE[0] + 0.4, ME_HIDE[1], SOUTH - 0.6, t, 'nervous', head=(0, -0.6)); touch('me', 'leo')
        k = ramp(t, w(205), 0.3); hl = head(leo); point_arm(me, 1, (head(me) + Vector((1.2, 1.5, -1.5))).lerp(hl + Vector((0, 0.5, -0.2)), k))
        mid = (head(me) + hl) / 2; cam_at(push(t, t0, t1, mid + Vector((0.6, 7.0, 0.6)), mid + Vector((0.5, 6.0, 0.5))), mid, lens=30, fstop=2)
    elif n == 211:  # Hic. It came out of his nose.
        hide_all_but(['me', 'leo']); h = hic(t); crouch(leo, LEO_HIDE[0] - 0.9, LEO_HIDE[1], SOUTH + 0.4, t, 'scream' if h > 0.3 else 'cry', head=(-0.3 * h, 0))
        leo.root.location.z += 0.45 * h; crouch(me, ME_HIDE[0] + 0.4, ME_HIDE[1], SOUTH - 0.6, t, 'shock')
        close_up(leo, t, t0, t1, side=0.2, dist=(7.0, 6.2), lens=32)
    elif n == 218:  # The statue walked straight towards us.
        hide_all_but(['statue', 'me', 'leo']); statue_search(t, 'angry')
        crouch(me, *ME_HIDE, NORTH, t, 'scream'); crouch(leo, *LEO_HIDE, NORTH, t, 'shock')
        hp = head(s); cam_at(push(t, t0, t1, (BUSH[0] - 1, -2.0, 3.4), (BUSH[0] - 1, -2.6, 3.0)), hp + Vector((0, 0, -3)), lens=20, fstop=5)
    elif n == 224:  # Gus saw it too.
        hide_all_but(['gus']); place(gus, *GUS_HIDE, SOUTH + 1.2); stand(gus, t, 'shock', head=(-0.1, 0.6))
        close_up(gus, t, t0, t1, side=-0.4, dist=(5.0, 4.4), lens=34)
    elif n == 228:  # He jumped out from behind the oak
        hide_all_but(['gus']); gus_path(t, 'scream')
        cam_at(push(t, t0, t1, (OAK[0] - 4, 3.5, 3.2), (OAK[0] - 6, 3.0, 3.2)), gus.root.location + Vector((0, 0, 3.5)), lens=26, fstop=3)
    elif n == 235:  # and ran.
        hide_all_but(['gus']); gus_path(t, 'scream')
        gp = gus.root.location; cam_at(gp + Vector((-7, 4, 3.0)), gp + Vector((0, 0, 3.4)), lens=26, fstop=3)
    elif n == 237:  # He pushed past us so hard
        hide_all_but(['gus', 'me', 'leo']); gus_path(t, 'angry')
        hit = ramp(t, w(238) + 0.15, 0.15)
        crouch(me, ME_HIDE[0] - 1.8 * hit, ME_HIDE[1], NORTH - 0.6 * hit, t, 'shock'); me.root.rotation_euler = (0, -0.5 * hit, NORTH - 0.6 * hit)
        crouch(leo, LEO_HIDE[0], LEO_HIDE[1] - 1.0 * hit, NORTH, t, 'scream'); leo.root.rotation_euler = (-0.4 * hit, 0, NORTH)
        bush_shake(t, hit * (1 - ramp(t, w(238) + 0.6, 0.3)))
        cam_at(push(t, t0, t1, (BUSH[0] + 4, 5.5, 3.6), (BUSH[0] + 3, 4.5, 3.4)), (BUSH[0] - 0.5, -5.5, 2.4), lens=24, fstop=3)
    elif n == 244:  # that Leo fell out of the bushes.
        hide_all_but(['leo', 'statue']); statue_search(t)
        f = ease_out(span(t, t0, t0 + 0.7)); bush_shake(t, 1 - f)
        if f < 1:
            place(leo, BUSH[0], lerp(LEO_HIDE[1], LEO_FALL[1], f), SOUTH); stand(leo, t, 'scream', arms=((2.5, 0.6), (2.5, 0.6)))
            leo.root.rotation_euler = (math.pi / 2 * f, 0, SOUTH); leo.root.location.z = 0.3 + 1.2 * math.sin(f * math.pi) + (0.5 * leo.root.scale.x - 0.25) * f
        else: lie(leo, *LEO_FALL, SOUTH, t, 'shock', arms=((0.6, 0.6), (0.6, 0.6)))
        cam_at(push(t, t0, t1, (BUSH[0] + 4, -16.5, 3.0), (BUSH[0] + 3.5, -15.5, 2.8)), (BUSH[0], -9.5, 1.4), lens=24, fstop=3)
    elif n == 250:  # Right at the statue's feet.
        hide_all_but(['leo', 'statue']); statue_search(t, 'flat'); lie(leo, *LEO_FALL, SOUTH, t, 'shock', arms=((0.6, 0.6), (0.6, 0.6)))
        cam_at(push(t, t0, t1, (ST_FINAL[0] + 7, -6, 12), (ST_FINAL[0] + 6, -6.5, 13)), (ST_FINAL[0], -13, 1.5), lens=22, fstop=5)
    elif n == 255:  # Leo looked up.
        hide_all_but(['leo', 'statue']); statue_search(t, 'flat'); lie(leo, *LEO_FALL, SOUTH, t, 'shock', arms=((0.6, 0.6), (0.6, 0.6)))
        hl = head(leo); cam_at(push(t, t0, t1, hl + Vector((0.6, 1.5, 4.5)), hl + Vector((0.5, 1.2, 3.8))), hl, lens=32, fstop=2)
    elif n == 258:  # The statue looked down.
        hide_all_but(['leo', 'statue']); place(s, *ST_FINAL, SOUTH); stand(s, t, 'flat', head=(lerp(0.2, 0.55, ramp(t, t0, 0.5)), 0), breath=False)
        lie(leo, *LEO_FALL, SOUTH, t, 'shock', arms=((0.6, 0.6), (0.6, 0.6)))
        hp = head(s); cam_at(push(t, t0, t1, (ST_FINAL[0] + 0.5, LEO_FALL[1] - 1.5, 1.2), (ST_FINAL[0] + 0.5, LEO_FALL[1] - 2.2, 1.2)), hp, lens=24, fstop=4)
    elif n == 262:  # His huge stone hand came down,
        hide_all_but(['leo', 'statue']); place(s, *ST_FINAL, SOUTH); stand(s, t, 'flat', head=(0.55, 0), lean=0.15 * ramp(t, t0, 1.0), breath=False)
        lie(leo, *LEO_FALL, SOUTH, t, 'scream', arms=((1.2, 0.4), (1.2, 0.4))); hl = head(leo)
        point_arm(s, 1, (hl + Vector((1.5, -2, 14))).lerp(hl + Vector((0.3, -0.6, 5.0)), sm(span(t, t0, w(268) + 0.5))))
        cam_at(push(t, t0, t1, (ST_FINAL[0] + 19, -6, 5.0), (ST_FINAL[0] + 17, -6.5, 5.2)), (ST_FINAL[0], -17, 7.0), lens=22, fstop=5)
    elif n == 268:  # slowly.
        hide_all_but(['leo', 'statue']); place(s, *ST_FINAL, SOUTH); stand(s, t, 'flat', head=(0.55, 0), lean=0.15, breath=False)
        lie(leo, *LEO_FALL, SOUTH, t, 'cry', arms=((1.3, 0.3), (1.3, 0.3))); hl = head(leo)
        point_arm(s, 1, (hl + Vector((1.5, -2, 14))).lerp(hl + Vector((0.3, -0.6, 4.2)), sm(span(t, w(262), w(268) + 0.6))))
        cam_at(push(t, t0, t1, hl + Vector((-1.2, 1.2, 3.8)), hl + Vector((-1.0, 1.0, 3.3))), hl + Vector((0, -0.4, 0.3)), lens=28, fstop=2.4)
    elif n == 269:  # I could have run.
        hide_all_but(['me']); crouch(me, *ME_HIDE, SOUTH + 0.5, t, 'nervous', head=(0, 0.7 * ramp(t, t0 + 0.2, 0.4)))
        close_up(me, t, t0, t1, side=0.8, dist=(5.2, 4.5), lens=34)
    elif n == 273:  # Gus did.
        hide_all_but(['gus', 'me']); gus_path(t, 'scream'); crouch(me, *ME_HIDE, SOUTH + 0.5, t, 'nervous', head=(0, 0.7))
        hm = head(me); cam_at(push(t, t0, t1, hm + Vector((0.4, -1.8, 1.6)), hm + Vector((0.3, -1.6, 1.5))), (8, gus_y(t), 3.0), lens=40, fstop=4)
    elif n == 275:  # But I jumped out
        hide_all_but(['me', 'statue', 'leo']); place(s, *ST_FINAL, SOUTH); stand(s, t, 'flat', head=(0.55, 0), lean=0.15, breath=False)
        point_arm(s, 1, head(leo) + Vector((0.3, -0.6, 4.2))); lie(leo, *LEO_FALL, SOUTH, t, 'cry', arms=((1.3, 0.3), (1.3, 0.3)))
        j = ease_out(span(t, w(277), w(277) + 0.5))
        place(me, lerp(ME_HIDE[0], ME_FRONT[0], j), lerp(ME_HIDE[1], ME_FRONT[1], j), NORTH); stand(me, t, 'determined', arms=((2.7 * (1 - j), 0.4), (2.7 * (1 - j), 0.4)))
        me.root.location.z = 0.3 + 3.2 * math.sin(j * math.pi) - (1.25 * me.root.scale.x * (1 - j) if t < w(277) else 0); bush_shake(t, pulse(t, w(277), w(277) + 0.3, 0.1)); touch('me', 'leo')
        cam_at(push(t, t0, t1, (BUSH[0] + 16, -11.5, 5.0), (BUSH[0] + 15, -11.5, 4.8)), (BUSH[0], -11.5, 2.6), lens=18, fstop=5)
    elif n == 280:  # and stood in front of my brother.
        hide_all_but(['me', 'statue', 'leo']); place(s, *ST_FINAL, SOUTH); stand(s, t, 'squint', head=(0.55, 0), lean=0.15, breath=False)
        point_arm(s, 1, head(leo) + Vector((0.3, -0.6, 4.2))); lie(leo, *LEO_FALL, SOUTH, t, 'cry', arms=((1.3, 0.3), (1.3, 0.3)))
        place(me, *ME_FRONT, NORTH); act(me, t, 'flex', 'determined', k=ramp(t, t0, 0.25))
        cam_at(push(t, t0, t1, (ST_FINAL[0] - 13, -9.5, 4.0), (ST_FINAL[0] - 12, -10, 4.2)), (ST_FINAL[0], -14, 4.5), lens=22, fstop=5)
    elif n == 286:  # "Find me instead," I said.
        hide_all_but(['me', 'statue']); place(s, *ST_FINAL, SOUTH); stand(s, t, 'squint', head=(0.55, 0), lean=0.15, breath=False)
        place(me, *ME_FRONT, NORTH + 0.9); act(me, t, 'flex', 'determined'); me.neck.rotation_euler = (0.4, 0, 0)
        close_up(me, t, t0, t1, side=0.6, dist=(5.0, 4.2), up=-0.6, lens=32)
    elif n == 291:  # The statue pointed at me.
        hide_all_but(['me', 'statue']); place(s, *ST_FINAL, SOUTH); stand(s, t, 'angry', head=(0.55, 0), lean=0.1, breath=False)
        place(me, *ME_FRONT, NORTH); act(me, t, 'flex', 'determined')
        point_arm(s, 1, (head(me) + Vector((0.5, 0, 4))).lerp(head(me), ramp(t, w(293), 0.3)))
        cam_at(push(t, t0, t1, (ME_FRONT[0] + 2.2, ME_FRONT[1] + 3.5, 2.6), (ME_FRONT[0] + 1.8, ME_FRONT[1] + 3.0, 2.4)), head(s) + Vector((0, 0, -3)), lens=22, fstop=4)
    elif n in (296, 300):  # I closed my eyes. I waited to turn to stone.
        hide_all_but(['me']); place(me, *ME_FRONT, NORTH + 0.9); act(me, t, 'flex', 'squint'); me.neck.rotation_euler = (0.25, 0, 0)
        if n == 300: me.root.location += shake(t, 0.03, 40)
        close_up(me, t, t0, t1, side=-0.6 if n == 296 else 0.9, dist=(5.0, 4.0) if n == 296 else (4.4, 3.4), up=-0.4, lens=34)
    elif n == 306:  # Nothing happened.
        hide_all_but(['me', 'statue', 'leo']); place(s, *ST_FINAL, SOUTH); stand(s, t, 'flat', head=(0.45, 0), lean=0.1, breath=False)
        place(me, *ME_FRONT, NORTH); act(me, t, 'flex', 'squint'); lie(leo, *LEO_FALL, SOUTH, t, 'nervous', up=0.5)
        point_arm(s, 1, head(me))
        cam_at(push(t, t0, t1, (ST_FINAL[0] + 15, -4, 5.5), (ST_FINAL[0] + 14, -4.5, 5.6)), (ST_FINAL[0], -14, 5.0), lens=22, fstop=5)
    elif n == 308:  # I opened one eye.
        hide_all_but(['me']); place(me, *ME_FRONT, NORTH + 0.9); act(me, t, 'flex', 'wink' if t > w(310) else 'squint')
        close_up(me, t, t0, t1, side=0.3, dist=(4.6, 3.8), up=-0.4, lens=34)
    elif n == 312:  # The statue was pointing past me.
        hide_all_but(['me', 'statue', 'gus']); gus_path(t, 'scream'); place(s, *ST_FINAL, SOUTH); stand(s, t, 'angry', head=(0.3, 0.1), breath=False)
        place(me, *ME_FRONT, NORTH + 2.6 * ramp(t, t0 + 0.4, 0.5)); stand(me, t, 'shock', head=(0, 0))
        point_arm(s, 1, (8, gus_y(t), 3.5))
        tp = tip(s, 1); gp = Vector((8, gus_y(t), 3.5)); cam_at(push(t, t0, t1, tp + Vector((3, -2, 2)), tp + (gp - tp) * 0.25 + Vector((3, 0, 1))), gp, lens=26, fstop=6)
    elif n == 318:  # At Gus.
        hide_all_but(['gus']); gus_path(t, 'shock'); gus.neck.rotation_euler = (0, 0, 2.0)
        gp = gus.root.location; cam_at(push(t, t0, t1, gp + Vector((-4.5, -7.5, 3.6)), gp + Vector((-4.0, -6.4, 3.5))), gp + Vector((0, 0, 4.0)), lens=30, fstop=2.4)
    elif n == 320:  # Gus froze in the middle of the street.
        hide_all_but(['gus']); gus_path(t, 'shock'); gus.neck.rotation_euler = (0, 0, 1.2)
        gp = gus.root.location; cam_at(push(t, t0, t1, gp + Vector((16, 14, 5)), gp + Vector((14, 12, 5))), gp + Vector((0, 0, 3)), lens=24, fstop=5)
    elif n == 328:  # Gray crawled up his legs.
        hide_all_but(['gus']); gus_path(t, 'shock'); gus.neck.rotation_euler = (0, 0, 1.2); stone(gus, k_gus(t))
        gp = gus.root.location; cam_at(push(t, t0, t1, gp + Vector((3.5, 6.0, 1.0)), gp + Vector((3.0, 5.0, 2.2))), gp + Vector((0, 0, lerp(1.2, 2.6, u))), lens=30, fstop=2.4)
    elif n == 333:  # Up his arms.
        hide_all_but(['gus']); gus_path(t, 'shock'); gus.neck.rotation_euler = (0, 0, 1.2); stone(gus, k_gus(t))
        gp = gus.root.location; cam_at(push(t, t0, t1, gp + Vector((-4.0, 5.5, 3.5)), gp + Vector((-3.5, 4.8, 3.8))), gp + Vector((0, 0, 3.4)), lens=30, fstop=2.4)
    elif n in (336, 342):  # All the way to his very surprised face. Stone.
        hide_all_but(['gus']); gus_path(t, 'shock'); gus.neck.rotation_euler = (0, 0, 1.2); stone(gus, k_gus(t))
        hp = head(gus); fwd = Vector((math.sin(-gus.root.rotation_euler.z - 1.2), math.cos(-gus.root.rotation_euler.z - 1.2), 0))
        d0, d1 = ((5.0, 4.2) if n == 336 else (3.8, 3.0)); cam_at(push(t, t0, t1, hp + fwd * d0 + Vector((0, 0, -0.2)), hp + fwd * d1 + Vector((0, 0, -0.1))), hp + Vector((0, 0, -0.3)), lens=34, fstop=1.8)
    # ================= ACT 4: the truth =================
    elif n == 345:  # Then the statue knelt down
        hide_all_but(['statue', 'me', 'leo']); k = ease_out(span(t, w(348), w(348) + 0.6))
        place(s, *ST_FINAL, SOUTH, z=0.3 - 3.1 * s.root.scale.x / 3.2 * 1.5 * k); stand(s, t, 'flat', head=(0.3 + 0.2 * k, 0), lean=0.3 * k, breath=False)
        s.legs[0].rotation_euler = (-1.4 * k, 0, 0); s.legs[1].rotation_euler = (-1.4 * k, 0, 0)
        place(me, *ME_FRONT, NORTH); stand(me, t, 'shock', head=(-0.3, 0)); lie(leo, *LEO_FALL, SOUTH, t, 'nervous', up=0.6)
        cam_at(push(t, t0, t1, (ST_FINAL[0] + 15, -12, 4), (ST_FINAL[0] + 14, -12.5, 4)) + shake(t, 0.25 * pulse(t, w(348) + 0.5, w(348) + 0.7, 0.05)), (ST_FINAL[0], -15.5, 5.5), lens=22, fstop=5)
    elif n in (350, 352):  # and whispered. "I never turn anyone to stone
        hide_all_but(['statue', 'me']); place(s, *ST_FINAL, SOUTH, z=0.3 - 4.65); stand(s, t, 'smile' if n == 352 else 'flat', head=(0.5, 0), lean=0.3, breath=False)
        s.legs[0].rotation_euler = (-1.4, 0, 0); s.legs[1].rotation_euler = (-1.4, 0, 0)
        place(me, *ME_FRONT, NORTH); stand(me, t, 'shock', head=(-0.4, 0))
        hp = head(s)
        if n == 350: cam_at(push(t, t0, t1, head(me) + Vector((2.0, 2.4, 0.8)), head(me) + Vector((1.8, 2.0, 0.9))), hp, lens=26, fstop=3)
        else: cam_at(push(t, t0, t1, hp + Vector((2.5, 9.0, -1.8)), hp + Vector((2.2, 7.6, -1.4))), hp, lens=30, fstop=2.4)
    elif n == 358:  # for being found."
        hide_all_but(['me']); place(me, *ME_FRONT, NORTH + 0.9); stand(me, t, 'nervous', head=(-0.35, 0))
        close_up(me, t, t0, t1, side=-0.7, dist=(5.0, 4.4), up=-0.4, lens=34)
    elif n == 361:  # "Only for running away
        hide_all_but(['gus']); gus_path(t, 'shock'); gus.neck.rotation_euler = (0, 0, 1.2); stone(gus, 1.0)
        gp = gus.root.location; cam_at(push(t, t0, t1, (ST_FINAL[0], -12, 9), (ST_FINAL[0] - 0.5, -9, 8)), gp + Vector((0, 0, 3)), lens=50, fstop=6)
    elif n == 365:  # and leaving someone behind."
        hide_all_but(['me', 'leo']); lie(leo, *LEO_FALL, SOUTH, t, 'sad', up=0.7, arms=((1.0, 0.3), (1.0, 0.3)))
        place(me, *ME_FRONT, NORTH + 2.9 * ramp(t, t0 + 0.2, 0.5)); stand(me, t, 'sad')
        mid = (head(me) + head(leo)) / 2; cam_at(push(t, t0, t1, mid + Vector((7, 1.0, 1.4)), mid + Vector((6, 0.8, 1.2))), mid, lens=28, fstop=2.4)
    elif n == 369:  # I looked at the stone people.
        hide_all_but(['me', 'dale', 'price', 'mail']); stones_bg(t); place(me, -6, -2, WEST + 0.5); stand(me, t, 'sad', head=(0, 0.3 * math.sin(t * 2)))
        cam_at(push(t, t0, t1, (-2.5, 3.5, 4.6), (-3.5, 3.0, 4.6)), (-25, -3, 3.5), lens=20, fstop=5)
    elif n == 375:  # Every one of them had run.
        hide_all_but(['dale']); stones_bg(t, ('dale',))
        close_up(dale, t, t0, t1, side=-1.4, dist=(6.0, 5.0), lens=30)
    elif n == 381:  # Every one of them had left someone.
        hide_all_but(['price']); stones_bg(t, ('price',))
        DOG.location = (CAN[0], CAN[1], 1.9); DOG.rotation_euler = (0, 0, WEST - 0.3); DOGHEAD.rotation_euler = (0.35, 0, 0)
        toss(LID, 99, 0, (CAN[0] + 3.4, CAN[1] + 3.0, 0.45), (0, 0, 0), floor=0.45, spin=(0, 0, 0))
        cam_at(Vector((PRICE_STONE[0] - 4, 8, 4.2)).lerp(Vector((CAN[0] - 3, 8, 4.4)), sm(u)), Vector((PRICE_STONE[0], PRICE_STONE[1], 4)).lerp(Vector((CAN[0], CAN[1], 3.6)), sm(u)), lens=30, fstop=2.6)
    elif n == 388:  # And my dad, still standing on the lawn,
        hide_all_but(['dad']); dad_monument(t, 'flat')
        cam_at(push(t, t0, t1, (DAD_SPOT[0] - 8, 9, 2.5), (DAD_SPOT[0] - 7, 7.5, 2.8)), (DAD_SPOT[0], DAD_SPOT[1], 5.0), lens=22, fstop=4)
    elif n == 396:  # had never run from anything.
        hide_all_but(['dad']); dad_monument(t, 'wink' if t > w(398) else 'flat')
        close_up(dad, t, t0, t1, side=0.9, dist=(5.0, 4.2), up=-0.5, lens=34)
    elif n in (401, 406):  # The statue touched Mr. Dale. He woke up.
        hide_all_but(['statue', 'dale']); stones_bg(t, ('dale',))
        if n == 406:
            wk = ramp(t, w(406), 0.4); place(dale, *DALE_STONE, WEST + 0.3 - 0.6 * ramp(t, w(407), 0.4)); stand(dale, t, 'shock' if t < w(407) + 0.2 else 'happy', head=(-0.2, 0))
        place(s, DALE_STONE[0] + 4, DALE_STONE[1] - 13, SOUTH + 0.5); stand(s, t, 'smile', head=(0.45, 0), lean=0.1, breath=False)
        point_arm(s, 1, head(dale) + Vector((0, 0, 0.7)).lerp(Vector((0, 0, 4)), 1 - ramp(t, w(403), 0.3)) if n == 401 else head(dale) + Vector((0, 0, 0.8)))
        dp = head(dale); cam_at(push(t, t0, t1, dp + Vector((-6.5, 6.5, 1.8)), dp + Vector((-5.5, 5.5, 1.7))), dp + Vector((0.5, -1.0, 1.0)), lens=26, fstop=2.6)
    elif n in (409, 413):  # He touched Mrs. Price. She woke up and hugged her dog.
        hide_all_but(['statue', 'price']); stones_bg(t, ('price',)); s_x, s_y = PRICE_STONE[0] + 3, PRICE_STONE[1] - 14
        place(s, s_x, s_y, SOUTH + 0.3); stand(s, t, 'smile', head=(0.45, 0), lean=0.1, breath=False)
        if n == 409:
            point_arm(s, 1, head(price) + Vector((0, 0, 0.7)).lerp(Vector((0, 0, 4)), 1 - ramp(t, w(410), 0.3)))
            DOG.location = (CAN[0], CAN[1], 1.9); DOG.rotation_euler = (0, 0, WEST - 0.3)
        else:
            hg = ramp(t, w(417), 0.3); place(price, *PRICE_STONE, WEST - 0.2 - 0.9 * hg); stand(price, t, 'happy' if t > w(414) + 0.1 else 'shock', arms=((1.5 * hg, 0.1), (1.5 * hg, 0.1)))
            bpy.context.view_layer.update(); chest = price.torso_p.matrix_world @ Vector((0, 1.3, 1.3))
            dj = span(t, w(414), w(417)); DOG.location = Vector((CAN[0], CAN[1], 1.9)).lerp(chest + Vector((0, 0, -0.9)), sm(dj)) + Vector((0, 0, 2.5 * math.sin(dj * math.pi)))
            DOG.rotation_euler = (0, 0, WEST); DOGTAIL.rotation_euler = (-0.6, 0.6 * math.sin(t * 20), 0)
            toss(LID, 99, 0, (CAN[0] + 3.4, CAN[1] + 3.0, 0.45), (0, 0, 0), floor=0.45, spin=(0, 0, 0))
        pp = head(price); cam_at(push(t, t0, t1, pp + Vector((-5.5, 7.0, 0.9)), pp + Vector((-4.7, 6.0, 0.9))), pp + Vector((0.5, -0.5, -0.8)), lens=26, fstop=2.6)
    elif n == 420:  # Then he walked back to his spot in the park.
        hide_all_but(['statue']); walk(s, t, 40, -21, 80, -21, t0 - 0.5, t1 + 2.5, 'smile', speed_phase=0.75, swing=0.5)
        cam_at(push(t, t0, t1, (30, 6, 4), (32, 6, 4.5)), (60, -16, 9), lens=26, fstop=6)
    elif n == 430:  # Leo held my hand the whole way home.
        hide_all_but(['me', 'leo']); walk(me, t, -1.2, -2, -1.2, -16, t0 - 0.5, t1 + 1.5, 'smile'); walk(leo, t, 1.0, -2, 1.0, -16, t0 - 0.5, t1 + 1.5, 'happy')
        me.arms[0].rotation_euler = (0.1, 0.35, 0); leo.arms[1].rotation_euler = (0.1, -0.55, 0); touch('me', 'leo')
        mp = (me.root.location + leo.root.location) / 2; cam_at(push(t, t0, t1, mp + Vector((2.5, 10, 4.0)), mp + Vector((2.0, 8.5, 3.6))), mp + Vector((0, 0, 2.6)), lens=28, fstop=3)
    elif n == 438:  # He still had the hiccups.
        hide_all_but(['me', 'leo']); h = hic(t)
        place(me, -1.2, -14, NORTH + 0.4); stand(me, t, 'flat', head=(0.3, -0.5)); place(leo, 1.0, -14, NORTH - 0.6); stand(leo, t, 'shock' if h > 0.3 else 'happy')
        leo.root.location.z += 0.8 * h; touch('me', 'leo')
        mid = (head(me) + head(leo)) / 2; cam_at(push(t, t0, t1, mid + Vector((1.0, -8.0, 0.5)), mid + Vector((0.8, -6.8, 0.4))), mid, lens=28, fstop=2.4)
    # ================= ending: two statues =================
    elif n in (443, 450, 452, 458, 461):
        hide_all_but(['statue', 'gus']); PED2.location = (GUS_PED[0], GUS_PED[1], 0); stone(gus, 1.0)
        place(gus, GUS_PED[0], GUS_PED[1], SOUTH, z=0.3 + 2.35)
        cnt = 1.0 if n in (450, 452) else (1 - ramp(t, t0, 0.3) if n == 458 else 0.0)
        statue_on_ped(t, 'smile', arms=counting(1.0 if n == 450 else 0.0) if n != 461 else ((0.05, 0.1), (0.05, 0.1)), head=(0.15, 0))
        stand(gus, t, 'nervous' if n >= 458 else 'flat', head=(0.12 * math.sin(t * 22) if n == 452 else 0.0, 0.3 if n == 461 else 0), breath=False); cover_eyes(gus, cnt)
        if n == 461: point_arm(s, 0, head(gus) + Vector((0, 0, 1.2 - 0.6 * pulse(t, t0 + 0.3, t0 + 0.6, 0.12))))
        if n == 443:
            cam_at((MID + Vector((0, 26, 6))).lerp(MID + Vector((-1, 40, 7)), ease_out(u)), MID + Vector((0, 0, 8.5)), lens=24, fstop=8)
        elif n == 452:
            close_up(gus, t, t0, t1, side=0.5, dist=(5.4, 4.6), lens=34)
        elif n == 461:
            cam_at(push(t, t0, t1, MID + Vector((-1, 30, 6)), MID + Vector((0, 36, 7))), MID + Vector((0, 0, 8.5)), lens=24, fstop=8)
        else:
            hp = head(gus); cam_at(push(t, t0, t1, hp + Vector((-4, 8.5, 0.0)), hp + Vector((-3.4, 7.2, 0.0))), hp + Vector((2.5, 0, 1.0)), lens=30, fstop=3)
