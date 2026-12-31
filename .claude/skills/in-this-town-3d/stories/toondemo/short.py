# Toon body demo (29.11.2026): jointed limbs, 3D clothes, accessories
BODY = 'toon'
CAST = {
    'max': dict(top='tee', top_fab=fab_flat((0.12, 0.45, 0.95), 0.015, 61), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                shoes='white', hair='horseshoe', hair_rgb=(0.3, 0.14, 0.05), hat='cap', hat_rgb=(0.9, 0.08, 0.06), face='grin', seed=61, skin='light',
                backpack=(0.95, 0.55, 0.05)),
    'ivy': dict(top='sweater', top_fab=fab_flat((0.95, 0.45, 0.7), 0.03, 62), rib=(0.85, 0.3, 0.55), sleeve='long', pants='jeans',
                pants_fab=fab_tile('denim', (0.8, 0.8, 1.0), 2.6), shoes='white', hair='long', hair_rgb=(0.95, 0.28, 0.03), glasses=True,
                glasses_rgb=(0.85, 0.05, 0.08), face='shock', seed=62, skin='pale', scarf=(0.15, 0.55, 0.85)),
    'gus': dict(top='tee', top_fab=fab_flat((0.08, 0.08, 0.09), 0.02, 63), sleeve='long', pants='track', hood=True,
                stripe=(0.95, 0.85, 0.1), pants_fab=fab_flat((0.1, 0.1, 0.12), 0.03, 64), shoes='black', hair='messy', hair_rgb=(0.06, 0.045, 0.035),
                face='evil', seed=63, skin='tan', headphones=(0.85, 0.1, 0.1)),
    'bea': dict(top='tee', top_fab=fab_flat((0.98, 0.82, 0.12), 0.015, 65), sleeve='short', pants='track', stripe=(0.1, 0.4, 0.9),
                pants_fab=fab_flat((0.85, 0.85, 0.88), 0.03, 66), shoes='white', hat='beanie', hat_rgb=(0.15, 0.6, 0.35), face='laugh', seed=65, skin='brown',
                backpack=(0.55, 0.25, 0.85)),
    'dad': dict(top='shirt', top_fab=fab_tile('plaid_red', None, 2.2), sleeve='long', pants='jeans', pants_fab=fab_tile('denim', None, 2.6), rolled=False,
                shoes='brown', hair='horseshoe', hair_rgb=(0.3, 0.14, 0.05), glasses=True, glasses_rgb=(0.05, 0.05, 0.05), face='nervous', seed=67, skin='light',
                watch=True),
    'cop': dict(top='police', top_fab=fab_flat((0.55, 0.72, 0.92), 0.04, 16), sleeve='short', pants='slacks', pants_fab=fab_flat((0.06, 0.08, 0.16), 0.05, 17),
                shoes='black', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), hat='police', face='angry', seed=16, skin='roblox'),
}
SCALE = {'max': 0.78, 'ivy': 0.74, 'gus': 0.82, 'bea': 0.72}
FUN = {'max': ('point', 'grin'), 'ivy': ('scared', 'scream'), 'gus': ('point', 'evil'), 'bea': ('cheer', 'laugh'),
       'dad': ('shrug', 'nervous'), 'cop': ('stop', 'angry')}
def shot(t): pass

SHOTS = [0.0]
END_T = 2.0
def shot(t):
    """Action frames: t 0.5 run, 1.0 shrug, 1.5 crouch scared, 2.0 cheer jump."""
    if t < 0.75:
        c = C['max']; hide_all_but(['max']); place(c, 0, 0.5, math.radians(38))
        c.pose(arms=((-1.0, 0.12), (1.1, 0.12)), legs=(0.85, -0.7), lean=0.22, elbows=(1.4, 1.5), knees=(0.2, 1.5), head=(-0.05, 0))
        c.set_face('determined'); c.root.location.z = 0.6
    elif t < 1.25:
        c = C['dad']; hide_all_but(['dad']); place(c, 0, 0.5, math.radians(20))
        c.pose(arms=((0.35, 0.8), (0.35, 0.8)), elbows=(1.6, 1.6), head=(0, 0.15)); c.set_face('nervous')
    elif t < 1.75:
        c = C['ivy']; hide_all_but(['ivy']); place(c, 0, 0.5, math.radians(25))
        c.pose(arms=((2.2, 0.35), (2.2, 0.35)), elbows=(1.5, 1.5), legs=(0.9, 0.9), knees=(1.5, 1.5), lean=0.1, head=(-0.1, 0)); c.set_face('scream')
        c.root.location.z = 0.3 - 0.55 * c.root.scale.x
    else:
        c = C['bea']; hide_all_but(['bea']); place(c, 0, 0.5, math.radians(15))
        c.pose(arms=((2.45, 1.05), (2.45, 1.05)), legs=(0.5, 0.1), elbows=(0.25, 0.25), knees=(1.2, 0.5), lean=-0.06); c.set_face('laugh'); c.root.location.z = 0.9
    s_ = c.root.scale.x; base = Vector((0, 0.5, 0.3))
    aim(base + Vector((3.2 * s_, 10.5 * s_, 3.0 * s_)), base + Vector((0, 0, 2.9 * s_)), lens=35, fstop=2.2)
