"""WWHI 32 New Year resolution (realistic shots). Facts unchanged from scenes_cartoon.py."""
from shots import shot, big_label, ecg
from toon import *


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

P = 'assets/hh/scenes/newyear/'


def build(ctx):
    T = ctx.T; END = ctx.total
    a = T('Theres even'); b = T('But what if'); c_ = T('Around day'); d = T('Thats how'); e = T('Ten minutes'); f = T('Ten thousand'); g = T('So')
    S = [(0.0, 1.8, shot(P + '01_fireworks.png', 'punch', flash_at=(0.05,), extra=lambda c, lt, t: big_label(c, '2027', lt, y=520, size=150, delay=0.1))),
         (1.8, a, shot(P + '02_quit.png', 'in', dur=a - 1.8, extra=lambda c, lt, t: big_label(c, 'QUIT?', lt, y=520, size=130, fill='#ff3b3b', tc='#ffffff'))),
         (a, b, shot(P + '03_calendar.png', 'in', dur=b - a, extra=lambda c, lt, t: big_label(c, "QUITTER'S DAY", lt, y=1580, fill='#ff3b3b', tc='#ffffff', delay=0.9))),
         (b, c_, shot(P + '04_run.png', 'in', dur=c_ - b)),
         (c_, d, shot(P + '05_easy.png', 'in', dur=d - c_, extra=lambda c, lt, t: big_label(c, 'DAY 66', lt, y=520, size=130))),
         (d, e, shot(P + '06_brain.png', 'in', dur=e - d, extra=lambda c, lt, t: big_label(c, 'AUTOMATIC', lt, y=1580, fill='#06d6a0', tc='#ffffff'))),
         (e, f, shot(P + '07_books.png', 'up', dur=f - e, extra=lambda c, lt, t: big_label(c, '12 BOOKS', lt, y=1580))),
         (f, g, shot(P + '08_road.png', 'in', dur=g - f, extra=lambda c, lt, t: big_label(c, 'LONDON TO MOSCOW', lt, y=1580, size=74))),
         (g, END, shot(P + '09_ask.png', 'in', dur=END - g))]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boom", "t": 0.1}, {"kind": "cheer", "t": 0.2}, {"kind": "fail", "t": 1.8}, {"kind": "whoosh", "t": T('But what if')},
            {"kind": "reveal", "t": T('Around day')}, {"kind": "pop", "t": T('Ten minutes') + 1.0}, {"kind": "flyby", "t": T('Ten thousand')}, {"kind": "boom", "t": T('So')}]
