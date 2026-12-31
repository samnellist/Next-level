# "In this town, when someone needs you, your feet take you there."
CAST = {
    'kid': dict(top='tee', top_fab=fab_flat((0.45, 0.85, 0.12), 0.015, 71), sleeve='long', pants='track', stripe=(0.08, 0.08, 0.08),
                pants_fab=fab_flat((0.08, 0.08, 0.1), 0.03, 72), shoes='white', hair='swoop', hair_rgb=(0.3, 0.14, 0.05), face='flat', seed=71, wrinkle_k=6, skin='tan'),
    'grimes': dict(top='sweater', top_fab=fab_knit((0.42, 0.3, 0.2), (0.85, 0.8, 0.7), (0.2, 0.3, 0.42)), sleeve='long', pants='slacks',
                   pants_fab=fab_flat((0.4, 0.38, 0.33), 0.04, 74), shoes='brown', hair='horseshoe', hair_rgb=(0.85, 0.85, 0.82), face='angry', seed=73, skin='pale'),
    'mom': dict(top='shirt', top_fab=fab_tile('plaid_green', None, 2.2), sleeve='long', pants='jeans', pants_fab=fab_tile('denim', (0.85, 0.9, 1.0), 2.6),
                shoes='white', hair='long', hair_rgb=(0.06, 0.045, 0.035), face='smile', seed=75, skin='tan'),
    'cop': dict(top='police', top_fab=fab_flat((0.55, 0.72, 0.92), 0.04, 16), sleeve='short', pants='slacks', pants_fab=fab_flat((0.06, 0.08, 0.16), 0.05, 17),
                shoes='black', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), hat='police', face='flat', seed=16, skin='light'),
}
SCALE = {'kid': 0.78, 'grimes': 0.96}
MUSIC = 'playful'
IDX = [0, 7, 12, 16, 19, 28, 32, 37, 44, 47, 51, 53, 60, 62, 70, 76, 80, 84, 88, 92, 98, 101, 107, 112, 121, 123, 131, 135, 138,
       141, 145, 150, 158, 162, 165, 173, 179, 186, 193, 199, 203, 213, 218]
SHOTS = [0.0] + [w(i) for i in IDX[1:]]
SOUNDS = [
    (w(8), 'whoosh', -8),           # your feet take you there
    (w(26), 'ding', -10),           # donut shop
    (w(35), 'crowd_laugh', -14),    # he just says they do
    (w(50), 'pop', -8),             # forgot my lunch
    (w(61), 'record_scratch', -8),  # Until Tuesday.
    (w(82), 'whoosh', -4),          # my feet turned around
    (w(85), 'thud', -8),            # grabbed a fence
    (w(109), 'whistle', -10),       # yells at kids
    (w(121), 'pop', -6),            # thirty-seven balls
    (w(133), 'gasp', -8),           # I heard him
    (w(139), 'sting', -8),          # he had fallen
    (w(158), 'thud', -10),          # we lost
    (w(169), 'thud', -12), (w(169) + 0.25, 'thud', -12),   # knocking
    (w(186) - 1.4, 'riser', -10),   # build-up
    (w(188), 'ding', -6),           # waiting for someone to knock
    (w(211), 'kid_laugh', -14),     # he just says that
    (w(224), 'ding', -6),           # before you do
]

