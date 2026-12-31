# "In this town, when you get scared, you freeze. Like a statue."  Hits' numbers: 260 wpm, 1-1.6 s cuts.
CAST = {
    'kid': dict(top='tee', top_fab=fab_flat((0.12, 0.55, 0.22), 0.015, 41), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                shoes='white', hair='messy', hair_rgb=(0.06, 0.045, 0.035), face='smile', seed=41, wrinkle_k=6, skin='brown'),
    'ivy': dict(top='tee', top_fab=fab_flat((0.95, 0.42, 0.62), 0.015, 42), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', (0.85, 0.9, 1.0), 2.6),
                shoes='white', hair='long', hair_rgb=(0.95, 0.28, 0.03), face='smile', seed=42, skin='brown'),
    'ron': dict(top='tank', top_fab=fab_flat((0.13, 0.13, 0.15), 0.05, 43), trim=(0.95, 0.45, 0.05), logo=True, under=(0.93, 0.93, 0.9), pants='track',
                stripe=(0.95, 0.45, 0.05), pants_fab=fab_flat((0.2, 0.2, 0.22), 0.04, 44), shoes='white', hair='swoop', hair_rgb=(0.75, 0.6, 0.35), face='angry', seed=43, skin='light'),
    'dad': dict(top='shirt', top_fab=fab_tile('check_red', None, 2.2), sleeve='long', pants='jeans', pants_fab=fab_tile('denim', (0.8, 0.8, 0.85), 2.6),
                shoes='brown', hair='curly', hair_rgb=(0.06, 0.045, 0.035), face='smile', seed=45, skin='brown'),
    'price': dict(top='suit', top_fab=fab_flat((0.04, 0.04, 0.05), 0.06, 14), sleeve='long', tie=(0.85, 0.65, 0.1), pants='slacks',
                  pants_fab=fab_flat((0.04, 0.04, 0.05), 0.06, 15), shoes='black', face='flat', seed=14, skin='tan'),
    'cop': dict(top='police', top_fab=fab_flat((0.55, 0.72, 0.92), 0.04, 16), sleeve='short', pants='slacks', pants_fab=fab_flat((0.06, 0.08, 0.16), 0.05, 17),
                shoes='black', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), hat='police', face='flat', seed=16, skin='light'),
}
SCALE = {'kid': 0.78, 'ivy': 0.62, 'ron': 1.06}
MUSIC = 'playful'
IDX = [0, 7, 9, 12, 17, 19, 22, 28, 30, 35, 38, 40, 44, 50, 57, 59, 65, 69, 71, 79, 86, 88, 90, 94, 100, 102, 109, 114, 121, 125,
       129, 137, 141, 147, 155, 159, 166, 171, 174, 182, 190, 194, 197, 200, 207, 212]
SHOTS = [0.0] + [w(i) for i in IDX[1:]]
SOUNDS = [
    (w(8), 'record_scratch', -8),   # you freeze
    (w(16), 'sting', -8),           # a spider
    (w(28), 'gasp', -6),            # frozen mid-scream
    (w(38), 'pop', -6), (w(39), 'pop', -6),   # dogs, bees
    (w(42), 'boing', -8),           # loud sneezes
    (w(64), 'ding', -8),            # if there's a bee
    (w(89), 'thud', -6),            # he's huge
    (w(101), 'record_scratch', -8), # she froze
    (w(111), 'whistle', -10),       # raised his hand
    (w(116), 'whoosh', -4),         # I jumped in front of her
    (w(144) - 1.2, 'riser', -10),   # build-up to the rule flip
    (w(146), 'ding', -4),           # that's when I got it
    (w(173), 'record_scratch', -6), # then he froze
    (w(213), 'cheer', -10),         # for someone they love
]


def span(t, t0, t1): return min(1.0, max(0.0, (t - t0) / max(1e-3, t1 - t0)))


def statue(c, x, y, yaw, face, arms, head=(0, 0), lean=0.0):
    """Frozen: no breathing, no blinking idle, a held pose."""
    place(c, x, y, yaw); stand(c, 0.0, face, arms=arms, head=head, breath=False, lean=lean)


def fwalk(c, t, x0, y0, x1, y1, t0, t1, tf, face, frozen_face='shock'):
    """walk() that freezes solid at tf, mid-step."""
    walk(c, min(t, tf), x0, y0, x1, y1, t0, t1, face if t < tf else frozen_face)


