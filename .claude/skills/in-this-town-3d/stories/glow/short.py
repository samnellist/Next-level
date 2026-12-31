# "In this town, when someone misses you, you glow."
CAST = {
    'kid': dict(top='tee', top_fab=fab_flat((0.1, 0.62, 0.66), 0.015, 61), sleeve='long', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                shoes='white', hair='swoop', hair_rgb=(0.95, 0.28, 0.03), face='flat', seed=61, wrinkle_k=6, skin='pale'),
    'max': dict(top='sweater', top_fab=fab_flat((0.32, 0.33, 0.36), 0.05, 62), rib=(0.2, 0.2, 0.22), sleeve='long', pants='track', stripe=(0.9, 0.9, 0.9),
                pants_fab=fab_flat((0.06, 0.06, 0.08), 0.04, 63), shoes='black', hair='messy', hair_rgb=(0.06, 0.045, 0.035), face='angry', seed=62, skin='pale'),
    'mom': dict(top='sweater', top_fab=fab_knit((0.62, 0.08, 0.1), (0.95, 0.92, 0.85), (0.1, 0.35, 0.18)), sleeve='long', pants='jeans',
                pants_fab=fab_tile('denim', (0.8, 0.8, 0.85), 2.6), shoes='brown', hair='long', hair_rgb=(0.75, 0.25, 0.04), face='smile', seed=64, skin='pale'),
    'dad': dict(top='shirt', top_fab=fab_tile('check_blue', None, 2.2), sleeve='long', pants='slacks', pants_fab=fab_flat((0.35, 0.3, 0.22), 0.04, 66),
                shoes='brown', hair='horseshoe', hair_rgb=(0.3, 0.14, 0.05), face='smile', seed=65, skin='pale'),
    'kidh': dict(top='sweater', top_fab=fab_flat((0.32, 0.33, 0.36), 0.05, 62), rib=(0.2, 0.2, 0.22), sleeve='long', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                 shoes='white', hair='swoop', hair_rgb=(0.95, 0.28, 0.03), face='sad', seed=61, wrinkle_k=7, skin='pale'),
    'room': dict(top='tee', top_fab=fab_flat((0.95, 0.5, 0.1), 0.015, 67), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', (0.8, 0.8, 0.85), 2.6),
                 shoes='white', hair='swoop', hair_rgb=(0.85, 0.65, 0.3), face='squint', seed=67, skin='tan'),
    'price': dict(top='suit', top_fab=fab_flat((0.04, 0.04, 0.05), 0.06, 14), sleeve='long', tie=(0.85, 0.65, 0.1), pants='slacks',
                  pants_fab=fab_flat((0.04, 0.04, 0.05), 0.06, 15), shoes='black', face='flat', seed=14, skin='tan'),
    'cop': dict(top='police', top_fab=fab_flat((0.55, 0.72, 0.92), 0.04, 16), sleeve='short', pants='slacks', pants_fab=fab_flat((0.06, 0.08, 0.16), 0.05, 17),
                shoes='black', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), hat='police', face='flat', seed=16, skin='light'),
}
SCALE = {'kid': 0.74, 'kidh': 0.74, 'max': 0.95, 'room': 0.95}
MUSIC = 'playful'
BLOOM = dict(threshold=0.95, strength=0.9, size=8)
IDX = [0, 9, 15, 19, 26, 31, 36, 38, 44, 48, 52, 55, 60, 65, 71, 73, 76, 81, 88, 93, 98, 101, 108, 113, 119, 123, 126, 131, 135,
       140, 146, 152, 156, 162, 166, 170, 174, 179, 184, 192, 195, 205]
SHOTS = [0.0] + [w(i) for i in IDX[1:]]
SOUNDS = [
    (w(8), 'ding', -6),             # you glow
    (w(12), 'pop', -8),             # Biscuit glows
    (w(21), 'pop', -8),             # Dan glows
    (w(36), 'record_scratch', -10), # Not once.
    (w(51), 'sting', -10),          # he got mean
    (w(53), 'thud', -4),            # slammed doors
    (w(59), 'gasp', -10),           # the baby
    (w(75), 'record_scratch', -8),  # "Good."
    (w(84), 'boing', -8),           # why am I glowing
    (w(118), 'ding', -8),           # brighter
    (w(125), 'crowd_laugh', -14),   # sunglasses
    (w(129), 'ding', -4),           # I started glowing too
    (w(149), 'whoosh', -6),         # so bright
    (w(162) - 1.4, 'riser', -10),   # build-up
    (w(163), 'ding', -4),           # it's you
    (w(209), 'cheer', -12),         # the glow
]

