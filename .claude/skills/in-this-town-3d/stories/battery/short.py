# "In this town, everyone has a battery over their head." The first Short on the Maple Hollow base
# (brandbook 02.12.2026): recurring family, 7 places, the rule on screen (a battery over every head).
CAST = {
    'max': dict(top='sweater', top_fab=fab_stripes((0.98, 0.78, 0.08), (0.1, 0.32, 0.85), 1.7, 81), rib=(0.08, 0.25, 0.7), sleeve='long',
                pants='jeans', pants_fab=fab_tile('denim', None, 2.6), shoes='white', hair='messy', hair_rgb=(0.95, 0.32, 0.04),
                face='flat', seed=81, skin='light'),
    'bea': dict(top='sweater', top_fab=fab_flat((0.98, 0.35, 0.62), 0.03, 82), rib=(0.9, 0.25, 0.5), sleeve='long', hood=True,
                pants='track', stripe=(0.98, 0.98, 0.98), pants_fab=fab_flat((0.98, 0.35, 0.62), 0.03, 83), shoes='white',
                hair='pigtails', hair_rgb=(0.3, 0.14, 0.05), cat_ears=(0.98, 0.35, 0.62), face='laugh', seed=82, skin='light'),
    'dad': dict(top='shirt', top_fab=fab_tile('plaid_red', None, 2.2), sleeve='long', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                shoes='brown', hair='horseshoe', hair_rgb=(0.3, 0.14, 0.05), hat='cap', hat_rgb=(0.08, 0.14, 0.38), face='grin', seed=84, skin='light'),
    'mom': dict(top='sweater', top_fab=fab_knit((0.12, 0.5, 0.3), (0.95, 0.9, 0.78), (0.85, 0.2, 0.15)), rib=(0.1, 0.4, 0.24), sleeve='long',
                pants='slacks', pants_fab=fab_flat((0.25, 0.2, 0.17), 0.05, 85), shoes='brown', hair='long', hair_rgb=(0.45, 0.2, 0.07),
                face='laugh', seed=85, skin='light'),
    'gus': dict(top='sweater', top_fab=fab_knit((0.55, 0.5, 0.42), (0.35, 0.28, 0.2), (0.8, 0.7, 0.2)), rib=(0.3, 0.25, 0.2), sleeve='long',
                pants='slacks', pants_fab=fab_flat((0.3, 0.3, 0.33), 0.05, 86), shoes='black', hair='horseshoe', hair_rgb=(0.9, 0.9, 0.88),
                glasses=True, glasses_rgb=(0.1, 0.1, 0.1), face='angry', seed=86, skin='light'),
    'kim': dict(top='sweater', top_fab=fab_flat((0.98, 0.45, 0.06), 0.03, 87), rib=(0.15, 0.15, 0.17), sleeve='long', pants='jeans',
                pants_fab=fab_tile('denim', (0.7, 0.7, 0.85), 2.6), shoes='black', hair='long', hair_rgb=(0.05, 0.04, 0.035), backpack=(0.15, 0.55, 0.75),
                face='grin', seed=87, skin='tan'),
    'pell': dict(top='sweater', top_fab=fab_flat((0.55, 0.3, 0.75), 0.05, 88), rib=(0.45, 0.22, 0.62), sleeve='long', pants='slacks',
                 pants_fab=fab_flat((0.85, 0.82, 0.75), 0.04, 89), shoes='white', hair='perm', hair_rgb=(0.85, 0.85, 0.88), glasses=True,
                 glasses_rgb=(0.8, 0.1, 0.5), face='laugh', seed=88, skin='light'),
    'ortiz': dict(top='shirt', top_fab=fab_flat((0.2, 0.65, 0.55), 0.03, 90), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', (0.8, 0.85, 1.0), 2.6),
                  shoes='brown', hair='swoop', hair_rgb=(0.06, 0.045, 0.035), face='laugh', seed=90, skin='brown'),
    'weather': dict(top='suit', top_fab=fab_flat((0.1, 0.18, 0.45), 0.03, 91), tie=(0.85, 0.1, 0.1), sleeve='long', pants='slacks',
                    pants_fab=fab_flat((0.1, 0.18, 0.45), 0.03, 92), shoes='black', hair='swoop', hair_rgb=(0.75, 0.6, 0.35), face='cry', seed=91, skin='tan'),
    'coat1': dict(top='shirt', top_fab=fab_flat((0.96, 0.96, 0.96), 0.02, 93), sleeve='long', pants='slacks', pants_fab=fab_flat((0.92, 0.92, 0.93), 0.02, 94),
                  shoes='white', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), glasses=True, glasses_rgb=(0.05, 0.05, 0.05), face='smile', seed=93, skin='light'),
    'coat2': dict(top='shirt', top_fab=fab_flat((0.96, 0.96, 0.96), 0.02, 95), sleeve='long', pants='slacks', pants_fab=fab_flat((0.92, 0.92, 0.93), 0.02, 96),
                  shoes='white', hair='horseshoe', hair_rgb=(0.3, 0.14, 0.05), face='smile', seed=95, skin='tan'),
    't1': dict(top='suit', top_fab=fab_flat((0.05, 0.05, 0.06), 0.03, 97), tie=(0.05, 0.05, 0.05), sleeve='long', pants='slacks',
               pants_fab=fab_flat((0.05, 0.05, 0.06), 0.03, 98), shoes='black', hair='horseshoe', hair_rgb=(0.4, 0.3, 0.2), face='grin', seed=97, skin='light'),
    't2': dict(top='tee', top_fab=fab_flat((0.95, 0.85, 0.2), 0.02, 99), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
               shoes='white', hair='curly', hair_rgb=(0.06, 0.045, 0.035), face='happy', seed=99, skin='brown'),
    't3': dict(top='shirt', top_fab=fab_tile('check_blue', None, 2.2), sleeve='short', pants='slacks', pants_fab=fab_flat((0.6, 0.5, 0.35), 0.04, 100),
               shoes='brown', hair='long', hair_rgb=(0.95, 0.28, 0.03), face='smile', seed=100, skin='light'),
    't4': dict(top='tank', top_fab=fab_flat((0.85, 0.15, 0.2), 0.02, 101), trim=(0.95, 0.95, 0.95), under=(0.95, 0.95, 0.95), sleeve='none', pants='track',
               stripe=(0.95, 0.95, 0.95), pants_fab=fab_flat((0.1, 0.1, 0.12), 0.03, 102), shoes='white', hair='messy', hair_rgb=(0.3, 0.14, 0.05),
               face='grin', seed=101, skin='tan'),
}
SCALE = {'max': 0.78, 'bea': 0.62, 'kim': 0.8, 'gus': 0.94, 'pell': 0.9, 't2': 0.8}
MUSIC = 'playful'
END_T = 129.2

# ---------------- places and props ----------------
K, RM, SF, HW, CL, DT, OU = (SET[k] for k in ('kitchen', 'kids', 'school', 'hallway', 'classroom', 'downtown', 'outskirts'))
WS = Vector((4200, 0, 0))  # the weather studio (built here)
def V(x, y, z=0.0): return Vector((x, y, z))
def fwd_of(c): yaw = c.root.rotation_euler.z; return Vector((-math.sin(yaw), math.cos(yaw), 0))
def hp(c): return head_pos(c)

