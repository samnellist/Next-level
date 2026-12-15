"""WWHI 05: What if you worked out every day for 30 days? (cartoon)
Fact check: soreness (DOMS) peaks 24-72 h after exercise; early strength gains are mostly neural;
training without recovery (overreaching) can lower performance; muscle is built during recovery.
Look: night-gym navy + punchy reds/greens."""
import math, random
from toon import *
from props import *
from max2d import draw_max, draw_head, pose_targets, ik, SHOULDER, UPPER_ARM, LOWER_ARM, HIP_Y


def max_with_bar(c, x, y, s, t, weight=1.0, expr='determined'):
    """Max doing overhead presses with a barbell that sits in his hands"""
    P = pose_targets('lift', t)
    hands = []
    for sx_, side in ((-1, 'l'), (1, 'r')):
        sh = (sx_ * SHOULDER[0], SHOULDER[1]); tx, ty = P['h' + side]
        _, end = ik(sh[0], sh[1], tx, ty, UPPER_ARM, LOWER_ARM, P['bend_' + side])
        hands.append((end[0], end[1] + 10 + P['dy']))
    hy = sum(h[1] for h in hands) / 2
    with at(c, x, y, s=s):
        rrect(c, -330, hy - 10, 660, 20, 8, '#c0c7d1', lw=5, cel=False)
        for sx in (-1, 1):
            for k in range(int(1 + weight * 2)):
                rrect(c, sx * (250 + k * 36) - 18, hy - 70 - k * 6, 36, 140 + k * 12, 10, '#2b2d42' if k % 2 == 0 else '#ef476f', lw=6)
    draw_max(c, x, y, s, 'lift', t, expr=expr)


