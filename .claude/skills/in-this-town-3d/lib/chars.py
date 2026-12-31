# Character v3 for the Blender route: R6-style block figures like the hits.
# Clothes are painted per part in numpy (fabric + baked wrinkle shading + seams, pockets, collars),
# heads are a lathe with drawn faces, hair is sculpted from tapered locks.
# Exec'd after town_lib.py, so it can use its helpers (principled, link, empty, A, ...).
import bpy, bmesh, math, os
import numpy as np
from mathutils import Vector

PPS = 256  # texture pixels per stud
def fh(face): return sum(map(ord, face))
RNG = np.random.default_rng(11)

# ---------------- small numpy painting kit (images are sRGB floats, origin bottom-left, units = studs) ----------------
def grid(w, h):
    W, H = int(round(w * PPS)), int(round(h * PPS))
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    return (xs + 0.5) / PPS, (H - ys - 0.5) / PPS  # x right, y up, in studs

def aa(sd, px=1.2):  # signed distance (studs, negative inside) -> coverage
    return np.clip(0.5 - sd * PPS / px, 0, 1)

def sd_seg(x, y, x0, y0, x1, y1):
    dx, dy = x1 - x0, y1 - y0; L2 = dx * dx + dy * dy + 1e-9
    t = np.clip(((x - x0) * dx + (y - y0) * dy) / L2, 0, 1)
    return np.sqrt((x - x0 - t * dx) ** 2 + (y - y0 - t * dy) ** 2)

def sd_poly(x, y, pts):  # convex polygon, any winding
    area = sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))
    if area < 0: pts = pts[::-1]
    d = None
    n = len(pts)
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        ex, ey = x1 - x0, y1 - y0; L = math.hypot(ex, ey)
        di = ((x - x0) * ey - (y - y0) * ex) / L
        d = di if d is None else np.maximum(d, di)
    return d

def sd_ell(x, y, cx, cy, rx, ry):
    return (np.sqrt(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2) - 1) * min(rx, ry)

def over(img, cov, col, a=1.0):
    c = (np.clip(np.asarray(cov, np.float32), 0, 1) * a)[..., None]
    img[...] = img * (1 - c) + np.array(col, np.float32)[None, None, :3] * c

def blur_noise(H, W, scale_px, seed):
    r = np.random.default_rng(seed).standard_normal((H, W)).astype(np.float32)
    fy = np.fft.fftfreq(H)[:, None]; fx = np.fft.fftfreq(W)[None, :]
    g = np.exp(-(fx ** 2 + fy ** 2) * (scale_px ** 2) * 2 * math.pi ** 2)
    n = np.real(np.fft.ifft2(np.fft.fft2(r) * g)).astype(np.float32)
    return n / (n.std() + 1e-6)

_TILES = {}
def tile(path, size):
    key = (path, size)
    if key not in _TILES:
        im = bpy.data.images.load(path, check_existing=True); w, h = im.size
        a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(h, w, 4)[::-1, :, :3]
        step = max(1, w // size); _TILES[key] = np.ascontiguousarray(a[::step, ::step])
    return _TILES[key]

def sample(t, x, y, studs_per_tile, ox=0.0, oy=0.0):
    th, tw = t.shape[:2]
    u = (((x + ox) / studs_per_tile) * tw).astype(np.int64) % tw
    v = (((y + oy) / studs_per_tile) * th).astype(np.int64) % th
    return t[th - 1 - v, u]

# ---------------- cloth: wrinkle height fields baked into the colour ----------------
def folds(x, y, strokes, noise, seed):
    h = np.zeros_like(x)
    for (x0, y0, x1, y1, wd, amp) in strokes:
        d = sd_seg(x, y, x0, y0, x1, y1); h += amp * np.exp(-(d / wd) ** 2)
    H, W = x.shape
    if noise:
        h += noise * 0.05 * blur_noise(H, W, 38, seed) + noise * 0.012 * blur_noise(H, W, 9, seed + 1)
    return h

def shade(img, h, k=9.0, light=(-0.45, 0.6, 0.66), cavity=0.9, base=1.0):
    gy, gx = np.gradient(h, 1.0 / PPS)
    nx, ny, nz = -gx * k * 0.02, -gy * k * 0.02, np.ones_like(h)
    n = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2); L = np.array(light) / np.linalg.norm(light)
    lam = (nx * L[0] + ny * L[1] + nz * L[2]) / n
    f = base + 1.25 * (lam - L[2]) + cavity * (h - h.mean())
    img *= np.clip(f, 0.38, 1.45)[..., None]
    np.clip(img, 0, 1, out=img)

def random_strokes(w, h, n, ang, ang_sd, length, width, amp, seed, region=None):
    r = np.random.default_rng(seed); out = []
    for _ in range(n):
        x0 = r.uniform(*(region[0] if region else (0, w))); y0 = r.uniform(*(region[1] if region else (0, h)))
        a = math.radians(ang + r.normal(0, ang_sd)); L = r.uniform(*length)
        out.append((x0, y0, x0 + math.cos(a) * L, y0 + math.sin(a) * L, r.uniform(*width), amp * r.choice([1, 1, -0.6])))
    return out

def edge_dark(img, x, y, w, h, k=0.08):
    e = np.minimum(np.minimum(x, w - x), np.minimum(y, h - y))
    img *= (1 - k * np.exp(-e / 0.08))[..., None]

# ---------------- fabrics ----------------
def fab_tile(name, recolor=None, studs=2.2):
    paths = {'plaid_red': ('fabric_pattern_07', 'col_1.jpg'), 'plaid_green': ('fabric_pattern_07', 'col_2.jpg'), 'plaid_blue': ('fabric_pattern_07', 'col_03.jpg'),
             'check_red': ('fabric_pattern_05', 'col_01.jpg'), 'check_green': ('fabric_pattern_05', 'col_02.jpg'), 'check_blue': ('fabric_pattern_05', 'col_03.jpg'),
             'denim': ('denmin_fabric_02', 'diff.jpg')}
    f, c = paths[name]
    t = tile(os.path.join(A, 'tex', f, c), 512)
    def fill(x, y, ox=0, oy=0):
        img = sample(t, x, y, studs, ox, oy).copy()
        if recolor is not None: img *= np.array(recolor, np.float32)[None, None, :]
        return np.clip(img, 0, 1)
    return fill

def fab_flat(rgb, grain=0.035, seed=1):
    def fill(x, y, ox=0, oy=0):
        H, W = x.shape; img = np.ones((H, W, 3), np.float32) * np.array(rgb, np.float32)
        img *= (1 + grain * blur_noise(H, W, 1.2, seed))[..., None]; return np.clip(img, 0, 1)
    return fill

def fab_knit(c1, c2, c3, seed=3):
    """Fair Isle style sweater: stripes of bands with zigzags and dots, knitted stitch texture."""
    def fill(x, y, ox=0, oy=0):
        H, W = x.shape; img = np.ones((H, W, 3), np.float32) * np.array(c1, np.float32)
        yy = (y + oy) % 1.0
        over(img, (yy > 0.08) & (yy < 0.26), c2); over(img, (yy > 0.6) & (yy < 0.72), c2)
        zz = np.abs(((x + ox) * 3.2) % 1.0 - 0.5) * 0.18 + 0.38
        over(img, np.abs(yy - zz) < 0.035, c3)
        dots = ((((x + ox) * 6) % 1.0 - 0.5) ** 2 + (((y + oy) * 6) % 1.0 - 0.5) ** 2) < 0.05
        over(img, dots & (yy > 0.78) & (yy < 0.95), c3)
        st = np.abs(((x + ox) * 18) % 1.0 - 0.5) + np.abs(((y + oy) * 24) % 1.0 - 0.5) * 0.6
        img *= (0.86 + 0.22 * np.clip(st, 0, 1))[..., None]
        img *= (1 + 0.05 * blur_noise(H, W, 2, seed))[..., None]
        return np.clip(img, 0, 1)
    return fill

def fab_stripes(c1, c2, per_stud=1.6, seed=5, ratio=0.5):
    """Horizontal knit stripes (the hero's signature sweater): c1/c2 bands, knitted stitch texture."""
    def fill(x, y, ox=0, oy=0):
        H, W = x.shape; img = np.ones((H, W, 3), np.float32) * np.array(c1, np.float32)
        yy = ((y + oy) * per_stud) % 1.0
        over(img, aa(np.abs(yy - 0.75) - ratio / 2, 0.02), c2)
        st = np.abs(((x + ox) * 18) % 1.0 - 0.5) + np.abs(((y + oy) * 24) % 1.0 - 0.5) * 0.6
        img *= (0.88 + 0.2 * np.clip(st, 0, 1))[..., None]
        img *= (1 + 0.05 * blur_noise(H, W, 2, seed))[..., None]
        return np.clip(img, 0, 1)
    return fill

# ---------------- per-part painters: (face, w, h) -> image ----------------
FACES = ('front', 'back', 'right', 'left', 'top', 'bottom')

