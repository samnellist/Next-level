"""WWHI 31 sneeze (realistic shots, true/false quiz kept). Facts unchanged from scenes_cartoon.py."""
from shots import shot, big_label, ecg
from toon import *


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

P = 'assets/hh/scenes/sneeze/'


def tf(c, lt, t):
    label_pill(c, 'TRUE', 270, 1580, 84, '#06d6a0', '#ffffff'); label_pill(c, 'FALSE', 810, 1580, 84, '#ff3b3b', '#ffffff')


def build(ctx):
    T = ctx.T; END = ctx.total
    a = T('False', 1); b = T('A sneeze'); c_ = T('Shutting'); d = T('and some'); e = T('Scientists'); f = T('Handy'); g = T('Now try')
    S = [(0.0, 1.5, shot(P + '01_sneeze.png', 'in', extra=tf)),
         (1.5, a, shot(P + '02_eye.png', 'in', dur=a - 1.5, extra=tf)),
         (a, b, shot(P + '03_laugh.png', 'in')),
         (b, c_, shot(P + '04_xray.png', 'in', dur=c_ - b)),
         (c_, d, shot(P + '05_blink.png', 'in', dur=d - c_)),
         (d, e, shot(P + '06_open.png', 'in', dur=e - d)),
         (e, e + 1.4, shot(P + '07_germs.png', 'in', dur=1.4)),
         (e + 1.4, f, shot(P + '03_laugh.png', 'in', dur=f - e - 1.4)),
         (f, g, shot(P + '08_cloud.png', 'right', dur=g - f)),
         (g, END, shot(P + '09_tickle.png', 'in', dur=END - g))]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boom", "t": 0.15}, {"kind": "boing", "t": 0.3}, {"kind": "fail", "t": T('False', 1)}, {"kind": "flyby", "t": T('Handy') + 0.4}]