def hold_walk(c, t, x0, y0, x1, y1, t0, t1, face, arm, out=0.32, fwd=0.1):
    walk(c, t, x0, y0, x1, y1, t0, t1, face)
    moving = 0 < t - t0 < t1 - t0; ph = (t - t0) * 2 * math.pi / 0.72; a = math.sin(ph) * 0.6 if moving else 0.0
    arms = [(-a * 0.9, 0.06), (a * 0.9, 0.06)]; arms[arm] = (fwd, out)
    c.pose(arms=tuple(arms), legs=(a, -a), head=(0, 0), lean=0.03 if moving else 0)


SCARED = ((2.0, 1.0), (2.0, 1.0))   # hands up, frozen


def shot(t):
    import bisect
    kid, ivy, ron, dad, price, cop = (C[k] for k in ('kid', 'ivy', 'ron', 'dad', 'price', 'cop'))
    i = max(0, bisect.bisect_right(SHOTS, t) - 1); t0 = SHOTS[i]; t1 = SHOTS[i + 1] if i + 1 < len(SHOTS) else END_T
    k = span(t, t0, t1)
    if i == 0:    # In this town, when you get scared,
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-6)); stand(kid, t, 'smile', head=(0.05, 0.06 * math.sin(t * 2)))
        close_up(kid, t, t0, t1, dist=(6.0, 4.9))
    elif i == 1:  # you freeze.
        hide_all_but(['price'])
        fwalk(price, t, 5.0, 0.8, -3.0, 0.8, t0 - 0.6, t0 + 3.4, w(8), 'flat')
        if t > w(8): price.arms[0].rotation_euler.x += 0.0
        cx = price.root.location.x
        aim(push(t, t0, t1, (cx - 6.0, 3.0, 3.8), (cx - 5.2, 2.8, 3.9)), (cx, 0.8, 3.8), lens=26, fstop=2.8)
    elif i == 2:  # Like a statue.
        hide_all_but(['price'])
        fwalk(price, w(8) + 0.0, 5.0, 0.8, -3.0, 0.8, w(7) - 0.6, w(7) + 3.4, w(8), 'flat')
        cx = price.root.location.x; a = math.radians(-70 + 45 * sm(k))
        aim(Vector((cx + 8.0 * math.sin(a), 0.8 + 8.0 * math.cos(a), 2.4)), (cx, 0.8, 3.4), lens=26, fstop=2.8)
    elif i == 3:  # Officer Dan saw a spider
        hide_all_but(['cop'])
        place(cop, 0.5, 0.8, math.radians(-5)); u = ramp(t, w(16), 0.15)
        stand(cop, t, 'shock' if u > 0.5 else 'flat', arms=((1.8 * u, 1.0 * u), (1.8 * u, 1.0 * u)), head=(0.35, 0), breath=u < 0.5)
        close_up(cop, t, t0, t1, dist=(7.0, 6.0), up=0.1, lens=28)
    elif i == 4:  # on Tuesday.
        hide_all_but(['cop'])
        statue(cop, 0.5, 0.8, math.radians(-5), 'shock', ((1.8, 1.0), (1.8, 1.0)), head=(0.35, 0))
        aim(push(t, t0, t1, (2.2, 7.5, 2.4), (1.8, 6.6, 2.6)), (0.5, 0.8, 4.4), lens=22, fstop=4.0)
    elif i == 5:  # He's still there.
        hide_all_but(['cop', 'dad'])
        statue(cop, 0.5, 0.8, math.radians(-5), 'shock', ((1.8, 1.0), (1.8, 1.0)), head=(0.35, 0))
        walk(dad, t, -5.0, 2.8, 5.0, 2.8, t0 - 0.2, t0 + 2.2, 'smile')
        aim(push(t, t0, t1, (-1.5, 13.0, 4.0), (-1.0, 11.5, 4.2)), (0.5, 1.5, 3.4), lens=22, fstop=4.0)
    elif i == 6:  # Mr. Price opened his electric bill.
        hide_all_but(['price'])
        place(price, 0.5, 0.8, math.radians(-5)); u = ramp(t, w(27), 0.12)
        stand(price, t, 'shock' if u > 0.5 else 'flat', arms=((1.2 + 1.2 * u, 0.15 + 0.4 * u), (1.2 + 1.2 * u, 0.15 + 0.4 * u)), head=(0.25 - 0.4 * u, 0), breath=u < 0.5)
        close_up(price, t, t0, t1, dist=(7.0, 6.0), up=-0.3, lens=30)
    elif i == 7:  # Frozen. Mid-scream.
        hide_all_but(['price'])
        statue(price, 0.5, 0.8, math.radians(-5), 'shock', ((2.4, 0.55), (2.4, 0.55)), head=(-0.15, 0))
        close_up(price, t, t0, t1, side=-1.4, dist=(6.6, 5.0), up=-0.6, lens=30)
    elif i == 8:  # My little sister Ivy
        hide_all_but(['ivy'])
        place(ivy, 0.5, 0.8, math.radians(-6)); stand(ivy, t, 'smile', head=(-0.1, 0.06 * math.sin(t * 2.4)))
        close_up(ivy, t, t0, t1, dist=(6.0, 4.9), lens=32)
    elif i == 9:  # is scared of everything.
        hide_all_but(['ivy'])
        place(ivy, 0.5, 0.8, math.radians(8)); stand(ivy, t, 'squint', head=(-0.05, 0.45 * math.sin((t - t0) * 6)))
        close_up(ivy, t, t0, t1, side=-1.2, dist=(5.6, 4.8), lens=34)
    elif i == 10:  # Dogs. Bees.
        hide_all_but(['ivy'])
        b2 = t > w(39); place(ivy, 0.5, 0.8, math.radians(25 if b2 else -20))
        stand(ivy, 0.0, 'shock', arms=((2.4, 0.6), (1.2, 0.2)) if b2 else SCARED, head=(-0.2 if b2 else 0.1, 0), breath=False)
        close_up(ivy, t, t0, t1, side=1.2 if b2 else -1.0, dist=(6.4, 5.6), lens=30)
    elif i == 11:  # The dark. Loud sneezes.
        hide_all_but(['ivy', 'dad'])
        sn = pulse(t, w(42), w(42) + 0.2, 0.1)
        place(dad, -2.0, -1.2, math.radians(30)); stand(dad, t, 'squint' if sn > 0.3 else 'flat', head=(0.5 * sn, 0), lean=0.2 * sn)
        if t > w(42) + 0.1: statue(ivy, 1.6, 0.8, math.radians(-20), 'shock', ((1.6, 0.9), (1.6, 0.9)), head=(0.0, 0.25))
        else: place(ivy, 1.6, 0.8, math.radians(-20)); stand(ivy, t, 'flat')
        aim(push(t, t0, t1, (1.0, 10.0, 3.2), (0.6, 8.8, 3.3)), (0.0, 0.0, 3.2), lens=24, fstop=2.8)
    elif i == 12:  # She spends half her life frozen.
        hide_all_but(['ivy', 'kid'])
        statue(ivy, 0.5, 0.8, math.radians(-10), 'shock', SCARED, head=(0.1, 0.2))
        a = (t - t0) * 1.1; walk(kid, t, -3.5, -2.5, 3.5, -2.5, t0 - 0.2, t1 + 0.4, 'flat')
        aim(push(t, t0, t1, (5.0, 11.0, 6.0), (3.0, 9.5, 5.0)), (0.5, 1.4, 2.0), lens=24, fstop=4.0)
    elif i == 13:  # I walk her to school every day.
        hide_all_but(['ivy', 'kid'])
        hold_walk(kid, t, 6.0, 0.4, -4.0, 0.4, t0 - 0.5, t0 + 3.5, 'smile', 1)
        hold_walk(ivy, t, 6.0, 2.6, -4.0, 2.6, t0 - 0.5, t0 + 3.5, 'smile', 0)
        cx = kid.root.location.x
        aim(push(t, t0, t1, (cx - 7.5, 1.6, 3.0), (cx - 6.6, 1.6, 3.0)), (cx, 1.6, 2.7), lens=24, fstop=2.4)
    elif i == 14:  # Ten minutes.
        hide_all_but(['kid'])
        walk(kid, t, 3.0, 0.4, -1.0, 0.4, t0 - 0.5, t0 + 2.5, 'smile')
        close_up(kid, t, t0, t1, side=0.8, dist=(6.0, 5.4), lens=30)
    elif i == 15:  # Two hours if there's a bee.
        hide_all_but(['ivy', 'kid'])
        statue(ivy, 1.2, 1.4, math.radians(40), 'shock', ((2.0, 1.0), (0.4, 0.8)), head=(-0.3, 0.3))
        place(kid, -1.5, 0.6, math.radians(-15)); stand(kid, t, 'flat', arms=((1.0, -0.25), (1.0, -0.25)), head=(0.05, 0.3))
        aim(push(t, t0, t1, (0.0, 9.5, 2.8), (0.0, 8.4, 2.8)), (0.0, 1.0, 2.6), lens=24, fstop=2.8)
    elif i == 16:  # Me? I've never frozen.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-8)); stand(kid, t, 'smug', head=(-0.1, 0))
        close_up(kid, t, t0, t1, side=1.0, dist=(5.6, 4.8), lens=32)
    elif i == 17:  # Not once.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, 0.0); stand(kid, t, 'smug', arms=((0.6, 0.25), (0.6, 0.25)), head=(-0.15, 0))
        close_up(kid, t, t0, t1, side=-0.3, dist=(4.8, 4.0), lens=40, fstop=1.2)
    elif i == 18:  # Dad says I'm the bravest kid in town.
        hide_all_but(['kid', 'dad'])
        place(dad, 2.4, 0.4, math.radians(25)); stand(dad, t, 'happy', arms=((0, 0.06), (0.4, 0.6)), head=(0.15, -0.2))
        place(kid, 0.0, 0.9, math.radians(-15)); stand(kid, t, 'grin', head=(-0.1, 0)); bounce(kid, t, 0.08, 6)
        aim(push(t, t0, t1, (0.5, 9.5, 3.8), (0.7, 8.2, 3.9)), (1.1, 0.6, 3.8), lens=24, fstop=2.4)
    elif i == 19:  # Then Big Ron moved in next door.
        hide_all_but(['ron'])
        walk(ron, t, 6.0, 0.8, -2.0, 0.8, t0 - 0.4, t0 + 2.4, 'angry'); cx = ron.root.location.x
        aim(push(t, t0, t1, (cx - 4.5, 5.6, 1.3), (cx - 3.8, 4.8, 1.4)), (cx, 0.8, 4.8), lens=20, fstop=4.0)
    elif i == 20:  # He's thirteen.
        hide_all_but(['ron'])
        place(ron, 0.5, 0.8, math.radians(-6)); stand(ron, t, 'angry', head=(-0.1, 0))
        close_up(ron, t, t0, t1, side=0.8, dist=(6.6, 5.8), up=-0.2, lens=30)
    elif i == 21:  # He's huge.
        hide_all_but(['ron', 'kid'])
        place(ron, 0.5, -1.0, math.radians(-5)); stand(ron, t, 'angry', arms=((0.3, 0.3), (0.3, 0.3)))
        place(kid, -1.4, 2.6, math.radians(170)); stand(kid, t, 'shock', head=(-0.6, 0))
        aim(push(t, t0, t1, (3.6, 7.5, 0.8), (3.2, 6.8, 0.9)), (0.5, -1.0, 5.6), lens=18, fstop=5.6)
    elif i == 22:  # He takes everybody's lunch.
        hide_all_but(['ron', 'price'])
        place(ron, -1.2, 0.8, math.radians(-30)); u = ramp(t, w(92), 0.3); stand(ron, t, 'grin', arms=((0, 0.06), (1.5 * u, 0.1)))
        place(price, 2.2, 1.0, math.radians(30)); stand(price, t, 'shock', arms=((0.4, 0.4), (0.4, 0.4)))
        aim(push(t, t0, t1, (0.5, 10.5, 4.0), (0.5, 9.2, 4.2)), (0.5, 0.8, 4.4), lens=24, fstop=2.8)
    elif i == 23:  # Today he walked straight at Ivy.
        hide_all_but(['ron', 'ivy'])
        walk(ron, t, -9.0, 1.0, -3.0, 1.0, t0 - 0.2, t0 + 2.0, 'angry')
        place(ivy, 1.8, 1.0, math.radians(60)); stand(ivy, t, 'flat')
        aim(push(t, t0, t1, (5.5, 5.5, 2.4), (5.0, 4.8, 2.4)), (-2.5, 1.0, 3.6), lens=24, fstop=4.0)
    elif i == 24:  # She froze.
        hide_all_but(['ivy'])
        if t > w(101): statue(ivy, 0.5, 0.8, math.radians(-30), 'shock', SCARED, head=(0.0, 0.15))
        else: place(ivy, 0.5, 0.8, math.radians(-30)); stand(ivy, t, 'flat')
        close_up(ivy, t, t0, t1, side=-1.0, dist=(5.2, 4.4), lens=36, fstop=1.3)
    elif i == 25:  # Right in the middle of the sidewalk.
        hide_all_but(['ivy', 'ron'])
        statue(ivy, 1.8, 1.0, math.radians(60), 'shock', SCARED, head=(0.0, 0.15))
        walk(ron, t, -3.0, 1.0, -1.4, 1.0, t0, t0 + 0.9, 'angry')
        aim(push(t, t0, t1, (5.0, 14.0, 13.0), (4.0, 12.0, 12.0)), (0.2, 1.0, 1.5), lens=24, fstop=5.6)
    elif i == 26:  # Big Ron raised his hand.
        hide_all_but(['ron'])
        place(ron, -1.4, 1.0, math.radians(-90)); u = ramp(t, w(111), 0.5)
        stand(ron, t, 'angry', arms=((0, 0.06), (2.8 * u, 0.2)), head=(0.25, 0))
        aim(push(t, t0, t1, (4.5, 5.0, 1.4), (4.0, 4.4, 1.5)), (-1.4, 1.0, 5.2), lens=20, fstop=4.0)
    elif i == 27:  # And I jumped in front of her.
        hide_all_but(['ivy', 'ron', 'kid'])
        statue(ivy, 1.8, 1.0, math.radians(60), 'shock', SCARED, head=(0.0, 0.15))
        place(ron, -1.4, 1.0, math.radians(-90)); stand(ron, t, 'angry', arms=((0, 0.06), (2.8, 0.2)), head=(0.25, 0))
        u = ease_out((t - w(116)) / 0.35) if t > w(116) else 0.0
        place(kid, lerp(0.5, 0.4, u), lerp(6.0, 1.0, u), math.radians(90)); stand(kid, t, 'angry', arms=((0.2, 1.2 * u), (0.2, 1.2 * u)))
        kid.root.location.z = 0.3 + 1.2 * math.sin(math.pi * min(1, u)) if 0 < u < 1 else 0.3
        aim(push(t, t0, t1, (0.6, 10.5, 5.5), (0.4, 9.4, 5.2)), (0.3, 1.0, 2.8), lens=24, fstop=4.0)
    elif i == 28:  # My knees were shaking.
        hide_all_but(['kid'])
        place(kid, 0.4, 1.0, math.radians(90)); stand(kid, t, 'squint', arms=((0.2, 1.2), (0.2, 1.2))); sh = math.sin(t * 40) * 0.12
        kid.pose(arms=((0.2, 1.2), (0.2, 1.2)), legs=(sh, -sh), head=(0.1, 0)); kid.root.location.y += math.sin(t * 37) * 0.04
        aim(push(t, t0, t1, (-3.6, 3.6, 0.5), (-3.2, 3.2, 0.55)), (0.4, 1.0, 1.3), lens=24, fstop=2.8)
    elif i == 29:  # My heart was pounding.
        hide_all_but(['kid'])
        place(kid, 0.4, 1.0, math.radians(90)); stand(kid, t, 'squint', arms=((0.2, 1.2), (0.2, 1.2)), head=(0.0, 0))
        kid.root.scale = Vector((0.78, 0.78, 0.78)) * (1 + 0.025 * max(0, math.sin(t * 13)) ** 6)
        close_up(kid, t, t0, t1, side=0.6, dist=(5.2, 4.4), lens=34)
    elif i == 30:  # I was more scared than I've ever been.
        hide_all_but(['kid'])
        kid.root.scale = (0.78, 0.78, 0.78)
        place(kid, 0.4, 1.0, math.radians(90)); stand(kid, t, 'sad', arms=((0.2, 1.2), (0.2, 1.2)), head=(-0.1, 0))
        close_up(kid, t, t0, t1, side=-0.6, dist=(5.4, 4.0), lens=36, fstop=1.3)
    elif i == 31:  # But I didn't freeze.
        hide_all_but(['kid'])
        kid.root.scale = (0.78, 0.78, 0.78)
        place(kid, 0.4, 1.0, math.radians(90)); stand(kid, t, 'angry', arms=((0.2, 1.25), (0.2, 1.25)), head=(-0.2, 0))
        aim(push(t, t0, t1, (-4.4, 1.8, 4.8), (-3.8, 1.6, 4.5)), (0.4, 1.0, 2.9), lens=28, fstop=2.8)
    elif i == 32:  # And that's when I got it.
        hide_all_but(['kid'])
        kid.root.scale = (0.78, 0.78, 0.78)
        place(kid, 0.4, 1.0, math.radians(60)); stand(kid, t, 'shock' if t > w(144) else 'squint', arms=((0.2, 1.0), (0.2, 1.0)), head=(-0.05, 0))
        close_up(kid, t, t0, t1, side=0.2, dist=(5.0, 4.2), lens=38, fstop=1.2)
    elif i == 33:  # You only freeze when you're scared for yourself.
        hide_all_but(['ivy', 'kid'])
        kid.root.scale = (0.78, 0.78, 0.78)
        statue(ivy, 1.8, 1.0, math.radians(60), 'shock', SCARED, head=(0.0, 0.15))
        place(kid, 0.4, 1.0, math.radians(90)); stand(kid, t, 'flat', arms=((0.2, 0.45), (0.2, 0.45)), head=(0, -0.35))
        aim(push(t, t0, t1, (-4.5, 6.0, 2.8), (-2.5, 6.8, 2.8)), (1.0, 1.0, 2.4), lens=26, fstop=2.8)
    elif i == 34:  # I was never brave.
        hide_all_but(['kid'])
        place(kid, 0.4, 1.0, math.radians(70)); stand(kid, t, 'sad', arms=((0.2, 0.8), (0.2, 0.8)), head=(0.15, 0))
        close_up(kid, t, t0, t1, side=-0.4, dist=(5.0, 4.2), lens=36, fstop=1.3)
    elif i == 35:  # I was just always scared for Ivy.
        hide_all_but(['ivy', 'kid'])
        statue(ivy, 1.8, 1.0, math.radians(60), 'shock', SCARED, head=(0.0, 0.15))
        place(kid, 0.4, 1.0, math.radians(90)); stand(kid, t, 'sad', arms=((0.2, 0.45), (0.2, 0.45)), head=(0.1, -0.9 * ramp(t, t0 + 0.2, 0.4)))
        aim(push(t, t0, t1, (-3.0, 6.0, 2.6), (-2.6, 5.4, 2.6)), (1.0, 1.0, 2.4), lens=24, fstop=2.4)
    elif i == 36:  # Big Ron stared at me.
        hide_all_but(['ron'])
        place(ron, -1.4, 1.0, math.radians(-90)); stand(ron, t, 'angry' if k < 0.5 else 'flat', arms=((0, 0.06), (2.8, 0.2)), head=(0.35, 0))
        close_up(ron, t, t0, t1, side=-0.8, dist=(6.4, 5.6), up=-1.2, lens=30)
    elif i == 37:  # Then he froze.
        hide_all_but(['ron'])
        fr = t > w(173)
        statue(ron, -1.4, 1.0, math.radians(-90), 'shock' if fr else 'flat', ((0, 0.06), (2.8, 0.2)), head=(0.35, 0))
        close_up(ron, t, t0, t1, side=1.2, dist=(7.0, 5.4), up=-1.0, lens=28)
    elif i == 38:  # Right there. We left him on the sidewalk.
        hide_all_but(['ron', 'kid', 'ivy'])
        statue(ron, -1.4, 1.0, math.radians(-90), 'shock', ((0, 0.06), (2.8, 0.2)), head=(0.35, 0))
        walk(kid, t, 1.0, 1.4, 9.0, 1.4, t0 + 0.4, t0 + 3.4, 'smile'); walk(ivy, t, 1.8, -0.6, 9.8, -0.6, t0 + 0.4, t0 + 3.4, 'smile')
        aim(push(t, t0, t1, (10.0, 9.0, 4.0), (9.0, 8.0, 3.8)), (2.0, 0.6, 3.2), lens=22, fstop=4.0)
    elif i == 39:  # Ivy held my hand the whole way home.
        hide_all_but(['ivy', 'kid'])
        hold_walk(kid, t, -4.0, 0.4, 6.0, 0.4, t0 - 0.5, t0 + 3.5, 'smile', 0)
        hold_walk(ivy, t, -4.0, 2.6, 6.0, 2.6, t0 - 0.5, t0 + 3.5, 'happy', 1)
        cx = kid.root.location.x
        aim(push(t, t0, t1, (cx + 7.5, 1.6, 3.0), (cx + 6.6, 1.6, 3.0)), (cx, 1.6, 2.7), lens=24, fstop=2.4)
    elif i == 40:  # She didn't freeze once.
        hide_all_but(['ivy'])
        walk(ivy, t, -2.0, 2.6, 2.0, 2.6, t0 - 0.6, t0 + 3.0, 'happy')
        close_up(ivy, t, t0, t1, side=-0.6, dist=(6.2, 5.4), lens=30)
    elif i == 41:  # Not at dogs.
        hide_all_but(['ivy', 'kid'])
        hold_walk(kid, t, -3.0, 0.4, 4.0, 0.4, t0 - 0.8, t0 + 2.6, 'smile', 0)
        hold_walk(ivy, t, -3.0, 2.6, 4.0, 2.6, t0 - 0.8, t0 + 2.6, 'happy', 1)
        cx = kid.root.location.x
        aim(push(t, t0, t1, (cx + 3.0, 5.6, 0.45), (cx + 2.6, 5.0, 0.5)), (cx, 1.6, 1.0), lens=22, fstop=4.0)
    elif i == 42:  # Not at bees.
        hide_all_but(['ivy'])
        walk(ivy, t, -1.0, 2.6, 2.5, 2.6, t0 - 0.6, t0 + 2.6, 'grin'); bounce(ivy, t, 0.12, 7)
        close_up(ivy, t, t0, t1, side=0.8, dist=(5.6, 4.8), lens=32)
    elif i == 43:  # Because now she was scared for me.
        hide_all_but(['ivy', 'kid'])
        place(kid, 2.4, 0.8, math.radians(15)); stand(kid, t, 'smile', arms=((0.1, 0.32), (0, 0.06)))
        place(ivy, 0.6, 1.0, math.radians(-25)); stand(ivy, t, 'smile', arms=((0, 0.06), (0.1, 0.32)), head=(-0.4, -0.3))
        close_up(ivy, t, t0, t1, side=-1.6, dist=(5.6, 4.8), up=0.2, lens=30)
    elif i == 44:  # In this town, nobody freezes
        hide_all_but(['ivy', 'kid', 'dad'])
        hold_walk(kid, t, 1.2, -3.0, 1.2, -9.5, t0 - 0.2, t0 + 2.6, 'smile', 0); hold_walk(ivy, t, -1.2, -3.0, -1.2, -9.5, t0 - 0.2, t0 + 2.6, 'happy', 1)
        kid.root.rotation_euler.z = math.pi; ivy.root.rotation_euler.z = math.pi
        place(dad, 0.0, -14.0, 0.0); stand(dad, t, 'happy', arms=((0, 1.0), (0, 1.0)))
        aim(push(t, t0, t1, (0.0, 5.0, 4.2), (0.0, 4.0, 4.4)), (0.0, -10.0, 3.6), lens=24, fstop=4.0)
    else:         # for someone they love.
        hide_all_but(['ivy', 'kid', 'dad', 'ron'])
        place(kid, 1.4, -11.5, 0.0); stand(kid, t, 'grin'); place(ivy, -0.4, -11.5, 0.0); stand(ivy, t, 'grin'); bounce(ivy, t, 0.1, 6)
        place(dad, 0.4, -13.5, 0.0); stand(dad, t, 'happy', arms=((0.6, 0.9), (0.6, 0.9)))
        statue(ron, 8.0, 1.0, math.radians(-90), 'shock', ((0, 0.06), (2.8, 0.2)), head=(0.35, 0))
        aim(push(t, t0, t1, (2.0, -5.0, 3.4), (5.0, 4.0, 7.0)), (1.0, -10.0, 3.0), lens=24, fstop=4.0)