PROPS = {}
def _props():
    m_mail = flat('p_mail', (0.15, 0.3, 0.75), 0.4); m_post = wood('p_mpost', (0.55, 0.36, 0.18))
    PROPS['mailbox'] = [box('p_mailpost', (0.45, 0.45, 3.6), V(9, -4.2, 1.8), m_post, 0.03),
                        box('p_mailbox', (1.3, 2.2, 1.3), V(9, -4.2, 4.1), m_mail, 0.3),
                        box('p_flag', (0.12, 0.6, 1.0), V(9.75, -4.6, 4.6), flat('p_flagm', (0.9, 0.1, 0.1), 0.4), 0.02)]
    PROPS['book'] = box('p_book', (1.2, 0.3, 1.5), V(0, 0, -500), flat('p_bookm', (0.95, 0.75, 0.1), 0.5), 0.04)
    PROPS['spoon'] = box('p_spoon', (0.18, 0.18, 1.3), V(0, 0, -500), flat('p_spoonm', (0.8, 0.82, 0.85), 0.15), 0.05)
    PROPS['tablet'] = box('p_tablet', (1.6, 0.12, 1.1), V(0, 0, -500), emis('p_tabm', (0.35, 0.65, 1.0), 1.2), 0.05)
    PROPS['phone'] = box('p_phone', (0.6, 0.1, 1.05), V(0, 0, -500), emis('p_phm', (0.4, 0.9, 0.6), 1.2), 0.04)
    sign('p_taxes', 'TAXES', K + V(4, 1.5, 3.9), 2.4, 1.0, board_rgb=(0.98, 0.98, 0.95), ink=(0.1, 0.1, 0.1), post=False)
    bpy.data.objects['p_taxes'].rotation_euler = (math.radians(-80), 0, 0)
    # classroom: the outlet the low-battery kids sit next to, and the board
    SET_BOARD.data.body = 'LOW BATTERY\nFRONT ROW'
    box('p_outpost', (0.5, 0.5, 3.0), CL + V(-13.4, -4.0, 1.5), flat('p_opm', (0.85, 0.85, 0.88), 0.4), 0.05)
    box('p_outlet', (1.0, 0.3, 1.4), CL + V(-13.4, -3.75, 3.4), flat('p_olm', (0.98, 0.98, 0.95), 0.3), 0.08)
    for dx in (-0.2, 0.2): box(f'p_slot{dx}', (0.08, 0.1, 0.35), CL + V(-13.4 + dx, -3.58, 3.55), flat('p_slm', (0.05, 0.05, 0.05), 0.5), 0)
    # hallway rule sign
    sign('p_nohug', 'NO HUGGING\nTOO MUCH CHARGE', HW + V(6, -8.55, 10.5), 11, 2.6, board_rgb=(0.98, 0.95, 0.4), ink=(0.85, 0.08, 0.08), post=False)
    # school crossing: Gus's STOP sign
    st = cyl('p_stop', 1.3, 0.15, SF + V(6.6, 4.3, 5.6), flat('p_stopm', (0.85, 0.08, 0.08), 0.5), rot=(math.pi / 2, 0, 0), seg=8)
    st.rotation_euler = (math.pi / 2, math.radians(22.5), 0)
    text3d('p_stopt', 'STOP', SF + V(6.6, 4.42, 5.6), 0.62, flat('p_stoptm', (1, 1, 1), 0.4))
    box('p_stoppole', (0.2, 0.2, 5.0), SF + V(6.6, 4.2, 2.5), flat('p_spm', (0.8, 0.8, 0.8), 0.3), 0.02)
    # outskirts: the power plant and the Recharge Center (the barn)
    sign('p_plant', 'MAPLE HOLLOW POWER\nCHARGE DAY: FRIDAY', OU + V(-6, -10, 6.0), 14, 5, board_rgb=(0.1, 0.2, 0.45), ink=(1.0, 0.85, 0.15))
    sign('p_rc', 'RECHARGE CENTER', OU + V(34, -36.6, 15.5), 16, 2.6, board_rgb=(0.97, 0.97, 0.97), ink=(0.1, 0.45, 0.85), post=False)
    # downtown: the scanner arch (its light turns green or red) and a banner
    PROPS['scan_m'] = emis('p_scanl', (0.2, 0.9, 0.3), 3.0); pm = flat('p_scanp', (0.85, 0.87, 0.9), 0.25)
    PROPS['scan_pil'] = [box(f'p_scanpil{sx}', (1.0, 1.4, 9.5), DT + V(1 + sx * 6.0, -2, 4.75), pm, 0.15) for sx in (-1, 1)]
    box('p_scantop', (13.0, 1.4, 1.2), DT + V(1, -2, 9.9), pm, 0.15)
    box('p_scanlight', (11.2, 1.5, 0.5), DT + V(1, -2, 9.2), PROPS['scan_m'], 0.1)
    sign('p_cday', 'CHARGE DAY', DT + V(0, -1.2, 12.0), 9, 1.8, board_rgb=(0.1, 0.2, 0.45), ink=(1.0, 0.85, 0.15), post=False)
    # the weather studio: a blue map wall, LIVE and 1998
    box('w_floor', (60, 40, 1), WS + V(0, 0, -0.5), flat('w_floorm', (0.12, 0.12, 0.14), 0.6), 0)
    box('w_wall', (40, 1, 26), WS + V(0, -6, 13), emis('w_wallm', (0.12, 0.35, 0.85), 0.8), 0)
    for i, (x, z, r_) in enumerate(((-6, 11, 2.2), (5, 14, 3.0), (1, 7, 1.6))):
        ellipsoid(f'w_cloud{i}', (r_ * 1.6, 0.3, r_), WS + V(x, -5.4, z), emis(f'w_cm{i}', (0.95, 0.95, 1.0), 1.0))
    text3d('w_title', 'CHANNEL 9 WEATHER', WS + V(0, -5.3, 20), 1.6, emis('w_tm', (1, 1, 1), 1.4))
    box('w_live', (5.2, 0.3, 1.8), WS + V(-6.5, -5.2, 3.2), emis('w_livem', (0.9, 0.08, 0.08), 1.6), 0.08)
    text3d('w_livet', 'LIVE  1998', WS + V(-6.5, -5.0, 3.2), 0.8, emis('w_lt', (1, 1, 1), 1.6))
    area_light('w_key', WS + V(4, 10, 10), (10, 10), 9000, (1.0, 0.95, 0.9), rot=(math.radians(-60), 0, 0))
_props()
SOLIDS = SET_SOLIDS + PROPS['mailbox'] + PROPS['scan_pil']

def prop_at(name, c, fwd=1.1, up=-1.2, side=0.0, tilt=0.0):
    """Hold a prop in front of a character's chest."""
    o = PROPS[name]; h = hp(c); s = c.root.scale.x; f = fwd_of(c); rgt = Vector((f.y, -f.x, 0))
    o.location = h + (f * fwd + rgt * side + Vector((0, 0, up))) * s; o.rotation_euler = (tilt, 0, c.root.rotation_euler.z); o.scale = (s,) * 3

def props_off():
    for k in ('book', 'spoon', 'tablet', 'phone'): PROPS[k].location = (0, 0, -500)

def sit_on(c, t, x, y, yaw, seat, face=None, arms=((0.35, 0.12), (0.35, 0.12)), head=(0, 0)):
    place(c, x, y, yaw); stand(c, t, face, arms=arms, head=head)
    for L_ in c.legs: L_.rotation_euler = (1.55, 0, 0)
    s = c.root.scale.x; c.root.location.z = seat - 1.5 * s
    b = fwd_of(c) * (-0.25 * s); c.root.location.x += b.x; c.root.location.y += b.y

def lie(c, x, y, yaw, t, face, arms=((0.0, 0.25), (0.0, 0.25)), head=(0, 0)):
    place(c, x, y, yaw); stand(c, t, face, arms=arms, head=head, life=0.3)
    c.root.rotation_euler = (math.pi / 2, 0, yaw); c.root.location.z = 0.5 * c.root.scale.x + 0.05

def night(k):  # dims the kids' room for the night beats
    for nm, e0 in (('kids_key', 2600 * 34 * 26 / 900), ('kids_fill', 900 * 34 * 12 / 400)):
        o = bpy.data.objects.get(nm)
        if o: o.data.energy = e0 * (1 - 0.7 * k); o.data.color = (lerp(1.0, 0.55, k), lerp(0.95, 0.65, k), lerp(0.88, 1.0, k))

def sw(i): return w(i)
LV = lambda t, t0, t1, a, b: lerp(a, b, sm((t - t0) / max(1e-3, t1 - t0)))   # a battery value easing from a to b

