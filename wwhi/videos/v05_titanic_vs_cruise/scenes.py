"""HH 05: Titanic: 269 m, 46,328 GRT, ~2,224 aboard. Icon of the Seas (2024): 365 m, ~248,663 GT (5.4x), up to ~7,600 passengers + ~2,350 crew (nearly 10,000)."""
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
    t1 = T('How much'); t2 = T('Guess now'); t3 = T('The Titanic was'); t4 = T('Icon of'); t5 = T('But the real'); t6 = T('The new ship'); t7 = T('The Titanic carried'); t8 = T('Icon can'); t9 = T('Did you')

    def sea(c, t): sky(c); sea_surface(c, 1250, t)

    def face_off(c, lt, t):
        vs_split(c, t, '#2b2d42', '#16407a')
        ship(c, 270, 1150, 0.7, 'titanic', t); ship(c, 810, 1150, 0.75, 'cruise', t)
        name_tag(c, 'TITANIC', 250, 450, '#1b1d24'); name_tag(c, 'ICON', 830, 450, '#16407a')
        vs_badge(c, W / 2, 800, 0.85, t)

    def s_hook(c, lt, t): face_off(c, lt, t)
    def s_pick(c, lt, t): face_off(c, lt, t); countdown(c, lt)
    def s_len(c, lt, t, which):
        sea(c, t); k = ease_out(clamp(lt / 1.0))
        if which == 'T': ship(c, 540, 1240, 0.95, 'titanic', t); tape_measure(c, 250, 1420, 830, '269 m', k)
        else: ship(c, 540, 1240, 0.95 * 365 / 269 * 0.85, 'cruise', t); ship(c, 540, 900, 0.95 * 0.85, 'titanic', t); tape_measure(c, 120, 1440, 960, '365 m', k)
    def s_inside(c, lt, t):
        stats_bg(c); stat_bar(c, 900, 'SIZE INSIDE', 1, 5.4, clamp(lt / 1.0), '1×', '5.4×', '#8d99ae', '#4fb3ff')
        label_pill(c, 'TITANIC  vs  ICON', W / 2, 600, 56, '#ffffff', INK)
    def s_five(c, lt, t):
        stats_bg(c)
        for i in range(5):
            if lt > i * 0.3: ship(c, 540, 600 + i * 230, 0.6, 'titanic', t)
        big_number(c, '× 5', 880, 420, 140, '#ffd400')
    def s_people(c, lt, t, n, label):
        stats_bg(c); r = random.Random(3)
        for i in range(int(n * ease(clamp(lt / 1.2)))):
            c.drawCircle(r.uniform(80, 1000), r.uniform(600, 1500), 10, paint(['#ffd166', '#ef476f', '#06d6a0', '#4fb3ff'][i % 4]))
        big_number(c, label, W / 2, 430, 120, '#ffd400')
    def s_win(c, lt, t): face_off(c, lt, t); winner(c, 810, 700, 1.0, lt, '5× BIGGER')

    S = [(0.0, t2, s_hook), (t2, t3, s_pick), (t3, t4, lambda c, lt, t: s_len(c, lt, t, 'T')), (t4, t5, lambda c, lt, t: s_len(c, lt, t, 'I')),
         (t5, t6, s_inside), (t6, t7, s_five), (t7, t8, lambda c, lt, t: s_people(c, lt, t, 110, '2,200')), (t8, t9, lambda c, lt, t: s_people(c, lt, t, 480, '~10,000')), (t9, END, s_win)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "impact", "t": 0.1}, {"kind": "pop", "t": T('Guess now')}, {"kind": "pop", "t": T('Guess now') + 0.45}, {"kind": "pop", "t": T('Guess now') + 0.9},
            {"kind": "whoosh", "t": T('Icon of')}, {"kind": "reveal", "t": T('The new ship')}, {"kind": "cheer", "t": T('Icon can') + 0.8}]
