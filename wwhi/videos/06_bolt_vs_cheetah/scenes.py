"""WWHI 06: What if Usain Bolt raced a cheetah? (cartoon)
Race maths (real data): Bolt Berlin 2009 splits; Sarah the cheetah (Cincinnati Zoo 2012) 100 m in 5.95 s.
Race 1: when the cheetah finishes, Bolt is ~55 m. Race 2 (+40 m): Bolt reaches 100 m at 6.29 s -> loses by 0.34 s.
Look: stadium blues + track red; race maps make every result unmistakable."""
import math, random
from toon import *
from props import *
from max2d import draw_max

SPL_T = [0.146, 1.89, 2.88, 3.78, 4.64, 5.47, 6.29, 7.10, 7.92, 8.75, 9.58]


def bolt_x(t):
    if t <= SPL_T[0]: return 0.0
    if t < SPL_T[1]: q = (t - SPL_T[0]) / (SPL_T[1] - SPL_T[0]); return 10 * q ** 1.45
    for i in range(1, len(SPL_T) - 1):
        if t < SPL_T[i + 1]: q = (t - SPL_T[i]) / (SPL_T[i + 1] - SPL_T[i]); return i * 10 + 10 * q
    o = t - 9.58; return 100 + 11.6 * o - 1.6 * o * o if o < 3 else 120


def cheetah_x(t):
    V, TAU = 22.3, 1.5
    if t <= 0: return 0.0
    if t <= 5.95: return V * (t - TAU * (1 - math.exp(-t / TAU)))
    o = t - 5.95; v = V * (1 - math.exp(-5.95 / TAU)); return 100 + v * o - 4 * o * o if o < 2.5 else 100 + v * 2.5 - 25


def pw(t, pts):
    if t <= pts[0][0]: return pts[0][1]
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if t <= b: return x + (y - x) * (t - a) / (b - a)
    return pts[-1][1]


