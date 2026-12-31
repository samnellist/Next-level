# "In this town, when someone talks about you, you jump."  Hits' numbers: 260 wpm, 1-1.6 s cuts.
CAST = {
    'kid': dict(top='tee', top_fab=fab_flat((0.95, 0.45, 0.06), 0.015, 51), sleeve='short', pants='jeans', pants_fab=fab_tile('denim', None, 2.6),
                shoes='white', hair='swoop', hair_rgb=(0.3, 0.14, 0.05), face='flat', seed=51, wrinkle_k=6, skin='light'),
    'gma': dict(top='sweater', top_fab=fab_knit((0.55, 0.45, 0.75), (0.3, 0.22, 0.5), (0.95, 0.92, 0.85)), sleeve='long', rib=(0.3, 0.22, 0.5),
                pants='slacks', pants_fab=fab_flat((0.35, 0.33, 0.32), 0.04, 52), shoes='brown', hair='curly', hair_rgb=(0.5, 0.5, 0.52), face='smile', seed=52, skin='pale'),
    'mom': dict(top='shirt', top_fab=fab_tile('plaid_green', None, 2.2), sleeve='long', pants='jeans', pants_fab=fab_tile('denim', (0.8, 0.8, 0.85), 2.6),
                shoes='brown', hair='long', hair_rgb=(0.75, 0.25, 0.04), face='smile', seed=53, skin='light'),
    'teen': dict(top='tank', top_fab=fab_flat((0.1, 0.12, 0.38), 0.05, 8), trim=(0.72, 0.1, 0.12), logo=True, under=(0.93, 0.93, 0.9), pants='track',
                 stripe=(0.93, 0.93, 0.9), pants_fab=fab_flat((0.72, 0.1, 0.12), 0.04, 9), shoes='white', hair='messy', hair_rgb=(0.06, 0.045, 0.035), face='grin', seed=54, skin='brown'),
    'price': dict(top='suit', top_fab=fab_flat((0.04, 0.04, 0.05), 0.06, 14), sleeve='long', tie=(0.85, 0.65, 0.1), pants='slacks',
                  pants_fab=fab_flat((0.04, 0.04, 0.05), 0.06, 15), shoes='black', face='flat', seed=14, skin='tan'),
    'cop': dict(top='police', top_fab=fab_flat((0.55, 0.72, 0.92), 0.04, 16), sleeve='short', pants='slacks', pants_fab=fab_flat((0.06, 0.08, 0.16), 0.05, 17),
                shoes='black', hair='horseshoe', hair_rgb=(0.06, 0.045, 0.035), hat='police', face='grin', seed=16, skin='light'),
}
SCALE = {'kid': 0.78, 'gma': 0.85, 'teen': 0.9}
MUSIC = 'playful'
IDX = [0, 8, 10, 15, 20, 25, 29, 33, 39, 43, 48, 52, 57, 62, 66, 71, 77, 81, 85, 89, 94, 97, 102, 106, 116, 120, 123, 127, 132, 135,
       139, 144, 149, 157, 165, 173, 176, 182, 187, 193, 195, 199, 205]
SHOTS = [0.0] + [w(i) for i in IDX[1:]]
SOUNDS = [
    (w(9), 'boing', -6),            # you jump
    (w(19), 'record_scratch', -8),  # his hair (he is bald)
    (w(28), 'cheer', -10),          # his own wedding
    (w(38), 'boing', -8),           # Aunt Linda
    (w(61), 'boing', -4),           # on Monday, I jumped
    (w(63), 'boing', -6), (w(65), 'boing', -6),   # again, and again
    (w(86), 'sting', -10),          # they whisper
    (w(96), 'thud', -8),            # I quit soccer
    (w(115), 'ding', -8),           # didn't jump once
    (w(121), 'boing', -4),          # jumped again
    (w(164), 'boing', -6),          # every time she said my name
    (w(172), 'sting', -8),          # two years
    (w(186) - 1.2, 'riser', -10),   # build-up
    (w(186), 'ding', -4),           # just to talk about me
    (w(204), 'boing', -4),          # a little old lady is jumping
    (w(209), 'cheer', -10),         # she jumps the highest
]


def span(t, t0, t1): return min(1.0, max(0.0, (t - t0) / max(1e-3, t1 - t0)))


