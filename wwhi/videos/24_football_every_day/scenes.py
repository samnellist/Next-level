"""WWHI 24: football every day for a year. 365 h at 1 h/day (~350+ allowing rest days); academy players build up thousands of hours from childhood. Progress milestones are illustrative ("you could")."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Week one'); t2 = T('One month'); t3 = T('Three months'); t4 = T('Six months'); t5 = T('A year is'); t6 = T('Enough to boss'); t7 = T('But pros'); t8 = T('So keep going')

    def park(c, t): pitch(c, 760, 0.0, t)

    def keepy(c, lt, t, n=None, tired=False):
        park(c, t)
        ph = (t * 2.2) % 1; by = 1180 - 420 * 4 * ph * (1 - ph)
        draw_max(c, W / 2, 1450, 1.0, 'kick' if not tired else 'tired', t * 1.6 if not tired else t, expr='tired' if tired else 'determined')
        football(c, W / 2 + 120, by if not tired else 1430, 44, rot=t * 400)
        if n is not None: big_number(c, str(n), W / 2, 560, 160, '#ffd400')

    def s_hook(c, lt, t):
        # split screen: DAY 1 (top) vs DAY 365 (bottom)
        c.save(); c.clipRect(skia.Rect(0, 0, W, H / 2))
        with at(c, 0, -500): park(c, t); draw_max(c, W / 2, 1450, 0.85, 'tired', t, expr='tired'); football(c, W / 2 + 160, 1440, 40); sweat(c, W / 2 - 50, 1020, 1.0, t)
        c.restore()
        c.save(); c.clipRect(skia.Rect(0, H / 2, W, H)); c.translate(0, 300)
        park(c, t); ph = (t * 2.6) % 1
        draw_max(c, W / 2, 1450, 0.85, 'kick', t * 1.9, expr='determined'); football(c, W / 2 + 110, 1220 - 380 * 4 * ph * (1 - ph), 40, rot=t * 500)
        c.restore()
        line(c, [(0, H / 2), (W, H / 2)], 12, '#ffffff')
        label_pill(c, 'DAY 1', 170, 400, 70, '#ff5964', '#ffffff'); label_pill(c, 'DAY 365', 210, H / 2 + 90, 70, '#06d6a0', '#ffffff')
    def s_w1(c, lt, t):
        keepy(c, lt, t, tired=True); sweat(c, W / 2 - 60, 900, 1.2, t)
        calendar(c, 230, 420, 0.5, 'WEEK', '1', head='#ef476f'); big_number(c, '10', 820, 560, 150, '#ffd400')
    def s_m1(c, lt, t):
        keepy(c, lt, t, n=None); calendar(c, 230, 420, 0.5, 'MONTH', '1', head='#06d6a0'); big_number(c, '50', 820, 560, 150, '#ffd400')
    def s_m3(c, lt, t):
        park(c, t); draw_max(c, W / 2, 1450, 1.0, 'kick', t * 1.6, flip=True)
        football(c, W / 2 - 300 - (t * 1.6 % 1.4) * 300, 1250 - (t * 1.6 % 1.4) * 200, 40, rot=t * 500)
        calendar(c, 230, 420, 0.5, 'MONTH', '3', head='#06d6a0'); label_pill(c, 'WEAK FOOT: ON', 760, 600, 64, '#06d6a0', '#ffffff')
    def s_m6(c, lt, t):
        park(c, t); speed_lines(c, t, 18, '#ffffff', 0.4, 900, 1500, speed=2600)
        draw_max(c, W / 2, 1450, 0.95, 'run', t); battery(c, 830, 560, 0.9, 1.0)
        calendar(c, 230, 420, 0.5, 'MONTH', '6', head='#06d6a0')
    def s_year(c, lt, t):
        vgrad(c, '#1d2a6b', '#0a1240'); stopwatch(c, W / 2, 760, 220, '350+', hand=ease_out(clamp(lt / 1.5)))
        big_number(c, 'HOURS', W / 2, 1110, 110, '#ffffff')
    def s_sunday(c, lt, t):
        park(c, t)
        for i in range(3): player(c, 160 + i * 140, 1250, 0.7, seed=i, kit='#4361ee', t=t, tired=0.6, run=False)
        draw_max(c, 760, 1450, 1.0, 'cheer', t); trophy(c, 760, 760, 0.9)
        label_pill(c, 'SUNDAY LEAGUE', W / 2, 400, 64, '#ffd400')
    def s_pros(c, lt, t):
        pitch(c, 700, 1.0, t); crowd(c, 520, 700, 60, t, jump=0.3, s0=0.25, s1=0.4)
        player(c, W / 2, 1450, 4.0, seed=3, kit='#ef233c', t=t)
        label_pill(c, 'THOUSANDS OF HOURS', W / 2, 400, 60, '#ffd400'); calendar(c, 860, 820, 0.45, 'SINCE AGE', '6', head='#ef476f')

    S = [(0.0, t1, s_hook), (t1, t2, s_w1), (t2, t3, s_m1), (t3, t4, s_m3), (t4, t5, s_m6), (t5, t6, s_year), (t6, t7, s_sunday), (t7, t8, s_pros), (t8, END, s_hook)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "pop", "t": 0.3}, {"kind": "pop", "t": 0.75}, {"kind": "groan", "t": T('Week one') + 0.4}, {"kind": "whoosh", "t": T('Three months') + 0.3},
            {"kind": "reveal", "t": T('A year is')}, {"kind": "cheer", "t": T('Enough to boss')}, {"kind": "applause", "t": T('But pros')}]