# ---------------- the shots: (first word, staging) ----------------
def street_wide(t, t0, t1, v):
    hide_all_but(['pell', 'ortiz', 't2', 't3', 't4', 'max'])
    walk(C['pell'], t, -6, 0.5, 4, 0.5, t0 - 0.5, t1 + 1.5, 'laugh'); walk(C['t3'], t, 10, 1.5, 0, 1.5, t0 - 0.5, t1 + 1.5, 'happy')
    walk(C['t2'], t, -14, -0.5, -6, -0.5, t0 - 0.5, t1 + 1.5, 'grin'); walk(C['ortiz'], t, 16, 0.0, 9, 0.0, t0 - 0.5, t1 + 1.5, 'laugh')
    place(C['t4'], -3, 3.0, 0.2); stand(C['t4'], t, 'grin'); place(C['max'], 2.5, 3.2, -0.1); stand(C['max'], t, 'flat')
    for k_, p in (('pell', 91), ('t3', 88), ('t2', 97), ('ortiz', 94), ('t4', 79), ('max', 2)): bat(C[k_], p)
    if v == 0: aim(push(t, t0, t1, (2, 34, 13), (1.5, 22, 7.5)), (0.5, -2, 3.5), lens=22, fstop=5)
    else: aim(push(t, t0, t1, (-8, 15, 2.2), (-6, 13, 2.6)), (0, 0, 5.5), lens=20, fstop=4)

def max_close(t, t0, t1, v, face='flat', place_=('street',), pct=2):
    hide_all_but(['max']); place(C['max'], 0, 0.5, 0.0); stand(C['max'], t, face); bat(C['max'], pct)
    close_up(C['max'], t, t0, t1, side=(0.6 if v % 2 == 0 else -0.9), dist=(6.8, 5.8), up=0.9)

def bea_charge(t, t0, t1, v):
    hide_all_but(['bea', 'dad']); place(C['bea'], 0, 0.5, 0.15); stand(C['bea'], t, 'laugh'); bounce(C['bea'], t, 0.12, 9)
    place(C['dad'], -4.5, -1, -0.6); act(C['dad'], t, 'shrug', 'grin')
    bat(C['bea'], LV(t, t0, t1, 72, 100)); bat(C['dad'], 86)
    aim(push(t, t0, t1, (2.0, 7.2, 3.0), (1.6, 5.8, 3.2)), hp(C['bea']) + V(0, 0, 0.6), lens=32, fstop=1.8)

def gus_drain(t, t0, t1, v):
    hide_all_but(['gus']); place(C['gus'], 0, 0.5, -0.2); stand(C['gus'], t, 'sad' if v else 'angry', head=(0.15, 0))
    bat(C['gus'], LV(t, t0, t1, 15, 11))
    aim(push(t, t0, t1, (-2.0, 7.5, 3.6), (-1.6, 6.0, 3.9)), hp(C['gus']) + V(0, 0, 0.5), lens=32, fstop=1.8)

def power_off(t, t0, t1, v):
    hide_all_but(['t4', 't3']); place(C['t4'], 0, 0.5, 0.0); place(C['t3'], 4, 0.0, -0.8)
    k = sm((t - (t0 + 0.6)) / 0.5)
    stand(C['t4'], t, 'sad' if k < 0.5 else 'flat', life=1 - k); stone(C['t4'], k, rgb=(0.2, 0.21, 0.24))
    act(C['t3'], t, 'scared', 'shock'); bat(C['t4'], LV(t, t0, t0 + 0.8, 3, 0), flicker=1, t=t); bat(C['t3'], 64)
    aim(push(t, t0, t1, (1.5, 11, 3.2), (1.2, 8.5, 3.6)), V(1.2, 0.3, 3.8), lens=28, fstop=2.2)

def everyone_happy(t, t0, t1, v):
    hide_all_but(['pell', 'ortiz', 't2', 't3', 'dad', 'mom'])
    for i, (k_, x, pose, f) in enumerate((('dad', -8, 'cheer', 'grin'), ('mom', -4, 'wave', 'laugh'), ('t2', 0, 'cheer', 'grin'), ('t3', 4, 'flex', 'happy'),
                                          ('pell', 8, 'wave', 'laugh'), ('ortiz', 12, 'cheer', 'laugh'))):
        place(C[k_], x, 0.5 + (i % 2) * 1.2, 0.0); act(C[k_], t, pose, f, wiggle=(1 if pose == 'wave' else 0)); bat(C[k_], [88, 88, 97, 90, 91, 94][i])
    aim(push(t, t0, t1, (2, 19, 3.5), (2, 15, 4.0)), V(2, 0, 4.5), lens=22, fstop=4)

def pell_mailbox(t, t0, t1, v):
    hide_all_but(['pell']); place(C['pell'], 6.0, -2.4, -1.15); act(C['pell'], t, 'point' if v == 0 else 'cheer', 'laugh', wiggle=0.3); bounce(C['pell'], t, 0.08, 10)
    bat(C['pell'], 91)
    if v == 0: aim(push(t, t0, t1, (12.5, 5, 3.4), (11.0, 3.6, 3.7)), V(7.0, -3.3, 4.3), lens=24, fstop=2.5)
    else: aim(push(t, t0, t1, (10.0, 1.4, 4.3), (9.4, 0.8, 4.4)), hp(C['pell']) + V(0, 0, 0.7), lens=30, fstop=1.8)

def ortiz_book(t, t0, t1, v):
    hide_all_but(['ortiz']); sit_on(C['ortiz'], t, DT.x - 18, DT.y - 5.5, 0.0, 2.2, 'laugh', arms=((1.25, 0.05), (1.25, 0.05)), head=(0.1, 0))
    prop_at('book', C['ortiz'], 1.3, -1.6, tilt=-0.6); bat(C['ortiz'], 94)
    if v == 0: aim(push(t, t0, t1, DT + V(-14, 6, 3.5), DT + V(-15.5, 3.5, 4.0)), hp(C['ortiz']) + V(0, 0, -0.4), lens=28, fstop=2.2)
    else: aim(push(t, t0, t1, DT + V(-24, 10, 2.5), DT + V(-23, 8, 3.0)), DT + V(-18, -8, 5), lens=22, fstop=3.5)

def weather(t, t0, t1, v):
    hide_all_but(['weather']); place(C['weather'], WS.x + 2, WS.y, -0.25); act(C['weather'], t, 'facepalm' if v else 'rest', 'cry'); bat(C['weather'], LV(t, t0, t1, 40, 22))
    if v == 0: aim(push(t, t0, t1, WS + V(-1, 16, 5), WS + V(-0.5, 13, 5)), WS + V(0, -4, 6), lens=26, fstop=4)
    else: aim(push(t, t0, t1, WS + V(4, 7, 4.8), WS + V(3.4, 5.6, 4.9)), hp(C['weather']), lens=34, fstop=2)

def halloween(t, t0, t1, v):  # Max and Bea watching the clip, scared, in the kids room
    hide_all_but(['max', 'bea']); night(0.6)
    place(C['max'], RM.x - 1.8, RM.y + 3, 0.1); act(C['max'], t, 'scared', 'shock'); place(C['bea'], RM.x + 0.9, RM.y + 3.6, -0.1); act(C['bea'], t, 'scared', 'scream')
    bat(C['max'], 2); bat(C['bea'], 100)
    aim(push(t, t0, t1, RM + V(-0.4, 11.5, 3.4), RM + V(-0.4, 10.0, 3.6)), RM + V(-0.4, 3.2, 3.9), lens=24, fstop=2.2)

