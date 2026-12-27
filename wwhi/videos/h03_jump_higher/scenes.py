"""HTG 03: jump higher. An arm swing raises vertical jump height by roughly 10% or more in studies (e.g. Lees et al. 2004; Feltner et al.); a quick moderate countermovement beats a slow deep squat; finish with ankle extension."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Most people'); t2 = T('Instead'); t3 = T('Then swing'); t4 = T('Studies show'); t5 = T('Push off'); t6 = T('Same legs')

    def court(c, t):
        vgrad(c, '#ffe0b3', '#ffc98a'); c.drawRect(skia.Rect(0, 1450, W, H), paint('#d9a066')); line(c, [(0, 1450), (W, 1450)], 6)
        rrect(c, 720, 380, 260, 1070, 10, '#ffffff', lw=6, cel=False)
        for i in range(9):
            y = 1400 - i * 120; line(c, [(720, y), (790, y)], 5); text(c, f'{50 + i * 10}', 870, y + 18, 40, INK, ink=False)

    def jump(c, lt, t, h, label=None, ok=None):
        court(c, t); k = math.sin(clamp((lt % 1.6) / 1.0) * math.pi)
        draw_max(c, 420, 1450 - h * k, 0.95, 'jump' if k > 0.05 else 'stand', 0.3, expr='wow' if h > 300 else 'sad')
        if label: label_pill(c, label, 420, 1640, 80, '#ffd400')
        if ok is not None and lt > 0.8: mark(c, 360, 560, ok=ok)

    def s_hook(c, lt, t): jump(c, lt, t, 520, 'HIGHER!')
    def s_bad(c, lt, t):
        court(c, t)
        if lt < 1.0: draw_max(c, 420, 1450, 0.95, 'squat', t, expr='tired')
        else: draw_max(c, 420, 1450 - 160 * math.sin(clamp((lt - 1.0) / 0.8) * math.pi), 0.95, 'stand', t, expr='sad')
        mark(c, 360, 450, ok=False)
    def s_dip(c, lt, t):
        court(c, t); d = 40 * abs(math.sin(lt * 4)); draw_max(c, 420, 1450, 0.95, 'stand', t); label_pill(c, 'SHORT DIP', 360, 420, 64, '#06d6a0', '#ffffff')
    def s_swing(c, lt, t):
        jump(c, lt, t, 520); arc(c, 420, 950, 260, 260, 120, 120, 12, '#ffd400'); arc(c, 420, 950, 260, 260, -60, -120, 12, '#ffd400')
        label_pill(c, 'SWING!', 360, 420, 70, '#ffd400')
    def s_10(c, lt, t):
        vgrad(c, '#1d2a6b', '#0a1240'); bars_compare(c, W / 2, 1300, [('NO SWING', 100, '#8d99ae'), ('SWING', 110, '#06d6a0')], 110, k=clamp(lt / 1.2), h=650)
        label_pill(c, '+10%', W / 2, 400, 110, '#ffd400')
    def s_toes(c, lt, t):
        vgrad(c, '#ffe0b3', '#ffc98a'); shoe(c, W / 2, 1000, 2.0, rot=-25 * abs(math.sin(t * 3)))
        label_pill(c, 'TOES LAST', W / 2, 430, 70, '#ffd400')

    S = [(0.0, t1, s_hook), (t1, t2, s_bad), (t2, t3, s_dip), (t3, t4, s_swing), (t4, t5, s_10), (t5, t6, s_toes), (t6, END, s_hook)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boing", "t": 0.1}, {"kind": "fail", "t": T('Most people') + 1.4}, {"kind": "whoosh", "t": T('Then swing')}, {"kind": "reveal", "t": T('Studies show') + 1.0}, {"kind": "boing", "t": T('Same legs')}]