def hop(c, t, tj, h=1.4, d=0.45):
    """One jump, starting at tj. Call after stand()/walk()."""
    if tj <= t <= tj + d:
        u = (t - tj) / d; c.root.location.z += h * math.sin(math.pi * u) * c.root.scale.x
        return math.sin(math.pi * u)
    return 0.0


def hops(c, t, period=0.5, h=1.0, phase=0.0):
    """Jumping nonstop."""
    c.root.location.z += h * abs(math.sin(math.pi * (t + phase) / period)) * c.root.scale.x


def hopk(t, tj, d):
    """How far into a jump (0..1..0), without moving anyone."""
    return math.sin(math.pi * (t - tj) / d) if tj <= t <= tj + d else 0.0


UP = ((0.2, 0.9), (0.2, 0.9))   # arms out while in the air


def talk(c, t, face, k=1.0):
    """Grandma talking with her hands."""
    g = math.sin(t * 6.0) * 0.35
    stand(c, t, face, arms=((0.9 + g, 0.35), (0.9 - g, 0.35)), head=(0.05 * math.sin(t * 5), 0.08 * math.sin(t * 3)))


def shot(t):
    import bisect
    kid, gma, mom, teen, price, cop = (C[k] for k in ('kid', 'gma', 'mom', 'teen', 'price', 'cop'))
    i = max(0, bisect.bisect_right(SHOTS, t) - 1); t0 = SHOTS[i]; t1 = SHOTS[i + 1] if i + 1 < len(SHOTS) else END_T
    k = span(t, t0, t1)
    if i == 0:    # In this town, when someone talks about you,
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-6)); stand(kid, t, 'flat', head=(0.05, 0.06 * math.sin(t * 2)))
        close_up(kid, t, t0, t1, dist=(6.0, 4.9))
    elif i == 1:  # you jump.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-10)); a = hopk(t, w(9) - 0.05, 0.55)
        stand(kid, t, 'shock' if t > w(9) else 'flat', arms=((0.2, 0.9 * a), (0.2, 0.9 * a))); hop(kid, t, w(9) - 0.05, 2.6, 0.55)
        aim(push(t, t0, t1, (1.5, 9.0, 2.0), (1.3, 8.2, 2.2)), (0.5, 0.8, 3.6), lens=24, fstop=2.8)
    elif i == 2:  # Mr. Price jumps all day.
        hide_all_but(['price'])
        place(price, 0.5, 0.8, math.radians(-8)); stand(price, t, 'flat', arms=((0.1, 0.5), (0.1, 0.5))); hops(price, t, 0.42, 1.2)
        aim(push(t, t0, t1, (2.0, 11.0, 3.4), (1.6, 9.8, 3.6)), (0.5, 0.8, 4.4), lens=24, fstop=2.8)
    elif i == 3:  # Everybody talks about his hair.
        hide_all_but(['price'])
        place(price, 0.5, 0.8, math.radians(-4)); stand(price, t, 'flat' if t < w(19) else 'squint', arms=((0.1, 0.5), (0.1, 0.5))); hops(price, t, 0.42, 0.7)
        aim(push(t, t0, t1, (0.5, 6.0, 7.6), (0.5, 5.2, 7.4)), (0.5, 0.8, 5.6), lens=30, fstop=2.0)
    elif i == 4:  # Officer Dan jumped forty times
        hide_all_but(['cop'])
        place(cop, 0.5, 0.8, math.radians(-5)); stand(cop, t, 'grin', arms=((0.2, 0.8), (0.2, 0.8))); hops(cop, t, 0.38, 1.1)
        aim(push(t, t0, t1, (-1.5, 10.0, 2.0), (-1.2, 9.0, 2.4)), (0.5, 0.8, 4.4), lens=24, fstop=2.8)
    elif i == 5:  # at his own wedding.
        hide_all_but(['cop', 'mom'])
        place(cop, 0.5, 0.8, math.radians(-15)); stand(cop, t, 'grin', arms=((0.4, 0.9), (0.4, 0.9))); hops(cop, t, 0.38, 0.9)
        place(mom, 3.2, 0.2, math.radians(20)); stand(mom, t, 'happy', arms=((1.0, 0.3), (1.0, 0.3)))
        close_up(cop, t, t0, t1, side=1.0, dist=(8.0, 7.2), up=-0.2, lens=26)
    elif i == 6:  # Mom jumps every Sunday.
        hide_all_but(['mom'])
        place(mom, 0.5, 0.8, math.radians(-8)); stand(mom, t, 'shock', arms=UP); hops(mom, t, 0.45, 1.0)
        aim(push(t, t0, t1, (2.0, 9.5, 2.0), (1.6, 8.6, 2.4)), (0.5, 0.8, 4.4), lens=24, fstop=2.8)
    elif i == 7:  # That's when Grandma calls Aunt Linda.
        hide_all_but(['gma'])
        place(gma, 0.5, 0.8, math.radians(-8)); stand(gma, t, 'smug', arms=((0, 0.06), (2.6, -0.1)), head=(0.05 * math.sin(t * 5), 0.15))
        close_up(gma, t, t0, t1, side=1.0, dist=(6.4, 5.4), lens=30)
    elif i == 8:  # Me? I never jumped.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-4)); stand(kid, t, 'flat', head=(0.05, 0))
        close_up(kid, t, t0, t1, side=-0.6, dist=(5.4, 4.6), lens=34)
    elif i == 9:  # Not once in eleven years.
        hide_all_but(['kid', 'price', 'mom'])
        place(kid, 0.5, 1.6, math.radians(-4)); stand(kid, t, 'flat')
        place(price, -3.6, -2.0, math.radians(15)); stand(price, t, 'flat', arms=UP); hops(price, t, 0.42, 1.2)
        place(mom, 4.4, -2.4, math.radians(-15)); stand(mom, t, 'shock', arms=UP); hops(mom, t, 0.45, 1.0, 0.2)
        aim(push(t, t0, t1, (0.5, 15.0, 3.2), (0.5, 13.6, 3.4)), (0.5, -0.5, 3.4), lens=22, fstop=3.5)
    elif i == 10:  # Nobody talked about me.
        hide_all_but(['kid'])
        walk(kid, t, 5.0, 0.8, 0.0, 0.8, t0 - 0.4, t0 + 2.2, 'flat'); cx = kid.root.location.x
        aim(push(t, t0, t1, (cx - 6.5, 9.0, 6.0), (cx - 5.5, 8.0, 5.6)), (cx, 0.8, 2.2), lens=22, fstop=4.0)
    elif i == 11:  # I was the quiet kid.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(10)); stand(kid, t, 'sad', head=(0.15, 0))
        close_up(kid, t, t0, t1, side=1.0, dist=(5.4, 4.4), lens=34)
    elif i == 12:  # Then on Monday, I jumped.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-6)); jt = w(61) - 0.05; a = 1.0 if t > jt else 0.0
        stand(kid, t, 'shock' if t > jt else 'flat', arms=((0.2, 0.9 * a), (0.2, 0.9 * a))); hop(kid, t, jt, 2.4, 0.55)
        aim(push(t, t0, t1, (0.5, 8.5, 2.6), (0.5, 7.6, 2.8)), (0.5, 0.8, 3.8), lens=24, fstop=2.8)
    elif i == 13:  # Then again. And again.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(20)); stand(kid, t, 'shock', arms=UP)
        hop(kid, t, w(63) - 0.05, 2.0, 0.5); hop(kid, t, w(65) - 0.05, 2.0, 0.5)
        aim(push(t, t0, t1, (-3.0, 7.5, 1.0), (-2.6, 6.8, 1.2)), (0.5, 0.8, 4.0), lens=22, fstop=3.5)
    elif i == 14:  # Two hundred jumps a day.
        hide_all_but(['kid'])
        walk(kid, t, -3.0, 0.8, 3.0, 0.8, t0 - 0.4, t0 + 2.8, 'squint'); hops(kid, t, 0.45, 1.4); cx = kid.root.location.x
        aim(push(t, t0, t1, (cx + 6.5, 6.5, 3.4), (cx + 5.6, 5.8, 3.4)), (cx, 0.8, 3.4), lens=24, fstop=2.8)
    elif i == 15:  # Someone was talking about me nonstop.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-8)); stand(kid, t, 'squint', arms=UP); hops(kid, t, 0.45, 0.5)
        close_up(kid, t, t0, t1, side=0.8, dist=(6.6, 5.8), lens=28)
    elif i == 16:  # And I knew who.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(8)); stand(kid, t, 'angry', head=(-0.05, 0))
        close_up(kid, t, t0, t1, side=-0.4, dist=(5.0, 4.2), lens=38, fstop=1.3)
    elif i == 17:  # The kids at school.
        hide_all_but(['teen'])
        place(teen, 0.5, 0.8, math.radians(-10)); stand(teen, t, 'grin', head=(0.0, 0.25))
        close_up(teen, t, t0, t1, side=1.0, dist=(6.0, 5.2), lens=30)
    elif i == 18:  # They whisper. They point.
        hide_all_but(['teen', 'kid'])
        place(teen, 2.4, -1.5, math.radians(-30)); u = ramp(t, w(87), 0.25)
        stand(teen, t, 'grin', arms=((0, 0.06), (1.6 * u, 0.0)), head=(0, 0.3 * (1 - u)))
        place(kid, -2.0, 2.0, math.radians(40)); stand(kid, t, 'sad', arms=UP); hops(kid, t, 0.45, 0.8)
        aim(push(t, t0, t1, (0.0, 11.0, 3.6), (0.0, 9.8, 3.6)), (0.2, 0.0, 3.4), lens=24, fstop=3.0)
    elif i == 19:  # So I stopped going outside.
        hide_all_but(['kid'])
        walk(kid, t, 0.0, -6.0, 0.0, -24.0, t0 - 0.6, t0 + 4.4, 'sad'); hops(kid, t, 0.45, 0.6)
        aim(push(t, t0, t1, (2.0, 4.0, 4.0), (1.6, 2.5, 4.0)), (0.0, -14.0, 3.4), lens=26, fstop=4.0)
    elif i == 20:  # I quit soccer.
        hide_all_but(['kid'])
        place(kid, 0.0, -27.5, math.radians(-10)); stand(kid, t, 'sad', head=(0.25, 0))
        close_up(kid, t, t0, t1, side=0.8, dist=(5.4, 4.6), lens=34)
    elif i == 21:  # I quit the school play.
        hide_all_but(['kid'])
        place(kid, 0.0, -27.5, math.radians(15)); stand(kid, t, 'sad', head=(0.35, -0.2))
        aim(push(t, t0, t1, (-2.6, -20.5, 1.2), (-2.2, -21.5, 1.4)), (0.0, -27.5, 3.0), lens=26, fstop=2.4)
    elif i == 22:  # Then Grandma came over.
        hide_all_but(['gma', 'kid'])
        walk(gma, t, 0.0, -4.0, 0.0, -21.0, t0 - 0.4, t0 + 4.0, 'happy')
        place(kid, 0.0, -27.5, 0.0); stand(kid, t, 'flat')
        aim(push(t, t0, t1, (3.0, -0.5, 4.6), (2.6, -2.5, 4.4)), (0.0, -14.0, 3.4), lens=24, fstop=4.0)
    elif i == 23:  # The whole time she was here, I didn't jump once.
        hide_all_but(['gma', 'kid'])
        place(gma, -1.3, -25.0, math.radians(-30)); talk(gma, t, 'happy')
        place(kid, 1.3, -25.4, math.radians(25)); stand(kid, t, 'flat' if t < w(113) else 'shock', head=(0, -0.3 + 0.3 * k))
        aim(push(t, t0, t1, (0.0, -17.5, 3.4), (0.0, -18.6, 3.4)), (0.0, -25.2, 3.2), lens=26, fstop=2.4)
    elif i == 24:  # The second she left,
        hide_all_but(['gma', 'kid'])
        walk(gma, t, -1.3, -23.0, -1.3, -12.0, t0 - 0.2, t0 + 3.0, 'happy'); gma.root.rotation_euler.z = 0.0
        place(kid, 1.3, -25.4, math.radians(10)); stand(kid, t, 'flat', arms=((0, 0.06), (0.4, 0.8)))
        aim(push(t, t0, t1, (2.4, -9.5, 3.4), (2.0, -10.5, 3.4)), (0.0, -20.0, 3.0), lens=26, fstop=3.0)
    elif i == 25:  # I jumped again.
        hide_all_but(['kid'])
        place(kid, 1.3, -25.4, math.radians(-10)); jt = w(121) - 0.05
        stand(kid, t, 'shock' if t > jt else 'flat', arms=UP if t > jt else ((0, 0.06), (0, 0.06))); hop(kid, t, jt, 2.4, 0.55)
        aim(push(t, t0, t1, (2.4, -18.5, 1.4), (2.2, -19.4, 1.6)), (1.3, -25.4, 3.8), lens=22, fstop=3.0)
    elif i == 26:  # So I followed her.
        hide_all_but(['gma', 'kid'])
        walk(gma, t, -4.0, 0.4, -14.0, 0.4, t0 - 0.4, t0 + 3.6, 'happy'); walk(kid, t, 3.0, 0.4, -5.0, 0.4, t0 - 0.4, t0 + 3.6, 'squint')
        cx = kid.root.location.x
        aim(push(t, t0, t1, (cx + 7.5, 3.2, 3.8), (cx + 6.8, 3.0, 3.8)), (cx - 6.0, 0.4, 3.0), lens=26, fstop=4.0)
    elif i == 27:  # She stopped at Mr. Price.
        hide_all_but(['gma', 'price'])
        place(gma, -1.4, 0.8, math.radians(-50)); talk(gma, t, 'happy')
        place(price, 1.6, 0.6, math.radians(50)); stand(price, t, 'smile', head=(0.05, 0))
        aim(push(t, t0, t1, (0.0, 9.5, 3.8), (0.0, 8.4, 3.8)), (0.1, 0.7, 3.8), lens=24, fstop=2.8)
    elif i == 28:  # Then Officer Dan.
        hide_all_but(['gma', 'cop'])
        place(gma, -1.4, 0.8, math.radians(-50)); talk(gma, t, 'happy')
        place(cop, 1.6, 0.6, math.radians(50)); stand(cop, t, 'grin', head=(0.05, 0))
        aim(push(t, t0, t1, (-2.0, 8.5, 3.4), (-1.6, 7.6, 3.6)), (0.1, 0.7, 3.8), lens=24, fstop=2.8)
    elif i == 29:  # Then a total stranger.
        hide_all_but(['gma', 'teen'])
        place(gma, -1.4, 0.8, math.radians(-50)); talk(gma, t, 'happy')
        place(teen, 1.5, 0.6, math.radians(50)); stand(teen, t, 'shock', head=(0.1, 0))
        aim(push(t, t0, t1, (2.0, 8.5, 3.2), (1.6, 7.6, 3.4)), (0.1, 0.7, 3.4), lens=24, fstop=2.8)
    elif i == 30:  # My grandson scored a goal.
        hide_all_but(['gma'])
        place(gma, 0.5, 0.8, math.radians(-12)); u = pulse(t, w(141), t1 + 1, 0.25)
        stand(gma, t, 'happy', arms=((2.6 * u, 0.5), (2.6 * u, 0.5)), head=(-0.1 * u, 0))
        close_up(gma, t, t0, t1, side=0.8, dist=(6.0, 5.2), lens=30)
    elif i == 31:  # My grandson reads big books.
        hide_all_but(['gma'])
        place(gma, 0.5, 0.8, math.radians(10)); u = ramp(t, w(147), 0.3)
        stand(gma, t, 'grin', arms=((1.3, 0.2 + 0.5 * u), (1.3, 0.2 + 0.5 * u)))
        close_up(gma, t, t0, t1, side=-1.0, dist=(6.2, 5.4), lens=30)
    elif i == 32:  # My grandson is the kindest boy in town.
        hide_all_but(['gma'])
        place(gma, 0.5, 0.8, math.radians(-4)); stand(gma, t, 'happy', arms=((1.8, -0.1), (1.8, -0.1)), head=(-0.1, 0.1 * math.sin(t * 3)))
        close_up(gma, t, t0, t1, side=0.2, dist=(5.4, 4.4), lens=36, fstop=1.3)
    elif i == 33:  # Every time she said my name, I jumped.
        hide_all_but(['gma', 'teen', 'kid'])
        place(gma, -1.4, 0.8, math.radians(-50)); talk(gma, t, 'happy')
        place(teen, 1.5, 0.6, math.radians(50)); stand(teen, t, 'smile')
        place(kid, -4.8, -3.0, math.radians(20)); stand(kid, t, 'shock', arms=UP); hops(kid, t, 0.4, 1.6)
        aim(push(t, t0, t1, (3.5, 10.5, 3.6), (3.0, 9.4, 3.6)), (-1.6, -0.8, 3.2), lens=24, fstop=5.6)
    elif i == 34:  # Grandma hasn't left her house in two years.
        hide_all_but(['gma'])
        place(gma, 0.5, 0.8, math.radians(-8)); stand(gma, t, 'flat', head=(0.15, 0))
        close_up(gma, t, t0, t1, side=-0.8, dist=(5.8, 4.8), lens=34)
    elif i == 35:  # She's too shy.
        hide_all_but(['gma'])
        place(gma, 0.5, 0.8, math.radians(15)); stand(gma, t, 'squint', arms=((1.4, -0.15), (1.4, -0.15)), head=(0.3, 0.2))
        close_up(gma, t, t0, t1, side=1.2, dist=(5.4, 4.6), lens=34)
    elif i == 36:  # But she went out every day.
        hide_all_but(['gma'])
        walk(gma, t, 6.0, 0.8, -1.0, 0.8, t0 - 0.6, t0 + 3.0, 'happy'); cx = gma.root.location.x
        aim(push(t, t0, t1, (cx - 6.5, 6.0, 2.6), (cx - 5.6, 5.4, 2.8)), (cx, 0.8, 3.2), lens=24, fstop=2.4)
    elif i == 37:  # Just to talk about me.
        hide_all_but(['kid'])
        place(kid, 0.5, 0.8, math.radians(-4)); stand(kid, t, 'sad' if t < w(185) else 'smile', head=(0.1 * (1 - k), 0))
        close_up(kid, t, t0, t1, side=0.3, dist=(5.0, 4.0), lens=38, fstop=1.2)
    elif i == 38:  # So now I talk about Grandma.
        hide_all_but(['kid', 'price'])
        place(kid, -1.4, 1.2, math.radians(-50)); g = math.sin(t * 6) * 0.35
        stand(kid, t, 'grin', arms=((0.9 + g, 0.35), (0.9 - g, 0.35)), head=(-0.15, 0))
        place(price, 1.6, 0.6, math.radians(50)); stand(price, t, 'smile', head=(0.25, 0)); hop(price, t, w(191), 0.8, 0.4)
        aim(push(t, t0, t1, (-0.6, 9.0, 3.2), (-0.4, 8.0, 3.2)), (0.1, 0.8, 3.4), lens=24, fstop=2.8)
    elif i == 39:  # To everyone.
        hide_all_but(['kid', 'cop', 'teen', 'mom'])
        place(kid, 0.5, 2.6, math.radians(180)); g = math.sin(t * 7) * 0.4; stand(kid, t, 'grin', arms=((1.0 + g, 0.5), (1.0 - g, 0.5)))
        for c, x, yw in ((cop, -2.6, 20), (teen, 0.6, 0), (mom, 3.6, -20)):
            place(c, x, -2.4, math.radians(yw)); stand(c, t, 'happy')
        aim(push(t, t0, t1, (6.0, 8.0, 5.0), (5.2, 7.2, 4.8)), (0.5, 0.0, 3.2), lens=22, fstop=3.5)
    elif i == 40:  # And somewhere across town,
        hide_all_but(['gma'])
        place(gma, -46.0, -12.0, 0.0); stand(gma, t, 'happy')
        aim(push(t, t0, t1, (-10.0, 30.0, 26.0), (-16.0, 28.0, 24.0)), (-40.0, -12.0, 4.0), lens=26, fstop=8.0)
    elif i == 41:  # a little old lady is jumping.
        hide_all_but(['gma'])
        place(gma, -46.0, -12.0, math.radians(-10)); jt = w(204) - 0.05; a = hopk(t, jt, 0.55)
        stand(gma, t, 'grin', arms=((0.2, 0.3 + 0.8 * a), (0.2, 0.3 + 0.8 * a))); hop(gma, t, jt, 2.6, 0.55)
        aim(push(t, t0, t1, (-44.0, -3.0, 2.0), (-44.4, -4.0, 2.2)), (-46.0, -12.0, 4.6), lens=24, fstop=2.8)
    else:         # In this town, she jumps the highest.
        hide_all_but(['gma'])
        place(gma, -46.0, -12.0, math.radians(-10)); jt = w(209) - 0.15; a = hopk(t, jt, 1.0)
        stand(gma, t, 'grin', arms=((0.2, 0.3 + 1.0 * a), (0.2, 0.3 + 1.0 * a))); hop(gma, t, jt, 7.0, 1.0); hops(gma, t, 0.5, 0.3) if t < jt else None
        z = gma.root.location.z
        aim(push(t, t0, t1, (-43.0, -2.0, 2.4), (-42.0, 2.0, 5.0)), (-46.0, -12.0, 3.6 + z * 0.7), lens=24, fstop=4.0)
