# "In this town, if you hurt someone, you walk backwards. Until you say sorry."  Hits' numbers: 260 wpm, 1-1.6 s cuts.
CAST = {
    'kid': dict(top='tee', top_fab=fab_flat((0.78, 0.1, 0.08), 0.015, 3), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                shoes='white', hair='messy', hair_rgb=(0.3, 0.14, 0.05), face='flat', seed=31, wrinkle_k=6, skin='light'),
    'finn': dict(top='tee', top_fab=fab_flat((0.12, 0.38, 0.9), 0.015, 4), sleeve='short', pants='track', stripe=(0.93, 0.93, 0.9),
                 pants_fab=fab_flat((0.18, 0.18, 0.2), 0.04, 5), shoes='white', hair='swoop', hair_rgb=(0.85, 0.55, 0.15), face='sad', seed=33),
    'mom': dict(top='sweater', top_fab=fab_knit((0.72, 0.5, 0.3), (0.38, 0.2, 0.1), (0.92, 0.85, 0.7)), sleeve='long', rib=(0.4, 0.24, 0.12),
                pants='slacks', pants_fab=fab_flat((0.32, 0.2, 0.12), 0.04, 12), shoes='brown', hair='curly', hair_rgb=(0.75, 0.25, 0.04), face='smile', seed=12),
    'fmom': dict(top='shirt', top_fab=fab_tile('plaid_red', None, 2.2), sleeve='long', pants='jeans', pants_fab=fab_tile('denim', (0.8, 0.8, 0.85), 2.6),
                 shoes='brown', hair='long', hair_rgb=(0.55, 0.33, 0.12), face='sad', seed=35, skin='tan'),
    'price': dict(top='suit', top_fab=fab_flat((0.04, 0.04, 0.05), 0.06, 14), sleeve='long', tie=(0.85, 0.65, 0.1), pants='slacks',
                  pants_fab=fab_flat((0.04, 0.04, 0.05), 0.06, 15), shoes='black', face='flat', seed=14, skin='tan'),
    'cop': dict(top='police', top_fab=fab_flat((0.55, 0.72, 0.92), 0.04, 16), sleeve='short', pants='slacks', pants_fab=fab_flat((0.06, 0.08, 0.16), 0.05, 17),
                shoes='black', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), hat='police', face='angry', seed=16, skin='light'),
}
SCALE = {'kid': 0.78, 'finn': 0.78}
MUSIC = 'playful'
IDX = [0, 7, 10, 14, 19, 21, 26, 33, 39, 43, 46, 49, 53, 56, 62, 67, 71, 77, 79, 81, 87, 91, 95, 100, 108, 114, 120, 126, 129, 134,
       138, 144, 152, 157, 161, 166, 170, 174, 178, 183, 187, 195, 201, 206]
SHOTS = [0.0] + [w(i) for i in IDX[1:]]
SOUNDS = [
    (w(20), 'ding', -8),            # since 1998
    (w(28), 'whistle', -6),         # Officer Dan yelled
    (w(38), 'thud', -2),            # into a tree
    (w(42), 'pop', -6),             # ate my fries
    (w(76), 'record_scratch', -6),  # called him a baby
    (w(78), 'crowd_laugh', -6),     # everyone laughed
    (w(90), 'thud', -4),            # poles
    (w(94), 'thud', -4),            # doors
    (w(99), 'thud', -2),            # the principal
    (w(110), 'sting', -8),          # Finn stopped coming
    (w(141), 'sting', -6),          # Finn's dad moved away
    (w(163) - 1.4, 'riser', -10),   # build-up to "I laughed at him"
    (w(182), 'ding', -4),           # I'm sorry
    (w(185), 'whoosh', -4),         # my feet turned around
    (w(208), 'cheer', -10),         # the only way forward
]


def bwalk(c, t, x0, y0, x1, y1, t0, t1, face=None):
    """walk(), but facing the other way: the rule of this town."""
    walk(c, t, x0, y0, x1, y1, t0, t1, face); c.root.rotation_euler.z += math.pi


def span(t, t0, t1): return min(1.0, max(0.0, (t - t0) / max(1e-3, t1 - t0)))


