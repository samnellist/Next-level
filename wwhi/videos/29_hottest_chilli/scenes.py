"""WWHI 29 chilli (realistic shots). Facts unchanged from scenes_cartoon.py."""
from shots import shot, big_label, ecg
from toon import *


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

P = 'assets/hh/scenes/chilli/'


def build(ctx):
    T = ctx.T; END = ctx.total
    a = T('And you'); b = T('Pepper X'); c_ = T('A jalapeño', 1); d = T('Your brain'); e = T('You sweat'); f = T('you might'); g = T('Water just'); h = T('Milk actually'); i = T('The pain')
    S = [(0.0, a, shot(P + '01_fire.png', 'punch', shake_at=(0.1, 1.2), extra=lambda c, lt, t: big_label(c, '500X HOTTER', lt, y=1580, size=90, delay=0.3))),
         (a, b, shot(P + '02_pepperx.png', 'in', dur=b - a)),
         (b, c_, shot(P + '02_pepperx.png', 'out', dur=c_ - b, extra=lambda c, lt, t: big_label(c, '2,700,000 SCOVILLE', lt, y=1580, size=70))),
         (c_, d, shot(P + '03_jalapeno.png', 'in', dur=d - c_, extra=lambda c, lt, t: big_label(c, '5,000', lt, y=1580, fill='#06d6a0', tc='#ffffff'))),
         (d, e, shot(P + '04_brain.png', 'in', dur=e - d)),
         (e, f, shot(P + '05_sweat.png', 'punch')),
         (f, g, shot(P + '06_sick.png', 'in', dur=g - f)),
         (g, h, shot(P + '07_water.png', 'in', dur=h - g, extra=lambda c, lt, t: big_label(c, 'WATER SPREADS IT', lt, y=1580, fill='#ff3b3b', tc='#ffffff', size=70))),
         (h, i, shot(P + '08_milk.png', 'in', dur=i - h, extra=lambda c, lt, t: big_label(c, 'MILK HELPS', lt, y=1580, fill='#06d6a0', tc='#ffffff'))),
         (i, END, shot(P + '09_relief.png', 'in', dur=END - i))]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boom", "t": 0.1}, {"kind": "riser", "t": T('Pepper X')}, {"kind": "impact", "t": T('Your brain')}, {"kind": "fail", "t": T('You sweat')},
            {"kind": "groan", "t": T('Water just')}, {"kind": "sparkle", "t": T('Milk actually')}]
