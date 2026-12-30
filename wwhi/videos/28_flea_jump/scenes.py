"""28_flea_jump v2: one new story-beat picture per line (Zack-D-style), medium/wide shots. Facts unchanged (see scenes_cartoon.py)."""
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

P = 'assets/hh/scenes/flea2/'


def build(ctx):
    T = ctx.T; END = ctx.total
    a = T('and you'); b = T('A flea', 1); c_ = T('For you'); d = T('Youd clear'); e = T('But coming'); f = T('youd hit'); g = T('Fleas survive'); h = T('You wouldnt'); i = T('So maybe')
    return seq(P, [(0.0, 's02'), (a, 's01'), (b, 's03'), (c_, 's05'), (d, 's06'), (e, 's07'), (f, 's08'), (f + 1.6, 's09'), (g, 's10'), (h, 's11'), (i, 's12')], END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "whoosh", "t": T('and you')}, {"kind": "flyby", "t": T('and you') + 0.2}, {"kind": "boing", "t": T('A flea', 1)}, {"kind": "flyby", "t": T('Youd clear')},
            {"kind": "riser", "t": T('But coming')}, {"kind": "boom", "t": T('youd hit') + 1.6}, {"kind": "groan", "t": T('You wouldnt')}, {"kind": "boing", "t": T('So maybe')}]
