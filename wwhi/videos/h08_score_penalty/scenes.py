"""HTG 08: penalties. Keepers read gaze, hips and run-up; pick a side early and commit; low, hard shots placed near the post are hardest to reach; keeping the body over the ball keeps it down."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

GX, GY, GS = W / 2, 1050, 1.35


def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Most people'); t2 = T('and the keeper'); t3 = T('Pick your'); t4 = T('Dont look'); t5 = T('Strike it'); t6 = T('A low'); t7 = T('Keep your body'); t8 = T('Then celebrate')

    def scene(c, t): pitch(c, 640, 1.0, t); goal(c, GX, GY, GS)

    def pen(c, lt, t, save=False, label=True):
        scene(c, t)
        kd = ease(clamp((lt - 0.15) / 0.5))
        keeper(c, GX, GY, 1.7, t, dive=kd * 0.8, side=-1 if save else 1)
        k = clamp(lt / 0.45); tx, ty = (GX - 380, GY - 40)
        if not (save and k >= 1): ball_streak(c, GX, 1780, tx, ty, k, 40, t)
        if k >= 1 and not save:
            burst(c, tx, ty, 40, 220, 14, '#ffd400', 0.9, width=10)
            if label: text(c, 'GOAL!', W / 2, 520, 180, '#ffd400', lw=16)

    def s_hook(c, lt, t): pen(c, lt, t)
    def s_stare(c, lt, t):
        scene(c, t); keeper(c, GX, GY, 1.7, t, dive=0.15 * clamp(lt), side=-1)
        draw_max(c, W / 2, 1750, 1.0, 'stand', t, look=(-1, -0.4), talk=False)
        dashed(c, [(W / 2 - 40, 1230), (GX - 380, GY - 60)], 8, '#ff5964', 0.9)
    def s_read(c, lt, t): pen(c, lt, t, save=True); mark(c, 860, 430, ok=False) if lt > 0.7 else None
    def s_pick(c, lt, t):
        scene(c, t); draw_max(c, W / 2, 1750, 1.0, 'think', t)
        label_pill(c, 'PICK EARLY', W / 2, 430, 70, '#ffd400'); poly(c, [(GX - 420, GY - 90), (GX - 330, GY - 150), (GX - 330, GY - 30)], '#ffd400', lw=5)
    def s_look(c, lt, t):
        scene(c, t); draw_max(c, W / 2, 1750, 1.0, 'stand', t, look=(0, 1), talk=False); football(c, W / 2 + 120, 1720, 40)
        label_pill(c, 'EYES ON THE BALL', W / 2, 430, 60, '#06d6a0', '#ffffff')
    def s_target(c, lt, t):
        scene(c, t); a = 0.4 + 0.3 * math.sin(t * 6)
        c.drawRect(skia.Rect(GX - 310 * GS, GY - 110, GX - 200 * GS, GY), paint('#06d6a0', a))
        c.drawRect(skia.Rect(GX + 200 * GS, GY - 110, GX + 310 * GS, GY), paint('#06d6a0', a))
        label_pill(c, 'LOW + HARD', W / 2, 430, 70, '#06d6a0', '#ffffff')
    def s_reach(c, lt, t): pen(c, lt, t, label=False); label_pill(c, 'TOO LOW TO REACH', W / 2, 430, 60, '#ffd400')
    def s_over(c, lt, t):
        pitch(c, 640, 1.0, t); draw_max(c, W / 2, 1600, 1.15, 'kick', 0.5 + min(lt, 1.0) * 0.3)
        label_pill(c, 'BODY OVER THE BALL', W / 2, 430, 56, '#ffd400')
    def s_cele(c, lt, t):
        scene(c, t); draw_max(c, W / 2, 1700, 1.0, 'cheer', t); burst(c, W / 2, 1200, 120, 420, 16, '#ffd400', 0.7, rot=t * 30)

    S = [(0.0, t1, s_hook), (t1, t2, s_stare), (t2, t3, s_read), (t3, t4, s_pick), (t4, t5, s_look), (t5, t6, s_target), (t6, t7, s_reach), (t7, t8, s_over), (t8, END, s_cele)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "whistle", "t": 0.0}, {"kind": "bang", "t": 0.1}, {"kind": "cheer", "t": 0.45}, {"kind": "groan", "t": T('and the keeper') + 0.5},
            {"kind": "bang", "t": T('A low')}, {"kind": "cheer", "t": T('Then celebrate')}]
