# "In this town, when you get angry, you grow."
CAST = {
    'kid': dict(top='tee', top_fab=fab_flat((0.98, 0.78, 0.1), 0.015, 51), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                shoes='white', hair='messy', hair_rgb=(0.06, 0.045, 0.035), face='flat', seed=51, wrinkle_k=6, skin='light'),
    'leo': dict(top='tee', top_fab=fab_flat((0.85, 0.12, 0.1), 0.015, 52), sleeve='short', pants='track', stripe=(0.95, 0.95, 0.95),
                pants_fab=fab_flat((0.1, 0.2, 0.45), 0.03, 53), shoes='white', hair='curly', hair_rgb=(0.3, 0.14, 0.05), face='smile', seed=52, skin='light'),
    'price': dict(top='suit', top_fab=fab_flat((0.04, 0.04, 0.05), 0.06, 14), sleeve='long', tie=(0.85, 0.65, 0.1), pants='slacks',
                  pants_fab=fab_flat((0.04, 0.04, 0.05), 0.06, 15), shoes='black', face='flat', seed=14, skin='tan'),
    'cop': dict(top='police', top_fab=fab_flat((0.55, 0.72, 0.92), 0.04, 16), sleeve='short', pants='slacks', pants_fab=fab_flat((0.06, 0.08, 0.16), 0.05, 17),
                shoes='black', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), hat='police', face='flat', seed=16, skin='light'),
}
SCALE = {'kid': 0.78, 'leo': 0.58}
MUSIC = 'playful'
IDX = [0, 9, 15, 19, 26, 34, 38, 43, 49, 53, 57, 61, 67, 72, 77, 81, 86, 90, 94, 97, 103, 107, 112, 117, 123, 128, 133, 138,
       146, 151, 154, 159, 167, 176, 179, 183, 191, 196, 201, 205, 210]
SHOTS = [0.0] + [w(i) for i in IDX[1:]]
SOUNDS = [
    (w(8), 'boing', -6),            # you grow
    (w(13), 'thud', -8),            # eleven feet
    (w(21), 'boing', -8),           # Dan grew
    (w(29), 'thud', -6),            # can't fit through his door
    (w(50), 'whoosh', -8),          # takes my stuff
    (w(54) + 0.25, 'thud', -4),     # breaks my stuff
    (w(68), 'whoosh', -6),          # roll into the street
    (w(74), 'thud', 0),             # crushed
    (w(76), 'record_scratch', -8),  # Flat.
    (w(78), 'boing', -4),           # I grew three feet
    (w(92), 'gasp', -6),            # the whole street looked
    (w(105), 'sting', -10),         # so small
    (w(119), 'thud', -6),           # our door
    (w(151) - 1.3, 'riser', -10),   # build-up to the turn
    (w(151), 'ding', -6),           # glued back together
    (w(178), 'pop', -6), (w(180), 'pop', -6), (w(182), 'pop', -6),   # shrank, one foot, another
    (w(193) + 0.2, 'thud', -6),     # still breaks my stuff
    (w(213), 'ding', -6),           # small
]

# ---------- props: the skateboard (two halves, so it can break and be glued), a game console, a newspaper ----------
_wood = flat('deck', (0.55, 0.3, 0.12), 0.6); _grip = flat('grip', (0.07, 0.07, 0.08), 0.9)
_wheel = flat('wheel', (0.95, 0.82, 0.15), 0.4); _tape = flat('tape', (0.95, 0.95, 0.92), 0.5)
BOARD = empty('board', (0, -400, 0)); HALF = []
for _sx in (-1, 1):
    _h = empty(f'half{_sx}', (_sx * 0.65, 0, 0), BOARD)
    box(f'deck{_sx}', (1.3, 0.8, 0.1), (0, 0, 0), _wood, 0.03, _h)
    box(f'gripT{_sx}', (1.22, 0.72, 0.03), (0, 0, 0.065), _grip, 0.01, _h)
    for _sy in (-1, 1): ellipsoid(f'wh{_sx}{_sy}', (0.17, 0.11, 0.17), (_sx * 0.32, _sy * 0.3, -0.2), _wheel, _h)
    HALF.append(_h)
