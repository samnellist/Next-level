"""WWHI 28: jump like a flea. Fleas (~1.5-3 mm) jump up to ~18 cm high / ~33 cm long, often quoted as 100+ body lengths. 1.7 m x 100 = 170 m; London Eye is 135 m. Falling from 170 m: v = sqrt(2gh) ~ 58 m/s ~ 208 km/h (drag caps a human near ~195-200 km/h)."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('A flea can'); t2 = T('For you'); t4 = T('Youd clear'); t5 = T('But coming'); t6 = T('youd hit'); t7 = T('Fleas survive'); t8 = T('You wouldnt'); t9 = T('So maybe')

    def s_hook(c, lt, t):
        sky(c, '#3a9bff', '#bfe6ff'); k = (lt * 0.6) % 1
        for i in range(6): cloud(c, (i * 260 + 100) % W, (1600 - (t * 1500 + i * 400) % 2200), 1.2)
        speed_lines(c, t, 20, '#ffffff', 0.5, 0, H, speed=3000)
        with at(c, W / 2, 1100, rot=-90): pass
        draw_max(c, W / 2, 1250, 1.1, 'jump', 0.3, expr='wow')
        label_pill(c, '170 m!', W / 2, 420, 80, '#ffd400') if lt > 0.6 else None

    def s_flea(c, lt, t):
        vgrad(c, '#fff1d6', '#ffe0b0'); ground(c, 1350, '#c9a06a')
        k = clamp((lt % 1.6) / 1.2); x = lerp(150, 930, k); y = 1300 - 700 * 4 * k * (1 - k)
        line(c, [(lerp(150, 930, q / 20), 1300 - 700 * 4 * (q / 20) * (1 - q / 20)) for q in range(int(k * 20) + 1)], 5, '#ffffff', 0.7) if k > 0.05 else None
        flea(c, x, y, 0.9, t, rot=-20 + 40 * k)
        big_number(c, '100×', W / 2, 460, 170, '#ff5964'); text(c, 'ITS LENGTH', W / 2, 600, 60, '#ffffff')

    def s_170(c, lt, t):
        sky(c); ground(c, 1700, '#7ccf5c'); skyline(c, 1700, t, seed=2)
        tape_measure(c, 120, 1650, 120, '', 0)
        k = ease_out(clamp(lt / 1.2)); line(c, [(150, 1680), (150, lerp(1680, 330, k))], 10, '#ffd400')
        draw_max(c, 330, lerp(1680, 560, k), 0.45, 'jump', 0.3, expr='wow')
        big_number(c, '170 m', 680, 760, 140, '#ffd400')

    def s_eye(c, lt, t):
        sky(c); ground(c, 1650, '#7ccf5c'); skyline(c, 1650, t, seed=5)
        ferris_wheel(c, W / 2, 1150, 380, t, rust=False)
        k = clamp(lt / 1.6); draw_max(c, lerp(150, W - 150, k), 900 - 180 * math.sin(k * math.pi), 0.6, 'jump', 0.3, expr='wow')
        label_pill(c, 'LONDON EYE 135 m', W / 2, 1750, 50, '#ffffff')

    def s_stadium(c, lt, t):
        sky(c)
        c.drawOval(skia.Rect(80, 1000, W - 80, 1600), paint('#8d99ae')); c.drawOval(skia.Rect(80, 1000, W - 80, 1600), paint(INK, stroke=7))
        c.drawOval(skia.Rect(220, 1110, W - 220, 1490), paint('#6cc04a')); c.drawOval(skia.Rect(220, 1110, W - 220, 1490), paint(INK, stroke=5))
        k = clamp(lt / 2.0); draw_max(c, lerp(-100, W + 100, k), 900 - 600 * 4 * k * (1 - k), 0.5, 'jump', 0.3, expr='wow')

    def s_fall(c, lt, t):
        sky(c, '#3a9bff', '#bfe6ff'); speed_lines(c, t, 24, '#ffffff', 0.6, 0, H, speed=-3200)
        with at(c, W / 2, 900, rot=180 + math.sin(t * 8) * 10): draw_max(c, 0, 300, 1.0, 'shocked', t)

    def s_200(c, lt, t):
        vgrad(c, '#4a1f2a', '#2a0f18'); speedo(c, W / 2, 820, 260, 200 * ease_out(clamp(lt / 1.4)), vmax=220, unit='km/h')

    def s_fleas(c, lt, t):
        vgrad(c, '#fff1d6', '#ffe0b0'); ground(c, 1350, '#c9a06a')
        b = abs(math.sin(t * 5)); flea(c, W / 2, 1300 - b * 200, 1.8, t)
        label_pill(c, 'TINY + LIGHT', W / 2, 420, 64, '#06d6a0', '#ffffff')

    def s_no(c, lt, t):
        sky(c); ground(c, 1350, '#7ccf5c'); burst(c, W / 2, 1300, 80, 420, 16, '#ffd400', 0.9, width=12)
        warn(c, W / 2, 700, 1.3)

    def s_normal(c, lt, t):
        sky(c); hills(c, 1350, seed=2); draw_max(c, W / 2, 1450, 1.0, 'jump', t)

    S = [(0.0, t1, s_eye), (t1, t2, s_flea), (t2, t4, s_170), (t4, t5, s_stadium), (t5, t6, s_fall), (t6, t7, s_200), (t7, t8, s_fleas), (t8, t9, s_no), (t9, END, s_normal)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boing", "t": 0.05}, {"kind": "flyby", "t": 0.3}, {"kind": "boing", "t": T('A flea can')}, {"kind": "reveal", "t": T('For you') + 0.5},
            {"kind": "whoosh", "t": T('Youd clear')}, {"kind": "riser", "t": T('But coming')}, {"kind": "boom", "t": T('You wouldnt')}, {"kind": "boing", "t": T('So maybe')}]