# ---------- props: soccer balls (37 in Grimes' yard), a goal, a lunchbox, ambulance lights ----------
def _ball_mat():
    m, nt, b = principled('ballm'); tc = nt.nodes.new('ShaderNodeTexCoord'); vo = nt.nodes.new('ShaderNodeTexVoronoi')
    vo.inputs['Scale'].default_value = 2.4; nt.links.new(tc.outputs['Object'], vo.inputs['Vector'])
    lt = nt.nodes.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = 0.22
    nt.links.new(vo.outputs['Distance'], lt.inputs[0])
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (0.92, 0.92, 0.9, 1); cr.color_ramp.elements[1].color = (0.03, 0.03, 0.03, 1)
    nt.links.new(lt.outputs[0], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.45
    return m
_bm = _ball_mat()
_rng = np.random.default_rng(37)
BALLS = []
for _i in range(37):
    _a = _rng.uniform(0, 6.28); _r = 3.2 * math.sqrt(_rng.uniform(0, 1))
    _z = 0.45 + max(0.0, 1.6 - _r * 0.5) * _rng.uniform(0.3, 1.0)
    BALLS.append((ellipsoid(f'ball{_i}', (0.45, 0.45, 0.45), (0, -400, 0), _bm, rot=tuple(_rng.uniform(0, 6.28, 3))), (_r * math.cos(_a), _r * math.sin(_a) * 0.8, _z)))
PILE = (-38.0, -14.0)
HELD = ellipsoid('heldball', (0.45, 0.45, 0.45), (0, -400, 0), _bm)
_white = flat('goalw', (0.95, 0.95, 0.95), 0.4)
GOAL = empty('goal', (0, -400, 0))
for _sx in (-1, 1):
    box(f'gpost{_sx}', (0.35, 0.35, 4.6), (_sx * 4.5, 0, 2.3), _white, 0.06, GOAL)
    box(f'gback{_sx}', (0.25, 0.25, 4.6), (_sx * 4.5, -3.0, 2.3), _white, 0.05, GOAL)
    box(f'gtop{_sx}', (0.25, 3.0, 0.25), (_sx * 4.5, -1.5, 4.5), _white, 0.05, GOAL)
box('gbar', (9.35, 0.35, 0.35), (0, 0, 4.6), _white, 0.06, GOAL); box('gbarb', (9.2, 0.25, 0.25), (0, -3.0, 4.5), _white, 0.05, GOAL)
for _j in range(8): box(f'gnet{_j}', (9.0, 0.04, 0.04), (0, -3.0, 0.5 + _j * 0.55), flat('netm', (0.85, 0.85, 0.85), 0.8), 0.0, GOAL)
GOALPOS = (46.0, -14.0)
LUNCH = empty('lunch', (0, -400, 0))
box('lbox', (1.1, 0.5, 0.85), (0, 0, 0), flat('lunchm', (0.85, 0.12, 0.1), 0.4), 0.08, LUNCH)
box('lhandle', (0.6, 0.12, 0.12), (0, 0, 0.55), flat('lhm', (0.1, 0.1, 0.1), 0.4), 0.04, LUNCH)
AMB = []
for _n, _c in (('ambR', (1.0, 0.05, 0.05)), ('ambB', (0.1, 0.25, 1.0))):
    _L = bpy.data.lights.new(_n, 'POINT'); _L.color = _c; _L.shadow_soft_size = 1.5; _o = bpy.data.objects.new(_n, _L); link(_o); AMB.append((_o, _L))


def span(t, t0, t1): return min(1.0, max(0.0, (t - t0) / max(1e-3, t1 - t0)))


def front(c, fwd, up, side=0.0):
    M = Matrix.LocRotScale(c.root.location, c.root.rotation_euler, c.root.scale)
    return M @ Vector((side, fwd, up))


def pile(on=True):
    for o, (dx, dy, z) in BALLS: o.location = (PILE[0] + dx, PILE[1] + dy, z) if on else (0, -400, 0)


def sit(c, t, face, arms=((0.3, 0.1), (0.3, 0.1)), head=(0, 0)):
    s = c.root.scale.x
    c.pose(arms=arms, legs=(1.5, 1.5), head=head, lean=0.0); c.root.location.z = 0.05 + 0.5 * s - 2.0 * s
    if face: c.set_face(face)


def lie(c, x, y, yaw, t, face, arms=((0.0, 0.25), (0.0, 0.25)), head=(0, 0)):
    place(c, x, y, yaw); c.root.rotation_euler = (math.pi / 2, 0, yaw); c.root.location.z = 0.5 * c.root.scale.x + 0.05
    stand(c, t, face, arms=arms, head=head)


def dragged(c, t, x0, y0, x1, y1, t0, t1, face, flail=True):
    """Walking against your will: the feet go, the body leans back, the arms reach behind."""
    walk(c, t, x0, y0, x1, y1, t0, t1, face, speed_phase=1.3)
    a = c.legs[0].rotation_euler.x
    fl = 0.35 * math.sin(t * 9) if flail else 0.0
    c.pose(arms=((-0.9 + fl, 0.5), (-0.9 - fl, 0.5)), legs=(a, -a), head=(-0.15, 0.0), lean=0.28)


def ambulance(t, center, on=True):
    for j, (o, L) in enumerate(AMB):
        o.location = (center[0] + (-4 if j == 0 else 4), center[1] + 8, 4.0)
        ph = (math.sin(t * 2 * math.pi * 2.2 + j * math.pi) > 0)
        L.energy = (2500 if ph else 0) if on else 0


def shot(t):
    import bisect
    kid, gr, mom, cop = (C[k] for k in ('kid', 'grimes', 'mom', 'cop'))
    i = max(0, bisect.bisect_right(SHOTS, t) - 1); t0 = SHOTS[i]; t1 = SHOTS[i + 1] if i + 1 < len(SHOTS) else END_T
    k = span(t, t0, t1)
    pile(False); HELD.location = (0, -400, 0); GOAL.location = (0, -400, 0); LUNCH.location = (0, -400, 0); ambulance(t, (0, 0), False)
    if i == 0:    # In this town, when someone needs you,
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-6)); stand(kid, t, 'flat', head=(0.0, 0.05 * math.sin(t * 2)))
        close_up(kid, t, t0, t1, dist=(6.0, 5.0), lens=32)
    elif i == 1:  # your feet take you there.
        hide_all_but(['kid'])
        walk(kid, t, 3.0, 1.0, -2.0, 1.0, t0 - 0.1, t1 + 0.4, 'shock', speed_phase=1.3)
        cx = kid.root.location.x
        aim(push(t, t0, t1, (cx - 4.0, 3.2, 0.9), (cx - 3.6, 3.0, 0.9)), (cx, 1.0, 0.9), lens=28, fstop=2.0)
    elif i == 2:  # You can't stop them.
        hide_all_but(['kid'])
        dragged(kid, t, 5.0, 1.0, -1.0, 1.0, t0 - 0.2, t1 + 0.5, 'shock')
        cx = kid.root.location.x
        aim(push(t, t0, t1, (cx - 5.2, 3.6, 3.2), (cx - 4.6, 3.4, 3.2)), (cx, 1.0, 3.2), lens=28, fstop=2.0)
    elif i == 3:  # You just walk.
        hide_all_but(['kid'])
        dragged(kid, t, 8.0, 1.0, -2.0, 1.0, t0 - 0.3, t1 + 1.0, 'squint')
        cx = kid.root.location.x
        aim(push(t, t0, t1, (cx - 3.0, 14.0, 5.5), (cx - 3.5, 12.5, 5.0)), (cx, 1.0, 2.8), lens=24, fstop=4.0)
    elif i == 4:  # Officer Dan's feet take him to the donut shop.
        hide_all_but(['cop'])
        walk(cop, t, 8.0, 1.0, -4.0, 1.0, t0 - 0.2, t0 + 2.6, 'happy')
        cx = cop.root.location.x
        aim(push(t, t0, t1, (cx - 6.0, 5.0, 3.8), (cx - 5.4, 4.6, 3.8)), (cx, 1.0, 4.0), lens=26, fstop=2.4)
    elif i == 5:  # Nobody needs him there.
        hide_all_but(['cop'])
        place(cop, 0.5, 0.8, math.radians(-8)); stand(cop, t, 'happy', arms=((0.3, 0.2), (0.3, 0.2)), head=(0.0, 0.1)); bounce(cop, t, 0.1, 8)
        close_up(cop, t, t0, t1, dist=(6.8, 5.8), up=0.1, lens=30)
    elif i == 6:  # He just says they do.
        hide_all_but(['cop'])
        place(cop, 0.5, 0.8, math.radians(12)); stand(cop, t, 'smug', arms=((0.6, 1.0), (0.6, 1.0)), head=(0.0, -0.2))
        close_up(cop, t, t0, t1, side=-1.2, dist=(6.4, 5.4), up=0.1, lens=30)
    elif i == 7:  # Mom's feet took her to my school
        hide_all_but(['mom'])
        walk(mom, t, 6.0, 1.0, -4.0, 1.0, t0 - 0.2, t0 + 1.8, 'flat', speed_phase=1.3)
        a = mom.legs[0].rotation_euler.x; mom.pose(arms=((-a * 0.8, 0.06), (0.25, 0.18)), legs=(a, -a), head=(0, 0), lean=-0.05)
        LUNCH.location = front(mom, 0.35, 1.0, 1.95); LUNCH.rotation_euler = (0, 0, mom.root.rotation_euler.z)
        cx = mom.root.location.x
        aim(push(t, t0, t1, (cx - 6.0, 5.0, 3.6), (cx - 5.4, 4.6, 3.6)), (cx, 1.0, 3.6), lens=26, fstop=2.4)
    elif i == 8:  # twice last week.
        hide_all_but(['mom'])
        walk(mom, t, -6.0, 1.4, 4.0, 1.4, t0 - 0.2, t0 + 1.8, 'squint', speed_phase=1.3)
        a = mom.legs[0].rotation_euler.x; mom.pose(arms=((-a * 0.8, 0.06), (0.25, 0.18)), legs=(a, -a), head=(0, 0), lean=-0.05)
        LUNCH.location = front(mom, 0.35, 1.0, 1.95); LUNCH.rotation_euler = (0, 0, mom.root.rotation_euler.z)
        cx = mom.root.location.x
        aim(push(t, t0, t1, (cx + 6.0, 5.4, 4.2), (cx + 5.4, 5.0, 4.0)), (cx, 1.0, 3.8), lens=26, fstop=2.4)
    elif i == 9:  # I forgot my lunch.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(8)); stand(kid, t, 'grin', arms=((2.75, 0.3), (0.1, 0.1)), head=(0.1, 0.0))
        close_up(kid, t, t0, t1, side=-1.0, dist=(6.0, 5.0), lens=32)
    elif i == 10:  # Both times.
        hide_all_but(['kid', 'mom'])
        place(mom, -1.2, 0.6, yaw_to(1.0, 1.0)); stand(mom, t, 'flat', arms=((1.3, 0.1), (0.1, 0.1)), head=(0.3, 0))
        LUNCH.location = front(mom, 1.9, 2.9, -1.4)
        place(kid, 2.2, 1.6, yaw_to(-1.0, 0.8)); stand(kid, t, 'grin', head=(-0.2, 0))
        aim(push(t, t0, t1, (1.6, 9.5, 3.6), (1.3, 8.5, 3.5)), (0.6, 1.0, 3.2), lens=26, fstop=2.6)
    elif i == 11:  # Me? My feet never took me anywhere.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-10)); stand(kid, t, 'flat', head=(0.35, 0.0))
        aim(push(t, t0, t1, (1.4, 6.8, 2.6), (1.1, 6.0, 2.5)), (0.5, 0.8, 2.6), lens=26, fstop=2.4)
    elif i == 12:  # Until Tuesday.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(6)); stand(kid, t, 'shock', head=(-0.1, 0.0), breath=False)
        close_up(kid, t, t0, t1, dist=(5.4, 4.6), lens=34)
    elif i == 13:  # Tuesday was the last game of the season.
        hide_all_but(['kid'])
        GOAL.location = (*GOALPOS, 0.0)
        place(kid, GOALPOS[0], GOALPOS[1] + 0.8, 0.0); stand(kid, t, 'smile', arms=((0.3, 0.9), (0.3, 0.9)))
        aim(push(t, t0, t1, (GOALPOS[0] + 3.0, GOALPOS[1] + 7.6, 4.2), (GOALPOS[0] + 2.4, GOALPOS[1] + 7.0, 3.8)), (GOALPOS[0], GOALPOS[1] - 0.5, 2.6), lens=20, fstop=4.0)
    elif i == 14:  # I'm the only goalie we have.
        hide_all_but(['kid'])
        GOAL.location = (*GOALPOS, 0.0)
        place(kid, GOALPOS[0], GOALPOS[1] + 0.8, math.radians(-8)); stand(kid, t, 'grin', arms=((0.6, 1.2), (0.6, 1.2)), lean=-0.12)
        bounce(kid, t, 0.12, 9)
        aim(push(t, t0, t1, (GOALPOS[0] + 1.5, GOALPOS[1] + 8.5, 3.4), (GOALPOS[0] + 1.2, GOALPOS[1] + 7.4, 3.3)), (GOALPOS[0], GOALPOS[1] + 0.8, 3.0), lens=26, fstop=2.4)
    elif i == 15:  # Ten minutes before kickoff,
        hide_all_but(['kid'])
        GOAL.location = (*GOALPOS, 0.0)
        place(kid, GOALPOS[0], GOALPOS[1] + 0.8, math.radians(-6)); stand(kid, t, 'smug', arms=((0.6, 1.2), (0.6, 1.2)))
        close_up(kid, t, t0, t1, dist=(5.8, 4.9), lens=32)
    elif i == 16:  # my feet turned around.
        hide_all_but(['kid'])
        GOAL.location = (*GOALPOS, 0.0)
        u = sm((t - w(82)) / 0.35)
        place(kid, GOALPOS[0], GOALPOS[1] + 0.8, math.radians(-6 + 110 * u)); stand(kid, t, 'shock' if u > 0.3 else 'smug', arms=((0.6 + 0.8 * u, 1.2 - 0.6 * u), (0.6 + 0.8 * u, 1.2 - 0.6 * u)), head=(0, -1.0 * u))
        aim(push(t, t0, t1, (GOALPOS[0] - 2.0, GOALPOS[1] + 9.0, 3.6), (GOALPOS[0] - 1.8, GOALPOS[1] + 8.0, 3.4)), (GOALPOS[0], GOALPOS[1] + 0.8, 3.0), lens=26, fstop=2.4)
    elif i == 17:  # I grabbed a fence.
        hide_all_but(['kid'])
        place(kid, 8.0, -5.3, math.radians(0)); ph = (t - t0) * 2 * math.pi / 0.55; a = math.sin(ph) * 0.6
        kid.pose(arms=((-0.75, 0.15), (-0.75, 0.15)), legs=(a, -a), head=(-0.1, 0.25 * math.sin(t * 7)), lean=-0.2)
        kid.set_face('shock')
        aim(push(t, t0, t1, (10.5, 2.4, 3.2), (10.0, 1.6, 3.0)), (8.0, -5.6, 2.6), lens=28, fstop=2.2)
    elif i == 18:  # My feet kept going.
        hide_all_but(['kid'])
        dragged(kid, t, 9.0, -4.4, 2.0, -2.0, t0 - 0.1, t1 + 0.8, 'shock')
        cx, cy = kid.root.location.x, kid.root.location.y
        aim(push(t, t0, t1, (cx - 3.8, cy + 3.2, 1.0), (cx - 3.4, cy + 3.0, 1.0)), (cx, cy, 1.1), lens=26, fstop=2.0)
    elif i == 19:  # They walked me down the street.
        hide_all_but(['kid'])
        dragged(kid, t, 8.0, 1.0, -4.0, 1.0, t0 - 0.3, t1 + 1.0, 'squint')
        cx = kid.root.location.x
        aim(push(t, t0, t1, (cx - 7.5, 6.0, 4.6), (cx - 7.0, 5.6, 4.4)), (cx, 1.0, 3.0), lens=24, fstop=3.0)
    elif i == 20:  # Past my house.
        hide_all_but(['kid'])
        dragged(kid, t, 5.0, 1.0, -5.0, 1.0, t0 - 0.2, t1 + 0.4, 'sad', flail=False)
        kid.neck.rotation_euler = (0, 0, -1.0)
        cx = kid.root.location.x
        aim(push(t, t0, t1, (cx - 2.0, 15.0, 6.0), (cx - 2.5, 13.5, 5.5)), (cx - 1.0, -6.0, 5.0), lens=24, fstop=4.0)
    elif i == 21:  # Straight into old Mr. Grimes' yard.
        hide_all_but(['kid'])
        pile(True)
        dragged(kid, t, -34.0, 1.0, -36.0, -9.0, t0 - 0.2, t1 + 0.3, 'shock')
        aim(push(t, t0, t1, (-30.0, 9.0, 6.5), (-31.0, 7.5, 6.0)), (-36.5, -9.0, 2.6), lens=24, fstop=4.0)
    elif i == 22:  # Mr. Grimes yells at kids.
        hide_all_but(['grimes'])
        pile(True)
        place(gr, -42.0, -21.0, math.radians(15)); stand(gr, t, 'angry', arms=((0.5, 1.15), (0.5, 1.15)), head=(-0.1, 0.12 * math.sin(t * 9)), lean=-0.15)
        close_up(gr, t, t0, t1, dist=(6.6, 5.6), lens=30)
    elif i == 23:  # He keeps every ball that lands in his yard.
        hide_all_but(['grimes'])
        pile(True)
        place(gr, -41.0, -19.0, math.radians(30)); stand(gr, t, 'smug', arms=((1.3, 0.1), (1.3, 0.1)), head=(0.2, 0))
        HELD.location = front(gr, 1.7, 3.2)
        aim(push(t, t0, t1, (-36.0, -10.0, 3.6), (-36.6, -11.2, 3.5)), (-40.5, -17.5, 3.0), lens=26, fstop=3.0)
    elif i == 24:  # Thirty-seven balls.
        hide_all_but([])
        pile(True)
        aim(push(t, t0, t1, (PILE[0] + 1.5, PILE[1] + 7.5, 4.6), (PILE[0] + 1.2, PILE[1] + 6.2, 3.8)), (PILE[0], PILE[1], 0.8), lens=26, fstop=3.0)
    elif i == 25:  # I did not want to help Mr. Grimes.
        hide_all_but(['kid'])
        pile(True)
        place(kid, -34.0, -7.5, math.radians(-25)); stand(kid, t, 'angry', arms=((1.35, -0.4), (1.35, -0.4)), head=(0.0, 0.0))
        close_up(kid, t, t0, t1, side=1.0, dist=(6.0, 5.0), lens=32)
    elif i == 26:  # Then I heard him.
        hide_all_but(['kid'])
        place(kid, -34.0, -7.5, math.radians(-25)); u = ramp(t, w(133), 0.25)
        stand(kid, t, 'shock' if u > 0.4 else 'angry', arms=((1.35 * (1 - u), -0.4 * (1 - u)), (1.35 * (1 - u), -0.4 * (1 - u))), head=(0.0, 1.0 * u))
        close_up(kid, t, t0, t1, side=-0.8, dist=(5.6, 4.8), lens=34)
    elif i == 27:  # Behind the house.
        hide_all_but(['kid'])
        walk(kid, t, -30.0, -12.0, -26.0, -30.0, t0 - 0.3, t1 + 1.5, 'shock', speed_phase=1.3)
        cx, cy = kid.root.location.x, kid.root.location.y
        aim(push(t, t0, t1, (cx + 1.5, cy - 8.0, 4.0), (cx + 1.2, cy - 7.0, 3.8)), (cx, cy, 2.8), lens=26, fstop=3.0)
    elif i == 28:  # He had fallen.
        hide_all_but(['grimes'])
        lie(gr, -24.0, -36.0, math.radians(90), t, 'sad', head=(0.0, 0.0))
        aim(push(t, t0, t1, (-18.0, -28.5, 8.0), (-18.6, -29.5, 6.8)), (-21.3, -36.0, 0.6), lens=26, fstop=3.0)
    elif i == 29:  # He couldn't get up.
        hide_all_but(['grimes'])
        lie(gr, -24.0, -36.0, math.radians(90), t, 'sad', arms=((0.0, 0.25), (2.2 + 0.2 * math.sin(t * 3), 0.2)), head=(0.0, 0.3))
        hp = head_pos(gr)
        aim(push(t, t0, t1, hp + Vector((1.0, 1.5, 5.0)), hp + Vector((0.8, 1.2, 4.2))), hp, lens=30, fstop=2.0)
    elif i == 30:  # Nobody else heard him. Nobody.
        hide_all_but([])
        aim(push(t, t0, t1, (-10.0, 3.0, 3.2), (-14.0, 3.0, 3.2)), (-30.0, 0.0, 3.0), lens=24, fstop=4.0)
    elif i == 31:  # I sat with him until the ambulance came.
        hide_all_but(['grimes', 'kid'])
        touch('kid', 'grimes')
        lie(gr, -24.0, -36.0, math.radians(90), t, 'flat', head=(0.0, 0.5))
        place(kid, -20.6, -39.2, math.radians(-15)); sit(kid, t, 'sad', arms=((0.9, 0.1), (0.4, 0.1)), head=(0.35, 0))
        ambulance(t, (-21.0, -34.0), t > w(156) - 0.2)
        aim(push(t, t0, t1, (-19.5, -27.5, 4.2), (-19.8, -28.8, 3.8)), (-21.0, -37.0, 1.4), lens=26, fstop=2.6)
    elif i == 32:  # We lost the game.
        hide_all_but([])
        GOAL.location = (*GOALPOS, 0.0)
        u = span(t, t0, t1); HELD.location = (GOALPOS[0] + 2.0 - 1.0 * u, GOALPOS[1] + 6.0 - 7.5 * u, 0.45 + 1.4 * math.sin(math.pi * u))
        aim(push(t, t0, t1, (GOALPOS[0] + 3.5, GOALPOS[1] + 7.6, 2.4), (GOALPOS[0] + 3.0, GOALPOS[1] + 7.0, 2.2)), (GOALPOS[0], GOALPOS[1] - 1.0, 2.0), lens=20, fstop=4.0)
    elif i == 33:  # Nine to nothing.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-8)); stand(kid, t, 'smug', head=(0.15, 0.0))
        close_up(kid, t, t0, t1, side=1.0, dist=(5.6, 4.8), lens=34)
    elif i == 34:  # The next day, I knocked on his door.
        hide_all_but(['kid'])
        place(kid, -46.0, -27.6, math.pi); kn = 0.35 * abs(math.sin((t - w(169)) * 9)) if t > w(169) else 0
        stand(kid, t, 'flat', arms=((0.1, 0.1), (1.6 + kn, 0.1)))
        aim(push(t, t0, t1, (-40.0, -17.0, 4.2), (-41.0, -18.5, 4.0)), (-46.0, -28.5, 3.6), lens=26, fstop=3.0)
    elif i == 35:  # He gave me all thirty-seven balls.
        hide_all_but(['grimes', 'kid'])
        pile(True)
        place(gr, -41.5, -19.0, yaw_to(0.6, 1.0)); stand(gr, t, 'flat', arms=((0.2, 0.1), (1.2, 0.9)), head=(0.1, 0))
        place(kid, -35.5, -11.5, yaw_to(-0.5, 1.0)); stand(kid, t, 'shock' if t < w(177) else 'happy', head=(0.1, 0)); bounce(kid, t, 0.15 * ramp(t, w(177)), 8)
        aim(push(t, t0, t1, (-33.0, -1.0, 6.0), (-33.6, -2.5, 5.4)), (-38.5, -15.0, 2.4), lens=24, fstop=4.0)
    elif i == 36:  # He wasn't keeping them to be mean.
        hide_all_but(['grimes'])
        place(gr, -41.5, -19.0, math.radians(-10)); stand(gr, t, 'sad', head=(0.15, 0))
        close_up(gr, t, t0, t1, dist=(6.4, 5.4), lens=32)
    elif i == 37:  # He was waiting for someone to knock.
        hide_all_but(['grimes'])
        place(gr, -46.0, -27.4, math.radians(0)); stand(gr, t, 'sad', head=(0.0, 0.3 * math.sin((t - t0) * 2)))
        aim(push(t, t0, t1, (-44.0, -13.0, 4.6), (-44.5, -16.0, 4.2)), (-46.0, -27.5, 4.0), lens=26, fstop=3.0)
    elif i == 38:  # Now my feet take me to Mr. Grimes
        hide_all_but(['kid'])
        walk(kid, t, -20.0, 1.0, -32.0, 1.0, t0 - 0.2, t0 + 2.2, 'happy')
        a = kid.legs[0].rotation_euler.x; kid.pose(arms=((1.3, 0.1), (1.3, 0.1)), legs=(a, -a), head=(0, 0))
        HELD.location = front(kid, 1.7, 3.0)
        cx = kid.root.location.x
        aim(push(t, t0, t1, (cx - 6.0, 4.6, 3.2), (cx - 5.4, 4.3, 3.1)), (cx, 1.0, 3.0), lens=26, fstop=2.4)
    elif i == 39:  # every Tuesday.
        hide_all_but(['kid', 'grimes'])
        pile(True)
        place(gr, -43.5, -20.0, yaw_to(1.0, 0.8)); stand(gr, t, 'flat', head=(0.15, 0))
        place(kid, -39.5, -18.5, yaw_to(-1.0, 0.8)); stand(kid, t, 'happy', arms=((1.3, 0.1), (1.3, 0.1)), head=(-0.1, 0)); HELD.location = front(kid, 1.7, 3.0)
        aim(push(t, t0, t1, (-40.0, -9.0, 4.2), (-40.4, -10.5, 4.0)), (-41.5, -19.0, 3.4), lens=26, fstop=3.0)
    elif i == 40:  # He says nobody needs me there. He just says that.
        hide_all_but(['grimes'])
        place(gr, -43.5, -20.0, yaw_to(0.6, 1.0)); u = t > w(209)
        stand(gr, t, 'smile' if u else 'angry', arms=((0.1, 0.1), (1.55, 0.1)) if not u else ((0.1, 0.1), (0.1, 0.1)), head=(0.0, 0.0))
        close_up(gr, t, t0, t1, dist=(6.4, 5.4), lens=32)
    elif i == 41:  # In this town, your feet
        hide_all_but(['kid'])
        walk(kid, t, -24.0, 1.0, -34.0, 1.0, t0 - 0.2, t1 + 0.6, 'happy')
        cx = kid.root.location.x
        aim(push(t, t0, t1, (cx + 2.0, 13.0, 4.6), (cx + 1.0, 12.0, 4.4)), (cx - 1.0, 0.0, 2.6), lens=24, fstop=3.5)
    else:         # know who needs you before you do.
        hide_all_but(['kid', 'grimes'])
        pile(True)
        place(gr, -43.0, -19.5, yaw_to(1.0, 1.0)); stand(gr, t, 'happy' if t > w(222) else 'smile', arms=((1.3 * ramp(t, w(219), 0.3), 0.1),) * 2)
        place(kid, -38.2, -17.0, yaw_to(-1.0, 1.0)); stand(kid, t, 'happy', arms=((0.4, 0.2), (0.4, 0.2)))
        u = span(t, w(218), w(219) + 0.5)
        if u <= 0: HELD.location = front(kid, 1.2, 0.5)
        elif u < 1: p0 = front(kid, 1.2, 0.5); p1 = front(gr, 1.7, 3.1); HELD.location = p0.lerp(p1, u) + Vector((0, 0, 2.0 * math.sin(math.pi * u)))
        else: HELD.location = front(gr, 1.7, 3.1)
        aim(push(t, t0, t1, (-39.5, -6.0, 4.6), (-40.0, -8.5, 4.0)), (-40.6, -18.3, 3.2), lens=24, fstop=3.0)