def torso_painter(spec, skin):
    kind = spec['top']; fill = spec['top_fab']; seed = spec.get('seed', 5)
    def paint(face, w, h):
        x, y = grid(w, h); oy = 0.0
        ox = {'front': 0, 'back': 3.3, 'right': 6.1, 'left': 7.7, 'top': 9.2, 'bottom': 11.0}[face]
        img = fill(x, y, ox, oy)
        if face in ('top', 'bottom'):
            shade(img, folds(x, y, [], 0.7, seed + 9), k=6); edge_dark(img, x, y, w, h, 0.15); return img
        # wrinkles
        st = []
        if face in ('front', 'back'):
            st += [(0.12, 1.55, 0.75, 0.75, 0.09, 0.35), (1.88, 1.55, 1.25, 0.75, 0.09, 0.35), (0.25, 1.3, 0.85, 0.95, 0.07, 0.25),
                   (1.75, 1.3, 1.15, 0.95, 0.07, 0.25)]
            st += random_strokes(w, h, 9, 0, 18, (0.3, 0.8), (0.04, 0.08), 0.22, seed + fh(face) % 97, ((0.1, 1.9), (0.05, 0.45)))
            st += random_strokes(w, h, 6, 75, 25, (0.2, 0.5), (0.04, 0.07), 0.18, seed + 3 + fh(face) % 91, ((0.2, 1.8), (0.5, 1.6)))
        else:
            st += random_strokes(w, h, 7, 90, 20, (0.4, 1.2), (0.05, 0.09), 0.28, seed + 7 + fh(face) % 89)
        hgt = folds(x, y, st, 1.0, seed + fh(face) % 83)
        # details
        if kind in ('shirt', 'police') and face == 'front':
            over(img, aa(sd_poly(x, y, [(0.86, 2.0), (1.0, 1.62), (1.14, 2.0)])), skin)
            for sgn in (-1, 1):
                pts = [(1 + sgn * 0.04, 1.66), (1 + sgn * 0.5, 2.0), (1 + sgn * 0.13, 2.0)] if sgn > 0 else [(1 + sgn * 0.04, 1.66), (1 + sgn * 0.13, 2.0), (1 + sgn * 0.5, 2.0)]
                cov = aa(sd_poly(x, y, pts)); col = fill(x + 0.13, y + 0.21, ox)
                img[...] = img * (1 - cov[..., None]) + col * 1.08 * cov[..., None]
                over(img, aa(np.abs(sd_poly(x, y, pts)) - 0.012), (0, 0, 0), 0.35)
            over(img, aa(np.abs(x - 1.0) - 0.06) * (y < 1.66), (0, 0, 0), 0.10)
            over(img, aa(np.abs(x - 1.06) - 0.006) * (y < 1.66), (0, 0, 0), 0.4)
            for by in (1.38, 1.0, 0.62, 0.24):
                over(img, aa(sd_ell(x, y, 1.0, by, 0.045, 0.045)), (0.92, 0.9, 0.84)); over(img, aa(np.abs(sd_ell(x, y, 1.0, by, 0.045, 0.045)) - 0.008), (0, 0, 0), 0.5)
            px0 = 0.25 if kind == 'shirt' else 0.2
            for (ax, aw) in ([(1.28, 0.42)] if kind == 'shirt' else [(0.22, 0.48), (1.3, 0.48)]):
                over(img, aa(np.abs(sd_poly(x, y, [(ax, 0.95), (ax + aw, 0.95), (ax + aw, 1.38), (ax, 1.38)])) - 0.01), (0, 0, 0), 0.45)
                if kind == 'police':
                    over(img, aa(sd_poly(x, y, [(ax - 0.02, 1.3), (ax + aw + 0.02, 1.3), (ax + aw + 0.02, 1.46), (ax - 0.02, 1.46)])), np.array(img[int(0.3 * PPS), int(0.3 * PPS)]) * 0.88)
                    over(img, aa(np.abs(sd_poly(x, y, [(ax - 0.02, 1.3), (ax + aw + 0.02, 1.3), (ax + aw + 0.02, 1.46), (ax - 0.02, 1.46)])) - 0.01), (0, 0, 0), 0.5)
            hgt += 0.25 * np.exp(-(np.abs(x - 1.0) / 0.05) ** 2) * (y < 1.66)
        if kind == 'police' and face == 'front':
            shield = sd_poly(x, y, [(0.46, 1.52), (0.62, 1.6), (0.78, 1.52), (0.74, 1.3), (0.62, 1.2), (0.5, 1.3)])
            over(img, aa(shield), (0.93, 0.72, 0.22)); over(img, aa(np.abs(shield) - 0.012), (0.45, 0.3, 0.05), 0.8)
            over(img, aa(sd_ell(x, y, 0.62, 1.42, 0.05, 0.05)), (0.75, 0.52, 0.1))
            over(img, aa(sd_poly(x, y, [(1.25, 1.52), (1.72, 1.52), (1.72, 1.6), (1.25, 1.6)])), (0.1, 0.1, 0.12))
            belt = (y < 0.16); over(img, belt, (0.06, 0.06, 0.07)); over(img, aa(sd_poly(x, y, [(0.9, 0.02), (1.1, 0.02), (1.1, 0.15), (0.9, 0.15)])), (0.8, 0.75, 0.6))
        if kind == 'police' and face in ('right', 'left', 'back'):
            over(img, (y < 0.16), (0.06, 0.06, 0.07))
        if kind == 'tee' and face == 'front':
            neck = sd_ell(x, y, 1.0, 2.04, 0.32, 0.22)
            over(img, aa(neck), skin); over(img, aa(np.abs(neck + 0.02) - 0.03), np.array(spec.get('rib', (0.82, 0.82, 0.8))))
            hgt += 0.15 * np.exp(-((neck + 0.03) / 0.03) ** 2)
        if kind == 'tank':
            under = spec.get('under', (0.92, 0.92, 0.9))
            if face in ('front', 'back'):
                hole = np.maximum(sd_ell(x, y, 1.0, 2.05, 0.42 if face == 'front' else 0.36, 0.5 if face == 'front' else 0.25), -10)
                arm_l = sd_ell(x, y, -0.05, 1.95, 0.42, 0.75); arm_r = sd_ell(x, y, 2.05, 1.95, 0.42, 0.75)
                cut = np.minimum(np.minimum(hole, arm_l), arm_r)
                under_img = fab_flat(under, 0.02, 9)(x, y)
                cov = aa(cut); img[...] = img * (1 - cov[..., None]) + under_img * cov[..., None]
                trim = spec.get('trim', (0.75, 0.12, 0.12))
                over(img, aa(np.abs(cut + 0.025) - 0.022), trim)
                over(img, aa(np.abs(y - 0.1) - 0.03), trim)
                if face == 'front' and spec.get('logo'):
                    over(img, aa(sd_ell(x, y, 1.25, 1.1, 0.13, 0.1)), trim, 0.8)
            else:
                over(img, aa(np.abs(y - 0.1) - 0.03), spec.get('trim', (0.75, 0.12, 0.12)))
        if kind == 'suit':
            shirt_c, tie = (0.95, 0.95, 0.93), spec.get('tie', (0.7, 0.05, 0.08))
            if face == 'front':
                v = sd_poly(x, y, [(0.62, 2.0), (1.0, 0.95), (1.38, 2.0)]); over(img, aa(v), shirt_c)
                t = sd_poly(x, y, [(0.93, 1.9), (1.07, 1.9), (1.1, 1.25), (1.0, 1.08), (0.9, 1.25)]); over(img, aa(t), tie)
                over(img, aa(sd_poly(x, y, [(0.92, 2.0), (1.08, 2.0), (1.06, 1.88), (0.94, 1.88)])), np.array(tie) * 0.8)
                for sgn in (-1, 1):
                    lap = [(1.0, 0.95), (1 + sgn * 0.38, 2.0), (1 + sgn * 0.62, 2.0), (1 + sgn * 0.5, 1.6), (1 + sgn * 0.2, 1.05)]
                    if sgn < 0: lap = lap[::-1]
                    over(img, aa(np.abs(sd_poly(x, y, lap)) - 0.012), (0, 0, 0), 0.5)
                    hgt += 0.2 * np.exp(-((sd_poly(x, y, lap)) / 0.04) ** 2)
                for by in (0.8, 0.55): over(img, aa(sd_ell(x, y, 1.1, by, 0.04, 0.04)), (0.12, 0.12, 0.14))
                over(img, aa(np.abs(sd_poly(x, y, [(1.3, 1.45), (1.7, 1.45), (1.7, 1.5), (1.3, 1.5)]))), (0, 0, 0), 0.3)
        if kind == 'sweater':
            rib = (y < 0.22); img[rib] *= 0.85
            hgt += 0.08 * np.sin(x * 60) * rib
            if face == 'front':
                neck = sd_ell(x, y, 1.0, 2.05, 0.34, 0.24); over(img, aa(neck), skin)
                over(img, aa(np.abs(neck + 0.04) - 0.045), np.array(spec.get('rib', (0.35, 0.22, 0.12))))
        shade(img, hgt, k=spec.get('wrinkle_k', 5.5)); edge_dark(img, x, y, w, h)
        return img
    return paint

def arm_painter(spec, skin, side):
    kind = spec['top']; fill = spec['top_fab']; seed = spec.get('seed', 5) + (31 if side > 0 else 57)
    sleeve = spec.get('sleeve', 'short')  # short | long | none
    def paint(face, w, h):
        x, y = grid(w, h)
        ox = {'front': 1.1, 'back': 2.6, 'right': 4.4, 'left': 5.5, 'top': 8, 'bottom': 0}[face]
        skin_img = np.ones(x.shape + (3,), np.float32) * np.array(skin, np.float32)
        skin_img *= (1 + 0.02 * blur_noise(x.shape[0], x.shape[1], 6, seed))[..., None]
        if kind == 'tank': sleeve_ = 'none'
        else: sleeve_ = sleeve
        cloth = fill(x, y, ox) if kind != 'tank' else skin_img
        if face == 'bottom': img = skin_img
        elif face == 'top': img = cloth if sleeve_ != 'none' else skin_img
        else:
            cut = {'short': h - 0.75, 'long': 0.18, 'none': 9.0}[sleeve_]
            m = aa(cut - y); img = skin_img * (1 - m[..., None]) + cloth * m[..., None]
            if sleeve_ != 'none':
                if kind == 'suit' and sleeve_ == 'long': over(img, aa(np.abs(y - 0.2) - 0.03), (0.95, 0.95, 0.93))
                over(img, aa(np.abs(y - cut) - 0.012), (0, 0, 0), 0.35)
                if kind in ('tee', 'shirt', 'police') and sleeve_ == 'short': over(img, aa(np.abs(y - cut - 0.07) - 0.008), (0, 0, 0), 0.25)
        if face in ('top', 'bottom'): edge_dark(img, x, y, w, h, 0.12); return img
        st = []
        if sleeve_ == 'short': st += random_strokes(w, h, 6, 5, 25, (0.25, 0.6), (0.04, 0.07), 0.25, seed + fh(face) % 71, ((0, 1), (h - 0.7, h - 0.05)))
        if sleeve_ == 'long':
            st += random_strokes(w, h, 9, 0, 30, (0.2, 0.6), (0.04, 0.07), 0.25, seed + fh(face) % 71, ((0, 1), (0.7, 1.3)))
            st += random_strokes(w, h, 5, 80, 20, (0.3, 0.7), (0.05, 0.08), 0.2, seed + 3 + fh(face) % 67, ((0, 1), (1.3, 1.95)))
        hgt = folds(x, y, st, 0.8 if sleeve_ != 'none' else 0.2, seed + fh(face) % 61)
        cut = {'short': h - 0.75, 'long': 0.18, 'none': 9.0}[sleeve_]
        hgt = hgt * (y > cut) + (hgt * 0.15) * (y <= cut)
        shade(img, hgt, k=spec.get('wrinkle_k', 5.5)); edge_dark(img, x, y, w, h)
        return img
    return paint

