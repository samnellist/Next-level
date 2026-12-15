"""WWHI 02: What if everyone on Earth jumped at the same time? (cartoon)
Facts: 8e9 people x ~60 kg jumping 0.5 m moves Earth ~1e-14 m (an atom is ~1e-10 m wide).
Look: bright summer greens + deep-space blue."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def build(ctx):
    T = ctx.T
    t_q = 0.0; t_img = T('Imagine'); t_3 = T('3…'); t_2 = T('2…'); t_1 = T('1…'); t_jump = T('jump.')
    t_move = T('Would Earth move?'); t_tech = T('Technically'); t_eq = T('An earthquake?'); t_bar = T('Barely.')
    t_sens = T('Nearby sensors'); t_prob = T('The real problem'); t_home = T('8 billion people trying')
    t_road = T('Roads jam'); t_food = T('Food and water'); t_noth = T('The jump would be nothing'); t_chaos = T('The journey home')
    END = ctx.total

    def s_space(c, lt, t):  # Earth from space, little people popping on the rim
        space(c, t)
        z = 1 + 0.08 * lt
        with cam(c, z, W / 2, 1150):
            earth(c, W / 2, 1650, 760, rot=t * 12, t=t)
            for i in range(28):
                a = math.radians(-70 + i * 5)
                hop = max(0, math.sin(t * 7 + i)) * 0.6
                x = W / 2 + math.sin(a) * 760; y = 1650 - math.cos(a) * 760
                with at(c, x, y, rot=math.degrees(a)):
                    person(c, 0, 0, 0.32, seed=i, jump=hop, face=False)

    def s_max_q(c, lt, t):
        sky(c, '#5ab8ff', '#dff4ff', sun=(860, 380))
        cloud(c, 230 + lt * 20, 420, 0.9); cloud(c, 760 - lt * 15, 560, 0.7)
        hills(c, 1250, '#79cc58', '#a9e48b', seed=1)
        crowd(c, 1120, 1250, 40, t, seed=3, s0=0.35, s1=0.55, wave=True)
        draw_max(c, W / 2, 1330, 0.95, 'shocked', t)

    def s_count8(c, lt, t):  # crowd from above + rolling counter
        rgrad(c, W / 2, 900, 1100, '#9be27a', '#4e9d3a')
        z = 1.5 - 0.45 * ease(lt / (t_img + 1.6 - t_img))
        with cam(c, z, W / 2, 900):
            crowd_top(c, W / 2, 900, 900, 900, t, seed=2)
        n = int(8e9 * ease_out(lt / 1.3))
        big_number(c, f'{n:,}', W / 2, 520, 112, '#ffd400')
        text(c, 'PEOPLE', W / 2, 640, 58, '#ffffff')

    def s_plain(c, lt, t):  # wide: crowd to the horizon, Max in front
        sky(c, '#7cc6ff', '#fff3d6', sun=(200, 520))
        hills(c, 900, '#6fc24f', '#9ddb7d', seed=4)
        with cam(c, 1 + 0.05 * lt, W / 2, 1000):
            crowd(c, 820, 1150, 420, t, seed=9, s0=0.12, s1=0.55, x0=-200, x1=W + 200)
            draw_max(c, 820, 1330, 0.75, 'point', t, flip=True)

    def countdown(num, angle):
        def f(c, lt, t):
            sky(c, '#2f7bff', '#bfe3ff')
            if angle == 'low':
                with cam(c, 1.15, W / 2, 1000):
                    hills(c, 1180, '#6fc24f', '#9ddb7d', seed=5)
                    crowd(c, 1000, 1350, 90, t, seed=num, s0=0.45, s1=1.1, crouch=1)
            else:
                hills(c, 1150, '#6fc24f', '#9ddb7d', seed=6)
                crowd(c, 950, 1250, 220, t, seed=num + 10, s0=0.25, s1=0.7, crouch=1)
            k = back(lt / 0.25)
            glow(c, W / 2, 620, 420, '#ffffff', 0.35)
            big_number(c, str(num), W / 2, 620, 360, '#ffd400', s_=max(0.05, k))
        return f

    def s_one_max(c, lt, t):
        sky(c, '#2f7bff', '#bfe3ff')
        hills(c, 1250, '#6fc24f', '#9ddb7d', seed=7)
        with cam(c, 1.25 + 0.1 * lt, W / 2, 900):
            draw_max(c, W / 2, 1330, 1.0, 'stand', t, expr='determined')
        big_number(c, '1', 840, 470, 260, '#ffd400', s_=max(0.05, back(lt / 0.25)))

    def s_jump(c, lt, t):  # everybody in the air
        sky(c, '#1f6fff', '#aee0ff')
        burst(c, W / 2, 700, 260, 900, 18, '#ffffff', 0.35, rot=t)
        hills(c, 1250, '#6fc24f', '#9ddb7d', seed=8)
        k = math.sin(clamp(lt / 0.55) * math.pi)
        crowd(c, 1050, 1300, 160, t, seed=12, s0=0.3, s1=0.8, jump=k * 1.4, arms=1.0)
        with at(c, 0, -k * 160):
            draw_max(c, W / 2, 1330, 0.9, 'cheer', t)
        text(c, 'JUMP!', W / 2, 520, 190, '#ffd400', lw=18)

    def s_earth_q(c, lt, t):
        space(c, t, seed=4)
        shake = math.sin(t * 60) * 3 * math.exp(-lt * 3)
        earth(c, W / 2 + shake, 800, 400, rot=40 + t * 10, t=t)
        text(c, '?', 820, 480, 160, '#ffd400', lw=14)

    def s_atom(c, lt, t):  # Earth's shift vs an atom
        rgrad(c, W / 2, 800, 1200, '#2b2f77', '#0b0d26')
        atom(c, W / 2, 660, 270, t)
        text(c, '1 ATOM', W / 2, 340, 74, '#8fdcff')
        k = ease_out((lt - 0.6) / 0.6)
        if k > 0:
            line(c, [(W / 2 - 3, 1000), (W / 2 + 3, 1000)], 6, '#ff5964')
            magnifier(c, W / 2, 1000, 80)
            label_pill(c, "EARTH'S MOVE", W / 2, 1100, 44, a=k)

    def s_seis_big(c, lt, t):
        vgrad(c, '#ffe7b8', '#ffd08a')
        with cam(c, 1.1, W / 2, 900):
            rrect(c, 140, 560, 800, 520, 40, '#4a5a7a', lw=8)
            seismo(c, 180, 640, 720, 300, t, blip=0)
            limb(c, [(540, 560), (540, 780)], 10, '#2a2a35', lw=4)
        text(c, 'EARTHQUAKE?', W / 2, 400, 96, '#ff5964')

    def s_barely(c, lt, t):
        sky(c, '#5ab8ff', '#e8f7ff')
        ground(c, 1300, '#7ccf5c')
        tree(c, 170, 1300, 1.1); tree(c, 930, 1300, 0.9, '#5cb85c')
        draw_max(c, W / 2, 1330, 0.95, 'shrug', t)

    def s_blip(c, lt, t):
        vgrad(c, '#e9f4ff', '#c7e2ff')
        seismo(c, 60, 560, 960, 420, t * 0.3, blip=26 * ease(lt / 0.6), scroll=120)
        magnifier(c, W / 2, 770, 150)
        label_pill(c, 'TINY BLIP', W / 2, 1060, 52)

    def s_problem(c, lt, t):
        sky(c, '#ff9a5a', '#ffe0b5', sun=(860, 560))
        hills(c, 1180, '#5aa84a', '#86c56a', seed=10)
        crowd(c, 1030, 1220, 140, t, seed=15, s0=0.3, s1=0.6)
        draw_max(c, 300, 1330, 0.85, 'think', t)
        warn(c, 790, 640, 1.1 + 0.05 * math.sin(t * 8))

    def s_home(c, lt, t):  # map: arrows of people heading home
        vgrad(c, '#bfe6a8', '#8fd07a')
        r = random.Random(1)
        cx, cy = W / 2, 900
        for i in range(14):
            a = i * 2 * math.pi / 14 + 0.2; d = 380 + 60 * math.sin(i * 3)
            hx, hy = cx + math.cos(a) * d, cy + math.sin(a) * d * 1.35
            line(c, [(cx, cy), (hx, hy)], 10, '#ffffff', 0.7)
            k = (lt * 0.5 + i * 0.07) % 1
            person(c, lerp(cx, hx, k), lerp(cy, hy, k) + 30, 0.35, seed=i, walk=t * 8 + i, face=False)
            with at(c, hx, hy - 30, s=0.5):
                poly(c, [(-50, 0), (0, -45), (50, 0), (50, 55), (-50, 55)], r.choice(SHIRTS), lw=6)
        crowd_top(c, cx, cy, 120, 120, t, seed=8)
        label_pill(c, 'HOME', 820, 360, 54)

    def s_jam(c, lt, t):  # traffic jam from above + calendar
        vgrad(c, '#7a8a9a', '#5a6a7a')
        with cam(c, 1.0, W / 2, 900, rot=-12):
            c.drawRect(skia.Rect(150, -400, 930, 2400), paint('#3d4450'))
            for lx in (345, 540, 735):
                for yy in range(-400, 2400, 90): line(c, [(lx, yy), (lx, yy + 45)], 8, '#ffffff', 0.7)
            r = random.Random(4)
            for lane in range(4):
                for k in range(16):
                    car_top(c, 245 + lane * 195, -300 + k * 150 + (lane % 2) * 60 + math.sin(t + k) * 2, 0.95, r.choice(SHIRTS))
        day = 1 + int(lt * 9)
        calendar(c, 820, 420, 0.75, 'DAY', str(day))

    def s_food(c, lt, t):
        vgrad(c, '#f7f3ea', '#e4dccb')
        n = max(0, 15 - int(lt * 12))
        items = [('bottle', '#4cc9f0') if i % 2 else ('box', '#ffd166') for i in range(15)]
        items = [it if i < n else None for i, it in enumerate(items)]
        shelf(c, W / 2, 1050, 820, items)
        draw_max(c, 820, 1350, 0.62, 'sad' if False else 'tired', t)

    def s_nothing(c, lt, t):
        sky(c, '#5ab8ff', '#e8f7ff')
        ground(c, 1300, '#7ccf5c')
        draw_max(c, W / 2, 1330, 0.95, 'jump', t * 0.6)

    def s_chaos(c, lt, t):
        sky(c, '#ff7a59', '#ffd6a5', sun=(200, 520))
        with cam(c, 1.05 + 0.03 * lt, W / 2, 1000):
            ground(c, 1100, '#8a9aa8')
            for k in range(7):
                car(c, (k * 210 + t * 30) % 1500 - 200, 1180 + (k % 2) * 40, 0.85, SHIRTS[k % len(SHIRTS)], flip=k % 2 == 0)
            crowd(c, 1000, 1150, 60, t, seed=21, s0=0.3, s1=0.5, wave=True)
            draw_max(c, W / 2, 1420, 0.8, 'shocked', t)

    TQ = T('What would happen')
    def HOOK(c, lt, t): s_jump(c, lt % 0.9, t)
    S = [(0.0, TQ, HOOK), (TQ, TQ + 1.8, s_space), (TQ + 1.8, t_img, s_max_q), (t_img, t_img + 1.6, s_count8), (t_img + 1.6, t_3, s_plain),
         (t_3, t_2, countdown(3, 'wide')), (t_2, t_1, countdown(2, 'low')), (t_1, t_jump, s_one_max), (t_jump, t_move, s_jump),
         (t_move, t_tech, s_earth_q), (t_tech, t_eq, s_atom), (t_eq, t_bar, s_seis_big), (t_bar, t_sens, s_barely),
         (t_sens, t_prob, s_blip), (t_prob, t_home, s_problem), (t_home, t_road, s_home), (t_road, t_food, s_jam),
         (t_food, t_noth, s_food), (t_noth, t_chaos, s_nothing), (t_chaos, END, s_chaos)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "impact", "t": T('3…')}, {"kind": "impact", "t": T('2…')}, {"kind": "impact", "t": T('1…')},
            {"kind": "bang", "t": T('jump.')}, {"kind": "cheer", "t": T('jump.')}, {"kind": "impact", "t": T('Roads jam')}]
