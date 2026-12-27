"""HTG 04: sprint start. Forward lean and horizontal force application in early acceleration, low body position for the first steps, strong arm drive, gradual rise to upright running."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Most people'); t2 = T('Instead'); t3 = T('Stay low'); t4 = T('Drive your'); t5 = T('Then rise'); t6 = T('Thats how'); t7 = T('Now race')

    def track(c, t, sc): track_side(c, 1300, t_scroll=sc, lanes=2, px_per_m=60)

    def race(c, lt, t, win=True):
        track(c, t, lt * 8)
        speed_lines(c, t, 14, '#ffffff', 0.35, 900, 1500, speed=2400)
        mx = 300 + (260 if win else -120) * clamp(lt / 1.5)
        for i, sd in enumerate((2, 5)):
            person(c, 640 + (-260 if win else 160) * clamp(lt / 1.5) + i * 230, 1330 - i * 30, 2.4, seed=sd, walk=t * 3 + i)
        lean = 0 if not win else lerp(25, 0, clamp(lt / 1.5))
        with at(c, mx, 1420, rot=lean): draw_max(c, 0, 0, 0.85, 'run' if win else 'walk', t)
        if win and lt > 1.0: label_pill(c, 'WIN!', W / 2, 460, 100, '#ffd400')

    def s_hook(c, lt, t): race(c, lt, t)
    def s_pop(c, lt, t): race(c, lt, t, win=False); mark(c, 860, 430, ok=False) if lt > 1.0 else None
    def s_lean(c, lt, t):
        track(c, t, 0)
        with at(c, 420, 1420, rot=30): draw_max(c, 0, 0, 0.95, 'run', t * 0.6)
        line(c, [(470, 1440), (240, 1440)], 14, '#ffd400'); poly(c, [(210, 1440), (260, 1410), (260, 1470)], '#ffd400')
        label_pill(c, 'PUSH BACK', W / 2, 430, 70, '#ffd400')
    def s_low(c, lt, t):
        track(c, t, lt * 4)
        with at(c, 420, 1420, rot=28): draw_max(c, 0, 0, 0.95, 'run', t)
        label_pill(c, 'STAY LOW', W / 2, 430, 70, '#06d6a0', '#ffffff')
    def s_arms(c, lt, t):
        track(c, t, lt * 6)
        with at(c, 480, 1420, rot=15): draw_max(c, 0, 0, 0.95, 'run', t * 1.3)
        label_pill(c, 'ARMS', 300, 430, 60, '#ffd400'); label_pill(c, 'SHORT STRIDES', 700, 560, 56, '#ffffff')
    def s_rise(c, lt, t):
        track(c, t, lt * 8)
        with at(c, 480, 1420, rot=lerp(28, 0, ease(clamp(lt / 1.8)))): draw_max(c, 0, 0, 0.95, 'run', t)
        label_pill(c, 'RISE SLOWLY', W / 2, 430, 64, '#ffd400')
    def s_pro(c, lt, t):
        track(c, t, lt * 8); sprinter(c, 420 + lt * 120, 1420, 1.2, t, crouch=lt < 0.5)
        label_pill(c, 'LIKE THE PROS', W / 2, 430, 64, '#ffffff', INK)

    S = [(0.0, t1, s_hook), (t1, t2, s_pop), (t2, t3, s_lean), (t3, t4, s_low), (t4, t5, s_arms), (t5, t6, s_rise), (t6, t7, s_pro), (t7, END, s_hook)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "bang", "t": 0.05}, {"kind": "cheer", "t": 1.0}, {"kind": "fail", "t": T('Most people') + 1.2}, {"kind": "whoosh", "t": T('Instead')}, {"kind": "bang", "t": T('Now race')}]