def kitchen_joke(t, t0, t1, v):
    hide_all_but(['dad', 'mom', 'max']); night(0)
    place(C['dad'], K.x + 8.5, K.y + 8.5, 0.6); place(C['mom'], K.x - 0.5, K.y + 8.5, -0.5); place(C['max'], K.x + 4, K.y + 9.2, 0.0)
    gesture(C['dad'], t, t0 + 0.1, 'shrug' if v != 1 else 'point', 'grin'); stand(C['max'], t, 'flat')
    act(C['mom'], t, 'facepalm' if v == 2 else 'rest', 'laugh', wiggle=0.3 if v == 2 else 0); bounce(C['mom'], t, 0.06 if v == 2 else 0, 10)
    bat(C['dad'], 86); bat(C['mom'], LV(t, t0, t1, 84, 88) if v == 2 else 84); bat(C['max'], 2)
    if v == 0: aim(push(t, t0, t1, K + V(5, 13.4, 6.0), K + V(4.6, 13.0, 5.4)), K + V(4, 4, 4.0), lens=18, fstop=3.5)
    elif v == 1: aim(push(t, t0, t1, K + V(6.6, 13.3, 4.4), K + V(7.0, 12.6, 4.6)), hp(C['dad']), lens=34, fstop=1.8)
    elif v == 2: aim(push(t, t0, t1, K + V(1.5, 13.3, 4.4), K + V(1.0, 12.7, 4.5)), hp(C['mom']), lens=34, fstop=1.8)
    else: aim(push(t, t0, t1, K + V(4.6, 13.3, 3.6), K + V(4.4, 12.8, 3.7)), hp(C['max']), lens=40, fstop=1.6)

def bea_kitchen(t, t0, t1, v):
    hide_all_but(['bea']); place(C['bea'], K.x + 4, K.y + (7.4 if v == 2 else 7.6), math.pi if v == 2 else 0.0)
    face = ['laugh', 'happy', 'laugh', 'laugh'][v % 4]; act(C['bea'], t, 'cheer' if v == 1 else 'rest', face); bounce(C['bea'], t, 0.12, 10)
    if v == 3: prop_at('spoon', C['bea'], 1.0, -1.0, side=0.6, tilt=0.5)
    bat(C['bea'], 100)
    if v == 2: aim(push(t, t0, t1, K + V(4.2, 2.6, 5.8), K + V(4.1, 3.3, 5.5)), hp(C['bea']) + V(0, 0, -0.2), lens=26, fstop=2.2)  # over the TAXES paper
    elif v == 1: aim(push(t, t0, t1, K + V(6, 13.2, 3.4), K + V(5.6, 12.6, 3.6)), hp(C['bea']) + V(0, 0, 0.2), lens=26, fstop=2.2)
    elif v == 3: aim(push(t, t0, t1, K + V(2.6, 12.8, 3.4), K + V(2.9, 12.0, 3.5)), hp(C['bea']) + V(0, 0, 0.3), lens=30, fstop=1.8)
    else: aim(push(t, t0, t1, K + V(4.8, 13.0, 3.2), K + V(4.5, 12.2, 3.3)), hp(C['bea']) + V(0, 0, 0.7), lens=32, fstop=1.8)

def max_sad(t, t0, t1, v):
    hide_all_but(['max']); place(C['max'], RM.x - 4, RM.y + 2, 0.15); stand(C['max'], t, 'sad', head=(0.2, 0)); bat(C['max'], 2); night(0)
    if v == 0: aim(push(t, t0, t1, RM + V(-1, 10, 6.5), RM + V(-1.5, 8.5, 5.5)), RM + V(-4, 2, 2.8), lens=24, fstop=2.8)
    else: close_up(C['max'], t, t0, t1, side=-0.7, dist=(6.6, 5.6), up=0.9)

def classroom_front(t, t0, t1, v):
    hide_all_but(['max', 't2', 'kim']); sit_on(C['max'], t, CL.x - 10, CL.y - 0.6, math.pi, 2.2, 'flat', arms=((1.1, 0.08), (1.1, 0.08)))
    sit_on(C['kim'], t, CL.x, CL.y + 5.9, math.pi, 2.2, 'grin'); sit_on(C['t2'], t, CL.x + 10, CL.y + 5.9, math.pi, 2.2, 'happy')
    bat(C['max'], 2); bat(C['kim'], 81); bat(C['t2'], 97)
    if v == 0: aim(push(t, t0, t1, CL + V(4, -14.5, 8.0), CL + V(2, -13.8, 7.2)), CL + V(-6, -0.5, 3.4), lens=20, fstop=3.5)
    elif v == 1: aim(push(t, t0, t1, CL + V(-15, -10, 4.5), CL + V(-14, -8.6, 4.4)), CL + V(-11, -2, 3.6), lens=26, fstop=2.2)
    else: aim(push(t, t0, t1, CL + V(-9.2, -7.2, 4.6), CL + V(-9.4, -6.0, 4.7)), hp(C['max']), lens=34, fstop=1.8)

def hallway_rule(t, t0, t1, v):
    hide_all_but(['max', 'kim']); place(C['max'], HW.x + 3.5, HW.y - 3.5, 0.5); place(C['kim'], HW.x + 7.5, HW.y - 3.2, -0.6)
    k = ramp(t, t0 + 0.2, 0.4) * (1 - ramp(t, t0 + 0.9, 0.3))
    act(C['max'], t, 'reach', 'happy', k=k * 0.8); act(C['kim'], t, 'reach', 'shock' if t > t0 + 0.9 else 'happy', k=k * 0.8)
    bat(C['max'], 2); bat(C['kim'], 81)
    if v == 0: aim(push(t, t0, t1, HW + V(5.5, 8, 5.5), HW + V(5.5, 6.5, 6.0)), HW + V(5.5, -7, 7.5), lens=22, fstop=3)
    else: aim(push(t, t0, t1, HW + V(9, 6, 3.8), HW + V(8.5, 5, 4.0)), HW + V(5.5, -3.4, 3.8), lens=28, fstop=2.2)

def gus_cross(t, t0, t1, v):
    hide_all_but(['gus', 'kim', 'max'] if v == 0 else ['gus']); place(C['gus'], SF.x + 8.4, SF.y + 5.0, -0.25)
    act(C['gus'], t, 'think' if v == 2 else ('stop' if v == 0 else 'rest'), 'angry' if v != 2 else 'squint', head=(0.05, 0)); bat(C['gus'], 11)
    if v == 0:
        walk(C['kim'], t, SF.x + 2, SF.y + 12, SF.x + 2, SF.y + 2, t0, t1 + 0.8, 'grin'); walk(C['max'], t, SF.x + 5, SF.y + 13, SF.x + 5, SF.y + 3, t0, t1 + 0.8, 'flat')
        bat(C['kim'], 81); bat(C['max'], 2)
        aim(push(t, t0, t1, SF + V(16, 22, 4), SF + V(14, 19, 4.4)), SF + V(5, 4, 4.5), lens=24, fstop=3)
    else: aim(push(t, t0, t1, SF + V(10.6, 12.5, 3.6), SF + V(10.2, 11.0, 3.9)), hp(C['gus']), lens=34, fstop=1.8)

def plant(t, t0, t1, v):
    hide_all_but(['t3', 't2']); walk(C['t3'], t, OU.x - 12, OU.y + 2, OU.x - 8, OU.y + 2, t0, t1, 'shock'); place(C['t2'], OU.x - 2, OU.y + 2.5, 0.4); act(C['t2'], t, 'point', 'shock')
    bat(C['t3'], 88); bat(C['t2'], 97)
    if v == 0: aim(push(t, t0, t1, OU + V(-2, 30, 3.5), OU + V(-3, 25, 4.0)), OU + V(-8, -20, 16), lens=20, fstop=4)
    else: aim(push(t, t0, t1, OU + V(-4, 9, 4.5), OU + V(-5, 7.5, 5.0)), OU + V(-6, -10, 6.5), lens=24, fstop=3)

def recharge(t, t0, t1, v):
    hide_all_but(['coat1', 'coat2']); place(C['coat1'], OU.x + 31, OU.y - 34, 0.0); place(C['coat2'], OU.x + 37, OU.y - 34, 0.0)
    stand(C['coat1'], t, 'smile'); stand(C['coat2'], t, 'smile'); bat(C['coat1'], 100); bat(C['coat2'], 100)
    if v == 0: aim(push(t, t0, t1, OU + V(34, -8, 5), OU + V(34, -14, 6)), OU + V(34, -38, 9), lens=22, fstop=4)
    else: aim(push(t, t0, t1, OU + V(28, -24, 3.0), OU + V(29, -26, 3.2)), OU + V(34, -34, 5), lens=26, fstop=2.5)

