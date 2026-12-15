"""WWHI 07: What if you played football on the Moon? (cartoon, before/after test)
Facts: Moon gravity = 1/6 of Earth's (1.62 vs 9.81 m/s^2). No air -> no drag, no swerve (Magnus effect needs air),
no sound. A 25-30 m/s kick with no drag at 1/6 g travels ~400-550 m. Alan Shepard hit two golf balls on Apollo 14, Feb 1971.
ctx.v2 switches on the upgraded look (opener, parallax, dust, squash, lip-sync)."""
import math, random
from toon import *
from props import *
from max2d import draw_max

GROUND = 1240


def build(ctx):
    T = ctx.T; V2 = getattr(ctx, 'v2', False)
    t_grav = T("The Moon's gravity"); t_so = T('So a normal'); t_fly = T('It would fly'); t_out = T('right out of')
    t_keep = T('Keepers could'); t_forget = T('And forget'); t_noair = T('With no air'); t_score = T('Score a goal?')
    t_roar = T("There's no roar"); t_sound = T("Sound can't travel"); t_silent = T('so the stadium'); t_sport = T('And sport')
    t_1971 = T('In 1971'); t_golf = T('hit two golf'); END = ctx.total

    def mx(c, x, y, s, pose, t, **kw):  # Max on the Moon: helmet always, talks in v2
        draw_max(c, x, y, s, pose, t, helmet=True, talk=V2, tg=t, **kw)

    def dust(c, x, y, k, n=9, seed=1):
        if not V2 or k <= 0 or k >= 1: return
        r = random.Random(seed)
        for i in range(n):
            a = r.uniform(math.pi * 1.05, math.pi * 1.95); d = 30 + 160 * ease_out(k) * r.uniform(0.5, 1.2)
            circle(c, x + math.cos(a) * d, y + math.sin(a) * d * 0.5, 14 + 22 * k, '#c9ced8', ink=False, cel=False, a=0.8 * (1 - k))

    def scene_bg(c, t, pan=0.0, earth=(820, 420, 120)):
        moon_sky(c, t, earth=earth)
        moon_ground(c, GROUND, off=pan if V2 else 0.0)

    def fg_rocks(c, pan):
        if not V2: return
        r = random.Random(9)
        for i in range(4):
            x = (r.uniform(0, W + 600) - pan * 2.2) % (W + 600) - 300
            oval(c, x, 1800, 160, 70, '#6f7584', lw=6)

    # ---------------------------------------------------------------- opener
    def s_open_v1(c, lt, t):  # setup shot
        scene_bg(c, t)
        football(c, 620, GROUND + 30, 46)
        mx(c, 400, GROUND + 90, 0.95, 'stand', t)

    def s_open_v2(c, lt, t):  # the ball smashes toward camera
        scene_bg(c, t, pan=lt * 200)
        speed_lines(c, t, 26, '#ffffff', 0.5, 200, 1500, speed=3000)
        mx(c, 360, GROUND + 90, 0.8, 'kick', 0.62 + lt * 0.2)
        k = clamp((lt % 1.3) / 0.75) ** 1.4
        football(c, lerp(560, W / 2, k), lerp(1050, 760, k), lerp(40, 470, k), rot=t * 900)
        dust(c, 420, GROUND + 90, clamp(lt / 0.7), seed=2)

    def s_stadium(c, lt, t):
        moon_sky(c, t, earth=(840, 300, 100))
        moon_stadium(c, GROUND - 20, t, cheer=0.4)
        moon_ground(c, GROUND, off=lt * 80 if V2 else 0, far=False)
        goal(c, W / 2, GROUND + 160, 0.9)
        mx(c, 300, GROUND + 330, 0.75, 'point', t, flip=False)

    def s_gravity(c, lt, t):
        rgrad(c, W / 2, 800, 1100, '#1a2160', '#04061a'); stars(c, 120, seed=5, t=t)
        earth(c, 300, 760, 210, rot=t * 10, t=t)
        circle(c, 820, 800, 120, '#c9ced8', lw=7); crater(c, 790, 770, 30); crater(c, 850, 840, 22)
        k = back(clamp((lt - 0.3) / 0.35))
        text(c, '1g', 300, 1060, 80, '#ffffff')
        if lt > 0.3:
            with at(c, 820, 1010, s=max(0.05, k)):
                text(c, '1/6', 0, 0, 110, '#ffd400', lw=12)

    def s_bounce(c, lt, t):
        scene_bg(c, t, pan=lt * 60)
        h = abs(math.sin(lt * 1.9)) * 360  # slow floaty hop
        mx(c, W / 2, GROUND + 90 - h, 0.9, 'jump' if h > 40 else 'stand', 0.4, expr='wow')
        land = 1 - min(1, h / 60)
        dust(c, W / 2, GROUND + 90, land if h < 60 else 0, seed=4)
        fg_rocks(c, lt * 60)

    def s_earth_kick(c, lt, t):  # Earth pitch: kick lands at halfway
        sky(c, '#5ab8ff', '#dff4ff')
        c.drawRect(skia.Rect(0, 1150, W, H), paint('#5cb85c'))
        for i in range(0, W, 160): c.drawRect(skia.Rect(i, 1150, i + 80, H), paint('#52a852'))
        line(c, [(0, 1150), (W, 1150)], 5)
        line(c, [(W * 0.78, 1150), (W * 0.78, 1250)], 8, '#ffffff')
        text(c, 'HALFWAY', W * 0.78, 1110, 40, '#ffffff', lw=6)
        k = clamp(lt / 1.2); x = lerp(120, W * 0.78, k); y = 1150 - 520 * 4 * k * (1 - k)
        p = [(lerp(120, W * 0.78, u / 20), 1150 - 520 * 4 * (u / 20) * (1 - u / 20)) for u in range(0, int(k * 20) + 1)]
        if len(p) > 1: line(c, p, 6, '#ffffff', 0.7)
        football(c, x, y - 30, 32, rot=t * 600)
        label_pill(c, 'EARTH', W / 2, 420, 64, '#06d6a0', '#ffffff')

    def s_moon_kick(c, lt, t):
        scene_bg(c, t, pan=lt * 120)
        mx(c, 330, GROUND + 90, 0.95, 'kick', 0.45 + lt * 0.35)
        k = clamp((lt - 0.2) / 1.2)
        if k > 0:
            x = lerp(470, 1300, k); y = GROUND - 1300 * 4 * k * (1 - k) * 0.6
            football(c, x, y, 34, rot=t * 700, squash=0.25 * max(0, 1 - k * 8) if V2 else 0)
        else:
            football(c, 480, GROUND + 40, 34)
        dust(c, 420, GROUND + 90, clamp((lt - 0.2) / 0.6), seed=3)
        label_pill(c, 'MOON', W / 2, 420, 64, '#8e7dff', '#ffffff')
        fg_rocks(c, lt * 120)

    def s_over_stadium(c, lt, t):
        moon_sky(c, t, earth=(220, 300, 90))
        moon_stadium(c, GROUND + 60, t, cheer=0.8)
        moon_ground(c, GROUND + 60, far=False)
        k = clamp(lt / 1.6)
        football(c, lerp(120, 1000, k), lerp(900, 380, k), 30, rot=t * 500)
        if V2: line(c, [(lerp(120, 1000, max(0, k - 0.25)), lerp(900, 380, max(0, k - 0.25))), (lerp(120, 1000, k), lerp(900, 380, k))], 8, '#ffffff', 0.5)
        big_number(c, f'{int(80 + 420 * ease(k))} m', W / 2, 600, 120, '#ffd400')

    def s_far(c, lt, t):
        scene_bg(c, t, pan=lt * 260, earth=(260, 360, 110))
        lander(c, 760 - (lt * 260 * 0.5 if V2 else 0), GROUND + 60, 0.8)
        flag(c, 280 - (lt * 260 * 0.5 if V2 else 0), GROUND + 80, 0.8)
        k = clamp(lt / 1.5)
        football(c, lerp(W / 2, W / 2 + 60, k), lerp(700, 640, k), lerp(26, 10, k), rot=t * 500)
        fg_rocks(c, lt * 260)

    def s_keeper(c, lt, t):
        scene_bg(c, t, earth=(860, 300, 90))
        goal(c, W / 2, GROUND + 140, 1.3)
        h = ease_out(clamp(lt / 1.0)) * (1 - ease_in(clamp((lt - 1.4) / 0.9)))
        astronaut(c, W / 2, GROUND + 120 - h * 620, 1.9, seed=12, arms_up=1.0)
        if V2: dust(c, W / 2, GROUND + 130, clamp(lt / 0.5), seed=6)
        # ruler
        rrect(c, 900, 560, 60, 700, 12, '#ffd166', lw=5, cel=False)
        for i in range(8): line(c, [(900, 560 + i * 100), (930, 560 + i * 100)], 4)
        label_pill(c, '×6 HIGHER', W / 2, 420, 60, '#ffd400')

    def freekick(curved):
        def f(c, lt, t):
            vgrad(c, '#9aa0ad', '#7d8392')
            for i in range(0, H, 140): c.drawRect(skia.Rect(0, i, W, i + 70), paint('#ffffff', 0.04))
            # top-down: ball bottom, wall middle, goal top
            goal_y = 380
            limb(c, [(300, goal_y), (300, goal_y - 80), (780, goal_y - 80), (780, goal_y)], 20, '#ffffff', lw=6)
            for i in range(5):
                x = 430 + i * 52
                circle(c, x, 860, 30, '#ef476f', lw=5); c.drawCircle(x, 860, 22, paint('#bfe8ff', 0.6))
            k = clamp(lt / 1.3)
            pts = []
            for u in range(0, 41):
                q = u / 40
                if q > k: break
                if curved: x = 520 - 330 * math.sin(q * math.pi) * 0.9 + 230 * q
                else: x = 520 + 0 * q
                y = lerp(1300, goal_y + 40, q) if curved else lerp(1300, 880, q)
                pts.append((x, y))
            if len(pts) > 1: line(c, pts, 8, '#ffffff', 0.85)
            bx, by = pts[-1] if pts else (520, 1300)
            football(c, bx, by, 30, rot=t * 500)
            if not curved and k >= 0.99:
                line(c, [(440, 1000), (600, 1160)], 24, '#ff5964'); line(c, [(600, 1000), (440, 1160)], 24, '#ff5964')
            label_pill(c, 'EARTH: IT BENDS' if curved else 'MOON: DEAD STRAIGHT', W / 2, 260, 50, '#06d6a0' if curved else '#ff5964', '#ffffff')
        return f

    def s_goal(c, lt, t):
        scene_bg(c, t, earth=(200, 320, 90))
        goal(c, W / 2, GROUND + 100, 1.4)
        k = clamp(lt / 0.5)
        football(c, lerp(W / 2 - 300, W / 2 + 120, k), lerp(1500, GROUND - 160, k), lerp(70, 40, k), rot=t * 800,
                 squash=(0.3 if V2 and 0.95 < k < 1 else 0))
        if lt > 0.5:
            burst(c, W / 2, 700, 150, 420, 16, '#ffd400', 0.9, rot=t)
            text(c, 'GOAL!', W / 2, 640, 170, '#ffd400', lw=16)

    def s_noroar(c, lt, t):
        moon_sky(c, t, earth=(860, 300, 90))
        moon_stadium(c, GROUND + 60, t, cheer=1.0)
        moon_ground(c, GROUND + 60, far=False)
        mx(c, W / 2, GROUND + 330, 0.85, 'cheer', t)
        with at(c, 860, 600, s=1.0):
            circle(c, 0, 0, 90, '#ff5964', lw=7, cel=False)
            poly(c, [(-40, -25), (-10, -25), (25, -55), (25, 55), (-10, 25), (-40, 25)], '#ffffff', lw=4)
            line(c, [(-60, -60), (60, 60)], 12, '#ffffff')

    def s_waves(c, lt, t):
        moon_sky(c, t, earth=None)
        moon_stadium(c, GROUND + 60, t, cheer=1.0)
        moon_ground(c, GROUND + 60, far=False)
        for i in range(4):
            k = (lt * 0.8 + i * 0.25) % 1
            r_ = 60 + k * 300
            arc(c, W / 2, 900, r_, r_ * 0.6, 200, 140, 10, '#8fdcff', (1 - k) * 0.9 * (1 - clamp(r_ / 260)))
        label_pill(c, 'NO AIR = NO SOUND', W / 2, 420, 54, '#ffd166')

    def s_quiet(c, lt, t):
        scene_bg(c, t, earth=(840, 360, 110))
        mx(c, W / 2, GROUND + 90, 0.95, 'think', t, expr='think')
        text(c, '...', W / 2, 560, 120, '#ffffff', lw=10, a=0.5 + 0.5 * math.sin(t * 4))

    def s_apollo(c, lt, t):
        scene_bg(c, t, pan=lt * 40, earth=(300, 380, 130))
        lander(c, 640, GROUND + 70, 1.1)
        flag(c, 260, GROUND + 90, 0.9)
        label_pill(c, 'APOLLO 14', W / 2, 760, 60, '#ffd166')

    def s_golf(c, lt, t):
        scene_bg(c, t, earth=(840, 320, 100))
        sw = ease(clamp(lt / 0.8)); swing = lerp(-150, 60, sw) if lt < 1.0 else 60
        astronaut(c, 400, GROUND + 120, 2.2, seed=33)
        golf_club(c, 400 + 40, GROUND - 140, 1.0, rot=swing)
        k = clamp((lt - 0.8) / 1.4)
        if k > 0: c.drawCircle(lerp(520, 1000, k), GROUND + 100 - 700 * 4 * k * (1 - k) * 0.7, 12, paint('#ffffff'))
        else: c.drawCircle(500, GROUND + 110, 12, paint('#ffffff'))
        calendar(c, 840, 640, 0.6, 'YEAR', '1971', head='#4361ee')

    def s_end(c, lt, t):
        scene_bg(c, t, earth=(820, 360, 120))
        football(c, 760, GROUND + 50, 46, rot=0)
        mx(c, 400, GROUND + 90, 0.95, 'cheer', t)
        fg_rocks(c, t * 20)

    first = s_open_v2 if V2 else s_open_v1
    TQ = T('What would happen')
    S = [(0.0, TQ, first), (TQ, t_grav, s_stadium), (t_grav, t_grav + 1.4, s_gravity), (t_grav + 1.4, t_so, s_bounce),
         (t_so, t_so + 1.3, s_earth_kick), (t_so + 1.3, t_fly, s_moon_kick), (t_fly, t_out + 0.2, s_over_stadium), (t_out + 0.2, t_keep, s_far),
         (t_keep, t_forget, s_keeper), (t_forget, t_noair, freekick(True)), (t_noair, t_score, freekick(False)), (t_score, t_roar, s_goal),
         (t_roar, t_sound, s_noroar), (t_sound, t_silent, s_waves), (t_silent, t_sport, s_quiet), (t_sport, t_1971, s_apollo),
         (t_1971, t_golf + 1.0, s_golf), (t_golf + 1.0, END, s_end)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    ev = [{"kind": "impact", "t": 0.3}, {"kind": "impact", "t": T('Score a goal?') + 0.5}, {"kind": "cheer", "t": T('Score a goal?') + 0.5}]
    if getattr(ctx, 'v2', False):
        ev += [{"kind": "boom", "t": 0.05}, {"kind": "boing", "t": T("The Moon's gravity") + 1.5}, {"kind": "flyby", "t": T('It would fly')},
               {"kind": "pop", "t": T("The Moon's gravity") + 0.35}, {"kind": "ooh", "t": T('Keepers could') + 0.3},
               {"kind": "fail", "t": T('With no air') + 1.3}, {"kind": "sparkle", "t": T('In 1971') + 0.8},
               {"kind": "riser", "t": T('Score a goal?') + 0.45}]
    return ev


def MUSIC_MUTE(ctx):
    return [[ctx.T("Sound can't travel") - 0.6, ctx.T('And sport') - 0.1]]
