# The recurring Maple Hollow family (brandbook 02.12.2026, section 3.2). Same faces in every Short.
CAST = {
    'max': dict(top='sweater', top_fab=fab_stripes((0.98, 0.78, 0.08), (0.1, 0.32, 0.85), 1.7, 81), rib=(0.08, 0.25, 0.7), sleeve='long',
                pants='jeans', pants_fab=fab_tile('denim', None, 2.6), shoes='white', hair='messy', hair_rgb=(0.95, 0.32, 0.04),
                face='determined', seed=81, skin='light'),
    'bea': dict(top='sweater', top_fab=fab_flat((0.98, 0.35, 0.62), 0.03, 82), rib=(0.9, 0.25, 0.5), sleeve='long', hood=True,
                pants='track', stripe=(0.98, 0.98, 0.98), pants_fab=fab_flat((0.98, 0.35, 0.62), 0.03, 83), shoes='white',
                hair='pigtails', hair_rgb=(0.3, 0.14, 0.05), cat_ears=(0.98, 0.35, 0.62), face='laugh', seed=82, skin='light'),
    'dad': dict(top='shirt', top_fab=fab_tile('plaid_red', None, 2.2), sleeve='long', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                shoes='brown', hair='horseshoe', hair_rgb=(0.3, 0.14, 0.05), hat='cap', hat_rgb=(0.08, 0.14, 0.38), face='smug', seed=84, skin='light'),
    'mom': dict(top='sweater', top_fab=fab_knit((0.12, 0.5, 0.3), (0.95, 0.9, 0.78), (0.85, 0.2, 0.15)), rib=(0.1, 0.4, 0.24), sleeve='long',
                pants='slacks', pants_fab=fab_flat((0.25, 0.2, 0.17), 0.05, 85), shoes='brown', hair='long', hair_rgb=(0.45, 0.2, 0.07),
                face='smile', seed=85, skin='light'),
    'gus': dict(top='sweater', top_fab=fab_knit((0.55, 0.5, 0.42), (0.35, 0.28, 0.2), (0.8, 0.7, 0.2)), rib=(0.3, 0.25, 0.2), sleeve='long',
                pants='slacks', pants_fab=fab_flat((0.3, 0.3, 0.33), 0.05, 86), shoes='black', hair='horseshoe', hair_rgb=(0.9, 0.9, 0.88),
                glasses=True, glasses_rgb=(0.1, 0.1, 0.1), face='squint', seed=86, skin='light'),
    'kim': dict(top='sweater', top_fab=fab_flat((0.98, 0.45, 0.06), 0.03, 87), rib=(0.15, 0.15, 0.17), sleeve='long', pants='jeans',
                pants_fab=fab_tile('denim', (0.7, 0.7, 0.85), 2.6), shoes='black', hair='long', hair_rgb=(0.05, 0.04, 0.035), backpack=(0.15, 0.55, 0.75),
                face='grin', seed=87, skin='tan'),
}
SCALE = {'max': 0.78, 'bea': 0.62, 'kim': 0.8, 'gus': 0.94}
FUN = {'max': ('point', 'determined'), 'bea': ('cheer', 'laugh'), 'dad': ('shrug', 'nervous'), 'mom': ('rest', 'smile'),
       'gus': ('point', 'squint'), 'kim': ('cheer', 'grin')}
END_T = 18.0
SHOTS = [0, 2, 4, 6, 8, 10, 12, 14, 16]
SOLIDS = SET_SOLIDS
TAGS = {}
def P(setname, x, y): return SET[setname] + Vector((x, y, 0))
def put(c, setname, x, y, yaw): p_ = P(setname, x, y); place(c, p_.x, p_.y, yaw)
def cam_at(setname, a, b, tgt, t, t0, lens=26, fstop=4.0):
    aim(push(t, t0, t0 + 2, P(setname, *a[:2]) + Vector((0, 0, a[2])), P(setname, *b[:2]) + Vector((0, 0, b[2]))), P(setname, *tgt[:2]) + Vector((0, 0, tgt[2])), lens=lens, fstop=fstop)