def funeral(t, t0, t1, v):
    hide_all_but(['t1', 't3', 'pell']); place(C['t1'], OU.x + 6, OU.y - 14, 0.0); place(C['t3'], OU.x + 2, OU.y - 15, 0.4); place(C['pell'], OU.x + 10, OU.y - 15, -0.4)
    act(C['t1'], t, 'wave', 'grin', wiggle=0.6); stand(C['t3'], t, 'cry'); stand(C['pell'], t, 'cry'); bat(C['t1'], 100); bat(C['t3'], 30); bat(C['pell'], 40)
    aim(push(t, t0, t1, OU + V(6.5, -6, 3.6), OU + V(6.3, -7.5, 3.9)), hp(C['t1']) + V(0, 0, -0.3), lens=26, fstop=2.2)

def cats(t, t0, t1, v):
    hide_all_but(['max']); night(0); sit_on(C['max'], t, RM.x - 10, RM.y - 3, 0.0, 2.9, 'flat' if v == 0 else 'sad', arms=((1.35, 0.06), (1.35, 0.06)), head=(0.25, 0))
    prop_at('tablet', C['max'], 1.6, -1.0, tilt=-0.7)
    bat(C['max'], LV(t, t0, t1, 2, 3) if v == 0 else LV(t, t0, t1, 3, 2))
    if v == 0: aim(push(t, t0, t1, RM + V(-8, 6, 4.6), RM + V(-8.5, 4.4, 4.4)), hp(C['max']) + V(0, 0, -0.4), lens=30, fstop=2)
    else: aim(push(t, t0, t1, RM + V(-6.2, -0.6, 4.8), RM + V(-6.8, -1.2, 4.8)), hp(C['max']), lens=34, fstop=1.6)

def tickle(t, t0, t1, v):
    hide_all_but(['mom', 'max']); night(0); place(C['max'], RM.x - 0.6, RM.y + 2, 0.3); place(C['mom'], RM.x - 3.4, RM.y + 0.6, -0.75)
    act(C['mom'], t, 'reach', 'laugh', wiggle=1.0); act(C['max'], t, 'scared', 'laugh', wiggle=0.5); touch('mom', 'max')
    bat(C['max'], LV(t, t0, t1, 2, 3)); bat(C['mom'], 88)
    aim(push(t, t0, t1, RM + V(-0.6, 11.6, 3.6), RM + V(-0.5, 10.4, 3.7)), RM + V(-0.3, 2.3, 3.6), lens=24, fstop=2.2)

def dog_video(t, t0, t1, v):
    hide_all_but(['max', 'kim']); place(C['max'], HW.x - 6, HW.y - 2, -0.6); place(C['kim'], HW.x - 3.2, HW.y - 1.4, 0.9)
    act(C['kim'], t, 'reach', 'grin', k=0.7); prop_at('phone', C['kim'], 1.8, -0.8)
    face = ['happy', 'shock', 'sad'][v]; stand(C['max'], t, face)
    bat(C['max'], [LV(t, t0, t1, 2, 4), 4, LV(t, t0, t1, 4, 2)][v]); bat(C['kim'], 81)
    if v == 1: aim(push(t, t0, t1, HW + V(-1.6, 1.4, 4.6), HW + V(-2.0, 0.9, 4.6)), hp(C['max']), lens=34, fstop=1.8)
    else: aim(push(t, t0, t1, HW + V(-2.5, 7, 3.8), HW + V(-3.0, 5.6, 4.0)), hp(C['max']), lens=30, fstop=2)

def flicker(t, t0, t1, v):
    hide_all_but(['max']); place(C['max'], 0, 0.5, 0.0)
    # power dipping: a few short, uneven blackouts of the whole figure (not a steady strobe)
    blinks = [(0.34, 0.42), (0.70, 0.75), (0.84, 0.95)] if v == 0 else [(0.22, 0.30), (0.58, 0.63), (0.72, 0.84), (1.30, 1.36), (1.48, 1.66)]
    f = 1.0 if any(a0 <= t - t0 < a1 for a0, a1 in blinks) else 0.0
    stand(C['max'], t, 'shock' if v else 'sad', arms=((1.2, 0.1), (1.2, 0.1)) if v else ((0.05, 0.06), (0.05, 0.06)))
    stone(C['max'], 1.0 * f, rgb=(0.12, 0.13, 0.16)); bat(C['max'], 1, flicker=1, t=t)
    if v == 0: close_up(C['max'], t, t0, t1, side=0.5, dist=(6.4, 5.4), up=0.9)
    else: aim(push(t, t0, t1, (0.5, 6.5, 2.4), (0.4, 5.6, 2.6)), hp(C['max']) + V(0, 0, -1.4), lens=30, fstop=2)

def bea_bed(t, t0, t1, v):
    # v0 Bea alone crying, v1 Max climbs in and hugs (sad), v2 hugging: her battery fills, v3 morning: Bea 100
    hide_all_but(['bea', 'max'] if v in (1, 2) else ['bea']); night(1.0 if v < 3 else 0.0)
    sit_on(C['bea'], t, RM.x + 10.6, RM.y - 8.4, 0.0, 3.1, ['cry', 'cry', 'sad', 'happy'][v], arms=((0.5, 0.15), (0.5, 0.15)))
    bat(C['bea'], [LV(t, t0, t1, 30, 12), 12, LV(t, t0, t1, 12, 100), 100][v], dx=(0.45 if v in (1, 2) else 0.0))
    if v in (1, 2):
        sit_on(C['max'], t, RM.x + 8.6, RM.y - 8.2, -0.25, 3.1, 'sad' if v == 1 else 'flat', arms=((1.3, -0.35), (1.0, 0.2)))
        touch('max', 'bea'); bat(C['max'], [2, LV(t, t0, t1, 2, 1)][v - 1], dx=-0.45, up=1.0)
    if v == 0: aim(push(t, t0, t1, RM + V(12.5, 1.0, 5.4), RM + V(12.0, -0.5, 5.0)), RM + V(10.4, -8.4, 3.9), lens=28, fstop=2.2)
    elif v == 3: aim(push(t, t0, t1, RM + V(11.2, -1.4, 4.8), RM + V(11.0, -2.4, 4.7)), hp(C['bea']) + V(0, 0, 0.8), lens=30, fstop=1.8)
    elif v == 1: aim(push(t, t0, t1, RM + V(9.6, 2.6, 5.2), RM + V(9.6, 1.4, 5.0)), RM + V(9.6, -8.3, 4.6), lens=24, fstop=2.2)
    else:
        mid = (hp(C['bea']) + hp(C['max'])) * 0.5
        aim(push(t, t0, t1, mid + V(-1.2, 8.6, 1.4), mid + V(-0.9, 7.6, 1.3)), mid + V(0.1, 0, -0.1), lens=26, fstop=2.0)

