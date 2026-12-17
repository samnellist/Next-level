"""WWHI 09: What if you ran a marathon without training? (cartoon)
Facts: a marathon is 26.2 miles (42.2 km). Untrained runners usually start too fast; 'hitting the wall' around
mile 18-20 is the body running low on stored glycogen; blisters, cramps and black/lost toenails are common;
untrained finishers often take 5-6+ hours; heavy leg soreness (DOMS) peaks a day or two later.
Look: morning city -> countryside -> late-afternoon finish; Max wears race number 26."""
import math, random
from toon import *
from props import *
from max2d import draw_max

HZ = 900   # road horizon


def build(ctx):
    T = ctx.T
    t_q = T('What would happen'); t_m1 = T('Mile 1:'); t_cheer = T("Everyone's cheering"); t_m3 = T('Mile 3:'); t_m6 = T('Mile 6:')
    t_m10 = T('Mile 10:'); t_sting = T('Every step stings'); t_m13 = T('Mile 13:'); t_m20 = T('Mile 20:'); t_energy = T('Your body has')
    t_m24 = T('Mile 24:'); t_m26 = T('Mile 26.2:'); t_fin = T('you finish'); t_next = T('And the next day?'); t_stairs = T('Stairs feel')
    t_toe = T('Some runners'); END = ctx.total

    SKIES = {1: ('#7cc6ff', '#fff1d6'), 3: ('#6ab8f7', '#eaf6ff'), 6: ('#5aaef0', '#e4f4ff'), 10: ('#4aa3ea', '#ddf0ff'),
             13: ('#5aa0e0', '#ffe9c2'), 20: ('#7f8fd6', '#ffd6a5'), 24: ('#e08a5a', '#ffd0a0'), 26: ('#ff8f5a', '#ffd9a0')}

    def mx(c, x, y, s, pose, t, **kw):
        draw_max(c, x, y, s, pose, t, tg=t, bib=26, **kw)

    def energy(c, level):
        with at(c, 960, 420, s=0.38): battery(c, 0, 0, 1.0, level)

    def runner_shot(mile, pose, expr, level, city=False, speed=1.0, extra=None):
        def f(c, lt, t):
            top, bot = SKIES[mile]
            road(c, HZ, t, scroll=t * 0.6 * speed, sky_top=top, sky_bot=bot, city=city, grass='#7ccf5c' if mile < 24 else '#8fbf5a')
            if not city:
                for i, x in enumerate((90, 990)): tree(c, x, HZ + 60, 0.7 + 0.2 * i)
            mile_sign(c, 860, 1250, mile if mile != 26 else '26.2', 0.75)
            mx(c, 430, 1420, 1.0, pose, t * speed, expr=expr)
            if extra: extra(c, lt, t)
            energy(c, level)
        return f

    def s_hook(c, lt, t):  # runs straight into a brick wall
        road(c, HZ, t, scroll=t * 0.6, sky_top='#7f8fd6', sky_bot='#ffd6a5')
        brick_wall(c, 140, 520, 800, 760, crack=ease_out(clamp((lt - 0.8) / 0.3)))
        text(c, 'MILE 20', W / 2, 650, 120, '#ffffff', lw=12)
        if lt < 0.85: mx(c, W / 2, 1500 - lt * 60, 1.0, 'run', t)
        else:
            k = clamp((lt - 0.85) / 0.4)
            with at(c, W / 2, 1450 + 40 * k, rot=-14 * k): mx(c, 0, 0, 1.0, 'shocked', t)
            burst(c, W / 2, 900, 120, 300, 12, '#ffd400', 1 - k, width=12)

    def s_start(c, lt, t):
        road(c, HZ, t, sky_top='#7cc6ff', sky_bot='#fff1d6', city=True)
        crowd(c, HZ + 40, HZ + 260, 80, t, seed=4, s0=0.35, s1=0.7, wave=True)
        finish_arch(c, W / 2, 1300, 1.0, txt='START')
        mx(c, W / 2, 1460, 0.9, 'think', t)
        label_pill(c, '26.2 MILES', W / 2, 400, 70, '#ffd400')

    def amazing_extra(c, lt, t):
        speed_lines(c, t, 16, '#ffffff', 0.5, 1000, 1500, speed=2400)

    def crowd_extra(c, lt, t):
        crowd(c, HZ + 20, HZ + 200, 50, t, seed=7, s0=0.3, s1=0.55, x0=-50, x1=300, wave=True)
        speed_lines(c, t, 22, '#ffffff', 0.55, 1000, 1500, speed=3600)

    def breath_extra(c, lt, t):
        puff(c, 520, 810, t, 1.2); sweat(c, 430, 700, 0.8, t)

    def burn_extra(c, lt, t):
        for dx in (-40, 40): glow(c, 430 + dx, 1290, 90 + 15 * math.sin(t * 9), '#ff3b3b', 0.55)
        sweat(c, 430, 700, 0.8, t)

    def s_blister(c, lt, t):  # close-up of a trainer with sting marks
        vgrad(c, '#ffe3c2', '#fff6ea')
        with at(c, W / 2, 900, s=2.4):
            rrect(c, -150, -60, 300, 110, 50, '#ffffff', lw=6)
            rrect(c, -160, 30, 330, 30, 12, '#3ec8f0', lw=5, cel=False)
            for i in range(4): line(c, [(-60 + i * 30, -50), (-40 + i * 30, -20)], 4, INK)
        for i, (x, y) in enumerate(((380, 760), (640, 720), (760, 880))):
            k = back(clamp((lt - i * 0.15) / 0.3))
            if k > 0.02:
                with at(c, x, y, s=k): circle(c, 0, 0, 46, '#ff5964', lw=6); bolt_icon(c, 0, 0, 0.35)
        label_pill(c, 'MILE 10', W / 2, 420, 64, '#06d6a0', '#ffffff')

    def s_sting(c, lt, t):
        road(c, HZ, t, scroll=t * 0.3, sky_top='#4aa3ea', sky_bot='#ddf0ff')
        mx(c, 430, 1420, 1.0, 'sore', t)
        for i in range(3):
            if int(t * 4 + i) % 2: bolt_icon(c, 330 + i * 90, 1430, 0.35)
        energy(c, 0.55)

    def s_wall(c, lt, t):
        road(c, HZ, t, sky_top='#7f8fd6', sky_bot='#ffd6a5')
        brick_wall(c, 140, 520, 800, 760, crack=1.0)
        text(c, 'THE WALL', W / 2, 650, 120, '#ffffff', lw=12)
        with at(c, W / 2, 1490, rot=-10): mx(c, 0, 0, 1.0, 'tired', t)
        energy(c, 0.03)

    def s_glycogen(c, lt, t):
        vgrad(c, '#5d6678', '#9aa3b5')
        battery(c, W / 2, 800, 1.5, max(0.0, 0.25 * (1 - ease(lt / 1.6))))
        label_pill(c, 'STORED ENERGY', W / 2, 360, 60, '#ff5964', '#ffffff')

    def cramp_extra(c, lt, t):
        for dx in (-50, 50):
            if int(t * 6) % 2: bolt_icon(c, 430 + dx, 1290, 0.45)

    def s_finish(c, lt, t):
        top, bot = SKIES[26]
        road(c, HZ, t, sky_top=top, sky_bot=bot, city=True)
        crowd(c, HZ + 40, HZ + 260, 70, t, seed=9, s0=0.35, s1=0.7, wave=True)
        finish_arch(c, W / 2, 1300, 1.0)
        mx(c, W / 2, 1460, 0.9, 'cheer', t)
        rrect(c, 300, 330, 480, 150, 24, '#1b1d3a', lw=6, cel=False)
        h = 5 + ease_out(lt / 1.2) * 1.0; hh = int(h); mm = int((h - hh) * 60)
        text(c, f'{hh}:{mm:02d}:{int(t * 37) % 60:02d}', W / 2, 405, 96, '#ffd400', ink=False)

    def s_next(c, lt, t):
        vgrad(c, '#bfe3ff', '#f0f8ff')
        c.drawRect(skia.Rect(0, 1300, W, H), paint('#c9b79c'))
        calendar(c, W / 2, 700, 1.0, 'NEXT DAY', '+1', head='#4361ee')

    def s_stairs(c, lt, t):
        vgrad(c, '#ffe3c2', '#fff6ea')
        stairs(c, 330, 1400, 9, (90, 100), face=True, t=t)
        mx(c, 170, 1400, 0.7, 'sore', t)

    def s_toe(c, lt, t):
        vgrad(c, '#ffd6d6', '#fff0f0')
        with at(c, W / 2, 1000, s=2.0):
            poly(c, [(-170, 40), (-160, -60), (-40, -110), (150, -90), (190, -20), (170, 50)], '#f0c09a', lw=6, smooth=0.6)
            for i, x in enumerate((90, 128, 155)): circle(c, x, -70 + i * 10, 18, '#f0c09a', lw=4, cel=False)
        k = clamp((lt - 0.4) / 1.0)
        with at(c, W / 2 + 180 + k * 180, 860 - 400 * 4 * k * (1 - k) * 0.6, rot=k * 540):
            rrect(c, -26, -20, 52, 40, 14, '#ffe3e0', lw=5, cel=False)
        mx(c, 220, 1500, 0.55, 'shocked', t)

    S = [(0.0, t_q, s_hook), (t_q, t_m1, s_start), (t_m1, t_cheer, runner_shot(1, 'run', 'grin', 1.0, city=True, speed=1.3, extra=amazing_extra)),
         (t_cheer, t_m3, runner_shot(1, 'run', 'wow', 0.95, city=True, speed=1.6, extra=crowd_extra)),
         (t_m3, t_m6, runner_shot(3, 'run', 'determined', 0.8, extra=breath_extra)),
         (t_m6, t_m10, runner_shot(6, 'run', 'sad', 0.65, speed=0.9, extra=burn_extra)),
         (t_m10, t_sting, s_blister), (t_sting, t_m13, s_sting),
         (t_m13, t_m20, runner_shot(13, 'walk', 'tired', 0.4, speed=0.6)),
         (t_m20, t_energy, s_wall), (t_energy, t_m24, s_glycogen),
         (t_m24, t_m26, runner_shot(24, 'sore', 'sad', 0.08, speed=0.3, extra=cramp_extra)),
         (t_m26, t_next, s_finish), (t_next, t_stairs, s_next), (t_stairs, t_toe, s_stairs), (t_toe, END, s_toe)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boom", "t": 1.0}, {"kind": "cheer", "t": T("Everyone's cheering")}, {"kind": "impact", "t": T('you hit the wall')},
            {"kind": "fail", "t": T('Your body has') + 0.8}, {"kind": "applause", "t": T('you finish')}, {"kind": "pop", "t": T('Some runners') + 0.6}]
