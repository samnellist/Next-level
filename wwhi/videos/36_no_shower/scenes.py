"""36_no_shower Zack-D-Films style (see wwhi/ZACK.md): one new picture per line, safe natural poses."""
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

P = 'assets/zack/36_no_shower/'
SHOTS = [(0, 's01'), (2.2, 's02'), (3.7, 's03'), (5.1, 's03x'), (7.0, 's04'), (9.6, 's05'), (11.5, 's06'), (13.3, 's06x'), (15.1, 's07'), (16.6, 's08'), (18.6, 's09')]
BEATS = [t for t, _ in SHOTS]


def build(ctx):
    return seq(P, SHOTS, ctx.total)


def SFX(ctx):
    return [{"kind": "whoosh", "t": t} for t in BEATS[1::3]]