# ---------- props: Biscuit the dog (boxes), a duffel bag, a photo frame, sunglasses ----------
_fur = flat('fur', (0.55, 0.32, 0.12), 0.85); _furd = flat('furd', (0.25, 0.13, 0.05), 0.85); _nose = flat('nose', (0.03, 0.03, 0.03), 0.3)
DOG = empty('dog', (0, -400, 0))
box('dbody', (1.0, 2.0, 1.0), (0, 0, 1.4), _fur, 0.12, DOG); box('dhead', (1.0, 1.0, 0.95), (0, 1.25, 2.1), _fur, 0.15, DOG)
box('dsnout', (0.55, 0.5, 0.45), (0, 1.9, 1.95), _fur, 0.1, DOG); box('dnose', (0.22, 0.12, 0.18), (0, 2.17, 2.08), _nose, 0.04, DOG)
for _sx in (-1, 1):
    box(f'dear{_sx}', (0.22, 0.42, 0.75), (_sx * 0.55, 1.15, 2.2), _furd, 0.06, DOG)
    box(f'deye{_sx}', (0.14, 0.05, 0.16), (_sx * 0.22, 1.76, 2.3), _nose, 0.02, DOG)
    for _sy in (-1, 1): box(f'dleg{_sx}{_sy}', (0.32, 0.32, 0.95), (_sx * 0.32, _sy * 0.7, 0.45), _fur, 0.05, DOG)
TAIL = empty('dtailP', (0, -1.0, 1.75), DOG); box('dtail', (0.18, 0.7, 0.18), (0, -0.3, 0.15), _furd, 0.05, TAIL)
class _Dog: pass
DOGC = _Dog(); DOGC.root = DOG; DOGC.name = 'dog'; DOGC.halo = None
BAG = ellipsoid('bag', (0.55, 1.2, 0.5), (0, -400, 0), flat('bagm', (0.08, 0.14, 0.35), 0.7))
FRAME = empty('frameP', (0, -400, 0))
box('frameB', (1.0, 0.1, 1.25), (0, 0, 0), flat('framem', (0.9, 0.85, 0.7), 0.5), 0.03, FRAME)
box('frameI', (0.78, 0.12, 1.0), (0, 0.0, 0), flat('photom', (0.45, 0.62, 0.85), 0.4), 0.0, FRAME)
SHADES = [None]


def span(t, t0, t1): return min(1.0, max(0.0, (t - t0) / max(1e-3, t1 - t0)))


def front(c, fwd, up, side=0.0):
    M = Matrix.LocRotScale(c.root.location, c.root.rotation_euler, c.root.scale)
    return M @ Vector((side, fwd, up))


def dog_at(x, y, yaw, t, k=0.0):
    DOG.location = (x, y, 0.3); DOG.rotation_euler = (0, 0, yaw); DOG.scale = (0.85,) * 3
    TAIL.rotation_euler = (0.4, 0, 0.6 * math.sin(t * 14))
    glow(DOGC, k)
    if DOGC.halo: DOGC.halo[0].energy = 700 * k


def shades_on(c):
    if SHADES[0] is None:
        SHADES[0] = box('shades', (1.25, 0.12, 0.3), (0, 0, 0), flat('shadem', (0.02, 0.02, 0.03), 0.15), 0.05, c.head)
    bpy.context.view_layer.update()
    bb = [Vector(v) for v in c.head.bound_box]; ymax = max(v.y for v in bb); zc = (max(v.z for v in bb) + min(v.z for v in bb)) / 2
    SHADES[0].location = (0, ymax + 0.02, zc + 0.12); SHADES[0].hide_render = False


