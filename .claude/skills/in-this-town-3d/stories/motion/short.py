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
END_T = 10.0
SHOTS = [0, 2.5, 4.5, 6.0, 8.0]
def shot(t):
    if t < 2.5:    # walk, side view, camera tracks
        hide_all_but(['max']); walk(C['max'], t, 8, 1, -8, 1, 0.0, 2.5, 'happy')
        x = C['max'].root.location.x
        aim((x + 1.0, 12, 3.0), (x, 1, 2.6), lens=32, fstop=4)
    elif t < 4.5:  # normal run
        hide_all_but(['dad']); run(C['dad'], t, -12, 1, 12, 1, 2.5, 4.5, 'determined')
        x = C['dad'].root.location.x
        aim((x - 1.5, 14, 3.5), (x, 1, 3.4), lens=30, fstop=4)
    elif t < 6.0:  # panic sprint towards the camera, camera at knee height dollying back
        hide_all_but(['bea']); run(C['bea'], t, 0, -10, 0, 4, 4.5, 6.0, panic=True)
        y = C['bea'].root.location.y
        aim((0.6, y + 7, 1.2), (0, y, 2.8), lens=24, fstop=2.8)
    elif t < 8.0:  # idle life, close-up
        hide_all_but(['mom']); place(C['mom'], 0, 1, 0.0); stand(C['mom'], t, 'smile')
        close_up(C['mom'], t, 6.0, 8.0)
    else:          # gesture in and back
        hide_all_but(['gus']); place(C['gus'], 0, 1, 0.3); stand(C['gus'], t, 'squint')
        gesture(C['gus'], t, 8.3, 'point', 'angry', back=9.3)
        aim(push(t, 8, 10, (3, 12, 4.5), (2.5, 10.5, 4.5)), (0, 1, 3.6), lens=30, fstop=3)
