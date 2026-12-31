# "In this town, when you hold a grudge, you carry a rock."
CAST = {
    'kid': dict(top='tee', top_fab=fab_flat((0.48, 0.25, 0.8), 0.015, 81), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                shoes='white', hair='curly', hair_rgb=(0.06, 0.045, 0.035), face='angry', seed=81, wrinkle_k=6, skin='brown'),
    'theo': dict(top='tee', top_fab=fab_flat((0.93, 0.93, 0.9), 0.015, 82), sleeve='short', pants='track', stripe=(0.1, 0.35, 0.85),
                 pants_fab=fab_flat((0.12, 0.14, 0.2), 0.03, 83), shoes='white', hair='messy', hair_rgb=(0.85, 0.65, 0.3), face='sad', seed=82, skin='light'),
    'sis': dict(top='tee', top_fab=fab_flat((0.98, 0.6, 0.1), 0.015, 84), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', (0.85, 0.9, 1.0), 2.6),
                shoes='white', hair='long', hair_rgb=(0.85, 0.65, 0.3), face='flat', seed=84, skin='light'),
    'dad': dict(top='shirt', top_fab=fab_tile('plaid_red', None, 2.2), sleeve='long', pants='jeans', pants_fab=fab_tile('denim', (0.8, 0.8, 0.85), 2.6),
                shoes='brown', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), face='angry', seed=85, skin='brown'),
    'mom': dict(top='sweater', top_fab=fab_knit((0.15, 0.45, 0.5), (0.95, 0.92, 0.85), (0.85, 0.55, 0.1)), sleeve='long', pants='slacks',
                pants_fab=fab_flat((0.25, 0.22, 0.2), 0.04, 87), shoes='brown', hair='curly', hair_rgb=(0.06, 0.045, 0.035), face='smug', seed=86, skin='brown'),
    'cop': dict(top='police', top_fab=fab_flat((0.55, 0.72, 0.92), 0.04, 16), sleeve='short', pants='slacks', pants_fab=fab_flat((0.06, 0.08, 0.16), 0.05, 17),
                shoes='black', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), hat='police', face='flat', seed=16, skin='light'),
}
SCALE = {'kid': 0.78, 'theo': 0.8, 'sis': 0.6}
MUSIC = 'playful'
IDX = [0, 8, 12, 19, 24, 30, 32, 37, 41, 43, 47, 52, 55, 58, 61, 67, 73, 76, 82, 85, 89, 94, 101, 107, 110, 113, 117, 125,
       134, 141, 146, 148, 152, 157, 162, 167, 173, 177, 187, 190, 194, 197, 206]
SHOTS = [0.0] + [w(i) for i in IDX[1:]]
SOUNDS = [
    (w(11), 'thud', -4),            # you carry a rock
    (w(18), 'ding', -10),           # since 2009
    (w(31), 'boing', -8),           # It's Gary.
    (w(42), 'record_scratch', -8),  # It's Dad.
    (w(47), 'thud', -2),            # the biggest rock
    (w(68), 'thud', -4),            # crashed into a mailbox
    (w(75), 'whoosh', -8),          # then he ran
    (w(81), 'thud', -8),            # rock got bigger
    (w(107), 'thud', -6),           # bigger than mine
    (w(124), 'sting', -8),          # the truth
    (w(147), 'thud', -6),           # he crashed
    (w(166) - 1.4, 'riser', -10),   # build-up to the turn
    (w(166), 'ding', -6),           # it was for his dad
    (w(175), 'thud', 0),            # I dropped mine
    (w(196), 'ding', -6),           # not with two
    (w(211), 'cheer', -14),         # carry a friend
]

# ---------- props: rocks (Gary has eyes), a pebble, a bike, a mailbox ----------
_rockm = concrete('rockm', (0.4, 0.37, 0.34), 0.16, 0.7)
ROCK = {n: ellipsoid('rock_' + n, (1, 1, 1), (0, -400, 0), _rockm, rot=(0.3, 0.2, 0.5)) for n in ('kid', 'theo', 'dad', 'cop')}
_eyew = flat('eyew', (0.95, 0.95, 0.95), 0.3); _eyeb = flat('eyeb', (0.02, 0.02, 0.02), 0.3)
for _sx in (-1, 1):
    ellipsoid(f'gary_w{_sx}', (0.22, 0.12, 0.22), (_sx * 0.3, 0.92, 0.25), _eyew, ROCK['cop'])
    ellipsoid(f'gary_b{_sx}', (0.1, 0.06, 0.1), (_sx * 0.3, 1.02, 0.22), _eyeb, ROCK['cop'])
