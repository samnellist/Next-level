"""WWHI 27: custard pool. Cornflour suspensions (oobleck/cornflour custard) are shear-thickening non-Newtonian fluids: firm under sudden force, runny under slow force. People have run across custard-filled pools (e.g. TV demos and charity runs); standing still you sink, and slow pulling is resisted."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

LV = 1150


def front(c, t, firm=0.0):
    p = skia.Path(); p.moveTo(60, LV)
    for i in range(41):
        x = 60 + i * (W - 120) / 40; p.lineTo(x, LV + math.sin(i * 0.8 + t * (1 - firm) * 4) * 10 * (1 - firm))
    p.lineTo(W - 60, H); p.lineTo(60, H); p.close(); c.drawPath(p, paint('#ffd768'))
    c.drawPath(p, paint('#e0b040', stroke=6))


def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Cornflour custard'); t2 = T('Hit it hard'); t3 = T('People have'); t4 = T('But stop moving'); t5 = T('and you start'); t6 = T('Try to climb'); t7 = T('The only way'); t8 = T('Run', 1)

    def bg(c): vgrad(c, '#ffe3b0', '#fff4dc')

    def s_run(c, lt, t):
        bg(c); custard_pool(c, LV, t, firm=1.0)
        x = W / 2 + math.sin(t * 1.5) * 200
        draw_max(c, x, LV + 30, 0.95, 'run', t)
        for k in range(3): splat(c, x - 120 - k * 90, LV + 30, 0.5, k=((t * 4 + k / 3) % 1))
        speed_lines(c, t, 12, '#ffffff', 0.5, 600, 1100, speed=2200)

    def s_weird(c, lt, t):
        bg(c); custard_pool(c, LV, t)
        draw_max(c, W / 2, LV - 20, 0.85, 'think', t); text(c, '?', 830, 520, 200, '#ff8a3c', lw=14)

    def s_hit(c, lt, t):
        bg(c); custard_pool(c, LV, t, firm=1.0)
        k = clamp(lt / 0.5); y = lerp(500, LV + 30, ease_in(k))
        draw_max(c, W / 2, y, 0.95, 'jump' if k < 1 else 'cheer', t)
        if k >= 1: burst(c, W / 2, LV + 20, 80, 300, 14, '#ffffff', 0.9, width=10); label_pill(c, 'SOLID!', W / 2, 420, 90, '#ffd400')

    def s_people(c, lt, t):
        bg(c); custard_pool(c, LV, t, firm=1.0)
        for i in range(4):
            x = (lt * 500 + i * 300) % (W + 300) - 150
            person(c, x, LV + 40, 2.2, seed=i + 2, walk=t * 3 + i)

    def sink(c, lt, t, d0, d1, pose, expr=None):
        bg(c); custard_pool(c, LV, t)
        d = lerp(d0, d1, ease(clamp(lt / 1.6)))
        draw_max(c, W / 2, LV + 30 + d, 0.95, pose, t, expr=expr)
        front(c, t)

    def s_stop(c, lt, t): sink(c, lt, t, 0, 120, 'stand', 'shocked')
    def s_sink(c, lt, t): sink(c, lt, t, 120, 300, 'shocked')
    def s_climb(c, lt, t):
        sink(c, lt, t, 300, 330, 'cheer', 'sad'); label_pill(c, 'IT GRIPS YOU', W / 2, 420, 64, '#ff5964', '#ffffff')
    def s_way(c, lt, t):
        sink(c, lt, t, 330, 330, 'shocked')

    def s_open(c, lt, t):
        sink(c, lt, t, 200, 360, 'cheer', 'shocked')
        for i in range(3): splat(c, W / 2 + (i - 1) * 160, LV + 10, 0.4, k=(t * 2 + i / 3) % 1)

    S = [(0.0, t1, s_open), (t1, t2, s_weird), (t2, t3, s_hit), (t3, t4, s_people), (t4, t5, s_stop), (t5, t6, s_sink), (t6, t7, s_climb), (t7, t8, s_way), (t8, END, s_run)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boing", "t": 0.3}, {"kind": "impact", "t": T('Hit it hard') + 0.5}, {"kind": "cheer", "t": T('People have')},
            {"kind": "groan", "t": T('and you start')}, {"kind": "whoosh", "t": T('Run', 1)}]
