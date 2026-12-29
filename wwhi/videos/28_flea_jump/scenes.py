"""WWHI 28 flea (realistic shots). Facts unchanged from scenes_cartoon.py."""
from shots import shot, big_label, ecg
from toon import *


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

P = 'assets/hh/scenes/flea/'


def build(ctx):
    T = ctx.T; END = ctx.total
    a = T('A flea', 1); b = T('For you'); c_ = T('Youd clear'); d = T('But coming'); e = T('youd hit'); f = T('Fleas survive'); g = T('You wouldnt'); h = T('So maybe')
    S = [(0.0, a, shot(P + '01_eye.png', 'up', dur=a, extra=lambda c, lt, t: big_label(c, 'OVER THE LONDON EYE', lt, y=1580, size=70, delay=1.0))),
         (a, a + 1.5, shot(P + '02_flea.png', 'punch', extra=lambda c, lt, t: big_label(c, '100X ITS LENGTH', lt, y=1580, size=70))),
         (a + 1.5, b, shot(P + '03_launch.png', 'up', dur=b - a - 1.5, shake_at=(0.05,))),
         (b, c_, shot(P + '04_height.png', 'out', dur=c_ - b, extra=lambda c, lt, t: big_label(c, '170 METRES', lt, y=1580))),
         (c_, d, shot(P + '05_stadium.png', 'right', dur=d - c_)),
         (d, e, shot(P + '06_fall.png', 'in', dur=e - d)),
         (e, e + 1.3, shot(P + '06_fall.png', 'punch', extra=lambda c, lt, t: big_label(c, '~200 KM/H', lt, y=1580))),
         (e + 1.3, f, shot(P + '07_impact.png', 'punch', flash_at=(0.0,), shake_at=(0.0,))),
         (f, g, shot(P + '08_flealand.png', 'in', dur=g - f)),
         (g, h, shot(P + '09_dazed.png', 'in', dur=h - g)),
         (h, END, shot(P + '10_normal.png', 'in', dur=END - h))]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "flyby", "t": 0.1}, {"kind": "boing", "t": T('A flea', 1)}, {"kind": "whoosh", "t": T('For you')}, {"kind": "flyby", "t": T('Youd clear')},
            {"kind": "riser", "t": T('But coming')}, {"kind": "boom", "t": T('youd hit') + 1.3}, {"kind": "boing", "t": T('Fleas survive')}, {"kind": "groan", "t": T('You wouldnt')}]
