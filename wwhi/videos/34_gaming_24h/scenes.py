"""34_gaming_24h Zack-D-Films style (see wwhi/ZACK.md): one new picture per line, safe natural poses."""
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

P = 'assets/zack/34_gaming_24h/'
BEATS = [0, 3.2, 4.6, 6.5, 9.3, 11.3, 13.4, 17.6, 18.5]


def build(ctx):
    return seq(P, [(t, 's%02d' % (i + 1)) for i, t in enumerate(BEATS)], ctx.total)


def SFX(ctx):
    return [{"kind": "whoosh", "t": t} for t in BEATS[1::3]]
