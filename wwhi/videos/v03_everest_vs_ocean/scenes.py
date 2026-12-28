"""HH 03: Everest (8,849 m) vs Challenger Deep, Mariana Trench (~10,935 m; estimates 10,920-10,994 m). Everest dropped in leaves ~2 km of water above the summit. Pressure at the bottom ~1,070 atm, i.e. over 1,000 times sea-level pressure."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def countdown(c, lt, x=W / 2, y=1680):
    n = 3 - int(lt / 0.45)
    if n > 0: big_number(c, str(n), x, y, 200, "#ffffff", s_=1 + 0.3 * (1 - (lt % 0.45) / 0.45))
    else: label_pill(c, "PICK!", x, y - 60, 100, "#ffd400")


def stats_bg(c): vgrad(c, "#141a3a", "#070a1c")

def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Which goes'); t2 = T('Pick one'); t3 = T('Everest is'); t4 = T('The Mariana'); t5 = T('Drop Everest'); t6 = T('And down there'); t7 = T('Did you')

    def face_off(c, lt, t):
        vs_split(c, t, '#7a8aa8', '#1d5f9a')
        poly(c, [(40, 1500), (250, 760), (300, 820), (470, 1500)], '#8d99ae', lw=6); poly(c, [(205, 920), (250, 760), (300, 820), (280, 900)], '#ffffff', lw=0)
        water_fill(c, 900, t, '#0b3a6a', 0.0)
        p = path_poly([(620, 900), (1080, 900), (1080, 1700), (900, 1700), (860, 1100), (760, 1100), (720, 1700), (620, 1700)])
        c.save(); c.clipPath(p, doAntiAlias=True); vgrad(c, '#1d7fc4', '#020a2a', rect=(620, 900, 1080, 1700)); c.restore(); c.drawPath(p, paint(INK, stroke=6))
        name_tag(c, 'EVEREST', 250, 450, '#4a5670'); name_tag(c, 'OCEAN', 830, 450, '#0b3a6a')
        vs_badge(c, W / 2, 860, 0.9, t)

    def s_hook(c, lt, t): face_off(c, lt, t)
    def s_pick(c, lt, t): face_off(c, lt, t); countdown(c, lt)
    def s_ev(c, lt, t):
        sky(c); ground(c, 1500, '#cfd8e3'); k = ease_out(clamp(lt / 1.2))
        poly(c, [(80, 1500), (540, lerp(1500, 520, k)), (1000, 1500)], '#8d99ae', lw=6)
        big_number(c, f'{int(8849 * k):,} m', W / 2, 400, 120, '#ffffff')
    def s_tr(c, lt, t): depth_section(c, 0.0, t); big_number(c, f'{int(10935 * ease_out(clamp(lt / 1.6))):,} m', W / 2, 1000, 120, '#ffd400')
    def s_drop(c, lt, t): depth_section(c, ease_in(clamp(lt / 1.4)), t)
    def s_press(c, lt, t):
        vgrad(c, '#06143a', '#000510'); label_pill(c, '1,000× THE PRESSURE', W / 2, 430, 64, '#ffd400')
        sq = 0.2 + 0.1 * math.sin(t * 6); draw_max(c, W / 2, 1450, 1.0, 'shocked', t)
        for i in range(10): line(c, [(80 + i * 100, 300 + (t * 400 + i * 80) % 300), (80 + i * 100, 360 + (t * 400 + i * 80) % 300)], 8, '#4fb3ff', 0.6)
        winner(c, W / 2, 620, 0.9, lt, 'OCEAN WINS')

    S = [(0.0, t2, s_hook), (t2, t3, s_pick), (t3, t4, s_ev), (t4, t5, s_tr), (t5, t6, s_drop), (t6, t7, s_press), (t7, END, s_hook)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "impact", "t": 0.1}, {"kind": "pop", "t": T('Pick one')}, {"kind": "pop", "t": T('Pick one') + 0.45}, {"kind": "pop", "t": T('Pick one') + 0.9},
            {"kind": "riser", "t": T('Everest is')}, {"kind": "whoosh", "t": T('The Mariana')}, {"kind": "boom", "t": T('Drop Everest') + 1.4}, {"kind": "reveal", "t": T('And down there')}]
