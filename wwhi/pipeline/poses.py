"""OpenPose skeletons for pose-controlled shots (zimg.py "pose": name). 768x1344 portrait frame.
Keypoints (COCO-18): 0 nose 1 neck 2 Rsho 3 Relb 4 Rwri 5 Lsho 6 Lelb 7 Lwri 8 Rhip 9 Rkne 10 Rank 11 Lhip 12 Lkne 13 Lank
14 Reye 15 Leye 16 Rear 17 Lear. None = not visible."""
import math
from PIL import Image, ImageDraw

LIMBS = [(1, 2), (1, 5), (2, 3), (3, 4), (5, 6), (6, 7), (1, 8), (8, 9), (9, 10), (1, 11), (11, 12), (12, 13), (1, 0), (0, 14),
         (14, 16), (0, 15), (15, 17)]
COL = [(255, 0, 0), (255, 85, 0), (255, 170, 0), (255, 255, 0), (170, 255, 0), (85, 255, 0), (0, 255, 0), (0, 255, 85),
       (0, 255, 170), (0, 255, 255), (0, 170, 255), (0, 85, 255), (0, 0, 255), (85, 0, 255), (170, 0, 255), (255, 0, 255),
       (255, 0, 170), (255, 0, 85)]


def side(sh, el, wr, hip, kn, an, head, d=14):
    """side-view body facing left: near (right) limbs at the given points, far (left) limbs offset by d px"""
    o = lambda p: (p[0] + d, p[1] - d * 0.4)
    nose = (head[0] - 34, head[1] + 6)
    return [nose, (sh[0] + 8, sh[1] - 14), sh, el, wr, o(sh), o(el), o(wr), hip, kn, an, o(hip), o(kn), o(an),
            (head[0] - 22, head[1] - 10), None, (head[0] + 6, head[1] - 6), None]


POSES = {
    # top of a push-up: arms straight under the shoulders, body one straight line shoulder->heel
    'pushup_top': side(sh=(240, 800), el=(244, 900), wr=(246, 1000), hip=(470, 868), kn=(590, 905), an=(700, 938), head=(190, 770)),
    # bottom of a push-up: chest near the floor, elbows bent back, body still straight
    'pushup_down': side(sh=(240, 925), el=(318, 950), wr=(250, 1000), hip=(470, 955), kn=(590, 970), an=(700, 985), head=(185, 905)),
}


def draw(name, w=768, h=1344, sw=9):
    k = POSES[name]; im = Image.new('RGB', (w, h), 'black'); d = ImageDraw.Draw(im, 'RGBA')
    for i, (a, b) in enumerate(LIMBS):
        if k[a] is None or k[b] is None: continue
        (x1, y1), (x2, y2) = k[a], k[b]
        L = math.hypot(x2 - x1, y2 - y1); ang = math.atan2(y2 - y1, x2 - x1)
        pts = []
        for t in range(0, 360, 15):   # ellipse along the limb, like OpenPose's renderer
            u = math.radians(t); ex, ey = L / 2 * math.cos(u), sw * math.sin(u)
            pts.append(((x1 + x2) / 2 + ex * math.cos(ang) - ey * math.sin(ang), (y1 + y2) / 2 + ex * math.sin(ang) + ey * math.cos(ang)))
        d.polygon(pts, fill=tuple(int(c * 0.6) for c in COL[i]) + (255,))
    for i, p in enumerate(k):
        if p is not None: d.ellipse([p[0] - sw * 0.9, p[1] - sw * 0.9, p[0] + sw * 0.9, p[1] + sw * 0.9], fill=COL[i])
    return im


if __name__ == '__main__':
    import sys
    for n in POSES: draw(n).save(f'{sys.argv[1] if len(sys.argv) > 1 else "."}/pose_{n}.png')
