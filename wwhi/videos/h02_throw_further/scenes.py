"""HTG 02: throw further. Kinetic chain: legs -> hips -> shoulders -> arm (proximal-to-distal sequencing); step with the opposite foot, side-on stance; release slightly upward."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Most people'); t2 = T('Weak'); t3 = T('Instead'); t4 = T('Step forward'); t5 = T('Turn your'); t6 = T('The power'); t7 = T('Let it go'); t8 = T('Now watch')

    def field(c, t): sky(c); hills(c, 1150, seed=1); ground(c, 1150, '#7ccf5c')

    def throw(c, lt, t, far=True):
        field(c, t)
        draw_max(c, 220, 1450, 0.9, 'throw', 0.5 + min(lt, 0.25) * 0.6 if lt < 0.4 else 0.95)
        k = clamp((lt - 0.25) / (1.4 if far else 0.6))
        if k > 0:
            dist = 820 if far else 180; hgt = 700 if far else 120
            pts = [(260 + dist * q / 20 * k, 1000 - hgt * 4 * (q / 20 * k) * (1 - q / 20 * k) + 300 * (q / 20 * k) ** 2) for q in range(21)]
            dashed(c, pts, 6, '#ffffff', 0.7); x, y = pts[-1]
            football(c, x, y, 28, rot=t * 600)
            if far and k >= 1: label_pill(c, 'MILES!', W / 2, 450, 90, '#ffd400')

    def s_hook(c, lt, t): throw(c, lt, t)
    def s_arm(c, lt, t): throw(c, lt, t, far=False)
    def s_weak(c, lt, t): throw(c, 1.2, t, far=False); mark(c, 860, 430, ok=False); label_pill(c, 'WEAK', W / 2, 640, 80, '#ff5964', '#ffffff')
    def s_side(c, lt, t):
        vgrad(c, '#1b7a4a', '#0f5132'); footprints(c, W / 2, 900, 2.0, 0.0); label_pill(c, 'SIDE-ON', W / 2, 430, 80, '#ffd400')
        line(c, [(W / 2 - 300, 1200), (W / 2 + 300, 1200)], 10, '#ffffff'); poly(c, [(W / 2 + 340, 1200), (W / 2 + 290, 1170), (W / 2 + 290, 1230)], '#ffffff')
        text(c, 'THROW THIS WAY', W / 2, 1290, 50, '#ffffff')
    def s_step(c, lt, t):
        vgrad(c, '#1b7a4a', '#0f5132'); footprints(c, W / 2, 900, 2.0, ease(clamp(lt / 0.8))); label_pill(c, 'OPPOSITE FOOT', W / 2, 430, 70, '#ffd400')
    def s_chain(c, lt, t):
        vgrad(c, '#1d2a6b', '#0a1240'); chain(c, W / 2, 900, ['LEGS', 'HIPS', 'SHOULDERS', 'ARM'], clamp(lt / 2.6))
        label_pill(c, 'LIKE A WHIP', W / 2, 430, 64, '#ffffff', INK)
    def s_angle(c, lt, t):
        field(c, t)
        dashed(c, [(200, 1100), (560, 1000), (920, 1120)], 7, '#ff5964', 0.9); mark(c, 950, 1000, ok=False, s=0.7)
        dashed(c, [(200, 1100), (560, 620), (980, 1100)], 7, '#06d6a0', 0.9); mark(c, 600, 520, ok=True, s=0.7)
        label_pill(c, 'SLIGHTLY UP', W / 2, 360, 70, '#06d6a0', '#ffffff')

    S = [(0.0, t1, s_hook), (t1, t2, s_arm), (t2, t3, s_weak), (t3, t4, s_side), (t4, t5, s_step), (t5, t7, s_chain), (t7, t8, s_angle), (t8, END, s_hook)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "whoosh", "t": 0.25}, {"kind": "flyby", "t": 0.5}, {"kind": "fail", "t": T('Weak')}, {"kind": "riser", "t": T('Turn your')}, {"kind": "flyby", "t": T('Now watch') + 0.3}]