QUEUE = ['pell', 'ortiz', 't2', 'max', 't3', 'bea', 'mom', 'dad']
_QS = [(1, -6.5), (0.2, -9.4), (-0.6, -12.3), (-1.4, -15.2), (-4.4, -17.0), (1.4, -15.6), (1.8, -18.4), (-1.2, -18.6)]
def qspot(k): return DT.x + _QS[k][0], DT.y + _QS[k][1]
def square(t, t0, t1, v):
    names = QUEUE + ['coat1', 'coat2', 'gus']; hide_all_but(names)
    for k, q in enumerate(QUEUE): place(C[q], *qspot(k), 0.0); stand(C[q], t, 'nervous' if q in ('max', 'mom', 'bea') else 'smile')
    place(C['coat1'], DT.x + 5.8, DT.y - 4.6, math.pi / 2 + 0.3); place(C['coat2'], DT.x + 5.8, DT.y + 0.6, math.pi / 2 - 0.3)
    stand(C['coat1'], t, 'smile'); stand(C['coat2'], t, 'smile'); place(C['gus'], DT.x + 18, DT.y - 3.0, 0.0); stand(C['gus'], t, 'angry')
    for q, p in (('pell', 91), ('ortiz', 94), ('t2', 97), ('t3', 88), ('max', 1), ('bea', 100), ('mom', 88), ('dad', 86), ('gus', 11), ('coat1', 100), ('coat2', 100)): bat(C[q], p)
    PROPS['scan_m'].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (0.2, 0.9, 0.3, 1)
    if v == 0: aim(push(t, t0, t1, DT + V(0, 52, 8), DT + V(0, 44, 9)), DT + V(0, -22, 17), lens=19, fstop=5)
    elif v == 1: aim(push(t, t0, t1, DT + V(2, 14, 3.0), DT + V(1, 11, 3.6)), DT + V(0, -32, 34), lens=20, fstop=4)
    else: aim(push(t, t0, t1, DT + V(-22, 6, 3.5), DT + V(-21, 5, 3.7)), DT + V(-12, -2, 4.0), lens=22, fstop=3)

CONVEY = [('pell', 353), ('ortiz', 354), ('t2', 355)]   # each walks through the arch on his "Green."
def scanner(t, t0, t1, v):
    # v 0: one continuous shot, the line moves through the arch, a green flash as each one passes;
    # v 3: Max steps in (white); v 4: red, he stops
    rest = [('t3', 4), ('bea', 5), ('mom', 6), ('dad', 7)]
    if v < 3:
        hide_all_but([q for q, _ in CONVEY] + ['max'] + [q for q, _ in rest] + ['coat1', 'coat2'])
        flash = 0.0
        for j, (q, wi) in enumerate(CONVEY):
            tc = w(wi); sx, sy = qspot(j); mx, my = DT.x + 1, DT.y + 0.4; ex, ey = DT.x - 8.0, DT.y + 1.3
            l1 = math.hypot(mx - sx, my - sy); l2 = math.hypot(ex - mx, ey - my); sp = 5.5
            ts = tc - (l1 * (-2 - (sy - DT.y)) / (my - sy)) / sp; tm = ts + l1 / sp; te = tm + l2 / sp
            if t > te + 0.05: place(C[q], 0, -400, 0.0); stand(C[q], t, 'smile')
            elif t < tm: walk(C[q], t, sx, sy, mx, my, ts, tm, 'happy')
            else: walk(C[q], t, mx, my, ex, ey, tm, te, 'happy')
            flash = max(flash, pulse(t, tc - 0.05, tc + 0.3, 0.12))
        walk(C['max'], t, *qspot(3), DT.x + 1, DT.y - 6.6, w(353), w(356), 'nervous')
        for q, k in rest: place(C[q], *qspot(k), 0.0); stand(C[q], t, 'nervous' if q == 'bea' else 'smile')
        col = (0.2, 0.9, 0.3); strength = 3.0 + 9.0 * flash
    else:
        hide_all_but(['max', 'coat1', 'coat2'])
        if v == 3: walk(C['max'], t, DT.x + 1, DT.y - 6.6, DT.x + 1, DT.y - 2.0, t0, t1, 'nervous')
        else: place(C['max'], DT.x + 1, DT.y - 2.0, 0.0); stand(C['max'], t, 'shock', arms=((0.3, 0.5), (0.3, 0.5)))
        col = (0.95, 0.95, 0.95) if v == 3 else (1.0, 0.1, 0.08); strength = 3.0 if v == 3 else 3.0 + 6.0 * (0.5 + 0.5 * math.sin(t * 14))
    place(C['coat1'], DT.x + 5.8, DT.y - 4.6, math.pi / 2 + 0.3); place(C['coat2'], DT.x + 5.8, DT.y + 0.6, math.pi / 2 - 0.3); stand(C['coat1'], t, 'smile'); stand(C['coat2'], t, 'smile')
    for q, p in (('pell', 91), ('ortiz', 94), ('t2', 97), ('t3', 88), ('bea', 100), ('mom', 88), ('dad', 86), ('max', 1), ('coat1', 100), ('coat2', 100)): bat(C[q], p)
    nb = PROPS['scan_m'].node_tree.nodes['Principled BSDF']; nb.inputs['Emission Color'].default_value = (*col, 1); nb.inputs['Emission Strength'].default_value = strength
    if v < 3: aim(push(t, t0, t1, DT + V(-1.6, 15.0, 4.6), DT + V(-1.0, 12.4, 5.0)), DT + V(-0.3, -2, 5.8), lens=24, fstop=3.5)
    elif v == 3: aim(push(t, t0, t1, DT + V(3, 6, 4.0), DT + V(2.4, 5.0, 4.0)), hp(C['max']), lens=30, fstop=2)
    else: aim(push(t, t0, t1, DT + V(1.4, 7.5, 3.2), DT + V(1.2, 6.2, 3.4)), hp(C['max']) + V(0, 0, 0.6), lens=20, fstop=2.5)

def grabbed(t, t0, t1, v):
    hide_all_but(['max', 'coat1', 'coat2'] + (['bea'] if v == 1 else []))
    place(C['max'], DT.x + 1, DT.y - 2, 0.0); stand(C['max'], t, 'scream', arms=((0.3, 0.9), (0.3, 0.9)))
    k = ramp(t, t0, 0.3)
    place(C['coat1'], DT.x + 1 + lerp(3.9, 2.7, k), DT.y - 2.2, math.pi / 2); place(C['coat2'], DT.x + 1 - lerp(3.9, 2.7, k), DT.y - 2.2, -math.pi / 2)
    act(C['coat1'], t, 'reach', 'smile', k=k); act(C['coat2'], t, 'reach', 'smile', k=k); touch('max', 'coat1'); touch('max', 'coat2')
    bat(C['max'], 1, flicker=1, t=t); bat(C['coat1'], 100); bat(C['coat2'], 100)
    PROPS['scan_m'].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (1.0, 0.1, 0.08, 1)
    if v == 0: aim(push(t, t0, t1, DT + V(1.2, 11, 3.0), DT + V(1.1, 9.5, 3.3)), DT + V(1, -2, 4.4), lens=24, fstop=2.5)
    else:
        place(C['bea'], DT.x - 10, DT.y - 2.5, -1.0); stand(C['bea'], t, 'scream', arms=((2.5, 0.5), (2.5, 0.5))); bat(C['bea'], 100)
        aim(push(t, t0, t1, DT + V(-6.6, 3.2, 2.8), DT + V(-7.2, 2.4, 2.9)), hp(C['bea']), lens=30, fstop=2)

def bea_runs(t, t0, t1, v):
    hide_all_but(['bea', 'max', 'coat1', 'coat2'])
    place(C['max'], DT.x + 1, DT.y - 2, 0.0); stand(C['max'], t, 'scream', arms=((0.3, 0.9), (0.3, 0.9)))
    place(C['coat1'], DT.x + 3.7, DT.y - 2.2, math.pi / 2); place(C['coat2'], DT.x - 1.7, DT.y - 2.2, -math.pi / 2)
    act(C['coat1'], t, 'reach', 'shock'); act(C['coat2'], t, 'reach', 'shock'); touch('max', 'coat1'); touch('max', 'coat2')
    run(C['bea'], t, DT.x - 12, DT.y + 3.5, DT.x - 0.6, DT.y + 0.4, t0, t1, 'scream', panic=True)
    bat(C['bea'], 100); bat(C['max'], 1, flicker=1, t=t); bat(C['coat1'], 100); bat(C['coat2'], 100)
    y = C['bea'].root.location; aim(y + V(4.2, 3.2, 1.3), y + V(0, 0, 2.4), lens=22, fstop=2.5)

