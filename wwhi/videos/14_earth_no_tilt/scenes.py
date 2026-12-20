"""WWHI 14: What if Earth stopped tilting? Axial tilt ~23.4-23.5 deg causes the seasons. With zero tilt every place
gets ~12 h day / 12 h night all year (equinox conditions); the UK would sit at roughly spring/autumn temperatures;
the equator stays hot, poles colder; apples need winter 'chill hours' to fruit well. Look: green / gold."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def build(ctx):
    T = ctx.T
    t_now = T('Right now'); t_only = T('and that lean'); t_snap = T('Snap it straight'); t_same = T('and every day'); t_12 = T('Twelve hours of light')
    t_every = T('everywhere, all year'); t_hol = T('No summer holidays'); t_xmas = T('No snowy Christmas'); t_uk = T('The UK would')
    t_eq = T('The equator bakes'); t_poles = T('and the poles'); t_apple = T('Fruit trees'); t_follow = T('Follow for'); t_swap = T('Would you swap'); END = ctx.total

    def mx(c, x, y, s, pose, t, **kw): draw_max(c, x, y, s, pose, t, tg=t, **kw)

    def s_open(c, lt, t):
        space(c, t, seed=6)
        tilt = 23.5 * (1 - ease(clamp((lt - 0.5) / 0.9)))
        tilted_earth(c, W / 2, 820, 300, tilt, t, show_angle=False)

    def s_lean(c, lt, t):
        space(c, t, seed=2)
        tilted_earth(c, W / 2, 860, 300, 23.5, t)
        label_pill(c, '23.5°', W / 2, 360, 80, '#ffd400')

    def s_orbit(c, lt, t):
        space(c, t, seed=8)
        sun_flare(c, W / 2, 820, 120, t)
        for i, (ang, lab) in enumerate(((180, 'SUMMER'), (0, 'WINTER'))):
            x = W / 2 + math.cos(math.radians(ang)) * 360; y = 820
            tilted_earth(c, x, y, 90, 23.5, t, show_angle=False)
            text(c, lab, x, y + 170, 46, '#ffffff', lw=7)
        c.drawOval(skia.Rect(W / 2 - 360, 820 - 120, W / 2 + 360, 820 + 120), paint('#ffffff', 0.3, stroke=4))
        label_pill(c, 'SEASONS', W / 2, 420, 70, '#06d6a0', '#ffffff')

    def s_snap(c, lt, t):
        space(c, t, seed=6)
        k = back(clamp(lt / 0.4))
        tilted_earth(c, W / 2, 820, 300, 23.5 * (1 - k), t, show_angle=False)
        burst(c, W / 2, 820, 330, 420, 14, '#ffd400', 1 - clamp(lt / 0.6), width=10)

    def s_same(c, lt, t):
        vgrad(c, '#cfe9d2', '#f3fbf2')
        for i, d in enumerate(('MON', 'TUE', 'WED')):
            calendar(c, 200 + i * 340, 780, 0.95, d, '=', head='#06d6a0')
        label_pill(c, 'EVERY DAY THE SAME', W / 2, 420, 54, '#ffd400')

    def s_12(c, lt, t):
        vgrad(c, '#ffe3a8', '#24305e')
        day_night_clock(c, W / 2, 800, 300, t)

    def s_globe12(c, lt, t):
        space(c, t, seed=1)
        earth(c, W / 2, 820, 320, rot=t * 30, t=t)
        p = skia.Path(); p.addRect(skia.Rect(W / 2, 820 - 330, W / 2 + 340, 820 + 330))
        c.save(); c.clipPath(circle_path(W / 2, 820, 320), doAntiAlias=True); c.drawPath(p, paint('#000820', 0.6)); c.restore()
        label_pill(c, 'ALL YEAR', W / 2, 360, 70, '#ffd400')

    def nope(c, lt):
        with at(c, W / 2, 800, s=max(0.05, back(clamp((lt - 0.4) / 0.3)))):
            if lt > 0.4: line(c, [(-300, -300), (300, 300)], 46, '#ff5964'); line(c, [(300, -300), (-300, 300)], 46, '#ff5964')

    def s_beach(c, lt, t):
        beach(c, 1050, t); nope(c, lt)

    def s_xmas(c, lt, t):
        snow_scene(c, 1200, t); nope(c, lt)

    def s_uk(c, lt, t):
        sky(c, '#9fc7e8', '#eef6ff')
        hills(c, 1200, '#7ccf5c', '#a6e38a', seed=4)
        blossom_tree(c, 200, 1240, 1.1); blossom_tree(c, 900, 1260, 0.9)
        mx(c, W / 2, 1360, 0.95, 'stand', t)
        scarf(c, W / 2, 1360, 0.95)
        label_pill(c, 'ENDLESS SPRING', W / 2, 400, 60, '#ff8fc1', '#ffffff')

    def s_equator(c, lt, t):
        vgrad(c, '#ff8a3c', '#ffd27a')
        glow(c, W / 2, 500, 400, '#fff2a0', 0.8); circle(c, W / 2, 500, 120, '#ffe27a', ink=False, cel=False)
        dunes(c, 1150, '#f0b860')
        stopwatch(c, 820, 900, 140, '45°C', hand=0.8) if False else label_pill(c, 'BAKES FOREVER', W / 2, 900, 60, '#ff5964', '#ffffff')

    def s_poles(c, lt, t):
        vgrad(c, '#8fb4d6', '#e8f2fb')
        for i in range(60):
            r = random.Random(i); c.drawCircle((r.uniform(0, W) + t * 200) % W, (r.uniform(0, H) + t * 120) % H, 5, paint('#ffffff'))
        c.drawRect(skia.Rect(0, 1150, W, H), paint('#ffffff')); line(c, [(0, 1150), (W, 1150)], 5)
        poly(c, [(80, 1150), (300, 820), (520, 1150)], '#dff3ff', lw=6); poly(c, [(500, 1150), (760, 760), (1020, 1150)], '#eaf6ff', lw=6)
        label_pill(c, 'EVEN COLDER', W / 2, 420, 64, '#5ab8ff', '#ffffff')

    def s_apple(c, lt, t):
        sky(c, '#b8d6c8', '#f3f8f0')
        hills(c, 1230, '#8fbf5a', '#b0d98a', seed=6)
        apple_tree(c, 380, 1270, 1.4, wilt=ease(clamp(lt / 2.4)))
        mx(c, 820, 1360, 0.7, 'sad' if False else 'tired', t)
        label_pill(c, 'NEEDS WINTER', W / 2, 400, 60, '#ef233c', '#ffffff')

    def s_end(c, lt, t):
        sky(c, '#9fc7e8', '#eef6ff')
        hills(c, 1200, '#7ccf5c', '#a6e38a', seed=4)
        mx(c, W / 2, 1360, 0.95, 'think', t)
        scarf(c, W / 2, 1360, 0.95)
        with at(c, 250, 560, s=0.5): sun_flare(c, 0, 0, 120, t)
        with at(c, 830, 560, s=0.6): cloud(c, 0, 0, 1.0, '#ffffff')

    S = [(0.0, t_now, s_open), (t_now, t_only, s_lean), (t_only, t_snap, s_orbit), (t_snap, t_same, s_snap), (t_same, t_12, s_same),
         (t_12, t_every, s_12), (t_every, t_hol, s_globe12), (t_hol, t_xmas, s_beach), (t_xmas, t_uk, s_xmas), (t_uk, t_eq, s_uk),
         (t_eq, t_poles, s_equator), (t_poles, t_apple, s_poles), (t_apple, t_swap, s_apple), (t_swap, END, s_end)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "whistle", "t": 0.5}, {"kind": "boom", "t": T('Snap it straight') + 0.1}, {"kind": "fail", "t": T('No summer holidays') + 0.4},
            {"kind": "fail", "t": T('No snowy Christmas') + 0.4}, {"kind": "sparkle", "t": T('The UK would')}]
