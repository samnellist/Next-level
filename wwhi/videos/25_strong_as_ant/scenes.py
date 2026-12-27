"""WWHI 25: strong as an ant. Some ants carry ~10-50x body weight (lab studies on Asian weaver ants hold far more by grip; 50x is the commonly cited carrying figure). 75 kg x 50 ~ 3.75 t ~ car (~1.5 t) + hippo (~1.5-2 t). Square-cube law: strength ~ area, weight ~ volume."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Some ants'); t2 = T('For you'); t3 = T('a car with'); t4 = T('But heres'); t5 = T('Make an ant'); t6 = T('Its weight'); t7 = T('A giant ant'); t8 = T('Ants are only')

    def street(c, t): sky(c); skyline(c, 1150, t, seed=3); ground(c, 1150, '#9aa3b5')

    def lift(c, t, hippo_=False, num=None):
        street(c, t)
        k = (math.sin(t * 3.2) + 1) / 2; hy = 1450 - (440 + 180 * k) * 0.9
        draw_max(c, W / 2, 1450, 0.9, 'lift', t, expr='wow')
        car(c, W / 2, hy + 20, 1.3, '#ef476f')
        if hippo_: hippo(c, W / 2 - 60, hy - 90, 0.75)
        if num: big_number(c, num, W / 2, 420, 130, '#ffd400')

    def s_hook(c, lt, t): lift(c, t, hippo_=True)
    def s_50(c, lt, t):
        vgrad(c, '#bfe6a0', '#e9f7d8'); ground(c, 1250, '#7ccf5c')
        ant(c, W / 2 + math.sin(t * 2) * 40, 1180, 2.2, t)
        rrect(c, W / 2 - 140, 760, 300, 180, 30, '#ffd166', lw=6)
        big_number(c, '50×', W / 2, 460, 170, '#ff5964')
    def s_4t(c, lt, t): lift(c, t, num='~4 TONNES')
    def s_hippo(c, lt, t): lift(c, t, hippo_=True, num='CAR + HIPPO')
    def s_catch(c, lt, t):
        vgrad(c, '#4a3f70', '#2a2348'); draw_max(c, W / 2, 1450, 1.0, 'shocked', t); warn(c, W / 2, 560, 1.1)
    def s_grow(c, lt, t):
        vgrad(c, '#bfe6a0', '#e9f7d8'); ground(c, 1350, '#7ccf5c')
        k = ease(clamp(lt / 1.2)); ant(c, 600, 1300 - 80 * k, 0.6 + 2.6 * k, t)
        draw_max(c, 200, 1450, 0.6, 'shocked', t)
    def s_bars(c, lt, t):
        vgrad(c, '#1d2a6b', '#0a1240')
        bars_compare(c, W / 2, 1250, [('MUSCLE', 4, '#06d6a0'), ('WEIGHT', 8, '#ff5964')], 8, k=clamp(lt / 1.2))
        label_pill(c, 'BIGGER = WEAKER', W / 2, 420, 64, '#ffd400')
    def s_giant(c, lt, t):
        vgrad(c, '#bfe6a0', '#e9f7d8'); ground(c, 1350, '#7ccf5c')
        with at(c, W / 2, 1290, rot=6 + math.sin(t * 6) * 3): ant(c, 0, 0, 3.2, t * 0.2)
        sweat(c, W / 2 + 320, 1000, 1.3, t)
    def s_tiny(c, lt, t):
        vgrad(c, '#bfe6a0', '#e9f7d8'); ground(c, 1250, '#7ccf5c')
        for i in range(5): ant(c, 160 + i * 190, 1200 + (i % 2) * 40, 0.55, t + i)
        for i in range(5): rrect(c, 130 + i * 190, 1080 + (i % 2) * 40, 70, 50, 10, '#ffd166', lw=4, cel=False)
        magnifier(c, 760, 760, 170)

    S = [(0.0, t1, s_hook), (t1, t2, s_50), (t2, t3, s_4t), (t3, t4, s_hippo), (t4, t5, s_catch), (t5, t6, s_grow), (t6, t7, s_bars), (t7, t8, s_giant), (t8, END, s_tiny)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "impact", "t": 0.2}, {"kind": "reveal", "t": T('Some ants') + 1.0}, {"kind": "boing", "t": T('a car with') + 0.8},
            {"kind": "groan", "t": T('But heres')}, {"kind": "riser", "t": T('Make an ant')}, {"kind": "fail", "t": T('A giant ant')}]
