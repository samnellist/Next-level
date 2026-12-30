"""35_100_pushups Zack-D-Films style (see wwhi/ZACK.md): one new picture per line, safe natural poses."""
from shots import shot
from toon import *

MOVES = ['zin', 'zright', 'zout', 'zleft']


def seq(P, beats, END):
    out = []
    for i, (t0, k) in enumerate(beats):
        t1 = beats[i + 1][0] if i + 1 < len(beats) else END
        out.append((t0 - 0.05 if i else t0, t1 - 0.05 if i + 1 < len(beats) else t1,
                    shot(P + k + '.png', MOVES[i % len(MOVES)], dur=max(0.6, t1 - t0))))
    return out

P = 'assets/zack/35_100_pushups/'
SHOTS = [(0, 's01'), (3.2, 's02'), (5.5, 's03'), (7.1, 's03x'), (8.7, 's04'), (10.5, 's05'), (12.3, 's05x'), (14.2, 's06'), (16.6, 's07'), (19.1, 's08')]
BEATS = [t for t, _ in SHOTS]


def build(ctx):
    return seq(P, SHOTS, ctx.total)


def SFX(ctx):
    return [{"kind": "whoosh", "t": t} for t in BEATS[1::3]]