PEBBLE = ellipsoid('pebble', (0.16, 0.13, 0.11), (0, -400, 0), _rockm)
_metal = flat('bikem', (0.85, 0.1, 0.1), 0.35); _tire = flat('tire', (0.05, 0.05, 0.05), 0.8)
BIKE = empty('bike', (0, -400, 0))
for _sx in (-1, 1): rounded_cyl(f'wheel{_sx}', 1.0, 0.16, (_sx * 1.55, 0, 1.0), _tire, 0.06, BIKE).rotation_euler = (math.pi / 2, 0, 0)
box('bframe', (2.6, 0.14, 0.14), (0, 0, 1.7), _metal, 0.04, BIKE)
box('bdown', (0.14, 0.14, 1.2), (-0.2, 0, 1.15), _metal, 0.04, BIKE).rotation_euler = (0, 0.55, 0)
box('bseat', (0.7, 0.35, 0.15), (-0.7, 0, 2.15), _tire, 0.05, BIKE); box('bpost', (0.12, 0.12, 0.5), (-0.7, 0, 1.9), _metal, 0.03, BIKE)
box('bbar', (0.14, 1.3, 0.14), (1.3, 0, 2.35), _tire, 0.04, BIKE); box('bstem', (0.12, 0.12, 0.7), (1.3, 0, 2.0), _metal, 0.03, BIKE)
MAIL = empty('mailbox', (0, -400, 0))
box('mpost', (0.3, 0.3, 3.0), (0, 0, 1.5), flat('mpostm', (0.4, 0.28, 0.15), 0.8), 0.04, MAIL)
box('mbox', (0.9, 1.7, 0.9), (0, 0, 3.3), flat('mboxm', (0.12, 0.25, 0.65), 0.35), 0.15, MAIL)
MAILPOS = (-14.0, 3.6)


def span(t, t0, t1): return min(1.0, max(0.0, (t - t0) / max(1e-3, t1 - t0)))


def front(c, fwd, up, side=0.0):
    M = Matrix.LocRotScale(c.root.location, c.root.rotation_euler, c.root.scale)
    return M @ Vector((side, fwd, up))


def carry(c, name, r, up=2.5, lean=0.12, face=None):
    """Hold a rock of radius r (their own units) against the chest; arms around it, leaning back under it."""
    s = c.root.scale.x; o = ROCK[name]
    o.location = front(c, 0.6 + r, up); o.scale = (r * 1.12 * s, r * s, r * 0.9 * s); o.rotation_euler = (0.25, 0.15, c.root.rotation_euler.z)
    a = c.legs[0].rotation_euler.x
    c.pose(arms=((0.95, -0.05 + 0.08 * r), (0.95, -0.05 + 0.08 * r)), legs=(a, -a), head=(0.0, 0.0), lean=lean * min(1.5, r))
    if face: c.set_face(face)


def rock_on_ground(name, x, y, r, s=0.78):
    o = ROCK[name]; o.location = (x, y, 0.3 + r * 0.9 * s * 0.85); o.scale = (r * 1.12 * s, r * s, r * 0.9 * s); o.rotation_euler = (0.25, 0.15, 0.4)


def sit_on(c, z_seat, face, arms=((0.3, 0.1), (0.3, 0.1)), head=(0, 0)):
    s = c.root.scale.x
    c.pose(arms=arms, legs=(1.5, 1.5), head=head, lean=0.0); c.root.location.z = z_seat + 0.5 * s - 2.0 * s
    if face: c.set_face(face)


def bike_at(x, y, yaw, tip=0.0, z=0.3):
    BIKE.location = (x, y, z); BIKE.rotation_euler = (tip, 0, yaw)