def build(ctx):
    T = ctx.T
    t_d1 = T('Day 1:'); t_full = T('Full of energy'); t_d3 = T('Day 3:'); t_stairs = T('Stairs become'); t_w1 = T('Week 1:')
    t_easier = T('Workouts start'); t_w2 = T('Week 2:'); t_brain = T('mostly because'); t_w3 = T('Week 3:'); t_tired = T('you start feeling')
    t_d30 = T('Day 30:'); t_rested = T('if you rested'); t_didnt = T("If you didn't"); t_secret = T('The secret?')
    t_gym = T("Muscles don't grow"); t_rest = T('They grow while'); END = ctx.total

    def s_gym_in(c, lt, t):
        gym(c)
        draw_max(c, lerp(-150, 380, ease(lt / 1.3)), 1360, 0.95, 'walk' if lt < 1.3 else 'wave', t)

    def s_cal_flip(c, lt, t):
        vgrad(c, '#ef476f', '#ffb3c1')
        d = 1 + int(29 * ease(lt / 1.4))
        calendar(c, W / 2, 800, 1.6, 'DAY', str(d), head='#2b2d42')

    def s_amazing(c, lt, t):
        gym(c, accent='#06d6a0')
        for i in range(8):
            a = i * 0.785 + t; r_ = 360 + 20 * math.sin(t * 5 + i)
            circle(c, 540 + math.cos(a) * r_, 900 + math.sin(a) * r_ * 0.8, 12, '#fff3a0', ink=False, cel=False)
        draw_max(c, W / 2, 1360, 1.0, 'flex', t, expr='grin')
        calendar(c, 850, 520, 0.55, 'DAY', '1', head='#06d6a0')

    def s_energy(c, lt, t):
        vgrad(c, '#06d6a0', '#c7f9e8')
        battery(c, 280, 820, 1.2, 1.0)
        draw_max(c, 760, 1360, 0.85, 'cheer', t)

    def s_sore(c, lt, t):
        gym(c, accent='#ff5964')
        draw_max(c, W / 2, 1360, 1.0, 'sore', t)
        for (dx, dy) in ((-60, -260), (90, -560), (-110, -450)):
            glow(c, W / 2 + dx, 1360 + dy, 90 + 15 * math.sin(t * 9), '#ff3b3b', 0.55)
        calendar(c, 850, 520, 0.55, 'DAY', '3', head='#ff5964')

    def s_stairs(c, lt, t):
        vgrad(c, '#ffe3c2', '#fff6ea')
        stairs(c, 330, 1400, 9, (90, 100), face=True, t=t)
        draw_max(c, 170, 1400, 0.7, 'tired', t)
        label_pill(c, 'ENEMY', 780, 360, 60, '#ff5964', '#ffffff')

    def s_week1(c, lt, t):
        gym(c, accent='#4361ee')
        max_with_bar(c, W / 2, 1360, 0.95, t, 0.6)
        calendar(c, 860, 520, 0.55, 'WEEK', '1', head='#4361ee')

    def s_easier(c, lt, t):
        vgrad(c, '#a9def9', '#e4f6ff')
        c.drawRect(skia.Rect(0, 1360, W, H), paint('#4a3b35')); line(c, [(0, 1360), (W, 1360)], 6)
        treadmill(c, W / 2 - 40, 1330, 1.0, t)
        draw_max(c, W / 2 - 80, 1290, 0.9, 'run', t, expr='grin')

    def s_week2(c, lt, t):
        gym(c, accent='#f78c40')
        max_with_bar(c, W / 2, 1360, 1.0, t, 1.0, expr='grin')
        calendar(c, 860, 520, 0.55, 'WEEK', '2', head='#f78c40')

    def s_brain(c, lt, t):
        rgrad(c, W / 2, 800, 1100, '#3a2f6b', '#141030')
        brain(c, 330, 560, 1.15, t)
        muscle_arm(c, 760, 1120, 1.1, pump=0.5 + 0.5 * math.sin(t * 6))
        # signals travelling brain -> arm
        for i in range(4):
            k = (t * 1.2 + i * 0.25) % 1
            x = lerp(430, 760, k); y = lerp(680, 980, k) + math.sin(k * 12) * 20
            bolt_icon(c, x, y, 0.35)
        label_pill(c, 'BRAIN → MUSCLE', W / 2, 330, 48, '#ffd166')

    def s_week3(c, lt, t):
        vgrad(c, '#2b2d42', '#4a4e69')
        week_grid(c, W / 2, 760, 1.15, ticks=min(7, 1 + int(lt * 6)))
        label_pill(c, 'NO REST DAYS', W / 2, 460, 56, '#ff5964', '#ffffff')

    def s_moody(c, lt, t):
        vgrad(c, '#5d6678', '#9aa3b5')
        storm(c, 540, 380, 1.3, t)
        draw_max(c, W / 2 - 120, 1360, 0.95, 'tired', t)
        battery(c, 840, 1000, 0.75, 0.12)

    def s_d30(c, lt, t):
        vgrad(c, '#ffd166', '#fff3c4')
        burst(c, W / 2, 800, 260, 900, 18, '#ffffff', 0.5, rot=t * 0.4)
        calendar(c, W / 2, 800, 1.6 * back(clamp(lt / 0.35)) + 0.01, 'DAY', '30', head='#06d6a0')

    def s_progress(c, lt, t):
        gym(c, accent='#06d6a0')
        graph(c, 560, 470, 460, 340, True, ease(lt / 1.4), t)
        draw_max(c, 330, 1360, 1.0, 'flex', t, expr='grin')

    def s_weaker(c, lt, t):
        vgrad(c, '#ffd6d6', '#fff0f0')
        graph(c, 560, 470, 460, 340, False, ease(lt / 1.2), t)
        draw_max(c, 330, 1360, 1.0, 'tired', t)

    def s_secret(c, lt, t):
        rgrad(c, W / 2, 700, 1000, '#4a3fa0', '#17123a')
        glow(c, W / 2, 560, 300, '#ffd400', 0.4 + 0.15 * math.sin(t * 6))
        text(c, '?', W / 2, 560, 300, '#ffd400', lw=24)
        draw_max(c, W / 2, 1380, 0.85, 'think', t)

    def s_not_gym(c, lt, t):
        gym(c)
        dumbbell(c, W / 2, 800, 1.6, rot=-10)
        k = back(clamp((lt - 0.3) / 0.3))
        if lt > 0.3:
            with at(c, W / 2, 800, s=max(0.05, k)):
                line(c, [(-260, -260), (260, 260)], 46, '#ff5964'); line(c, [(260, -260), (-260, 260)], 46, '#ff5964')

    def s_rest(c, lt, t):
        vgrad(c, '#1d2a6b', '#3c4fa0')
        stars(c, 60, seed=3, rect=(0, 0, W, 700), t=t)
        circle(c, 840, 330, 90, '#fff3b0', ink=False, cel=False); circle(c, 880, 300, 80, '#1d2a6b', ink=False, cel=False)
        bed(c, W / 2, 1300, 1.2)
        with at(c, W / 2 - 300, 1020, rot=-80, s=0.62):
            draw_head(c, 'sleep', t)
        rrect(c, W / 2 - 250, 1080, 680, 120, 40, '#3ec8f0', lw=7)
        for i in range(3):
            k = (t * 0.6 + i / 3) % 1
            text(c, 'Z', W / 2 - 220 + k * 160 + i * 20, 900 - k * 300, 60 + 40 * k, '#ffffff', a=1 - k)
        muscle_arm(c, 820, 700, 0.55, pump=ease(lt / 2.5))
        label_pill(c, 'GROWING', 820, 470, 46, '#06d6a0', '#ffffff')

    TQ = T('What would happen')
    def HOOK(c, lt, t): s_weaker(c, lt, t)
    S = [(0.0, TQ, HOOK), (TQ, TQ + 1.6, s_gym_in), (TQ + 1.6, t_d1, s_cal_flip), (t_d1, t_full, s_amazing), (t_full, t_d3, s_energy), (t_d3, t_stairs, s_sore),
         (t_stairs, t_w1, s_stairs), (t_w1, t_easier, s_week1), (t_easier, t_w2, s_easier), (t_w2, t_brain, s_week2), (t_brain, t_w3, s_brain),
         (t_w3, t_tired, s_week3), (t_tired, t_d30, s_moody), (t_d30, t_rested, s_d30), (t_rested, t_didnt, s_progress),
         (t_didnt, t_secret, s_weaker), (t_secret, t_gym, s_secret), (t_gym, t_rest, s_not_gym), (t_rest, END, s_rest)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "impact", "t": T('the soreness hits')}, {"kind": "impact", "t": T('Day 30:')},
            {"kind": "impact", "t": T("Muscles don't grow") + 0.3}]
