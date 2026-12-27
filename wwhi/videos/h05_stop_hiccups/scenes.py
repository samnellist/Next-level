"""HTG 05: hiccups = involuntary diaphragm spasm followed by sudden closure of the vocal cords (the "hic"). Breath-holding and sipping cold water are common remedies; evidence is limited, and most bouts stop on their own."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Hiccups are'); t2 = T('and your vocal'); t3 = T('Hic'); t4 = T('Try this'); t5 = T('then breathe out'); t6 = T('Or sip'); t7 = T('Doctors'); t8 = T('And most')

    def bg(c): vgrad(c, '#d6f0ff', '#f2fbff')

    def hic(c, lt, t, n_label=True):
        bg(c); ph = (t % 0.9) / 0.9; j = math.sin(clamp(ph / 0.25) * math.pi) if ph < 0.25 else 0
        draw_max(c, W / 2, 1450 - 120 * j, 1.0, 'shocked', t, talk=False)
        if j > 0.2:
            label_pill(c, 'HIC!', W / 2 + 260, 650 - 60 * j, 90, '#ffd400'); burst(c, W / 2, 900 - 120 * j, 80, 200, 10, '#ffffff', 0.6)

    def s_hook(c, lt, t): hic(c, lt, t)
    def s_dia(c, lt, t):
        vgrad(c, '#4a3f70', '#2a2348'); lungs(c, W / 2, 800, 1.5)
        w = 20 * math.sin(t * 14) if (t % 0.9) < 0.3 else 0
        arc(c, W / 2, 1180 + w, 380, 120, 180, 180, 22, '#ff8a3c'); label_pill(c, 'DIAPHRAGM', W / 2, 1380, 64, '#ff8a3c', '#ffffff')
    def s_cords(c, lt, t):
        vgrad(c, '#4a3f70', '#2a2348'); k = abs(math.sin(t * 3.5)) ** 4
        for sx in (-1, 1): line(c, [(W / 2 + sx * 260, 600), (W / 2 + sx * lerp(140, 8, k), 1100)], 40, '#ff8fa3')
        label_pill(c, 'SNAP!', W / 2, 430, 80, '#ffd400') if k > 0.6 else None
        text(c, 'VOCAL CORDS', W / 2, 1300, 60, '#ffffff')
    def s_hold(c, lt, t):
        bg(c); draw_max(c, W / 2, 1450, 1.0, 'stand', t, talk=False, expr='determined')
        for sx in (-80, 80): circle(c, W / 2 + sx, 980, 42, '#ff9aa2', ink=False, cel=False, a=0.7)
        v = min(10, int(lt * 4.5)); stopwatch(c, 840, 420, 120, f'{v}s', hand=v / 12)
    def s_out(c, lt, t):
        bg(c); draw_max(c, W / 2, 1450, 1.0, 'stand', t, talk=False); puff(c, W / 2 + 120, 960, t, 1.2)
        label_pill(c, 'SLOWLY OUT', W / 2, 430, 64, '#06d6a0', '#ffffff')
    def s_water(c, lt, t):
        bg(c); draw_max(c, 330, 1450, 0.95, 'stand', t); glass(c, 760, 1150, 1.4, 0.8, t)
        for i in range(3): rrect(c, 700 + i * 40, 1000 + (i % 2) * 30, 36, 36, 6, '#e8f8ff', lw=3, cel=False)
        label_pill(c, 'ICE-COLD SIPS', W / 2, 430, 64, '#4fb3ff', '#ffffff')
    def s_doc(c, lt, t):
        bg(c); doctor(c, W / 2, 1450, 3.2, t); text(c, '?', 820, 620, 200, '#ff5964', lw=14)
    def s_phew(c, lt, t):
        bg(c); draw_max(c, W / 2, 1450, 1.0, 'cheer', t); label_pill(c, 'PHEW!', W / 2, 430, 90, '#06d6a0', '#ffffff')

    S = [(0.0, t1, s_hook), (t1, t2, s_dia), (t2, t3, s_cords), (t3, t4, s_hook), (t4, t5, s_hold), (t5, t6, s_out), (t6, t7, s_water), (t7, t8, s_doc), (t8, END, s_phew)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boing", "t": 0.05}, {"kind": "boing", "t": 0.95}, {"kind": "boing", "t": T('Hic')}, {"kind": "pop", "t": T('and your vocal') + 0.8}, {"kind": "sparkle", "t": T('And most')}]
