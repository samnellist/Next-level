"""HH 04: Jupiter diameter ~11.2 Earths; volume ~1,321 Earths; rotation 9 h 56 min; Great Red Spot currently ~1.3 Earth diameters wide; gas giant with no solid surface."""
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
    t1 = T('How much'); t2 = T('Guess now'); t3 = T('Jupiter is so'); t4 = T('Inside'); t5 = T('It spins'); t6 = T('And its Great'); t7 = T('But Jupiter has'); t8 = T('Earth wins'); t9 = T('Did you')

    def face_off(c, lt, t):
        vs_split(c, t, '#1d5f9a', '#a86d42'); stars(c, 60, seed=3, rect=(0, 0, W, H), t=t)
        earth(c, 250, 1150, 120, rot=t * 20, t=t); jupiter(c, 820, 1150, 330, t)
        name_tag(c, 'EARTH', 250, 450, '#1d5f9a'); name_tag(c, 'JUPITER', 830, 450, '#8a5a32')
        vs_badge(c, W / 2, 780, 0.8, t)

    def s_hook(c, lt, t): face_off(c, lt, t)
    def s_pick(c, lt, t): face_off(c, lt, t); countdown(c, lt)
    def s_across(c, lt, t):
        space(c, t, seed=4); jupiter(c, W / 2, 900, 480, t)
        n = int(11 * ease(clamp(lt / 1.4)))
        for i in range(n): earth(c, W / 2 - 430 + i * 86, 900, 40, rot=t * 20, t=t, clouds=False)
        big_number(c, f'{n} EARTHS', W / 2, 1500, 110, '#ffd400')
    def s_inside(c, lt, t):
        space(c, t, seed=4); jupiter(c, W / 2, 900, 480, t)
        r = random.Random(1); n = int(160 * ease(clamp(lt / 1.6)))
        for i in range(n):
            a = r.uniform(0, 6.28); d = r.uniform(0, 440) ** 1.0; earth(c, W / 2 + math.cos(a) * d, 900 + math.sin(a) * d, 16, clouds=False, ink=False)
        big_number(c, '1,300', W / 2, 1500, 140, '#ffd400')
    def s_spin(c, lt, t):
        space(c, t, seed=5); jupiter(c, W / 2, 900, 380, t * 6); stopwatch(c, W / 2, 1450, 140, '10 HRS', hand=10 / 24)
        label_pill(c, '1 DAY', W / 2, 380, 70, '#ffd400')
    def s_spot(c, lt, t):
        space(c, t, seed=6); c.save(); jupiter(c, W / 2 - 100, 900, 900, t); c.restore()
        earth(c, W / 2 + 170, 1215, 110, rot=t * 20, t=t); label_pill(c, 'STORM > EARTH', W / 2, 380, 70, '#ffd400')
    def s_ground(c, lt, t):
        vgrad(c, '#c9925a', '#6b4022'); draw_max(c, W / 2, 1100 + 300 * clamp(lt / 1.6), 0.9, 'shocked', t)
        for i in range(8): line(c, [(i * 150, 1400 + (t * 200 + i * 40) % 300), (i * 150 + 200, 1380 + (t * 200 + i * 40) % 300)], 18, '#e8c9a0', 0.6)
        label_pill(c, 'NO GROUND!', W / 2, 400, 80, '#ff5964', '#ffffff')
    def s_earthwin(c, lt, t):
        space(c, t, seed=2); earth(c, W / 2, 1000, 300, rot=t * 20, t=t); winner(c, W / 2, 560, 1.0, lt, 'EARTH WINS THAT')

    S = [(0.0, t2, s_hook), (t2, t3, s_pick), (t3, t4, s_across), (t4, t5, s_inside), (t5, t6, s_spin), (t6, t7, s_spot), (t7, t8, s_ground), (t8, t9, s_earthwin), (t9, END, s_hook)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "impact", "t": 0.1}, {"kind": "pop", "t": T('Guess now')}, {"kind": "pop", "t": T('Guess now') + 0.45}, {"kind": "pop", "t": T('Guess now') + 0.9},
            {"kind": "riser", "t": T('Inside')}, {"kind": "whoosh", "t": T('It spins')}, {"kind": "boom", "t": T('And its Great')}, {"kind": "fail", "t": T('But Jupiter has')}, {"kind": "cheer", "t": T('Earth wins')}]
