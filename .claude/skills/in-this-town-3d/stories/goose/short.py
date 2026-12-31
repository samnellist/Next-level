# "In this town, a giant plays Duck Duck Goose every Saturday." (01.12.2026, built on statue: an enforcer, a rule you can see,
#  a little sister at stake, Gus betrays, I sacrifice, the rule flips, the ending calls back line 1)
CAST = {
    'me': dict(top='tee', top_fab=fab_flat((0.12, 0.45, 0.95), 0.015, 61), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
               shoes='white', hair='horseshoe', hair_rgb=(0.3, 0.14, 0.05), hat='cap', hat_rgb=(0.9, 0.08, 0.06), face='determined', seed=61, skin='light'),
    'bea': dict(top='tee', top_fab=fab_flat((0.98, 0.82, 0.12), 0.015, 65), sleeve='short', pants='track', stripe=(0.1, 0.4, 0.9),
                pants_fab=fab_flat((0.85, 0.85, 0.88), 0.03, 66), shoes='white', hat='beanie', hat_rgb=(0.95, 0.35, 0.6), face='laugh', seed=65, skin='light'),
    'gus': dict(top='tank', top_fab=fab_flat((0.06, 0.06, 0.07), 0.02, 63), trim=(0.9, 0.9, 0.9), under=(0.95, 0.95, 0.95), sleeve='none', pants='track',
                stripe=(0.95, 0.85, 0.1), pants_fab=fab_flat((0.1, 0.1, 0.12), 0.03, 64), shoes='black', hair='messy', hair_rgb=(0.06, 0.045, 0.035),
                face='evil', seed=63, skin='tan'),
    'dad': dict(top='shirt', top_fab=fab_tile('plaid_red', None, 2.2), sleeve='long', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                shoes='brown', hair='horseshoe', hair_rgb=(0.3, 0.14, 0.05), glasses=True, glasses_rgb=(0.05, 0.05, 0.05), face='smug', seed=67, skin='light'),
    'giant': dict(top='sweater', top_fab=fab_knit((0.12, 0.42, 0.2), (0.92, 0.88, 0.78), (0.75, 0.12, 0.1)), rib=(0.1, 0.32, 0.16), sleeve='long',
                  pants='jeans', pants_fab=fab_tile('denim', (0.75, 0.8, 0.95), 2.6), shoes='brown', hair='horseshoe', hair_rgb=(0.75, 0.25, 0.04),
                  face='grin', seed=97, skin='tan'),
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
SCALE = {'me': 0.78, 'bea': 0.6, 'gus': 0.92, 'kim': 0.85, 'giant': 3.0}
MUSIC = 'tense'
SW = [0, 4, 9, 11, 15, 23, 31, 32, 33, 34, 40, 44, 49, 58, 65, 67, 72, 73, 79, 83, 84, 91, 94, 95, 101, 107, 113, 121, 124, 126,
      129, 133, 136, 139, 145, 150, 153, 159, 164, 167, 170, 171, 179, 180, 185, 188, 196, 202, 207, 212, 216, 218, 223, 228, 233,
      237, 238, 240, 245, 253, 257, 261, 267, 271, 275, 279, 280, 282, 284, 289, 292, 295, 301, 303, 308, 309, 310, 312, 316, 326,
      331, 337, 343, 346, 349, 356, 362, 365, 367, 374, 377, 381, 389, 393, 402, 406, 411, 419, 420, 430, 432, 434, 436, 437, 443,
      450, 454, 459, 467]
SHOTS = [0.0] + [w(i) for i in SW[1:]]
SOUNDS = [
    (w(4), 'boing', -8), (w(6), 'pop', -12), (w(7), 'pop', -12), (w(8), 'ding', -10), (w(31) + 0.05, 'thud', -10), (w(32) + 0.05, 'thud', -10),
    (w(33) + 0.05, 'thud', -10), (w(37), 'sting', -12), (w(39), 'whoosh', -8), (w(46) + 0.12, 'honk', -4), (w(54), 'thud', -8),
    (w(67) + 0.3, 'thud', -6), (w_end(72) + 0.02, 'honk', -4), (w(80) + 0.12, 'thud', -4), (w(80) + 0.15, 'boing', -10), (w_end(83) + 0.02, 'honk', -4),
    (w(91), 'ding', -10), (w_end(94) + 0.02, 'honk', -4), (w(124), 'ding', -8), (w(127), 'pop', -8), (w(131) + 0.1, 'thud', -4), (w(133), 'boing', -6),
    (w(144), 'ding', -12), (w(161), 'honk', -10), (w(169), 'thud', 0), (w(170) + 0.08, 'thud', -8), (w(172) + 0.3, 'thud', -4), (w(179) + 0.08, 'thud', -8),
    (w(182), 'sting', -12), (w(204), 'riser', -12), (w(209), 'record_scratch', -10), (w(220), 'whoosh', -10), (w(237), 'sting', -6),
    (w(239), 'whoosh', -6), (w(242), 'thud', -6), (w(246), 'thud', -4), (w(258), 'whoosh', -8), (w(272), 'whoosh', -8), (w(275) + 0.15, 'thud', -10),
    (w(279), 'record_scratch', -8), (w(283), 'gasp', -6), (w(292), 'ding', -10), (w(301), 'whoosh', -8), (w(308), 'honk', -2), (w(309), 'pop', -8),
    (w(310), 'pop', -6), (w(312) + 0.1, 'honk', -8), (w(339), 'thud', -10), (w(343), 'ding', -8), (w(351), 'man_laugh', -10), (w(360), 'honk', -8),
    (w(362), 'honk', -10), (w(366), 'honk', -8), (w(369), 'whoosh', -10), (w(374), 'whoosh', -6), (w(377) - 0.05, 'thud', 0), (w(383), 'pop', -10),
    (w(391), 'cheer', -12), (w(404), 'ding', -10), (w(406), 'whoosh_hat', -10), (w(413), 'boing', -8), (w(419), 'honk', 0),
    (w(420) + 0.3, 'pop', -10), (w(420) + 0.65, 'pop', -10), (w(420) + 1.0, 'pop', -10), (w(420) + 1.35, 'pop', -10), (w(430) + 0.12, 'pop', -8),
    (w(432) + 0.12, 'pop', -8), (w(434) + 0.12, 'pop', -8), (w(436) + 0.12, 'pop', -6), (w(436) + 0.3, 'kid_laugh', -12), (w(450), 'honk', -4),
    (w(456) + 0.15, 'thud', -10), (w(467), 'honk', -2), (w(467) + 0.25, 'thud', -6),
]

# ---------- the wider world ----------
box('ground2', (600, 400, 1), (0, 265.6, -0.5), grass, 0)
for _i, _x in enumerate(range(-80, 130, 14)): inst(oak, ko, lo_, _x + rng.uniform(-3, 3), 84 + rng.uniform(-6, 6), rng.uniform(0, 6.28), rng.uniform(0.8, 1.1))

# ---------- the circle ----------
CC = Vector((15.0, 22.0))     # middle of the circle, on the road
RS = 7.5                      # where everyone sits (facing the middle)
RB = 10.4                     # where the goose runs (outside the sitters)
RG = 14.5                     # where the giant runs (his legs stay clear of the goose's track)
NS = 16
SPOT = {'gus': 0, 'bea': 1, 'dad': 4, 'kim': 6, 'otto': 13, 'me': 14}
GSPOT = [15, 2, 3, 5, 7, 8, 9, 10, 11, 12]          # ten geese sit here (GE[1..10]); Kim's goose (GE[0]) takes spot 6
GNUDGE = {2: 0.06, 3: -0.06, 7: 0.06, 12: -0.07}      # geese beside a person sit a little away from them
WHITE = (1.25, 1.25, 1.27)


def ang(j): return math.pi / 2 + j * 2 * math.pi / NS
def ring(a, r): return CC + Vector((math.cos(a), math.sin(a))) * r
def spot(j, r=RS): return ring(ang(j), r)
def inward(j): a = ang(j); return yaw_to(-math.cos(a), -math.sin(a))
def tangent_yaw(a, d=1): return yaw_to(-math.sin(a) * d, math.cos(a) * d)


# ---------- props ----------
_gw = flat('goosew', (0.95, 0.95, 0.93), 0.6); _go = flat('gooseo', (1.0, 0.48, 0.04), 0.45); _gk = flat('goosek', (0.02, 0.02, 0.02), 0.3)
_capr = flat('mecap', (0.9, 0.08, 0.06), 0.5)


def goose(name, cap=False):
    """A blocky white goose, about half a grown-up tall. Faces +y; nk bends the neck (negative = forward), wings flap."""
    e = empty(name, (0, -400, 0))
    box(name + 'b', (1.1, 1.7, 0.95), (0, 0, 1.15), _gw, 0.35, e)
    box(name + 't', (0.7, 0.5, 0.45), (0, -0.95, 1.45), _gw, 0.15, e)
    wl = empty(name + 'wl', (-0.58, 0.05, 1.5), e); box(name + 'wlb', (0.18, 1.3, 0.7), (0, -0.25, -0.15), _gw, 0.08, wl)
    wr = empty(name + 'wr', (0.58, 0.05, 1.5), e); box(name + 'wrb', (0.18, 1.3, 0.7), (0, -0.25, -0.15), _gw, 0.08, wr)
    nk = empty(name + 'nk', (0, 0.6, 1.45), e)
    box(name + 'n', (0.4, 0.4, 1.25), (0, 0.05, 0.6), _gw, 0.12, nk)
    hd = empty(name + 'hd', (0, 0.12, 1.35), nk)
    box(name + 'h', (0.58, 0.8, 0.55), (0, 0.05, 0), _gw, 0.18, hd)
    box(name + 'k', (0.34, 0.62, 0.24), (0, 0.7, -0.08), _go, 0.07, hd)
    for s in (-1, 1):
        box(name + f'e{s}', (0.06, 0.16, 0.16), (s * 0.3, 0.2, 0.08), _gk, 0.03, hd)
        box(name + f'l{s}', (0.18, 0.18, 0.75), (s * 0.25, 0.05, 0.38), _go, 0.04, e)
        box(name + f'f{s}', (0.42, 0.55, 0.08), (s * 0.25, 0.2, 0.04), _go, 0.03, e)
    if cap:
        box(name + 'cap', (0.66, 0.78, 0.2), (0, -0.02, 0.33), _capr, 0.08, hd); box(name + 'capb', (0.6, 0.4, 0.06), (0, 0.5, 0.25), _capr, 0.03, hd)
    return dict(root=e, wl=wl, wr=wr, nk=nk, hd=hd)


GE = [goose(f'goose{_j}') for _j in range(11)]     # GE[0] Kim, GE[1] Dale, GE[2] Price, GE[3] mailman, GE[4..10] earlier games
MEG = goose('megoose', cap=True)                    # me, as a goose (still in my red cap)
GG = goose('giantgoose')                            # the giant, as a goose
GS = 0.76                                           # goose size
GGS = 4.6

_fth = flat('feather', (0.97, 0.97, 0.95), 0.6)
FEATH = [[box(f'fth{_s}_{_j}', (0.14, 0.5, 0.05), (0, -400, 0), _fth, 0.02) for _j in range(14)] for _s in range(4)]
HELMET = empty('helmet', (0, -400, 0)); _hb = flat('helm', (0.1, 0.55, 0.95), 0.25)
box('helb', (1.45, 1.55, 0.62), (0, 0, 0), _hb, 0.28, HELMET); box('hels', (0.3, 1.6, 0.66), (0, 0, 0.02), flat('helst', (0.95, 0.95, 0.95), 0.3), 0.1, HELMET)
box('helv', (1.1, 0.4, 0.1), (0, 0.72, -0.18), flat('helvm', (0.04, 0.04, 0.05), 0.3), 0.04, HELMET)
BEAK_ME = empty('beakme', (0, -400, 0)); box('bkm', (0.55, 0.8, 0.3), (0, 0.4, 0), _go, 0.1, BEAK_ME)
BEAK_G = empty('beakg', (0, -400, 0)); box('bkg', (0.55, 0.8, 0.3), (0, 0.4, 0), _go, 0.1, BEAK_G)
LETTER = box('letter', (0.9, 0.05, 0.6), (0, -400, 0), flat('letm', (0.96, 0.94, 0.88), 0.7), 0.01)
SOLIDS = [g['root'] for g in GE] + [MEG['root'], GG['root']]


# ---------- helpers ----------
def span(t, t0, t1): return min(1.0, max(0.0, (t - t0) / max(1e-3, t1 - t0)))
def cam_at(pos, tgt, lens=32, fstop=1.6): aim(Vector(pos), Vector(tgt), lens=lens, fstop=fstop)
def head(c): return head_pos(c)
def shake(t, k=0.1, f=55): return Vector((math.sin(t * f) * k, 0, math.cos(t * f * 1.3) * k))
def V(x, y, z=0.0): return Vector((x, y, z))
def fwd_of(c): yaw = c.root.rotation_euler.z; return Vector((-math.sin(yaw), math.cos(yaw), 0))
def head_top(c): return head(c) + Vector((0, 0, 0.95 * c.root.scale.x))
def bump(t, tt, wdt=0.22): return max(0.0, 1 - abs(t - tt) / wdt)


def tip(c, i):
    bpy.context.view_layer.update(); return c.arms[i].matrix_world @ Vector((0, 0, -2.0))


def point_arm(c, i, target):
    bpy.context.view_layer.update()
    S = c.arms[i].matrix_world.translation; inv = c.torso_p.matrix_world.to_3x3().normalized().inverted()
    d = (inv @ (Vector(target) - S)).normalized()
    f = math.atan2(d.y, math.sqrt(d.x ** 2 + d.z ** 2)); cf = math.cos(f)
    b = math.atan2(-d.x / max(cf, 1e-4), -d.z / max(cf, 1e-4))
    c.arms[i].rotation_euler = (f, b, 0)


def on_head(o, c, off=(0, 0, 0), rot=(0, 0, 0), k=1.0):
    bpy.context.view_layer.update()
    o.matrix_world = c.head.matrix_world @ Matrix.Translation(Vector(off)) @ Euler(rot).to_matrix().to_4x4() @ Matrix.Scale(max(k, 1e-3), 4)


# --- geese ---
def goose_at(G, x, y, yaw, t=0.0, s=GS, sit=False, waddle=0.0, peck=0.0, flap=0.0, hop=0.0, look=0.0):
    r = G['root']; r.scale = (s, s, s)
    ph = t * 9.0 + x * 0.7
    r.location = (x, y, 0.3 - (0.62 * s if sit else 0) + hop + 0.08 * s * abs(math.sin(ph)) * waddle)
    r.rotation_euler = (0, 0.13 * math.sin(ph) * waddle, yaw)
    G['nk'].rotation_euler = (-peck + 0.06 * math.sin(t * 3 + x), 0, look)
    fl = flap * (0.5 + 0.5 * math.sin(t * 22 + x))
    G['wl'].rotation_euler = (0, -1.2 * fl, 0); G['wr'].rotation_euler = (0, 1.2 * fl, 0)


def goose_hide(G): G['root'].location = (0, -400, 0)


def goose_beak(G):
    bpy.context.view_layer.update(); return G['hd'].matrix_world @ Vector((0, 1.0, -0.08))


def goose_walk(G, t, x0, y0, x1, y1, t0, t1, s=GS, flap=0.0):
    k = span(t, t0, t1); x, y = lerp(x0, x1, k), lerp(y0, y1, k)
    goose_at(G, x, y, yaw_to(x1 - x0, y1 - y0), t, s, waddle=1.0 if 0 < k < 1 else 0.2, flap=flap)


def ring_goose(G, j, t, sit=True, look=0.0):
    p = spot(j); goose_at(G, p.x, p.y, inward(j), t, sit=sit, look=look)


def sitting_geese(t, skip=(), kim_goose=True, stand_k=0.0, waddle=0.0):
    for n_, j in enumerate(GSPOT):
        if j in skip: goose_hide(GE[n_ + 1]); continue
        p = ring(ang(j) + GNUDGE.get(j, 0.0), RS); goose_at(GE[n_ + 1], p.x, p.y, inward(j), t, sit=stand_k < 0.5, waddle=waddle)
    if kim_goose and 6 not in skip:
        p = spot(6); goose_at(GE[0], p.x, p.y, inward(6), t, sit=stand_k < 0.5, waddle=waddle)


def feathers(si, t, t0, center, spread=1.0, life=1.8):
    """A burst of white feathers from `center` at t0 (set si of 4)."""
    for j, o in enumerate(FEATH[si]):
        tt = t - t0
        if tt < 0 or tt > life: o.location = (0, -400, 0); continue
        a = j * 2.39 + si; e = 1 - math.exp(-4.5 * tt)
        d = Vector((math.cos(a), math.sin(a), 0)) * (1.6 * spread * e)
        z = center.z + (1.0 + 0.6 * (j % 3)) * spread * e - 0.9 * spread * tt
        o.location = (center.x + d.x, center.y + d.y, max(0.35, z))
        o.rotation_euler = (tt * (3 + j % 4), tt * 2.1, a + tt * 4)


def to_goose(c, G, t, t_on, x, y, yaw, si=0, sit=False, s=GS, face='shock'):
    """Someone pops into a goose at t_on (feathers burst, they shrink away, the goose grows in)."""
    k1 = ramp(t, t_on, 0.13); k2 = ramp(t, t_on + 0.13, 0.13)
    if k1 < 1: size(c, max(0.02, 1 - k1)); c.set_face(face)
    else: place(c, 0, -400, 0)
    if k2 <= 0: goose_hide(G)
    else: goose_at(G, x, y, yaw, t, s * k2, sit=sit)
    feathers(si, t, t_on, V(x, y, 2.2), 1.0)


def from_goose(c, G, t, t_on, x, y, yaw, si=0, s=GS, face='shock'):
    """A goose pops back into a person at t_on."""
    k1 = ramp(t, t_on, 0.13); k2 = ramp(t, t_on + 0.13, 0.13)
    if k1 < 1: goose_at(G, x, y, yaw, t, s * (1 - k1) + 0.01)
    else: goose_hide(G)
    if k2 > 0: size(c, max(0.02, k2))
    else: place(c, 0, -400, 0)
    feathers(si, t, t_on, V(x, y, 2.2), 1.0)


# --- people ---
def sit_ground(c, t, face, arms=((0.3, 0.12), (0.3, 0.12)), head=(0, 0), k=1.0):
    stand(c, t, face, arms=arms, head=head)
    for L in c.legs: L.rotation_euler = (1.55 * k, 0, 0)
    c.root.location.z = 0.3 - 1.45 * c.root.scale.x * k


def sit_at(c, t, j, face=None, arms=((0.35, -0.04), (0.35, -0.04)), head=(0, 0), k=1.0, r=RS):
    p = ring(ang(j) + (0.08 if c.name == 'bea' and j % NS == 1 else 0.0), r); place(c, p.x, p.y, inward(j)); sit_ground(c, t, face, arms, head, k)


def run_pose(c, t, ph_speed=0.42, face=None, lean=0.14, arms_open=0.0):
    ph = t * 2 * math.pi / ph_speed; a = math.sin(ph) * 0.85
    ar = ((-a * 0.9 + 0.3, 0.12), (a * 0.9 + 0.3, 0.12)) if arms_open <= 0 else ((1.5, 0.9), (1.5, 0.9))
    c.pose(arms=ar, legs=(a, -a), head=(0, 0), lean=lean)
    c.root.location.z = 0.3 + abs(math.cos(ph)) * 0.18 * c.root.scale.x
    if face: c.set_face(face)


def run(c, t, x0, y0, x1, y1, t0, t1, face=None, ph=0.42):
    k = span(t, t0, t1); place(c, lerp(x0, x1, k), lerp(y0, y1, k), yaw_to(x1 - x0, y1 - y0))
    if 0 < k < 1: run_pose(c, t, ph, face)
    else: stand(c, t, face)


def arc_run(c, t, r, a0, a1, t0, t1, face=None, ph=0.42, lean=0.14):
    k = span(t, t0, t1); a = lerp(a0, a1, k); p = ring(a, r); d = 1 if a1 > a0 else -1
    place(c, p.x, p.y, tangent_yaw(a, d)); run_pose(c, t, ph, face, lean)
    return a


def wipe(c, t, t0, face='sad'):
    u = pulse(t, t0, t0 + 0.9, 0.25); stand(c, t, face, arms=((0.05, 0.1), (lerp(0.1, 2.3, u), lerp(0.1, -0.45, u))), head=(0.1 * u, 0))


# --- the giant ---
def giant_reach(t, target, approach, face=None, arm=1, lift=0.0, legs=(0.0, 0.0), other=(0.25, 0.18), look=0.0):
    """He bends at the waist so arm `arm` hangs straight down; he stands so the fingertip is right above target.
    approach: 2D direction from the target towards where he stands. lift raises the finger above the target."""
    g = C['giant']; ap = Vector((approach.x, approach.y, 0)).normalized(); zt = min(target.z, 3.4); lift += target.z - zt   # a high head: he raises the hand, his feet stay out
    place(g, target.x + ap.x * 8, target.y + ap.y * 8, yaw_to(-ap.x, -ap.y))
    lo, hi = 0.0, 1.42
    for _ in range(13):
        L = (lo + hi) / 2
        g.pose(arms=(other, (0, 0)) if arm == 1 else ((0, 0), other), legs=legs, head=(lerp(0.2, -0.85, L / 1.42), look), lean=-L)
        point_arm(g, arm, g.arms[arm].matrix_world.translation + Vector((0, 0, -10)))
        if tip(g, arm).z > zt: lo = L
        else: hi = L
    T = tip(g, arm); g.root.location.x += target.x - T.x; g.root.location.y += target.y - T.y
    if lift > 0:  # raise the hand: swing the arm forward from hanging, the tip rises by `lift`
        bpy.context.view_layer.update(); S = g.arms[arm].matrix_world.translation; Ln = (S - tip(g, arm)).length
        th = math.acos(max(-1.0, min(1.0, 1 - lift / Ln))); f = Vector((-ap.x, -ap.y, 0))
        point_arm(g, arm, S + (f * math.sin(th) - Vector((0, 0, math.cos(th)))) * 10)
    if face: g.set_face(face)


def giant_stand(t, x, y, yaw, face=None, arms=((0.05, 0.1), (0.05, 0.1)), head=(0.25, 0), lean=0.0):
    g = C['giant']; place(g, x, y, yaw); stand(g, t, face, arms=arms, head=head, lean=lean)


def giant_sit(t, x, y, yaw, face=None, arms=((0.25, 0.25), (0.25, 0.25)), head=(0.3, 0), lean=-0.05, leg=1.55):
    g = C['giant']; place(g, x, y, yaw); stand(g, t, face, arms=arms, head=head, lean=lean)
    for L in g.legs: L.rotation_euler = (leg, 0, 0)
    g.root.location.z = 0.3 - 1.45 * g.root.scale.x


def g_low(t, t0, t1, a=None, r=4.5, z=1.6, tgt_dz=-3.0, lens=22, fstop=4, d=0.8):
    """Low from inside the circle looking up at the giant (call after he is placed)."""
    hp = head(C['giant']); a = math.atan2(hp.y - CC.y, hp.x - CC.x) + math.pi if a is None else a
    p0 = ring(a, r); p1 = ring(a, r * d)
    cam_at(push(t, t0, t1, V(p0.x, p0.y, z), V(p1.x, p1.y, z + 0.5)), hp + V(0, 0, tgt_dz), lens=lens, fstop=fstop)


def g_face(t, t0, t1, dist=(11, 9.5), side=2.0, dz=-1.6, lens=30):
    """Close on the giant's face from where it looks."""
    g = C['giant']; bpy.context.view_layer.update(); hp = head(g)
    M = g.head.matrix_world.to_3x3().normalized(); f = M @ Vector((0, 1, 0)); r = M @ Vector((1, 0, 0))
    cam_at(push(t, t0, t1, hp + f * dist[0] + r * side + V(0, 0, dz), hp + f * dist[1] + r * side * 0.85 + V(0, 0, dz * 0.85)), hp, lens=lens, fstop=2.2)


# the first game's walk (opening): spot units and times
WALK1 = [(0.0, 9.3), (0.9, 9.7), (2.3, 10.0), (5.16, 10.6), (6.88, 11.0), (7.32, 12.0), (7.70, 12.0 + 0.999), (8.06, 13.0)]
TAPS1 = [(1.7, 10.0), (6.95, 11.0), (7.38, 12.0), (7.76, 13.0)]
# the big game (Act 2)
WALK2 = [(w(167), 12.3), (w(170) + 0.05, 13.0), (w(172) + 0.25, 14.0), (w(179) + 0.05, 15.0), (w(180) + 0.35, 16.0), (w(218), 16.0), (w(223), 17.0)]
TAPS2 = [(w(170) + 0.08, 13.0), (w(172) + 0.3, 14.0), (w(179) + 0.08, 15.0)]


def keyed(K, t):
    if t <= K[0][0]: return K[0][1]
    for (ta, va), (tb, vb) in zip(K, K[1:]):
        if t <= tb: return lerp(va, vb, sm((t - ta) / max(1e-3, tb - ta)))
    return K[-1][1]


def sitter_top(j, game=2):
    """Top of whoever sits at spot j."""
    for k, jj in SPOT.items():
        if jj == j % NS and C[k].root.location.y > -300: return head_top(C[k]).z
    return 0.3 - 0.62 * GS + 3.15 * GS


def walk_tap(t, K, TAPS, face='grin', lift=None, extra=0.0):
    """The giant walks round the outside, bent over, finger above the heads; at a tap the finger comes down."""
    jf = keyed(K, t); a = ang(jf)
    lf = 2.8 if lift is None else lift
    for tt, j in TAPS: lf *= 1 - bump(t, tt, 0.2)
    moving = abs(keyed(K, t + 0.05) - keyed(K, t - 0.05)) > 0.002
    ph = t * 2 * math.pi / 1.1; sw = 0.32 * math.sin(ph) if moving else 0.0
    tgt = ring(a, RS).to_3d(); tgt.z = sitter_top(round(jf)) + extra
    giant_reach(t, tgt, Vector((math.cos(a), math.sin(a))), face, lift=lf, legs=(sw, -sw))
    if os.environ.get('GDEBUG'): g = C['giant']; bpy.context.view_layer.update(); print('GDEBUG', round(t, 2), 'r', round((g.root.location.xy - CC).length, 2), 'lean', round(g.torso_p.rotation_euler.x, 2), 'tipz', round(tip(g, 1).z, 2), 'tgt', round(tgt.z, 2), 'sh', round(g.arms[1].matrix_world.translation.z, 2), 'hip', round(g.torso_p.matrix_world.translation.z, 2), 'face', tuple(round(v, 2) for v in (g.head.matrix_world.to_3x3() @ Vector((0, 1, 0)))), 'toC', tuple(round(v, 2) for v in (CC.to_3d() - g.root.location).normalized()), 'yaw', round(g.root.rotation_euler.z, 2), 'shxy', tuple(round(v,2) for v in (g.arms[1].matrix_world.translation - g.root.location).xy))
    return jf


def ring_people(t, who, faces=None, k=1.0, heads=None):
    faces = faces or {}; heads = heads or {}
    for kk in who: sit_at(C[kk], t, SPOT[kk], faces.get(kk, 'flat'), head=heads.get(kk, (-0.25, 0)), k=k)


def in_cam(t, t0, t1, j, r=(2.2, 1.6), z=(2.2, 2.0), dz=0.0, lens=30, fstop=1.8, side=0.0):
    """From inside the circle onto whoever sits at spot j (their face), the giant may loom behind."""
    a = ang(j); p0 = ring(a + side, r[0]); p1 = ring(a + side * 0.8, r[1]); tg = spot(j).to_3d(); tg.z = sitter_top(j) - 0.9 + dz
    cam_at(push(t, t0, t1, V(p0.x, p0.y, z[0]), V(p1.x, p1.y, z[1])), tg, lens=lens, fstop=fstop)


# Bea's first run and the chase (Act 2)
A_B0 = ang(1); A_B1 = ang(1) - 1.45                 # Bea runs clockwise outside the circle
A_G1 = A_B1 + 0.42                                   # where the giant ends up, right behind her


def bea_run1(t, face='scream'):
    b = C['bea']
    if t < w(257) + 0.2: return arc_run(b, t, RB, A_B0, A_B1, w(238), w(257) + 0.2, face, ph=0.36)
    p = ring(A_B1, RB); place(b, p.x, p.y, tangent_yaw(A_B1, -1) + 0.6); stand(b, t, 'scream', arms=((2.55, 0.45), (2.55, 0.45)), lean=-0.14)
    b.root.location.z = 0.3 - 0.5 * b.root.scale.x * ramp(t, w(257), 0.3)   # ducks down
    return A_B1


def giant_chase1(t, face='evil'):
    """He runs after Bea, then bends over her with his hand coming down (it stays there until I tap his leg)."""
    g = C['giant']
    if t < w(255):
        a = lerp(A_B0 + 0.25, A_G1, sm(span(t, w(240) - 0.3, w(255))))
        p = ring(a, RG); place(g, p.x, p.y, tangent_yaw(a, -1)); run_pose(g, t, 0.95, face, 0.18)
        return
    bh = head_top(C['bea']); ap = ring(A_G1, RG) - ring(A_B1, RB)
    giant_reach(t, bh, ap, face, lift=lerp(6.0, 1.6, sm(span(t, w(255), w(261)))))


A_M1 = A_G1 - 0.75                                    # where I am caught


def giant_spot_after():
    """Where the giant stands after he caught me (facing the middle, by spot 14)."""
    return ring(ang(14), 13.4)


# Bea's second run (a full lap, back to the empty spot 14) and the trip
T_R2, T_R2E = w(346), w(381) + 0.1
A_R2 = ang(14)
def a_bea2(t): return A_R2 + 2 * math.pi * sm(span(t, T_R2, T_R2E)) if t < T_R2E else A_R2 + 2 * math.pi
def a_gi2(t): return a_bea2(t) - lerp(1.0, 1.6, span(t, T_R2, w(374)))
A_TRIP = a_gi2(w(374))
A_LINE = A_TRIP + 0.42


def bea2(t, face='determined'):
    """Bea's lap: she runs round outside the circle and, at the end, steps into the empty spot 14."""
    b = C['bea']; a = a_bea2(t); r = lerp(RB, RS, span(t, T_R2E - 0.45, T_R2E)); p = ring(a, r)
    place(b, p.x, p.y, tangent_yaw(a, 1)); run_pose(b, t, 0.36, face)


# the geese that run into his path: (goose, from, line radius, start, arrive); each crosses Bea's track just after she passed
LINE = [(0, 6, 11.8, 85.9, 87.9), (5, 7, 12.9, 86.4, 87.9), (6, 8, 14.0, 86.7, 87.95), (7, 9, 15.1, 86.95, 87.95),
        (8, 10, 16.2, 87.2, 88.0), ('me', None, 17.3, 85.8, 87.9)]
SCAT = [(-0.45, 9.2), (0.0, 9.2), (0.45, 9.2), (-0.15, 23.5), (0.0, 25.0), (0.12, 26.5)]   # where they flap to (angle off the line, radius)
LINE_FROM = [(None, j, gi) for gi, j, *_ in LINE]
LINE_R = [q[2] for q in LINE]


def trip_k(t): return sm(span(t, w(374) + 0.05, w(377) - 0.05))


def giant_trip(t, face='shock'):
    g = C['giant']; k = trip_k(t)
    if t < w(374):
        a = a_gi2(t); p = ring(a, RG); place(g, p.x, p.y, tangent_yaw(a, 1)); run_pose(g, t, 0.95, 'laugh' if t < w(367) else 'grin', 0.18)
        return
    p = ring(A_TRIP, RG); yw = tangent_yaw(A_TRIP, 1)
    place(g, p.x, p.y, yw); g.pose(arms=((lerp(0.6, 2.9, k), 0.05), (lerp(0.6, 2.9, k), 0.05)), legs=(lerp(0.5, 0, k), lerp(-0.4, 0, k)),
                                  head=(lerp(0, -0.9, k), 0), lean=0.0)
    g.root.rotation_euler = (-math.pi / 2 * k, 0, yw); g.root.location.z = 0.3 + 0.55 * g.root.scale.x * k
    g.set_face(face)


def line_pos(i): return ring(A_LINE + 0.03 * (i % 2), LINE_R[i])
def line_goose(i): return MEG if LINE[i][0] == 'me' else GE[LINE[i][0]]
T_SC0, T_SC1 = w(374) + 0.04, w(374) + 0.42


def line_geese(t):
    """The geese run out across his path (each after Bea has passed); when he trips they flap out from under him."""
    for i, (gi, j, r_, ts, te) in enumerate(LINE):
        G = line_goose(i); p0 = ring(A_M1, RB) if gi == 'me' else spot(j); p1 = line_pos(i)
        if t < T_SC0:
            k = sm(span(t, ts, te)); x, y = lerp(p0.x, p1.x, k), lerp(p0.y, p1.y, k)
            if gi == 'me':  # out of Bea's track first, then round the outside to the line
                pm = ring(A_M1, 19.5); k1 = sm(span(t, ts, ts + 0.8)); k2 = sm(span(t, ts + 0.8, te))
                if t < ts + 0.8: x, y = lerp(p0.x, pm.x, k1), lerp(p0.y, pm.y, k1)
                else: am = lerp(A_M1 + 2 * math.pi, A_LINE + 0.03, k2); q_ = ring(am, lerp(19.5, 17.3, sm(span(t, te - 0.4, te)))); x, y = q_.x, q_.y
            moving = ts < t < te; t_up = w(366) if gi == 'me' else w(360)
            if t < t_up:
                yw0 = tangent_yaw(A_M1, -1) if gi == 'me' else inward(j)
                goose_at(G, p0.x, p0.y, yw0, t, sit=True); continue
            if t < t_up + 0.6 and t < ts: goose_at(G, p0.x, p0.y, (tangent_yaw(A_M1, -1) if gi == 'me' else inward(j) + math.pi), t, flap=pulse(t, t_up, t_up + 0.5, 0.1)); continue
            yw = yaw_to(p1.x - p0.x, p1.y - p0.y) if t > ts else (inward(j) + math.pi if j is not None else tangent_yaw(A_M1, -1))
            if t >= te: yw = tangent_yaw(A_LINE, -1)
            goose_at(G, x, y, yw, t, waddle=1.0 if moving else 0.3, flap=0.7 if moving else 0.0)
        else:
            u = sm(span(t, T_SC0, T_SC1)); da, r1 = SCAT[i]; q = ring(A_LINE + 0.03 * (i % 2) + da * u, lerp(r_, r1, u))
            goose_at(G, q.x, q.y, tangent_yaw(A_LINE, -1), t, flap=1.0 if u < 1 else 0.0, hop=2.4 * math.sin(math.pi * u))


def scattered(i): return ring(A_LINE + 0.03 * (i % 2) + SCAT[i][0], SCAT[i][1])


GSIT = (ring(A_TRIP + 1.0, 15.5), yaw_to(math.cos(A_TRIP + 1.05), math.sin(A_TRIP + 1.05)))   # where he sits up (facing out, legs off the ring)


def gg_reach(t, target, approach, lift=0.0, look=0.0, waddle=0.0):
    """The giant goose bends its neck so its beak is right above target."""
    ap = Vector((approach.x, approach.y, 0)).normalized(); zt = target.z + lift
    goose_at(GG, target.x + ap.x * 10, target.y + ap.y * 10, yaw_to(-ap.x, -ap.y), t, GGS, waddle=waddle)
    lo, hi = 0.0, 2.2
    for _ in range(13):
        pk = (lo + hi) / 2; GG['nk'].rotation_euler = (-pk, 0, look)
        if goose_beak(GG).z > zt: lo = pk
        else: hi = pk
    B = goose_beak(GG); GG['root'].location.x += target.x - B.x; GG['root'].location.y += target.y - B.y


END_RING = {'gus': 0, 'bea': 1, 'dad': 4, 'kim': 6, 'dale': 8, 'price': 10, 'mail': 11, 'otto': 13, 'me': 14}


def end_ring(t, faces=None, skip=()):
    faces = faces or {}
    for k, j in END_RING.items():
        if k in skip: continue
        sit_at(C[k], t, j, faces.get(k, 'happy'), head=(-0.25, 0))


def shot(t):
    i = max(k for k, s0 in enumerate(SHOTS[:-1]) if s0 <= t + 1e-6); t0, t1 = SHOTS[i], SHOTS[i + 1]; n = SW[i]
    me, bea, gus, dad, g = C['me'], C['bea'], C['gus'], C['dad'], C['giant']
    dale, price, mail, kim, otto = C['dale'], C['price'], C['mail'], C['kim'], C['otto']
    for G in GE + [MEG, GG]: goose_hide(G)
    for S_ in FEATH:
        for o in S_: o.location = (0, -400, 0)
    for o in (HELMET, BEAK_ME, BEAK_G, LETTER): o.location = (0, -400, 0)
    for c in C.values(): stone(c, 0.0, WHITE); c.torso_p.scale = (1, 1, 1)
    RING = ['me', 'bea', 'gus', 'dad', 'otto']
    F1 = {'me': 'nervous', 'bea': 'laugh', 'gus': 'smug', 'dad': 'smug', 'otto': 'squint', 'kim': 'nervous'}

    def helmet():
        if dad.root.location.y > -300: on_head(HELMET, dad, (0, -0.02, 0.6))

    # ================= ACT 1: the rule =================
    if n == 0:  # In this town, a giant: from the sitters whip up onto him tapping
        hide_all_but(RING + ['kim', 'giant']); ring_people(t, RING + ['kim'], F1); sitting_geese(t, kim_goose=False); helmet()
        walk_tap(t, WALK1, TAPS1)
        u = ease_out(span(t, t0, t1)); hp = head(g)
        cam_at(V(CC.x + 6, CC.y + 21, 2.0).lerp(V(CC.x + 3, CC.y + 17, 4.5), u), V(CC.x + 2, CC.y + 4, 1.5).lerp(hp + V(0, 0, -1.5), min(1, u * 1.3)), lens=20, fstop=5)
    elif n == 4:  # plays Duck Duck Goose: low, he taps a goose's head
        hide_all_but(RING + ['kim', 'giant']); ring_people(t, RING + ['kim'], F1); sitting_geese(t, kim_goose=False); helmet()
        walk_tap(t, WALK1, TAPS1); g_low(t, t0, t1, r=3.0, z=1.2, tgt_dz=-1.5, lens=20)
    elif n == 9:  # every Saturday: his face, grinning down
        hide_all_but(RING + ['kim', 'giant']); ring_people(t, RING + ['kim'], F1); sitting_geese(t, kim_goose=False)
        walk_tap(t, WALK1, TAPS1); g_face(t, t0, t1, dist=(12, 10.5), side=2.5, dz=-4.0, lens=28)
    elif n == 11:  # With the whole street: high over the circle
        hide_all_but(RING + ['kim', 'giant']); ring_people(t, RING + ['kim'], F1); sitting_geese(t, kim_goose=False); helmet()
        walk_tap(t, WALK1, TAPS1)
        cam_at(push(t, t0, t1, V(CC.x - 5, CC.y + 19, 13), V(CC.x - 4, CC.y + 17, 11.5)), V(CC.x, CC.y - 1, 2), lens=22, fstop=6)
    elif n == 15:  # We sit in a circle on the road: me, pushing in
        hide_all_but(RING + ['kim']); ring_people(t, RING + ['kim'], dict(F1, me='determined')); sitting_geese(t, kim_goose=False); helmet()
        in_cam(t, t0, t1, SPOT['me'], r=(2.6, 1.8), z=(2.3, 2.2), lens=26, side=0.25)
    elif n == 23:  # He walks around us and taps our heads: low from inside, he walks behind us
        hide_all_but(RING + ['kim', 'giant']); ring_people(t, RING + ['kim'], F1); sitting_geese(t, kim_goose=False); helmet()
        jf = walk_tap(t, WALK1, TAPS1); a_ = ang(jf); cam_at(push(t, t0, t1, ring(a_ + 1.0, 24).to_3d() + V(0, 0, 5.0), ring(a_ + 0.9, 22).to_3d() + V(0, 0, 4.6)), ring(a_, 8.5).to_3d() + V(0, 0, 4.5), lens=22, fstop=5)
    elif n in (31, 32, 33):  # Duck. Duck. Duck. (three heads, close each time)
        hide_all_but(RING + ['kim', 'giant']); ring_people(t, RING + ['kim'], F1); sitting_geese(t, kim_goose=False); helmet()
        jf = walk_tap(t, WALK1, TAPS1); j = {31: 11, 32: 12, 33: 13}[n]
        in_cam(t, t0, t1, j, r=(3.9, 3.5), z=(1.0, 1.0), dz=1.9, lens=22, side=(-0.12, 0.12, -0.1)[n - 31])
    elif n == 34:  # If he says goose, you run: Kim jumps up and runs
        hide_all_but(['kim', 'giant', 'otto', 'dad']); ring_people(t, ['otto', 'dad'], F1); sitting_geese(t, kim_goose=False); helmet()
        a0 = ang(6); u = ramp(t, w(37), 0.25)
        if t < w(38):
            sit_at(kim, t, 6, 'shock', k=1 - u); giant_reach(t, head_top(kim), Vector((math.cos(a0), math.sin(a0))), 'evil', lift=lerp(0.2, 2.5, u))
        else:
            p0 = spot(6, RS + 1.2); arc_run(kim, t, RB, a0, a0 + 0.55, w(38), w(40) + 0.3, 'scream')
            ap = ring(a0, RG); place(g, ap.x, ap.y, tangent_yaw(a0, 1)); stand(g, t, 'evil', head=(0.35, 0))
        cam_at(push(t, t0, t1, ring(a0 + 0.9, 16).to_3d() + V(0, 0, 3), ring(a0 + 0.8, 15).to_3d() + V(0, 0, 3.2)), ring(a0 + 0.2, RB).to_3d() + V(0, 0, 3.5), lens=22, fstop=4)
    elif n in (40, 44):  # If he catches you, you turn into a goose.
        hide_all_but(['kim', 'giant']); sitting_geese(t, kim_goose=False)
        a0 = ang(6); a1 = a0 + 0.55 + 0.5 * span(t, w(40), w(44))
        if n == 40:
            arc_run(kim, t, RB, a0 + 0.55, a1, w(40), w(44), 'scream')
            ap = ring(a1 - 0.35, RG) - ring(a1, RB); giant_reach(t, head_top(kim), ap, 'evil', lift=lerp(5.5, 2.5, span(t, t0, t1)))
            kp = head(kim); fw = Vector((-math.sin(kim.root.rotation_euler.z), math.cos(kim.root.rotation_euler.z), 0))
            cam_at(push(t, t0, t1, kp + fw * 7.5 + V(0, 0, -0.6) + (kp - CC.to_3d()).normalized() * 2.0, kp + fw * 6.5 + V(0, 0, -0.5) + (kp - CC.to_3d()).normalized() * 1.8), kp + V(0, 0, 1.8), lens=22, fstop=3)
        else:
            q = ring(a0 + 1.05, RB); run_pose(kim, t, 0.42, 'scream'); place(kim, q.x, q.y, tangent_yaw(a0 + 1.05, 1))
            ap = (q - CC).normalized() + Vector((-math.sin(a0 + 1.05), math.cos(a0 + 1.05))) * -0.4; giant_reach(t, head_top(kim) if t < w(46) else V(q.x, q.y, 3.4), ap, 'grin', lift=lerp(1.5, 0.3, span(t, t0, w(46))))
            to_goose(kim, GE[0], t, w(46), q.x, q.y, tangent_yaw(a0 + 1.05, 1), 0)
            fw = Vector((-math.sin(tangent_yaw(a0 + 1.05, 1)), math.cos(tangent_yaw(a0 + 1.05, 1)), 0))
            cam_at(push(t, t0, t1, q.to_3d() + V(0, 0, 2.4) + fw * 6.5 + (q - CC).normalized().to_3d() * 1.5, q.to_3d() + V(0, 0, 2.3) + fw * 5.6 + (q - CC).normalized().to_3d() * 1.3), q.to_3d() + V(0, 0, 2.4), lens=26, fstop=2.4)
    elif n == 49:  # Nobody has ever beaten him back to the spot: he steps into the empty spot first, Otto far behind
        hide_all_but(['otto', 'giant', 'dad']); sitting_geese(t); sit_at(dad, t, 4, 'smug'); helmet()
        a0 = ang(13); arc_run(otto, t, RB, a0 - 1.6, a0 - 0.75, t0, t1 + 0.4, 'scream', ph=0.5)
        p = ring(a0, 12.5); walk(g, t, ring(a0 - 0.6, 14).x, ring(a0 - 0.6, 14).y, p.x, p.y, t0, t0 + 0.9, 'smug')
        cam_at(push(t, t0, t1, ring(a0 - 1.9, 25).to_3d() + V(0, 0, 4.5), ring(a0 - 1.8, 23).to_3d() + V(0, 0, 4)), ring(a0 - 0.5, 12).to_3d() + V(0, 0, 6), lens=22, fstop=5)
    elif n == 58:  # Nobody knows what happens if you do: me, squinting
        hide_all_but(RING); ring_people(t, RING, dict(F1, me='squint'), heads={'me': (-0.2, 0.25 * math.sin(t * 2))}); sitting_geese(t); helmet()
        in_cam(t, t0, t1, SPOT['me'], r=(3.0, 2.4), z=(2.2, 2.1), dz=-0.1, lens=32, side=-0.2)
    elif n in (65, 67, 72):  # Mr. Dale tripped over his own shoelaces. Honk.
        hide_all_but(['dale', 'giant']); sitting_geese(t, skip=(15,))
        a0 = ang(15) + 2 * math.pi; a1 = a0 + 0.85; tf = w(67) + 0.25
        if t < tf: arc_run(dale, t, RB, a0 - 0.3, a1, w(65) - 0.4, tf + 0.1, 'scream', ph=0.45)
        q = ring(a1, RB); yw = tangent_yaw(a1, 1); f = ramp(t, tf, 0.35)
        if t >= tf:
            place(dale, q.x, q.y, yw); stand(dale, t, 'shock', arms=((lerp(0, 2.6, f), 0.3), (lerp(0, 2.6, f), 0.3)))
            dale.root.rotation_euler = (-1.45 * f, 0, yw); dale.root.location.z = 0.3 + 0.55 * f
        gp = ring(a1 - 0.4 * (1 - span(t, w(65), w(72))), RG)
        if n == 72:
            giant_reach(t, V(q.x, q.y, 1.4) + fwd_of(dale) * 2.2 if t < w(72) + 0.05 else V(q.x, q.y, 3.3), gp - q, 'grin', lift=lerp(2.5, 0.5, span(t, t0, t0 + 0.3)))
            to_goose(dale, GE[1], t, w(72) + 0.1, q.x, q.y, yw, 1)
        else:
            place(g, gp.x, gp.y, tangent_yaw(a1, 1)); run_pose(g, t, 0.95, 'grin', 0.15)
        dp = head(dale); fw = Vector((-math.sin(tangent_yaw(a1, 1)), math.cos(tangent_yaw(a1, 1)), 0)); out_ = (q - CC).normalized().to_3d()
        if n == 65: cam_at(push(t, t0, t1, q.to_3d() + fw * 5.0 + out_ * -1.5 + V(0, 0, 4.0), q.to_3d() + fw * 4.4 + out_ * -1.3 + V(0, 0, 3.9)), dp + V(0, 0, -0.4), lens=24, fstop=2.4)
        elif n == 67: cam_at(push(t, t0, t1, q.to_3d() + fw * 4.0 + out_ * 6.5 + V(0, 0, 1.6), q.to_3d() + fw * 3.6 + out_ * 5.8 + V(0, 0, 1.5)), q.to_3d() + fw * 1.2 + V(0, 0, 1.4), lens=24, fstop=2.6)
        else: cam_at(push(t, t0, t1, q.to_3d() + fw * 2.0 + out_ * 7.5 + V(0, 0, 2.6), q.to_3d() + fw * 1.8 + out_ * 6.8 + V(0, 0, 2.5)), q.to_3d() + fw * 1.0 + V(0, 0, 1.8), lens=26, fstop=2.6)
    elif n in (73, 79, 83):  # Mrs. Price ran the wrong way. Straight into his leg. Honk.
        hide_all_but(['price', 'giant']); sitting_geese(t, skip=(2, 15))
        gp = ring(ang(3) + 0.25, RG + 1.5); yaw_g = yaw_to(*(CC - gp)); ga = math.atan2(gp.y - CC.y, gp.x - CC.x)
        giant_stand(t, gp.x, gp.y, yaw_g, 'shock' if t > w(80) else 'grin', head=(0.55, 0))
        leg = gp + (CC - gp).normalized() * 3.1; st = ring(ga - 0.9, 12.5); hit = w(80) + 0.12
        if t < hit: run(price, t, st.x, st.y, leg.x, leg.y, w(73) - 0.3, hit, 'happy' if t < w(78) else 'shock', ph=0.4)
        else:
            u = sm(span(t, hit, hit + 0.35)); d = (st - leg).normalized(); q = leg + d * 1.2 * u
            place(price, q.x, q.y, yaw_to(-d.x, -d.y)); stand(price, t, 'shock', arms=((0.3, 0.6), (0.3, 0.6)))
            price.root.rotation_euler = (1.35 * u, 0, yaw_to(-d.x, -d.y)); price.root.location.z = 0.3 + 0.4 * u
        if n == 83:
            q = leg + (st - leg).normalized() * 1.2; to_goose(price, GE[2], t, w(83) + 0.05, q.x, q.y, yaw_to(*(leg - st)), 2)
            u = ramp(t, t0, 0.4); giant_stand(t, gp.x, gp.y, yaw_g, 'smug', arms=((0.05, 0.1), (lerp(0.05, 1.0, u), 0.1)), head=(0.7, 0), lean=0.25 * u)
            d_ = (q - leg).normalized().to_3d(); sd = Vector((-d_.y, d_.x, 0))
            cam_at(push(t, t0, t1, q.to_3d() + V(0, 0, 3.0) + d_ * 9.0 + sd * 3.0, q.to_3d() + V(0, 0, 2.9) + d_ * 8.2 + sd * 2.7), q.to_3d() + V(0, 0, 2.2), lens=26, fstop=2.6)
        elif n == 73:
            pp = head(price); d_ = (leg - st).normalized().to_3d(); sd = Vector((-d_.y, d_.x, 0))
            cam_at(pp + d_ * 6.0 + sd * 1.6 + V(0, 0, 0.2) - d_ * 0.0, pp + V(0, 0, -0.3), lens=26, fstop=2.4)
        else:
            d_ = (leg - st).normalized().to_3d(); sd = Vector((-d_.y, d_.x, 0))
            cam_at(push(t, t0, t1, leg.to_3d() - d_ * 4.5 + sd * 11.0 + V(0, 0, 3.2), leg.to_3d() - d_ * 4.0 + sd * 10.0 + V(0, 0, 3.2)), leg.to_3d() - d_ * 2.2 + V(0, 0, 3.6), lens=22, fstop=3.5)
    elif n in (84, 91, 94):  # The mailman stopped to deliver a letter. To the giant. Honk.
        hide_all_but(['mail', 'giant']); sitting_geese(t, skip=(2, 3, 15))
        mp = ring(ang(5) + 0.1, RB); gp = ring(ang(5) + 0.1, RB + 5.5); yaw_m = yaw_to(*(gp - mp))
        giant_stand(t, gp.x, gp.y, yaw_to(*(mp - gp)), 'flat' if n < 94 else 'grin', head=(0.75, 0))
        u = ramp(t, w(88), 0.4) if n == 84 else 1.0
        if n == 94:
            place(mail, mp.x, mp.y, yaw_m); stand(mail, t, 'smile', arms=((2.5, 0.0), (0.05, 0.1)))
            to_goose(mail, GE[3], t, w(94) + 0.05, mp.x, mp.y, yaw_m, 3, face='smile')
            toss(LETTER, t, w(94) + 0.1, mp.to_3d() + V(0, 0, 4.2), V(0.5, 0.6, 1.5))
        else:
            place(mail, mp.x, mp.y, yaw_m); stand(mail, t, 'smile', arms=((lerp(0.3, 2.5, u), 0.0), (0.05, 0.1)), head=(lerp(0, -0.5, u), 0))
            bpy.context.view_layer.update(); T = mail.arms[0].matrix_world @ Vector((0, 0.3, -2.1)); LETTER.location = T; LETTER.rotation_euler = (0, 0, yaw_m)
        d_ = (gp - mp).normalized().to_3d(); sd = Vector((-d_.y, d_.x, 0))
        if n == 84: cam_at(push(t, t0, t1, mp.to_3d() + d_ * 3.3 + sd * 2.0 + V(0, 0, 2.8), mp.to_3d() + d_ * 3.0 + sd * 1.8 + V(0, 0, 2.8)), mp.to_3d() + V(0, 0, 3.8), lens=24, fstop=2.4)
        elif n == 91: cam_at(push(t, t0, t1, mp.to_3d() + (mp - gp).normalized().to_3d() * 4 + V(1.5, 0, 1.0), mp.to_3d() + (mp - gp).normalized().to_3d() * 3.4 + V(1.2, 0, 1.0)), head(g) + V(0, 0, -6), lens=18, fstop=5)
        else: cam_at(push(t, t0, t1, mp.to_3d() + d_ * 3.0 + sd * 6.5 + V(0, 0, 2.8), mp.to_3d() + d_ * 2.6 + sd * 5.8 + V(0, 0, 2.7)), mp.to_3d() + V(0, 0, 2.4), lens=26, fstop=2.4)
    elif n == 95:  # Our street has eleven geese now: high wide, the geese in the circle
        hide_all_but(['otto', 'dad', 'gus']); sitting_geese(t); ring_people(t, ['otto', 'dad', 'gus'], F1); helmet()
        cam_at(push(t, t0, t1, V(CC.x + 3, CC.y + 17, 13), V(CC.x + 2, CC.y + 14.5, 11)), V(CC.x, CC.y - 1, 1.5), lens=22, fstop=6)
    elif n == 101:  # They still come to every game: a line of geese waddling in
        hide_all_but([]);
        for k_ in range(6):
            G = GE[(k_ + 4) % 11]; x0 = CC.x - 20 - k_ * 2.4; goose_walk(G, t, x0, CC.y + 12, x0 + 9, CC.y + 12, t0 - 0.2, t1 + 0.4)
        cam_at(push(t, t0, t1, V(CC.x - 9, CC.y + 18.5, 1.3), V(CC.x - 10, CC.y + 18, 1.2)), V(CC.x - 17, CC.y + 12, 1.6), lens=26, fstop=3)
    elif n == 107:  # They sit in the circle too: a goose between Otto and me, Otto not happy
        hide_all_but(['otto', 'me']); sitting_geese(t); ring_people(t, ['otto', 'me'], {'otto': 'angry', 'me': 'flat'}, heads={'otto': (0, -0.5)})
        in_cam(t, t0, t1, 13, r=(1.8, 1.1), z=(2.0, 1.9), dz=0.2, lens=24, side=0.22)
    # ================= Dad =================
    elif n in (113, 121, 124, 126):  # My dad has played for twenty years and never been picked. His trick? A bike helmet.
        hide_all_but(['dad', 'otto']); sitting_geese(t); ring_people(t, ['dad', 'otto'], {'dad': 'smug' if n != 124 else 'wink', 'otto': 'squint'})
        if n == 126: u = ramp(t, t0 + 0.1, 0.3); on_head(HELMET, dad, (0, -0.02, 0.6 + 2.5 * (1 - u)))
        elif n != 113 or True: pass
        if n == 113: in_cam(t, t0, t1, 4, r=(2.6, 2.0), z=(2.4, 2.3), lens=30, side=0.3)
        elif n == 121: in_cam(t, t0, t1, 4, r=(1.6, 1.3), z=(2.4, 2.4), lens=36, side=-0.25)
        elif n == 124: in_cam(t, t0, t1, 4, r=(1.2, 0.9), z=(2.5, 2.5), lens=40, side=0.1)
        else: in_cam(t, t0, t1, 4, r=(1.8, 1.4), z=(2.4, 2.3), dz=0.5, lens=32, side=0.0)
    elif n in (129, 133, 136):  # The giant taps it, hurts his finger, and moves on.
        hide_all_but(['dad', 'giant', 'otto']); sitting_geese(t); ring_people(t, ['dad', 'otto'], {'dad': 'smug', 'otto': 'squint'}); helmet()
        a = ang(4)
        if n == 129:
            giant_reach(t, head_top(dad) + V(0, 0, 0.35), Vector((math.cos(a), math.sin(a))), 'grin', lift=2.6 * (1 - bump(t, w(131) + 0.1, 0.25)))
            in_cam(t, t0, t1, 4, r=(3.4, 2.9), z=(1.5, 1.5), dz=2.6, lens=20, side=0.3)
        elif n == 133:
            giant_reach(t, head_top(dad) + V(0, 0, 0.35), Vector((math.cos(a), math.sin(a))), 'cry', lift=4.0 + 0.8 * math.sin(t * 25), look=0.3)
            bpy.context.view_layer.update(); g_face(t, t0, t1, dist=(9.5, 8.5), side=2.4, dz=-1.6, lens=24)
        else:
            jf = ang(4) + 0.55 * span(t, t0, t1) * 2; giant_reach(t, ring(jf, RS).to_3d() + V(0, 0, 3.3), Vector((math.cos(jf), math.sin(jf))), 'angry', lift=3.0, legs=(0.3 * math.sin(t * 6), -0.3 * math.sin(t * 6)))
            in_cam(t, t0, t1, 4, r=(2.4, 2.0), z=(2.2, 2.1), lens=26, side=-0.3)
    # ================= ACT 2: Bea =================
    elif n == 139:  # This Saturday, my little sister Bea
        hide_all_but(['bea', 'gus', 'me']); sitting_geese(t); ring_people(t, ['bea', 'gus', 'me'], {'bea': 'laugh', 'gus': 'smug', 'me': 'happy'})
        bounce(bea, t, 0.12, 7); in_cam(t, t0, t1, 1, r=(2.4, 1.8), z=(1.9, 1.8), dz=0.1, lens=32, side=0.2)
    elif n == 145:  # played for the first time: wider, me and Bea
        hide_all_but(['bea', 'gus', 'me', 'otto']); sitting_geese(t); ring_people(t, ['bea', 'gus', 'me', 'otto'], {'bea': 'laugh', 'gus': 'smug', 'me': 'happy', 'otto': 'squint'})
        in_cam(t, t0, t1, 15.5, r=(-5.5, -6.0), z=(3.4, 3.2), dz=-0.8, lens=18, side=0.0)
    elif n == 150:  # Bea is five.
        hide_all_but(['bea', 'gus']); sitting_geese(t); ring_people(t, ['bea', 'gus'], {'bea': 'starry', 'gus': 'smug'})
        u = ramp(t, t0, 0.25); sit_at(bea, t, 1, 'starry', arms=((lerp(0.3, 0.15, u), lerp(0.12, 1.45, u)), (lerp(0.3, 0.15, u), lerp(0.12, 1.45, u))))
        in_cam(t, t0, t1, 1, r=(1.7, 1.3), z=(1.9, 1.9), dz=0.2, lens=36, side=-0.15)
    elif n == 153:  # Bea has never won a race: Bea runs, very slowly, a sports day
        hide_all_but(['bea', 'kim']); x0 = CC.x - 16
        run(kim, t, x0, CC.y + 12.5, x0 + 14, CC.y + 12.5, t0 - 0.3, t0 + 1.4, 'happy', ph=0.38)
        k = span(t, t0, t1); place(bea, x0 + 2.4 * k, CC.y + 15, EAST); run_pose(bea, t, 0.22, 'determined', 0.2)
        cam_at(push(t, t0, t1, V(x0 + 6, CC.y + 21, 2.0), V(x0 + 5.5, CC.y + 20, 2.0)), V(x0 + 2, CC.y + 14.5, 1.8), lens=26, fstop=3)
    elif n == 159:  # Not even against the geese.
        hide_all_but(['bea']); x0 = CC.x - 16
        k = span(t, t0, t1); place(bea, x0 + 2.4 + 2.0 * k, CC.y + 15, EAST); run_pose(bea, t, 0.22, 'cry', 0.2)
        goose_walk(GE[6], t, x0 - 2, CC.y + 13.2, x0 + 9, CC.y + 13.2, t0, t1 + 0.2)
        cam_at(push(t, t0, t1, V(x0 + 9, CC.y + 19, 1.5), V(x0 + 8.5, CC.y + 18.4, 1.5)), V(x0 + 4, CC.y + 14, 1.5), lens=26, fstop=3)
    elif n == 164:  # We sat down.
        hide_all_but(['bea', 'me', 'gus', 'otto', 'dad', 'kim']); sitting_geese(t, kim_goose=True); helmet()
        u = ramp(t, t0, 0.5); ring_people(t, ['gus', 'otto', 'dad'], F1)
        sit_at(bea, t, 1, 'happy', k=u); sit_at(me, t, 14, 'determined', k=u)
        in_cam(t, t0, t1, 1, r=(3.0, 2.5), z=(2.2, 2.0), dz=0.3, lens=24, side=-0.2)
    elif n == 167:  # The ground shook: his foot lands, everything jumps
        hide_all_but(['giant', 'bea', 'me', 'gus']); sitting_geese(t); ring_people(t, ['bea', 'me', 'gus'], {'bea': 'shock', 'me': 'shock', 'gus': 'shock'}); helmet()
        walk_tap(t, WALK2, TAPS2, 'grin', lift=4.0); sh = shake(t, 0.35 * pulse(t, w(169), w(169) + 0.3, 0.06))
        for k_ in ('bea', 'me', 'gus'): C[k_].root.location.z += 0.25 * pulse(t, w(169), w(169) + 0.15, 0.05)
        gf = g.root.location.copy(); cam_at(push(t, t0, t1, ring(ang(13.6), 4.0).to_3d() + V(0, 0, 0.8), ring(ang(13.6), 3.2).to_3d() + V(0, 0, 0.9)) + sh, gf + V(0, 0, 4.5), lens=20, fstop=4)
    elif n == 170:  # Duck. (Otto)
        hide_all_but(['giant', 'otto', 'me']); sitting_geese(t); ring_people(t, ['otto', 'me'], {'otto': 'squint', 'me': 'nervous'})
        walk_tap(t, WALK2, TAPS2); in_cam(t, t0, t1, 13, r=(2.6, 2.2), z=(1.6, 1.6), dz=1.8, lens=24, side=0.2)
    elif n == 171:  # Every tap pushed my head into my shoulders.
        hide_all_but(['giant', 'me', 'gus']); sitting_geese(t); ring_people(t, ['me', 'gus'], {'me': 'nervous', 'gus': 'smug'})
        tt = TAPS2[1][0]; sq = bump(t, tt, 0.35); sit_at(me, t, 14, 'scream' if sq > 0.3 else 'nervous', head=(-0.25 + 0.35 * sq, 0))
        me.root.location.z -= 0.45 * sq; walk_tap(t, WALK2, TAPS2, extra=-0.45 * sq)
        in_cam(t, t0, t1, 14, r=(2.3, 1.9), z=(1.8, 1.8), dz=0.9, lens=26, side=-0.2)
    elif n == 179:  # Duck. (a goose)
        hide_all_but(['giant', 'me', 'gus']); sitting_geese(t); ring_people(t, ['me', 'gus'], {'me': 'nervous', 'gus': 'smug'})
        walk_tap(t, WALK2, TAPS2); in_cam(t, t0, t1, 15, r=(2.8, 2.4), z=(1.5, 1.5), dz=1.6, lens=24, side=-0.25)
    elif n in (180, 196, 202):  # Then he stopped behind Gus. / He has never been the goose. / The giant lifted his finger.
        hide_all_but(['giant', 'gus', 'bea', 'me']); sitting_geese(t); ring_people(t, ['gus', 'bea', 'me'], {'gus': 'smug' if n != 202 else 'nervous', 'bea': 'happy', 'me': 'nervous'})
        lf = 1.2 if n != 202 else lerp(1.2, 5.5, ramp(t, w(204), 0.5))
        walk_tap(t, WALK2, TAPS2, 'grin' if n != 202 else 'evil', lift=lf)
        if n == 180: in_cam(t, t0, t1, 0, r=(4.0, 3.6), z=(1.0, 1.0), dz=3.6, lens=18, side=0.15)
        elif n == 196: in_cam(t, t0, t1, 0, r=(2.2, 1.7), z=(1.6, 1.6), dz=1.2, lens=26, side=0.15)
        else: g_low(t, t0, t1, a=ang(0) + math.pi - 0.25, r=3.5, z=1.0, tgt_dz=-7.0, lens=18)
    elif n in (185, 188):  # Gus is twelve. He is the fastest kid on our street.
        if n == 185:
            hide_all_but(['gus', 'giant']); sitting_geese(t); ring_people(t, ['gus'], {'gus': 'smug'}); walk_tap(t, WALK2, TAPS2, lift=1.2)
            in_cam(t, t0, t1, 0, r=(1.6, 1.2), z=(2.1, 2.1), dz=0.25, lens=36, side=-0.2)
        else:
            hide_all_but(['gus', 'otto', 'kim']); x0 = CC.x - 12
            run(gus, t, x0, CC.y + 13, x0 + 22, CC.y + 13, t0 - 0.2, t1 + 0.6, 'smug', ph=0.3)
            run(otto, t, x0 - 6, CC.y + 15.5, x0 + 2, CC.y + 15.5, t0 - 0.2, t1 + 0.6, 'scream', ph=0.5)
            gp = head(gus); cam_at(push(t, t0, t1, gp + V(4, 8, -1.2), gp + V(5, 7.5, -1.2)), gp + V(0, 0, -1.0), lens=24, fstop=2.8)
    elif n == 207:  # And Gus pointed at Bea.
        hide_all_but(['gus', 'bea', 'giant']); sitting_geese(t); ring_people(t, ['bea'], {'bea': 'happy'})
        u = ramp(t, w(209), 0.25); sit_at(gus, t, 0, 'evil', head=(-0.15, 0.4 * u)); walk_tap(t, WALK2, TAPS2, 'evil', lift=5.5)
        bp = head(bea) + V(0, 0, 1.6); a_ = gus.arms[1].rotation_euler.copy(); point_arm(gus, 1, bp)
        if u < 1: gus.arms[1].rotation_euler = Euler(tuple(lerp(a_[q], gus.arms[1].rotation_euler[q], u) for q in range(3)))
        in_cam(t, t0, t1, 0.5, r=(1.2, 0.6), z=(1.8, 1.8), dz=0.4, lens=20, side=0.0)
    elif n == 212:  # "Pick her," he whispered.
        hide_all_but(['gus', 'giant']); sitting_geese(t); sit_at(gus, t, 0, 'evil', head=(-0.55, -0.2)); walk_tap(t, WALK2, TAPS2, 'evil', lift=5.5)
        bpy.context.view_layer.update(); hp = head(gus); a = ang(0)
        cam_at(push(t, t0, t1, hp + V(math.cos(a) * -4.2, math.sin(a) * -4.2, -0.5) + V(-math.sin(a), math.cos(a), 0) * 1.4, hp + V(math.cos(a) * -3.6, math.sin(a) * -3.6, -0.5) + V(-math.sin(a), math.cos(a), 0) * 1.2), hp + V(0, 0, -0.1), lens=30, fstop=1.8)
    elif n == 216:  # "She's slow." Bea, happy, no idea
        hide_all_but(['bea', 'gus']); sitting_geese(t); ring_people(t, ['bea', 'gus'], {'bea': 'happy', 'gus': 'evil'}); bounce(bea, t, 0.06, 5)
        in_cam(t, t0, t1, 1, r=(1.5, 1.1), z=(1.9, 1.9), dz=0.25, lens=38, side=0.15)
    elif n in (218, 223):  # The giant moved one spot. He stopped behind my sister.
        hide_all_but(['giant', 'bea', 'gus', 'me']); sitting_geese(t); ring_people(t, ['bea', 'gus', 'me'], {'bea': 'happy' if n == 218 else 'nervous', 'gus': 'evil', 'me': 'shock'})
        walk_tap(t, WALK2, TAPS2, 'evil', lift=lerp(5.5, 1.2, ramp(t, w(218), 0.8)))
        if n == 218: cam_at(push(t, t0, t1, V(CC.x - 3, CC.y - 4, 3.5), V(CC.x - 2.5, CC.y - 3, 3.0)), spot(0.5).to_3d() + V(0, 0, 6.5), lens=18, fstop=5)
        else: in_cam(t, t0, t1, 1, r=(3.6, 3.0), z=(1.3, 1.3), dz=2.6, lens=22, side=-0.12)
    elif n in (228, 233):  # Bea looked up at me. Her lip was shaking.
        hide_all_but(['bea', 'giant', 'gus']); sitting_geese(t); ring_people(t, ['gus'], {'gus': 'evil'}); walk_tap(t, WALK2, TAPS2, 'evil', lift=1.2)
        sit_at(bea, t, 1, 'nervous' if n == 228 else 'cry', head=(-0.35, -0.55 if n == 228 else -0.2))
        if n == 233: bea.neck.rotation_euler.z += 0.05 * math.sin(t * 40)
        in_cam(t, t0, t1, 1, r=(1.6, 1.2) if n == 228 else (1.2, 0.95), z=(2.0, 2.0), dz=0.25, lens=36 if n == 228 else 44, side=-0.35)
    elif n == 237:  # "Goose." his face, then the finger on her head
        hide_all_but(['bea', 'giant', 'gus']); sitting_geese(t); ring_people(t, ['bea', 'gus'], {'bea': 'shock', 'gus': 'evil'})
        a = ang(1); giant_reach(t, head_top(bea), Vector((math.cos(a), math.sin(a))), 'evil', lift=1.2 * (1 - ramp(t, t0 + 0.15, 0.15)))
        g_face(t, t0, t1, dist=(10, 8.0), side=-2.0, dz=-3.0, lens=26)
    elif n == 238:  # Bea ran.
        hide_all_but(['bea', 'giant', 'gus', 'me']); sitting_geese(t); ring_people(t, ['gus', 'me'], {'gus': 'evil', 'me': 'shock'})
        a = bea_run1(t, 'scream'); ap = ang(1); giant_reach(t, ring(ap, RS).to_3d() + V(0, 0, 2.6), Vector((math.cos(ap), math.sin(ap))), 'evil', lift=2.0)
        bp = head(bea); cam_at(push(t, t0, t1, ring(a - 0.55, RB - 2.0).to_3d() + V(0, 0, 2.0), ring(a - 0.45, RB - 2.0).to_3d() + V(0, 0, 2.0)), bp + V(0, 0, -0.3), lens=26, fstop=2.2)
    elif n in (240, 245, 253, 257):  # The giant ran after her. One step for him was twenty for her. His shadow covered her. His hand came down.
        hide_all_but(['bea', 'giant', 'gus', 'me']); sitting_geese(t); ring_people(t, ['gus', 'me'], {'gus': 'evil', 'me': 'scream'})
        a = bea_run1(t, 'scream'); giant_chase1(t, 'evil'); bp = head(bea); gp = g.root.location.copy()
        if n == 240: cam_at(push(t, t0, t1, ring(a - 0.25, 22).to_3d() + V(0, 0, 2.0), ring(a - 0.2, 21).to_3d() + V(0, 0, 2.2)), gp + V(0, 0, 11), lens=20, fstop=5)
        elif n == 245: cam_at(push(t, t0, t1, ring(a + 0.1, 30).to_3d() + V(0, 0, 3.0), ring(a + 0.05, 28).to_3d() + V(0, 0, 3.0)), ring(a + 0.15, 11.5).to_3d() + V(0, 0, 7), lens=22, fstop=6)
        elif n == 253: cam_at(push(t, t0, t1, ring(a - 0.42, RB - 0.2).to_3d() + V(0, 0, 1.6), ring(a - 0.36, RB - 0.2).to_3d() + V(0, 0, 1.5)), bp + V(0, 0, 2.5), lens=24, fstop=2.4)
        else: cam_at(push(t, t0, t1, ring(a - 0.3, RB - 2.6).to_3d() + V(0, 0, 0.9), ring(a - 0.26, RB - 2.4).to_3d() + V(0, 0, 0.9)), bp + V(0, 0, 4.0), lens=20, fstop=3)
    elif n in (261, 267):  # So I did the dumbest thing I have ever done.
        hide_all_but(['me', 'bea', 'giant', 'gus']); sitting_geese(t); ring_people(t, ['gus'], {'gus': 'evil'}); bea_run1(t); giant_chase1(t)
        u = ramp(t, w(267) + 0.1, 0.35) if n == 267 else 0.0
        sit_at(me, t, 14, 'determined', k=1 - u, head=(-0.1, 0.0))
        in_cam(t, t0, t1, 14, r=(1.7, 1.3), z=(2.0, 2.2), dz=0.25 + 1.0 * u, lens=34, side=0.15)
    elif n in (271, 275):  # I jumped up and tapped the giant's leg.
        hide_all_but(['me', 'bea', 'giant']); sitting_geese(t); bea_run1(t); giant_chase1(t, 'evil' if n == 271 else 'shock')
        gp = g.root.location.copy(); legp = gp + (ring(ang(14) + 0.5, RS).to_3d() - gp).normalized() * 3.7; legp.z = 0.3; s0 = spot(14)
        tl = w(275) + 0.1
        if t < tl: run(me, t, s0.x, s0.y, legp.x, legp.y, w(271), tl, 'determined', ph=0.36)
        else:
            u = pulse(t, tl, tl + 0.35, 0.12); place(me, legp.x, legp.y, yaw_to(*(gp - legp).xy)); stand(me, t, 'angry', arms=((lerp(0.4, 1.5, u), 0.05), (0.05, 0.1)), head=(-0.5, 0))
            touch('me', 'giant')
        mp = head(me)
        if n == 271: cam_at(push(t, t0, t1, ring(ang(14) + 0.6, 10).to_3d() + V(0, 0, 2.2), ring(ang(14) + 0.5, 10.4).to_3d() + V(0, 0, 2.2)), mp + V(0, 0, -0.4), lens=24, fstop=2.6)
        else:
            side = Vector((-(gp - legp).y, (gp - legp).x, 0)).normalized(); dg = (gp - legp).normalized()
            rg_ = Vector((dg.x * math.cos(-1.2) - dg.y * math.sin(-1.2), dg.x * math.sin(-1.2) + dg.y * math.cos(-1.2), 0)); cam_at(push(t, t0, t1, legp - dg * 7.5 + side * 2.5 + V(0, 0, 3.0), legp - dg * 6.8 + side * 2.2 + V(0, 0, 3.0)), legp + dg * 1.5 + V(0, 0, 4.0), lens=22, fstop=3.5)
    elif n in (279, 280):  # "Goose!" I yelled.
        hide_all_but(['me', 'bea', 'giant']); sitting_geese(t); bea_run1(t)
        gp0 = ring(A_G1, RG); ap = gp0 - ring(A_B1, RB); giant_reach(t, head_top(bea), ap, 'evil' if n == 279 else 'shock', lift=1.6)
        gp = g.root.location.copy(); legp = gp + (ring(ang(14) + 0.5, RS).to_3d() - gp).normalized() * 3.7; legp.z = 0.3
        place(me, legp.x, legp.y, yaw_to(*(gp - legp).xy) + (1.2 if n == 279 else 0.0)); act(me, t, 'point', 'scream', head=(-0.6, -0.9 if n == 279 else 0)); me.arms[1].rotation_euler = (2.7, 0, 0)
        if n == 279:
            mp = head(me); dg = (gp - legp).normalized(); sd_ = Vector((-dg.y, dg.x, 0))
            fm = fwd_of(me); cam_at(push(t, t0, t1, mp + fm * 3.4 + V(0, 0, -0.7), mp + fm * 3.0 + V(0, 0, -0.7)), mp + V(0, 0, 0.5), lens=24, fstop=2.0)
        else: g_face(t, t0, t1, dist=(10.5, 9.0), side=1.5, dz=-3.2, lens=26)
    elif n == 282:  # Everybody gasped.
        hide_all_but(['gus', 'otto', 'dad', 'kim']); sitting_geese(t, kim_goose=True); helmet()
        ring_people(t, ['gus', 'otto', 'dad'], {'gus': 'shock', 'otto': 'shock', 'dad': 'shock'}, heads={'gus': (-0.3, -0.6), 'otto': (-0.2, 0.5), 'dad': (-0.2, 0.4)})
        for k_ in ('gus', 'otto', 'dad'): C[k_].root.location.z += 0.15 * pulse(t, t0 + 0.1, t0 + 0.3, 0.08)
        in_cam(t, t0, t1, 0, r=(-2.5, -3.0), z=(2.4, 2.3), dz=-0.6, lens=20, side=0.0)
    elif n in (284, 289, 292, 295):  # Nobody had ever made the giant the goose. Rules are rules. He had to chase me instead.
        hide_all_but(['me', 'giant', 'otto']); sitting_geese(t); ring_people(t, ['otto'], {'otto': 'shock'})
        gp0 = ring(A_G1, RG); ap = gp0 - ring(A_B1, RB)
        u = ramp(t, w(296), 0.6) if n == 295 else 0.0
        giant_reach(t, head_top(bea) if False else ring(A_B1, RB).to_3d() + V(0, 0, 2.5), ap, {284: 'shock', 289: 'shock', 292: 'flat', 295: 'evil'}[n], lift=lerp(2.0, 6.0, u))
        gp = g.root.location.copy(); legp = gp + (ring(ang(14) + 0.5, RS).to_3d() - gp).normalized() * 3.7; legp.z = 0.3
        place(me, legp.x, legp.y, yaw_to(*(gp - legp).xy)); stand(me, t, 'determined' if n < 295 else 'scream', head=(-0.5, 0))
        if n == 292: g.set_face('flat' if t < w(294) else 'evil')
        if n == 284: g_low(t, t0, t1, r=3.5, z=1.0, tgt_dz=-6, lens=18)
        elif n == 289: g_face(t, t0, t1, dist=(9.5, 8.0), side=-1.8, dz=-2.6, lens=28)
        elif n == 292: g_face(t, t0, t1, dist=(8.5, 7.5), side=1.2, dz=-2.2, lens=32)
        else:
            mp = head(me); bk = (legp - gp).normalized()
            cam_at(push(t, t0, t1, mp + bk * 5 + V(0, 0, 0.4) + Vector((-bk.y, bk.x, 0)) * 2.5, mp + bk * 4.2 + V(0, 0, 0.5) + Vector((-bk.y, bk.x, 0)) * 2.2), mp + V(0, 0, 3.0), lens=20, fstop=3)
    elif n in (301, 303, 308):  # I ran. I made it half way. Honk.
        hide_all_but(['me', 'giant']); sitting_geese(t)
        gp0 = ring(A_G1, RG); legp = gp0 + (ring(ang(14) + 0.5, RS) - gp0).normalized() * 3.7; a_l = math.atan2(legp.y - CC.y, legp.x - CC.x)
        tc = w(308)
        if t < tc: a = arc_run(me, t, RB, a_l, A_M1, w(301) - 0.1, tc, 'scream', ph=0.36)
        else:
            a = A_M1; q = ring(a, RB); place(me, q.x, q.y, tangent_yaw(a, -1)); stand(me, t, 'shock', arms=((2.55, 0.45), (2.55, 0.45)))
        q = ring(a, RB); gpos = ring(a + 0.5, RG)
        if n == 301: place(g, gpos.x, gpos.y, tangent_yaw(a + 0.5, -1)); run_pose(g, t, 0.95, 'evil', 0.18)
        else: giant_reach(t, head_top(me), gpos - q, 'evil', lift=lerp(4.5, 0.1, sm(span(t, w(303), tc))))
        if n == 308: feathers(0, t, tc, head(me), 0.9); stone(me, ramp(t, tc, 0.4), WHITE)
        mp = head(me)
        if n == 301: cam_at(push(t, t0, t1, ring(a - 0.55, RB + 0.3).to_3d() + V(0, 0, 2.0), ring(a - 0.45, RB + 0.3).to_3d() + V(0, 0, 2.0)), mp, lens=26, fstop=2.2)
        elif n == 303: cam_at(push(t, t0, t1, ring(a - 0.8, RB - 1.5).to_3d() + V(0, 0, 1.2), ring(a - 0.7, RB - 1.5).to_3d() + V(0, 0, 1.2)), mp + V(0, 0, 3.0), lens=20, fstop=3)
        else: cam_at(push(t, t0, t1, mp + fwd_of(me) * 4.2 + V(0, 0, 0.2), mp + fwd_of(me) * 3.4 + V(0, 0, 0.2)), mp, lens=30, fstop=1.8)
    elif n in (309, 310, 312):  # Feathers. A beak. I was a goose.
        hide_all_but(['me']); sitting_geese(t); q = ring(A_M1, RB); yw = tangent_yaw(A_M1, -1)
        if n == 312:
            place(me, q.x, q.y, yw); stand(me, t, 'shock'); stone(me, 1.0, WHITE)
            to_goose(me, MEG, t, w(312) + 0.1, q.x, q.y, yw, 1, face='shock'); on_head(BEAK_ME, me, (0, 0.55, -0.15))
            cam_at(push(t, t0, t1, q.to_3d() + V(0, 0, 3.6) + Vector((-math.sin(yw), math.cos(yw), 0)) * 7.0, q.to_3d() + V(0, 0, 3.4) + Vector((-math.sin(yw), math.cos(yw), 0)) * 6.2), q.to_3d() + V(0, 0, 3.0), lens=26, fstop=2.2)
        else:
            place(me, q.x, q.y, yw); stand(me, t, 'shock' if n == 309 else 'cry', arms=((0.4, 0.5), (0.4, 0.5)) if n == 309 else ((0.1, 0.2), (0.1, 0.2)))
            stone(me, 1.0, WHITE); feathers(0, t, w(308), head(me), 0.9)
            if n == 310: on_head(BEAK_ME, me, (0, 0.55, -0.15), k=ramp(t, t0 + 0.05, 0.3))
            close_up(me, t, t0, t1, side=0.4, dist=(5.4, 4.5), lens=34, fstop=1.6)
    elif n in (316, 326):  # Bea stood in the middle of the circle and cried. Then she wiped her nose.
        hide_all_but(['bea', 'giant', 'gus', 'otto', 'dad']); sitting_geese(t); goose_at(MEG, *ring(A_M1, RB).xy, tangent_yaw(A_M1, -1), t)
        ring_people(t, ['gus', 'otto', 'dad'], {'gus': 'smug', 'otto': 'sad', 'dad': 'sad'}); helmet()
        gp = giant_spot_after(); giant_stand(t, gp.x, gp.y, yaw_to(*(CC - gp)), 'smug', head=(0.6, 0))
        place(bea, CC.x, CC.y, yaw_to(0, 1))
        if n == 316: stand(bea, t, 'cry', head=(0.15, 0)); bounce(bea, t, 0.04, 9); cam_at(push(t, t0, t1, V(CC.x + 4, CC.y + 7.5, 3.4), V(CC.x + 3, CC.y + 6, 3.0)), V(CC.x, CC.y, 2.0), lens=24, fstop=3)
        else: wipe(bea, t, t0 + 0.1, 'sad'); close_up(bea, t, t0, t1, side=-0.4, dist=(6.0, 5.0), lens=34)
    elif n in (331, 337, 343):  # She walked up to the giant. And she tapped his leg too. "Goose," she said.
        hide_all_but(['bea', 'giant']); sitting_geese(t); goose_at(MEG, *ring(A_M1, RB).xy, tangent_yaw(A_M1, -1), t)
        gp = giant_spot_after(); giant_stand(t, gp.x, gp.y, yaw_to(*(CC - gp)), 'smug' if n < 343 else 'shock', head=(0.75, 0))
        legp = gp + (CC - gp).normalized() * 3.6; tw = w(339) - 0.1
        if t < tw: walk(bea, t, CC.x, CC.y, legp.x, legp.y, w(331), tw, 'determined')
        else:
            u = pulse(t, w(339), w(339) + 0.4, 0.12) if n == 337 else 0.0; place(bea, legp.x, legp.y, yaw_to(*(gp - legp)))
            stand(bea, t, 'determined', arms=((lerp(0.3, 1.5, u), 0.05), (0.05, 0.1)), head=(-0.6 if n == 343 else -0.45, 0)); touch('bea', 'giant')
        bp = head(bea)
        if n == 331: cam_at(push(t, t0, t1, V(CC.x, CC.y, 0) + (CC - gp).normalized().to_3d() * 5 + V(0, 0, 2.2), V(CC.x, CC.y, 0) + (CC - gp).normalized().to_3d() * 4 + V(0, 0, 2.2)), bp + V(0, 0, 1.0), lens=22, fstop=3)
        elif n == 337:
            sd = Vector((-(gp - legp).y, (gp - legp).x, 0)).normalized().to_3d(); dg = (gp - legp).normalized().to_3d(); cam_at(push(t, t0, t1, legp.to_3d() + dg * 1.4 + sd * 1.6 + V(0, 0, 3.6), legp.to_3d() + dg * 1.4 + sd * 1.4 + V(0, 0, 3.4)), bp + V(0, 0, -0.4), lens=24, fstop=2.4)
        else:
            dg = (gp - legp).normalized().to_3d(); sd = Vector((-dg.y, dg.x, 0)); cam_at(push(t, t0, t1, legp.to_3d() + dg * 1.4 - sd * 1.0 + V(0, 0, 3.4), legp.to_3d() + dg * 1.4 - sd * 0.8 + V(0, 0, 3.2)), bp, lens=26, fstop=1.8)
    elif n in (346, 349):  # And she ran. The giant laughed and ran after her.
        hide_all_but(['bea', 'giant']); sitting_geese(t); goose_at(MEG, *ring(A_M1, RB).xy, tangent_yaw(A_M1, -1), t)
        bea2(t); a = a_bea2(t)
        if n == 346:
            gp = giant_spot_after(); giant_stand(t, gp.x, gp.y, yaw_to(*(CC - gp)), 'shock', head=(0.7, 0))
            cam_at(push(t, t0, t1, ring(a + 0.55, RB + 0.5).to_3d() + V(0, 0, 1.8), ring(a + 0.5, RB + 0.5).to_3d() + V(0, 0, 1.8)), head(bea), lens=26, fstop=2.2)
        else:
            giant_trip(t, 'laugh'); hp = head(g)
            cam_at(push(t, t0, t1, ring(a_gi2(t) + 0.5, 22).to_3d() + V(0, 0, 3), ring(a_gi2(t) + 0.45, 21).to_3d() + V(0, 0, 3.2)), hp + V(0, 0, -5), lens=20, fstop=5)
    elif n in (356, 362, 365):  # Then the eleven geese stood up. All at once. And me.
        hide_all_but(['bea', 'giant', 'gus', 'otto', 'dad']); bea2(t); giant_trip(t); ring_people(t, ['gus', 'otto', 'dad'], {'gus': 'shock', 'otto': 'shock', 'dad': 'shock'}); helmet()
        st = ramp(t, w(360), 0.2)
        for n_, j in enumerate(GSPOT):
            if j in (6, 7, 8, 9, 10): continue
            q = spot(j); goose_at(GE[n_ + 1], q.x, q.y, inward(j) + math.pi * st, t, sit=st < 0.5, flap=pulse(t, w(360), w(360) + 0.6, 0.1))
        line_geese(t); mq = ring(A_M1, RB)
        if n == 356: cam_at(push(t, t0, t1, V(CC.x + 4, CC.y - 21, 17), V(CC.x + 3.5, CC.y - 19, 15.5)), V(CC.x, CC.y, 1.5), lens=22, fstop=6)
        elif n == 362: in_cam(t, t0, t1, 9, r=(2.2, 1.6), z=(1.2, 1.2), dz=-0.6, lens=20, side=0.0)
        else: ow = (mq - CC).normalized().to_3d(); sw_ = Vector((-ow.y, ow.x, 0)); cam_at(push(t, t0, t1, mq.to_3d() + ow * 4.8 + sw_ * 1.2 + V(0, 0, 1.6), mq.to_3d() + ow * 4.2 + sw_ * 1.0 + V(0, 0, 1.6)), mq.to_3d() + V(0, 0, 2.0), lens=28, fstop=2.0)
    elif n == 367:  # Twelve geese waddled right into his path.
        hide_all_but(['bea', 'giant']); bea2(t); giant_trip(t)
        sitting_geese(t, skip=(6, 7, 8, 9, 10)); line_geese(t)
        lp = line_pos(2); cam_at(push(t, t0, t1, ring(A_LINE + 0.55, 15.5).to_3d() + V(0, 0, 2.0), ring(A_LINE + 0.5, 15.0).to_3d() + V(0, 0, 2.2)), lp.to_3d() + V(0, 0, 4.0), lens=20, fstop=5)
    elif n in (374, 377):  # The giant tripped. The whole street shook.
        hide_all_but(['giant', 'bea', 'gus', 'otto']); sitting_geese(t, skip=(6, 7, 8, 9, 10)); line_geese(t); giant_trip(t, 'shock')
        bea2(t)
        ring_people(t, ['gus', 'otto'], {'gus': 'shock', 'otto': 'shock'})
        hit = w(377) - 0.05; sh = shake(t, 0.5 * pulse(t, hit, hit + 0.35, 0.05))
        for k_ in ('gus', 'otto'): C[k_].root.location.z += 0.35 * pulse(t, hit, hit + 0.15, 0.05)
        if n == 374: cam_at(push(t, t0, t1, ring(A_LINE - 0.2, 3.5).to_3d() + V(0, 0, 3.4), ring(A_LINE - 0.15, 4.0).to_3d() + V(0, 0, 3.2)), ring(A_LINE, RG).to_3d() + V(0, 0, 5.0), lens=18, fstop=6)
        else: cam_at(push(t, t0, t1, ring(A_LINE + 1.2, 30).to_3d() + V(0, 0, 9.0), ring(A_LINE + 1.15, 29).to_3d() + V(0, 0, 8.5)) + sh, ring(A_LINE + 0.2, 15).to_3d() + V(0, 0, 2.0), lens=20, fstop=6)
    elif n in (381, 389):  # And Bea sat down in the empty spot. She had beaten him.
        hide_all_but(['bea', 'me' if False else 'bea', 'gus', 'otto']); sitting_geese(t, skip=(6, 7, 8, 9, 10)); ring_people(t, ['gus', 'otto'], {'gus': 'angry', 'otto': 'happy'})
        for i_ in range(len(LINE)): q = scattered(i_); goose_at(line_goose(i_), q.x, q.y, tangent_yaw(A_LINE, -1), t)
        u = ramp(t, w(383), 0.4) if n == 381 else 1.0
        if t < T_R2E: bea2(t)
        else: sit_at(bea, t, 14, 'laugh' if n == 389 else 'determined', k=u)
        if n == 389: bounce(bea, t, 0.08, 7)
        if n == 381: cam_at(push(t, t0, t1, V(CC.x, CC.y, 0) + (spot(14) - CC).normalized().to_3d() * -1.0 + V(0, 0, 2.4), V(CC.x, CC.y, 0) + (spot(14) - CC).normalized().to_3d() * 0.5 + V(0, 0, 2.2)), spot(14).to_3d() + V(0, 0, 1.8), lens=24, fstop=2.6)
        else: in_cam(t, t0, t1, 14, r=(2.0, 1.5), z=(1.9, 1.9), dz=0.2, lens=34, side=0.2)
    elif n in (393, 402, 406, 411):  # The giant sat up and looked at his hands. White. Feathers. A beak.
        hide_all_but(['giant']); (x, y), yw = GSIT[0].xy, GSIT[1]
        for i_ in range(len(LINE)): q = scattered(i_); goose_at(line_goose(i_), q.x, q.y, tangent_yaw(A_LINE, -1), t)
        ah = (1.25, 0.35) if n != 393 else (lerp(0.25, 1.25, ramp(t, t0 + 0.2, 0.6)), 0.35)
        giant_sit(t, x, y, yw, {393: 'shock', 402: 'shock', 406: 'scream', 411: 'cry'}[n], arms=(ah, ah), head=(0.45, 0))
        wk = {393: 0.0, 402: ramp(t, t0, 1.0) * 0.45, 406: 0.45 + 0.35 * ramp(t, t0, 1.0), 411: 0.8 + 0.2 * ramp(t, t0, 1.0)}[n]
        stone(g, wk, WHITE)
        if n == 406:
            bpy.context.view_layer.update()
            for si, ai in ((0, 0), (1, 1)): feathers(si, t, t0 + 0.1 + 0.2 * si, g.arms[ai].matrix_world @ Vector((0, 0, -1.2)), 3.0)
        if n == 411: on_head(BEAK_G, g, (0, 0.55, -0.15), k=ramp(t, t0 + 0.2, 0.8))
        if n in (393, 411): g_face(t, t0, t1, dist=(11, 9.5), side=-2.5 if n == 393 else 2.0, dz=-2.0, lens=28)
        else:
            bpy.context.view_layer.update(); hp = head(g); f_ = Vector((-math.sin(yw), math.cos(yw), 0)); r_ = Vector((math.cos(yw), math.sin(yw), 0))
            cam_at(push(t, t0, t1, hp + f_ * 17 + r_ * (3.0 if n == 402 else -3.0) + V(0, 0, -3.5), hp + f_ * 15 + r_ * (2.6 if n == 402 else -2.6) + V(0, 0, -3.2)), hp + V(0, 0, -3.0), lens=26, fstop=3)
    elif n == 419:  # Honk. (the giant pops into a giant goose)
        hide_all_but(['giant']); (x, y), yw = GSIT[0].xy, GSIT[1]; tp = t0 + 0.05
        if t < tp + 0.15:
            giant_sit(t, x, y, yw, 'cry', arms=((1.25, 0.35), (1.25, 0.35)), head=(0.45, 0)); stone(g, 1.0, WHITE); on_head(BEAK_G, g, (0, 0.55, -0.15)); size(g, max(0.05, 1 - ramp(t, tp, 0.15)))
        else: place(g, 0, -400, 0)
        k = ramp(t, tp + 0.17, 0.3)
        if k > 0: goose_at(GG, x, y, yw - 0.5, t, GGS * max(0.02, k), flap=0.6 * pulse(t, tp, tp + 0.8, 0.1))
        for si in range(3): feathers(si, t, tp + 0.08 * si, V(x, y, 6.0 + 2 * si), 3.5)
        cam_at(push(t, t0, t1, V(x, y, 0) + Vector((-math.sin(yw - 0.5), math.cos(yw - 0.5), 0)) * 24 + V(0, 0, 4), V(x, y, 0) + Vector((-math.sin(yw - 0.5), math.cos(yw - 0.5), 0)) * 22 + V(0, 0, 4)), V(x, y, 7), lens=22, fstop=6)
    elif n == 420:  # And one by one, the geese turned back into people.
        hide_all_but(['dale', 'price', 'mail', 'kim']); (x, y), yw = GSIT[0].xy, GSIT[1]; goose_at(GG, x, y, yw - 0.5, t, GGS)
        sitting_geese(t, skip=(6, 7, 8, 9, 10))
        for i_, k_ in enumerate(('kim', 'dale', 'price', 'mail')):
            q = scattered(i_); yq = yaw_to(*(CC - q)); place(C[k_], q.x, q.y, yq); stand(C[k_], t, 'happy'); bounce(C[k_], t, 0.08, 8)
            from_goose(C[k_], line_goose(i_), t, t0 + 0.3 + 0.35 * i_, q.x, q.y, yq, i_ % 4, face='happy')
        for i_ in (4, 5): q = scattered(i_); goose_at(line_goose(i_), q.x, q.y, tangent_yaw(A_LINE, -1), t)
        mid = scattered(1); cam_at(push(t, t0, t1, mid.to_3d() + (mid - CC).normalized().to_3d() * -9 + V(0, 0, 5), mid.to_3d() + (mid - CC).normalized().to_3d() * -8 + V(0, 0, 4.5)), mid.to_3d() + V(0, 0, 2), lens=20, fstop=5)
    elif n in (430, 432, 434, 436):  # Mr. Dale. Mrs. Price. The mailman. Me.
        who = {430: ('dale', 1), 432: ('price', 2), 434: ('mail', 3), 436: ('me', 5)}[n]
        hide_all_but([who[0]]); c = C[who[0]]; G = line_goose(who[1]); q = scattered(who[1]); yw = yaw_to(*(CC - q))
        tp = t0 + (0.02 if n == 436 else 0.12); place(c, q.x, q.y, yw); stand(c, t, 'shock' if t < tp + 0.4 else 'happy', arms=((0.3, 0.5), (0.3, 0.5))); bounce(c, t, 0.1, 8)
        from_goose(c, G, t, tp, q.x, q.y, yw, who[1] % 4, face='shock')
        f = Vector((-math.sin(yw), math.cos(yw), 0)); s = c.base
        cam_at(push(t, t0, t1, q.to_3d() + f * 6.2 * s + V(0, 0, 4.0 * s), q.to_3d() + f * 5.2 * s + V(0, 0, 4.0 * s)), q.to_3d() + V(0, 0, 4.0 * s), lens=30, fstop=2.0)
    # ================= the end =================
    elif n in (437, 443):  # Now, every Saturday, a goose plays Duck Duck Goose with our whole street.
        hide_all_but(list(END_RING)); end_ring(t, {'gus': 'nervous', 'bea': 'laugh'}); helmet()
        jf = 9 + 2.0 * span(t, w(437), w(459)); a = ang(jf); tgt = ring(a, RS).to_3d(); tgt.z = 5.4
        gg_reach(t, tgt, Vector((math.cos(a), math.sin(a))), lift=2.5 * (1 - bump(t, w(443) + 0.2, 0.25) - bump(t, w(444) + 0.15, 0.2)), waddle=0.6)
        if n == 437: cam_at(push(t, t0, t1, V(CC.x - 6, CC.y + 30, 18), V(CC.x - 5, CC.y + 27, 16)), V(CC.x, CC.y, 3), lens=22, fstop=6)
        else: cam_at(push(t, t0, t1, V(CC.x, CC.y, 0) + (CC - ring(a, 1)).normalized().to_3d() * -1.5 + V(0, 0, 1.3), V(CC.x, CC.y, 0) + V(0, 0, 1.4)), goose_beak(GG) + V(0, 0, 3), lens=20, fstop=4)
    elif n == 450:  # A very big goose: low, it honks
        hide_all_but(['bea', 'me', 'gus']); end_ring(t, {'gus': 'nervous', 'bea': 'laugh', 'me': 'happy'}, skip=('dad', 'kim', 'dale', 'price', 'mail', 'otto'))
        jf = 9 + 2.0 * span(t, w(437), w(459)); a = ang(jf); tgt = ring(a, RS).to_3d(); tgt.z = 5.4
        gg_reach(t, tgt, Vector((math.cos(a), math.sin(a))), lift=4.5 + 1.5 * pulse(t, t0 + 0.3, t0 + 0.8, 0.15), waddle=0.6)
        for c in C.values():
            if c.root.location.y > -300 and c.name != 'giant': pass
        bk = goose_beak(GG); cam_at(push(t, t0, t1, ring(a + math.pi, 3.0).to_3d() + V(0, 0, 0.8), ring(a + math.pi, 2.4).to_3d() + V(0, 0, 0.9)), bk + V(0, 0, -1.0), lens=18, fstop=4)
    elif n == 454:  # He still taps our heads: the beak on Kim's head
        hide_all_but(['kim', 'otto', 'dad']); end_ring(t, {'kim': 'nervous', 'otto': 'squint', 'dad': 'smug'}, skip=('gus', 'bea', 'me', 'dale', 'price', 'mail')); helmet()
        a = ang(6); gg_reach(t, head_top(kim), Vector((math.cos(a), math.sin(a))), lift=2.0 * (1 - bump(t, w(456) + 0.15, 0.25)))
        in_cam(t, t0, t1, 6, r=(2.8, 2.3), z=(1.5, 1.5), dz=1.6, lens=24, side=0.25)
    elif n in (459, 467):  # But only one of us ever gets picked. Gus.
        hide_all_but(['gus', 'bea', 'me']); end_ring(t, {'gus': 'nervous' if n == 459 else 'scream', 'bea': 'laugh', 'me': 'happy'}, skip=('dad', 'kim', 'dale', 'price', 'mail', 'otto'))
        a = ang(0); lf = 2.2 if n == 459 else 2.2 * (1 - bump(t, w(467) + 0.25, 0.25))
        gg_reach(t, head_top(gus), Vector((math.cos(a), math.sin(a))), lift=lf)
        if n == 467: gus.root.location.z -= 0.3 * bump(t, w(467) + 0.25, 0.3)
        in_cam(t, t0, t1, 0, r=(2.4, 1.8) if n == 459 else (1.6, 1.2), z=(1.8, 1.8), dz=0.6 if n == 459 else 0.35, lens=26 if n == 459 else 34, side=-0.2)
    else:
        hide_all_but([])
