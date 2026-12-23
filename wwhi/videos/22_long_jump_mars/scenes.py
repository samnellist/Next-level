"""WWHI 22: Olympics on Mars. Mars gravity = 0.38 g. For the same take-off, projectile range scales with 1/g:
8.95 m (Mike Powell, 1991) -> ~23.5 m; a tennis court is 23.77 m long. High jump: centre-of-mass rise ~1.25 m x 2.6
+ ~1.2 m ~ 4.4 m. Shot put record 23.56 m (Crouser) -> ~62 m (ignoring the thin air)."""
import math, random
from toon import *
from props import *
from max2d import draw_max

G = 1040


def build(ctx):
    T = ctx.T
    t_q = T('What would happen'); t_38 = T('Gravity there'); t_powell = T("Mike Powell's"); t_same = T('With the same'); t_23 = T("he'd fly")
    t_high = T('High jumpers'); t_shot = T('And the shot put'); t_suit = T("Just don't forget"); t_follow = T('Follow for'); t_which = T('Which event'); END = ctx.total

    def mx(c, x, y, s, pose, t, **kw): draw_max(c, x, y, s, pose, t, helmet=True, tg=t, **kw)

    def jump_shot(c, lt, t, dist_m, px_per_m=36, label=None, court=False):
        mars_ground(c, G, t)
        sandpit(c, 60, G + 140, 960, px_per_m, marks=(5, 10, 15, 20, 25) if dist_m > 10 else (2, 4, 6, 8))
        if court:
            c.drawRect(skia.Rect(60, G + 60, 60 + 23.77 * px_per_m, G + 220), paint('#3a7bd5', 0.35)); c.drawRect(skia.Rect(60, G + 60, 60 + 23.77 * px_per_m, G + 220), paint('#ffffff', 0.9, stroke=5))
            text(c, 'TENNIS COURT', 60 + 11.9 * px_per_m, G + 280, 44, '#ffffff')
        k = ease_out(clamp(lt / 1.6))
        x = 60 + dist_m * px_per_m * k; y = G + 140 - 520 * 4 * k * (1 - k) * min(1, dist_m / 20)
        mx(c, x, y, 0.45, 'jump' if 0.05 < k < 0.95 else 'cheer', t)
        if label: label_pill(c, label, W / 2, 420, 80, '#ffd400')

    def s_hook(c, lt, t): jump_shot(c, lt, t, 23.5, court=True, label='~23 m')

    def s_q(c, lt, t):
        mars_ground(c, G, t)
        mx(c, W / 2, G + 160, 0.95, 'shocked', t)
        label_pill(c, 'MARS OLYMPICS', W / 2, 420, 64, '#ff8a3c', '#ffffff')

    def s_38(c, lt, t):
        space(c, t, seed=2)
        circle(c, 330, 880, 220, '#c8673a', lw=7); crater(c, 290, 820, 40); crater(c, 380, 950, 30)
        earth(c, 800, 880, 150, rot=t * 10, t=t)
        big_number(c, '38%', 330, 1230, 120, '#ffd400'); text(c, 'GRAVITY', 330, 1340, 50, '#ffffff')

    def s_powell(c, lt, t):
        track_side(c, 1250, 10, px_per_m=50)
        sandpit(c, 60, 1330, 960, 100, marks=(2, 4, 6, 8))
        k = ease_out(clamp(lt / 1.4)); x = 60 + 8.95 * 100 * k
        draw_max(c, x, 1330 - 300 * 4 * k * (1 - k), 0.45, 'jump' if k < 0.95 else 'cheer', t)
        label_pill(c, '8.95 m', W / 2, 420, 80, '#ffd400')
        calendar(c, 900, 560, 0.45, 'EARTH', '1991', head='#06d6a0')

    def s_same(c, lt, t):
        mars_ground(c, G, t)
        mx(c, 330, G + 160, 0.9, 'run', t)
        speed_lines(c, t, 16, '#ffffff', 0.4, 900, 1400, speed=2600)

    def s_23(c, lt, t): jump_shot(c, lt, t, 23.5, court=True, label='23 m')

    def s_high(c, lt, t):
        mars_ground(c, G, t)
        high_jump(c, W / 2, G + 200, 4.0 * 150)
        k = math.sin(clamp(lt / 1.6) * math.pi)
        mx(c, W / 2 - 200 + 400 * clamp(lt / 1.6), G + 200 - k * 760, 0.5, 'jump', t)
        label_pill(c, '4 m+', 180, G - 200, 64, '#ffd400')

    def s_shot(c, lt, t):
        mars_ground(c, G, t)
        k = clamp(lt / 2.2)
        pts = [(lerp(140, 1000, u / 30), G + 60 - 700 * 4 * (u / 30) * (1 - u / 30)) for u in range(int(k * 30) + 1)]
        if len(pts) > 1: line(c, pts, 6, '#ffffff', 0.6)
        circle(c, *pts[-1], 24, '#8d99ae', lw=5)
        mx(c, 140, G + 160, 0.6, 'point', t)
        label_pill(c, '60 m+', W / 2, 420, 80, '#ffd400')

    def s_suit(c, lt, t):
        mars_ground(c, G, t)
        mx(c, W / 2, G + 160, 1.0, 'wave', t)

    def s_which(c, lt, t):
        mars_ground(c, G, t)
        for i, lab in enumerate(('LONG JUMP', 'HIGH JUMP', 'SHOT PUT')):
            label_pill(c, lab, W / 2, 500 + i * 140, 56, ['#ffd400', '#06d6a0', '#ff8a3c'][i], INK)
        mx(c, W / 2, G + 220, 0.75, 'cheer', t)

    S = [(0.0, t_q, s_hook), (t_q, t_38, s_q), (t_38, t_powell, s_38), (t_powell, t_same, s_powell), (t_same, t_23, s_same), (t_23, t_high, s_23),
         (t_high, t_shot, s_high), (t_shot, t_suit, s_shot), (t_suit, t_follow, s_suit), (t_follow, END, s_which)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "whistle", "t": 0.2}, {"kind": "impact", "t": 1.6}, {"kind": "reveal", "t": T('Gravity there') + 0.4}, {"kind": "whistle", "t": T("he'd fly")},
            {"kind": "boing", "t": T('High jumpers')}, {"kind": "flyby", "t": T('And the shot put')}]
