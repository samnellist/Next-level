"""Fact visuals: turn a number into a picture people understand in half a second.

Every function takes k (0..1 animation progress) so things count up / fill / swing in.
Pair with vs2.img()/draw_img() to put the AI cut-outs on the scales, bars and charts."""
import math, random
import skia
from toon import *

INK_ = '#0b0e1f'


def readout(c, txt, x, y, size=64, fill='#ffd400', tc=INK_):
    label_pill(c, txt, x, y, size, fill, tc)


def weigh_scale(c, x, y, value, vmax, unit='KG', k=1.0, w=360, colr='#e9eef7'):
    """platform scale. Returns the platform-top y so the caller can stand a cut-out on it."""
    k = ease_out(clamp(k)); v = value * k
    rrect(c, x - w / 2, y - 40, w, 40, 14, '#c9cfdc', lw=6, cel=False)          # platform
    rrect(c, x - w * 0.42, y, w * 0.84, 150, 24, colr, lw=6, cel=False)         # body
    cx, cy, r = x, y + 78, 62
    circle(c, cx, cy, r, '#ffffff', lw=5, cel=False)
    for i in range(9):
        a = math.radians(200 + i * 17.5)
        line(c, [(cx + math.cos(a) * r * 0.75, cy + math.sin(a) * r * 0.75), (cx + math.cos(a) * r * 0.9, cy + math.sin(a) * r * 0.9)], 4)
    a = math.radians(200 + 140 * clamp(v / vmax) + 4 * math.sin(k * 30) * (1 - k))
    line(c, [(cx, cy), (cx + math.cos(a) * r * 0.8, cy + math.sin(a) * r * 0.8)], 7, '#ff3b3b')
    readout(c, f'{v:,.0f} {unit}', x, y + 210, 60)
    return y - 40


def gauge(c, x, y, r, value, vmax, label='', unit='', k=1.0, colr='#ff3b3b'):
    """semicircle power meter with a swinging needle and digital readout"""
    k = ease_out(clamp(k)); v = value * k
    c.drawArc(skia.Rect(x - r, y - r, x + r, y + r), 180, 180, True, paint('#1b2040'))
    for i, cc in enumerate(['#06d6a0', '#ffd400', '#ff8a3c', '#ff3b3b']):
        p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=r * 0.16, Color=col(cc))
        c.drawArc(skia.Rect(x - r * 0.82, y - r * 0.82, x + r * 0.82, y + r * 0.82), 180 + i * 45, 45, False, p)
    c.drawArc(skia.Rect(x - r, y - r, x + r, y + r), 180, 180, True, paint('#ffffff', stroke=6))
    a = math.radians(180 + 180 * clamp(v / vmax))
    line(c, [(x, y), (x + math.cos(a) * r * 0.78, y + math.sin(a) * r * 0.78)], 10, '#ffffff')
    circle(c, x, y, r * 0.09, '#ffffff', lw=4, cel=False)
    if label: text(c, label, x, y + r * 0.42, max(34, int(r * 0.22)), '#ffffff')
    readout(c, f'{v:,.0f}{unit}', x, y - r - 50, max(44, int(r * 0.3)))


def power_bars(c, items, x, base, k=1.0, h=620, bw=210, gap=90):
    """vertical bars; items = [(label, value, colour, image_or_None)]. Images ride on top of the bars."""
    from vs2 import draw_img
    m = max(v for _, v, _, _ in items) or 1; n = len(items)
    for i, (lab, v, colr, im) in enumerate(items):
        bx = x + (i - (n - 1) / 2) * (bw + gap)
        hh = h * v / m * ease_out(clamp(k - i * 0.12))
        rrect(c, bx - bw / 2, base - hh, bw, max(hh, 6), 26, colr, lw=6)
        text(c, lab, bx, base + 60, 50, '#ffffff')
        if im is not None: draw_img(c, im, bx, base - hh - 6, bw * 1.15, 230, 1.0)


def icon_grid(c, im, n, x0, y0, w, h, k=1.0, cols=None):
    """fill an area with n copies of an image, popping in one by one (e.g. '35 gorillas')"""
    from vs2 import draw_img
    cols = cols or max(1, int(round(math.sqrt(n * w / h))))
    rows = math.ceil(n / cols); cw, ch = w / cols, h / rows
    shown = int(n * ease(clamp(k)))
    for i in range(shown):
        cx = x0 + (i % cols + 0.5) * cw; cy = y0 + (i // cols + 1) * ch
        pop = back(clamp((k * n - i) / 2.0)) if k < 1 else 1.0
        draw_img(c, im, cx, cy, cw * 0.95, ch * 0.95, max(0.01, pop))
    return shown


def human_silhouette(c, x, base, height_px, colr='#1b1d24'):
    s = height_px / 1.75
    circle(c, x, base - s * 1.62, s * 0.12, colr, ink=False, cel=False)
    rrect(c, x - s * 0.17, base - s * 1.48, s * 0.34, s * 0.62, s * 0.1, colr, ink=False, cel=False)
    for dx in (-0.09, 0.09): rrect(c, x + dx * s - s * 0.06, base - s * 0.88, s * 0.12, s * 0.88, s * 0.05, colr, ink=False, cel=False)
    for dx in (-0.24, 0.24): rrect(c, x + dx * s - s * 0.05, base - s * 1.45, s * 0.1, s * 0.6, s * 0.05, colr, ink=False, cel=False)


def size_chart(c, items, base, px_per_m, k=1.0, x0=140, human=True, max_m=None):
    """metre grid with a person for scale; items = [(image, length_m, x_centre)] drawn to true scale"""
    from vs2 import draw_img
    max_m = max_m or max(m for _, m, _ in items) * 1.1
    for m in range(0, int(max_m) + 1):
        y = base - m * px_per_m
        line(c, [(x0 - 40, y), (W - 40, y)], 3, '#ffffff', 0.35)
        text(c, f'{m} m', x0 - 70, y + 14, 34, '#ffffff', a=0.8)
    if human: human_silhouette(c, x0 + 40, base, 1.75 * px_per_m)
    for i, (im, m, x) in enumerate(items):
        kk = ease_out(clamp(k * len(items) - i))
        if kk > 0: draw_img(c, im, x, base, m * px_per_m * 2.2, m * px_per_m * kk, 1.0)


def versus_numbers(c, lv, rv, y, k=1.0, lcol='#2f7bff', rcol='#ff3b3b', size=110):
    """two big numbers counting up either side of the screen"""
    k = ease_out(clamp(k))
    big_number(c, lv(k) if callable(lv) else lv, W * 0.27, y, size, lcol)
    big_number(c, rv(k) if callable(rv) else rv, W * 0.73, y, size, rcol)
