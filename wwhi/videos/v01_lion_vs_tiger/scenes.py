"""HH 01: lion vs tiger. Male tigers (esp. Amur/Bengal) up to ~300 kg; male African lions usually 150-250 kg. Tigers are longer and solitary hunters; lions live and fight in prides; the mane may protect the neck in fights (hypothesis). Most big-cat experts favour the tiger one-on-one."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def countdown(c, lt, x=W / 2, y=1680):
    n = 3 - int(lt / 0.45)
    if n > 0: big_number(c, str(n), x, y, 200, "#ffffff", s_=1 + 0.3 * (1 - (lt % 0.45) / 0.45))
    else: label_pill(c, "PICK!", x, y - 60, 100, "#ffd400")


def stats_bg(c): vgrad(c, "#141a3a", "#070a1c")

def build(ctx):
    T = ctx.T; END = ctx.total
    t1 = T('Pick one'); t2 = T('The tiger is bigger'); t3 = T('The tiger is longer'); t4 = T('The lion has'); t5 = T('One on one'); t6 = T('But lions'); t7 = T('Did you')

    def face_off(c, lt, t, crown=None):
        vs_split(c, t, '#c98b2a', '#e8641e')
        big_cat(c, 230, 1180, 0.85, 'lion', t, speed=0); big_cat(c, 850, 1180, 0.85, 'tiger', t, speed=0, flip=True)
        name_tag(c, 'LION', 250, 450, '#8a5a1a'); name_tag(c, 'TIGER', 830, 450, '#b5480f')
        vs_badge(c, W / 2, 760, 0.9, t)
        if crown: winner(c, 810 if crown == 'R' else 270, 700, 1.0, lt)

    def s_hook(c, lt, t): face_off(c, lt, t)
    def s_pick(c, lt, t): face_off(c, lt, t); countdown(c, lt)
    def s_weight(c, lt, t):
        stats_bg(c); big_cat(c, 250, 1250, 0.75, 'lion', t); big_cat(c, 830, 1250, 0.85, 'tiger', t, flip=True)
        stat_bar(c, 650, 'WEIGHT', 250, 300, clamp(lt / 1.0), '250 kg', '300 kg', '#c98b2a', '#e8641e')
    def s_long(c, lt, t):
        stats_bg(c); stat_bar(c, 700, 'LENGTH', 2.5, 3.0, clamp(lt / 0.8), '2.5 m', '3 m', '#c98b2a', '#e8641e')
        big_cat(c, 810, 1300, 0.9, 'tiger', t, speed=1.0, flip=True); label_pill(c, 'HUNTS ALONE', 810, 1450, 54, '#e8641e', '#ffffff')
    def s_mane(c, lt, t):
        vgrad(c, '#e9c27a', '#c98b2a'); big_cat(c, 540, 1250, 1.5, 'lion', t)
        label_pill(c, 'MANE = ARMOUR?', W / 2, 450, 70, '#ffd400')
    def s_verdict(c, lt, t): face_off(c, lt, t, crown='R')
    def s_pride(c, lt, t):
        vgrad(c, '#e9c27a', '#c98b2a')
        for i in range(4): big_cat(c, 160 + i * 250, 1150 + (i % 2) * 80, 0.55, 'lion', t + i, speed=0)
        big_cat(c, 820, 1500, 0.7, 'tiger', t, flip=True); text(c, '?!', 820, 1250, 120, '#ffffff', lw=12)
        label_pill(c, 'LIONS NEVER FIGHT ALONE', W / 2, 430, 54, '#ffd400')

    S = [(0.0, t1, s_hook), (t1, t2, s_pick), (t2, t3, s_weight), (t3, t4, s_long), (t4, t5, s_mane), (t5, t6, s_verdict), (t6, t7, s_pride), (t7, END, s_hook)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "impact", "t": 0.1}, {"kind": "pop", "t": T('Pick one')}, {"kind": "pop", "t": T('Pick one') + 0.45}, {"kind": "pop", "t": T('Pick one') + 0.9},
            {"kind": "whoosh", "t": T('The tiger is bigger')}, {"kind": "reveal", "t": T('One on one') + 0.5}, {"kind": "boom", "t": T('But lions')}]