TAPE = box('tapeS', (0.3, 0.84, 0.15), (0, 0, 0.02), _tape, 0.01, BOARD)
STUFF = box('stuff', (1.1, 0.7, 0.35), (0, -400, 0), flat('cons', (0.1, 0.1, 0.12), 0.35), 0.08)
PAPER = box('paper', (2.0, 0.05, 1.5), (0, -400, 0), flat('paperm', (0.9, 0.88, 0.8), 0.85), 0.01)


def span(t, t0, t1): return min(1.0, max(0.0, (t - t0) / max(1e-3, t1 - t0)))


def front(c, fwd, up, side=0.0):
    """A point in front of someone (their own units: up 3 = chest), for things they hold."""
    M = Matrix.LocRotScale(c.root.location, c.root.rotation_euler, c.root.scale)
    return M @ Vector((side, fwd, up))


def board_at(pos, yaw=0.0, roll=0.0, pitch=0.0, broken=0.0, taped=False, s=1.0):
    BOARD.location = pos; BOARD.rotation_euler = (pitch, roll, yaw); BOARD.scale = (s, s, s * (1 - 0.65 * broken))
    HALF[0].rotation_euler = (0, -0.45 * broken, 0.25 * broken); HALF[1].rotation_euler = (0, 0.45 * broken, -0.2 * broken)
    TAPE.hide_render = not taped


def hold_board(c, flip=False, taped=True):
    board_at(front(c, 1.7, 3.0), yaw=c.root.rotation_euler.z, roll=math.pi if flip else 0.0, taped=taped, s=c.root.scale.x / 0.6)


def grow_cam(c, t, t0, t1, g, side=0.8, dist=5.8, lens=30, rise=0.85):
    """Close-up whose camera stays where it was before the growing, so the head rises in frame."""
    yaw = c.root.rotation_euler.z; s = c.base
    fwd = Vector((-math.sin(yaw), math.cos(yaw), 0)); right = Vector((math.cos(yaw), math.sin(yaw), 0))
    base = c.root.location.copy(); hz = 0.3 + 4.75 * s
    tgt = Vector((base.x, base.y, hz + (g - 1) * 4.75 * s * rise))
    pos = Vector((base.x, base.y, hz)) + fwd * (lerp(dist, dist - 0.8, sm(span(t, t0, t1)))) * s + right * side * s
    pos.z += (g - 1) * 2.0 * s
    aim(pos, tgt, lens=lens, fstop=1.6)


def shake(t, t0, amp=0.12, dur=0.5):
    k = max(0.0, 1 - (t - t0) / dur) if t >= t0 else 0.0
    return Vector((math.sin(t * 61) * amp * k, 0, math.cos(t * 53) * amp * k))


