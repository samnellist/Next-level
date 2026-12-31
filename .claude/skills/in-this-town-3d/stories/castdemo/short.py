# Cast demo: expressive characters in the style of the 29.11.2026 hits (caps, glasses, beanies, toon faces)
CAST = {
    'max': dict(top='tee', top_fab=fab_flat((0.12, 0.45, 0.95), 0.015, 61), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                shoes='white', hair='horseshoe', hair_rgb=(0.3, 0.14, 0.05), hat='cap', hat_rgb=(0.9, 0.08, 0.06), face='grin', seed=61, skin='light'),
    'ivy': dict(top='sweater', top_fab=fab_flat((0.95, 0.45, 0.7), 0.03, 62), rib=(0.85, 0.3, 0.55), sleeve='long', pants='jeans',
                pants_fab=fab_tile('denim', (0.8, 0.8, 1.0), 2.6), shoes='white', hair='long', hair_rgb=(0.95, 0.28, 0.03), glasses=True,
                glasses_rgb=(0.85, 0.05, 0.08), face='shock', seed=62, skin='pale'),
    'gus': dict(top='tank', top_fab=fab_flat((0.06, 0.06, 0.07), 0.02, 63), trim=(0.9, 0.9, 0.9), under=(0.95, 0.95, 0.95), sleeve='none', pants='track',
                stripe=(0.95, 0.85, 0.1), pants_fab=fab_flat((0.1, 0.1, 0.12), 0.03, 64), shoes='black', hair='messy', hair_rgb=(0.06, 0.045, 0.035),
                face='evil', seed=63, skin='tan'),
    'bea': dict(top='tee', top_fab=fab_flat((0.98, 0.82, 0.12), 0.015, 65), sleeve='short', pants='track', stripe=(0.1, 0.4, 0.9),
                pants_fab=fab_flat((0.85, 0.85, 0.88), 0.03, 66), shoes='white', hat='beanie', hat_rgb=(0.15, 0.6, 0.35), face='laugh', seed=65, skin='brown'),
    'dad': dict(top='shirt', top_fab=fab_tile('plaid_red', None, 2.2), sleeve='long', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                shoes='brown', hair='horseshoe', hair_rgb=(0.3, 0.14, 0.05), glasses=True, glasses_rgb=(0.05, 0.05, 0.05), face='nervous', seed=67, skin='light'),
    'cop': dict(top='police', top_fab=fab_flat((0.55, 0.72, 0.92), 0.04, 16), sleeve='short', pants='slacks', pants_fab=fab_flat((0.06, 0.08, 0.16), 0.05, 17),
                shoes='black', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), hat='police', face='angry', seed=16, skin='roblox'),
}
SCALE = {'max': 0.78, 'ivy': 0.74, 'gus': 0.82, 'bea': 0.72}
FUN = {'max': ('point', 'grin'), 'ivy': ('scared', 'scream'), 'gus': ('point', 'evil'), 'bea': ('cheer', 'laugh'),
       'dad': ('shrug', 'nervous'), 'cop': ('stop', 'angry')}
SHOTS = [0.0]
def shot(t): pass
