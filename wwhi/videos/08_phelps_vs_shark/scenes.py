"""WWHI 08: What if Michael Phelps raced a shark? (cartoon)
Facts: Discovery 'Shark Week' 2017 special: 100 m in open ocean, Phelps wore a monofin; the great white was a
computer simulation built from real shark data. Phelps 38.1 s, shark 36.1 s. Phelps: 23 Olympic golds (record).
Great whites can burst at ~40 km/h (~25 mph); Phelps' top swimming speed is ~10 km/h (~6 mph).
Look: ocean blues + computer cyan."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def ph_pos(rt): return min(100.0, 100.0 * rt / 38.1)          # Phelps' average pace in the 2017 race
def fake_pos(rt): return min(100.0, 100.0 * rt / 36.1)        # the computer shark
def real_pos(rt): return min(100.0, 11.1 * rt)                # real great white held at ~40 km/h (11.1 m/s)


def build(ctx):
    T = ctx.T
    t_real = T("and the shark wasn't"); t_q = T('What would happen'); t_gold = T('Phelps has won'); t_2017 = T('In 2017')
    t_100 = T('100 metres'); t_fin = T('wearing a monofin'); t_comp = T('But the shark'); t_data = T('from real great')
    t_381 = T('Phelps finished'); t_shark = T('The shark:', 2); t_lost = T('Phelps lost'); t_imag = T('Now imagine')
    t_hold = T('If it could hold'); t_nine = T('it would finish'); t_quarter = T('Phelps would barely'); END = ctx.total

    def pw(t, pts):
        if t <= pts[0][0]: return pts[0][1]
        for (a, x), (b, y) in zip(pts, pts[1:]):
            if t <= b: return x + (y - x) * (t - a) / (b - a)
        return pts[-1][1]

    R1 = [(t_data, 0.0), (t_381, 14.0), (t_shark, 33.0), (t_shark + 0.4, 36.1), (t_lost + 0.1, 38.1), (t_imag, 38.6)]
    R2 = [(t_hold, 0.0), (t_nine, 5.0), (t_nine + 2.0, 9.0), (t_quarter, 9.2), (END, 9.2)]

    def clock(c, rt, y=330, col_='#ffffff'):
        label_pill(c, f'{rt:5.1f} s', W / 2, y, 64, col_)

    def side_race(c, t, rt, holo, ph_pos_, sh_pos_, follow='mid'):
        underwater(c, t, top='#1fa3d6' if not holo else '#11507a', bot='#06324f')
        cx = (ph_pos_ + sh_pos_) / 2 if follow == 'mid' else ph_pos_
        k = 46
        sx = lambda m: W / 2 + (m - cx) * k
        c.drawRect(skia.Rect(0, 1380, W, H), paint('#d9b97a')); line(c, [(0, 1380), (W, 1380)], 5)
        for m in range(0, 101, 5):
            x = sx(m)
            if -60 < x < W + 60:
                rrect(c, x - 40, 1395, 80, 54, 10, '#ffffff', lw=4, cel=False); text(c, f'{m}m', x, 1422, 30, INK, ink=False)
        speed_lines(c, t, 14, '#ffffff', 0.3, 500, 1300, speed=1800)
        if -400 < sx(sh_pos_) < W + 400: shark(c, sx(sh_pos_) - 120, 1080, 0.9, t * (1.6 if not holo else 1), holo=holo)
        elif sx(sh_pos_) >= W + 400:
            label_pill(c, f'SHARK {sh_pos_ - ph_pos_:.0f} m AHEAD →', W / 2, 1180, 46, '#ff5964', '#ffffff')
        swimmer(c, sx(ph_pos_) - 140, 760, 1.0, t)
        clock(c, rt)

    def top_race(c, t, rt, holo, sh_fn, finish_labels=True):
        vgrad(c, '#2b9be0', '#0b4f80')
        y0, y1 = 1450, 380
        for x in (300, 540, 780):
            for j in range(14): c.drawCircle(x, y1 + j * 82, 12, paint('#ffd166')); c.drawCircle(x, y1 + j * 82, 12, paint(INK, stroke=3))
        line(c, [(300, y1), (780, y1)], 14, '#ffffff'); line(c, [(300, y0), (780, y0)], 10, '#ffffff', 0.6)
        for m in (25, 50, 75):
            yy = lerp(y0, y1, m / 100); text(c, f'{m} m', 200, yy, 36, '#ffffff', lw=6)
        php = ph_pos(rt); shp = sh_fn(rt)
        with at(c, 420, lerp(y0, y1, php / 100), rot=-90): swimmer(c, 0, 0, 0.4, t)
        with at(c, 660, lerp(y0, y1, shp / 100), rot=-90): shark(c, 0, 0, 0.32, t, holo=holo)
        clock(c, rt, y=250)
        if finish_labels:
            if shp >= 100: label_pill(c, f'SHARK {(36.1 if holo else 9.0):.1f} s', 760, 1560, 44, '#3ec8f0' if holo else '#ff5964', '#06121f' if holo else '#ffffff')
            if php >= 100: label_pill(c, 'PHELPS 38.1 s', 320, 1560, 44, '#ffd400')

    def s_hook(c, lt, t):
        side_race(c, t, 6 + lt * 3, False, 20 + lt * 3, 23 + lt * 6)

    def s_notreal(c, lt, t):
        underwater(c, t, top='#0b3a5c', bot='#041626')
        g = (int(t * 18) % 4 == 0) and lt < 1.0
        shark(c, W / 2 + (14 if g else 0), 900, 1.35, t, holo=True)
        k = back(clamp((lt - 0.4) / 0.3))
        if lt > 0.4:
            with at(c, W / 2, 470, rot=-6, s=max(0.05, k)):
                rrect(c, -260, -70, 520, 140, 24, '#ff5964', lw=8)
                text(c, 'NOT REAL', 0, 0, 96, '#ffffff', ink=False)

    def s_boat(c, lt, t):
        sea_surface(c, 1080, t)
        with at(c, W / 2, 1120 + math.sin(t * 2) * 8, rot=math.sin(t * 1.5) * 2):
            poly(c, [(-330, -60), (330, -60), (250, 90), (-250, 90)], '#ffffff', lw=8, shadow_pts=[(-330, 10), (330, 10), (250, 90), (-250, 90)])
            line(c, [(-310, -30), (310, -30)], 10, '#ef476f')
        draw_max(c, W / 2, 1080, 0.85, 'shocked', t)
        fx = 160 + (lt * 260) % 800
        poly(c, [(fx, 1180), (fx + 50, 1060), (fx + 100, 1180)], '#7f8fa6', lw=6)

    def s_medals(c, lt, t):
        rgrad(c, W / 2, 700, 1100, '#ffd166', '#f78c40')
        n = min(23, int(23 * ease_out(lt / 1.4)) + 1)
        r = random.Random(4)
        for i in range(n):
            medal(c, r.uniform(140, 940), 1500 - (i // 6) * 110 - r.uniform(0, 40), 0.75, rot=r.uniform(-25, 25))
        big_number(c, str(n), W / 2, 560, 260, '#ffffff')
        text(c, 'OLYMPIC GOLDS', W / 2, 760, 64, '#ffffff')
        draw_max(c, 900, 1560, 0.45, 'cheer', t, medal_=True)

    def s_tv(c, lt, t):
        vgrad(c, '#3a2f6b', '#1a1440')
        tv(c, W / 2, 820, 1.25, label='2017')
        c.save(); c.clipPath(rrect_path(W / 2 - 362, 820 - 243, 725, 412, 24), doAntiAlias=True)
        underwater(c, t, rays=False)
        swimmer(c, 350, 760, 0.7, t); shark(c, 650, 900, 0.6, t, holo=True)
        c.restore()

    def s_ocean100(c, lt, t):
        vgrad(c, '#2b9be0', '#0b4f80')
        r = random.Random(2)
        for i in range(30):
            y = (r.uniform(0, H) + t * 40) % H; x = r.uniform(0, W)
            arc(c, x, y, 40, 10, 200, 140, 4, '#ffffff', 0.3)
        for x in (360, 720):
            for j in range(16):
                c.drawCircle(x, 300 + j * 80, 16, paint('#ff5964' if j % 4 == 0 else '#ffd166')); c.drawCircle(x, 300 + j * 80, 16, paint(INK, stroke=4))
        line(c, [(300, 300), (780, 300)], 12, '#ffffff'); line(c, [(300, 1500), (780, 1500)], 12, '#ffffff')
        label_pill(c, '100 m', 160, 900, 58, '#ffd400')

    def s_monofin(c, lt, t):
        underwater(c, t)
        with cam(c, 1.3, W / 2 - 120, 900):
            swimmer(c, W / 2, 900, 1.3, t)
        label_pill(c, 'MONOFIN', 240, 560, 58, '#ffd400')
        line(c, [(240, 610), (230, 760)], 8, '#ffd400')

    def s_computer(c, lt, t):
        vgrad(c, '#06121f', '#0d2540')
        for i in range(0, W, 60): line(c, [(i, 0), (i, H)], 1, '#3ec8f0', 0.15)
        for j in range(0, H, 60): line(c, [(0, j), (W, j)], 1, '#3ec8f0', 0.15)
        shark(c, W / 2 + math.sin(t) * 20, 860, 1.3, t, holo=True)
        label_pill(c, 'COMPUTER SHARK', W / 2, 420, 58, '#3ec8f0', '#06121f')

    def s_race1_side(c, lt, t):
        rt = pw(t, R1); side_race(c, t, rt, True, ph_pos(rt), fake_pos(rt))

    def s_race1_top(c, lt, t):
        rt = pw(t, R1); top_race(c, t, rt, True, fake_pos)
        if rt >= 38.1: label_pill(c, 'LOST BY 2 s', W / 2, 1650, 50, '#ff5964', '#ffffff')

    def s_imagine(c, lt, t):
        underwater(c, t, top='#0e3550', bot='#020a12', rays=False)
        k = ease_out(clamp(lt / 1.6))
        shark(c, lerp(1400, 560, k), 900, lerp(0.6, 1.5, k), t, mouth=0.4 + 0.4 * k)
        label_pill(c, 'A REAL GREAT WHITE', W / 2, 420, 56, '#ff5964', '#ffffff')

    def s_race2_side(c, lt, t):
        rt = pw(t, R2); side_race(c, t, rt, False, ph_pos(rt), real_pos(rt), follow='phelps')
        with at(c, 900, 560, s=0.55): speedo(c, 0, 0, 150, 40 * clamp(rt / 1.0))

    def s_race2_top(c, lt, t):
        rt = pw(t, R2); top_race(c, t, rt, False, real_pos)

    def s_quarter(c, lt, t):
        top_race(c, t, 9.2, False, real_pos)
        y = lerp(1450, 380, ph_pos(9.0) / 100)
        line(c, [(300, y), (780, y)], 6, '#ffd400')
        label_pill(c, '¼ OF THE WAY', 540, y + 90, 50, '#ffd400')
        draw_max(c, 930, 1600, 0.4, 'shocked', t)

    S = [(0.0, t_real, s_hook), (t_real, t_q, s_notreal), (t_q, t_gold, s_boat), (t_gold, t_2017, s_medals), (t_2017, t_100, s_tv),
         (t_100, t_fin, s_ocean100), (t_fin, t_comp, s_monofin), (t_comp, t_data, s_computer), (t_data, t_shark, s_race1_side),
         (t_shark, t_imag, s_race1_top), (t_imag, t_hold, s_imagine), (t_hold, t_nine + 0.6, s_race2_side), (t_nine + 0.6, t_quarter, s_race2_top),
         (t_quarter, END, s_quarter)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boom", "t": 0.05}, {"kind": "portal", "t": T("and the shark wasn't") + 0.3}, {"kind": "sparkle", "t": T('Phelps has won')},
            {"kind": "cheer", "t": T('from real great')}, {"kind": "impact", "t": T('The shark:', 2) + 0.4}, {"kind": "groan", "t": T('Phelps lost')},
            {"kind": "boom", "t": T('Now imagine')}, {"kind": "flyby", "t": T('If it could hold')}, {"kind": "impact", "t": T('it would finish') + 2.0},
            {"kind": "ooh", "t": T('Phelps would barely')}]
