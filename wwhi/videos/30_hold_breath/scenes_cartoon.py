"""WWHI 30: training breath-holds. Untrained people typically manage ~30-90 s; the urge to breathe is driven mainly by rising CO2. Trained freedivers commonly hold 5+ min static; the AIDA static apnea record is over 11 minutes (11:35, Stephane Mifsud, 2009). Never practise breath-holding in water alone (shallow water blackout)."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Most people'); t2 = T('That burning'); t3 = T('Its carbon'); t4 = T('If you trained'); t5 = T('and freedivers'); t6 = T('The world record'); t7 = T('But never'); t8 = T('So how long')

    def deep(c, lt, t, val, hand):
        underwater(c, t, top='#1fa3d6', bot='#06324f')
        with at(c, W / 2, 1150 + math.sin(t * 1.5) * 20, rot=-10): draw_max(c, 0, 0, 0.95, 'jump', 0.3, expr='determined', talk=False)
        bubbles(c, W / 2 + 30, 650, t, n=6)
        stopwatch(c, 840, 380, 120, val, hand=hand)

    def s_hook(c, lt, t):
        vgrad(c, '#ffd6e8', '#fff2f8'); draw_max(c, W / 2, 1300, 1.0, 'shocked', t, talk=False)
        circle(c, W / 2 - 80, 1300 - 470, 40, '#ff9aa2', ink=False, cel=False, a=0.7); circle(c, W / 2 + 80, 1300 - 470, 40, '#ff9aa2', ink=False, cel=False, a=0.7)
    def s_untrained(c, lt, t):
        vgrad(c, '#ffe3d0', '#fff2e8'); draw_max(c, 330, 1450, 0.95, 'shocked', t, talk=False)
        v = int(30 + 60 * ease(clamp(lt / 2.6))); stopwatch(c, 780, 800, 190, f'{v}s', hand=v / 120)
        label_pill(c, '30 – 90 SECONDS', W / 2, 400, 60, '#ffd400')
    def s_burn(c, lt, t):
        vgrad(c, '#4a3f70', '#2a2348'); lungs(c, W / 2, 900, 1.6, k=1.0, co2=0.0); label_pill(c, 'NOT LOW OXYGEN', W / 2, 400, 60, '#ffffff', INK)
    def s_co2(c, lt, t):
        vgrad(c, '#4a3f70', '#2a2348'); lungs(c, W / 2, 900, 1.6, k=1.0, co2=clamp(lt / 1.5)); label_pill(c, 'CO2 BUILDS UP', W / 2, 400, 60, '#ff5964', '#ffffff')
    def s_train(c, lt, t):
        vgrad(c, '#bff1ff', '#eafcff'); draw_max(c, 330, 1450, 0.95, 'flex', t, talk=False)
        m = 1 + int(4 * ease(clamp(lt / 1.8))); stopwatch(c, 760, 800, 180, f'{m}:00', hand=m / 6); label_pill(c, 'DAY BY DAY', 760, 1060, 54, '#06d6a0', '#ffffff')
    def s_five(c, lt, t): deep(c, lt, t, f'{int(5 * ease_out(clamp(lt / 1.6)))}:00', 0.42)
    def s_record(c, lt, t):
        vgrad(c, '#1d2a6b', '#0a1240'); trophy(c, W / 2, 1100, 1.2); big_number(c, '11+ MIN', W / 2, 520, 160, '#ffd400')
    def s_never(c, lt, t):
        sea_surface(c, 1000, t); warn(c, W / 2, 640, 1.2)
        draw_max(c, 300, 1500, 0.8, 'point', t); draw_max(c, 780, 1500, 0.8, 'wave', t + 1, flip=True)
        label_pill(c, 'NEVER ALONE', W / 2, 360, 70, '#ff5964', '#ffffff')

    S = [(0.0, t1, s_hook), (t1, t2, s_untrained), (t2, t3, s_burn), (t3, t4, s_co2), (t4, t5, s_train), (t5, t6, s_five), (t6, t7, s_record), (t7, t8, s_never), (t8, END, s_hook)]
    return seg(S, END)


def EXTRAS(ctx):
    return [{'kind': 'timer', 'a': 1.0, 'b': ctx.total, 't': [1.0, ctx.total], 'v': [0.0, ctx.total - 1.0], 'x': W / 2, 'y': 1590}]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "portal", "t": 0.1}, {"kind": "riser", "t": T('Most people')}, {"kind": "impact", "t": T('Its carbon')}, {"kind": "reveal", "t": T('and freedivers') + 0.5},
            {"kind": "applause", "t": T('The world record')}, {"kind": "whistle", "t": T('But never')}]