def shot(t):
    import bisect
    kid, kidh, mx, mom, dad, price, cop, room = (C[k] for k in ('kid', 'kidh', 'max', 'mom', 'dad', 'price', 'cop', 'room'))
    i = max(0, bisect.bisect_right(SHOTS, t) - 1); t0 = SHOTS[i]; t1 = SHOTS[i + 1] if i + 1 < len(SHOTS) else END_T
    k = span(t, t0, t1)
    DOG.location = (0, -400, 0); BAG.location = (0, -400, 0); FRAME.location = (0, -400, 0)
    if DOGC.halo:
        DOGC.halo[0].energy = 0
        for n in DOGC.halo[1]: n.inputs['Emission Strength'].default_value = 0.0
    if SHADES[0] is not None: SHADES[0].hide_render = True
    if i == 0:    # In this town, when someone misses you, you glow.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-6)); stand(kid, t, 'shock' if t > w(8) else 'flat', head=(0.0, 0.05 * math.sin(t * 2)),
                                                      arms=((0.4 * ramp(t, w(8)), 0.3), (0.4 * ramp(t, w(8)), 0.3)))
        glow(kid, 0.9 * ramp(t, w(8) - 0.1, 0.3))
        close_up(kid, t, t0, t1, dist=(6.0, 5.0), lens=32)
    elif i == 1:  # Our dog Biscuit glows all day
        hide_all_but([])
        dog_at(0.5, -1.0, math.radians(-25), t, 0.9)
        aim(push(t, t0, t1, (3.2, 6.5, 2.6), (2.6, 5.4, 2.4)), (0.5, -0.6, 1.6), lens=30, fstop=2.0)
    elif i == 2:  # while we're at school.
        hide_all_but([])
        dog_at(-1.0, 1.0, math.radians(10), t, 0.9)
        aim(push(t, t0, t1, (-2.5, 14.0, 4.5), (-2.0, 12.0, 4.0)), (-1.0, 0.0, 2.0), lens=24, fstop=4.0)
    elif i == 3:  # Officer Dan glows on his day off.
        hide_all_but(['cop'])
        place(cop, 0.5, 0.8, math.radians(-8)); stand(cop, t, 'smile', arms=((0.2, 0.3), (0.2, 0.3)), head=(0.0, 0.1))
        glow(cop, 0.85)
        close_up(cop, t, t0, t1, dist=(6.8, 5.8), up=0.1, lens=30)
    elif i == 4:  # Nobody knows who misses him.
        hide_all_but(['cop'])
        place(cop, 0.5, 0.8, math.radians(12)); stand(cop, t, 'squint', arms=((0.6, 1.0), (0.6, 1.0)), head=(-0.1, 0.25 * math.sin((t - t0) * 4)))
        glow(cop, 0.85)
        aim(push(t, t0, t1, (-2.2, 10.0, 4.0), (-1.8, 9.0, 3.8)), (0.5, 0.8, 3.6), lens=24, fstop=3.0)
    elif i == 5:  # Mr. Price has never glowed.
        hide_all_but(['price'])
        place(price, 0.5, 0.8, math.radians(-6)); stand(price, t, 'flat', head=(0.05, 0))
        close_up(price, t, t0, t1, dist=(6.6, 5.6), lens=30)
    elif i == 6:  # Not once.
        hide_all_but(['price'])
        place(price, 0.5, 0.8, math.radians(-6)); stand(price, t, 'angry', arms=((1.3, -0.4), (1.3, -0.4)), head=(0.05, 0))
        aim(push(t, t0, t1, (1.0, 12.0, 4.0), (0.8, 13.5, 4.4)), (0.5, 0.8, 3.6), lens=24, fstop=3.5)
    elif i == 7:  # My big brother Max
        hide_all_but(['max'])
        place(mx, 0.5, 0.8, math.radians(-8)); stand(mx, t, 'flat', head=(0.05, 0.04 * math.sin(t * 2)))
        close_up(mx, t, t0, t1, dist=(6.4, 5.4), lens=32)
    elif i == 8:  # used to glow all the time.
        hide_all_but(['max', 'kid'])
        place(mx, -0.6, 0.6, math.radians(-25)); stand(mx, t, 'happy', arms=((0.1, 0.1), (0.4, 1.0)))
        place(kid, 2.2, 1.4, math.radians(20)); stand(kid, t, 'happy', head=(-0.2, 0.3)); bounce(kid, t, 0.15, 7)
        touch('max', 'kid'); glow(mx, 0.75)
        aim(push(t, t0, t1, (1.4, 11.5, 4.0), (1.0, 10.0, 3.8)), (0.7, 0.9, 3.3), lens=24, fstop=3.0)
    elif i == 9:  # Then he got mean.
        hide_all_but(['max'])
        place(mx, 0.5, 0.8, math.radians(10)); stand(mx, t, 'angry' if t > w(51) - 0.1 else 'flat', head=(0.1, 0))
        glow(mx, 0.75 * (1 - ramp(t, t0 + 0.1, 0.5)))
        close_up(mx, t, t0, t1, side=-1.0, dist=(6.2, 5.2), lens=32)
    elif i == 10:  # He slammed doors.
        hide_all_but(['max'])
        walk(mx, t, 0.0, -27.5, 1.5, -21.5, w(53) - 0.1, w(53) + 1.4, 'angry')
        aim(push(t, t0, t1, (4.5, -12.0, 4.2), (3.8, -13.5, 4.0)) + Vector((math.sin(t * 60) * 0.12 * pulse(t, w(53), w(53) + 0.2, 0.05), 0, 0)),
            (0.5, -26.0, 4.0), lens=26, fstop=3.0)
    elif i == 11:  # He called me "the baby."
        hide_all_but(['max', 'kid'])
        place(mx, -1.0, 0.4, yaw_to(1.0, 0.8)); stand(mx, t, 'smug', arms=((1.55, 0.0), (0.1, 0.1)), head=(0.25, 0))
        place(kid, 2.4, 1.6, yaw_to(-0.6, 1.0)); stand(kid, t, 'sad', head=(-0.15, 0.2))
        aim(push(t, t0, t1, (2.2, 9.5, 3.4), (1.8, 8.4, 3.3)), (0.8, 0.9, 3.4), lens=26, fstop=2.6)
    elif i == 12:  # Nobody wanted to miss Max.
        hide_all_but(['max', 'price', 'cop'])
        walk(mx, t, 3.5, 1.4, 0.5, 1.4, t0 - 0.2, t1 + 0.6, 'angry')
        place(price, -3.0, -0.4, math.radians(40 - 160 * ramp(t, t0 + 0.3, 0.5))); stand(price, t, 'flat')
        place(cop, -6.5, 0.8, math.radians(40 - 150 * ramp(t, t0 + 0.45, 0.5))); stand(cop, t, 'flat')
        aim(push(t, t0, t1, (0.6, 15.0, 5.0), (0.4, 13.5, 4.6)), (0.0, 0.6, 3.4), lens=22, fstop=4.0)
    elif i == 13:  # In September, Max left for college.
        hide_all_but(['max'])
        walk(mx, t, 4.0, 1.0, -12.0, 1.0, t0 - 0.2, t0 + 3.6, 'flat')
        mx.pose(arms=((0.1, 0.1), (0.1, 0.35)), legs=(mx.legs[0].rotation_euler.x, mx.legs[1].rotation_euler.x), head=(0, 0))
        BAG.location = front(mx, 0.0, 2.2, 2.2); BAG.rotation_euler = (0, 0, mx.root.rotation_euler.z)
        cx = mx.root.location.x
        aim(push(t, t0, t1, (cx + 7.0, 9.0, 4.5), (cx + 8.0, 9.5, 4.8)), (cx, 1.0, 3.2), lens=26, fstop=3.0)
    elif i == 14:  # Mom cried.
        hide_all_but(['mom'])
        place(mom, 0.5, 0.8, math.radians(-8)); stand(mom, t, 'sad', arms=((2.3, 0.4), (0.1, 0.1)), head=(0.15, 0))
        close_up(mom, t, t0, t1, dist=(6.4, 5.6), lens=32)
    elif i == 15:  # I said, "Good."
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(10)); stand(kid, t, 'smug', arms=((1.3, -0.4), (1.3, -0.4)), head=(-0.1, 0))
        close_up(kid, t, t0, t1, side=-1.0, dist=(6.0, 5.0), lens=32)
    elif i == 16:  # That night, Max called home.
        hide_all_but(['max'])
        place(mx, -46.0, -23.0, math.radians(-10)); stand(mx, t, 'flat', arms=((2.6, 0.25), (0.1, 0.1)), head=(0.0, 0.1))
        glow(mx, 0.45)
        aim(push(t, t0, t1, (-43.0, -9.0, 4.4), (-43.6, -11.0, 4.2)), (-46.0, -23.0, 3.8), lens=26, fstop=3.0)
    elif i == 17:  # "Why am I glowing? Who misses me?"
        hide_all_but(['max'])
        place(mx, -46.0, -23.0, math.radians(8)); u = ramp(t, w(85), 0.2)
        stand(mx, t, 'shock', arms=((0.9 + 0.6 * u, 0.15), (0.9 + 0.6 * u, 0.15)), head=(0.45 - 0.5 * u, 0.0))
        glow(mx, 0.6)
        close_up(mx, t, t0, t1, dist=(6.2, 5.2), up=-0.2, lens=30)
    elif i == 18:  # Mom said it wasn't her.
        hide_all_but(['mom'])
        place(mom, 0.5, 0.8, math.radians(12)); stand(mom, t, 'flat', arms=((2.6, 0.25), (0.1, 0.1)), head=(0.0, 0.3 * math.sin((t - t0) * 9)))
        close_up(mom, t, t0, t1, side=-1.0, dist=(6.4, 5.6), lens=30)
    elif i == 19:  # Dad said it wasn't him.
        hide_all_but(['dad'])
        place(dad, 0.5, 0.8, math.radians(-10)); u = ramp(t, w(96), 0.2)
        stand(dad, t, 'flat', arms=((0.4 + 0.5 * u, 0.3 + 0.7 * u), (0.4 + 0.5 * u, 0.3 + 0.7 * u)), head=(0.0, 0))
        close_up(dad, t, t0, t1, dist=(6.8, 5.8), lens=30)
    elif i == 20:  # I said nothing.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-12)); stand(kid, t, 'flat', head=(0.2, -0.35))
        close_up(kid, t, t0, t1, side=1.2, dist=(5.4, 4.8), lens=34)
    elif i == 21:  # Every night, I sat on his bed.
        hide_all_but(['kid'])
        place(kid, 0.0, -22.5, math.radians(15)); stand(kid, t, 'sad', head=(-0.35, 0.1))
        aim(push(t, t0, t1, (2.5, -14.0, 3.0), (2.0, -15.5, 3.2)), (0.0, -24.0, 4.5), lens=24, fstop=2.4)
    elif i == 22:  # I wore his old hoodie.
        hide_all_but(['kidh'])
        place(kidh, 0.5, 0.8, math.radians(-8)); stand(kidh, t, 'sad', arms=((1.3, -0.35), (1.3, -0.35)), head=(0.15, 0))
        close_up(kidh, t, t0, t1, dist=(6.2, 5.2), up=-0.4, lens=30)
    elif i == 23:  # And every night, Max glowed brighter.
        hide_all_but(['max'])
        place(mx, -46.0, -23.0, math.radians(-15)); stand(mx, t, 'squint', head=(0.1, 0.0))
        glow(mx, 0.6 + 0.6 * sm(k))
        aim(push(t, t0, t1, (-42.5, -12.0, 3.6), (-43.5, -14.5, 3.8)), (-46.0, -23.0, 3.8), lens=26, fstop=3.0)
    elif i == 24:  # His roommate had to
        hide_all_but(['max', 'room'])
        place(mx, -47.5, -23.0, math.radians(20)); stand(mx, t, 'flat'); glow(mx, 1.2)
        place(room, -43.0, -22.0, math.radians(-30)); stand(room, t, 'squint', arms=((2.5, 0.2), (0.1, 0.1)), head=(0.1, 0.5))
        aim(push(t, t0, t1, (-43.5, -12.5, 4.0), (-44.0, -14.0, 3.8)), (-45.0, -22.5, 3.8), lens=26, fstop=3.0)
    elif i == 25:  # sleep in sunglasses.
        hide_all_but(['room'])
        place(room, -43.0, -22.0, math.radians(-8)); stand(room, t, 'grin', arms=((0.1, 0.1), (0.1, 0.1)), head=(-0.05, 0))
        shades_on(room)
        close_up(room, t, t0, t1, dist=(6.2, 5.2), lens=32)
    elif i == 26:  # Then I started glowing too.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(6)); u = ramp(t, w(129) - 0.1, 0.35)
        stand(kid, t, 'shock' if u > 0.5 else 'flat', arms=((1.2 * u, 0.1), (1.2 * u, 0.1)), head=(0.45 * u, 0))
        glow(kid, 0.85 * u)
        close_up(kid, t, t0, t1, dist=(6.0, 5.0), up=-0.3, lens=30)
    elif i == 27:  # Every night at nine.
        hide_all_but(['kid'])
        place(kid, 0.0, -22.5, math.radians(-10)); stand(kid, t, 'flat', head=(0.0, 0.0)); glow(kid, 0.9)
        aim(push(t, t0, t1, (3.0, -9.0, 6.0), (2.5, -11.0, 5.2)), (0.0, -24.0, 4.0), lens=24, fstop=3.0)
    elif i == 28:  # Nobody knew who it was.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-10)); stand(kid, t, 'squint', arms=((0.6, 1.0), (0.6, 1.0)), head=(0.0, 0.2)); glow(kid, 0.85)
        close_up(kid, t, t0, t1, side=1.0, dist=(6.6, 5.8), up=-0.4, lens=28)
    elif i == 29:  # On Christmas Eve, Max came home.
        hide_all_but(['max'])
        walk(mx, t, -12.0, 1.0, 1.0, 1.0, t0 - 0.4, t0 + 2.6, 'smile')
        mx.pose(arms=((0.1, 0.1), (0.1, 0.35)), legs=(mx.legs[0].rotation_euler.x, mx.legs[1].rotation_euler.x), head=(0, 0))
        BAG.location = front(mx, 0.0, 2.2, 2.2); BAG.rotation_euler = (0, 0, mx.root.rotation_euler.z); glow(mx, 1.1)
        cx = mx.root.location.x
        aim(push(t, t0, t1, (cx + 8.0, 7.0, 4.0), (cx + 7.0, 6.6, 3.8)), (cx, 1.0, 3.4), lens=26, fstop=3.0)
    elif i == 30:  # He was so bright,
        hide_all_but(['max'])
        place(mx, 0.5, 0.8, math.radians(-6)); stand(mx, t, 'smile', head=(0.05, 0)); glow(mx, 1.5)
        close_up(mx, t, t0, t1, dist=(6.6, 5.6), lens=30)
    elif i == 31:  # the neighbors turned their lights off.
        hide_all_but(['price', 'cop'])
        place(price, -1.4, 0.8, math.radians(-10)); stand(price, t, 'squint', arms=((2.65, 0.15), (2.65, 0.15)), head=(0.0, 0))
        place(cop, 3.2, 1.6, math.radians(10)); stand(cop, t, 'squint', arms=((2.65, 0.15), (0.1, 0.1)), head=(0.0, 0))
        aim(push(t, t0, t1, (1.2, 11.0, 4.0), (1.0, 9.8, 3.8)), (0.8, 1.0, 3.8), lens=24, fstop=3.0)
    elif i == 32:  # He walked right up to me.
        hide_all_but(['max', 'kid'])
        walk(mx, t, -6.0, 1.0, -0.8, 1.0, t0 - 0.3, t1 - 0.1, 'smile'); glow(mx, 1.1)
        place(kid, 2.4, 1.0, yaw_to(-1.0, 0.5)); stand(kid, t, 'flat', head=(-0.1, 0)); glow(kid, 0.8)
        aim(push(t, t0, t1, (0.9, 13.5, 4.2), (0.8, 12.0, 4.0)), (0.6, 1.0, 3.2), lens=24, fstop=3.5)
    elif i == 33:  # "It's you," he said.
        hide_all_but(['max'])
        place(mx, -0.8, 1.0, yaw_to(1.0, 0.9)); stand(mx, t, 'smile', head=(0.25, 0)); glow(mx, 1.0)
        close_up(mx, t, t0, t1, dist=(6.2, 5.2), lens=32)
    elif i == 34:  # I said, "You too."
        hide_all_but(['kid'])
        place(kid, 2.4, 1.0, yaw_to(-1.0, 0.9)); stand(kid, t, 'smile', head=(-0.25, 0)); glow(kid, 0.9)
        close_up(kid, t, t0, t1, dist=(5.8, 4.9), lens=32)
    elif i == 35:  # Every night at nine,
        hide_all_but(['max', 'kid'])
        place(mx, -0.8, 1.0, yaw_to(1.0, 0.9)); stand(mx, t, 'smile', head=(0.25, 0)); glow(mx, 1.0)
        place(kid, 2.4, 1.0, yaw_to(-1.0, 0.9)); stand(kid, t, 'smile', head=(-0.25, 0)); glow(kid, 0.9)
        aim(push(t, t0, t1, (0.8, 15.0, 6.5), (0.8, 12.5, 5.0)), (0.8, 1.0, 3.0), lens=24, fstop=4.0)
    elif i == 36:  # Max looked at my picture.
        hide_all_but(['max'])
        place(mx, -46.0, -23.0, math.radians(-8)); stand(mx, t, 'sad', arms=((1.25, 0.08), (1.25, 0.08)), head=(0.45, 0)); glow(mx, 0.7)
        FRAME.location = front(mx, 1.6, 3.4); FRAME.rotation_euler = (-0.5, 0, mx.root.rotation_euler.z + math.pi)
        close_up(mx, t, t0, t1, side=0.6, dist=(6.0, 5.0), up=-0.5, lens=30)
    elif i == 37:  # He missed his little brother.
        hide_all_but(['max'])
        place(mx, -46.0, -23.0, math.radians(12)); stand(mx, t, 'sad', arms=((1.25, 0.08), (1.25, 0.08)), head=(0.2, 0)); glow(mx, 0.8)
        FRAME.location = front(mx, 1.6, 3.4); FRAME.rotation_euler = (-0.3, 0, mx.root.rotation_euler.z + math.pi)
        aim(push(t, t0, t1, (-44.5, -16.0, 4.6), (-45.0, -17.5, 4.4)), (-46.0, -22.5, 4.0), lens=28, fstop=2.4)
    elif i == 38:  # He just didn't know how to say it.
        hide_all_but(['max', 'kid'])
        touch('max', 'kid')
        place(mx, -0.2, 0.8, math.radians(-15)); stand(mx, t, 'sad', arms=((0.1, 0.1), (0.25, 1.05)), head=(0.15, -0.3)); glow(mx, 0.9)
        place(kid, 2.0, 1.4, math.radians(15)); stand(kid, t, 'flat', head=(-0.1, 0.3)); glow(kid, 0.8)
        aim(push(t, t0, t1, (1.4, 10.5, 4.2), (1.2, 9.2, 4.0)), (0.9, 1.0, 3.4), lens=24, fstop=3.0)
    elif i == 39:  # Neither did I.
        hide_all_but(['kid'])
        place(kid, 2.0, 1.4, math.radians(-15)); stand(kid, t, 'smug', head=(0.15, 0.1)); glow(kid, 0.85)
        close_up(kid, t, t0, t1, side=1.0, dist=(5.6, 4.8), lens=34)
    elif i == 40:  # In this town, you can hide that you miss someone.
        hide_all_but(['max', 'kid', 'mom', 'dad'])
        place(dad, -4.2, -0.6, math.radians(15)); stand(dad, t, 'smile'); glow(dad, 0.4)
        place(mom, 4.8, -0.4, math.radians(-15)); stand(mom, t, 'happy'); glow(mom, 0.4)
        place(mx, -0.6, 0.8, math.radians(-5)); stand(mx, t, 'smile'); glow(mx, 0.9)
        place(kid, 1.8, 1.4, math.radians(5)); stand(kid, t, 'smile'); glow(kid, 0.8)
        aim(push(t, t0, t1, (0.4, 21.0, 5.6), (0.4, 18.5, 5.0)), (0.4, 0.4, 3.4), lens=24, fstop=4.0)
    else:         # You can't hide the glow.
        hide_all_but(['max', 'kid'])
        touch('max', 'kid')
        place(mx, -0.1, 0.8, yaw_to(1.0, 1.4)); stand(mx, t, 'happy', arms=((1.25, -0.15), (1.25, -0.15)), head=(0.3, 0)); glow(mx, 1.0 + 0.5 * ramp(t, w(209), 0.4))
        place(kid, 1.6, 1.7, yaw_to(-1.0, 1.2)); stand(kid, t, 'happy', arms=((1.25, -0.15), (1.25, -0.15)), head=(-0.2, 0)); glow(kid, 0.9 + 0.5 * ramp(t, w(209), 0.4))
        aim(push(t, t0, t1, (0.9, 8.0, 3.4), (0.9, 9.5, 6.0)), (0.75, 1.2, 3.4), lens=28, fstop=2.4)
