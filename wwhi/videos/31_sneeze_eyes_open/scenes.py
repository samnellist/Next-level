"""31_sneeze_eyes_open v2: one new story-beat picture per line (Zack-D-style), medium/wide shots. Facts unchanged (see scenes_cartoon.py)."""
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

P = 'assets/hh/scenes/sneeze2/'


def build(ctx):
    T = ctx.T; END = ctx.total
    a = T('Sneeze with'); b = T('and your eyeballs'); c_ = T('False', 1); d = T('A sneeze'); e = T('Shutting'); f = T('and some'); g = T('Scientists'); h = T('Handy'); i = T('Now try')
    tf = lambda c, lt, t: (label_pill(c, 'TRUE', 270, 1580, 84, '#06d6a0', '#ffffff'), label_pill(c, 'FALSE', 810, 1580, 84, '#ff3b3b', '#ffffff'))
    return seq(P, [(0.0, 's01'), (a, 's02'), (b, 's03'), (c_, 's04'), (d, 's05'), (e, 's06'), (f, 's07'), (g, 's08'), (g + 1.4, 's09'), (h, 's10'), (i, 's11')], END,
               {'s01': tf, 's02': tf, 's03': tf})


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boing", "t": 0.2}, {"kind": "pop", "t": T('Sneeze with')}, {"kind": "fail", "t": T('False', 1)}, {"kind": "whoosh", "t": T('Handy')}]
