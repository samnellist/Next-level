"""WWHI 32: keeping a New Year resolution. "Quitter's Day" (popularised from Strava data) = mid-January, when many people drop resolutions. Lally et al. 2010: habits took a median/average ~66 days to become automatic (range 18-254). 10 min/day reading ~ 60 h/year ~ a dozen typical books. 10,000 steps ~ 7-8 km/day ~ 2,700 km/year; London-Moscow ~2,500 km."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Theres even'); t2 = T('But what if'); t3 = T('Around day'); t4 = T('Thats how'); t5 = T('Ten minutes'); t6 = T('Ten thousand'); t7 = T('So')

    def night(c, t): rgrad(c, W / 2, 500, 1500, '#1d2a6b', '#050818'); stars(c, 120, seed=4, rect=(0, 0, W, 1100), t=t); fireworks(c, t)

    def s_hook(c, lt, t):
        night(c, t); hills(c, 1250, '#22402a', '#2d5236', seed=3)
        if lt < 1.6: draw_max(c, W / 2, 1450, 1.0, 'cheer', t); big_number(c, '2027', W / 2, 640, 170, '#ffd400')
        else: draw_max(c, W / 2, 1450, 1.0, 'tired', t); calendar(c, W / 2, 470, 0.7, 'JANUARY', 'QUIT?', head='#ff5964')
    def s_quit(c, lt, t):
        vgrad(c, '#3a2f6b', '#6a5ab0'); sofa(c, W / 2, 1350, 1.2)
        with at(c, W / 2 - 60, 1130, rot=-70, s=0.75): draw_max(c, 0, 0, 1.0, 'tired', t, expr='sleep')
        calendar(c, W / 2, 470, 0.7, 'JANUARY', '?', head='#ff5964'); label_pill(c, "QUITTER'S DAY", W / 2, 760, 70, '#ff5964', '#ffffff')
    def s_go(c, lt, t):
        road(c, 900, t, scroll=t * 0.8); draw_max(c, W / 2, 1450, 0.95, 'run', t)
        calendar(c, W / 2, 430, 0.6, 'DAY', str(1 + int(65 * ease(clamp(lt / 1.8)))), head='#06d6a0')
    def s_66(c, lt, t):
        vgrad(c, '#06d6a0', '#8af0cf'); draw_max(c, W / 2, 1450, 1.0, 'cheer', t)
        big_number(c, 'DAY 66', W / 2, 560, 170, '#ffffff'); mark(c, 860, 900, ok=True)
    def s_auto(c, lt, t):
        vgrad(c, '#4a3f70', '#2a2348'); brain(c, W / 2, 780, 1.3, t); label_pill(c, 'AUTOMATIC', W / 2, 1180, 80, '#06d6a0', '#ffffff')
    def s_books(c, lt, t):
        vgrad(c, '#fff1d6', '#ffd9a8'); n = 1 + int(11 * ease(clamp(lt / 1.8)))
        book_stack(c, 330, 1450, n, 0.9); draw_max(c, 780, 1450, 0.85, 'point', t, flip=True)
        big_number(c, f'{n} BOOKS', W / 2, 400, 110, '#ef476f')
    def s_steps(c, lt, t): route_map(c, ease(clamp(lt / 2.2)), t); label_pill(c, '10,000 STEPS A DAY', W / 2, 360, 60, '#ffd400')
    def s_yours(c, lt, t):
        night(c, t); hills(c, 1250, '#22402a', '#2d5236', seed=3); draw_max(c, W / 2, 1450, 1.0, 'think', t)
        text(c, '?', 820, 700, 200, '#ffd400', lw=14)

    S = [(0.0, t1, s_hook), (t1, t2, s_quit), (t2, t3, s_go), (t3, t4, s_66), (t4, t5, s_auto), (t5, t6, s_books), (t6, t7, s_steps), (t7, END, s_yours)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boom", "t": 0.2}, {"kind": "cheer", "t": 0.3}, {"kind": "fail", "t": 1.6}, {"kind": "whoosh", "t": T('But what if')},
            {"kind": "reveal", "t": T('Around day')}, {"kind": "pop", "t": T('Ten minutes') + 1.0}, {"kind": "flyby", "t": T('Ten thousand')}, {"kind": "boom", "t": T('So')}]
