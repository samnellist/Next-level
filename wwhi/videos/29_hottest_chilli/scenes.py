"""29_hottest_chilli v2: one new story-beat picture per line (Zack-D-style), medium/wide shots. Facts unchanged (see scenes_cartoon.py)."""
from shots import shot
from toon import *

MOVES = ['in', 'right', 'out', 'left', 'up', 'in', 'down', 'right', 'out', 'left', 'in', 'up', 'out']


def seq(P, beats, END, extras=None):
    """beats = [(start_time, 'sNN')]; one new picture per beat, alternating camera moves"""
    extras = extras or {}
    out = []
    for i, (t0, k) in enumerate(beats):
        t1 = beats[i + 1][0] if i + 1 < len(beats) else END
        out.append((t0 - 0.05 if i else t0, t1 - 0.05 if i + 1 < len(beats) else t1,
                    shot(P + k + '.png', MOVES[i % len(MOVES)], dur=max(0.6, t1 - t0), extra=extras.get(k))))
    return out

P = 'assets/hh/scenes/chilli2/'


def build(ctx):
    T = ctx.T; END = ctx.total
    a = T('And you'); b = T('Pepper X'); c_ = T('A jalapeño', 1); d = T('Your brain'); e = T('You sweat'); f = T('you might'); g = T('Water just'); h = T('Milk actually'); i = T('The pain')
    return seq(P, [(0.0, 's03'), (1.7, 's01'), (a, 's02'), (b, 's04'), (b + 1.9, 's05'), (c_, 's06'), (d, 's07'), (e, 's08'), (f, 's09'), (g, 's10'), (h, 's11'), (i, 's12')], END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "pop", "t": 1.7}, {"kind": "boom", "t": T('And you')}, {"kind": "riser", "t": T('Pepper X')}, {"kind": "impact", "t": T('Your brain')},
            {"kind": "groan", "t": T('you might')}, {"kind": "whoosh", "t": T('Water just')}, {"kind": "sparkle", "t": T('Milk actually')}]