def swap(t, t0, t1, v, pb=None, pm=None):
    # Bea hugs Max: her battery drains into his
    hide_all_but(['bea', 'max'] + (['coat1', 'coat2'] if v < 2 else []))
    place(C['max'], DT.x + 1, DT.y - 2, 0.0); stand(C['max'], t, ['shock', 'shock', 'sad', 'determined'][v], arms=((1.3, 0.25), (1.3, 0.25)))
    place(C['bea'], DT.x + 1, DT.y - 0.2, math.pi); stand(C['bea'], t, ['cry', 'cry', 'cry', 'sad'][v], arms=((1.5, 0.35), (1.5, 0.35)), head=((-0.25, 0) if v == 2 else (0, 0))); touch('max', 'bea')
    if v < 2:
        place(C['coat1'], DT.x + 4.6, DT.y - 2.4, math.pi / 2 + 0.4); place(C['coat2'], DT.x - 2.6, DT.y - 2.4, -math.pi / 2 - 0.4)
        stand(C['coat1'], t, 'shock'); stand(C['coat2'], t, 'shock'); bat(C['coat1'], 100); bat(C['coat2'], 100)
    bat(C['bea'], pb(t) if pb else 50, flicker=(1 if v == 3 else 0), t=t, dx=1.3); bat(C['max'], pm(t) if pm else 50, dx=-1.3, up=1.1)
    if v == 0: aim(push(t, t0, t1, DT + V(1.4, 8.5, 3.4), DT + V(1.2, 7.2, 3.6)), DT + V(1, -1, 4.4), lens=24, fstop=2.2)
    elif v == 1: aim(push(t, t0, t1, DT + V(-2.5, 5.5, 4.0), DT + V(-2.0, 4.6, 4.1)), hp(C['max']) + V(0, 0, 0.5), lens=30, fstop=2)
    elif v == 2:  # Max's point of view: he is the camera, Bea hugging him, her battery draining
        place(C['max'], DT.x + 1, DT.y - 400, 0.0); bats_off(); bat(C['bea'], pb(t) if pb else 50)
        aim(push(t, t0, t1, DT + V(1.0, -2.6, 3.6), DT + V(1.0, -2.2, 3.5)), hp(C['bea']) + V(0, 0, 0.55), lens=24, fstop=1.8)
    else: aim(push(t, t0, t1, DT + V(-1.5, 7.5, 3.0), DT + V(-1.0, 6.4, 3.2)), DT + V(1, -1, 4.4), lens=24, fstop=2.2)

def flash_cry(t, t0, t1, v):  # flashback: Bea crying in bed, Max hugging her
    bea_bed(t, t0, t1, 1 if v == 0 else 2)

def charger(t, t0, t1, v):
    hide_all_but(['max']); place(C['max'], DT.x + 1, DT.y - 2, 0.0); stand(C['max'], t, 'determined' if v else 'sad'); bat(C['max'], 50)
    close_up(C['max'], t, t0, t1, side=0.7 if v else -0.6, dist=(6.6, 5.6), up=0.9)

def family_hug(t, t0, t1, v):
    hide_all_but(['bea', 'max', 'mom', 'dad'] + (['t2', 't3', 'pell', 'ortiz'] if v >= 2 else []))
    place(C['max'], DT.x + 1, DT.y - 2, 0.0); place(C['bea'], DT.x + 1, DT.y - 0.2, math.pi); stand(C['max'], t, 'happy', arms=((1.3, 0.25), (1.3, 0.25)))
    stand(C['bea'], t, 'happy', arms=((1.5, 0.35), (1.5, 0.35))); touch('max', 'bea')
    km = ramp(t, t0 + (0 if v else 0.1), 0.35)
    place(C['mom'], DT.x - 1.8, DT.y - 1.1, -math.pi / 2); act(C['mom'], t, 'reach', 'cry' if v == 0 else 'laugh', k=km); touch('mom', 'max'); touch('mom', 'bea')
    place(C['dad'], DT.x + 3.8, DT.y - 1.1, math.pi / 2); act(C['dad'], t, 'reach', 'laugh', k=(km if v >= 1 else 0)); touch('dad', 'max'); touch('dad', 'bea')
    for q, p, dx in (('max', 50, -1.0), ('bea', 50, 1.0), ('mom', 88, -0.6), ('dad', 86, 0.6)): bat(C[q], p, dx=dx, up=(1.1 if q == 'max' else 0.75))
    if v >= 2:
        for i, (a_, b_, x) in enumerate((('t2', 't3', -12), ('pell', 'ortiz', 12))):
            place(C[a_], DT.x + x - 1.3, DT.y + 3, -math.pi / 2); place(C[b_], DT.x + x + 1.3, DT.y + 3, math.pi / 2)
            act(C[a_], t, 'reach', 'laugh'); act(C[b_], t, 'reach', 'happy'); touch(a_, b_); bat(C[a_], 100); bat(C[b_], 100)
    if v == 0: aim(push(t, t0, t1, DT + V(-3, 9, 3.6), DT + V(-2.4, 7.8, 3.8)), DT + V(0.5, -1, 4.0), lens=24, fstop=2.5)
    elif v == 1: aim(push(t, t0, t1, DT + V(5.5, 8, 3.6), DT + V(4.8, 7, 3.8)), DT + V(1.5, -1, 4.0), lens=24, fstop=2.5)
    else: aim(push(t, t0, t1, DT + V(0, 34, 12), DT + V(0, 28, 10)), DT + V(0, -4, 3.5), lens=20, fstop=5)

def gus_hugged(t, t0, t1, v):
    hide_all_but(['gus', 't2']); place(C['gus'], DT.x + 18, DT.y - 3.0, 0.2); place(C['t2'], DT.x + 19.7, DT.y - 2.9, math.pi / 2)
    k = ramp(t, t0, 0.3); act(C['t2'], t, 'reach', 'laugh', k=k); touch('gus', 't2')
    face = ['shock', 'shock', 'laugh', 'laugh'][v]; act(C['gus'], t, 'rest' if v < 2 else 'cheer', face, wiggle=(0.6 if v >= 2 else 0)); bounce(C['gus'], t, 0.1 if v >= 2 else 0, 9)
    bat(C['gus'], [11, LV(t, t0, t1, 11, 20), LV(t, t0, t1, 20, 60), 60][v]); bat(C['t2'], 100)
    if v in (0, 3): aim(push(t, t0, t1, DT + V(17.5, 7, 3.8), DT + V(17.6, 5.8, 4.0)), DT + V(18.6, -2.6, 4.4), lens=26, fstop=2.2)
    else: aim(push(t, t0, t1, DT + V(16.8, 2.0, 5.2), DT + V(17.0, 1.2, 5.3)), hp(C['gus']), lens=34, fstop=1.8)

def ending(t, t0, t1, v):
    if v == 0: street_wide(t, t0, t1, 0); return
    hide_all_but(['max', 'bea', 'gus'])
    place(C['max'], -1.2, 0.5, 0.15); place(C['bea'], 1.4, 0.8, -0.2); stand(C['max'], t, 'happy'); stand(C['bea'], t, 'laugh'); bat(C['max'], 50); bat(C['bea'], 50)
    if v == 1: aim(push(t, t0, t1, (0.3, 10.5, 3.4), (0.2, 9.2, 3.5)), V(0.1, 0.6, 3.8), lens=24, fstop=2.2)
    elif v == 2: close_up(C['bea'], t, t0, t1, side=-0.5, dist=(6.6, 5.6), up=1.1)
    else:
        place(C['gus'], 6, 1.0, -0.3); act(C['gus'], t, 'cheer', 'laugh', wiggle=0.8); bounce(C['gus'], t, 0.15, 9); bat(C['gus'], 60)
        aim(push(t, t0, t1, (8.5, 8.0, 3.4), (8.0, 6.8, 3.7)), hp(C['gus']) + V(0, 0, 0.3), lens=30, fstop=2)