def shot(t):
    import bisect
    kid, theo, sis, dad, mom, cop = (C[k] for k in ('kid', 'theo', 'sis', 'dad', 'mom', 'cop'))
    i = max(0, bisect.bisect_right(SHOTS, t) - 1); t0 = SHOTS[i]; t1 = SHOTS[i + 1] if i + 1 < len(SHOTS) else END_T
    k = span(t, t0, t1)
    for o in ROCK.values(): o.location = (0, -400, 0)
    PEBBLE.location = (0, -400, 0); BIKE.location = (0, -400, 0); MAIL.location = (*MAILPOS, 0.3)
    if i == 0:    # In this town, when you hold a grudge,
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-6)); stand(kid, t, 'angry', head=(0.05, 0.05 * math.sin(t * 2)))
        close_up(kid, t, t0, t1, dist=(6.0, 5.0), lens=32)
    elif i == 1:  # you carry a rock.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-12)); stand(kid, t, 'angry')
        g = ramp(t, w(11) - 0.05, 0.12)
        if g > 0: carry(kid, 'kid', 1.0 * g + 0.01, face='shock' if t < w(11) + 0.35 else 'angry')
        aim(push(t, t0, t1, (2.0, 8.5, 3.0), (1.6, 7.6, 2.8)), (0.5, 0.8, 2.6), lens=26, fstop=2.4)
    elif i == 2:  # Dad has carried a rock since 2009.
        hide_all_but(['dad'])
        walk(dad, t, 6.0, 1.0, -1.0, 1.0, t0 - 0.2, t0 + 3.0, 'angry', speed_phase=0.7); carry(dad, 'dad', 1.1)
        cx = dad.root.location.x
        aim(push(t, t0, t1, (cx - 6.5, 6.0, 3.8), (cx - 6.0, 5.6, 3.7)), (cx, 1.0, 3.6), lens=26, fstop=2.4)
    elif i == 3:  # Uncle Joe borrowed his lawnmower.
        hide_all_but(['dad'])
        place(dad, 0.5, 0.8, math.radians(10)); stand(dad, t, 'angry'); carry(dad, 'dad', 1.1, face='angry')
        dad.neck.rotation_euler = (0.0, 0, 0.35 * math.sin((t - t0) * 2.5))
        close_up(dad, t, t0, t1, side=-1.0, dist=(7.4, 6.4), up=-0.6, lens=30)
    elif i == 4:  # Officer Dan's rock has a name.
        hide_all_but(['cop'])
        place(cop, 0.5, 0.8, math.radians(-10)); stand(cop, t, 'smile'); carry(cop, 'cop', 1.0, face='smile')
        cop.neck.rotation_euler = (0.25, 0, 0)
        aim(push(t, t0, t1, (2.0, 9.5, 4.4), (1.6, 8.4, 4.2)), (0.5, 0.8, 3.4), lens=26, fstop=2.4)
    elif i == 5:  # It's Gary.
        hide_all_but(['cop'])
        place(cop, 0.5, 0.8, math.radians(-4)); stand(cop, t, 'happy'); carry(cop, 'cop', 1.0, face='happy')
        rp = ROCK['cop'].location.copy()
        aim(push(t, t0, t1, rp + Vector((0.6, 4.6, 0.6)), rp + Vector((0.5, 3.8, 0.5))), rp + Vector((0, 0, 0.3)), lens=32, fstop=1.8)
    elif i == 6:  # Mom carries a tiny pebble.
        hide_all_but(['mom'])
        place(mom, 0.5, 0.8, math.radians(-8)); stand(mom, t, 'smug', arms=((0.1, 0.1), (1.75, 0.15)), head=(0.15, 0))
        PEBBLE.location = front(mom, 1.6, 3.85, 1.35)
        close_up(mom, t, t0, t1, dist=(6.4, 5.4), up=-0.3, lens=30)
    elif i == 7:  # She won't say who.
        hide_all_but(['mom'])
        place(mom, 0.5, 0.8, math.radians(12)); stand(mom, t, 'smug', arms=((0.1, 0.1), (1.75, 0.15)), head=(0.0, -0.5))
        PEBBLE.location = front(mom, 1.6, 3.85, 1.35)
        close_up(mom, t, t0, t1, side=-1.0, dist=(6.2, 5.2), lens=32)
    elif i == 8:  # It's Dad.
        hide_all_but(['mom', 'dad'])
        place(mom, -1.4, 1.4, math.radians(-25)); stand(mom, t, 'smug', arms=((0.1, 0.1), (1.75, 0.15)), head=(0.0, -0.6))
        PEBBLE.location = front(mom, 1.6, 3.85, 1.35)
        place(dad, 3.8, -0.4, math.radians(20)); stand(dad, t, 'flat'); carry(dad, 'dad', 1.1, face='flat')
        aim(push(t, t0, t1, (1.2, 15.0, 4.6), (1.1, 13.5, 4.4)), (1.2, 0.6, 3.4), lens=24, fstop=3.0)
    elif i == 9:  # Me? I carry the
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(8)); stand(kid, t, 'angry'); carry(kid, 'kid', 1.4, face='angry')
        close_up(kid, t, t0, t1, side=-0.9, dist=(6.6, 5.8), up=-0.2, lens=30)
    elif i == 10: # biggest rock in fifth grade.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-10)); stand(kid, t, 'squint'); carry(kid, 'kid', 2.1, up=2.2, face='squint')
        aim(push(t, t0, t1, (2.4, 12.0, 6.4), (2.0, 10.5, 6.0)), (0.5, 1.2, 3.0), lens=24, fstop=3.0)
    elif i == 11: # Because of Theo.
        hide_all_but(['theo'])
        place(theo, 0.5, 0.8, math.radians(-6)); stand(theo, t, 'sad', head=(0.1, 0))
        close_up(theo, t, t0, t1, dist=(6.0, 5.0), lens=32)
    elif i == 12: # My best friend.
        hide_all_but(['theo', 'kid'])
        touch('theo', 'kid')
        place(kid, -0.7, 0.8, math.radians(-15)); stand(kid, t, 'happy', arms=((0.1, 0.1), (0.25, 1.05)))
        place(theo, 1.75, 1.2, math.radians(15)); stand(theo, t, 'happy', arms=((0.25, 1.05), (0.1, 0.1)))
        bounce(kid, t, 0.1, 7); bounce(theo, t + 0.2, 0.1, 7)
        aim(push(t, t0, t1, (0.6, 9.0, 3.6), (0.5, 8.0, 3.4)), (0.5, 1.0, 3.0), lens=26, fstop=2.6)
    elif i == 13: # Ex best friend.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-10 - 60 * ramp(t, t0 + 0.2, 0.3))); stand(kid, t, 'angry', arms=((1.35, -0.4), (1.35, -0.4)), head=(0.0, 0.3))
        close_up(kid, t, t0, t1, side=1.0, dist=(6.0, 5.0), lens=32)
    elif i == 14: # Theo took my bike without asking.
        hide_all_but(['theo'])
        walk(theo, t, 6.0, 1.4, -2.0, 1.4, t0 - 0.2, t0 + 1.8, 'grin', speed_phase=1.3)
        a = theo.legs[0].rotation_euler.x; theo.pose(arms=((0.7, 0.35), (-a * 0.8, 0.06)), legs=(a, -a), head=(0, 0))
        p = front(theo, 0.4, 0.0, -2.0); bike_at(p.x, p.y, theo.root.rotation_euler.z + math.pi / 2)
        cx = theo.root.location.x
        aim(push(t, t0, t1, (cx - 6.0, 6.5, 3.4), (cx - 5.4, 6.0, 3.2)), (cx, 1.0, 2.8), lens=26, fstop=2.4)
    elif i == 15: # He crashed it into a mailbox.
        hide_all_but(['theo'])
        u = ramp(t, w(68), 0.15)
        bike_at(MAILPOS[0] + 3.2 - 2.0 * u, MAILPOS[1] - 0.2, 0.0, tip=1.35 * u)
        MAIL.rotation_euler = (0, -0.35 * u, 0)
        place(theo, MAILPOS[0] + 4.5, MAILPOS[1] - 3.0, math.radians(20)); stand(theo, t, 'shock' if u > 0.5 else 'grin', arms=((1.6 * u, 0.6 * u), (1.6 * u, 0.6 * u)))
        aim(push(t, t0, t1, (MAILPOS[0] + 6.0, MAILPOS[1] + 9.0, 3.2), (MAILPOS[0] + 5.2, MAILPOS[1] + 8.0, 3.0)) + Vector((math.sin(t * 60) * 0.12 * pulse(t, w(68), w(68) + 0.3, 0.05), 0, 0)),
            (MAILPOS[0] + 2.4, MAILPOS[1] - 1.0, 2.0), lens=24, fstop=3.0)
    elif i == 16: # Then he ran.
        hide_all_but(['theo'])
        MAIL.rotation_euler = (0, -0.35, 0); bike_at(MAILPOS[0] + 1.2, MAILPOS[1] - 0.2, 0.0, tip=1.35)
        walk(theo, t, MAILPOS[0] + 3.5, MAILPOS[1] - 3.0, MAILPOS[0] - 8.0, MAILPOS[1] - 4.0, t0 - 0.1, t0 + 1.2, 'shock', speed_phase=1.8)
        aim(push(t, t0, t1, (MAILPOS[0] - 3.0, MAILPOS[1] + 9.0, 3.4), (MAILPOS[0] - 4.0, MAILPOS[1] + 8.5, 3.2)), (MAILPOS[0] - 2.0, MAILPOS[1] - 3.0, 2.4), lens=24, fstop=3.0)
    elif i == 17: # Every day my rock got bigger.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-6)); stand(kid, t, 'squint')
        carry(kid, 'kid', 1.2 + 0.9 * sm((t - w(80)) / 0.5), up=2.3, face='squint')
        aim(push(t, t0, t1, (1.6, 9.5, 3.8), (1.3, 8.6, 3.6)), (0.5, 1.2, 3.2), lens=26, fstop=2.4)
    elif i == 18: # I couldn't run.
        hide_all_but(['kid'])
        walk(kid, t, 3.0, 1.0, 1.0, 1.0, t0 - 0.3, t1 + 0.8, 'squint', speed_phase=0.5); carry(kid, 'kid', 2.1, up=2.2, face='squint')
        cx = kid.root.location.x
        aim(push(t, t0, t1, (cx - 5.5, 6.5, 2.6), (cx - 5.2, 6.0, 2.6)), (cx, 1.0, 2.8), lens=26, fstop=2.4)
    elif i == 19: # I couldn't play tag.
        hide_all_but(['kid', 'sis'])
        place(kid, -1.5, -0.4, math.radians(10)); stand(kid, t, 'sad'); carry(kid, 'kid', 2.1, up=2.2, face='sad')
        walk(sis, t, 7.0, 2.6, -4.0, 2.8, t0 - 0.1, t1, 'happy', speed_phase=1.8)
        aim(push(t, t0, t1, (1.6, 12.0, 3.6), (1.2, 10.8, 3.4)), (0.6, 1.0, 2.8), lens=24, fstop=3.0)
    elif i == 20: # I quit the soccer team.
        hide_all_but(['kid'])
        rock_on_ground('kid', 0.5, 0.6, 2.1)
        place(kid, 0.5, 0.6, math.radians(-8)); sit_on(kid, ROCK['kid'].location.z + ROCK['kid'].scale.z * 0.85, 'sad', head=(0.35, 0))
        aim(push(t, t0, t1, (1.8, 9.0, 4.6), (1.5, 8.0, 4.4)), (0.5, 0.6, 3.6), lens=26, fstop=2.4)
    elif i == 21: # And every day, Theo walked past me.
        hide_all_but(['kid', 'theo'])
        rock_on_ground('kid', -2.5, -0.6, 2.1)
        place(kid, -2.5, -0.6, math.radians(25)); sit_on(kid, ROCK['kid'].location.z + ROCK['kid'].scale.z * 0.85, 'angry', head=(0.0, -0.5))
        walk(theo, t, 8.0, 2.4, 0.5, 2.4, t0 - 0.2, t1 + 1.0, 'sad', speed_phase=0.6); carry(theo, 'theo', 2.4, up=2.2, face='sad')
        aim(push(t, t0, t1, (2.0, 14.0, 4.2), (1.6, 12.6, 4.0)), (1.5, 1.0, 3.0), lens=24, fstop=3.0)
    elif i == 22: # He was carrying a rock too.
        hide_all_but(['theo'])
        place(theo, 0.5, 1.2, math.radians(10)); stand(theo, t, 'sad'); carry(theo, 'theo', 2.4, up=2.2, face='sad')
        aim(push(t, t0, t1, (-1.2, 10.0, 5.6), (-1.0, 9.0, 5.4)), (0.5, 1.2, 4.0), lens=26, fstop=2.4)
    elif i == 23: # Bigger than mine.
        hide_all_but(['theo', 'kid'])
        place(theo, 2.0, 1.4, math.radians(-15)); stand(theo, t, 'sad'); carry(theo, 'theo', 2.6, up=2.2, face='sad')
        rock_on_ground('kid', -3.0, 0.0, 2.1)
        place(kid, -3.0, 0.0, math.radians(25)); sit_on(kid, ROCK['kid'].location.z + ROCK['kid'].scale.z * 0.85, 'shock', head=(0.0, -0.5))
        aim(push(t, t0, t1, (-0.2, 14.0, 3.0), (-0.3, 12.5, 2.8)), (-0.3, 0.6, 3.0), lens=22, fstop=4.0)
    elif i == 24: # Good, I thought.
        hide_all_but(['kid'])
        rock_on_ground('kid', 0.5, 0.6, 2.1)
        place(kid, 0.5, 0.6, math.radians(-10)); sit_on(kid, ROCK['kid'].location.z + ROCK['kid'].scale.z * 0.85, 'smug', arms=((1.35, -0.4), (1.35, -0.4)))
        hp = head_pos(kid)
        aim(push(t, t0, t1, hp + Vector((0.8, 5.6, -0.2)), hp + Vector((0.7, 4.8, -0.2))), hp + Vector((0, 0, -0.3)), lens=32, fstop=1.6)
    elif i == 25: # He's mad at himself.
        hide_all_but(['kid'])
        rock_on_ground('kid', 0.5, 0.6, 2.1)
        place(kid, 0.5, 0.6, math.radians(15)); sit_on(kid, ROCK['kid'].location.z + ROCK['kid'].scale.z * 0.85, 'smug', arms=((1.35, -0.4), (1.35, -0.4)), head=(0.0, 0.3))
        hp = head_pos(kid)
        aim(push(t, t0, t1, hp + Vector((-1.2, 5.4, 0.2)), hp + Vector((-1.0, 4.7, 0.2))), hp + Vector((0, 0, -0.3)), lens=32, fstop=1.6)
    elif i == 26: # Then his little sister told me the truth.
        hide_all_but(['kid', 'sis'])
        rock_on_ground('kid', -0.8, 0.0, 2.1)
        place(kid, -0.8, 0.0, yaw_to(1.0, 1.0)); sit_on(kid, ROCK['kid'].location.z + ROCK['kid'].scale.z * 0.85, 'flat', head=(0.1, 0))
        place(sis, 2.8, 1.8, yaw_to(-1.0, 0.7)); stand(sis, t, 'sad', arms=((0.4, 0.3), (1.0 + 0.3 * math.sin(t * 6), 0.4)), head=(-0.25, 0))
        aim(push(t, t0, t1, (1.6, 11.0, 4.4), (1.3, 9.8, 4.2)), (1.0, 0.9, 3.2), lens=26, fstop=2.6)
    elif i == 27: # That day, Theo was racing to the bus station.
        hide_all_but(['theo'])
        walk(theo, t, 8.0, 1.4, -6.0, 1.4, t0 - 0.1, t0 + 2.0, 'shock', speed_phase=1.8)
        a = theo.legs[0].rotation_euler.x; theo.pose(arms=((0.7, 0.35), (-a * 0.8, 0.06)), legs=(a, -a), head=(0, 0), lean=-0.1)
        p = front(theo, 0.4, 0.0, -2.0); bike_at(p.x, p.y, theo.root.rotation_euler.z + math.pi / 2)
        cx = theo.root.location.x
        aim(push(t, t0, t1, (cx - 6.5, 6.0, 2.4), (cx - 6.0, 5.6, 2.4)), (cx, 1.2, 2.8), lens=24, fstop=2.4)
    elif i == 28: # His dad was leaving town. For good.
        hide_all_but(['theo'])
        place(theo, 0.5, 2.8, math.radians(55)); stand(theo, t, 'sad', arms=((0.1, 0.1), (2.6, 0.5 + 0.3 * math.sin(t * 10))), head=(-0.1, 0.0))
        close_up(theo, t, t0, t1, side=0.8, dist=(6.0, 5.0), lens=32)
    elif i == 29: # Theo wanted to say goodbye.
        hide_all_but(['theo'])
        walk(theo, t, -2.0, 1.4, -14.0, 1.4, t0 - 0.1, t0 + 1.8, 'sad', speed_phase=1.8)
        a = theo.legs[0].rotation_euler.x; theo.pose(arms=((0.7, 0.35), (-a * 0.8, 0.06)), legs=(a, -a), head=(0, 0), lean=-0.1)
        p = front(theo, 0.4, 0.0, -2.0); bike_at(p.x, p.y, theo.root.rotation_euler.z + math.pi / 2)
        cx = theo.root.location.x
        aim(push(t, t0, t1, (cx - 7.0, 9.0, 4.4), (cx - 6.5, 8.4, 4.2)), (cx, 1.2, 2.6), lens=24, fstop=3.0)
    elif i == 30: # He crashed.
        hide_all_but(['theo'])
        u = ramp(t, w(147), 0.12)
        bike_at(MAILPOS[0] + 3.2 - 2.0 * u, MAILPOS[1] - 0.2, 0.0, tip=1.35 * u); MAIL.rotation_euler = (0, -0.35 * u, 0)
        place(theo, MAILPOS[0] + 4.2, MAILPOS[1] - 2.0, math.radians(30)); stand(theo, t, 'shock', arms=((1.6, 0.6), (1.6, 0.6)), lean=-0.3 * u)
        aim(push(t, t0, t1, (MAILPOS[0] + 9.0, MAILPOS[1] + 6.0, 2.2), (MAILPOS[0] + 8.2, MAILPOS[1] + 5.4, 2.2)) + Vector((math.sin(t * 60) * 0.15 * pulse(t, w(147), w(147) + 0.3, 0.05), 0, 0)),
            (MAILPOS[0] + 2.6, MAILPOS[1] - 1.0, 2.2), lens=24, fstop=3.0)
    elif i == 31: # He never made it.
        hide_all_but(['theo'])
        MAIL.rotation_euler = (0, -0.35, 0); bike_at(MAILPOS[0] + 1.2, MAILPOS[1] - 0.2, 0.0, tip=1.35)
        place(theo, MAILPOS[0] + 3.5, MAILPOS[1] - 2.6, math.radians(-15)); sit_on(theo, 0.3, 'sad', arms=((0.5, 0.1), (0.5, 0.1)), head=(0.4, 0))
        aim(push(t, t0, t1, (MAILPOS[0] + 5.5, MAILPOS[1] + 5.0, 4.0), (MAILPOS[0] + 5.0, MAILPOS[1] + 4.4, 3.6)), (MAILPOS[0] + 3.2, MAILPOS[1] - 2.6, 1.6), lens=26, fstop=2.4)
    elif i == 32: # His rock wasn't for me.
        hide_all_but(['theo'])
        place(theo, 0.5, 1.2, math.radians(-8)); stand(theo, t, 'sad'); carry(theo, 'theo', 2.4, up=2.2, face='sad')
        hp = head_pos(theo)
        aim(push(t, t0, t1, hp + Vector((0.8, 6.0, 0.6)), hp + Vector((0.6, 5.2, 0.5))), hp + Vector((0, 0, -0.4)), lens=32, fstop=1.8)
    elif i == 33: # It wasn't even for himself.
        hide_all_but(['theo'])
        place(theo, 0.5, 1.2, math.radians(12)); stand(theo, t, 'sad'); carry(theo, 'theo', 2.4, up=2.2, face='sad')
        theo.neck.rotation_euler = (-0.35, 0, 0)
        aim(push(t, t0, t1, (-1.5, 13.0, 7.0), (-1.2, 11.5, 6.6)), (0.5, 1.2, 3.2), lens=24, fstop=3.0)
    elif i == 34: # It was for his dad.
        hide_all_but(['kid'])
        rock_on_ground('kid', 0.5, 0.6, 2.1)
        place(kid, 0.5, 0.6, math.radians(-8)); sit_on(kid, ROCK['kid'].location.z + ROCK['kid'].scale.z * 0.85, 'shock')
        hp = head_pos(kid)
        aim(push(t, t0, t1, hp + Vector((0.6, 5.0, -0.2)), hp + Vector((0.5, 4.3, -0.2))), hp + Vector((0, 0, -0.3)), lens=34, fstop=1.6)
    elif i == 35: # And he'd been carrying it alone.
        hide_all_but(['theo'])
        walk(theo, t, 4.0, 1.4, 0.0, 1.4, t0 - 0.2, t1 + 0.6, 'sad', speed_phase=0.5); carry(theo, 'theo', 2.6, up=2.2, face='sad')
        cx = theo.root.location.x
        aim(push(t, t0, t1, (cx - 2.0, 20.0, 7.0), (cx - 2.0, 22.0, 8.0)), (cx, 1.0, 2.8), lens=26, fstop=4.0)
    elif i == 36: # So I dropped mine.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-6)); stand(kid, t, 'flat')
        td = w(175)
        if t < td: carry(kid, 'kid', 2.1, up=2.2, face='flat')
        else:
            u = min(1.0, (t - td) / 0.25); stand(kid, t, 'smile' if t > td + 0.5 else 'flat', arms=((0.6 * (1 - u), 0.3), (0.6 * (1 - u), 0.3)))
            o = ROCK['kid']; s = kid.root.scale.x; r = 2.1 * (1 - 0.0 * u)
            p = front(kid, 0.6 + r, 2.2); o.location = Vector((p.x, p.y, lerp(p.z, 0.3 + r * 0.9 * s * 0.85, u * u)))
            o.scale = (r * 1.12 * s, r * s, r * 0.9 * s)
        aim(push(t, t0, t1, (1.8, 10.5, 3.6), (1.4, 9.4, 3.2)) + Vector((math.sin(t * 60) * 0.15 * pulse(t, td + 0.25, td + 0.5, 0.05), 0, 0)), (0.5, 1.2, 2.8), lens=24, fstop=3.0)
    elif i == 37: # I walked over and grabbed one side of his rock.
        hide_all_but(['kid', 'theo'])
        touch('kid', 'theo')
        place(theo, 2.6, 1.2, math.radians(-20)); stand(theo, t, 'shock' if t > w(181) else 'sad'); carry(theo, 'theo', 2.4, up=2.2, face='shock' if t > w(181) else 'sad')
        walk(kid, t, -4.0, 1.4, -0.6, 2.6, t0 - 0.1, w(181), 'flat')
        if t > w(181): kid.pose(arms=((1.2, 0.0), (1.2, 0.0)), legs=(0, 0), head=(0, 0)); kid.root.rotation_euler.z = yaw_to(1.0, 0.2)
        aim(push(t, t0, t1, (0.6, 12.0, 4.0), (0.5, 10.8, 3.8)), (0.8, 1.6, 3.0), lens=24, fstop=3.0)
    elif i in (38, 39): # It was heavy. / But not that heavy.
        hide_all_but(['kid', 'theo'])
        touch('kid', 'theo')
        easy = i == 39
        place(theo, 2.4, 1.0, math.radians(-30)); stand(theo, t, 'smile' if easy else 'squint'); carry(theo, 'theo', 2.0, up=2.6 if easy else 2.0, lean=0.04 if easy else 0.12, face='smile' if easy else 'squint')
        place(kid, -0.9, 1.4, math.radians(35)); stand(kid, t, 'smile' if easy else 'squint', arms=((1.1, 0.1), (1.1, 0.1)), lean=0.04 if easy else 0.15)
        aim(push(t, t0, t1, (1.0, 10.0, 3.4), (0.9, 9.0, 3.2)), (0.8, 1.0, 3.0), lens=26, fstop=2.6)
    elif i == 40: # Not with two.
        hide_all_but(['kid', 'theo'])
        touch('kid', 'theo')
        place(theo, 1.9, 1.0, math.radians(-20)); stand(theo, t, 'happy'); carry(theo, 'theo', 1.4, up=2.6, lean=0.02, face='happy')
        place(kid, -0.3, 1.6, math.radians(25)); stand(kid, t, 'happy', arms=((1.1, 0.1), (1.1, 0.1)))
        aim(push(t, t0, t1, (0.9, 12.5, 4.4), (0.8, 11.2, 4.2)), (0.8, 1.2, 3.4), lens=26, fstop=2.4)
    elif i == 41: # In this town, you can carry a grudge alone.
        hide_all_but(['kid', 'theo'])
        touch('kid', 'theo')
        x0 = 4.0 - 6.0 * k
        walk(theo, t, 6.0, 1.0, -6.0, 1.0, t0 - 0.6, t1 + 0.9, 'happy', speed_phase=0.8); carry(theo, 'theo', 1.6 - 0.6 * k, up=2.6, lean=0.02, face='happy')
        walk(kid, t, 6.0, 3.6, -6.0, 3.6, t0 - 0.6, t1 + 0.9, 'happy', speed_phase=0.8)
        a = kid.legs[0].rotation_euler.x; kid.pose(arms=((0.9, -0.3), (0.2, 0.1)), legs=(a, -a), head=(0, 0))
        cx = theo.root.location.x
        aim(push(t, t0, t1, (cx - 9.0, 9.0, 5.0), (cx - 8.5, 8.6, 4.8)), (cx, 2.2, 3.0), lens=24, fstop=3.5)
    else:         # You can't carry a friend alone.
        hide_all_but(['kid', 'theo'])
        touch('kid', 'theo')
        walk(theo, t, 4.0, 1.0, -3.0, 1.0, t0 - 0.4, t1 + 0.5, 'happy', speed_phase=0.9)
        a = theo.legs[0].rotation_euler.x; theo.pose(arms=((0.1, 0.1), (0.25, 1.05)), legs=(a, -a), head=(0, 0))
        walk(kid, t, 4.0, 3.4, -3.0, 3.4, t0 - 0.4, t1 + 0.5, 'happy', speed_phase=0.9)
        a = kid.legs[0].rotation_euler.x; kid.pose(arms=((0.25, 1.05), (0.1, 0.1)), legs=(a, -a), head=(0, 0))
        cx = theo.root.location.x
        aim(push(t, t0, t1, (cx - 7.0, 6.0, 3.6), (cx - 8.0, 7.5, 6.5)), (cx, 2.2, 3.2), lens=26, fstop=3.0)