def shot(t):
    import bisect
    kid, finn, mom, fmom, price, cop = (C[k] for k in ('kid', 'finn', 'mom', 'fmom', 'price', 'cop'))
    i = max(0, bisect.bisect_right(SHOTS, t) - 1); t0 = SHOTS[i]; t1 = SHOTS[i + 1] if i + 1 < len(SHOTS) else END_T
    k = span(t, t0, t1)
    if i == 0:    # In this town, if you hurt someone,
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-6)); stand(kid, t, 'flat', head=(0.05, 0.06 * math.sin(t * 2)))
        close_up(kid, t, t0, t1, dist=(6.0, 4.9))
    elif i == 1:  # you walk backwards.
        hide_all_but(['kid'])
        bwalk(kid, t, 4.0, 0.8, -3.0, 0.8, t0 - 0.3, t0 + 2.2, 'flat'); cx = kid.root.location.x
        aim(push(t, t0, t1, (6.5, 6.0, 2.8), (6.2, 5.4, 2.8)), (cx, 0.8, 2.6), lens=26, fstop=4.0)
    elif i == 2:  # Until you say sorry.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(10)); stand(kid, t, 'squint', head=(0.1, 0.15 * k))
        close_up(kid, t, t0, t1, side=-1.0, dist=(5.4, 4.6), lens=34)
    elif i == 3:  # Mr. Price has walked backwards
        hide_all_but(['price'])
        bwalk(price, t, 6.0, 0.4, -2.0, 0.4, t0 - 0.4, t0 + 2.4, 'flat'); cx = price.root.location.x
        aim(push(t, t0, t1, (8.5, 5.0, 4.0), (8.0, 4.6, 4.0)), (cx, 0.4, 4.0), lens=26, fstop=4.0)
    elif i == 4:  # since 1998.
        hide_all_but(['price'])
        bwalk(price, t, 2.0, 0.4, -1.0, 0.4, t0 - 0.4, t0 + 1.6, 'smug')
        close_up(price, t, t0, t1, side=0.6, dist=(7.0, 6.2), up=-0.3, lens=30)
    elif i == 5:  # He still won't say who.
        hide_all_but(['price'])
        place(price, 0.5, 0.8, math.radians(-5)); stand(price, t, 'smug', head=(0.0, 0.3 * math.sin((t - t0) * 9) * (1 - k)))
        close_up(price, t, t0, t1, side=-0.8, dist=(6.4, 5.6), up=-0.3, lens=32)
    elif i == 6:  # Officer Dan yelled at a kid once.
        hide_all_but(['cop'])
        place(cop, 0.5, 0.8, math.radians(-5)); u = ramp(t, w(28)); sh = math.sin(t * 18) * 0.05 * u
        stand(cop, t, 'angry', arms=((0.9 * u, 0.5 * u), (0.9 * u, 0.5 * u)), head=(-0.12 * u + sh, 0), lean=0.05 * u)
        close_up(cop, t, t0, t1, dist=(7.0, 6.0), up=0.1, lens=28)
    elif i == 7:  # He backed right into a tree.
        hide_all_but(['cop'])
        hit = w(38); tt = min(t, hit)
        bwalk(cop, tt, 29.0, -6.0, 29.0, -12.6, hit - 2.0, hit, 'angry' if t < hit else 'shock')
        if t > hit: cop.root.location.z = 0.3 + 0.25 * pulse(t, hit, hit + 0.15, 0.1); cop.neck.rotation_euler.x = -0.2 * pulse(t, hit, hit + 0.3, 0.12)
        aim(push(t, t0, t1, (33.5, 1.0, 4.0), (32.5, -0.5, 4.2)), (29.0, -11.0, 4.6), lens=22, fstop=4.0)
    elif i == 8:  # Mom ate my fries.
        hide_all_but(['mom'])
        place(mom, 0.5, 0.8, math.radians(-8)); bite = abs(math.sin((t - t0) * 7)) if t > w(41) else 0
        stand(mom, t, 'grin', arms=((0, 0.06), (1.9 + 0.5 * bite, 0.15)), head=(-0.05 * bite, 0))
        close_up(mom, t, t0, t1, side=1.0, dist=(6.4, 5.6), lens=32)
    elif i == 9:  # Three steps backwards.
        hide_all_but(['mom'])
        bwalk(mom, t, 2.0, -0.5, 2.0, -3.4, t0, t0 + 1.0, 'shock')
        aim(push(t, t0, t1, (3.0, 7.0, 1.0), (3.0, 6.0, 1.1)), (2.0, -1.8, 1.6), lens=22, fstop=4.0)
    elif i == 10:  # Sorry came fast.
        hide_all_but(['mom'])
        place(mom, 0.5, 0.8, math.radians(-8)); stand(mom, t, 'smile', arms=((0.6, 0.2), (0.6, 0.2)), head=(0.15, 0.1)); bounce(mom, t, 0.12, 7)
        close_up(mom, t, t0, t1, side=-0.8, dist=(6.2, 5.4), lens=32)
    elif i == 11:  # Me? I've walked backwards
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-4)); stand(kid, t, 'flat', head=(0.0, -0.1))
        close_up(kid, t, t0, t1, side=0.4, dist=(5.0, 4.2), lens=36, fstop=1.3)
    elif i == 12:  # for four days.
        hide_all_but(['kid'])
        bwalk(kid, t, -3.0, -2.4, 3.0, -2.4, t0 - 0.4, t0 + 2.0, 'flat')
        aim(push(t, t0, t1, (-4.5, 3.6, 0.5), (-4.0, 3.2, 0.55)), (kid.root.location.x, -2.4, 1.6), lens=22, fstop=4.0)
    elif i == 13:  # On Friday, my best friend Finn
        hide_all_but(['finn'])
        place(finn, 0.5, 0.8, math.radians(-6)); stand(finn, t, 'smile' if k < 0.5 else 'sad', head=(0.05, 0))
        close_up(finn, t, t0, t1, dist=(5.8, 4.8), lens=32)
    elif i == 14:  # cried at the soccer game.
        hide_all_but(['finn'])
        place(finn, 0.5, 0.8, math.radians(8)); sob = math.sin(t * 10) * 0.04
        stand(finn, t, 'sad', arms=((2.3, -0.1), (2.3, -0.1)), head=(0.35 + sob, 0))
        close_up(finn, t, t0, t1, side=-1.2, dist=(5.4, 4.6), lens=34)
    elif i == 15:  # In front of everybody.
        hide_all_but(['finn', 'price', 'cop', 'mom'])
        place(finn, 0.5, 0.8, 0.0); stand(finn, t, 'sad', arms=((2.3, -0.1), (2.3, -0.1)), head=(0.35, 0))
        place(price, -4.5, -2.5, math.radians(-40)); stand(price, t, 'flat'); place(cop, 5.5, -2.2, math.radians(40)); stand(cop, t, 'flat')
        place(mom, 2.5, -5.5, math.radians(15)); stand(mom, t, 'shock')
        aim(push(t, t0, t1, (0.8, 13.5, 4.0), (0.8, 12.0, 4.3)), (0.6, -1.0, 3.2), lens=20, fstop=4.0)
    elif i == 16:  # And I called him a baby.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(15)); u = ramp(t, w(73), 0.2)
        stand(kid, t, 'grin' if u > 0.5 else 'smug', arms=((0, 0.06), (1.5 * u, 0.1)), head=(0, 0.1))
        close_up(kid, t, t0, t1, side=-1.6, dist=(5.8, 5.0), lens=30)
    elif i == 17:  # Everyone laughed.
        hide_all_but(['price', 'cop', 'mom'])
        for c, x, y, yw in ((price, -1.9, 0.2, 10), (cop, 1.9, 0.4, -10), (mom, 0.0, -2.2, 0)):
            place(c, x, y, math.radians(yw)); lb = math.sin(t * 15 + x) * 0.07
            stand(c, t, 'grin', arms=((0.5, 0.3), (0.5, 0.3)), head=(-0.15 + lb, 0), lean=lb); bounce(c, t, 0.12, 8 + x)
        aim(push(t, t0, t1, (0.0, 13.5, 4.2), (0.0, 12.0, 4.4)), (0.0, -0.5, 4.4), lens=22, fstop=3.5)
    elif i == 18:  # Finn didn't.
        hide_all_but(['finn'])
        place(finn, 0.5, 0.8, 0.0); stand(finn, t, 'sad', head=(0.2, 0))
        close_up(finn, t, t0, t1, side=0.2, dist=(4.8, 4.2), lens=40, fstop=1.2)
    elif i == 19:  # Now I walk to school backwards.
        hide_all_but(['kid'])
        bwalk(kid, t, 5.0, 2.0, -3.0, 2.0, t0 - 0.3, t0 + 2.6, 'flat'); cx = kid.root.location.x
        aim(push(t, t0, t1, (cx + 6.5, 8.0, 3.2), (cx + 5.6, 7.0, 3.0)), (cx, 2.0, 2.8), lens=24, fstop=2.4)
    elif i == 20:  # I walk into poles.
        hide_all_but(['kid'])
        hit = w(90); tt = min(t, hit)
        bwalk(kid, tt, -27.0, -7.0, -27.0, -11.0, hit - 1.6, hit, 'flat' if t < hit else 'shock')
        if t > hit: kid.root.location.z = 0.3 + 0.2 * pulse(t, hit, hit + 0.12, 0.08)
        aim(push(t, t0, t1, (-24.5, -1.0, 2.6), (-25.0, -2.0, 2.8)), (-27.0, -10.5, 3.2), lens=26, fstop=3.0)
    elif i == 21:  # I walk into doors.
        hide_all_but(['kid'])
        hit = w(94); tt = min(t, hit)
        bwalk(kid, tt, 0.0, -24.0, 0.0, -29.6, hit - 1.6, hit, 'flat' if t < hit else 'shock')
        if t > hit: kid.root.location.z = 0.3 + 0.2 * pulse(t, hit, hit + 0.12, 0.08)
        aim(push(t, t0, t1, (2.0, -18.5, 3.0), (1.6, -19.5, 3.2)), (0.0, -28.0, 3.4), lens=26, fstop=3.0)
    elif i == 22:  # I walked into the principal.
        hide_all_but(['kid', 'price'])
        hit = w(99); tt = min(t, hit)
        bwalk(kid, tt, -4.0, 0.8, -0.9, 0.8, hit - 1.2, hit, 'flat' if t < hit else 'shock')
        bwalk(price, tt, 4.0, 0.8, 0.9, 0.8, hit - 1.2, hit, 'flat' if t < hit else 'shock')
        if t > hit:
            u = ease_out((t - hit - 0.15) / 0.35) if t > hit + 0.15 else 0.0
            kid.root.rotation_euler.z = lerp(kid.root.rotation_euler.z, math.radians(-25), u)
            price.root.rotation_euler.z = lerp(price.root.rotation_euler.z, math.radians(25), u)
        aim(push(t, t0, t1, (0.0, 11.0, 3.6), (0.0, 9.6, 3.8)), (0.0, 0.8, 3.6), lens=24, fstop=3.0)
    elif i == 23:  # But I'm not saying sorry. He started it.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-10)); late = t > w(105)
        stand(kid, t, 'smug' if late else 'angry', arms=((1.0, -0.25), (1.0, -0.25)), head=(-0.1, 0.35 if late else 0))
        close_up(kid, t, t0, t1, side=1.2, dist=(5.6, 4.8), lens=32)
    elif i == 24:  # Then Finn stopped coming to school.
        hide_all_but(['kid'])
        place(kid, 0.0, 0.8, math.radians(-10)); stand(kid, t, 'flat', head=(0, 0.5 * math.sin((t - t0) * 2.5)))
        aim(push(t, t0, t1, (-5.0, 12.0, 4.6), (-4.0, 10.5, 4.2)), (-1.0, 0.8, 2.8), lens=22, fstop=4.0)
    elif i == 25:  # One day. Two days. Three days.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-4)); stand(kid, t, 'flat' if k < 0.45 else 'sad', head=(0.08 * k, 0))
        close_up(kid, t, t0, t1, side=-0.6, dist=(5.8, 4.4), lens=34)
    elif i == 26:  # So I walked to his house.
        hide_all_but(['kid'])
        bwalk(kid, t, 0.0, -2.0, 0.0, -12.0, t0, t0 + 3.0, 'flat')
        aim(push(t, t0, t1, (5.0, 14.0, 5.0), (4.0, 12.0, 4.5)), (0.0, -8.0, 3.4), lens=20, fstop=5.6)
    elif i == 27:  # Backwards. Twenty minutes.
        hide_all_but(['kid'])
        bwalk(kid, t, 0.0, -12.0, 0.0, -17.0, t0 - 0.2, t0 + 1.9, 'squint')
        close_up(kid, t, t0, t1, side=1.0, dist=(6.0, 5.4), lens=30)
    elif i == 28:  # His mom opened the door.
        hide_all_but(['kid', 'fmom'])
        bwalk(kid, t, 0.0, -18.0, 0.0, -22.0, t0 - 0.4, t0 + 1.2, 'flat')
        place(fmom, 0.0, -28.4, 0.0); stand(fmom, t, 'sad', arms=((0.3 * (1 - k), 0.5 * (1 - k)), (0, 0.06)))
        aim(push(t, t0, t1, (3.0, -12.0, 4.6), (2.4, -13.5, 4.4)), (0.0, -25.0, 3.8), lens=24, fstop=4.0)
    elif i == 29:  # And she told me.
        hide_all_but(['fmom'])
        place(fmom, 0.0, -28.4, math.radians(8)); stand(fmom, t, 'sad', head=(0.1, 0))
        close_up(fmom, t, t0, t1, side=-0.8, dist=(6.0, 5.2), lens=32)
    elif i == 30:  # On Friday, Finn's dad moved away.
        hide_all_but(['fmom', 'kid'])
        place(fmom, 0.0, -28.4, math.radians(-8)); stand(fmom, t, 'sad', head=(0.3 * k, 0))
        place(kid, 0.0, -22.0, 0.0); stand(kid, t, 'flat', head=(0, 0.6))
        close_up(fmom, t, t0, t1, side=1.2, dist=(6.4, 5.4), up=-0.2, lens=30)
    elif i == 31:  # He drove past the field during the game.
        hide_all_but(['finn'])
        place(finn, 0.5, 3.2, math.radians(-70)); stand(finn, t, 'shock' if k < 0.6 else 'sad', head=(0, -0.3 * k))
        aim(push(t, t0, t1, (6.5, 9.0, 3.0), (5.6, 8.0, 3.1)), (0.5, 3.2, 3.2), lens=28, fstop=2.0)
    elif i == 32:  # Finn wasn't crying about soccer.
        hide_all_but(['finn'])
        place(finn, 0.5, 3.2, math.radians(-40)); stand(finn, t, 'sad', head=(0.1, 0))
        close_up(finn, t, t0, t1, side=-0.6, dist=(5.4, 4.6), lens=34)
    elif i == 33:  # He was waving goodbye.
        hide_all_but(['finn'])
        place(finn, 0.5, 3.2, math.radians(-50)); wv = math.sin((t - t0) * 9) * 0.35
        stand(finn, t, 'sad', arms=((0, 0.06), (2.9, 0.4 + wv)), head=(-0.1, 0))
        aim(push(t, t0, t1, (6.0, 11.0, 2.8), (5.2, 9.8, 3.0)), (0.5, 3.2, 3.8), lens=26, fstop=2.4)
    elif i == 34:  # And I laughed at him.
        hide_all_but(['kid'])
        place(kid, 0.0, -22.0, math.radians(-6)); stand(kid, t, 'shock' if k > 0.35 else 'flat', head=(0.15 * k, 0))
        close_up(kid, t, t0, t1, side=0.3, dist=(5.0, 4.0), lens=38, fstop=1.2)
    elif i == 35:  # Then Finn came out.
        hide_all_but(['kid', 'finn'])
        place(kid, 0.0, -22.0, 0.0); stand(kid, t, 'sad')
        walk(finn, t, 0.0, -30.0, 0.0, -26.8, t0 - 0.2, t0 + 1.0, 'sad'); finn.root.rotation_euler.z = 0.0 if t > t0 + 1.0 else finn.root.rotation_euler.z
        aim(push(t, t0, t1, (2.6, -15.5, 3.6), (2.2, -16.5, 3.5)), (0.0, -25.0, 2.9), lens=26, fstop=3.5)
    elif i == 36:  # His eyes were red.
        hide_all_but(['finn'])
        place(finn, 0.0, -26.8, math.radians(10)); stand(finn, t, 'sad', head=(0.15, 0))
        close_up(finn, t, t0, t1, side=-0.4, dist=(4.8, 4.0), lens=40, fstop=1.2)
    elif i == 37:  # My legs were shaking.
        hide_all_but(['kid'])
        place(kid, 0.0, -22.0, 0.0); stand(kid, t, 'squint'); sh = math.sin(t * 40) * 0.12
        kid.pose(arms=((0, 0.06), (0, 0.06)), legs=(sh, -sh), head=(0.2, 0)); kid.root.location.x += math.sin(t * 37) * 0.04
        aim(push(t, t0, t1, (1.5, -17.5, 0.5), (1.2, -18.3, 0.55)), (0.0, -22.0, 1.3), lens=26, fstop=2.8)
    elif i == 38:  # I said it. I'm sorry.
        hide_all_but(['kid'])
        place(kid, 0.0, -22.0, math.radians(5)); stand(kid, t, 'sad', head=(0.35 * ramp(t, w(181)), 0))
        close_up(kid, t, t0, t1, side=-0.5, dist=(5.2, 4.4), lens=36, fstop=1.3)
    elif i == 39:  # My feet turned around.
        hide_all_but(['kid'])
        place(kid, 0.0, -22.0, math.pi * ease_out((t - w(185)) / 0.5) if t > w(185) else 0.0); stand(kid, t, 'shock')
        aim(push(t, t0, t1, (4.2, -15.5, 0.8), (3.8, -16.3, 0.85)), (0.0, -22.0, 2.0), lens=24, fstop=3.5)
    elif i == 40:  # And for the first time in four days,
        hide_all_but(['kid', 'finn'])
        walk(kid, t, 0.0, -22.0, 0.0, -24.4, t0, t1 + 0.6, 'smile')
        place(finn, 0.0, -26.8, 0.0); stand(finn, t, 'sad')
        aim(push(t, t0, t1, (5.5, -28.0, 3.2), (5.0, -27.6, 3.1)), (0.0, -23.6, 2.9), lens=24, fstop=2.4)
    elif i == 41:  # I walked toward my best friend.
        hide_all_but(['kid', 'finn'])
        walk(kid, t, 0.0, -24.4, 0.0, -25.3, t0 - 0.2, t0 + 0.7, 'smile')
        place(finn, 0.0, -26.8, 0.0); stand(finn, t, 'sad' if k < 0.5 else 'smile', arms=((0, 0.06), (0.6 * k, 0.1)))
        aim(push(t, t0, t1, (3.6, -21.0, 3.4), (3.2, -22.0, 3.3)), (0.0, -26.2, 2.9), lens=26, fstop=2.0)
    elif i == 42:  # In this town, sorry is
        hide_all_but(['kid', 'finn'])
        place(kid, -1.3, -25.8, math.radians(-30)); stand(kid, t, 'smile', arms=((0, 0.06), (0.2, 0.32)))
        place(finn, 1.3, -25.8, math.radians(30)); stand(finn, t, 'smile', arms=((0.2, 0.32), (0, 0.06)))
        aim(push(t, t0, t1, (0.0, -19.0, 3.0), (0.0, -19.8, 3.0)), (0.0, -25.8, 3.0), lens=26, fstop=2.2)
    else:         # the only way forward.
        hide_all_but(['kid', 'finn'])
        walk(kid, t, -1.3, -24.0, -1.3, -6.0, t0 - 0.2, t0 + 4.5, 'grin'); walk(finn, t, 1.3, -24.0, 1.3, -6.0, t0 - 0.2, t0 + 4.5, 'grin')
        cy = kid.root.location.y
        aim(push(t, t0, t1, (0.0, cy + 7.0, 3.2), (0.0, cy + 12.0, 6.0)), (0.0, cy, 2.8), lens=24, fstop=3.0)