def leg_painter(spec, side):
    kind = spec['pants']; fill = spec['pants_fab']; seed = spec.get('seed', 5) + (101 if side > 0 else 151)
    shoe_h = 0.32
    def paint(face, w, h):
        x, y = grid(w, h)
        ox = {'front': 0.3 + side, 'back': 2.7, 'right': 4.1, 'left': 5.3, 'top': 7, 'bottom': 0}[face]
        img = fill(x, y, ox)
        if face in ('top', 'bottom'):
            shade(img, folds(x, y, [], 0.5, seed), k=6); edge_dark(img, x, y, w, h, 0.15); return img
        st = []
        st += random_strokes(w, h, 8, 0, 18, (0.3, 0.8), (0.04, 0.08), 0.3, seed + fh(face) % 57, ((0, 1), (shoe_h, 0.75)))
        st += random_strokes(w, h, 4, 0, 25, (0.3, 0.7), (0.05, 0.08), 0.2, seed + 2 + fh(face) % 53, ((0, 1), (0.85, 1.15)))
        if face == 'front':
            inner = 1.0 if side < 0 else 0.0
            st += [(inner, 1.95, 0.5, 1.45, 0.08, 0.3), (inner, 1.8, 0.55, 1.25, 0.06, 0.22)]
        hgt = folds(x, y, st, 1.0, seed + fh(face) % 47)
        if kind == 'jeans':
            stitch = (0.85, 0.55, 0.2)
            if face in ('right', 'left'):
                over(img, aa(np.abs(x - 0.5) - 0.012), (0, 0, 0), 0.25)
                dash = (((y * 14) % 1.0) < 0.6); over(img, aa(np.abs(x - 0.47) - 0.006) * dash, stitch, 0.8)
            if face == 'front':
                outer = 0.0 if side < 0 else 1.0
                pk = np.abs(np.sqrt((x - outer) ** 2 + (y - 2.0) ** 2) - 0.42); over(img, aa(pk - 0.01), (0, 0, 0), 0.4)
                over(img, aa(np.abs(np.sqrt((x - outer) ** 2 + (y - 2.0) ** 2) - 0.46) - 0.006) * (((x * 14) % 1) < 0.6), stitch, 0.8)
                inner = 1.0 if side < 0 else 0.0
                over(img, aa(np.abs(x - inner) - 0.012) * (y > 1.5), (0, 0, 0), 0.3)
                if side < 0: over(img, aa(np.abs(x - 0.8) - 0.006) * (y > 1.45) * (((y * 14) % 1) < 0.6), stitch, 0.8)
            if face == 'back':
                p = sd_poly(x, y, [(0.18, 1.35), (0.82, 1.35), (0.85, 1.8), (0.15, 1.8)])
                over(img, aa(np.abs(p) - 0.01), (0, 0, 0), 0.45)
            hgt += 0.12 * np.exp(-(np.abs(y - shoe_h - 0.06) / 0.05) ** 2)
            over(img, aa(np.abs(y - shoe_h - 0.07) - 0.01), (0, 0, 0), 0.3)
        if kind == 'track' and face in ('right', 'left'):
            for dx in (-0.12, 0.12): over(img, aa(np.abs(x - 0.5 - dx) - 0.05), spec.get('stripe', (0.95, 0.95, 0.95)))
        if kind == 'track':
            cuff = (y < shoe_h + 0.16) & (y > shoe_h); img[cuff] *= 0.82
        if kind == 'slacks' and face == 'front':
            over(img, aa(np.abs(x - 0.5) - 0.01) * (y > shoe_h), (1, 1, 1), 0.12)
        # shoes are separate geometry; darken where the shoe meets the leg
        img *= (1 - 0.35 * np.exp(-((y - shoe_h) / 0.05) ** 2) * (y > shoe_h))[..., None]
        shade(img, hgt, k=spec.get('wrinkle_k', 5.5)); edge_dark(img, x, y, w, h)
        return img
    return paint

# ---------------- textured boxes with a per-face atlas ----------------
def atlas_box(name, size, loc, painter, parent=None, bevel=0.03, rough=0.75, taper=None, segs=3):
    """taper=(kx, ky): the bottom face is scaled by these (soft bodies: waist narrower than shoulders)."""
    w, d, h = size
    dims = {'front': (w, h), 'back': (w, h), 'right': (d, h), 'left': (d, h), 'top': (w, d), 'bottom': (w, d)}
    imgs = {f: painter(f, *dims[f]) for f in FACES}
    pad = 4
    cells = [('front', 0, 0), ('back', 1, 0), ('right', 2, 0), ('left', 3, 0), ('top', 0, 1), ('bottom', 1, 1)]
    colw = [max(imgs[f].shape[1] for f, c, r in cells if c == ci) + 2 * pad for ci in range(4)]
    rowh = [max(imgs[f].shape[0] for f, c, r in cells if r == ri) + 2 * pad for ri in range(2)]
    AW, AH = sum(colw), sum(rowh)
    atlas = np.zeros((AH, AW, 4), np.float32); atlas[..., 3] = 1
    rects = {}
    for f, c, r in cells:
        im = imgs[f]; hh, ww = im.shape[:2]
        x0 = sum(colw[:c]) + pad; y0 = sum(rowh[:r]) + pad
        atlas[y0:y0 + hh, x0:x0 + ww, :3] = im[::-1]  # rows bottom-up in Blender
        # bleed edges into the padding
        atlas[y0 - pad:y0, x0:x0 + ww, :3] = atlas[y0, x0:x0 + ww, :3]; atlas[y0 + hh:y0 + hh + pad, x0:x0 + ww, :3] = atlas[y0 + hh - 1, x0:x0 + ww, :3]
        atlas[y0 - pad:y0 + hh + pad, x0 - pad:x0, :3] = atlas[y0 - pad:y0 + hh + pad, x0:x0 + 1, :3]; atlas[y0 - pad:y0 + hh + pad, x0 + ww:x0 + ww + pad, :3] = atlas[y0 - pad:y0 + hh + pad, x0 + ww - 1:x0 + ww, :3]
        rects[f] = (x0 / AW, y0 / AH, (x0 + ww) / AW, (y0 + hh) / AH)
    im = bpy.data.images.new(name + '_tex', AW, AH, alpha=False); im.pixels.foreach_set(atlas.ravel()); im.pack()
    m = bpy.data.materials.new(name + '_mat'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; t.interpolation = 'Cubic'; nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough
    me = bpy.data.meshes.new(name); bm = bmesh.new(); uvl = bm.loops.layers.uv.new()
    X, Y, Z = w / 2, d / 2, h / 2
    quads = {  # corners listed as (bottom-left, bottom-right, top-right, top-left) seen from outside
        'front': [(X, Y, -Z), (-X, Y, -Z), (-X, Y, Z), (X, Y, Z)],
        'back': [(-X, -Y, -Z), (X, -Y, -Z), (X, -Y, Z), (-X, -Y, Z)],
        'right': [(X, -Y, -Z), (X, Y, -Z), (X, Y, Z), (X, -Y, Z)],
        'left': [(-X, Y, -Z), (-X, -Y, -Z), (-X, -Y, Z), (-X, Y, Z)],
        'top': [(X, Y, Z), (-X, Y, Z), (-X, -Y, Z), (X, -Y, Z)],
        'bottom': [(X, -Y, -Z), (-X, -Y, -Z), (-X, Y, -Z), (X, Y, -Z)],
    }
    verts = {}
    def V(p):
        if p not in verts:
            q = (p[0] * taper[0], p[1] * taper[1], p[2]) if (taper and p[2] < 0) else p
            verts[p] = bm.verts.new(q)
        return verts[p]
    for f, q in quads.items():
        face = bm.faces.new([V(p) for p in q]); u0, v0, u1, v1 = rects[f]
        for loop, (uu, vv) in zip(face.loops, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]): loop[uvl].uv = (uu, vv)
    bm.normal_update(); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); o.location = loc; link(o, parent)
    if bevel:
        bv = o.modifiers.new('bev', 'BEVEL'); bv.width = bevel; bv.segments = segs; bv.limit_method = 'ANGLE'; bv.harden_normals = False
        if bevel > 0.1:
            for pl in me.polygons: pl.use_smooth = True
    return o

# ---------------- head: a lathe profile shared with the hair ----------------
HR, HH, HC = 0.66, 1.24, 0.32  # radius, height, corner radius
def head_profile(n=64):
    flat = HR - HC; arc = math.pi / 2 * HC; side = HH - 2 * HC; total = 2 * flat + 2 * arc + side
    def at(s):
        if s <= flat: return s, HH / 2, 0.0, 1.0
        s -= flat
        if s <= arc: a = s / HC; return HR - HC + math.sin(a) * HC, HH / 2 - HC + math.cos(a) * HC, math.sin(a), math.cos(a)
        s -= arc
        if s <= side: return HR, HH / 2 - HC - s, 1.0, 0.0
        s -= side
        if s <= arc: a = s / HC; return HR - HC + math.cos(a) * HC, -HH / 2 + HC - math.sin(a) * HC, math.cos(a), -math.sin(a)
        s -= arc
        return max(0.0, HR - HC - s), -HH / 2, 0.0, -1.0
    return at, total

PROF, PROF_LEN = head_profile()

def surf(az, s, off, fall=True):
    """Point on the head surface (azimuth az, arc length s from the crown), pushed out by off along the normal.
    az = 90 deg is the front (+Y). Beyond the head (s > PROF_LEN) hair falls straight down."""
    if s <= PROF_LEN * 0.62 or not fall:
        rho, z, nr, nz = PROF(s)
    else:
        rho, z, nr, nz = PROF(PROF_LEN * 0.62); z -= (s - PROF_LEN * 0.62); nr, nz = 1.0, 0.0
    c, si = math.cos(az), math.sin(az)
    return Vector((c * (rho + nr * off), si * (rho + nr * off), z + nz * off))

def lathe_mesh(name, s_max_fn, off, n_az=64, n_s=28, s_min=0.0, fall=True):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); rows = []
    for i in range(n_az):
        az = 2 * math.pi * i / n_az; smax = s_max_fn(az); row = []
        for j in range(n_s + 1):
            s = s_min + (smax - s_min) * j / n_s
            row.append(bm.verts.new(surf(az, max(s, 1e-4), off, fall)))
        rows.append(row)
    for i in range(n_az):
        a, b = rows[i], rows[(i + 1) % n_az]
        for j in range(n_s):
            bm.faces.new([a[j], a[j + 1], b[j + 1], b[j]])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    return me

def head_mesh(name):
    return lathe_mesh(name, lambda az: PROF_LEN - 1e-4, 0.0, 64, 48, fall=False)

