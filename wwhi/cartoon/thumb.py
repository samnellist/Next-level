"""Custom thumbnail: one strong frame + huge 2-line text.
  python thumb.py <video_key> <time> "LINE ONE" "LINE TWO"   -> out/<name>_thumb.png (1080x1920)"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import render
from config import OUT, FONTS, W, H

key, t = sys.argv[1], float(sys.argv[2]); lines = sys.argv[3:]
cfg, words, d, shots, ctx = render.load(key, True)
import max2d; max2d.TALK = render.talk_env(d)
img = render.draw(shots, t, True).convert('RGBA')
f = ImageFont.truetype(os.path.join(FONTS, 'Anton-Regular.ttf'), 190)
lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
y = 300
for i, ln in enumerate(lines):
    size = 190
    while f.getlength(ln.upper()) > W - 80 and size > 90:
        size -= 10; f = ImageFont.truetype(os.path.join(FONTS, 'Anton-Regular.ttf'), size)
    dr.text((W / 2, y), ln.upper(), font=f, fill=(255, 212, 0) if i == 0 else (255, 255, 255), anchor='mm', stroke_width=14, stroke_fill=(0, 0, 0))
    y += size * 1.05
    f = ImageFont.truetype(os.path.join(FONTS, 'Anton-Regular.ttf'), 190)
sh = lay.filter(ImageFilter.GaussianBlur(10)); import numpy as np
a = np.array(sh); a[..., :3] = 0; a[..., 3] = (a[..., 3] * 0.6).astype('uint8')
img = Image.alpha_composite(img, Image.fromarray(a)); img = Image.alpha_composite(img, lay)
out = os.path.join(OUT, cfg['name'] + '_thumb.png'); img.convert('RGB').save(out); print(out)
