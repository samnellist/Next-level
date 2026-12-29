"""Recolour pink/magenta clothing to the channel's true red, leaving skin, lips and backgrounds alone.
  python wwhi/pipeline/fix_red.py in.png [out.png]"""
import sys
import numpy as np
from PIL import Image


def fix(path, out=None):
    im = Image.open(path).convert('RGB'); hsv = np.asarray(im.convert('HSV')).astype(np.int16)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]          # PIL hue 0..255
    lo, hi = int(290 / 360 * 255), int(348 / 360 * 255)      # magenta -> raspberry
    m = (h >= lo) & (h <= hi) & (s > 70) & (v > 40)
    target = int(357 / 360 * 255)
    h2 = np.where(m, target, h); s2 = np.where(m, np.minimum(255, s + 25), s)
    out_im = Image.fromarray(np.stack([h2, s2, v], -1).astype(np.uint8), 'HSV').convert('RGB')
    out_im.save(out or path)
    return m.mean()


if __name__ == '__main__':
    print(f'{fix(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None):.1%} of pixels recoloured')