# ---------------- faces ----------------
def draw_face(kind, size=1024):
    """Expressive toon faces (rebuilt 29.11.2026 after the hits teardown): white eyes with pupils and
    highlights, brows that act, open mouths with teeth and tongue, blush, sweat, tears. Our own drawings."""
    s = 2.0 / size
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    x = (xx - size / 2) * s; y = (size / 2 - yy) * s
    rgba = np.zeros((size, size, 4), np.float32)
    INK = (0.03, 0.025, 0.025); WHITE = (1, 1, 1); MOUTH = (0.32, 0.03, 0.05); TONGUE = (0.93, 0.36, 0.42)
    TEAR = (0.45, 0.78, 1.0); BLUSH = (1.0, 0.35, 0.4)
    def put(sd, col, a=1.0):
        c = np.clip(0.5 - sd / (s * 1.3), 0, 1) * a
        rgba[..., :3] = rgba[..., :3] * (1 - c[..., None]) + np.array(col)[None, None] * c[..., None]
        rgba[..., 3] = np.maximum(rgba[..., 3], c)
    def ell(cx, cy, rx, ry): return (np.sqrt(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2) - 1) * min(rx, ry)
    def seg(x0, y0, x1, y1, w): return sd_seg(x, y, x0, y0, x1, y1) - w
    def arc(cx, cy, r, a0, a1, w, n=40, ry=None):
        ry = ry or r; d = None
        for i in range(n):
            t0 = math.radians(a0 + (a1 - a0) * i / n); t1 = math.radians(a0 + (a1 - a0) * (i + 1) / n)
            di = seg(cx + r * math.cos(t0), cy + ry * math.sin(t0), cx + r * math.cos(t1), cy + ry * math.sin(t1), w)
            d = di if d is None else np.minimum(d, di)
        return d
    def wave(x0, x1, y0, amp, n, w):
        d = None; k = 48
        for i in range(k):
            u0, u1 = i / k, (i + 1) / k
            p0 = (x0 + (x1 - x0) * u0, y0 + amp * math.sin(u0 * n * 2 * math.pi)); p1 = (x0 + (x1 - x0) * u1, y0 + amp * math.sin(u1 * n * 2 * math.pi))
            di = seg(*p0, *p1, w); d = di if d is None else np.minimum(d, di)
        return d
    E = 0.30; EY = 0.14; W = 0.04; OL = 0.03
    def eye(sg, rx=0.15, ry=0.19, pr=0.075, px=0.0, py=0.0, lid=None, low=None, dy=0.0):
        """White eye with outline and pupil. lid: y (relative) where the upper lid cuts the eye; low: same from below."""
        cx, cy = sg * E, EY + dy
        shape = ell(cx, cy, rx, ry)
        if lid is not None: shape = np.maximum(shape, (y - (cy + lid)))
        if low is not None: shape = np.maximum(shape, -(y - (cy + low)))
        put(shape - OL, INK); put(shape, WHITE)
        pup = np.maximum(ell(cx + px * rx, cy + py * ry, pr, pr * 1.15), shape)
        put(pup, INK)
        put(np.maximum(ell(cx + px * rx + pr * 0.35, cy + py * ry + pr * 0.45, pr * 0.32, pr * 0.32), shape), WHITE)
        if lid is not None: put(seg(cx - rx * 1.05, cy + lid, cx + rx * 1.05, cy + lid, OL * 0.9), INK)
        if low is not None: put(seg(cx - rx * 0.95, cy + low, cx + rx * 0.95, cy + low, OL * 0.7), INK)
    def closed(sg, up=True, w=W * 1.2):  # ^ ^ (happy) or u u (sad) closed eyes
        put(arc(sg * E, EY - (0.06 if up else -0.04), 0.13, 20 if up else 200, 160 if up else 340, w), INK)
    def brow(sg, inner, outer, w=W * 1.15, dy=0.0):  # heights above the eye centre, inner end near the nose
        put(seg(sg * (E - 0.15), EY + inner + dy, sg * (E + 0.16), EY + outer + dy, w), INK)
    def open_mouth(cx, cy, rx, ry, teeth=True, tongue=True, low_teeth=False, flat_top=False):
        m = ell(cx, cy, rx, ry)
        if flat_top: m = np.maximum(m, y - cy)
        put(m - OL, INK); put(m, MOUTH)
        if tongue: put(np.maximum(ell(cx, cy - ry * 0.75, rx * 0.6, ry * 0.45), m), TONGUE)
        if teeth:
            top = cy + (0 if flat_top else ry) ; put(np.maximum(m, -(y - (top - ry * 0.28))), WHITE)
        if low_teeth: put(np.maximum(m, y - (cy - ry + ry * 0.22)), WHITE)
        return m
    def blush(a=0.45):
        for sg in (-1, 1): put(ell(sg * (E + 0.07), EY - 0.22, 0.1, 0.05), BLUSH, a)
    def sweat(cx=0.47, cy=0.33):
        d = np.minimum(ell(cx, cy - 0.04, 0.05, 0.06), sd_poly(x, y, [(cx - 0.045, cy - 0.03), (cx + 0.045, cy - 0.03), (cx, cy + 0.08)]))
        put(d - OL * 0.8, INK); put(d, TEAR); put(ell(cx - 0.015, cy - 0.03, 0.012, 0.02), WHITE)
    def tears(sg, k=1.0):
        d = sd_poly(x, y, [(sg * E - 0.06, EY - 0.12), (sg * E + 0.06, EY - 0.12), (sg * E + 0.075, EY - 0.62 * k), (sg * E - 0.075, EY - 0.62 * k)])
        put(d - OL * 0.7, INK, 0.6); put(d, TEAR, 0.85)
    if kind == 'smile':
        eye(-1); eye(1); brow(-1, 0.25, 0.27); brow(1, 0.25, 0.27)
        put(arc(0, -0.12, 0.24, 210, 330, W), INK)
    elif kind == 'flat':
        eye(-1, lid=0.03); eye(1, lid=0.03); brow(-1, 0.2, 0.2); brow(1, 0.2, 0.2)
        put(seg(-0.13, -0.26, 0.13, -0.26, W), INK)
    elif kind == 'smug':
        eye(-1, lid=0.0, px=0.35); eye(1, lid=0.0, px=0.35); brow(-1, 0.2, 0.17); brow(1, 0.26, 0.33)
        put(arc(0.05, -0.1, 0.22, 215, 320, W), INK); put(seg(0.22, -0.2, 0.29, -0.13, W * 0.8), INK)
    elif kind == 'happy':
        closed(-1); closed(1); brow(-1, 0.25, 0.28); brow(1, 0.25, 0.28)
        open_mouth(0, -0.2, 0.25, 0.2, teeth=True, tongue=True, flat_top=True); blush()
    elif kind == 'grin':  # sly toothy grin, squint eyes (the evil-laugh close-ups in the hits)
        eye(-1, lid=0.02, low=-0.08, px=0.2); eye(1, lid=0.02, low=-0.08, px=0.2)
        brow(-1, 0.13, 0.25); brow(1, 0.13, 0.25)
        m = ell(0, -0.17, 0.38, 0.22); m = np.maximum(m, y + 0.13 - 0.12 * (x / 0.38) ** 2)
        put(m - OL, INK); put(m, WHITE)
        for tx in (-0.25, -0.125, 0, 0.125, 0.25): put(np.maximum(seg(tx, -0.45, tx, -0.0, 0.01), m), INK)
        put(np.maximum(seg(-0.4, -0.22, 0.4, -0.22, 0.01), m), INK)
    elif kind == 'shock':
        eye(-1, rx=0.17, ry=0.22, pr=0.05); eye(1, rx=0.17, ry=0.22, pr=0.05)
        brow(-1, 0.33, 0.36); brow(1, 0.33, 0.36)
        open_mouth(0, -0.31, 0.09, 0.11, teeth=False, tongue=False)
    elif kind == 'squint':  # suspicious side-eye
        eye(-1, lid=0.05, low=-0.09, px=-0.45, pr=0.07); eye(1, lid=0.05, low=-0.09, px=-0.45, pr=0.07)
        brow(-1, 0.1, 0.16); brow(1, 0.2, 0.18)
        put(seg(-0.12, -0.27, 0.08, -0.24, W), INK)
    elif kind == 'angry':
        eye(-1, lid=0.0, pr=0.07); eye(1, lid=0.0, pr=0.07)
        brow(-1, 0.03, 0.27, W * 1.5); brow(1, 0.03, 0.27, W * 1.5)
        m = sd_poly(x, y, [(-0.27, -0.38), (0.27, -0.38), (0.24, -0.18), (-0.24, -0.18)])
        put(m - OL, INK); put(m, WHITE)
        for tx in (-0.135, 0, 0.135): put(np.maximum(seg(tx, -0.4, tx, -0.16, 0.011), m), INK)
        put(np.maximum(seg(-0.3, -0.28, 0.3, -0.28, 0.011), m), INK)
    elif kind == 'sad':
        eye(-1, pr=0.09, py=-0.1); eye(1, pr=0.09, py=-0.1)
        brow(-1, 0.33, 0.18); brow(1, 0.33, 0.18)
        put(arc(0, -0.42, 0.16, 35, 145, W), INK); sweat(E + 0.02, EY - 0.3)
    elif kind == 'scream':
        eye(-1, rx=0.17, ry=0.22, pr=0.045, dy=0.03); eye(1, rx=0.17, ry=0.22, pr=0.045, dy=0.03)
        brow(-1, 0.4, 0.36, dy=0.03); brow(1, 0.4, 0.36, dy=0.03)
        open_mouth(0, -0.3, 0.2, 0.22, teeth=True, tongue=True, low_teeth=True); sweat()
    elif kind == 'cry':
        closed(-1, up=False); closed(1, up=False); brow(-1, 0.3, 0.15); brow(1, 0.3, 0.15)
        tears(-1); tears(1)
        m = ell(0, -0.3, 0.22, 0.13); m = np.maximum(m, -(y + 0.3 - 0.05 * np.cos(x * 30)))
        put(m - OL, INK); put(m, MOUTH)
    elif kind == 'nervous':
        eye(-1, px=0.4, pr=0.06); eye(1, px=0.4, pr=0.06); brow(-1, 0.3, 0.2); brow(1, 0.3, 0.2)
        put(wave(-0.2, 0.2, -0.27, 0.035, 2.5, W * 0.8), INK); sweat()
    elif kind == 'laugh':
        for sg in (-1, 1):
            put(seg(sg * (E - 0.12), EY, sg * (E + 0.1), EY + 0.08, W * 1.1), INK); put(seg(sg * (E - 0.12), EY, sg * (E + 0.1), EY - 0.08, W * 1.1), INK)
        brow(-1, 0.27, 0.3); brow(1, 0.27, 0.3)
        open_mouth(0, -0.18, 0.3, 0.26, teeth=True, tongue=True, flat_top=True); blush(0.55)
    elif kind == 'evil':
        eye(-1, lid=-0.02, pr=0.055, px=0.15); eye(1, lid=-0.02, pr=0.055, px=0.15)
        brow(-1, 0.0, 0.25, W * 1.5); brow(1, 0.0, 0.25, W * 1.5)
        m = ell(0, -0.17, 0.36, 0.2); m = np.maximum(m, y + 0.14 - 0.14 * (x / 0.36) ** 2)
        put(m - OL, INK); put(m, MOUTH); put(np.maximum(m, -(y + 0.13 - 0.14 * (x / 0.36) ** 2 + 0.07)), WHITE)
        for tx in (-0.18, -0.06, 0.06, 0.18): put(np.maximum(seg(tx, -0.3, tx, -0.0, 0.01), np.maximum(m, -(y + 0.13 - 0.14 * (x / 0.36) ** 2 + 0.07))), INK)
    elif kind == 'wink':
        eye(-1); put(arc(E, EY - 0.06, 0.13, 20, 160, W * 1.2), INK)
        brow(-1, 0.27, 0.3); brow(1, 0.18, 0.2)
        open_mouth(0.03, -0.2, 0.22, 0.15, teeth=True, tongue=True, flat_top=True)
    elif kind == 'determined':
        eye(-1, lid=0.04, pr=0.08); eye(1, lid=0.04, pr=0.08)
        brow(-1, 0.1, 0.24, W * 1.4); brow(1, 0.1, 0.24, W * 1.4)
        put(seg(-0.14, -0.27, 0.12, -0.27, W), INK); put(seg(0.12, -0.27, 0.18, -0.23, W * 0.8), INK)
    elif kind == 'starry':  # amazed, sparkly
        for sg in (-1, 1):
            cx, cy = sg * E, EY
            eye(sg, pr=0.1); put(ell(cx - 0.03, cy + 0.03, 0.03, 0.03), WHITE); put(ell(cx + 0.05, cy - 0.05, 0.018, 0.018), WHITE)
        brow(-1, 0.35, 0.33); brow(1, 0.35, 0.33)
        open_mouth(0, -0.24, 0.16, 0.16, teeth=True, tongue=True, flat_top=True); blush(0.5)
    im = bpy.data.images.new('face_' + kind, size, size, alpha=True)
    im.pixels.foreach_set(np.flipud(rgba).ravel()); im.pack(); return im

FACE_KINDS = ['smile', 'smug', 'happy', 'grin', 'shock', 'squint', 'angry', 'sad', 'flat',
              'scream', 'cry', 'nervous', 'laugh', 'evil', 'wink', 'determined', 'starry']
