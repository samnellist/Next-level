"""WWHI 10: What if a solar storm knocked out every power grid tonight?
Facts: Carrington Event, Sept 1859 - telegraph lines sparked, some telegraph paper caught fire, auroras seen far south.
March 1989 geomagnetic storm: Quebec blackout, ~6 million people, ~9 hours. Large power transformers can take a year
or more to replace. Strong storms (e.g. May 2024) have shown auroras as far south as Spain.
Look: deep blue night, green/red aurora, Max with a torch."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def build(ctx):
    T = ctx.T
    t_before = T("It's happened before"); t_1859 = T('In 1859'); t_fire = T('spark and'); t_glow = T('Tonight, the sky')
    t_spain = T('even over Spain'); t_out = T('Then the lights'); t_wifi = T('No Wi-Fi'); t_card = T('Card machines')
    t_pump = T('Water pumps'); t_dry = T('so taps'); t_1989 = T('In 1989'); t_six = T('six million'); t_trans = T('But the giant')
    t_year = T('can take a year'); t_follow = T('Follow for'); END = ctx.total

    def nightsky(c, t, top='#0a1240', bot='#1d2a6b'):
        vgrad(c, top, bot); stars(c, 120, seed=7, rect=(0, 0, W, 900), t=t)

    def s_sun(c, lt, t):
        space(c, t, seed=9)
        sun_flare(c, 300, 760, 260, t, flare=ease_in(clamp(lt / 1.8)))
        speed_lines(c, t, 18, '#ffb347', 0.4, 500, 1100, dirn=1, speed=2600)

    def s_earth_hit(c, lt, t):
        space(c, t, seed=3)
        k = ease_out(clamp(lt / 1.2))
        earth(c, 700, 820, 230, rot=t * 10, t=t)
        magnetosphere(c, 700, 820, 230, t, hit=k)
        glow(c, lerp(-200, 380, k), 820, 260, '#ff7a00', 0.6)

    def s_1859(c, lt, t):
        vgrad(c, '#e8d3a8', '#c9a86a')
        calendar(c, W / 2, 760, 1.4 * back(clamp(lt / 0.35)) + 0.01, 'YEAR', '1859', head='#8b5a2b')

    def s_pole(c, lt, t):
        nightsky(c, t)
        aurora(c, 600, t, 0.7)
        c.drawRect(skia.Rect(0, 1300, W, H), paint('#2d3a28')); line(c, [(0, 1300), (W, 1300)], 5)
        telegraph(c, W / 2, 1320, 1.0, t, fire=ease(clamp(lt / 1.2)))

    def s_fire_close(c, lt, t):
        nightsky(c, t, '#2a0f10', '#5a1f10')
        with cam(c, 1.9, W / 2, 680):
            telegraph(c, W / 2, 1320, 1.0, t, fire=1.0)
        glow(c, W / 2, 700, 500, '#ff7a00', 0.25)

    def s_max_shock(c, lt, t):
        nightsky(c, t)
        aurora(c, 650, t, 0.8)
        hills(c, 1250, '#22402a', '#2d5236', seed=3)
        draw_max(c, W / 2, 1330, 0.95, 'shocked', t)

    def s_aurora_city(c, lt, t):
        nightsky(c, t)
        aurora(c, 760, t, ease(clamp(lt / 0.8)))
        night_city(c, 1250, t, lit=0.8)

    def s_spain(c, lt, t):
        nightsky(c, t, '#0b1030', '#2a1f5a')
        aurora(c, 820, t, 1.0)
        dunes(c, 1220, '#d9b06a')
        water_fill(c, 1300, t, '#1d4f8a', 0.9)
        label_pill(c, 'EVEN OVER SPAIN', W / 2, 430, 60, '#ffd400')

    def s_out(c, lt, t):
        nightsky(c, t)
        aurora(c, 760, t, 1.0)
        night_city(c, 1250, t, lit=max(0.0, 0.85 - ease(lt / 0.9)))

    def s_wifi(c, lt, t):
        vgrad(c, '#10142e', '#1d2348')
        for i, (kind, x, tt) in enumerate((('wifi', 300, t_wifi), ('signal', 780, t_wifi + 1.1))):
            if t >= tt:
                with at(c, x, 620, s=max(0.05, back(clamp((t - tt) / 0.3)))): no_icon(c, 0, 0, 150, kind)
        draw_max(c, W / 2, 1380, 0.9, 'think', t)
        phone(c, W / 2 + 150, 1080, 0.45, rot=10)

    def s_card(c, lt, t):
        vgrad(c, '#151a35', '#262d55')
        card_terminal(c, W / 2, 1000, 1.25, 'NO POWER', t)

    def s_pump(c, lt, t):
        vgrad(c, '#1b2233', '#2b3550')
        c.drawRect(skia.Rect(0, 1200, W, H), paint('#3b4660'))
        pump(c, W / 2, 1200, 1.3, on=lt < 0.6, t=t * max(0.05, 1 - lt))
        label_pill(c, 'WATER PUMPS', W / 2, 430, 60, '#5ab8ff', '#ffffff')

    def s_tap(c, lt, t):
        vgrad(c, '#e9eef7', '#c9d3e6')
        tap(c, 560, 640, 1.3, t, flow=max(0.0, 1 - ease(lt / 1.2)))
        calendar(c, 260, 420, 0.55, 'WITHIN', 'DAYS', head='#5ab8ff')

    def s_1989(c, lt, t):
        nightsky(c, t)
        night_city(c, 1250, t, lit=0.0, seed=11)
        calendar(c, W / 2, 620, 1.0, 'QUEBEC', '1989', head='#ef476f')

    def s_six(c, lt, t):
        vgrad(c, '#0e1230', '#1b2048')
        crowd(c, 1050, 1350, 70, t, seed=3, s0=0.5, s1=1.0)
        n = int(6e6 * ease_out(lt / 1.2))
        big_number(c, f'{n:,}', W / 2, 560, 130, '#ffd400')
        text(c, 'PEOPLE IN THE DARK', W / 2, 700, 56, '#ffffff')

    def s_transformer(c, lt, t):
        nightsky(c, t, '#1a0f20', '#3a1a20')
        c.drawRect(skia.Rect(0, 1320, W, H), paint('#2d2a30')); line(c, [(0, 1320), (W, 1320)], 5)
        transformer(c, W / 2, 1320, 1.2, t, burn=ease(clamp(lt / 0.6)))

    def s_year(c, lt, t):
        vgrad(c, '#151a35', '#262d55')
        calendar(c, 300, 600, 0.9, 'TO REPLACE', '1 YR', head='#ff5964')
        draw_max(c, 760, 1380, 0.85, 'think', t)
        torch_beam(c, 760 + 150 * 0.85, 1380 - 300 * 0.85, ang=-25, length=500)

    def s_tonight(c, lt, t):
        nightsky(c, t)
        aurora(c, 760, t, 1.0)
        night_city(c, 1250, t, lit=0.0)
        draw_max(c, 420, 1400, 0.95, 'point', t)
        torch_beam(c, 420 + 200 * 0.95, 1400 - 420 * 0.95, ang=-30, length=650)

    S = [(0.0, 1.9, s_sun), (1.9, t_before, s_earth_hit), (t_before, t_1859 + 0.6, s_1859), (t_1859 + 0.6, t_fire, s_pole),
         (t_fire, t_fire + 1.8, s_fire_close), (t_fire + 1.8, t_glow, s_max_shock), (t_glow, t_spain, s_aurora_city), (t_spain, t_out, s_spain),
         (t_out, t_wifi, s_out), (t_wifi, t_card, s_wifi), (t_card, t_pump, s_card), (t_pump, t_dry, s_pump), (t_dry, t_1989, s_tap),
         (t_1989, t_six, s_1989), (t_six, t_trans, s_six), (t_trans, t_year, s_transformer), (t_year, t_follow, s_year), (t_follow, END, s_tonight)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boom", "t": 0.05}, {"kind": "flyby", "t": 0.6}, {"kind": "impact", "t": T('spark and')}, {"kind": "sparkle", "t": T('Tonight, the sky')},
            {"kind": "fail", "t": T('Then the lights') + 0.4}, {"kind": "pop", "t": T('No Wi-Fi')}, {"kind": "pop", "t": T('No Wi-Fi') + 1.1},
            {"kind": "impact", "t": T('six million')}, {"kind": "boom", "t": T('But the giant') + 0.3}]
