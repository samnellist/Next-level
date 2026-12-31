"""38_resolution_part2 Zack-D-Films style (see wwhi/ZACK.md): one new picture per line, safe natural poses."""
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

P = 'assets/zack/38_resolution_part2/'
SHOTS = [(0, 's01'), (2.2, 's02'), (4.1, 's03'), (5.5, 's04'), (6.5, 's05'), (8.6, 's06'), (10.7, 's07'), (13.6, 's08'), (14.7, 's09'), (17.1, 's10'), (19.2, 's11'), (21.0, 's12')]
BEATS = [t for t, _ in SHOTS]


def build(ctx):
    return seq(P, SHOTS, ctx.total)


def SFX(ctx):
    return [{"kind": "whoosh", "t": t} for t in BEATS[1::3]]
