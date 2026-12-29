"""Sculpt smooth solid shapes from maths (signed distance fields) and turn them into coloured meshes.
Use it for anything that has no free model: people, organs, food, insects, cutaways.

A shape is f(p) -> distance (negative = inside) where p = [x, y, z] arrays. Combine with smin (blend),
np.minimum (join), cut (carve). mesh(f, bounds, res, col) returns (verts, faces, colours)."""
import numpy as np


def L(*v): return np.sqrt(sum(x * x for x in v))
def smin(a, b, k=.03): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def cut(a, b, k=.01): return -smin(-a, b, k)                    # a with b carved out of it
def both(a, b, k=.01): return -smin(-a, -b, k)                  # only where a and b overlap


def ell(p, c, r):
    q = [p[i] - c[i] for i in range(3)]
    k0 = L(*[q[i] / r[i] for i in range(3)]); k1 = L(*[q[i] / r[i] ** 2 for i in range(3)])
    return k0 * (k0 - 1) / np.maximum(k1, 1e-6)


def cap(p, a, b, ra, rb=None):
    """tapered capsule from a (radius ra) to b (radius rb)"""
    rb = ra if rb is None else rb; a = np.array(a, float); d = np.array(b, float) - a
    t = np.clip(sum((p[i] - a[i]) * d[i] for i in range(3)) / (d @ d), 0, 1)
    return L(*[p[i] - a[i] - t * d[i] for i in range(3)]) - (ra + (rb - ra) * t)


def chain(p, pts, rs, k=.03):
    d = None
    for i in range(len(pts) - 1):
        c = cap(p, pts[i], pts[i + 1], rs[i], rs[i + 1]); d = c if d is None else smin(d, c, k)
    return d


def box(p, c, h, r=.01):
    q = [np.abs(p[i] - c[i]) - h[i] + r for i in range(3)]
    return L(*[np.maximum(x, 0) for x in q]) + np.minimum(np.maximum(q[0], np.maximum(q[1], q[2])), 0) - r


def torus(p, c, R, r, axis=2):
    o = [i for i in range(3) if i != axis]
    return L(L(p[o[0]] - c[o[0]], p[o[1]] - c[o[1]]) - R, p[axis] - c[axis]) - r


def mesh(f, bounds, res, col=(.8, .8, .8)):
    """bounds = ((x0,x1),(y0,y1),(z0,z1)); res = cell size. col = flat RGB or fn(p) -> (n,3)."""
    from skimage.measure import marching_cubes
    ax = [np.arange(lo - res, hi + 2 * res, res, dtype=np.float32) for lo, hi in bounds]
    V = np.concatenate([f(np.meshgrid(ax[0][i:i + 24], ax[1], ax[2], indexing='ij')).astype(np.float32) for i in range(0, len(ax[0]), 24)])
    V = np.pad(V, 1, constant_values=1.0)
    if V.min() >= 0: raise ValueError('shape is empty inside these bounds')
    v, t, _, _ = marching_cubes(V, 0.0); v = (v - 1) * res + np.array([a[0] for a in ax])
    c = np.clip(col([v[:, 0], v[:, 1], v[:, 2]]), 0, 1) if callable(col) else np.repeat([col], len(v), 0)
    return v.astype(np.float32), t[:, ::-1].astype(np.int32), np.asarray(c, np.float32)


def sliced(f, col, inner, axis=0, at=0.0, skin=.02):
    """Cutaway: keep the side below `at` on `axis`; the flat face is painted by inner(p) -> (n,3).
    Returns (f2, col2) for mesh()."""
    def f2(p): return np.maximum(f(p), p[axis] - at)
    def col2(p):
        c = np.array(col(p) if callable(col) else np.repeat([col], len(p[0]), 0), float)
        flat = (p[axis] > at - skin * .5) & (f(p) < -.002); c[flat] = inner(p)[flat]; return c
    return f2, col2