def shot(t):
    import bisect
    kid, leo, price, cop = (C[k] for k in ('kid', 'leo', 'price', 'cop'))
    i = max(0, bisect.bisect_right(SHOTS, t) - 1); t0 = SHOTS[i]; t1 = SHOTS[i + 1] if i + 1 < len(SHOTS) else END_T
    k = span(t, t0, t1)
    board_at((0, -400, 0)); STUFF.location = (0, -400, 0); PAPER.location = (0, -400, 0)
    if i == 0:    # In this town, when you get angry, you grow.
        hide_all_but(['kid'])
        g = 1 + 0.35 * ramp(t, w(8), 0.35)
        place(kid, 0.5, 0.8, math.radians(-6)); size(kid, g)
        stand(kid, t, 'angry' if t > w(6) else 'flat', arms=((0.1, 0.15 + 0.5 * ramp(t, w(8), 0.3)),) * 2, head=(0.05, 0.05 * math.sin(t * 2)))
        grow_cam(kid, t, t0, t1, g, dist=5.8)
    elif i == 1:  # Mr. Price is eleven feet tall.
        hide_all_but(['price'])
        place(price, 0.5, 0.8, math.radians(-8)); size(price, 1.75)
        stand(price, t, 'angry', arms=((0.15, 0.2), (0.15, 0.2)), head=(0.2, 0))
        hp = head_pos(price)
        aim(push(t, t0, t1, (3.2, 9.0, 1.3), (2.4, 7.6, 1.6)), hp + Vector((0, 0, -1.4)), lens=22, fstop=2.8)
    elif i == 2:  # He reads the news.
        hide_all_but(['price'])
        place(price, 0.5, 0.8, math.radians(10)); size(price, 1.75)
        stand(price, t, 'angry', arms=((1.25, 0.12), (1.25, 0.12)), head=(0.35, 0))
        p = front(price, 1.6, 3.1); PAPER.location = p; PAPER.rotation_euler = (-0.25, 0, price.root.rotation_euler.z)
        close_up(price, t, t0, t1, side=-0.8, dist=(6.2, 5.2), up=-0.5, lens=30)
    elif i == 3:  # Officer Dan grew two feet in traffic.
        hide_all_but(['cop'])
        g = 1 + 0.35 * sm((t - w(21)) / 0.6)
        place(cop, 0.5, 3.2, math.radians(-5)); size(cop, g)
        stand(cop, t, 'angry', arms=((0.2, 0.9), (0.2, 0.9)), head=(0.1, 0.25 * math.sin(t * 5)))
        grow_cam(cop, t, t0, t1, g, side=1.0, dist=6.4, lens=28)
    elif i == 4:  # He still can't fit through his own door.
        hide_all_but(['cop'])
        place(cop, 0.0, -26.3, 0.0); size(cop, 1.65)
        stand(cop, t, 'squint', arms=((2.7, 0.3), (0.1, 0.1)), head=(0.25, 0.1))
        aim(push(t, t0, t1, (5.0, -13.5, 4.8), (4.0, -15.0, 5.6)) + shake(t, w(29), 0.15), (0.0, -27.5, 7.2), lens=24, fstop=4.0)
    elif i == 5:  # Me? I was the
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(8)); size(kid, 1.25)
        stand(kid, t, 'smug', head=(-0.05, 0.04 * math.sin(t * 2)))
        close_up(kid, t, t0, t1, side=-0.9, dist=(5.8, 4.9), lens=32)
    elif i == 6:  # tallest kid in fifth grade.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-10)); size(kid, 1.25)
        stand(kid, t, 'smug', arms=((0.1, 0.35), (0.1, 0.35)), head=(-0.15, 0))
        aim(push(t, t0, t1, (2.6, 8.8, 1.1), (2.0, 7.6, 1.3)), (0.5, 0.8, 4.8), lens=22, fstop=2.8)
    elif i == 7:  # Because of my little brother, Leo.
        hide_all_but(['leo'])
        place(leo, 0.5, 0.8, math.radians(-8)); wv = math.sin((t - t0) * 12) * 0.35
        stand(leo, t, 'grin', arms=((0.1, 0.1), (2.6, 0.5 + wv)), head=(-0.1, 0.06 * math.sin(t * 3)))
        close_up(leo, t, t0, t1, dist=(6.2, 5.0), lens=32)
    elif i == 8:  # Leo takes my stuff.
        hide_all_but(['leo', 'kid'])
        walk(leo, t, 3.0, 1.4, -2.0, 1.4, t0 - 0.2, t0 + 1.6, 'grin')
        leo.pose(arms=((1.1, 0.1), (1.1, 0.1)), legs=leo.legs[0].rotation_euler.x and (leo.legs[0].rotation_euler.x, -leo.legs[0].rotation_euler.x) or (0, 0), head=(0, 0))
        STUFF.location = front(leo, 1.5, 2.9); STUFF.rotation_euler = (0, 0, leo.root.rotation_euler.z)
        place(kid, 7.0, 0.2, math.radians(70)); stand(kid, t, 'angry', arms=((0.4, 0.9), (0.4, 0.9)))
        cx = leo.root.location.x
        aim(push(t, t0, t1, (cx - 6.0, 4.6, 3.0), (cx - 5.2, 4.2, 3.0)), (cx + 2.0, 1.0, 2.4), lens=24, fstop=2.8)
    elif i == 9:  # Leo breaks my stuff.
        hide_all_but(['leo'])
        place(leo, 0.5, 0.8, math.radians(-12)); td = w(54) + 0.05
        stand(leo, t, 'shock' if t > td else 'grin', arms=((1.1, 0.1), (1.1, 0.1)) if t < td else ((0.5, 0.5), (0.5, 0.5)), head=(0.3 if t > td else 0, 0))
        if t < td: STUFF.location = front(leo, 1.5, 2.9); STUFF.rotation_euler = (0, 0, leo.root.rotation_euler.z)
        else: toss(STUFF, t, td, front(leo, 1.5, 2.9), (0.2, 0.6, 1.5), floor=0.48, spin=(2.5, 0.8, 0.4))
        close_up(leo, t, t0, t1, side=0.9, dist=(6.6, 5.8), up=-0.6, lens=28)
    elif i == 10:  # Leo follows me everywhere.
        hide_all_but(['leo', 'kid'])
        walk(kid, t, 5.0, 1.0, -5.0, 1.0, t0 - 0.4, t0 + 2.6, 'flat')
        walk(leo, t, 8.6, 1.4, -1.4, 1.4, t0 - 0.4, t0 + 2.6, 'grin', speed_phase=1.4)
        cx = kid.root.location.x
        aim(push(t, t0, t1, (cx - 5.5, 7.5, 3.4), (cx - 5.0, 7.0, 3.3)), (cx + 1.8, 1.2, 2.8), lens=24, fstop=2.8)
    elif i == 11:  # On Saturday, he let my new skateboard
        hide_all_but(['leo'])
        place(leo, 0.4, 1.4, math.radians(25)); stand(leo, t, 'smile', arms=((0.3, 0.1), (0.3, 0.1)), head=(0.45, 0))
        bx = 0.8 + 0.6 * sm(span(t, t1 - 0.4, t1)); board_at((bx, 3.0 + 0.8 * sm(span(t, t1 - 0.5, t1)), 0.66), yaw=math.radians(90))
        aim(push(t, t0, t1, (5.4, 7.2, 2.4), (4.6, 6.4, 2.2)), (0.6, 2.2, 1.8), lens=26, fstop=2.2)
    elif i == 12:  # roll into the street.
        hide_all_but(['leo'])
        place(leo, 0.4, 1.4, math.radians(10)); u = ramp(t, t0 + 0.3, 0.25)
        stand(leo, t, 'shock' if u > 0.5 else 'smile', arms=((1.4 * u, 0.4 * u), (1.4 * u, 0.4 * u)), head=(0.2, 0))
        by = 3.8 + 9.5 * sm(span(t, t0, t1 + 0.3)); bz = 0.66 if by < 4.9 else 0.36 + abs(math.sin(by * 2.2)) * 0.12 * max(0, 1 - (by - 4.9) / 3)
        board_at((1.2, by, bz), yaw=math.radians(90))
        aim(push(t, t0, t1, (2.6, 17.5, 1.1), (2.4, 16.8, 1.0)), (1.2, 6.0, 1.2), lens=26, fstop=2.0)
    elif i == 13:  # A truck crushed it. Flat.
        hide_all_but([])
        br = ramp(t, w(74), 0.08)
        board_at((1.2, 13.5, 0.36 - 0.12 * br), yaw=math.radians(90 + 25 * br), broken=br)
        aim(push(t, t0, t1, (2.4, 17.2, 3.6), (1.9, 16.4, 3.0)) + shake(t, w(74), 0.25, 0.6), (1.2, 13.5, 0.2), lens=30, fstop=2.0)
    elif i == 14:  # I grew three feet.
        hide_all_but(['kid'])
        g = 1 + 0.6 * sm((t - w(78)) / 0.55)
        place(kid, 0.5, 0.8, math.radians(-4)); size(kid, g)
        stand(kid, t, 'angry', arms=((0.15, 0.3 + 0.4 * (g - 1)), (0.15, 0.3 + 0.4 * (g - 1))), head=(0.05, 0))
        grow_cam(kid, t, t0, t1, g, dist=5.6, rise=1.0)
    elif i == 15:  # Right there on the sidewalk.
        hide_all_but(['kid', 'leo'])
        place(kid, -0.5, 0.6, math.radians(-15)); size(kid, 1.6); stand(kid, t, 'angry', arms=((0.2, 0.7), (0.2, 0.7)), head=(0.15, -0.2))
        place(leo, 3.4, 1.6, math.radians(-30)); stand(leo, t, 'shock', head=(-0.3, 0.3))
        aim(push(t, t0, t1, (2.6, 16.5, 5.0), (2.2, 14.5, 4.6)), (1.2, 0.8, 4.2), lens=24, fstop=4.0)
    elif i == 16:  # I yelled so loud
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-8)); size(kid, 1.6)
        stand(kid, t, 'angry', arms=((0.4, 1.2), (0.4, 1.2)), head=(-0.2, 0.1 * math.sin(t * 9)), lean=0.18)
        hp = head_pos(kid)
        aim(push(t, t0, t1, (2.0, 7.2, 1.6), (1.6, 6.4, 1.8)) + shake(t, t0 + 0.1, 0.12, 1.0), hp + Vector((0, 0, -0.8)), lens=24, fstop=2.4)
    elif i == 17:  # the whole street looked.
        hide_all_but(['price', 'cop'])
        u = ramp(t, w(92) - 0.15, 0.25)
        place(price, -5.0, 0.6, math.radians(-10)); size(price, 1.15); stand(price, t, 'shock' if u > 0.5 else 'flat', head=(0, -0.9 * u))
        place(cop, -9.0, 1.6, math.radians(-10)); stand(cop, t, 'shock' if u > 0.5 else 'flat', head=(0, -0.9 * u), arms=((0.1, 0.1), (0.1, 0.1)))
        aim(push(t, t0, t1, (-1.5, 11.5, 4.2), (-2.2, 10.0, 4.2)), (-7.0, 1.0, 4.0), lens=24, fstop=3.2)
    elif i == 18:  # Leo didn't run.
        hide_all_but(['leo'])
        place(leo, 4.0, 1.6, math.radians(20)); stand(leo, t, 'sad', head=(-0.4, 0.05), breath=True)
        close_up(leo, t, t0, t1, side=-0.6, dist=(5.8, 4.9), up=0.4, lens=32)
    elif i == 19:  # He just looked up at me.
        hide_all_but(['leo', 'kid'])
        place(kid, 0.2, 0.6, yaw_to(1, 0.3)); size(kid, 1.6); stand(kid, t, 'angry', head=(0.35, 0))
        place(leo, 4.9, 1.9, yaw_to(-0.7, 1.0)); stand(leo, t, 'sad', head=(-0.45, 0.25))
        aim(push(t, t0, t1, (0.6, 7.6, 6.6), (1.0, 7.0, 6.2)), (4.4, 1.9, 2.6), lens=28, fstop=2.2)
    elif i == 20:  # He looked so small.
        hide_all_but(['leo'])
        place(leo, 4.6, 1.8, yaw_to(0.6, 5.2)); stand(leo, t, 'sad', head=(-0.45, 0))
        aim(push(t, t0, t1, (5.0, 6.6, 4.4), (5.1, 7.6, 5.2)), (4.6, 1.8, 2.8), lens=30, fstop=2.0)
    elif i == 21:  # Every day I got angrier.
        hide_all_but(['kid'])
        g = 1.6 + 0.3 * sm(span(t, t0, t1))
        place(kid, 0.5, 0.8, math.radians(6)); size(kid, g)
        stand(kid, t, 'angry', arms=((0.2, 0.6), (0.2, 0.6)), head=(0.1, 0))
        kid.base_cam = True
        hp = head_pos(kid)
        aim(push(t, t0, t1, (-2.0, 9.0, hp.z - 0.6), (-1.7, 8.0, hp.z - 0.4)) + shake(t, t0, 0.06, 1.4), hp + Vector((0, 0, -0.4)), lens=30, fstop=2.0)
    elif i == 22:  # Every day I got bigger.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-12)); size(kid, 2.2 + 0.15 * sm(k))
        stand(kid, t, 'angry', arms=((0.15, 0.5), (0.15, 0.5)), head=(0.15, 0))
        aim(push(t, t0, t1, (3.4, 13.5, 1.4), (2.8, 12.0, 1.6)), (0.5, 0.8, 6.8), lens=22, fstop=4.0)
    elif i == 23:  # I couldn't fit through our door.
        hide_all_but(['kid'])
        place(kid, 0.0, -26.3, math.radians(5)); size(kid, 2.4)
        stand(kid, t, 'squint', arms=((2.8, 0.25), (0.2, 0.15)), head=(0.35, 0.1), lean=0.12)
        aim(push(t, t0, t1, (5.5, -12.5, 5.0) , (4.6, -14.0, 5.6)) + shake(t, w(119), 0.15), (0.0, -27.0, 7.6), lens=22, fstop=4.0)
    elif i == 24:  # I slept in the yard.
        hide_all_but(['kid'])
        place(kid, -14.0, -11.5, 0.0); size(kid, 2.2)
        kid.root.rotation_euler = (math.pi / 2, 0, 0); kid.root.location.z = 0.55 * kid.root.scale.x
        stand(kid, t, 'squint', arms=((0.0, 0.25), (0.0, 0.25)), head=(0.0, 0.08 * math.sin(t * 1.5)), breath=True)
        aim(push(t, t0, t1, (-6.5, -9.0, 11.0), (-8.0, -10.0, 9.5)), (-14.0, -17.0, 0.5), lens=24, fstop=4.0)
    elif i == 25:  # Then Leo stopped following me.
        hide_all_but(['kid'])
        walk(kid, t, 6.0, 1.0, -4.0, 1.0, t0 - 0.3, t1 + 1.6, 'flat'); size(kid, 1.8)
        kid.neck.rotation_euler = (0, 0, -1.1 * pulse(t, t0 + 0.35, t1, 0.25))
        cx = kid.root.location.x
        aim(push(t, t0, t1, (cx - 10.0, 6.0, 5.4), (cx - 9.0, 5.6, 5.4)), (cx + 2.5, 1.0, 5.0), lens=24, fstop=3.2)
    elif i == 26:  # No knocking. No questions. Nothing.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-5)); size(kid, 1.8)
        look = 0.55 * math.sin((t - t0) * 3.0)
        stand(kid, t, 'sad' if t > w(137) else 'flat', head=(0.05, look))
        close_up(kid, t, t0, t1, dist=(6.0, 5.2), lens=32)
    elif i == 27:  # On Friday, I found him on the porch.
        hide_all_but(['leo'])
        place(leo, 0.0, -29.0, math.radians(8), z=0.7); stand(leo, t, 'flat', arms=((-0.35, 0.1), (-0.35, 0.1)), head=(0.2, 0))
        aim(push(t, t0, t1, (3.2, -16.5, 4.2), (2.4, -19.5, 3.6)), (0.0, -29.0, 2.4), lens=28, fstop=2.8)
    elif i == 28:  # He was holding my skateboard.
        hide_all_but(['leo'])
        place(leo, 0.0, -29.0, math.radians(-6), z=0.7); stand(leo, t, 'smile', arms=((1.15, 0.12), (1.15, 0.12)), head=(-0.15, 0))
        hold_board(leo)
        close_up(leo, t, t0, t1, side=0.7, dist=(6.4, 5.4), up=-0.6, lens=30)
    elif i == 29:  # Glued back together.
        hide_all_but(['leo'])
        place(leo, 0.0, -29.0, math.radians(-6), z=0.7); stand(leo, t, 'smile', arms=((1.15, 0.12), (1.15, 0.12)), head=(0.3, 0))
        hold_board(leo); bp = BOARD.location.copy()
        aim(push(t, t0, t1, bp + Vector((0.9, 2.6, 0.9)), bp + Vector((0.6, 2.1, 0.7))), bp, lens=34, fstop=1.6)
    elif i == 30:  # He fixed it all week.
        hide_all_but(['leo'])
        place(leo, 0.0, -29.0, math.radians(10), z=0.7); stand(leo, t, 'happy', arms=((1.15, 0.12), (1.15, 0.12)), head=(-0.1, 0))
        bounce(leo, t, 0.12, 7.0); leo.root.location.z += 0.4; hold_board(leo)
        close_up(leo, t, t0, t1, side=-0.9, dist=(6.2, 5.3), up=-0.4, lens=30)
    elif i == 31:  # He spent his birthday money on new wheels.
        hide_all_but(['leo'])
        place(leo, 0.0, -29.0, math.radians(-14), z=0.7); stand(leo, t, 'grin', arms=((1.3, 0.12), (1.3, 0.12)), head=(0.1, 0))
        hold_board(leo, flip=True); BOARD.location.z += 0.4
        aim(push(t, t0, t1, (2.8, -22.5, 2.6), (2.2, -23.4, 2.8)), (0.0, -28.6, 2.8), lens=30, fstop=2.0)
    elif i == 32:  # He said, "I just wanted to skate with you."
        hide_all_but(['leo'])
        place(leo, 0.0, -29.0, 0.0, z=0.7); u = ramp(t, w(173), 0.3)
        stand(leo, t, 'smile' if u > 0.5 else 'sad', arms=((1.15, 0.12), (1.15, 0.12)), head=(-0.45, 0))
        hold_board(leo)
        aim(push(t, t0, t1, (0.5, -23.4, 4.4), (0.4, -24.2, 4.3)), (0.0, -29.0, 3.4), lens=32, fstop=1.8)
    elif i == 33:  # And I shrank.
        hide_all_but(['kid'])
        g = 1.8 - 0.4 * sm((t - w(178)) / 0.45)
        place(kid, 0.0, -22.5, math.pi); size(kid, g)
        stand(kid, t, 'sad', head=(0.25, 0))
        hp = head_pos(kid)
        aim(push(t, t0, t1, (0.8, -28.0, 5.2), (0.7, -27.3, 5.0)), Vector((0.0, -22.5, hp.z - 0.3)), lens=30, fstop=1.8)
    elif i == 34:  # One foot. Then another.
        hide_all_but(['kid', 'leo'])
        g = 1.4 - 0.2 * sm((t - w(180)) / 0.2) - 0.2 * sm((t - w(182)) / 0.2)
        place(kid, -1.4, -25.0, yaw_to(1.0, -1.0) + math.radians(20)); size(kid, g); stand(kid, t, 'sad', head=(0.2, 0))
        place(leo, 1.4, -29.0, yaw_to(-1.0, 1.0) - math.radians(20), z=0.7); stand(leo, t, 'smile', arms=((1.15, 0.12), (1.15, 0.12)), head=(-0.2, 0))
        hold_board(leo)
        aim(push(t, t0, t1, (6.5, -12.5, 5.2), (5.8, -13.8, 4.8)), (0.0, -27.0, 3.6), lens=24, fstop=3.2)
    elif i == 35:  # Until I was just his big brother again.
        hide_all_but(['kid', 'leo'])
        touch('kid', 'leo')
        place(kid, -0.9, -27.0, math.radians(-15)); stand(kid, t, 'happy', arms=((0.1, 0.1), (0.25, 1.05)), head=(-0.05, -0.2))
        place(leo, 1.1, -28.6, math.radians(15), z=0.7); stand(leo, t, 'happy', arms=((0.15, 0.1), (0.15, 0.1)), head=(-0.1, 0.25))
        aim(push(t, t0, t1, (1.4, -17.5, 3.6), (1.0, -19.4, 3.4)), (0.1, -27.8, 3.2), lens=28, fstop=2.4)
    elif i == 36:  # Leo still breaks my stuff.
        hide_all_but(['kid', 'leo'])
        td = w(193) + 0.15
        place(leo, 2.0, 1.4, math.radians(-25)); stand(leo, t, 'grin' if t > td + 0.3 else 'smile', arms=((1.1, 0.1), (1.1, 0.1)) if t < td else ((0.3, 0.4), (0.3, 0.4)))
        if t < td: STUFF.location = front(leo, 1.5, 2.9); STUFF.rotation_euler = (0, 0, leo.root.rotation_euler.z)
        else: toss(STUFF, t, td, front(leo, 1.5, 2.9), (0.3, 0.5, 1.2), floor=0.48, spin=(2.0, 0.6, 0.3))
        place(kid, -1.8, 0.6, math.radians(20)); stand(kid, t, 'squint' if t > td else 'smile', arms=((2.75, 0.3), (0.1, 0.1)) if t > td else ((0.1, 0.1), (0.1, 0.1)), head=(0.2, -0.2))
        aim(push(t, t0, t1, (1.0, 10.0, 3.4), (0.6, 8.8, 3.2)), (0.2, 1.0, 2.8), lens=26, fstop=3.0)
    elif i == 37:  # Now we fix it together.
        hide_all_but(['kid', 'leo'])
        place(kid, -1.0, 0.8, math.radians(-25)); stand(kid, t, 'smile', arms=((0.9, 0.1), (0.9, 0.1)), head=(0.55, 0))
        place(leo, 2.2, 1.0, math.radians(25)); stand(leo, t, 'happy', arms=((0.9, 0.1), (0.9, 0.1)), head=(0.6, 0))
        board_at((0.6, 2.6, 0.66), yaw=math.radians(10), roll=math.pi * sm(span(t, t0, t0 + 0.4)), taped=True)
        aim(push(t, t0, t1, (0.8, 8.4, 1.4), (0.7, 7.6, 1.3)), (0.6, 1.0, 2.9), lens=24, fstop=2.4)
    elif i == 38:  # In this town, the
        hide_all_but(['price'])
        walk(price, t, 6.0, 0.8, -6.0, 0.8, t0 - 0.6, t0 + 3.2, 'angry'); size(price, 1.75)
        cx = price.root.location.x
        aim(push(t, t0, t1, (cx - 7.0, 6.5, 1.4), (cx - 6.4, 6.0, 1.6)), (cx, 0.8, 7.0), lens=22, fstop=3.2)
    elif i == 39:  # angriest people are the biggest.
        hide_all_but(['price', 'cop'])
        place(price, -3.2, 0.6, math.radians(-12)); size(price, 1.75); stand(price, t, 'angry', arms=((-0.25, 0.55), (-0.25, 0.55)), head=(0.15, 0))
        place(cop, 4.4, 1.4, math.radians(12)); size(cop, 1.5); stand(cop, t, 'angry', arms=((-0.25, 0.55), (-0.25, 0.55)), head=(0.15, 0))
        aim(push(t, t0, t1, (0.8, 12.5, 1.6), (0.7, 11.2, 1.8)), (0.6, 0.8, 6.6), lens=20, fstop=4.0)
    else:         # I'd rather be small.
        hide_all_but(['kid', 'leo'])
        place(kid, 0.5, 0.8, math.radians(-8)); stand(kid, t, 'smug' if t > w(213) else 'happy', head=(-0.05, 0.05 * math.sin(t * 2)))
        pu = ramp(t, w(211), 0.25)
        place(leo, 3.1, 1.6 - 2.0 * (1 - pu), math.radians(-25)); stand(leo, t, 'grin', arms=((0.1, 0.1), (2.6, 0.6)))
        leo.root.location.z = 0.3 + 0.5 * pulse(t, w(211), w(211) + 0.35, 0.15)
        close_up(kid, t, t0, t1, side=1.5, dist=(6.8, 5.6), lens=30)