def build(ctx):
    T = ctx.T
    t_holds = T('Bolt holds'); t_958 = T('9.58'); t_fast = T('The fastest'); t_ran = T('ran 100'); t_595 = T('in 5.95')
    t_marks = T('On your marks'); t_go = T('go.'); t_line = T('The cheetah crosses'); t_ok = T('OK…'); t_what = T('What if Bolt')
    t_go2 = T('Go.', 1); t_close = T('but the cheetah'); t_wins = T('And the cheetah'); t_beat = T('To beat')
    t_45 = T('Bolt would need'); END = ctx.total

    # race clocks mapped to story time
    R1 = [(t_go, 0.0), (t_line + 0.8, 3.4), (t_line + 2.6, 5.95), (t_ok, 6.3)]
    R2 = [(t_go2, 0.0), (t_close, 2.6), (t_wins, 5.4), (t_wins + 1.0, 5.95), (t_beat, 6.32)]

    def s_vs(c, lt, t):
        vgrad(c, '#1d3c8c', '#5aa0ff')
        c.drawRect(skia.Rect(0, 0, W / 2, H), paint('#ffd400', 0.25)); c.drawRect(skia.Rect(W / 2, 0, W, H), paint('#e8a948', 0.25))
        sprinter(c, 290, 1100, 1.05, t, speed=1.0)
        cheetah(c, 760, 1100, 1.05, t, 3.5)
        k = back(clamp(lt / 0.35))
        with at(c, W / 2, 620, s=max(0.05, k)):
            circle(c, 0, 0, 120, '#ff5964', lw=10); text(c, 'VS', 0, 0, 130, '#ffffff', lw=12)

    def s_max_shock(c, lt, t):
        track_side(c, 1250, 20)
        draw_max(c, W / 2, 1380, 0.95, 'shocked', t)

    def s_bolt_run(c, lt, t):
        m = 40 + lt * 8
        track_side(c, 1250, m, px_per_m=60)
        speed_lines(c, t, 20, '#ffffff', 0.4, 700, 1400)
        sprinter(c, W / 2, 1300, 1.25, t, speed=1.0)
        label_pill(c, 'WORLD RECORD', W / 2, 420, 60, '#ffd166')

    def s_958(c, lt, t):
        vgrad(c, '#2b2d42', '#4a4e69')
        v = min(9.58, 9.58 * ease_out(lt / 0.7))
        stopwatch(c, W / 2, 800, 330, f'{v:.2f}s', hand=v / 10)
        sprinter(c, 840, 1330, 0.55, t, speed=0)

    def s_sarah(c, lt, t):
        vgrad(c, '#ffb347', '#ffe9b8')
        burst(c, W / 2, 800, 200, 900, 16, '#ffffff', 0.35, rot=t * 0.3)
        with cam(c, 1.15 + 0.08 * lt, W / 2, 1000):
            cheetah(c, W / 2 - 80, 1250, 1.5, t, 0)
        label_pill(c, 'SARAH', W / 2, 430, 80, '#ffd400')

    def s_ch_run(c, lt, t):
        m = 30 + lt * 14
        track_side(c, 1250, m, px_per_m=40)
        speed_lines(c, t, 30, '#ffffff', 0.5, 650, 1400, speed=4200)
        cheetah(c, W / 2, 1290, 1.25, t, 4)

    def s_595(c, lt, t):
        vgrad(c, '#7a4a1f', '#e8a948')
        v = min(5.95, 5.95 * ease_out(lt / 0.7))
        stopwatch(c, W / 2, 760, 330, f'{v:.2f}s', hand=v / 10)
        draw_max(c, 830, 1380, 0.6, 'shocked', t)

    def s_marks(c, lt, t):
        track_side(c, 1250, 3, px_per_m=70)
        cheetah(c, 600, 1190, 0.75, t, 0)
        sprinter(c, 250, 1300, 0.95, t, speed=0, crouch=True)
        draw_max(c, 880, 1400, 0.6, 'wave', t)

    def s_race_side(c, lt, t):  # tracking the cheetah as it blasts past
        rt = pw(t, R1); b = bolt_x(rt); ch = cheetah_x(rt)
        track_side(c, 1250, ch - 2, px_per_m=34)
        speed_lines(c, t, 18, '#ffffff', 0.4, 650, 1400, speed=3500)
        sx = lambda m: W / 2 + (m - (ch - 2)) * 34
        cheetah(c, sx(ch), 1210, 0.85, t, 4)
        sprinter(c, sx(b), 1330, 0.9, t, speed=1)
        label_pill(c, f'{rt:.2f} s', W / 2, 420, 60, '#ffffff')

    def s_map1(c, lt, t):
        rt = pw(t, R1)
        race_map(c, bolt_x(rt), cheetah_x(rt), t=t)
        label_pill(c, f'{rt:.2f} s', 900, 300, 50, '#ffffff')
        if rt >= 5.94:
            label_pill(c, 'CHEETAH WINS', 900, 400, 44, '#ff5964', '#ffffff')

    def s_rewind(c, lt, t):
        rt = pw(t, [(t_ok, 6.3), (t_ok + 0.4, 6.3), (t_what - 0.1, 0.0)])
        race_map(c, bolt_x(rt), cheetah_x(rt), t=t)
        draw_max(c, 900, 1500, 0.45, 'think', t)

    def s_map40(c, lt, t):
        race_map(c, 40.0, 0.0, t=t, bracket=40)

    def s_bolt_fly(c, lt, t):
        rt = pw(t, R2); b = 40 + bolt_x(rt)
        track_side(c, 1250, b, px_per_m=60)
        speed_lines(c, t, 24, '#ffffff', 0.45, 650, 1400, speed=3600)
        sprinter(c, W / 2, 1300, 1.25, t, speed=1)

    def s_chase(c, lt, t):
        rt = pw(t, R2); b = 40 + bolt_x(rt); ch = cheetah_x(rt)
        track_side(c, 1250, b - 3, px_per_m=40)
        speed_lines(c, t, 18, '#ffffff', 0.35, 650, 1400, speed=3600)
        sx = lambda m: W / 2 + (m - (b - 3)) * 40
        cheetah(c, sx(ch), 1210, 0.85, t, 4)
        sprinter(c, sx(b), 1330, 0.95, t, speed=1)
        label_pill(c, f'GAP {max(0, b - ch):.0f} m', W / 2, 420, 60, '#ff5964', '#ffffff')

    def s_photo(c, lt, t):  # photo finish, slow motion, camera locked on the line
        rt = pw(t, R2); b = 40 + bolt_x(rt); ch = cheetah_x(rt)
        track_side(c, 1250, 99.0, px_per_m=150)
        sx = lambda m: W / 2 + (m - 99.0) * 150
        st = 2.0 + rt * 0.6  # slow motion legs
        cheetah(c, sx(ch) - 120, 1210, 0.85, st, 4)
        sprinter(c, sx(b) - 60, 1330, 0.95, st, speed=1)
        label_pill(c, 'PHOTO FINISH', W / 2, 330, 50, '#ff5964', '#ffffff')
        txt = f'CHEETAH 5.95 s' if rt >= 5.95 else f'{rt:.2f} s'
        label_pill(c, txt, W / 2, 440, 50, '#ffffff')
        if rt >= 6.29: label_pill(c, 'BOLT 6.29 s', W / 2, 540, 50, '#ffd400')

    def s_think(c, lt, t):
        track_side(c, 1250, 50)
        draw_max(c, W / 2, 1380, 0.95, 'think', t)

    def s_map45(c, lt, t):
        race_map(c, 45.0, 0.0, t=t, bracket=45)
        draw_max(c, 930, 1560, 0.42, 'cheer', t)

    TQ = T('What would happen')
    def HOOK(c, lt, t):
        race_map(c, 40 + bolt_x(min(lt * 2.2, 6.29)), cheetah_x(min(lt * 2.2, 6.29)), t=t, bracket=40)
    S = [(0.0, TQ, HOOK), (TQ, TQ + 1.3, s_vs), (TQ + 1.3, t_holds, s_max_shock), (t_holds, t_958, s_bolt_run), (t_958, t_fast, s_958), (t_fast, t_ran, s_sarah),
         (t_ran, t_595, s_ch_run), (t_595, t_marks, s_595), (t_marks, t_go, s_marks), (t_go, t_line + 0.8, s_race_side),
         (t_line + 0.8, t_ok, s_map1), (t_ok, t_what, s_rewind), (t_what, t_go2, s_map40), (t_go2, t_close, s_bolt_fly),
         (t_close, t_wins, s_chase), (t_wins, t_beat, s_photo), (t_beat, t_45, s_think), (t_45, END, s_map45)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "bang", "t": T('go.')}, {"kind": "cheer", "t": T('go.') + 0.2}, {"kind": "rewind", "t": T('OK…') + 0.4, "d": 1.3},
            {"kind": "bang", "t": T('Go.', 1)}, {"kind": "cheer", "t": T('but the cheetah')}, {"kind": "impact", "t": T('And the cheetah') + 1.0}]


def EXTRAS(ctx):
    return [{"kind": "rewind", "a": ctx.T('OK…') + 0.4, "b": ctx.T('What if Bolt') - 0.1}]
