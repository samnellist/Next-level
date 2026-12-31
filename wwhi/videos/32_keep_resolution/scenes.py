"""32_keep_resolution v2: one new story-beat picture per line (Zack-D-style), medium/wide shots. Facts unchanged (see scenes_cartoon.py)."""
from shots import shot
from toon import *

MOVES = ['zin', 'zright', 'zout', 'zleft']


def seq(P, beats, END, extras=None):
    """beats = [(start_time, 'sNN')]; one new picture per beat, alternating camera moves"""
    extras = extras or {}
    out = []
    for i, (t0, k) in enumerate(beats):
        t1 = beats[i + 1][0] if i + 1 < len(beats) else END
        out.append((t0 - 0.05 if i else t0, t1 - 0.05 if i + 1 < len(beats) else t1,
                    shot(P + k + '.png', MOVES[i % len(MOVES)], dur=max(0.6, t1 - t0), extra=extras.get(k))))
    return out

P = 'assets/zack/32_keep_resolution/'


def build(ctx):
    T = ctx.T; END = ctx.total
    a = T('Theres even'); b = T('But what if'); c_ = T('Around day'); d = T('it stops'); e = T('Thats how'); f = T('to become'); g = T('Ten minutes'); h = T('Thats about'); i = T('Ten thousand'); j = T('Thats like'); k = T('But one simple')
    return seq(P, [(0.0, 's01'), (1.9, 's02'), (a, 's03'), (b, 's04'), (c_, 's05'), (d, 's06'), (e, 's07'), (f, 's08'), (g, 's09'), (h, 's10'), (i, 's11'), (j, 's12'), (k, 's13')], END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boom", "t": 0.1}, {"kind": "cheer", "t": 0.2}, {"kind": "whoosh", "t": T('But what if')}]


def EXTRAS(ctx):
    # Part 1 cliffhanger: "FOLLOW FOR PART 2" pill from the last line to the end
    return [{"kind": "label", "a": ctx.T('Follow for'), "b": ctx.total, "text": "FOLLOW FOR PART 2", "size": 64, "y": 520}]
