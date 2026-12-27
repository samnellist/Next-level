"""WWHI 26: fast bowling. Beginners ~50-60 mph; club quicks ~70; international pace ~85-90 mph; fastest recorded delivery Shoaib Akhtar 161.3 km/h (100.2 mph), World Cup 2003 v England. At 100 mph the ball reaches the batter in ~0.4 s."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Most beginners'); t2 = T('Practise your'); t3 = T('and after a year'); t4 = T('Top pros'); t5 = T('The fastest ball'); t6 = T('Shoaib'); t7 = T('The batter'); t8 = T('So how fast')

    def delivery(c, lt, t, mph, vmax=110, label=None, crash=True):
        cricket_pitch(c, 720, t)
        stumps(c, W / 2, 900, 0.7, hit=ease_out(clamp((lt % 1.6 - 0.55) / 0.3)) if crash else 0)
        k = clamp((lt % 1.6) / 0.55)
        draw_max(c, W / 2 - 40, 1700, 1.05, 'bowl', t, flip=True)
        if k < 1: ball_streak_c(c, W / 2 + 60, 1250, W / 2, 860, k)
        speedo(c, 840, 400, 140, mph * min(1, lt / 0.8), vmax=vmax, unit='mph')
        if label: label_pill(c, label, 260, 400, 56, '#ffd400')

    def ball_streak_c(c, x0, y0, x1, y1, k):
        for i in range(8):
            q = i / 8; c.drawCircle(lerp(x0, x1, k * q), lerp(y0, y1, k * q), 18 * q + 4, paint('#ffffff', 0.25 * q))
        cricket_ball(c, lerp(x0, x1, k), lerp(y0, y1, k), lerp(26, 16, k))

    def s_hook(c, lt, t): delivery(c, lt, t, 100.2)
    def s_beg(c, lt, t): delivery(c, lt, t, 55, label='BEGINNER', crash=False)
    def s_train(c, lt, t):
        cricket_pitch(c, 720, t); draw_max(c, W / 2, 1500, 1.0, 'run' if lt < 1.2 else 'bowl', t)
        for i, lab in enumerate(('RUN-UP', 'ACTION', 'CORE')):
            if lt > i * 0.9: label_pill(c, lab, W / 2, 380 + i * 120, 60, ['#ffd400', '#06d6a0', '#ff8a3c'][i])
    def s_club(c, lt, t): delivery(c, lt, t, 70, label='CLUB')
    def s_pro(c, lt, t): delivery(c, lt, t, 88, label='PRO')
    def s_q(c, lt, t):
        vgrad(c, '#4a3f70', '#2a2348'); burst(c, W / 2, 800, 100, 420, 16, '#ffd400', 0.8, rot=t * 20)
        draw_max(c, W / 2, 1450, 1.0, 'shocked', t)
    def s_shoaib(c, lt, t):
        vgrad(c, '#0f5132', '#1b7a4a'); speedo(c, W / 2, 820, 270, 100.2 * ease_out(clamp(lt / 2.0)), vmax=110, unit='mph')
        calendar(c, 220, 400, 0.5, 'YEAR', '2003', head='#06d6a0'); label_pill(c, 'SHOAIB AKHTAR', W / 2, 1200, 64, '#ffd400')
    def s_batter(c, lt, t):
        cricket_pitch(c, 720, t)
        person(c, W / 2, 1100, 1.2, seed=6, arms_up=0.2)
        k = clamp((lt % 1.2) / 0.4); ball_streak_c(c, W / 2 + 40, 1750, W / 2 + 20, 1000, k)
        stopwatch(c, 840, 400, 120, '0.4 s', hand=0.4)

    S = [(0.0, t1, s_hook), (t1, t2, s_beg), (t2, t3, s_train), (t3, t4, s_club), (t4, t5, s_pro), (t5, t6, s_q), (t6, t7, s_shoaib), (t7, t8, s_batter), (t8, END, s_hook)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "flyby", "t": 0.2}, {"kind": "bang", "t": 0.55}, {"kind": "whoosh", "t": T('Practise your')}, {"kind": "bang", "t": T('and after a year') + 0.55},
            {"kind": "bang", "t": T('Top pros') + 0.55}, {"kind": "riser", "t": T('The fastest ball')}, {"kind": "impact", "t": T('Shoaib') + 1.8}, {"kind": "flyby", "t": T('The batter')}]