def shot(t):
    if not TAGS:
        sign('rule_sign', 'NO RUNNING\nAFTER DARK', (6.5, -3.2, 3.2), 5.0, 2.6, yaw=-0.25)
        TAGS['max'] = head_tag(C['max'], 'LIVES: 3', (1.0, 0.9, 0.2)); TAGS['bea'] = head_tag(C['bea'], 'LIVES: 9', (0.4, 1.0, 0.5))
    if t < 2:      # kitchen
        hide_all_but(['mom', 'max']); put(C['mom'], 'kitchen', -3, 5, 0.5); act(C['mom'], t, 'rest', 'smile')
        put(C['max'], 'kitchen', 9, 4, 1.2); act(C['max'], t, 'point', 'grin')
        cam_at('kitchen', (15, 12, 7.5), (13, 11, 7.0), (-3, -10, 4.5), t, 0, lens=18)
    elif t < 4:    # living room
        hide_all_but(['dad', 'bea']); put(C['dad'], 'living', -3, -3, 0.3); act(C['dad'], t, 'shrug', 'nervous')
        put(C['bea'], 'living', 7.5, -3, -0.4); act(C['bea'], t, 'cheer', 'laugh')
        cam_at('living', (14, 11, 7), (12, 10.5, 6.5), (-3, -8, 4), t, 2, lens=18)
    elif t < 6:    # kids room
        hide_all_but(['max', 'bea']); put(C['max'], 'kids', -4, 1, 0.2); act(C['max'], t, 'rest', 'shock')
        put(C['bea'], 'kids', 3, 2, -0.3); act(C['bea'], t, 'point', 'grin')
        cam_at('kids', (2, 11, 7.5), (1, 10, 7.0), (0, -8, 3.5), t, 4, lens=17)
    elif t < 8:    # school front
        hide_all_but(['max', 'kim']); walk(C['max'], t, P('school', -6, 0).x, 0.5, P('school', -2, 0).x, -3, 6, 8, 'happy')
        walk(C['kim'], t, P('school', -2, 1).x, 1.5, P('school', 2, 0).x, -2, 6, 8, 'grin')
        cam_at('school', (6, 42, 5), (5, 36, 5.5), (0, -25, 13), t, 6, lens=20)
    elif t < 10:   # hallway
        hide_all_but(['max', 'kim']); put(C['max'], 'hallway', -3, -3.5, 0.1); act(C['max'], t, 'rest', 'worried' if 'worried' in FACE_KINDS else 'nervous')
        put(C['kim'], 'hallway', 3, -1.5, -0.5); act(C['kim'], t, 'point', 'squint')
        cam_at('hallway', (30, 6, 6), (26, 5.5, 6), (-20, -6, 4), t, 8, lens=20)
    elif t < 12:   # classroom
        hide_all_but(['gus', 'max']); put(C['gus'], 'classroom', 6, -12, -0.3); act(C['gus'], t, 'point', 'angry')
        put(C['max'], 'classroom', 4.6, 5.6, 0.3); act(C['max'], t, 'rest', 'shock')
        cam_at('classroom', (14, 14, 8.5), (12, 13, 8.0), (-2, -10, 5), t, 10, lens=18)
    elif t < 14:   # downtown
        hide_all_but(['dad', 'mom', 'bea']); walk(C['dad'], t, P('downtown', -4, 6).x, 6, P('downtown', -2, 3).x, 3, 12, 14, 'smile')
        walk(C['mom'], t, P('downtown', 0, 6).x, 6, P('downtown', 2, 3).x, 3, 12, 14, 'happy'); walk(C['bea'], t, P('downtown', 3, 7).x, 7, P('downtown', 5, 4).x, 4, 12, 14, 'laugh')
        cam_at('downtown', (0, 50, 6), (0, 44, 6.5), (0, -25, 17), t, 12, lens=19)
    elif t < 16:   # outskirts
        hide_all_but(['max', 'bea']); put(C['max'], 'outskirts', -2, 1, 0.3); act(C['max'], t, 'point', 'determined')
        put(C['bea'], 'outskirts', 2, 1.5, -0.2); act(C['bea'], t, 'rest', 'shock')
        cam_at('outskirts', (4, 34, 4), (3, 30, 4.5), (-8, -40, 20), t, 14, lens=20)
    else:          # the rule on screen: counters over heads, on the street
        hide_all_but(['max', 'bea']); place(C['max'], -2, 1, 0.2); act(C['max'], t, 'rest', 'nervous')
        place(C['bea'], 2.5, 1.5, -0.2); act(C['bea'], t, 'cheer', 'laugh')
        head_tag_set(TAGS['max'], 'LIVES: 2' if t > 17 else 'LIVES: 3')
        aim(push(t, 16, 18, (2, 15, 4.5), (1.5, 13, 4.4)), (1.8, -1, 3.8), lens=24, fstop=4.0)
