"""HTG 01: curl a free kick. Off-centre strike with the inside of the foot imparts sidespin; the Magnus effect deflects the ball (air pushed one way, ball moves the other)."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

GX, GY, GS = W / 2, 1000, 1.25


def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Most people'); t2 = T('Instead'); t3 = T('Wrap your'); t4 = T('That puts'); t5 = T('Aim outside'); t6 = T('Top bins')

    def scene(c, t):
        pitch(c, 640, 1.0, t); goal(c, GX, GY, GS)
        for i in range(4): player(c, GX - 180 + i * 120, 1320, 1.9, seed=i, kit='#ef233c', t=t, run=False)

    def curl(c, lt, t, label=True):
        scene(c, t)
        k = clamp((lt % 2.2) / 1.1); p0, p1, p2 = (GX - 60, 1760), (GX + 640, 1250), (GX + 330, GY - 300)
        if k > 0: dashed(c, [bez(p0, p1, p2, q / 20) for q in range(int(k * 20) + 1)], 6, '#ffffff', 0.7)
        x, y = bez(p0, p1, p2, k); football(c, x, y, lerp(46, 22, k), rot=t * 900)
        if k >= 1:
            burst(c, *p2, 40, 220, 14, '#ffd400', 0.9, width=10)
            if label: label_pill(c, 'TOP BINS!', W / 2, 470, 90, '#ffd400')

    def s_hook(c, lt, t): curl(c, lt, t)
    def s_fail(c, lt, t):
        scene(c, t)
        k = clamp(lt / 0.6); x, y = lerp(GX, GX - 20, k), lerp(1760, 1210, k)
        if k < 1: football(c, x, y, lerp(46, 28, k), rot=t * 600)
        else: football(c, GX - 40 + (lt - 0.6) * 300, 1210 + (lt - 0.6) * 500, 30); burst(c, GX - 20, 1210, 30, 160, 10, '#ffffff', 0.8)
        if lt > 0.7: mark(c, 870, 420, ok=False)
    def s_off(c, lt, t):
        vgrad(c, '#1b7a4a', '#0f5132')
        football(c, W / 2, 820, 260, rot=0)
        c.drawCircle(W / 2 + 150, 880, 28, paint('#ff5964')); c.drawCircle(W / 2 + 150, 880, 28, paint(INK, stroke=5))
        dashed(c, [(W / 2 + 520, 1100), (W / 2 + 180, 900)], 10, '#ffd400', 1.0)
        label_pill(c, 'OFF-CENTRE', W / 2, 430, 70, '#ffd400'); label_pill(c, 'INSIDE OF FOOT', W / 2, 1220, 56, '#ffffff')
    def s_wrap(c, lt, t):
        pitch(c, 640, 0.0, t); draw_max(c, W / 2 - 60, 1500, 1.05, 'kick', 0.62 + (lt % 1.4) * 0.4)
        football(c, W / 2 + 200, 1300, 44, rot=t * 900)
        arc(c, W / 2 + 120, 1330, 110, 70, 200, 200, 10, '#ffd400')
    def s_spin(c, lt, t):
        vgrad(c, '#4fb3ff', '#cfeaff')
        football(c, W / 2, 800, 180, rot=t * 720)
        arc(c, W / 2, 800, 230, 230, t * 400, 260, 12, '#ffffff', 0.8)
        for i in range(3):
            y = 600 + i * 200; dashed(c, [(W / 2 + 260, y), (W / 2 + 520, y - 60)], 8, '#ffffff', 0.9)
        k = ease(clamp(lt / 1.2)); line(c, [(W / 2 - 220, 800), (W / 2 - 220 - 200 * k, 800)], 18, '#ffd400')
        poly(c, [(W / 2 - 440 * k - 20, 800), (W / 2 - 400 * k, 760), (W / 2 - 400 * k, 840)], '#ffd400', lw=4) if k > 0.3 else None
        label_pill(c, 'AIR →', W / 2 + 380, 430, 56, '#ffffff'); label_pill(c, '← BALL', W / 2 - 300, 1120, 56, '#ffd400')
    def s_aim(c, lt, t):
        scene(c, t)
        dashed(c, [(GX - 60, 1760), (GX + 520, GY - 300)], 8, '#ff5964', 0.9)
        curl(c, lt, t, label=False)

    S = [(0.0, t1, s_hook), (t1, t2, s_fail), (t2, t3, s_off), (t3, t4, s_wrap), (t4, t5, s_spin), (t5, t6, s_aim), (t6, END, s_hook)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "whoosh", "t": 0.1}, {"kind": "cheer", "t": 1.1}, {"kind": "bang", "t": T('Most people') + 0.6}, {"kind": "groan", "t": T('Most people') + 0.8},
            {"kind": "whoosh", "t": T('Wrap your')}, {"kind": "cheer", "t": T('Aim outside') + 1.1}]
