"""WWHI 20: Save the fastest shot ever. Ronny Heberson's 2006 free kick (Sporting CP), widely reported at ~211 km/h
(58.6 m/s). From the penalty spot (11 m) that arrives in ~0.19 s. Studies of penalty saves: keepers need roughly half a
second to react and reach the corner, which is why they commit before the kick."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def build(ctx):
    T = ctx.T
    t_q = T('What would happen'); t_2006 = T('In 2006'); t_spot = T('From the penalty'); t_two = T('a ball that fast'); t_dive = T('But to spot')
    t_half = T('a keeper needs'); t_brain = T('So by the time'); t_in = T("it's already in"); t_guess = T("That's why keepers"); t_follow = T('Follow for'); t_lr = T('Would you dive'); END = ctx.total

    def goal_view(c, t):
        pitch(c, 640, 1.0, t)
        goal(c, W / 2, 1180, 1.6)

    def s_hook(c, lt, t):
        goal_view(c, t)
        keeper(c, W / 2, 1180, 2.0, t, dive=ease(clamp((lt - 0.4) / 0.6)) * 0.8, side=-1)
        k = clamp(lt / 0.35)
        ball_streak(c, W / 2 + 80, 1800, W / 2 + 380, 820, k, 40, t)
        if lt > 0.35: burst(c, W / 2 + 380, 820, 40, 200, 12, '#ffffff', 0.9, width=8)

    def s_q(c, lt, t):
        goal_view(c, t)
        draw_max(c, W / 2, 1420, 0.9, 'shocked', t)
        with at(c, W / 2, 1420, s=0.9):
            for sx in (-1, 1): circle(c, sx * 108, -470, 20, '#ffd166', lw=4, cel=False)

    def s_2006(c, lt, t):
        pitch(c, 640, 0.0, t)
        calendar(c, 230, 420, 0.55, 'YEAR', '2006', head='#06d6a0')
        speedo(c, W / 2, 900, 260, 211 * ease_out(clamp(lt / 1.6)), vmax=240)
        label_pill(c, 'RONNY HEBERSON', W / 2, 1250, 54, '#ffd400')

    def s_spot(c, lt, t):
        goal_view(c, t)
        football(c, W / 2, 1600, 40)
        label_pill(c, '11 m', W / 2, 1480, 56, '#ffffff')

    def s_two(c, lt, t):
        goal_view(c, t)
        keeper(c, W / 2, 1180, 2.0, t)
        k = clamp(lt / 0.4)
        ball_streak(c, W / 2, 1650, W / 2 - 380, 840, k, 40, t)
        stopwatch(c, 860, 420, 120, '0.19 s', hand=0.19)

    def s_dive(c, lt, t):
        goal_view(c, t)
        keeper(c, W / 2, 1180, 2.0, t, dive=ease(clamp(lt / 1.4)), side=1)

    def s_half(c, lt, t):
        vgrad(c, '#1d2a6b', '#0a1240')
        stopwatch(c, 300, 760, 190, '0.19 s', hand=0.19)
        stopwatch(c, 780, 760, 190, '0.5 s', hand=0.5)
        text(c, 'BALL', 300, 1020, 56, '#ffffff'); text(c, 'KEEPER', 780, 1020, 56, '#ffffff')

    def s_brain(c, lt, t):
        vgrad(c, '#4a3f70', '#2a2348')
        brain(c, W / 2, 760, 1.3, t)
        label_pill(c, 'DIVE!', W / 2, 420, 90, '#ff5964', '#ffffff')

    def s_in(c, lt, t):
        goal_view(c, t)
        keeper(c, W / 2, 1180, 2.0, t, dive=0.25, side=1)
        football(c, W / 2 - 380, 840, 40, rot=0)
        burst(c, W / 2 - 380, 840, 60, 260, 14, '#ffd400', 0.9, width=10)
        text(c, 'GOAL!', W / 2, 520, 170, '#ffd400', lw=16)

    def s_guess(c, lt, t):
        goal_view(c, t)
        keeper(c, W / 2, 1180, 2.0, t, dive=ease(clamp(lt / 0.8)) * 0.9, side=-1)
        football(c, W / 2, 1600, 40)
        label_pill(c, 'GUESS EARLY', W / 2, 420, 64, '#06d6a0', '#ffffff')

    def s_lr(c, lt, t):
        goal_view(c, t)
        for sx, lab in ((-1, 'LEFT'), (1, 'RIGHT')):
            with at(c, W / 2 + sx * 300, 900): poly(c, [(sx * 90, 0), (0, -60), (0, -24), (-sx * 90, -24), (-sx * 90, 24), (0, 24), (0, 60)], '#ffd400', lw=6)
            text(c, lab, W / 2 + sx * 300, 1000, 60, '#ffffff')
        draw_max(c, W / 2, 1420, 0.8, 'shrug', t)

    S = [(0.0, t_q, s_hook), (t_q, t_2006, s_q), (t_2006, t_spot, s_2006), (t_spot, t_two, s_spot), (t_two, t_dive, s_two), (t_dive, t_half, s_dive),
         (t_half, t_brain, s_half), (t_brain, t_in, s_brain), (t_in, t_guess, s_in), (t_guess, t_follow, s_guess), (t_follow, END, s_lr)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boom", "t": 0.3}, {"kind": "cheer", "t": 0.4}, {"kind": "impact", "t": T('In 2006') + 2.5}, {"kind": "boom", "t": T('a ball that fast') + 0.3},
            {"kind": "fail", "t": T("it's already in")}, {"kind": "cheer", "t": T("it's already in")}]