_FACES = {}
def faces():
    if not _FACES:
        for k in FACE_KINDS: _FACES[k] = draw_face(k)
    return [_FACES[k] for k in FACE_KINDS]

def head_material(name, skin):
    """Skin plus the drawn faces, projected from the front; the node 'FacePick' selects the face."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.5
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0])
    def lin(sock, k, c):
        mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY_ADD'; mu.inputs[1].default_value = k; mu.inputs[2].default_value = c
        nt.links.new(sock, mu.inputs[0]); return mu.outputs[0]
    FW = 1.08  # face decal spans this many studs
    u = lin(sep.outputs['X'], -1 / FW, 0.5); v = lin(sep.outputs['Z'], 1 / FW, 0.5)
    cmb = nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(u, cmb.inputs['X']); nt.links.new(v, cmb.inputs['Y'])
    front = nt.nodes.new('ShaderNodeMath'); front.operation = 'GREATER_THAN'; front.inputs[1].default_value = 0.15
    nt.links.new(sep.outputs['Y'], front.inputs[0])
    pick = nt.nodes.new('ShaderNodeValue'); pick.name = 'FacePick'; pick.outputs[0].default_value = 0
    col_sock = alpha_sock = None
    for i, f in enumerate(faces()):
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = f; t.extension = 'CLIP'; t.interpolation = 'Cubic'; nt.links.new(cmb.outputs[0], t.inputs['Vector'])
        if col_sock is None: col_sock, alpha_sock = t.outputs['Color'], t.outputs['Alpha']; continue
        eq = nt.nodes.new('ShaderNodeMath'); eq.operation = 'COMPARE'; eq.inputs[1].default_value = i; eq.inputs[2].default_value = 0.5; nt.links.new(pick.outputs[0], eq.inputs[0])
        mc = nt.nodes.new('ShaderNodeMix'); mc.data_type = 'RGBA'; nt.links.new(eq.outputs[0], mc.inputs['Factor']); nt.links.new(col_sock, mc.inputs[6]); nt.links.new(t.outputs['Color'], mc.inputs[7])
        ma = nt.nodes.new('ShaderNodeMix'); ma.data_type = 'FLOAT'; nt.links.new(eq.outputs[0], ma.inputs['Factor']); nt.links.new(alpha_sock, ma.inputs[2]); nt.links.new(t.outputs['Alpha'], ma.inputs[3])
        col_sock, alpha_sock = mc.outputs[2], ma.outputs[0]
    fa = nt.nodes.new('ShaderNodeMath'); fa.operation = 'MULTIPLY'; nt.links.new(alpha_sock, fa.inputs[0]); nt.links.new(front.outputs[0], fa.inputs[1])
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.inputs[6].default_value = (*skin, 1)
    nt.links.new(fa.outputs[0], mix.inputs['Factor']); nt.links.new(col_sock, mix.inputs[7]); nt.links.new(mix.outputs[2], b.inputs['Base Color'])
    rr = nt.nodes.new('ShaderNodeMix'); rr.data_type = 'FLOAT'; rr.inputs[2].default_value = 0.5; rr.inputs[3].default_value = 0.25
    nt.links.new(fa.outputs[0], rr.inputs['Factor']); nt.links.new(rr.outputs[0], b.inputs['Roughness'])
    return m, pick

# ---------------- hair: a shell plus tapered locks ----------------
def hair_material(name, rgb):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord')
    w = nt.nodes.new('ShaderNodeTexWave'); w.wave_type = 'BANDS'; w.bands_direction = 'Z'; w.inputs['Scale'].default_value = 6; w.inputs['Distortion'].default_value = 7; w.inputs['Detail'].default_value = 4
    nt.links.new(tc.outputs['Object'], w.inputs['Vector'])
    ao = nt.nodes.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = 0.12
    cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements
    e[0].position = 0.0; e[0].color = (*[c * 0.45 for c in rgb], 1); e[1].position = 1.0; e[1].color = (*[min(1, c * 1.2) for c in rgb], 1)
    mm = nt.nodes.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'
    nt.links.new(ao.outputs['AO'], mm.inputs[0]); w2 = nt.nodes.new('ShaderNodeMath'); w2.operation = 'MULTIPLY_ADD'; w2.inputs[1].default_value = 0.08; w2.inputs[2].default_value = 0.92
    nt.links.new(w.outputs['Fac'], w2.inputs[0]); nt.links.new(w2.outputs[0], mm.inputs[1]); nt.links.new(mm.outputs[0], cr.inputs['Fac'])
    nt.links.new(cr.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.42
    bm_ = nt.nodes.new('ShaderNodeBump'); bm_.inputs['Strength'].default_value = 0.04; nt.links.new(w.outputs['Fac'], bm_.inputs['Height']); nt.links.new(bm_.outputs['Normal'], b.inputs['Normal'])
    return m

def lock_curve(cu, pts, radii):
    sp = cu.splines.new('NURBS'); sp.points.add(len(pts) - 1)
    for p, (co, r) in enumerate(zip(pts, radii)):
        sp.points[p].co = (co.x, co.y, co.z, 1); sp.points[p].radius = r
    sp.order_u = 4; sp.use_endpoint_u = True

def lock_path(az0, s0, az1, s1, off0, offm, off1, bend=0.0, n=7, extra=None):
    pts = []
    for i in range(n):
        t = i / (n - 1); e = t * t * (3 - 2 * t)
        az = az0 + (az1 - az0) * e + bend * math.sin(math.pi * t)
        s = s0 + (s1 - s0) * t
        off = off0 * (1 - t) + off1 * t + (offm - (off0 + off1) / 2) * math.sin(math.pi * t)
        p = surf(az, s, off)
        if extra: p += extra(t)
        pts.append(p)
    return pts

def build_hair(name, style, rgb, parent, seed=4):
    r = np.random.default_rng(seed); mat = hair_material(name + '_mat', rgb)
    F = math.pi / 2  # front azimuth
    def wrap(a): return (a + math.pi) % (2 * math.pi) - math.pi
    def angd(a): return abs(wrap(a - F))  # 0 at the front, pi at the back
    side_s = PROF_LEN * 0.5
    if style == 'swoop':
        line = lambda az: 0.9 + 0.5 * (angd(az) / math.pi) ** 1.2
    elif style == 'messy':
        line = lambda az: 0.86 + 0.5 * (angd(az) / math.pi)
    elif style == 'long':
        line = lambda az: 0.92 + 0.35 * (angd(az) / math.pi) + max(0.0, min(1.0, (angd(az) - 0.95) / 0.45)) * 1.2
    elif style == 'horseshoe':
        line = lambda az: 1.25 + 0.2 * (angd(az) / math.pi)
    elif style in ('pigtails', 'bob'):
        line = lambda az: 0.92 + 0.42 * (angd(az) / math.pi) + (0.25 if style == 'bob' and angd(az) > 0.9 else 0.0)
    elif style == 'curly':
        line = lambda az: 0.9 + 0.5 * (angd(az) / math.pi)
    elif style == 'perm':  # a granny perm: curls with a high hairline, the face and glasses stay clear
        line = lambda az: 0.5 + 0.85 * (angd(az) / math.pi) ** 0.8
    else:
        line = lambda az: 1.0
    parts = []
    if style == 'horseshoe':
        me = lathe_mesh(name + '_shell', line, 0.035, 64, 10, s_min=0.72)
        o = bpy.data.objects.new(name + '_shell', me); link(o, parent)
        # cut the front of the band away
        bm = bmesh.new(); bm.from_mesh(me)
        kill = [v for v in bm.verts if v.co.y > 0.32]
        bmesh.ops.delete(bm, geom=kill, context='VERTS'); bm.to_mesh(me); bm.free()
        parts.append(o)
    else:
        me = lathe_mesh(name + '_shell', line, 0.04, 72, 26)
        o = bpy.data.objects.new(name + '_shell', me); link(o, parent); parts.append(o)
    sol = o.modifiers.new('sol', 'SOLIDIFY'); sol.thickness = 0.05; sol.offset = 1
    cu = bpy.data.curves.new(name + '_locks', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1.0; cu.bevel_resolution = 4; cu.resolution_u = 10
    def add(pts, w0, w1=0.0, n=None):
        k = len(pts); lock_curve(cu, pts, [w0 + (w1 - w0) * (i / (k - 1)) ** 1.3 for i in range(k)])
    if style == 'swoop':
        for i in range(46):
            az0 = F + r.uniform(-2.6, 2.6); s0 = r.uniform(0.05, 0.35)
            if angd(az0) < 1.4:  # front half sweeps forward and to the right
                az1 = az0 - r.uniform(0.25, 0.7); s1 = line(az1) + r.uniform(-0.06, 0.03)
                add(lock_path(az0, s0, az1, s1, 0.06, 0.2, 0.08, r.uniform(-0.1, 0.1)), r.uniform(0.09, 0.13), 0.0)
            else:
                az1 = az0 + r.uniform(-0.25, 0.25); s1 = line(az1) + r.uniform(0.0, 0.08)
                add(lock_path(az0, s0, az1, s1, 0.06, 0.15, 0.06), r.uniform(0.1, 0.14), 0.01)
        for i in range(6):  # the quiff
            az0 = F + 0.5 + r.uniform(-0.3, 0.3)
            add(lock_path(az0, 0.25, az0 - 1.0, 0.85, 0.12, 0.32, 0.16, 0.1), 0.13, 0.0)
    elif style == 'messy':
        for i in range(70):
            az0 = r.uniform(0, 2 * math.pi); s0 = r.uniform(0.0, 0.3)
            az1 = az0 + r.uniform(-0.5, 0.5); s1 = line(az1) + r.uniform(-0.12, 0.04)
            lift = r.uniform(0.12, 0.3) if r.random() < 0.6 else 0.08
            add(lock_path(az0, s0, az1, s1, 0.06, 0.18, lift), r.uniform(0.1, 0.15), 0.0)
        for i in range(7):  # spikes pointing up and out
            az0 = r.uniform(0, 2 * math.pi); s0 = r.uniform(0.15, 0.55)
            base = surf(az0, s0, 0.08); nrm = (surf(az0, s0, 0.3) - base).normalized()
            tip = base + (nrm * 0.75 + Vector((0, 0, 0.35)) + Vector((math.cos(az0), math.sin(az0), 0)) * 0.15) * r.uniform(0.28, 0.42)
            mid = base.lerp(tip, 0.5) + Vector((0, 0, 0.05))
            add([base, base.lerp(mid, 0.5), mid, mid.lerp(tip, 0.5), tip], r.uniform(0.11, 0.15), 0.0)
    elif style == 'long':
        for i in range(60):
            az0 = F + r.uniform(-3.1, 3.1); s0 = r.uniform(0.02, 0.3)
            if angd(az0) < 0.9:  # bangs
                az1 = az0 + r.uniform(-0.15, 0.15); s1 = line(az1) + r.uniform(-0.05, 0.02)
                add(lock_path(az0, s0, az1, s1, 0.06, 0.16, 0.09), r.uniform(0.1, 0.13), 0.0)
            else:
                az1 = az0 + r.uniform(-0.15, 0.15); s1 = min(line(az1), r.uniform(1.9, 2.3)) + r.uniform(-0.05, 0.05)
                add(lock_path(az0, s0, az1, s1, 0.06, 0.16, 0.1, n=10), r.uniform(0.11, 0.15), 0.02)
    elif style == 'horseshoe':
        for i in range(34):
            az0 = F + r.uniform(0.9, 5.4)
            if angd(az0) < 0.9: continue
            s0 = r.uniform(0.72, 0.85); az1 = az0 + r.uniform(-0.2, 0.2); s1 = line(az1) + r.uniform(-0.05, 0.05)
            add(lock_path(az0, s0, az1, s1, 0.05, 0.1, 0.06, n=5), r.uniform(0.08, 0.11), 0.0)
    elif style in ('pigtails', 'bob'):
        for i in range(56):
            az0 = F + r.uniform(-3.1, 3.1); s0 = r.uniform(0.02, 0.3)
            az1 = az0 + r.uniform(-0.12, 0.12); s1 = line(az1) + r.uniform(-0.05, 0.02)
            add(lock_path(az0, s0, az1, s1, 0.06, 0.15, 0.08), r.uniform(0.1, 0.13), 0.0)
        if style == 'pigtails':
            for sg in (-1, 1):  # two bunches tied at the sides, behind the ears, hanging down and out
                az = F + sg * 1.85; base = surf(az, PROF_LEN * 0.36, 0.12)
                out = Vector((math.cos(az), math.sin(az), 0)).normalized()
                for k in range(14):
                    a = r.uniform(-0.5, 0.5); L = r.uniform(0.9, 1.25)
                    tip = base + out * (0.45 + 0.25 * math.cos(a)) + Vector((0, math.sin(a) * 0.25, -L))
                    mid = base + out * 0.42 + Vector((0, math.sin(a) * 0.12, -L * 0.35))
                    add([base, base.lerp(mid, 0.5), mid, mid.lerp(tip, 0.5), tip], r.uniform(0.12, 0.16), 0.02)
    elif style in ('curly', 'perm'):
        for i in range(230 if style == 'curly' else 300):
            az = r.uniform(0, 2 * math.pi); s = r.uniform(0.0, line(az) + 0.05)
            c = surf(az, s, r.uniform(0.08, 0.16)); nrm = (surf(az, s, 0.3) - surf(az, s, 0.0)).normalized()
            t1 = nrm.orthogonal().normalized(); t2 = nrm.cross(t1)
            rr = r.uniform(0.06, 0.1); ph = r.uniform(0, 6.28); pts = []
            for k in range(9):
                a = ph + k / 8 * 5.5
                pts.append(c + (t1 * math.cos(a) + t2 * math.sin(a)) * rr + nrm * (k / 8 - 0.5) * 0.06)
            add(pts, r.uniform(0.06, 0.08), 0.045)
    if cu.splines:
        co = bpy.data.objects.new(name + '_locks_c', cu); link(co)
        dg = bpy.context.evaluated_depsgraph_get(); me2 = bpy.data.meshes.new_from_object(co.evaluated_get(dg))
        bpy.data.objects.remove(co); lo = bpy.data.objects.new(name + '_locks', me2); link(lo, parent)
        for p in me2.polygons: p.use_smooth = True
        parts.append(lo)
    for o in parts:
        o.data.materials.clear(); o.data.materials.append(mat)
    return parts

def police_cap(name, parent, rgb=(0.04, 0.05, 0.09)):
    m = bpy.data.materials.new(name + '_mat'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = 0.5
    vis = bpy.data.materials.new(name + '_vis'); vis.use_nodes = True; vb = vis.node_tree.nodes['Principled BSDF']; vb.inputs['Base Color'].default_value = (0.01, 0.01, 0.012, 1); vb.inputs['Roughness'].default_value = 0.15
    gold = bpy.data.materials.new(name + '_gold'); gold.use_nodes = True; gb = gold.node_tree.nodes['Principled BSDF']; gb.inputs['Base Color'].default_value = (0.9, 0.62, 0.15, 1); gb.inputs['Metallic'].default_value = 1; gb.inputs['Roughness'].default_value = 0.3
    def cyl(nm, r0, r1, h, z, mat, sc=(1, 1, 1)):
        me = bpy.data.meshes.new(nm); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=r0, radius2=r1, depth=h)
        bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(nm, me); o.location = (0, 0, z); o.scale = sc; link(o, parent)
        for p in me.polygons: p.use_smooth = True
        bv = o.modifiers.new('bev', 'BEVEL'); bv.width = 0.03; bv.segments = 3; bv.limit_method = 'ANGLE'; me.materials.append(mat); return o
    cyl(name + '_band', 0.7, 0.7, 0.22, HH / 2 - 0.02, m)
    cyl(name + '_crown', 0.72, 0.86, 0.22, HH / 2 + 0.19, m, (1, 1.06, 1))
    cyl(name + '_top', 0.86, 0.86, 0.06, HH / 2 + 0.31, m, (1, 1.06, 1))
    v = cyl(name + '_visor', 0.55, 0.6, 0.05, 0, vis, (1.0, 0.75, 1)); v.location = (0, 0.55, HH / 2 - 0.12); v.rotation_euler = (math.radians(-18), 0, 0)
    bd = cyl(name + '_badge', 0.11, 0.11, 0.04, 0, gold); bd.location = (0, 0.74, HH / 2 + 0.18); bd.rotation_euler = (math.radians(80), 0, 0)

def _mat(name, rgb, rough=0.5, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    return m

def _obj(nm, bm, parent, mat, loc=(0, 0, 0), rot=(0, 0, 0), sc=(1, 1, 1), smooth=True):
    me = bpy.data.meshes.new(nm); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(nm, me)
    o.location = loc; o.rotation_euler = rot; o.scale = sc; link(o, parent); me.materials.append(mat)
    for p in me.polygons: p.use_smooth = smooth
    return o

def ball_cap(name, parent, rgb=(0.85, 0.08, 0.08)):
    """Baseball cap: a dome, a visor, a button. Parent is a pivot at the head centre."""
    m = _mat(name + '_mat', rgb, 0.6); dark = _mat(name + '_dark', tuple(c * 0.55 for c in rgb), 0.6)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=20, radius=1.0)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.02], context='VERTS')
    _obj(name + '_dome', bm, parent, m, loc=(0, -0.02, HH / 2 - 0.22), sc=(0.71, 0.73, 0.52))
    # the bill: a solid disc, its back half hidden inside the head, tilted down so the camera sees it
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=0.62, radius2=0.62, depth=0.07)
    o = _obj(name + '_visor', bm, parent, dark, loc=(0, 0.36, HH / 2 - 0.2), rot=(math.radians(14), 0, 0), sc=(0.82, 1.0, 1))
    bv = o.modifiers.new('bev', 'BEVEL'); bv.width = 0.025; bv.segments = 3
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=0.07)
    _obj(name + '_button', bm, parent, m, loc=(0, -0.02, HH / 2 + 0.3))

def cat_ears(name, parent, rgb):
    m = _mat(name + '_m', rgb, 0.7); inner = _mat(name + '_in', (0.99, 0.78, 0.84), 0.8)
    for sg in (-1, 1):
        for nm, mat, r0, d, dy, sy in (('ear', m, 0.4, 0.66, 0.0, 0.55), ('earin', inner, 0.24, 0.4, 0.13, 0.25)):
            bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=4, radius1=r0, radius2=0.0, depth=d)
            o = _obj(name + f'_{nm}{sg}', bm, parent, mat, loc=(sg * 0.5, 0.0 + dy, HH / 2 + 0.52 - (0.04 if nm == 'earin' else 0)),
                     rot=(0, sg * math.radians(-24), math.radians(45)), sc=(1, sy, 1), smooth=False)
            if nm == 'ear': bv = o.modifiers.new('bev', 'BEVEL'); bv.width = 0.05; bv.segments = 3

def beanie(name, parent, rgb=(0.1, 0.25, 0.75), ears=False):
    m = _mat(name + '_mat', rgb, 0.85); cuff = _mat(name + '_cuff', tuple(c * 0.75 for c in rgb), 0.85)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=20, radius=1.0)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.02], context='VERTS')
    _obj(name + '_dome', bm, parent, m, loc=(0, 0, HH / 2 - 0.12), sc=(0.74, 0.74, 0.62))
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=48, radius1=0.77, radius2=0.76, depth=0.24)
    _obj(name + '_cuff', bm, parent, cuff, loc=(0, 0, HH / 2 - 0.12))
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=0.16)
    if not ears:
        _obj(name + '_pom', bm, parent, cuff, loc=(0, 0, HH / 2 + 0.5))
    else:
        bm.free(); inner = _mat(name + '_inner', (0.98, 0.75, 0.8), 0.8)
        for sg in (-1, 1):
            bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=4, radius1=0.26, radius2=0.0, depth=0.42)
            e = _obj(name + f'_ear{sg}', bm, parent, m, loc=(sg * 0.44, 0.0, HH / 2 + 0.38), rot=(0, sg * math.radians(-22), math.radians(45)), sc=(1, 0.55, 1), smooth=False)
            bv = e.modifiers.new('bev', 'BEVEL'); bv.width = 0.05; bv.segments = 3
            bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=4, radius1=0.15, radius2=0.0, depth=0.26)
            _obj(name + f'_earin{sg}', bm, parent, inner, loc=(sg * 0.44, 0.09, HH / 2 + 0.35), rot=(0, sg * math.radians(-22), math.radians(45)), sc=(1, 0.3, 1), smooth=False)

def glasses(name, parent, rgb=(0.75, 0.05, 0.08), r=0.15):
    """Round glasses in front of the eyes (face decal eyes sit at x = +-0.162, z = +0.076)."""
    m = _mat(name + '_mat', rgb, 0.3)
    for sg in (-1, 1):
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=40, radius1=r, radius2=r, depth=0.05)
        bm2 = bmesh.new(); bmesh.ops.create_cone(bm2, cap_ends=False, segments=40, radius1=r - 0.035, radius2=r - 0.035, depth=0.05)
        _obj(name + f'_rimO{sg}', bm, parent, m, loc=(sg * 0.165, 0.665, 0.08), rot=(math.radians(90), 0, 0))
        _obj(name + f'_rimI{sg}', bm2, parent, m, loc=(sg * 0.165, 0.665, 0.08), rot=(math.radians(90), 0, 0))
        bm4 = bmesh.new(); bmesh.ops.create_cube(bm4, size=1.0)
        _obj(name + f'_temple{sg}', bm4, parent, m, loc=(sg * 0.33, 0.4, 0.1), sc=(0.025, 0.55, 0.03))
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    _obj(name + '_bridge', bm, parent, m, loc=(0, 0.68, 0.11), sc=(0.06, 0.03, 0.03))

def shoe(name, parent, kind, side):
    cols = {'white': (0.92, 0.92, 0.9), 'brown': (0.25, 0.12, 0.05), 'black': (0.02, 0.02, 0.025)}
    m = bpy.data.materials.new(name + '_mat'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cols[kind], 1); b.inputs['Roughness'].default_value = 0.35 if kind != 'white' else 0.6
    sole = bpy.data.materials.new(name + '_sole'); sole.use_nodes = True; sb = sole.node_tree.nodes['Principled BSDF']
    sb.inputs['Base Color'].default_value = (0.95, 0.95, 0.93, 1) if kind == 'white' else (0.08, 0.06, 0.05, 1); sb.inputs['Roughness'].default_value = 0.8
    def bx(nm, size, loc, mat, bev):
        me = bpy.data.meshes.new(nm); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
        for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
        bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(nm, me); o.location = loc; link(o, parent)
        bv = o.modifiers.new('bev', 'BEVEL'); bv.width = bev; bv.segments = 4; bv.limit_method = 'ANGLE'; me.materials.append(mat)
        for p in me.polygons: p.use_smooth = True
        return o
    bx(name + '_upper', (1.04, 1.12, 0.3), (0, 0.05, -1.81), m, 0.1)
    bx(name + '_sole', (1.06, 1.16, 0.09), (0, 0.06, -1.95), sole, 0.03)

# ---------------- soft body parts (BODY = 'soft', 29.11.2026: the user asked for less boxy, more detailed people) ----------------
def _ell(nm, parent, mat, loc, r, rot=(0, 0, 0), seg=(24, 14)):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg[0], v_segments=seg[1], radius=1.0)
    return _obj(nm, bm, parent, mat, loc=loc, rot=rot, sc=r)

def _rbox(nm, parent, mat, size, loc, bev, rot=(0, 0, 0), segs=4):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    o = _obj(nm, bm, parent, mat, loc=loc, rot=rot)
    bv = o.modifiers.new('bev', 'BEVEL'); bv.width = bev; bv.segments = segs; bv.limit_method = 'ANGLE'
    return o

def _cyl(nm, parent, mat, r, h, loc, rot=(0, 0, 0), sc=(1, 1, 1), caps=True, seg=32):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=caps, segments=seg, radius1=r, radius2=r, depth=h)
    return _obj(nm, bm, parent, mat, loc=loc, rot=rot, sc=sc)

def _avg_rgb(fill):
    x, y = grid(0.6, 0.6); return tuple(float(c) for c in fill(x, y).reshape(-1, 3).mean(0))

def _lin(c): return tuple(max(0.0, v) ** 2.2 for v in c)

def mitten(name, parent, skin_mat, side, z):
    """A cartoon hand: a rounded palm and a thumb pointing forward and in."""
    _ell(name + '_palm', parent, skin_mat, (0, 0.02, z), (0.27, 0.25, 0.3))
    _ell(name + '_fingers', parent, skin_mat, (0, 0.04, z - 0.2), (0.25, 0.22, 0.17))
    _ell(name + '_thumb', parent, skin_mat, (-side * 0.2, 0.14, z + 0.04), (0.1, 0.1, 0.17), rot=(math.radians(-20), math.radians(side * 25), 0))

def sneaker(name, parent, kind, side, accent=None):
    """Rounded sneaker: upper, toe cap, a sole with a lip, laces and a side stripe."""
    cols = {'white': (0.92, 0.92, 0.9), 'brown': (0.25, 0.12, 0.05), 'black': (0.03, 0.03, 0.035)}
    up = _mat(name + '_up', cols[kind], 0.55 if kind == 'white' else 0.35)
    sole = _mat(name + '_sole', (0.95, 0.95, 0.93) if kind != 'brown' else (0.08, 0.06, 0.05), 0.8)
    lace = _mat(name + '_lace', (0.97, 0.97, 0.97) if kind != 'white' else (0.25, 0.25, 0.28), 0.7)
    acc = _mat(name + '_acc', accent or ((0.85, 0.1, 0.1) if kind == 'white' else (0.9, 0.9, 0.9)), 0.5)
    _rbox(name + '_upper', parent, up, (0.92, 1.0, 0.36), (0, -0.02, -1.79), 0.15)
    _ell(name + '_toe', parent, up, (0, 0.44, -1.86), (0.44, 0.3, 0.2))
    o = _cyl(name + '_sole', parent, sole, 1.0, 0.13, (0, 0.1, -1.94), sc=(0.5, 0.66, 1), seg=40)
    bv = o.modifiers.new('bev', 'BEVEL'); bv.width = 0.04; bv.segments = 3; bv.limit_method = 'ANGLE'
    for k in range(3):
        _rbox(name + f'_lace{k}', parent, lace, (0.36, 0.06, 0.04), (0, 0.12 + 0.13 * k, -1.62 - 0.04 * k), 0.015, rot=(math.radians(-18), 0, 0), segs=2)
    if kind != 'brown':
        _rbox(name + '_stripe', parent, acc, (0.02, 0.5, 0.1), (side * 0.465, 0.08, -1.8), 0.01, rot=(math.radians(-15), 0, 0), segs=2)

def belt(name, parent, rgb=(0.12, 0.07, 0.04)):
    m = _mat(name + '_mat', rgb, 0.45); g = _mat(name + '_buckle', (0.85, 0.7, 0.35), 0.3, 1.0)
    _rbox(name, parent, m, (1.78, 0.98, 0.17), (0, 0, 0.1), 0.06)
    _rbox(name + '_b', parent, g, (0.24, 0.05, 0.15), (0, 0.5, 0.1), 0.02)

# ---------------- toon body (BODY = 'toon'): jointed limbs, 3D clothes, accessories ----------------
def seg_painter(painter, total_h, y0, y1):
    """Paint the whole limb once (total_h tall) and keep rows y0..y1, so a jointed limb shows one continuous sleeve."""
    cache = {}
    def paint(face, w, h):
        if face in ('top', 'bottom'): return painter(face, w, h)
        if face not in cache: cache[face] = painter(face, w, total_h)
        im = cache[face]; H = im.shape[0]
        r0 = int(round((total_h - y1) * PPS)); r1 = int(round((total_h - y0) * PPS))
        return im[max(0, r0):min(H, r1)]
    return paint

def ring(nm, parent, mat, r, h, loc, sc=(1, 1, 1), bev=0.04):
    o = _cyl(nm, parent, mat, r, h, loc, sc=sc, seg=40)
    bv = o.modifiers.new('bev', 'BEVEL'); bv.width = bev; bv.segments = 3; bv.limit_method = 'ANGLE'
    return o

def backpack(name, parent, rgb):
    m = _mat(name + '_m', rgb, 0.7); d = _mat(name + '_d', tuple(c * 0.55 for c in rgb), 0.7); z = _mat(name + '_z', (0.85, 0.85, 0.85), 0.3, 1.0)
    _rbox(name + '_bag', parent, m, (1.5, 0.62, 1.55), (0, -0.82, 1.08), 0.22)
    _rbox(name + '_pocket', parent, d, (1.05, 0.25, 0.62), (0, -1.15, 0.72), 0.1)
    _rbox(name + '_zip', parent, z, (0.5, 0.04, 0.05), (0, -1.28, 0.95), 0.01, segs=2)
    for sg in (-1, 1):
        _rbox(name + f'_strap{sg}', parent, d, (0.26, 0.08, 1.4), (sg * 0.52, 0.53, 1.25), 0.03, rot=(math.radians(-4), 0, 0))
        _rbox(name + f'_top{sg}', parent, d, (0.26, 1.1, 0.08), (sg * 0.52, 0.0, 2.0), 0.03)

def headphones(name, parent, rgb):
    m = _mat(name + '_m', rgb, 0.35); pad = _mat(name + '_p', (0.05, 0.05, 0.06), 0.8)
    n = 16; R = 0.8  # the band: short rounded pieces along an arc over the crown
    for k in range(n + 1):
        a = math.pi * k / n; x, z = R * math.cos(a), R * math.sin(a) * 1.02
        _rbox(name + f'_band{k}', parent, m, (0.2, 0.14, 0.12), (x, -0.05, z), 0.04, rot=(0, -(a - math.pi / 2), 0), segs=2)
    for sg in (-1, 1):
        ring(name + f'_cup{sg}', parent, m, 0.27, 0.16, (sg * 0.74, 0.0, 0.0), sc=(1, 1, 1)).rotation_euler = (0, math.radians(90), 0)
        ring(name + f'_pad{sg}', parent, pad, 0.23, 0.08, (sg * 0.66, 0.0, 0.0)).rotation_euler = (0, math.radians(90), 0)

def scarf(name, parent, rgb):
    m = _mat(name + '_m', rgb, 0.85); d = _mat(name + '_d', tuple(c * 0.7 for c in rgb), 0.85)
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=40, radius1=0.62, radius2=0.5, depth=0.34)
    o = _obj(name + '_wrap', bm, parent, m, loc=(0, 0.04, 2.08)); o.modifiers.new('sol', 'SOLIDIFY').thickness = 0.12
    _rbox(name + '_tail', parent, d, (0.34, 0.1, 0.95), (0.42, 0.56, 1.6), 0.04, rot=(math.radians(-6), math.radians(8), 0))

def hood(name, parent, rgb):
    m = _mat(name + '_m', rgb, 0.85); s = _mat(name + '_s', (0.95, 0.95, 0.95), 0.6)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=1.0)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y > 0.25], context='VERTS')
    o = _obj(name + '_hood', bm, parent, m, loc=(0, -0.42, 2.12), sc=(0.98, 0.5, 0.42)); o.modifiers.new('sol', 'SOLIDIFY').thickness = 0.1
    for sg in (-1, 1): _cyl(name + f'_str{sg}', parent, s, 0.035, 0.6, (sg * 0.2, 0.53, 1.62))

def watch(name, parent, z):
    b = _mat(name + '_b', (0.05, 0.05, 0.06), 0.5); f = _mat(name + '_f', (0.9, 0.9, 0.95), 0.2, 1.0)
    ring(name + '_band', parent, b, 0.36, 0.1, (0, 0, z), sc=(1, 1.05, 1), bev=0.02)
    _rbox(name + '_face', parent, f, (0.2, 0.08, 0.2), (0, 0.39, z), 0.03)

SKINS = {'roblox': (1.0, 0.43, 0.14), 'light': (0.95, 0.55, 0.3), 'tan': (0.62, 0.3, 0.13), 'brown': (0.3, 0.13, 0.05), 'pale': (0.97, 0.82, 0.68)}

class Character:
    """R6-style figure: torso 2x2x1, arms and legs 1x2x1, a lathe head. Pivots: hips at 2, shoulders at 3.5 studs."""
    def __init__(self, name, spec, loc=(0, 0, 0), yaw=0.0, scale=1.0):
        self.name = name; self.spec = spec
        skin = SKINS[spec.get('skin', 'roblox')]
        skin_s = tuple(c ** (1 / 2.2) for c in skin)  # sRGB for painted textures
        self.root = empty(name, loc); self.root.rotation_euler = (0, 0, yaw); self.root.scale = (scale,) * 3
        self.body = body = spec.get('body', globals().get('BODY', 'block'))
        self.torso_p = empty(name + '_torsoP', (0, 0, 2), self.root)
        self.elbows = []; self.knees = []
        if body == 'toon':
            self._build_toon(name, spec, skin, skin_s)
        elif body == 'soft':
            skin_mat = _mat(name + '_skin', skin, 0.55)
            atlas_box(name + '_torso', (2, 1.0, 2), (0, 0, 1), torso_painter(spec, skin_s), self.torso_p, bevel=0.24, taper=(0.86, 0.94), segs=5)
            _cyl(name + '_neckC', self.torso_p, skin_mat, 0.27, 0.4, (0, 0, 2.02))
            if spec.get('pants') in ('jeans', 'slacks') and spec.get('top') not in ('suit', 'police'):
                belt(name + '_belt', self.torso_p, spec.get('belt_rgb', (0.12, 0.07, 0.04)))
        else:
            atlas_box(name + '_torso', (2, 1, 2), (0, 0, 1), torso_painter(spec, skin_s), self.torso_p)
        if body != 'toon': self.arms = []
        for side in ((-1, 1) if body != 'toon' else ()):
            p = empty(name + f'_shoulder{side}', (side * 1.5, 0, 1.5), self.torso_p)
            if body == 'soft':
                atlas_box(name + f'_arm{side}', (0.8, 0.84, 1.62), (-side * 0.08, 0, -0.31), arm_painter(spec, skin_s, side), p,
                          bevel=0.32, taper=(0.86, 0.86), segs=5)
                mitten(name + f'_hand{side}', p, skin_mat, side, -1.3)
                for o in p.children: o.location.x += 0 if o.name.endswith(f'_arm{side}') else -side * 0.08
            else:
                atlas_box(name + f'_arm{side}', (1, 1, 2), (0, 0, -0.5), arm_painter(spec, skin_s, side), p)
            self.arms.append(p)
        if body != 'toon': self.legs = []
        for side in ((-1, 1) if body != 'toon' else ()):
            p = empty(name + f'_hip{side}', (side * 0.5, 0, 2), self.root)
            if body == 'soft':
                atlas_box(name + f'_leg{side}', (0.92, 0.94, 2), (side * 0.02, 0, -1), leg_painter(spec, side), p, bevel=0.26, taper=(0.86, 0.9), segs=5)
                sneaker(name + f'_shoe{side}', p, spec.get('shoes', 'white'), side, spec.get('shoe_accent'))
            else:
                atlas_box(name + f'_leg{side}', (1, 1, 2), (0, 0, -1), leg_painter(spec, side), p)
                shoe(name + f'_shoe{side}', p, spec.get('shoes', 'white'), side)
            self.legs.append(p)
        self.neck = empty(name + '_neck', (0, 0, 2.0), self.torso_p)
        hm, self.pick = head_material(name + '_headmat', skin)
        me = head_mesh(name + '_head'); me.materials.append(hm)
        self.head = bpy.data.objects.new(name + '_head', me); self.head.location = (0, 0, HH / 2 + 0.02); link(self.head, self.neck)
        bv = self.head.modifiers.new('sub', 'SUBSURF'); bv.levels = 1; bv.render_levels = 1
        hp = empty(name + '_hairP', (0, 0, HH / 2 + 0.02), self.neck)
        if spec.get('hair'): build_hair(name + '_hair', spec['hair'], spec.get('hair_rgb', (0.2, 0.08, 0.03)), hp, spec.get('seed', 4))
        self.cap = None
        hat = spec.get('hat')
        if hat:
            self.cap = empty(name + '_capP', (0, 0, HH / 2 + 0.02), self.neck)
            if hat == 'police': police_cap(name + '_cap', self.cap)
            elif hat == 'cap': ball_cap(name + '_cap', self.cap, spec.get('hat_rgb', (0.85, 0.08, 0.08)))
            elif hat == 'beanie': beanie(name + '_cap', self.cap, spec.get('hat_rgb', (0.1, 0.25, 0.75)), spec.get('ears', False))
        if spec.get('cat_ears'):  # a headband with cat ears, sits above any hair style
            ep = empty(name + '_earsP', (0, 0, HH / 2 + 0.02), self.neck); cat_ears(name + '_ears', ep, spec['cat_ears'])
        if spec.get('glasses'):
            gp = empty(name + '_glassP', (0, 0, HH / 2 + 0.02), self.neck); glasses(name + '_glasses', gp, spec.get('glasses_rgb', (0.75, 0.05, 0.08)))
        if spec.get('headphones'):
            hp2 = empty(name + '_phonesP', (0, 0, HH / 2 + 0.02), self.neck); headphones(name + '_phones', hp2, spec['headphones'])
        self.set_face(spec.get('face', 'smile'))

    def _build_toon(self, name, spec, skin, skin_s):
        """Jointed cartoon body: rounded tapered torso, upper arm + forearm with an elbow, thigh + shin with a knee,
        mitten hands, sneakers, 3D collar / sleeve hems / cuffs / belt, optional backpack, scarf, hood, watch."""
        T = self.torso_p; skin_mat = _mat(name + '_skin', skin, 0.55)
        top_c = _lin(_avg_rgb(spec['top_fab'])); pants_c = _lin(_avg_rgb(spec['pants_fab']))
        cloth = _mat(name + '_cloth', top_c, 0.8); pants = _mat(name + '_pants', pants_c, 0.8)
        atlas_box(name + '_torso', (2, 1.0, 2), (0, 0, 1), torso_painter(spec, skin_s), T, bevel=0.3, taper=(0.84, 0.92), segs=6)
        _cyl(name + '_neckC', T, skin_mat, 0.27, 0.4, (0, 0, 2.02))
        kind = spec['top']; sleeve = 'none' if kind == 'tank' else spec.get('sleeve', 'short')
        if kind in ('shirt', 'police'):
            for sg in (-1, 1):
                _rbox(name + f'_collar{sg}', T, cloth, (0.5, 0.36, 0.05), (sg * 0.34, 0.3, 2.0), 0.025,
                      rot=(math.radians(-12), math.radians(-sg * 10), math.radians(-sg * 18)), segs=2)
        if kind in ('tee', 'sweater'):
            ring(name + '_neckrib', T, _mat(name + '_rib', _lin(spec.get('rib', tuple(min(1, c ** (1 / 2.2) * 0.85) for c in top_c))), 0.8),
                 0.33, 0.1, (0, 0.06, 1.98), sc=(1.1, 1.0, 1))
        if spec.get('pants') in ('jeans', 'slacks') and kind in ('shirt', 'tee', 'tank') and not spec.get('hood'):
            belt(name + '_belt', T, spec.get('belt_rgb', (0.12, 0.07, 0.04)))
        if kind == 'police':
            belt(name + '_belt', T, (0.03, 0.03, 0.035))
        if spec.get('hood'): hood(name + '_hood', T, top_c)
        if spec.get('scarf'): scarf(name + '_scarf', T, spec['scarf'])
        if spec.get('backpack'): backpack(name + '_bag', T, spec['backpack'])
        # arms: shoulder -> upper arm (0.88) -> elbow -> forearm (0.62) -> mitten
        UA, FA = 0.88, 0.62; AH = UA + FA
        self.arms = []
        for side in (-1, 1):
            p = empty(name + f'_shoulder{side}', (side * 1.5, 0, 1.5), T)
            ap = arm_painter(spec, skin_s, side); x0 = -side * 0.08
            atlas_box(name + f'_arm{side}', (0.82, 0.86, UA + 0.12), (x0, 0, 0.5 - (UA + 0.12) / 2), seg_painter(ap, AH, FA - 0.12, AH), p, bevel=0.3, taper=(0.94, 0.94), segs=5)
            e = empty(name + f'_elbow{side}', (x0, 0, 0.5 - UA + 0.02), p)
            joint_mat = cloth if sleeve == 'long' else skin_mat
            _ell(name + f'_elbowJ{side}', e, joint_mat, (0, 0, 0), (0.35, 0.37, 0.24))
            atlas_box(name + f'_fore{side}', (0.76, 0.8, FA + 0.08), (0, 0, -FA / 2 + 0.06), seg_painter(ap, AH, 0, FA + 0.08), e, bevel=0.28, taper=(0.9, 0.9), segs=5)
            mitten(name + f'_hand{side}', e, skin_mat, side, -FA - 0.2)
            if sleeve == 'short':
                ring(name + f'_hem{side}', p, cloth, 0.47, 0.16, (x0, 0, 0.5 - 0.75 + 0.06), sc=(1.0, 1.04, 1))
            if sleeve == 'long':
                ring(name + f'_cuff{side}', e, cloth, 0.41, 0.14, (0, 0, -FA + 0.2), sc=(1.0, 1.04, 1))
                if side < 0 and spec.get('watch'): watch(name + '_watch', e, -FA + 0.02)
            elif side < 0 and spec.get('watch'): watch(name + '_watch', e, -FA + 0.1)
            self.arms.append(p); self.elbows.append(e)
        # legs: hip -> thigh (1.0) -> knee -> shin (1.0, the shoe hangs below)
        self.legs = []
        lp_kind = spec.get('pants')
        for side in (-1, 1):
            p = empty(name + f'_hip{side}', (side * 0.5, 0, 2), self.root)
            lp = leg_painter(spec, side)
            atlas_box(name + f'_leg{side}', (0.94, 0.96, 1.12), (side * 0.02, 0, -0.56), seg_painter(lp, 2.0, 0.88, 2.0), p, bevel=0.22, taper=(0.95, 0.96), segs=5)
            k = empty(name + f'_knee{side}', (side * 0.02, 0, -1.0), p)
            _ell(name + f'_kneeJ{side}', k, pants, (0, 0.0, 0), (0.37, 0.39, 0.2))
            atlas_box(name + f'_shin{side}', (0.9, 0.92, 1.1), (0, 0, -0.45), seg_painter(lp, 2.0, 0.0, 1.1), k, bevel=0.22, taper=(0.92, 0.94), segs=5)
            foot = empty(name + f'_foot{side}', (0, 0, 1.0), k)
            sneaker(name + f'_shoe{side}', foot, spec.get('shoes', 'white'), side, spec.get('shoe_accent'))
            if lp_kind == 'jeans' and spec.get('rolled', True):
                ring(name + f'_roll{side}', k, _mat(name + f'_rollm{side}', tuple(min(1, c * 1.35) for c in pants_c), 0.85), 0.47, 0.17, (0, 0, -0.62), sc=(1, 1.03, 1))
            self.legs.append(p); self.knees.append(k)

    def set_face(self, kind):
        self.pick.outputs[0].default_value = FACE_KINDS.index(kind)

    def pose(self, arms=((0, 0), (0, 0)), legs=(0, 0), head=(0, 0), lean=0.0, elbows=None, knees=None):
        """arms: (forward, outward) per arm in radians, left arm first; head: (pitch, yaw).
        Toon bodies also bend: elbows/knees in radians (> 0 bends the forearm forward / the shin back);
        left out, they follow the pose (a relaxed bend, more when an arm is raised; knees bend on the back swing)."""
        for p, side, (fwd, out) in zip(self.arms, (-1, 1), arms): p.rotation_euler = (fwd, -out * side, 0)
        for p, a in zip(self.legs, legs): p.rotation_euler = (a, 0, 0)
        if self.elbows:
            if elbows is None: elbows = tuple(0.15 + 0.5 * max(0.0, math.sin(min(max(f, 0.0), math.pi))) * (1.0 if f < 1.9 else 0.5) for f, o in arms)
            for e, b in zip(self.elbows, elbows): e.rotation_euler = (b, 0, 0)
        if self.knees:
            if knees is None: knees = tuple(0.04 + 0.9 * max(0.0, -a) for a in legs)
            for k, b in zip(self.knees, knees): k.rotation_euler = (-b, 0, 0)
        self.neck.rotation_euler = (-head[0], 0, head[1])  # pitch > 0 looks down (fixed 29.11.2026: it used to look up)
        self.torso_p.rotation_euler = (lean, 0, 0)
