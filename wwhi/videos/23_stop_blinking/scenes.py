"""WWHI 23: Stop blinking. People blink ~15-20 times a minute; each blink ~0.1-0.4 s, so eyes are shut for up to ~10% of
waking time. Tear film break-up typically starts within ~10 s without blinking; prolonged exposure dries the cornea,
causing irritation, abrasions, infection and ulcers (exposure keratopathy)."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def build(ctx):
    T = ctx.T
    t_q = T('What would happen'); t_15 = T('You blink about'); t_10p = T('so your eyes'); t_stop = T('Stop, and within'); t_sting = T('They sting')
    t_hours = T('After hours'); t_germs = T('Germs get in'); t_ulc = T('and you risk'); t_wipes = T('Blinking wipes'); t_follow = T('Follow for'); t_honest = T('So be honest'); END = ctx.total

    def eyebg(c): rgrad(c, W / 2, 800, 1200, '#ffe3d0', '#f0b898')

    def s_hook(c, lt, t):
        eyebg(c)
        big_eye(c, W / 2, 820, 400, t, look=(math.sin(t), 0))
        stopwatch(c, 860, 330, 110, f'{lt:.1f}s', hand=lt / 10)

    def s_q(c, lt, t):
        vgrad(c, '#ffd6e8', '#fff2f8')
        draw_max(c, W / 2, 1400, 0.95, 'shocked', t, blink=False)

    def s_15(c, lt, t):
        eyebg(c)
        lid = max(0.0, math.sin((t % 0.8) / 0.8 * math.pi * 6)) if (t % 0.8) < 0.17 else 0.0
        big_eye(c, W / 2, 780, 380, t, lid=lid)
        label_pill(c, '15 A MINUTE', W / 2, 1260, 60, '#ffd400')

    def s_10p(c, lt, t):
        vgrad(c, '#3a2f6b', '#1a1440')
        p = skia.Path(); p.addArc(skia.Rect(W / 2 - 280, 520, W / 2 + 280, 1080), -90, 36); p.lineTo(W / 2, 800); p.close()
        c.drawCircle(W / 2, 800, 280, paint('#ffd166')); c.drawPath(p, paint('#24305e')); c.drawCircle(W / 2, 800, 280, paint(INK, stroke=8))
        big_number(c, '10%', W / 2, 1220, 120, '#ffffff'); text(c, 'EYES SHUT', W / 2, 1340, 56, '#ffd400')

    def s_stop(c, lt, t):
        eyebg(c)
        k = clamp(lt / 3.5)
        big_eye(c, W / 2, 780, 380, t, red=k * 0.3, dry=k * 0.4)
        stopwatch(c, 860, 330, 120, f'{int(10 * k)}s', hand=k)

    def s_sting(c, lt, t):
        rgrad(c, W / 2, 800, 1200, '#ffd0c8', '#e88a80')
        big_eye(c, W / 2, 800, 400, t, red=0.6 + 0.4 * clamp(lt / 1.5), dry=0.5)
        for i in range(3):
            if int(t * 5 + i) % 2: bolt_icon(c, 200 + i * 340, 460, 0.5)

    def s_hours(c, lt, t):
        vgrad(c, '#e8c9a0', '#c99a6a')
        big_eye(c, W / 2, 800, 400, t, red=1.0, dry=1.0)
        label_pill(c, 'DRIES OUT', W / 2, 1300, 64, '#ff5964', '#ffffff')

    def s_germs(c, lt, t):
        rgrad(c, W / 2, 800, 1200, '#ffd0c8', '#e88a80')
        big_eye(c, W / 2, 800, 400, t, red=1.0, dry=0.8)
        for i in range(5):
            k = clamp(lt * 1.2 - i * 0.15)
            a = i * 1.25; r_ = lerp(560, 240, k)
            germ(c, W / 2 + math.cos(a) * r_, 800 + math.sin(a) * r_ * 0.7, 0.9, t)

    def s_ulc(c, lt, t):
        vgrad(c, '#5a1f3a', '#2b0f1f')
        big_eye(c, W / 2, 800, 400, t, red=1.0, dry=1.0)
        warn(c, W / 2, 1330, 0.9)

    def s_wipes(c, lt, t):
        vgrad(c, '#bff1ff', '#eafcff')
        lid = abs(math.sin(t * 2.2)) ** 6
        big_eye(c, W / 2, 800, 400, t, lid=lid)
        label_pill(c, 'WIPE • WET • PROTECT', W / 2, 1300, 52, '#06d6a0', '#ffffff')

    def s_honest(c, lt, t):
        vgrad(c, '#ffd6e8', '#fff2f8')
        draw_max(c, W / 2, 1400, 0.95, 'think', t)
        text(c, '?', 800, 560, 220, '#ff5964', lw=16)

    S = [(0.0, t_q, s_hook), (t_q, t_15, s_q), (t_15, t_10p, s_15), (t_10p, t_stop, s_10p), (t_stop, t_sting, s_stop), (t_sting, t_hours, s_sting),
         (t_hours, t_germs, s_hours), (t_germs, t_ulc, s_germs), (t_ulc, t_wipes, s_ulc), (t_wipes, t_follow, s_wipes), (t_follow, END, s_honest)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "reveal", "t": 0.1}, {"kind": "impact", "t": T('so your eyes') + 1.0}, {"kind": "fail", "t": T('They sting')},
            {"kind": "boom", "t": T('Germs get in')}, {"kind": "sparkle", "t": T('Blinking wipes')}]