# (first word, function, variant). About one cut every 4-6 words; ~15% longer holds on the big beats.
SW = [(0, street_wide, 0), (6, street_wide, 1), (10, max_close, 0), (14, bea_charge, 0), (19, gus_drain, 0), (21, gus_drain, 1), (24, power_off, 0),
      (31, everyone_happy, 0), (38, pell_mailbox, 0), (42, pell_mailbox, 1), (47, pell_mailbox, 0), (49, ortiz_book, 1), (53, ortiz_book, 0),
      (60, weather, 0), (62, weather, 1), (68, halloween, 0), (75, kitchen_joke, 0), (79, kitchen_joke, 1), (84, kitchen_joke, 1), (91, kitchen_joke, 2), (97, kitchen_joke, 2), (99, bea_kitchen, 0), (105, bea_kitchen, 1), (108, bea_kitchen, 0), (115, bea_kitchen, 2), (117, bea_kitchen, 3), (126, max_sad, 0), (128, max_sad, 1), (133, classroom_front, 0), (138, classroom_front, 1),
      (147, classroom_front, 2), (154, hallway_rule, 0), (158, hallway_rule, 1), (166, gus_cross, 0), (171, gus_cross, 1), (179, gus_cross, 2), (189, plant, 0), (192, plant, 1), (198, square, 0),
      (206, recharge, 0), (213, recharge, 1), (222, funeral, 0), (234, max_close, 1), (237, cats, 0),
      (244, cats, 1), (251, kitchen_joke, 1), (254, kitchen_joke, 3), (256, tickle, 0), (260, dog_video, 0), (264, dog_video, 1), (271, dog_video, 0),
      (276, dog_video, 1), (281, dog_video, 2), (283, flicker, 0), (290, flicker, 1), (299, bea_bed, 0), (313, bea_bed, 1),
      (317, bea_bed, 2), (327, bea_bed, 3), (334, square, 0), (338, square, 2), (346, square, 1), (350, scanner, 0), (356, scanner, 3), (361, scanner, 4), (364, grabbed, 0),
      (372, grabbed, 1), (374, bea_runs, 0), (380, 'swap0', 0), (387, 'swap1', 1), (393, 'swap2', 2), (396, 'swap3', 1), (402, charger, 0),
      (406, flash_cry, 0), (417, 'swap_leak', 2), (425, flash_cry, 1), (439, charger, 1), (450, 'swap_back', 2), (458, 'swap_back', 1), (463, 'swap_flick', 3), (473, 'swap_hug', 0), (478, 'swap_fifty', 1), (485, scanner, 0),
      (489, 'swap_fifty', 0), (492, family_hug, 0), (495, family_hug, 1), (498, family_hug, 2), (504, gus_hugged, 0), (509, gus_hugged, 1),
      (519, gus_hugged, 2), (522, gus_hugged, 3), (526, ending, 0), (536, ending, 1), (539, ending, 2), (542, ending, 3)]

# battery curves for the swap shots
def _sw(name):
    T0 = lambda i: w(i)
    return {
        'swap0': (lambda t: 100, lambda t: 1),
        'swap1': (lambda t: LV(t, w(387), w(395) + 0.3, 100, 50), lambda t: LV(t, w(387), w(401) + 0.3, 1, 50)),
        'swap2': (lambda t: LV(t, w(387), w(395) + 0.3, 100, 50), lambda t: LV(t, w(387), w(401) + 0.3, 1, 50)),
        'swap3': (lambda t: 50, lambda t: LV(t, w(396), w(401) + 0.3, 30, 50)),
        'swap_leak': (lambda t: 50, lambda t: 50),
        'swap_back': (lambda t: LV(t, w(450), w(467) + 0.2, 50, 30), lambda t: LV(t, w(450), w(467) + 0.2, 50, 70)),
        'swap_flick': (lambda t: LV(t, w(463), w(467) + 0.2, 40, 30), lambda t: 70),
        'swap_hug': (lambda t: LV(t, w(473), w(478), 30, 50), lambda t: LV(t, w(473), w(478), 70, 50)),
        'swap_fifty': (lambda t: 50, lambda t: 50),
    }[name]

SHOTS = [0.0] + [w(i) for i, _, _ in SW][1:]
def shot(t):
    bats_off(); props_off(); night(0)
    PROPS['scan_m'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3.0
    k = max(j for j, s0 in enumerate(SHOTS) if s0 <= t + 1e-6)
    t0 = SHOTS[k]; t1 = SHOTS[k + 1] if k + 1 < len(SHOTS) else END_T
    _, fn, v = SW[k]
    if isinstance(fn, str):
        pb, pm = _sw(fn); swap(t, t0, t1, v, pb, pm)
    elif fn is scanner and SW[k][0] == 485:
        hide_all_but(['max', 'bea']); place(C['max'], DT.x + 1, DT.y - 2, 0.0); place(C['bea'], DT.x + 1, DT.y - 0.2, math.pi)
        stand(C['max'], t, 'happy', arms=((1.3, 0.25), (1.3, 0.25))); stand(C['bea'], t, 'happy', arms=((1.5, 0.35), (1.5, 0.35))); touch('max', 'bea')
        bat(C['max'], 50); bat(C['bea'], 50)
        PROPS['scan_m'].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (0.2, 0.9, 0.3, 1)
        aim(push(t, t0, t1, DT + V(0.5, 8.0, 3.4), DT + V(0.4, 7.0, 3.6)), DT + V(0.8, -1, 5.4), lens=22, fstop=2.5)
    else:
        fn(t, t0, t1, v)

SOUNDS = [
    (w(6), 'ding', -10), (w(12), 'sting', -12), (w(16), 'pop', -8), (w(18), 'ding', -10), (w(21), 'record_scratch', -14), (w(28), 'riser', -14),
    (w(29) + 0.1, 'thud', -6), (w(35), 'crowd_laugh', -12), (w(42), 'kid_laugh', -14), (w(46), 'boing', -10), (w(51), 'whoosh', -10),
    (w(57), 'man_laugh', -12), (w(62), 'gasp', -10), (w(74), 'sting', -12), (w(81), 'ding', -12), (w(87), 'boing', -10),
    (w(89), 'record_scratch', -12), (w(92), 'man_laugh', -12), (w(105), 'ding', -10), (w(114), 'kid_laugh', -12), (w(116), 'boing', -10),
    (w(122), 'kid_laugh', -12), (w(128), 'sting', -12), (w(146), 'pop', -10), (w(158), 'whistle', -10), (w(172), 'thud', -12),
    (w(186), 'boing', -12), (w(196), 'riser', -12), (w(205), 'ding', -10), (w(214), 'sting', -10), (w(227), 'kid_laugh', -16),
    (w(233), 'record_scratch', -10), (w(241), 'pop', -10), (w(250), 'thud', -12), (w(255), 'thud', -12), (w(259), 'kid_laugh', -12),
    (w(270), 'boing', -10), (w(279), 'thud', -6), (w(289), 'sting', -10), (w(294), 'pop', -10), (w(304), 'gasp', -14),
    (w(333), 'ding', -8), (w(348), 'ding', -4), (w(352), 'ding', -8), (w(353), 'ding', -8), (w(354), 'ding', -8), (w(355), 'ding', -8),
    (w(361), 'riser', -12), (w(363), 'sting', -2), (w(369), 'thud', -6), (w(373), 'gasp', -6), (w(375), 'whoosh', -6), (w(380), 'thud', -8),
    (w(393), 'pop', -10), (w(394), 'pop', -10), (w(395), 'pop', -10), (w(399), 'ding', -10), (w(400), 'ding', -10), (w(401), 'ding', -8),
    (w(405), 'sting', -10), (w(424), 'pop', -10), (w(449), 'ding', -8), (w(462), 'gasp', -10), (w(472), 'pop', -10),
    (w(478), 'ding', -8), (w(479), 'ding', -8), (w(480), 'ding', -8), (w(488), 'ding', -4), (w(491), 'cheer', -12), (w(503), 'cheer', -8),
    (w(512), 'thud', -12), (w(522), 'man_laugh', -6), (w(538), 'ding', -10), (w(545), 'man_laugh', -8), (w(547), 'boing', -10),
]
