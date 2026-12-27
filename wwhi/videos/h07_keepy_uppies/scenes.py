"""HTG 07: keepy-uppies coaching basics: locked ankle, toes slightly up, strike with the laces, soft touches to about waist height, eyes on the ball, stay on your toes; progress from a bounce between touches to none."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Most people'); t2 = T('Instead'); t3 = T('Hit the ball'); t4 = T('Keep your eyes'); t5 = T('Start with'); t6 = T('then take'); t7 = T('Ten')

    def park(c, t): pitch(c, 760, 0.0, t)

    def keepy(c, lt, t, n=None, waist=False, bounce=False):
        park(c, t); ph = (t * 2.0) % 1
        if bounce:
            by = 1440 - 200 * abs(math.sin(ph * math.pi * 2))
        else:
            by = 1180 - 300 * 4 * ph * (1 - ph)
        draw_max(c, W / 2, 1450, 1.0, 'kick', t * 1.4, look=(0.3, -0.6))
        football(c, W / 2 + 110, by, 44, rot=t * 400)
        if waist: dashed(c, [(80, 1180 - 300), (W - 80, 1180 - 300)], 6, '#ffd400', 0.9); text(c, 'WAIST', 160, 860, 44, '#ffd400')
        if n is not None: big_number(c, str(n), W / 2, 520, 180, '#ffd400')

    def s_hook(c, lt, t): keepy(c, lt, t, n=min(100, int(lt * 45) + 1))
    def s_hard(c, lt, t):
        park(c, t); draw_max(c, W / 2, 1450, 1.0, 'kick', 0.62 if lt < 0.4 else 1.0, expr='shocked' if lt > 0.4 else None)
        k = clamp((lt - 0.2) / 0.8); football(c, lerp(W / 2 + 140, W + 100, k), lerp(1350, 300, k), 44, rot=t * 900)
        mark(c, 860, 430, ok=False) if lt > 0.8 else None
    def s_lock(c, lt, t):
        vgrad(c, '#1b7a4a', '#0f5132'); shoe(c, W / 2 + 80, 1000, 2.2, rot=-15, lock=True); label_pill(c, 'TOES UP', W / 2, 430, 70, '#ffd400')
    def s_laces(c, lt, t): keepy(c, lt, t, waist=True)
    def s_eyes(c, lt, t): keepy(c, lt, t); label_pill(c, 'EYES ON THE BALL', W / 2, 430, 60, '#06d6a0', '#ffffff')
    def s_bounce(c, lt, t): keepy(c, lt, t, bounce=True); label_pill(c, '1 BOUNCE', W / 2, 430, 70, '#ffd400')
    def s_nobounce(c, lt, t): keepy(c, lt, t); label_pill(c, 'NO BOUNCE', W / 2, 430, 70, '#06d6a0', '#ffffff')
    def s_count(c, lt, t): keepy(c, lt, t, n=[10, 20, 50][min(2, int(lt / 0.4))])

    S = [(0.0, t1, s_hook), (t1, t2, s_hard), (t2, t3, s_lock), (t3, t4, s_laces), (t4, t5, s_eyes), (t5, t6, s_bounce), (t6, t7, s_nobounce), (t7, END, s_count)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "pop", "t": 0.1}, {"kind": "pop", "t": 0.6}, {"kind": "pop", "t": 1.1}, {"kind": "bang", "t": T('Most people') + 0.25}, {"kind": "fail", "t": T('and the ball')},
            {"kind": "pop", "t": T('Ten')}, {"kind": "pop", "t": T('Twenty')}, {"kind": "cheer", "t": T('Fifty')}]
