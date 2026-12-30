"""30_hold_breath v2: one new story-beat picture per line (Zack-D-style), medium/wide shots. Facts unchanged (see scenes_cartoon.py)."""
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

P = 'assets/hh/scenes/breath2/'


def build(ctx):
    T = ctx.T; END = ctx.total
    a = T('Right now'); b = T('Most people'); c_ = T('That burning'); d = T('Its carbon'); e = T('If you trained'); f = T('your body'); g = T('and freedivers'); h = T('The world record'); i = T('But never'); j = T('So how long')
    return seq(P, [(0.0, 's01'), (a, 's02'), (b, 's03'), (b + 1.6, 's04'), (c_, 's05'), (d, 's06'), (e, 's07'), (f, 's08'), (g, 's09'), (h, 's10'), (i, 's11'), (j, 's12')], END)


def EXTRAS(ctx):
    return [{'kind': 'timer', 'a': 1.0, 'b': ctx.total, 't': [1.0, ctx.total], 'v': [0.0, ctx.total - 1.0], 'x': W / 2, 'y': 1590}]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "riser", "t": T('Most people')}, {"kind": "impact", "t": T('Its carbon')}, {"kind": "reveal", "t": T('and freedivers') + 0.5},
            {"kind": "applause", "t": T('The world record')}, {"kind": "whistle", "t": T('But never')}]
