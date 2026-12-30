"""37_penalties Zack-D-Films style (see wwhi/ZACK.md): one new picture per line, safe natural poses."""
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

P = 'assets/zack/37_penalties/'
SHOTS = [(0, 's01'), (3.5, 's02'), (6.1, 's03'), (8.0, 's04'), (11.0, 's05'), (12.8, 's06'), (14.8, 's07'), (16.5, 's07x'), (18.3, 's08')]
BEATS = [t for t, _ in SHOTS]


def build(ctx):
    return seq(P, SHOTS, ctx.total)


def SFX(ctx):
    return [{"kind": "whoosh", "t": t} for t in BEATS[1::3]]
