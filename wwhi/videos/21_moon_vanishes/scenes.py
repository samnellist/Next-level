"""WWHI 21: The Moon disappears. The Sun's tidal pull is ~46% of the Moon's, so tides would shrink to roughly a third.
Many corals spawn in sync with the full moon; hatchling turtles head for the brighter sea horizon; over millions of years
the Moon stabilises Earth's tilt, so without it the tilt could wobble much more."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def build(ctx):
    T = ctx.T
    t_q = T('What would happen'); t_sky = T('First, the night'); t_sea = T('Next, the sea'); t_pull = T('The Moon pulls'); t_sun = T('Without it, only')
    t_third = T('so tides shrink'); t_coral = T('Many corals'); t_turtle = T('Baby turtles'); t_mill = T('And over millions'); t_follow = T('Follow for'); t_miss = T('Would you miss'); END = ctx.total

    def s_hook(c, lt, t):
        k = ease(clamp((lt - 0.3) / 1.2))
        tide_beach(c, 1 - k * 0.66, t)
        moon(c, 780, 400, 110, a=1 - k)
        label_pill(c, '-⅔ TIDES' if False else 'TIDES: -2/3', W / 2, 640, 70, '#ffd400')

    def s_q(c, lt, t):
        rgrad(c, W / 2, 400, 1500, '#1d2a6b', '#050818'); stars(c, 140, seed=4, rect=(0, 0, W, 1100), t=t)
        moon(c, W / 2, 620, 200, a=1 - ease(clamp(lt / 1.6)))
        hills(c, 1250, '#22402a', '#2d5236', seed=3)
        draw_max(c, W / 2, 1420, 0.85, 'shocked', t)

    def s_sky(c, lt, t):
        vgrad(c, '#03040b', '#0a0f22'); stars(c, 220, seed=9, rect=(0, 0, W, 1200), t=t)
        hills(c, 1250, '#101a14', '#151f18', seed=5)
        label_pill(c, 'NO MOONLIGHT', W / 2, 420, 64, '#ffffff', INK)

    def s_sea(c, lt, t): tide_beach(c, 0.7 + 0.3 * math.sin(t * 1.5), t)

    def s_pull(c, lt, t):
        space(c, t, seed=2)
        earth(c, 420, 900, 200, rot=t * 10, t=t)
        moon(c, 860, 640, 80)
        c.drawOval(skia.Rect(420 - 260, 900 - 210, 420 + 260, 900 + 210), paint('#4fb3ff', 0.5, stroke=14))
        line(c, [(780, 680), (640, 780)], 8, '#ffd400')

    def s_sun(c, lt, t):
        space(c, t, seed=6)
        sun_flare(c, 160, 500, 140, t)
        earth(c, 700, 1000, 200, rot=t * 10, t=t)
        c.drawOval(skia.Rect(700 - 220, 1000 - 205, 700 + 220, 1000 + 205), paint('#4fb3ff', 0.5, stroke=8))
        label_pill(c, 'ONLY THE SUN', W / 2, 330, 60, '#ffd400')

    def s_third(c, lt, t):
        tide_beach(c, 1 - 0.66 * ease(clamp(lt / 1.2)), t, night=False)
        label_pill(c, 'ABOUT 1/3', W / 2, 420, 70, '#ff5964', '#ffffff')

    def s_coral(c, lt, t):
        underwater(c, t, top='#0b3a5c', bot='#041626')
        coral(c, 330, 1450, 1.2, t, spawn=1.0 - ease(clamp(lt / 1.5)))
        coral(c, 800, 1480, 1.0, t, spawn=1.0 - ease(clamp(lt / 1.5)))
        moon(c, 820, 260, 70, a=1 - ease(clamp(lt / 1.0)))

    def s_turtle(c, lt, t):
        vgrad(c, '#0b1030', '#1d2a6b'); stars(c, 100, seed=3, rect=(0, 0, W, 1000), t=t)
        dunes(c, 1150, '#b8a070')
        for i in range(6):
            r = random.Random(i); a = r.uniform(-60, 240) + math.sin(t + i) * 40
            turtle(c, 160 + (i % 3) * 330 + math.sin(t * 2 + i) * 30, 1000 + (i // 3) * 220 + r.uniform(-40, 40), 1.2, t, rot=a)
        label_pill(c, 'LOST', W / 2, 420, 70, '#ff5964', '#ffffff')

    def s_wobble(c, lt, t):
        space(c, t, seed=1)
        tilted_earth(c, W / 2, 860, 280, 23.5 + 25 * math.sin(t * 2), t, show_angle=False)
        label_pill(c, 'SEASONS SCRAMBLED', W / 2, 360, 56, '#ffd400')

    def s_miss(c, lt, t):
        rgrad(c, W / 2, 400, 1500, '#1d2a6b', '#050818'); stars(c, 140, seed=4, rect=(0, 0, W, 1100), t=t)
        moon(c, W / 2, 560, 180, a=0.5 + 0.5 * math.sin(t * 2) ** 2)
        hills(c, 1250, '#22402a', '#2d5236', seed=3)
        draw_max(c, W / 2, 1420, 0.85, 'think', t)

    S = [(0.0, t_q, s_hook), (t_q, t_sky, s_q), (t_sky, t_sea, s_sky), (t_sea, t_pull, s_sea), (t_pull, t_sun, s_pull), (t_sun, t_third, s_sun),
         (t_third, t_coral, s_third), (t_coral, t_turtle, s_coral), (t_turtle, t_mill, s_turtle), (t_mill, t_follow, s_wobble), (t_follow, END, s_miss)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "portal", "t": 0.3}, {"kind": "fail", "t": T('What would happen') + 1.2}, {"kind": "impact", "t": T('so tides shrink')},
            {"kind": "sparkle", "t": T('Many corals')}, {"kind": "boom", "t": T('And over millions')}]
