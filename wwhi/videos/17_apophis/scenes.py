"""WWHI 17: Apophis will pass Earth on Friday 13 April 2029, ~32,000 km above the surface - inside the
geostationary ring (~35,786 km) where TV satellites sit. Size ~340-375 m. Visible to the naked eye from Europe/Africa
under dark skies. Impact ruled out for at least 100 years (NASA/ESA 2021). Look: black / purple / silver."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def build(ctx):
    T = ctx.T
    t_imag = T("You don't have"); t_date = T('On Friday'); t_apo = T('an asteroid called'); t_375 = T("It's around"); t_pitch = T('longer than three')
    t_pass = T("It'll pass"); t_tv = T('closer than the satellites that'); t_uk = T('From the UK'); t_eyes = T("you'll see it"); t_dot = T('a bright dot')
    t_hit = T('Will it hit'); t_no = T('No. Scientists'); t_follow = T('Follow for'); END = ctx.total

    def mx(c, x, y, s, pose, t, **kw): draw_max(c, x, y, s, pose, t, tg=t, **kw)
    def deep(c, t): rgrad(c, W / 2, 700, 1300, '#2a1a5a', '#06040f'); stars(c, 160, seed=11, rect=(0, 0, W, H), t=t)

    def sat_ring(c, cx, cy, R, t, n=14):
        c.drawOval(skia.Rect(cx - R, cy - R * 0.32, cx + R, cy + R * 0.32), paint('#c0c7d1', 0.4, stroke=3))
        for i in range(n):
            a = i * 2 * math.pi / n + t * 0.1
            satellite(c, cx + math.cos(a) * R, cy + math.sin(a) * R * 0.32, 0.35, rot=0)

    def s_open(c, lt, t):
        deep(c, t)
        earth(c, W / 2, 900, 230, rot=t * 10, t=t)
        sat_ring(c, W / 2, 900, 420, t)
        k = clamp(lt / 3.4)
        asteroid(c, lerp(-150, 1250, k), lerp(500, 1000, k), 70, rot=t * 40, glow_=True)

    def s_real(c, lt, t):
        deep(c, t)
        asteroid(c, W / 2, 800, 260, rot=t * 15, glow_=True)
        label_pill(c, "IT'S REAL", W / 2, 400, 80, '#c9a0ff', '#1b1d3a')

    def s_date(c, lt, t):
        deep(c, t)
        calendar(c, W / 2, 760, 1.3 * back(clamp(lt / 0.35)) + 0.01, 'FRI 13 APR', '2029', head='#8e7dff')

    def s_name(c, lt, t):
        deep(c, t)
        asteroid(c, W / 2, 800, 220, rot=t * 15, glow_=True)
        label_pill(c, 'APOPHIS', W / 2, 420, 90, '#c9a0ff', '#1b1d3a')

    def s_size(c, lt, t):
        vgrad(c, '#3a2f6b', '#1a1440')
        for i in range(3):
            x0 = 120 + i * 290
            rrect(c, x0, 1000, 270, 170, 8, '#4caf50', lw=5, cel=False); line(c, [(x0 + 135, 1000), (x0 + 135, 1170)], 4, '#ffffff')
        k = ease_out(clamp(lt / 1.2))
        asteroid(c, W / 2, 680, 130 + 300 * k * 0.0 + 160, rot=t * 10)
        line(c, [(100, 1230), (980, 1230)], 10, '#ffd400'); text(c, '~375 m', W / 2, 1290, 60, '#ffd400') if False else None
        label_pill(c, '~375 m', W / 2, 380, 80, '#ffd400')

    def s_pass(c, lt, t):
        deep(c, t)
        earth(c, W / 2, 1000, 170, rot=t * 10, t=t)
        sat_ring(c, W / 2, 1000, 430, t, n=16)
        k = ease(clamp(lt / 3.0))
        asteroid(c, lerp(80, 1000, k), lerp(560, 1220, k), 40, rot=t * 50, glow_=True)
        label_pill(c, '< 32,000 km', W / 2, 400, 70, '#ffd400')

    def s_tv(c, lt, t):
        vgrad(c, '#1d2a6b', '#0a1240')
        with at(c, 0, 0): c.drawRect(skia.Rect(0, 1250, W, H), paint('#2b2d42'))
        house = path_poly([(200, 1250), (200, 1000), (420, 860), (640, 1000), (640, 1250)])
        c.drawPath(house, paint('#4a4e69')); c.drawPath(house, paint(INK, stroke=6))
        dish(c, 560, 900, 0.8)
        satellite(c, 820, 420, 0.9, rot=-10)
        line(c, [(580, 820), (800, 440)], 4, '#8fdcff', 0.5)
        asteroid(c, 900, 640, 50, rot=t * 60, glow_=True)
        label_pill(c, 'TV SATELLITES', W / 2, 300, 58, '#8fdcff', '#1b1d3a')

    def s_roof(c, lt, t, look=False):
        rgrad(c, W / 2, 400, 1400, '#1d1440', '#05040d'); stars(c, 160, seed=4, rect=(0, 0, W, 1100), t=t)
        night_city(c, 1300, t, lit=0.25, seed=12)
        rrect(c, 120, 1240, 840, 40, 8, '#3a3f55', lw=5, cel=False)
        telescope(c, 700, 1120, 1.2, rot=-40)
        mx(c, 400, 1250, 0.85, 'point' if look else 'think', t)
        k = clamp(lt / 3.0)
        dx, dy = lerp(150, 950, k), lerp(380, 250, k)
        glow(c, dx, dy, 40, '#ffffff', 0.9); c.drawCircle(dx, dy, 7, paint('#ffffff'))

    def s_hit(c, lt, t):
        deep(c, t)
        earth(c, W / 2, 900, 260, rot=t * 10, t=t)
        asteroid(c, 820, 460, 80, rot=t * 30, glow_=True)
        text(c, '?', 300, 480, 200, '#ffd400', lw=14)

    def s_no(c, lt, t):
        deep(c, t)
        earth(c, W / 2, 900, 260, rot=t * 10, t=t)
        with at(c, W / 2, 900, s=max(0.05, back(clamp(lt / 0.3)))):
            circle(c, 0, 0, 150, '#06d6a0', lw=8, cel=False, a=0.95); line(c, [(-70, 0), (-20, 55), (80, -60)], 28, '#ffffff')
        label_pill(c, 'SAFE FOR 100+ YEARS', W / 2, 420, 54, '#06d6a0', '#ffffff')

    S = [(0.0, t_imag, s_open), (t_imag, t_date, s_real), (t_date, t_apo, s_date), (t_apo, t_375, s_name), (t_375, t_pass, s_size),
         (t_pass, t_tv, s_pass), (t_tv, t_uk, s_tv), (t_uk, t_dot, s_roof), (t_dot, t_hit, lambda c, lt, t: s_roof(c, lt, t, True)),
         (t_hit, t_no, s_hit), (t_no, t_follow, s_no), (t_follow, END, lambda c, lt, t: s_roof(c, lt + 1, t, True))]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "flyby", "t": 0.3}, {"kind": "reveal", "t": T("You don't have") + 0.3}, {"kind": "boom", "t": T('an asteroid called')},
            {"kind": "flyby", "t": T("It'll pass")}, {"kind": "sparkle", "t": T('a bright dot')}, {"kind": "sparkle", "t": T('No. Scientists')}]
