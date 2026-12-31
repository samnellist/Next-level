"""39_pizza_week Zack-D-Films style (see wwhi/ZACK.md): one new picture per line, safe natural poses."""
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

P = 'assets/zack/39_pizza_week/'
SHOTS = [(0, 's01'), (2.8, 's02'), (4.8, 's03'), (7.0, 's04'), (10.7, 's05'), (12.7, 's06'), (14.8, 's07'), (16.6, 's08'), (19.6, 's09')]
BEATS = [t for t, _ in SHOTS]


def build(ctx):
    return seq(P, SHOTS, ctx.total)


def SFX(ctx):
    return [{"kind": "whoosh", "t": t} for t in BEATS[1::3]]
