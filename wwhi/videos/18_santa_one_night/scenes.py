"""WWHI 18: Santa in one night. Figures from the well-known 1990 'Physics of Santa' estimate (Spy magazine): ~31 hours
of night thanks to time zones, ~91.8 million homes, ~822 visits a second, ~650 miles (~1,000+ km) per second; it
concluded the reindeer would vaporise from air resistance heating. Presented as 'one famous estimate'."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def build(ctx):
    T = ctx.T
    t_q = T('What would happen'); t_tz = T('Thanks to time zones'); t_91 = T('But one famous'); t_800 = T('more than 800'); t_speed = T('At that speed')
    t_rein = T('And the reindeer?'); t_burn = T("They'd burn up"); t_magic = T('So it must be'); t_follow = T('Follow for'); t_because = T('Because without'); END = ctx.total

    def night(c, t): rgrad(c, W / 2, 400, 1500, '#1d2a6b', '#050818'); stars(c, 160, seed=5, rect=(0, 0, W, 1100), t=t)

    def flyby(c, lt, t, heat=0.0, sl=True, speedtxt=True):
        night(c, t)
        speed_lines(c, t, 30, '#ffffff', 0.5, 300, 1200, speed=5200)
        rooftops(c, 1320, t)
        sleigh(c, lerp(-500, 200, clamp(lt / 0.8)) if lt < 0.8 else 200 + math.sin(t * 3) * 20, 880 + math.sin(t * 4) * 20, 0.95, t, heat=heat)
        if speedtxt: big_number(c, '1,000 km/s', W / 2, 440, 120, '#ffd400')

    def s_hook(c, lt, t): flyby(c, lt, t)

    def s_q(c, lt, t):
        night(c, t); rooftops(c, 1320, t)
        draw_max(c, W / 2, 1420, 0.85, 'shocked', t)
        sleigh(c, 300 + lt * 120, 560, 0.45, t)

    def s_tz(c, lt, t):
        space(c, t, seed=3)
        earth(c, W / 2, 860, 330, rot=t * 60, t=t)
        k = ease_out(clamp(lt / 2.0))
        stopwatch(c, 860, 350, 120, f'{int(31 * k)} HRS', hand=k)

    def s_homes(c, lt, t):
        night(c, t)
        n = int(91e6 * ease_out(clamp(lt / 1.6)))
        big_number(c, f'{n:,}', W / 2, 520, 120, '#ffd400'); text(c, 'HOMES', W / 2, 650, 64, '#ffffff')
        rooftops(c, 1320, t, seed=4)

    def s_800(c, lt, t):
        night(c, t); rooftops(c, 1320, t, seed=7)
        for i in range(14):
            q = (t * 3 + i / 14) % 1
            x = 80 + i * 70; y = 1000 - 300 * math.sin(q * math.pi)
            c.drawRect(skia.Rect(x - 18, y - 18, x + 18, y + 18), paint(['#ef476f', '#06d6a0', '#ffd166'][i % 3])); c.drawRect(skia.Rect(x - 18, y - 18, x + 18, y + 18), paint(INK, stroke=3))
        label_pill(c, '800+ EVERY SECOND', W / 2, 430, 60, '#ffd400')

    def s_heat(c, lt, t): flyby(c, 1.5, t, heat=ease(clamp(lt / 1.2)), speedtxt=False)

    def s_rein(c, lt, t):
        night(c, t)
        animal(c, W / 2, 1150, 1.5, 'deer', t * 2, 3)
        c.drawCircle(W / 2 + 1.5 * 150, 1150 - 1.5 * 200, 18, paint('#ff2b2b'))

    def s_burn(c, lt, t):
        night(c, t)
        k = clamp(lt / 1.2)
        glow(c, W / 2, 900, 500, '#ff6a00', 0.8 * k)
        if k < 0.7: animal(c, W / 2, 1150, 1.5, 'deer', t * 2, 3)
        burst(c, W / 2, 900, 100, 100 + 500 * k, 18, '#ffb347', 1 - k * 0.5, width=12)

    def s_magic(c, lt, t):
        night(c, t); rooftops(c, 1320, t)
        draw_max(c, W / 2, 1420, 0.9, 'cheer', t)
        for i in range(16):
            a = i * 0.4 + t * 2; r_ = 300 + 40 * math.sin(t * 3 + i)
            circle(c, W / 2 + math.cos(a) * r_, 820 + math.sin(a) * r_ * 0.6, 10, '#ffe27a', ink=False, cel=False)

    def s_follow(c, lt, t):
        night(c, t); rooftops(c, 1320, t)
        santa(c, 330, 1330, 1.4, t, wave=True)
        draw_max(c, 780, 1420, 0.8, 'wave', t)

    S = [(0.0, t_q, s_hook), (t_q, t_tz, s_q), (t_tz, t_91, s_tz), (t_91, t_800, s_homes), (t_800, t_speed, s_800), (t_speed, t_rein, s_heat),
         (t_rein, t_burn, s_rein), (t_burn, t_magic, s_burn), (t_magic, t_follow, s_magic), (t_follow, t_because, s_follow), (t_because, END, s_hook)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "flyby", "t": 0.1}, {"kind": "impact", "t": T('But one famous') + 0.3}, {"kind": "boom", "t": T('At that speed') + 0.6},
            {"kind": "fail", "t": T("They'd burn up")}, {"kind": "sparkle", "t": T('So it must be')}, {"kind": "flyby", "t": T('Because without')}]
