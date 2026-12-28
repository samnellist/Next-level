"""HH 08: Erickson et al. 2012: saltwater crocodile bite 16,460 N, the highest measured in a living animal (~1.7 tonnes-force, like a small car). Great white bite never measured directly; Wroe et al. 2008 model estimate ~18,000 N for a large shark."""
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
    t1 = T('Whose bite'); t2 = T('Pick one'); t3 = T('The saltwater'); t4 = T('Over 16,000'); t5 = T('Thats like'); t6 = T('The great white has'); t7 = T('But computer'); t8 = T('So the shark'); t9 = T('Did you')

    def face_off(c, lt, t, crown=None):
        vs_split(c, t, '#1d5f9a', '#4f7d3a')
        shark(c, 260, 1100, 0.8, t, mouth=0.5 + 0.3 * math.sin(t * 4)); crocodile(c, 830, 1200, 0.72, t, mouth=0.5 + 0.4 * math.sin(t * 3), flip=True)
        name_tag(c, 'GREAT WHITE', 250, 450, '#0b3a6a'); name_tag(c, 'CROC', 830, 450, '#2f5a22')
        vs_badge(c, W / 2, 800, 0.85, t)
        if crown: winner(c, 270, 700, 1.0, lt, 'MAYBE?')

    def s_hook(c, lt, t): face_off(c, lt, t)
    def s_pick(c, lt, t): face_off(c, lt, t); countdown(c, lt)
    def s_croc(c, lt, t):
        vgrad(c, '#9bc46a', '#4f7d3a'); water_fill(c, 1350, t, '#3f7f6a', 0.9)
        crocodile(c, 430, 1250, 1.05, t, mouth=abs(math.sin(t * 2.5))); label_pill(c, 'STRONGEST BITE EVER MEASURED', W / 2, 430, 50, '#ffd400')
    def s_16(c, lt, t): stats_bg(c); crocodile(c, 430, 1150, 1.0, t, mouth=0.2); big_number(c, f'{int(16460 * ease_out(clamp(lt / 1.2))):,} N', W / 2, 700, 130, '#ffd400')
    def s_car(c, lt, t):
        sky(c); ground(c, 1450, '#9aa3b5'); k = ease_in(clamp(lt / 0.7))
        car(c, W / 2, lerp(300, 1150, k), 1.6, '#ef476f')
        if k >= 1: burst(c, W / 2, 1250, 60, 300, 14, '#ffd400', 0.9); label_pill(c, '= A SMALL CAR', W / 2, 430, 70, '#ffd400')
    def s_never(c, lt, t):
        underwater(c, t); shark(c, 540, 1000, 0.95, t, mouth=0.4); text(c, '?', 860, 650, 220, '#ffd400', lw=14)
        label_pill(c, 'NEVER MEASURED', W / 2, 1450, 60, '#ffffff', INK)
    def s_model(c, lt, t):
        stats_bg(c); stat_bar(c, 900, 'BITE FORCE (N)', 18000, 16460, clamp(lt / 1.0), '~18,000', '16,460', '#4fb3ff', '#4f7d3a')
        label_pill(c, 'COMPUTER MODEL', 300, 600, 50, '#4fb3ff', '#ffffff')

    S = [(0.0, t2, s_hook), (t2, t3, s_pick), (t3, t4, s_croc), (t4, t5, s_16), (t5, t6, s_car), (t6, t7, s_never), (t7, t8, s_model), (t8, t9, lambda c, lt, t: face_off(c, lt, t, 'L')), (t9, END, s_hook)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "impact", "t": 0.1}, {"kind": "pop", "t": T('Pick one')}, {"kind": "pop", "t": T('Pick one') + 0.45}, {"kind": "pop", "t": T('Pick one') + 0.9},
            {"kind": "boom", "t": T('The saltwater') + 0.5}, {"kind": "bang", "t": T('Thats like') + 0.7}, {"kind": "riser", "t": T('But computer')}]
