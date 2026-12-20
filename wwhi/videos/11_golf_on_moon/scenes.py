"""WWHI 11: What if you hit a golf ball on the Moon?
Facts: Alan Shepard, Apollo 14, Feb 1971, hit two golf balls one-handed with a 6-iron head on a sample scoop handle and
joked they went 'miles and miles and miles'. 2021 analysis by imaging specialist Andy Saunders (USGA): ~24 yards and ~40 yards.
Moon gravity is 1/6 of Earth's, no air: a ~70 m/s drive at a high launch angle could travel kilometres with ~1 minute hang time.
Look: grey lunar surface, blue Earth, Max in a helmet."""
import math, random
from toon import *
from props import *
from max2d import draw_max, swing_angle

GROUND = 1240


def build(ctx):
    T = ctx.T
    t_1971 = T('In 1971'); t_said = T('and said the ball'); t_didnt = T("It didn't."); t_2021 = T('In 2021'); t_expert = T('an expert')
    t_first = T('The first went'); t_second = T('The second'); t_why = T('Why so short?'); t_stiff = T('A stiff'); t_pro = T('But a pro')
    t_sixth = T('With a sixth'); t_km = T('the ball could fly'); t_hang = T('and hang'); t_follow = T('Follow for'); END = ctx.total

    def mx(c, x, y, s, pose, t, **kw): draw_max(c, x, y, s, pose, t, helmet=True, tg=t, **kw)

    def bg(c, t, earth_=(820, 380, 110), pan=0):
        moon_sky(c, t, earth=earth_); moon_ground(c, GROUND, off=pan)

    def club_from_max(c, x, y, s, t):
        a = swing_angle(t)
        hx, hy = x + math.cos(a) * 200 * s, y + (-392 + math.sin(a) * 200) * s
        ex, ey = hx + math.cos(a) * 300 * s, hy + math.sin(a) * 300 * s
        line(c, [(hx, hy), (ex, ey)], 12 * s, '#c0c7d1')
        rrect(c, ex - 30 * s, ey - 14 * s, 60 * s, 28 * s, 8, '#8d99ae', lw=4, cel=False)

    def pro_swing(c, x, y, s, t):
        mx(c, x, y, s, 'swing', t)
        club_from_max(c, x, y, s, t)

    def s_open(c, lt, t):
        bg(c, t, pan=lt * 40)
        pro_swing(c, 380, GROUND + 100, 0.9, 0.95 + lt)
        k = clamp((lt - 0.2) / 1.2)
        if k > 0: golf_ball(c, lerp(520, 1100, k), GROUND + 60 - 900 * 4 * k * (1 - k) * 0.8, 14)
        else: golf_ball(c, 520, GROUND + 60)

    def s_tee(c, lt, t):
        bg(c, t, earth_=(760, 520, 170))
        with cam(c, 2.4, W / 2, GROUND + 20):
            tee(c, W / 2, GROUND + 40, 1.0); golf_ball(c, W / 2, GROUND + 6, 18)

    def s_1971(c, lt, t):
        bg(c, t, earth_=(260, 380, 110))
        lander(c, 700, GROUND + 70, 1.0)
        calendar(c, 300, 760, 0.8, 'APOLLO 14', '1971', head='#4361ee')

    def s_shepard(c, lt, t):
        bg(c, t)
        astronaut(c, 420, GROUND + 140, 2.3, seed=33)
        sw = math.sin(lt * 3) * 25
        golf_club(c, 470, GROUND - 160, 1.0, rot=sw)
        golf_ball(c, 560, GROUND + 120)
        label_pill(c, 'ALAN SHEPARD', W / 2, 420, 60, '#ffd400')

    def s_miles(c, lt, t):
        bg(c, t, pan=lt * 120)
        k = clamp(lt / 1.6)
        pts = [(lerp(120, 1500, u / 30), GROUND - 900 * 4 * (u / 30) * (1 - u / 30) * 0.7) for u in range(int(k * 30) + 1)]
        if len(pts) > 1: line(c, pts, 6, '#ffffff', 0.6)
        golf_ball(c, *pts[-1], 14)
        label_pill(c, '"MILES AND MILES"', W / 2, 420, 58, '#ffd400')

    def s_doubt(c, lt, t):
        bg(c, t)
        mx(c, W / 2, GROUND + 100, 0.95, 'think', t)
        text(c, '?', 780, 560, 200, '#ffd400', lw=16)

    def s_nope(c, lt, t):
        bg(c, t)
        k = back(clamp(lt / 0.3))
        with at(c, W / 2, 760, rot=-10, s=max(0.05, k)):
            rrect(c, -280, -90, 560, 180, 26, '#ff5964', lw=8); text(c, "IT DIDN'T", 0, 0, 110, '#ffffff', ink=False)

    def s_2021(c, lt, t):
        vgrad(c, '#1d2a6b', '#0a1240')
        calendar(c, W / 2, 720, 1.2 * back(clamp(lt / 0.35)) + 0.01, 'YEAR', '2021', head='#06d6a0')

    def s_photo(c, lt, t):
        vgrad(c, '#2b2d42', '#4a4e69')
        photo(c, W / 2, 760, 760, 560, rot=-3)
        k = ease(clamp(lt / 2.4))
        magnifier(c, lerp(320, 700, k), lerp(640, 860, k), 110)

    def s_dist(n, crater_=False):
        def f(c, lt, t):
            bg(c, t)
            x0 = 200; px_per_yd = 16
            if crater_: crater(c, x0 + n * px_per_yd, GROUND + 70, 120)
            k = ease_out(clamp(lt / 1.0))
            bx = x0 + n * px_per_yd * k; by = GROUND + 40 - 220 * 4 * k * (1 - k)
            golf_ball(c, bx, by, 16)
            ry = GROUND - 260
            line(c, [(x0, ry), (x0 + n * px_per_yd, ry)], 10, '#ffd400')
            for xx in (x0, x0 + n * px_per_yd):
                line(c, [(xx, ry - 30), (xx, ry + 30)], 10, '#ffd400'); line(c, [(xx, ry + 30), (xx, GROUND + 40)], 4, '#ffd400', 0.5)
            label_pill(c, f'{n} YARDS', W / 2, 430, 80, '#ffd400')
            astronaut(c, 140, GROUND + 140, 1.4, seed=33)
        return f

    def s_why(c, lt, t):
        bg(c, t)
        mx(c, W / 2, GROUND + 100, 0.95, 'shrug', t)

    def s_stiff(c, lt, t):
        bg(c, t)
        astronaut(c, W / 2, GROUND + 160, 2.6, seed=33)
        golf_club(c, W / 2 + 60, GROUND - 200, 1.1, rot=10 + math.sin(t * 2) * 6)
        label_pill(c, 'STIFF SUIT', W / 2, 400, 60, '#ff5964', '#ffffff')
        label_pill(c, 'ONE HAND', W / 2, 520, 60, '#ff5964', '#ffffff')

    def s_pro(c, lt, t):
        bg(c, t, pan=lt * 30)
        pro_swing(c, W / 2 - 60, GROUND + 100, 1.0, lt * 1.1)
        golf_ball(c, W / 2 + 40, GROUND + 70)
        label_pill(c, 'TWO HANDS', W / 2, 400, 60, '#06d6a0', '#ffffff')

    def s_sixth(c, lt, t):
        bg(c, t, pan=lt * 60)
        k = clamp(lt / 2.2)
        golf_ball(c, lerp(200, 900, k), lerp(GROUND - 60, 500, k), 16)
        label_pill(c, '1/6 GRAVITY', W / 2, 380, 60, '#8e7dff', '#ffffff')
        label_pill(c, 'NO AIR', W / 2, 500, 60, '#8e7dff', '#ffffff')

    def s_km(c, lt, t):
        moon_sky(c, t, earth=(900, 300, 90))
        moon_ground(c, 1250, off=lt * 200, far=True)
        k = clamp(lt / 2.2)
        pts = [(lerp(80, 1000, u / 40), 1250 - 1000 * 4 * (u / 40) * (1 - u / 40)) for u in range(int(k * 40) + 1)]
        if len(pts) > 1: line(c, pts, 6, '#ffffff', 0.7)
        golf_ball(c, *pts[-1], 14)
        for i, km in enumerate((1, 2, 3)):
            x = lerp(80, 1000, km / 3.2)
            line(c, [(x, 1250), (x, 1200)], 8, '#ffd400'); text(c, f'{km} km', x, 1160, 48, '#ffd400', lw=6)

    def s_hang(c, lt, t):
        moon_sky(c, t, earth=(260, 380, 110))
        moon_ground(c, GROUND)
        golf_ball(c, W / 2 + math.sin(t) * 20, 620 + math.sin(t * 0.7) * 10, 22)
        v = min(60, 60 * ease_out(lt / 1.8))
        stopwatch(c, W / 2, 1030, 190, f'{int(v)} s', hand=v / 60)

    def s_end(c, lt, t):
        bg(c, t)
        with at(c, 820, GROUND + 60):
            limb(c, [(0, 0), (0, -340)], 10, '#d8dde8', lw=4)
            poly(c, [(0, -340), (150, -300), (0, -260)], '#ff5964', lw=5)
        crater(c, 820, GROUND + 70, 40)
        mx(c, 380, GROUND + 100, 0.95, 'cheer', t)

    S = [(0.0, 1.4, s_open), (1.4, t_1971, s_tee), (t_1971, t_1971 + 1.9, s_1971), (t_1971 + 1.9, t_said, s_shepard), (t_said, t_said + 1.8, s_miles),
         (t_said + 1.8, t_didnt, s_doubt), (t_didnt, t_2021, s_nope), (t_2021, t_expert, s_2021), (t_expert, t_first, s_photo),
         (t_first, t_second, s_dist(24, True)), (t_second, t_why, s_dist(40)), (t_why, t_stiff, s_why), (t_stiff, t_pro, s_stiff),
         (t_pro, t_sixth, s_pro), (t_sixth, t_km, s_sixth), (t_km, t_hang, s_km), (t_hang, t_follow, s_hang), (t_follow, END, s_end)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "impact", "t": 0.35}, {"kind": "flyby", "t": 0.4}, {"kind": "whistle", "t": T('and said the ball')},
            {"kind": "fail", "t": T("It didn't.")}, {"kind": "pop", "t": T('The first went')}, {"kind": "pop", "t": T('The second')},
            {"kind": "impact", "t": T('But a pro') + 0.9}, {"kind": "riser", "t": T('the ball could fly')}, {"kind": "sparkle", "t": T('and hang')}]
