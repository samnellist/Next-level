"""WWHI 03: What if every human disappeared tomorrow? (cartoon)
Sources: Alan Weisman, The World Without Us; Chernobyl exclusion zone wildlife studies.
Look: starts busy and warm, drains to dusk blues, then wild greens and desert gold."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def build(ctx):
    T = ctx.T
    t_pow = T('Within a day or two'); t_lights = T('The lights go out'); t_sub = T("Within days,"); t_pumps = T('because')
    t_20 = T('Within 20 years'); t_cities = T('take over cities'); t_100 = T('Within 100 years'); t_coll = T('collapsed.')
    t_anim = T('Animals move back'); t_cher = T('just like they did'); t_10k = T('In 10,000 years'); t_signs = T('one of the last signs')
    t_plast = T('And our plastic?'); t_still = T('Still around.'); END = ctx.total

    def street(c, t, people=1.0, poof=0.0):
        sky(c, '#7cc6ff', '#fff1d6', sun=(880, 380))
        skyline(c, 1150, t, lit=0.3, seed=3)
        ground(c, 1150, '#9aa3b5')
        c.drawRect(skia.Rect(0, 1270, W, H), paint('#5c6370'))
        for i in range(0, W, 220): line(c, [(i + 40, 1420), (i + 160, 1420)], 14, '#ffffff', 0.85)
        r = random.Random(2)
        for i in range(9):
            x = (i * 140 + t * 60 * (1 if i % 2 else -1)) % (W + 200) - 100
            if r.random() < people:
                a = 1 - poof
                if a > 0.02:
                    c.saveLayerAlpha(None, int(a * 255))
                    person(c, x, 1250 + (i % 3) * 14, 0.75, seed=i, walk=t * 7 + i)
                    c.restore()
                if 0 < poof < 1:
                    burst(c, x, 1150, 30, 30 + 80 * poof, 10, '#ffffff', 1 - poof, width=6)
        car(c, (t * 220) % 1500 - 300, 1520, 1.0, '#ff6b6b')

    def s_city(c, lt, t): street(c, t)

    def s_vanish(c, lt, t):
        street(c, t, poof=ease(lt / 0.7))
        draw_max(c, 860, 1330, 0.6, 'shocked', t)

    def s_power(c, lt, t):
        k = ease(lt / 2.0)
        sky(c, '#4a6fa5', '#c5d6ea')
        hills(c, 1250, '#6f9a5a', '#8fb77a', seed=2)
        power_station(c, 420, 1250, 1.0, t, smoke=1 - k, on=1 - k)
        label_pill(c, 'DAY 1-2', W / 2, 420, 64, '#ffd166')

    def s_lights(c, lt, t):
        space(c, t, seed=8)
        night_earth(c, W / 2, 860, 430, rot=20 + t * 6, lights=1 - ease(lt / 1.6), t=t)

    def s_subway(c, lt, t):
        tunnel(c, water=0.12 + 0.25 * ease(lt / 2), t=t, light=0.8)
        label_pill(c, 'NEW YORK SUBWAY', W / 2, 430, 50, '#ffd166')

    def s_pump(c, lt, t):
        vgrad(c, '#2b3550', '#141a2b')
        c.drawRect(skia.Rect(0, 1150, W, H), paint('#3b4660'))
        pump(c, 300, 1150, 1.0, on=False, t=t)
        draw_max(c, 780, 1330, 0.7, 'shocked', t)
        water_fill(c, 1500 - 420 * ease(lt / 2.4), t)

    def s_crack(c, lt, t):
        sky(c, '#8fd3ff', '#e9f7ff')
        crack_and_plants(c, ease(lt / 1.6), t, y=1150)
        calendar(c, 820, 480, 0.75, 'YEARS', '20')

    def s_jungle_city(c, lt, t):
        sky(c, '#7fc8a9', '#e6f5e1')
        with cam(c, 1 + 0.04 * lt, W / 2, 1000):
            skyline(c, 1300, t, lit=0.0, vines=0.75, seed=5, palette=('#7a8a8a', '#8a9a90', '#6a7a78', '#9aa8a0'))
            ground(c, 1300, '#4caf50')
            for x in (80, 330, 600, 900): tree(c, x, 1310, 1.2, '#43a047')

    def s_house(c, lt, t):
        sky(c, '#90c8ff', '#eaf6ff')
        hills(c, 1250, '#79b85a', '#9fd17f', seed=3)
        wood_house(c, W / 2, 1250, 1.2, collapse=ease((lt - 0.4) / 1.0))

    def s_ruins(c, lt, t):
        sky(c, '#86c5a0', '#e8f4e0')
        hills(c, 1250, '#5fa346', '#86c56a', seed=6)
        wood_house(c, 380, 1250, 0.9, collapse=1.0, seed=2)
        tree(c, 820, 1260, 1.3, '#3f9e48')
        calendar(c, 790, 520, 0.7, 'YEARS', '100', head='#06d6a0')

    def s_animals(c, lt, t):
        sky(c, '#a7d8b5', '#f1f8e8')
        skyline(c, 1150, t, lit=0.0, vines=0.9, seed=8, palette=('#7a8a8a', '#8a9a90', '#6a7a78'))
        ground(c, 1150, '#5c8f4a')
        c.drawRect(skia.Rect(0, 1230, W, H), paint('#6b7280'))
        crack_and_plants(c, 1.0, t, y=1600) if False else None
        animal(c, 200 + lt * 90, 1360, 0.9, 'deer', t, 1)
        animal(c, 760 - lt * 60, 1300, 0.75, 'deer', t + 0.5, 1, flip=True)

    def s_chernobyl(c, lt, t):
        sky(c, '#9fb7c9', '#e7eef2')
        with cam(c, 1.06 - 0.04 * lt, W / 2, 1000):
            ferris_wheel(c, 560, 760, 330, t)
            ground(c, 1240, '#6e9a55')
            for x in (100, 980): tree(c, x, 1250, 1.3, '#4a8f3c')
            animal(c, 260 + lt * 70, 1340, 0.75, 'wolf', t, 1)
            animal(c, 820, 1330, 0.85, 'horse', t, 0.4, flip=True)
        label_pill(c, 'CHERNOBYL', W / 2, 380, 58, '#ffd166')

    def s_pyramids(c, lt, t):
        vgrad(c, '#ff9e5e', '#ffe0a8')
        glow(c, 840, 700, 360, '#fff2b0', 0.8); circle(c, 840, 700, 90, '#ffe27a', ink=False, cel=False)
        with cam(c, 1.0 + 0.05 * lt, W / 2, 1000):
            dunes(c, 1250, '#f0c27a')
            pyramids(c, 1270)
        calendar(c, 240, 480, 0.7, 'YEARS', '10,000', head='#f78c40')

    def s_max_pyr(c, lt, t):
        vgrad(c, '#ff8f5a', '#ffd9a0')
        dunes(c, 1200, '#f0c27a')
        with at(c, 0, -60, s=1):
            pyramids(c, 1210)
        draw_max(c, 820, 1360, 0.8, 'think', t)

    def s_bottle(c, lt, t):
        vgrad(c, '#bfe9ff', '#fdf0d0')
        dunes(c, 1180, '#f6d695')
        bottle(c, W / 2 + 60, 1120, 0.95 + 0.06 * lt, rot=-70)

    def s_still(c, lt, t):
        vgrad(c, '#8fd3ff', '#fff4d8')
        water_fill(c, 1050, t, '#3aa0ff', 0.85)
        dunes(c, 1230, '#f6d695')
        bottle(c, 330, 1240, 0.75, rot=-80)
        draw_max(c, 760, 1360, 0.8, 'shrug', t)
        label_pill(c, 'STILL HERE', W / 2, 470, 64, '#ff5964', '#ffffff')

    TQ = T('What would happen')
    def HOOK(c, lt, t): s_jungle_city(c, lt, t)
    S = [(0.0, TQ, HOOK), (TQ, TQ + 1.5, s_city), (TQ + 1.5, t_pow, s_vanish), (t_pow, t_lights, s_power), (t_lights, t_sub, s_lights),
         (t_sub, t_pumps, s_subway), (t_pumps, t_20, s_pump), (t_20, t_cities - 0.3, s_crack), (t_cities - 0.3, t_100, s_jungle_city),
         (t_100, t_coll + 0.2, s_house), (t_coll + 0.2, t_anim, s_ruins), (t_anim, t_cher, s_animals), (t_cher, t_10k, s_chernobyl),
         (t_10k, t_signs, s_pyramids), (t_signs, t_plast, s_max_pyr), (t_plast, t_still, s_bottle), (t_still, END, s_still)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "impact", "t": T('The lights go out')}, {"kind": "impact", "t": T('collapsed.')}]
