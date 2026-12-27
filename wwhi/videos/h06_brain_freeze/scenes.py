"""HTG 06: brain freeze (sphenopalatine ganglioneuralgia): cold on the palate makes blood vessels constrict then rapidly dilate, felt as head pain. Pressing the tongue to the palate or a warm drink rewarms it."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Eat ice'); t2 = T('and the cold'); t3 = T('The blood'); t4 = T('and your brain'); t5 = T('The fix'); t6 = T('Press your'); t7 = T('Or sip'); t8 = T('Gone in'); t9 = T('Now finish')

    def bg(c): vgrad(c, '#ffd6e8', '#fff2f8')

    def freeze(c, lt, t):
        bg(c); k = clamp((lt - 0.4) / 0.4)
        draw_max(c, W / 2, 1450, 1.0, 'stand' if k < 1 else 'shocked', t, expr='happy' if k < 1 else 'shocked', talk=False)
        ice_cream(c, W / 2 + 200, 1080 - 60 * (1 - k), 0.7, rot=-20)
        if k >= 1:
            frost(c, W / 2, 820, 1.4, t); label_pill(c, 'OUCH!', W / 2, 460, 100, '#4fb3ff', '#ffffff')
            for sx in (-1, 1): bolt_icon(c, W / 2 + sx * 260, 700, 0.6)

    def s_hook(c, lt, t): freeze(c, lt, t)
    def s_eat(c, lt, t):
        bg(c); ice_cream(c, W / 2, 900, 2.0, rot=math.sin(t * 6) * 6); label_pill(c, 'TOO FAST', W / 2, 430, 70, '#ff5964', '#ffffff')
    def s_roof(c, lt, t):
        vgrad(c, '#e8f4ff', '#cfe6ff'); mouth_diagram(c, W / 2, 900, 1.5, cold=clamp(lt / 1.2)); label_pill(c, 'ROOF OF MOUTH', W / 2, 400, 60, '#4fb3ff', '#ffffff')
    def s_vessel(c, lt, t):
        vgrad(c, '#4a3f70', '#2a2348'); sq = clamp(lt / 0.7) if lt < 1.0 else clamp(1 - (lt - 1.0) / 0.4)
        vessel(c, W / 2, 900, 700, sq); label_pill(c, 'SQUEEZE' if lt < 1.0 else 'OPEN!', W / 2, 600, 70, '#ffd400')
    def s_pain(c, lt, t):
        vgrad(c, '#4a3f70', '#2a2348'); brain(c, W / 2, 800, 1.3, t)
        for i in range(4): bolt_icon(c, W / 2 + math.cos(i * 1.6 + t) * 330, 800 + math.sin(i * 1.6 + t) * 260, 0.6)
        label_pill(c, 'PAIN!', W / 2, 1250, 80, '#ff5964', '#ffffff')
    def s_fix(c, lt, t):
        bg(c); draw_max(c, W / 2, 1450, 1.0, 'think', t); burst(c, W / 2 + 230, 650, 40, 140, 10, '#ffd400', 0.9)
    def s_tongue(c, lt, t):
        vgrad(c, '#e8f4ff', '#cfe6ff'); mouth_diagram(c, W / 2, 900, 1.5, cold=1.0, tongue_up=clamp(lt / 1.6) * 1.0)
        label_pill(c, 'TONGUE UP', W / 2, 400, 70, '#06d6a0', '#ffffff')
    def s_mug(c, lt, t):
        bg(c); mug(c, W / 2, 1150, 2.0, t); label_pill(c, 'SIP SOMETHING WARM', W / 2, 430, 56, '#ff8a3c', '#ffffff')
    def s_gone(c, lt, t):
        bg(c); draw_max(c, W / 2, 1450, 1.0, 'cheer', t); mark(c, W / 2, 480, ok=True, s=1.3)

    S = [(0.0, t1, s_hook), (t1, t2, s_eat), (t2, t3, s_roof), (t3, t4, s_vessel), (t4, t5, s_pain), (t5, t6, s_fix), (t6, t7, s_tongue), (t7, t8, s_mug), (t8, t9, s_gone), (t9, END, s_hook)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boom", "t": 0.8}, {"kind": "riser", "t": T('The blood')}, {"kind": "impact", "t": T('and your brain')}, {"kind": "sparkle", "t": T('Gone in')}]
