"""WWHI 30 hold breath (realistic shots, on-screen timer kept). Facts unchanged from scenes_cartoon.py."""
from shots import shot, big_label, ecg
from toon import *


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

P = 'assets/hh/scenes/breath/'


def build(ctx):
    T = ctx.T; END = ctx.total
    a = T('Most people'); b = T('That burning'); c_ = T('Its carbon'); d = T('If you trained'); e = T('and freedivers'); f = T('The world record'); g = T('But never'); h = T('So how long')
    S = [(0.0, a, shot(P + '01_hold.png', 'in', dur=a)),
         (a, b, shot(P + '02_strain.png', 'in', dur=b - a, extra=lambda c, lt, t: big_label(c, '30 - 90 SECONDS', lt, y=520))),
         (b, c_, shot(P + '03_lungs.png', 'in', dur=c_ - b, extra=lambda c, lt, t: big_label(c, 'NOT LOW OXYGEN', lt, y=520, size=80))),
         (c_, d, shot(P + '04_co2.png', 'in', dur=d - c_, extra=lambda c, lt, t: big_label(c, 'CO2 BUILDING UP', lt, y=520, fill='#ff3b3b', tc='#ffffff', size=80))),
         (d, e, shot(P + '05_train.png', 'in', dur=e - d)),
         (e, f, shot(P + '06_diver.png', 'down', dur=f - e, extra=lambda c, lt, t: big_label(c, '5+ MINUTES', lt, y=520))),
         (f, g, shot(P + '07_record.png', 'in', dur=g - f, extra=lambda c, lt, t: big_label(c, 'RECORD: 11+ MINUTES', lt, y=520, size=80))),
         (g, h, shot(P + '08_buddy.png', 'in', dur=h - g, extra=lambda c, lt, t: big_label(c, 'NEVER ALONE IN WATER', lt, y=520, fill='#ff3b3b', tc='#ffffff', size=74))),
         (h, END, shot(P + '09_exhale.png', 'in', dur=END - h))]
    return seg(S, END)


def EXTRAS(ctx):
    return [{'kind': 'timer', 'a': 1.0, 'b': ctx.total, 't': [1.0, ctx.total], 'v': [0.0, ctx.total - 1.0], 'x': W / 2, 'y': 1590}]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "portal", "t": 0.1}, {"kind": "riser", "t": T('Most people')}, {"kind": "impact", "t": T('Its carbon')}, {"kind": "reveal", "t": T('and freedivers') + 0.5},
            {"kind": "applause", "t": T('The world record')}, {"kind": "whistle", "t": T('But never')}]
