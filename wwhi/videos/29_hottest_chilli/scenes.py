"""WWHI 29: hottest chilli. Pepper X ~2.69 million SHU (Guinness 2023); jalapeno ~2,500-8,000 SHU. Capsaicin activates TRPV1 heat receptors. Common effects: sweating, tears, hiccups, nausea/vomiting. Casein in milk helps; water spreads the oily capsaicin. No thermal burn occurs."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Pepper X'); t2 = T('A jalapeño', 1); t4 = T('Your brain'); t5 = T('You sweat'); t6 = T('Water just'); t7 = T('Milk actually'); t8 = T('The pain is')

    def hot(c): vgrad(c, '#ff4b1f', '#ff9f43')

    def s_hook(c, lt, t):
        hot(c); flames(c, W / 2, 900, 1.6, t)
        draw_max(c, W / 2, 1450, 1.0, 'shocked', t, expr='shocked'); chilli(c, 800, 1000, 0.75, rot=30, glow_=1.0, t=t)
        big_number(c, '500×', W / 2, 470, 150, '#ffffff')
        sweat(c, W / 2, 900, 1.2, t)

    def s_px(c, lt, t):
        vgrad(c, '#3a0a10', '#7a1420'); chilli(c, W / 2, 1050, 1.6, rot=10, glow_=1.0, t=t)
        big_number(c, f'{int(2_700_000 * ease_out(clamp(lt / 1.5))):,}', W / 2, 480, 120, '#ffd400'); text(c, 'SCOVILLE', W / 2, 600, 56, '#ffffff')

    def s_jal(c, lt, t):
        vgrad(c, '#e9f7d8', '#bfe6a0'); chilli(c, W / 2, 1000, 1.1, rot=-10, color='#3fa34d', t=t)
        big_number(c, '5,000', W / 2, 480, 140, '#2f8a4f')

    def s_500(c, lt, t):
        vgrad(c, '#1d2a6b', '#0a1240')
        bars_compare(c, W / 2, 1300, [('JALAPEÑO', 1, '#3fa34d'), ('PEPPER X', 540, '#e01e37')], 540, k=clamp(lt / 1.2), h=800)
        label_pill(c, '500× HOTTER', W / 2, 330, 70, '#ffd400')

    def s_brain(c, lt, t):
        vgrad(c, '#4a3f70', '#2a2348'); brain(c, W / 2, 700, 1.3, t); flames(c, W / 2, 1450, 1.2, t)
        label_pill(c, 'FIRE ALARM!', W / 2, 400, 64, '#ff5964', '#ffffff')

    def s_sweat(c, lt, t):
        hot(c); draw_max(c, W / 2, 1450, 1.0, 'tired', t); sweat(c, W / 2, 850, 1.6, t, n=5)
        for sx in (-40, 40): line(c, [(W / 2 + sx, 940), (W / 2 + sx * 1.3, 1040 + 30 * math.sin(t * 5))], 10, '#7cc6ff', 0.8)

    def s_water(c, lt, t):
        hot(c); glass(c, 300, 1150, 1.2, 0.8, t); flames(c, 760, 1200, 1.5 + 0.3 * clamp(lt), t)
        label_pill(c, 'SPREADS IT', W / 2, 420, 64, '#ff5964', '#ffffff')

    def s_milk(c, lt, t):
        vgrad(c, '#bfe6ff', '#eafcff'); milk(c, 300, 1250, 1.4); flames(c, 760, 1200, max(0.05, 1.4 - lt), t)
        label_pill(c, 'MILK HELPS', W / 2, 420, 64, '#06d6a0', '#ffffff')

    def s_real(c, lt, t):
        vgrad(c, '#ffe3d0', '#fff2e8'); draw_max(c, W / 2, 1450, 1.0, 'shrug', t, expr='grin')
        label_pill(c, 'NO REAL BURN', W / 2, 420, 64, '#ffd400')

    S = [(0.0, t1, s_hook), (t1, t2, s_px), (t2, t4, s_jal), (t4, t5, s_brain), (t5, t6, s_sweat), (t6, t7, s_water), (t7, t8, s_milk), (t8, END, s_real)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boom", "t": 0.15}, {"kind": "riser", "t": T('Pepper X')}, {"kind": "impact", "t": 1.2}, {"kind": "fail", "t": T('You sweat')},
            {"kind": "groan", "t": T('Water just')}, {"kind": "sparkle", "t": T('Milk actually')}]
