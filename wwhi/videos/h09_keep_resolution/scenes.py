"""HTG 09: keeping a resolution. Start tiny (tiny-habits approach), anchor to an existing routine (implementation intentions), track it, "never miss twice"; Lally et al. 2010: ~66 days on average for a habit to become automatic, not the 21-day myth."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Most people'); t2 = T('no sugar'); t3 = T('and theyve'); t4 = T('Instead'); t5 = T('Tie it'); t6 = T('Tick it'); t7 = T('It takes'); t8 = T('Day one')

    def night(c, t): rgrad(c, W / 2, 500, 1500, '#1d2a6b', '#050818'); stars(c, 120, seed=6, rect=(0, 0, W, 1100), t=t); fireworks(c, t, seed=3)

    def s_hook(c, lt, t):
        night(c, t); tick_grid(c, W / 2, 380, int(min(28, lt * 18)), s=0.9)
        draw_max(c, W / 2, 1500, 0.9, 'cheer', t)
    def s_big(c, lt, t):
        gym(c, 1300); draw_max(c, W / 2, 1450, 1.0, 'lift', t * 0.6, expr='tired')
        k = (math.sin(t * 0.6 * 3.2) + 1) / 2; dumbbell(c, W / 2, 1450 - (440 + 180 * k), 2.2, rot=math.sin(t * 9) * 8)
        sweat(c, W / 2, 900, 1.3, t); label_pill(c, 'TOO BIG', W / 2, 420, 80, '#ff5964', '#ffffff')
    def s_sugar(c, lt, t):
        vgrad(c, '#ffd6e8', '#fff2f8'); cake(c, W / 2, 1050, 2.0); mark(c, W / 2 + 230, 760, ok=False, s=1.3)
    def s_feb(c, lt, t):
        vgrad(c, '#3a2f6b', '#6a5ab0'); sofa(c, W / 2, 1350, 1.2)
        with at(c, W / 2 - 60, 1130, rot=-70, s=0.75): draw_max(c, 0, 0, 1.0, 'tired', t, expr='sleep')
        calendar(c, W / 2, 470, 0.7, 'FEBRUARY', 'QUIT', head='#ff5964')
    def s_tiny(c, lt, t):
        vgrad(c, '#bff1ff', '#eafcff'); draw_max(c, 330, 1450, 0.95, 'flex', t); stopwatch(c, 780, 800, 180, '2 MIN', hand=2 / 60)
        label_pill(c, 'START TINY', W / 2, 400, 80, '#06d6a0', '#ffffff')
    def s_tie(c, lt, t):
        vgrad(c, '#bff1ff', '#eafcff'); toothbrush(c, 300, 820, 1.4)
        line(c, [(520, 820), (680, 820)], 14, '#ffd400'); poly(c, [(720, 820), (670, 785), (670, 855)], '#ffd400', lw=4)
        stopwatch(c, 850, 820, 120, '2 MIN', hand=2 / 60); draw_max(c, W / 2, 1600, 0.75, 'point', t)
        label_pill(c, 'AFTER YOU BRUSH', W / 2, 420, 64, '#ffd400')
    def s_tick(c, lt, t):
        vgrad(c, '#1d2a6b', '#0a1240'); tick_grid(c, W / 2, 600, int(min(28, 5 + lt * 9)), miss=(9,), s=1.1)
        label_pill(c, 'NEVER MISS TWICE', W / 2, 400, 70, '#ffd400')
    def s_66(c, lt, t):
        vgrad(c, '#06d6a0', '#8af0cf'); big_number(c, '66 DAYS', W / 2, 640, 170, '#ffffff')
        text(c, '21', W / 2, 1000, 150, '#ffffff', a=0.8); line(c, [(W / 2 - 120, 960), (W / 2 + 120, 900)], 18, '#ff5964')

    S = [(0.0, t1, s_hook), (t1, t2, s_big), (t2, t3, s_sugar), (t3, t4, s_feb), (t4, t5, s_tiny), (t5, t6, s_tie), (t6, t7, s_tick), (t7, t8, s_66), (t8, END, s_hook)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boom", "t": 0.2}, {"kind": "cheer", "t": 0.4}, {"kind": "groan", "t": T('Most people') + 0.8}, {"kind": "fail", "t": T('and theyve')},
            {"kind": "sparkle", "t": T('Instead')}, {"kind": "pop", "t": T('Tick it') + 0.4}, {"kind": "reveal", "t": T('It takes')}, {"kind": "boom", "t": T('Day one')}]
