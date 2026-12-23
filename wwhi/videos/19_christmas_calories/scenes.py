"""WWHI 19: 10,000 calories on Christmas Day. Stomach can stretch to ~4 L; surveys estimate ~6,000 kcal for an average
UK Christmas Day; 7,500 kcal surplus ~ 1 kg of fat (~7,700 kcal/kg); a marathon burns ~2,600 kcal."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def build(ctx):
    T = ctx.T
    t_q = T('What would happen'); t_6k = T('Some estimates'); t_go = T('So keep going'); t_pud = T('pudding, the cheese'); t_bal = T('Your stomach stretches')
    t_nap = T("and you'll want"); t_75 = T('The extra 7,500'); t_kilo = T("That's nearly"); t_burn = T('To burn it off'); t_follow = T('Follow for'); t_must = T("What's the one"); END = ctx.total

    def warm(c): vgrad(c, '#b5121b', '#ff7a5a')
    def cosy(c): vgrad(c, '#fff1d6', '#ffd9a8')

    def s_hook(c, lt, t):
        vgrad(c, '#ffd6e0', '#fff0f3')
        stomach_balloon(c, W / 2, 900, 1.6, k=ease_out(clamp(lt / 2.0)), t=t)
        label_pill(c, '4 LITRES', W / 2, 400, 80, '#ff5964', '#ffffff')

    def s_q(c, lt, t):
        cosy(c)
        dinner_plate(c, W / 2, 1050, 1.3)
        big_number(c, '10,000', W / 2, 520, 180, '#d62828'); text(c, 'CALORIES', W / 2, 680, 70, '#ffffff')

    def s_6k(c, lt, t):
        cosy(c)
        draw_max(c, 330, 1380, 0.9, 'think', t)
        big_number(c, '6,000', 760, 700, 150, '#ffd400'); text(c, 'AVERAGE BRIT', 760, 830, 50, '#ffffff')

    def s_feast(c, lt, t):
        warm(c)
        items = [lambda: dinner_plate(c, 330, 760, 0.85), lambda: pudding(c, 800, 740, 1.0), lambda: gum_pack(c, 300, 1150, 0.8) if False else rrect(c, 160, 1060, 300, 180, 20, '#6b3d1f', lw=6),
                 lambda: rrect(c, 640, 1060, 300, 180, 20, '#ffe08a', lw=6)]
        for i, fn in enumerate(items):
            if lt > i * 0.5: fn()
        if lt > 1.0: text(c, 'CHOCS', 310, 1150, 50, '#ffffff')
        if lt > 1.5: text(c, 'CHEESE', 790, 1150, 50, INK, ink=False)

    def s_balloon(c, lt, t):
        vgrad(c, '#ffd6e0', '#fff0f3')
        stomach_balloon(c, W / 2, 900, 1.6, k=0.6 + 0.4 * ease(clamp(lt / 1.5)), t=t)

    def s_nap(c, lt, t):
        vgrad(c, '#3a2f6b', '#6a5ab0')
        sofa(c, W / 2, 1300, 1.2)
        with at(c, W / 2 - 60, 1080, rot=-75, s=0.75): draw_max(c, 0, 0, 1.0, 'tired', t, expr='sleep')
        for i in range(3):
            q = (t * 0.6 + i / 3) % 1; text(c, 'Z', W / 2 + 150 + q * 100, 700 - q * 200, 60 + 30 * q, '#ffffff', a=1 - q)

    def s_75(c, lt, t):
        cosy(c)
        big_number(c, '+7,500', W / 2, 700, 170, '#d62828')

    def s_kilo(c, lt, t):
        vgrad(c, '#fff7e0', '#ffffff')
        fat_blob(c, W / 2, 850, 2.0 * back(clamp(lt / 0.35)) + 0.01, label='~1 KG')

    def s_marathon(c, lt, t):
        road(c, 900, t, scroll=t * 0.6)
        for i in range(3):
            if lt > i * 0.5: draw_max(c, 240 + i * 300, 1430 - i * 40, 0.6, 'run', t + i)
        label_pill(c, '3 MARATHONS', W / 2, 420, 70, '#06d6a0', '#ffffff')

    def s_must(c, lt, t):
        warm(c)
        dinner_plate(c, W / 2, 1000, 1.2)
        draw_max(c, W / 2, 1480, 0.6, 'cheer', t)

    S = [(0.0, t_q, s_hook), (t_q, t_6k, s_q), (t_6k, t_go, s_6k), (t_go, t_bal, s_feast), (t_bal, t_nap, s_balloon), (t_nap, t_75, s_nap),
         (t_75, t_kilo, s_75), (t_kilo, t_burn, s_kilo), (t_burn, t_follow, s_marathon), (t_follow, END, s_must)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boing", "t": 0.4}, {"kind": "impact", "t": T('What would happen') + 1.5}, {"kind": "pop", "t": T('So keep going') + 0.5},
            {"kind": "pop", "t": T('So keep going') + 1.0}, {"kind": "pop", "t": T('So keep going') + 1.5}, {"kind": "boing", "t": T('Your stomach stretches')},
            {"kind": "reveal", "t": T("That's nearly")}]
