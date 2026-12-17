"""WWHI 08: What if Michael Phelps raced a shark? (cartoon)
Facts: Discovery 'Shark Week' 2017 special: 100 m in open ocean, Phelps wore a monofin; the great white was a
computer simulation built from real shark data. Phelps 38.1 s, shark 36.1 s. Phelps: 23 Olympic golds (record).
Great whites can burst at ~40 km/h (~25 mph); Phelps' top swimming speed is ~10 km/h (~6 mph).
Look: ocean blues + computer cyan."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def build(ctx):
    T = ctx.T
    t_real = T("and the shark wasn't"); t_q = T('What would happen'); t_gold = T('Phelps has won'); t_more = T('more than anyone')
    t_2017 = T('In 2017'); t_100 = T('100 metres'); t_fin = T('wearing a monofin'); t_comp = T('But the shark')
    t_data = T('from real great'); t_381 = T('Phelps finished'); t_shark = T('The shark:', 2); t_lost = T('Phelps lost')
    t_burst = T('And a real'); t_four = T("That's about four"); END = ctx.total

    def s_hook(c, lt, t):
        underwater(c, t)
        swimmer(c, 420 + lt * 30, 760, 1.25, t)
        shark(c, 520 + lt * 60, 1080, 1.1, t)
        label_pill(c, 'PHELPS vs SHARK', W / 2, 420, 62, '#ffd400')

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
        n = min(23, int(23 * ease_out(lt / 1.6)) + 1)
        r = random.Random(4)
        for i in range(n):
            medal(c, r.uniform(140, 940), 1500 - (i // 6) * 110 - r.uniform(0, 40), 0.75, rot=r.uniform(-25, 25))
        big_number(c, str(n), W / 2, 560, 260, '#ffffff')
        text(c, 'OLYMPIC GOLDS', W / 2, 760, 64, '#ffffff')

    def s_most(c, lt, t):
        vgrad(c, '#ffe08a', '#fff7e0')
        burst(c, W / 2, 800, 260, 900, 16, '#ffffff', 0.5, rot=t * 0.3)
        draw_max(c, W / 2, 1350, 0.95, 'cheer', t, medal_=True)
        label_pill(c, 'MOST EVER', W / 2, 420, 70, '#ef476f', '#ffffff')

    def s_tv(c, lt, t):
        vgrad(c, '#3a2f6b', '#1a1440')
        tv(c, W / 2, 820, 1.25, label='2017')
        c.save(); c.clipPath(rrect_path(W / 2 - 362, 820 - 243, 725, 412, 24), doAntiAlias=True)
        underwater(c, t, rays=False)
        swimmer(c, 350, 760, 0.7, t); shark(c, 650, 900, 0.6, t)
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
        with at(c, 540, 1350 - ease(lt / 2) * 600, rot=-90):
            swimmer(c, 0, 0, 0.55, t)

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
        label_pill(c, 'COMPUTER-MADE', W / 2, 420, 58, '#3ec8f0', '#06121f')

    def s_data(c, lt, t):
        vgrad(c, '#06121f', '#0d2540')
        for k in range(3):
            x0 = 120; y0 = 360 + k * 200
            pts = [(x0 + i * 14, y0 + 60 - 50 * abs(math.sin(i * 0.3 + k + t * 2))) for i in range(int(60 * clamp(lt / 1.2)))]
            if len(pts) > 1: line(c, pts, 5, ['#3ec8f0', '#06d6a0', '#ffd166'][k])
        shark(c, W / 2, 1150, 0.9, t, holo=True)
        label_pill(c, 'REAL SHARK DATA', W / 2, 260, 52, '#06d6a0', '#06121f')

    def s_381(c, lt, t):
        vgrad(c, '#1f6fd6', '#7ec8ff')
        v = 38.1 * ease_out(lt / 0.8)
        stopwatch(c, W / 2, 760, 320, f'{v:.1f}s', hand=v / 60)
        label_pill(c, 'PHELPS', W / 2, 1180, 60, '#ffd400')

    def s_361(c, lt, t):
        vgrad(c, '#0d2540', '#06121f')
        v = 36.1 * ease_out(lt / 0.8)
        stopwatch(c, W / 2, 760, 320, f'{v:.1f}s', hand=v / 60)
        label_pill(c, 'SHARK', W / 2, 1180, 60, '#3ec8f0', '#06121f')

    def s_lost(c, lt, t):  # top-down lanes, shark finishes first
        vgrad(c, '#2b9be0', '#0b4f80')
        y0, y1 = 1450, 380
        for x in (300, 540, 780):
            for j in range(14): c.drawCircle(x, y1 + j * 82, 12, paint('#ffd166')); c.drawCircle(x, y1 + j * 82, 12, paint(INK, stroke=3))
        line(c, [(300, y1), (780, y1)], 14, '#ffffff'); text(c, 'FINISH', W / 2, y1 - 50, 50, '#ffffff', lw=8)
        rt = 30 + 8.5 * ease(lt / 1.3)
        ph = lerp(y0, y1, min(1, rt / 38.1)); sh = lerp(y0, y1, min(1, rt / 36.1))
        with at(c, 420, ph, rot=-90): swimmer(c, 0, 0, 0.4, t)
        with at(c, 660, sh, rot=-90): shark(c, 0, 0, 0.32, t, holo=True)
        if rt >= 36.1: label_pill(c, 'SHARK WINS BY 2 s', W / 2, 260, 52, '#ff5964', '#ffffff')
        draw_max(c, 930, 1580, 0.4, 'shocked', t)

    def s_burst(c, lt, t):
        underwater(c, t, top='#0e5f8f', bot='#041e33')
        speed_lines(c, t, 26, '#ffffff', 0.4, 400, 1400, dirn=1, speed=3200)
        k = ease_out(clamp(lt / 1.4))
        shark(c, lerp(-200, 560, k), 900, lerp(0.8, 1.35, k), t * 2, mouth=0.9)
        speedo(c, 860, 430, 150, 40 * k)

    def s_four(c, lt, t):
        vgrad(c, '#0b4f80', '#06324f')
        bars_compare(c, W / 2, 1120, [('PHELPS', 10, '#ffd400'), ('SHARK', 40, '#3ec8f0')], 40, k=clamp(lt / 0.9), h=560)
        text(c, 'km/h (about)', W / 2, 1260, 40, '#ffffff', lw=6)
        label_pill(c, '×4 FASTER', W / 2, 330, 66, '#ff5964', '#ffffff')

    S = [(0.0, t_real, s_hook), (t_real, t_q, s_notreal), (t_q, t_gold, s_boat), (t_gold, t_more, s_medals), (t_more, t_2017, s_most),
         (t_2017, t_100, s_tv), (t_100, t_fin, s_ocean100), (t_fin, t_comp, s_monofin), (t_comp, t_data, s_computer), (t_data, t_381, s_data),
         (t_381, t_shark, s_381), (t_shark, t_lost, s_361), (t_lost, t_burst, s_lost), (t_burst, t_four, s_burst), (t_four, END, s_four)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boom", "t": 0.05}, {"kind": "portal", "t": T("and the shark wasn't") + 0.3}, {"kind": "sparkle", "t": T('Phelps has won')},
            {"kind": "pop", "t": T('Phelps finished')}, {"kind": "pop", "t": T('The shark:')}, {"kind": "impact", "t": T('Phelps lost')},
            {"kind": "flyby", "t": T('And a real')}, {"kind": "reveal", "t": T("That's about four")}]
