"""HH 02: dog vs cat intelligence. Jardim-Messeder et al. 2017: dogs ~530 million cerebral cortex neurons, cats ~250 million. Chaser the border collie learned 1,000+ object names ("hundreds of words" is safe). Saito et al. 2019: cats recognise their own names."""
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
    t1 = T('Pick one'); t2 = T('Scientists'); t3 = T('A dog has'); t4 = T('A cat'); t5 = T('Thats double'); t6 = T('Some dogs'); t7 = T('But cats'); t8 = T('They know'); t9 = T('Did you')

    def face_off(c, lt, t, crown=None):
        vs_split(c, t, '#c98b4a', '#8a8fa8')
        animal(c, 260, 1200, 1.7, 'dog', t, 0); big_cat(c, 830, 1200, 0.75, 'housecat', t, flip=True)
        name_tag(c, 'DOG', 250, 450, '#8a5a2a'); name_tag(c, 'CAT', 830, 450, '#5a5f78')
        vs_badge(c, W / 2, 760, 0.9, t)
        if crown: winner(c, 270 if crown == 'L' else 810, 700, 1.0, lt, 'SMARTER')

    def s_hook(c, lt, t): face_off(c, lt, t)
    def s_pick(c, lt, t): face_off(c, lt, t); countdown(c, lt)
    def s_sci(c, lt, t):
        vgrad(c, '#4a3f70', '#2a2348'); brain(c, W / 2, 820, 1.4, t); magnifier(c, 760, 1000, 140)
        label_pill(c, 'THINKING CELLS', W / 2, 430, 64, '#ffd400')
    def s_dogn(c, lt, t):
        stats_bg(c); animal(c, 540, 1250, 2.0, 'dog', t, 0)
        big_number(c, f'{int(530 * ease_out(clamp(lt / 1.2)))} MILLION', W / 2, 650, 110, '#ffd400')
    def s_catn(c, lt, t):
        stats_bg(c); big_cat(c, 540, 1250, 0.95, 'housecat', t, flip=True)
        big_number(c, f'{int(250 * ease_out(clamp(lt / 1.0)))} MILLION', W / 2, 650, 110, '#ffd400')
    def s_bar(c, lt, t):
        stats_bg(c); stat_bar(c, 900, 'BRAIN CELLS (MILLIONS)', 530, 250, clamp(lt / 0.8), '530', '250', '#c98b4a', '#8a8fa8')
        winner(c, 300, 600, 0.9, lt, 'x2')
    def s_words(c, lt, t):
        vgrad(c, '#bfe6ff', '#eafcff'); animal(c, 330, 1300, 1.8, 'dog', t, 0)
        for i, w in enumerate(['BALL', 'SIT', 'WALK', 'TREAT', 'PAW']):
            if lt > i * 0.3: label_pill(c, w, 760, 600 + i * 120, 50, ['#ffd400', '#06d6a0', '#4fb3ff', '#ff8a3c', '#c77dff'][i])
    def s_catsmart(c, lt, t):
        vgrad(c, '#e6e6ee', '#c9cad8'); big_cat(c, 540, 1250, 1.1, 'housecat', t)
        label_pill(c, 'SMART IN ITS OWN WAY', W / 2, 430, 60, '#5a5f78', '#ffffff')
    def s_ignore(c, lt, t):
        vgrad(c, '#e6e6ee', '#c9cad8'); big_cat(c, 700, 1300, 1.0, 'housecat', t, flip=False)
        draw_max(c, 250, 1450, 0.8, 'wave', t, flip=True); label_pill(c, '"KITTY!"', 300, 700, 60, '#ffffff', INK)
        text(c, '...', 800, 900, 120, '#5a5f78')

    S = [(0.0, t1, s_hook), (t1, t2, s_pick), (t2, t3, s_sci), (t3, t4, s_dogn), (t4, t5, s_catn), (t5, t6, s_bar), (t6, t7, s_words), (t7, t8, s_catsmart), (t8, t9, s_ignore), (t9, END, s_hook)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "impact", "t": 0.1}, {"kind": "pop", "t": T('Pick one')}, {"kind": "pop", "t": T('Pick one') + 0.45}, {"kind": "pop", "t": T('Pick one') + 0.9},
            {"kind": "reveal", "t": T('A dog has') + 0.6}, {"kind": "reveal", "t": T('A cat') + 1.0}, {"kind": "impact", "t": T('Thats double')}, {"kind": "groan", "t": T('They know') + 1.0}]
