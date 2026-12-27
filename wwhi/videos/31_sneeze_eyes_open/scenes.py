"""WWHI 31: sneezing with eyes open. Myth that eyes pop out is false; the eye-closing is an involuntary reflex and some people can keep them open; one hypothesis is protecting the eyes from expelled germs. MIT (Bourouiba, 2020): a sneeze gas cloud can carry droplets up to ~7-8 m."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]

def build(ctx):
    T = ctx.T; END = ctx.total
    t2 = T('False', 1); t3 = T('A sneeze doesnt'); t4 = T('Shutting them'); t5 = T('and some people'); t6 = T('Scientists'); t7 = T('Handy'); t8 = T('Now try')

    def s_hook(c, lt, t):
        vgrad(c, '#bff1ff', '#eafcff')
        k = clamp((lt % 1.8) / 0.5)
        draw_max(c, 320, 1450, 1.0, 'shocked', t, expr='wow' if k < 1 else 'shocked', talk=False)
        if k > 0: sneeze_cloud(c, 380, 900, k, t)
        label_pill(c, 'ACHOO!', 760, 500, 90, '#ffd400') if k > 0.3 else None

    def s_pop(c, lt, t):
        vgrad(c, '#ffd6e8', '#fff2f8')
        k = abs(math.sin(t * 4))
        for sx in (-1, 1):
            x = W / 2 + sx * (170 + 120 * k)
            line(c, [(W / 2 + sx * 120, 900), (x, 900)], 8, '#8d99ae')
            big_eye(c, x, 900, 140, t)
    def s_myth(c, lt, t):
        s_pop(c, lt, 0)
        with at(c, W / 2, 900, rot=-12, s=back(clamp(lt / 0.3))): rrect(c, -260, -90, 520, 180, 20, '#ff5964', lw=8); text(c, 'MYTH', 0, 30, 120, '#ffffff')
    def s_push(c, lt, t):
        vgrad(c, '#e8f4ff', '#cfe6ff'); draw_max(c, W / 2, 1450, 1.0, 'stand', t, talk=False)
        k = clamp(lt / 1.2); line(c, [(W / 2, 1150), (W / 2, lerp(1150, 990, k)), (W / 2 + 60 * k, lerp(1150, 975, k))], 14, '#06d6a0')
        label_pill(c, 'AIR: CHEST → NOSE', W / 2, 400, 56, '#06d6a0', '#ffffff')
    def s_reflex(c, lt, t):
        vgrad(c, '#ffe3d0', '#f0b898'); lid = abs(math.sin(t * 3)) ** 8
        big_eye(c, W / 2, 820, 380, t, lid=lid); label_pill(c, 'REFLEX', W / 2, 1320, 64, '#ffd400')
    def s_some(c, lt, t):
        vgrad(c, '#bff1ff', '#eafcff'); draw_max(c, W / 2, 1450, 1.0, 'cheer', t, expr='wow')
    def s_germs(c, lt, t):
        vgrad(c, '#ffe3d0', '#f0b898'); big_eye(c, W / 2, 820, 380, t, lid=0.85)
        for i in range(5):
            a = i * 1.25; r_ = 420 + 60 * math.sin(t * 3 + i)
            germ(c, W / 2 + math.cos(a) * r_, 820 + math.sin(a) * r_ * 0.7, 0.9, t)
    def s_8m(c, lt, t):
        vgrad(c, '#bff1ff', '#eafcff'); ground(c, 1500, '#cfd8e3')
        draw_max(c, 160, 1500, 0.6, 'shocked', t, talk=False)
        k = ease_out(clamp(lt / 1.6)); sneeze_cloud(c, 200, 1180, k, t, reach=1.0)
        tape_measure(c, 200, 1620, 1000, '8 METRES', k)

    def s_quiz(c, lt, t):
        s_pop(c, lt, t)
        label_pill(c, 'TRUE', 270, 1180, 80, '#06d6a0', '#ffffff'); label_pill(c, 'FALSE', 810, 1180, 80, '#ff5964', '#ffffff')
        text(c, '?', W / 2, 640, 200, '#ffd400', lw=14)

    S = [(0.0, t2, s_quiz), (t2, t3, s_myth), (t3, t4, s_push), (t4, t5, s_reflex), (t5, t6, s_some), (t6, t7, s_germs), (t7, t8, s_8m), (t8, END, s_hook)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boing", "t": 0.2}, {"kind": "fail", "t": T('False', 1)}, {"kind": "flyby", "t": T('Handy') + 0.4}, {"kind": "boom", "t": T('Now try') + 2.0}]
