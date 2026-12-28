"""HH 07: Premier League midfielders typically run ~11-13 km per match; NFL players usually under ~2 km per game (receivers ~1.25 miles); WSJ (2010) counted ~11 minutes of live action in an average NFL broadcast."""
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
    t1 = T('Who runs'); t2 = T('Pick one'); t3 = T('A Premier'); t4 = T('An NFL player'); t5 = T('Thats because'); t6 = T('The rest'); t7 = T('But NFL'); t8 = T('Did you')

    def face_off(c, lt, t, crown=None):
        vs_split(c, t, '#06a05a', '#16407a')
        player(c, 250, 1250, 4.2, seed=2, kit='#ef233c', t=t, run=False); football(c, 380, 1240, 40)
        nfl_player(c, 830, 1250, 4.2, t, run=False)
        name_tag(c, 'FOOTBALLER', 250, 450, '#06733f'); name_tag(c, 'NFL', 830, 450, '#0b2a55')
        vs_badge(c, W / 2, 700, 0.85, t)
        if crown: winner(c, 270 if crown == 'L' else 810, 700, 1.0, lt, 'RUNS MORE')

    def s_hook(c, lt, t): face_off(c, lt, t)
    def s_pick(c, lt, t): face_off(c, lt, t); countdown(c, lt)
    def s_km(c, lt, t):
        pitch(c, 700, 0.0, t); speed_lines(c, t, 14, '#ffffff', 0.35, 900, 1500, speed=2200)
        player(c, W / 2, 1450, 3.2, seed=2, kit='#ef233c', t=t); big_number(c, f'{11 + 2 * ease(clamp(lt / 2))  :.0f} KM', W / 2, 470, 150, '#ffd400')
    def s_nfl(c, lt, t):
        vgrad(c, '#6cc04a', '#4f9a35')
        for i in range(7): line(c, [(0, 600 + i * 180), (W, 600 + i * 180)], 6, '#ffffff', 0.8)
        nfl_player(c, W / 2, 1450, 3.2, t, run=False); big_number(c, '< 2 KM', W / 2, 470, 150, '#ffd400')
    def s_11(c, lt, t):
        stats_bg(c); p = skia.Path(); p.addArc(skia.Rect(W / 2 - 300, 560, W / 2 + 300, 1160), -90, 360 * 11 / 190 * ease(clamp(lt / 1.2))); p.lineTo(W / 2, 860); p.close()
        c.drawCircle(W / 2, 860, 300, paint('#3a3f63')); c.drawPath(p, paint('#ffd400')); c.drawCircle(W / 2, 860, 300, paint(INK, stroke=8))
        big_number(c, '11 MIN', W / 2, 1300, 130, '#ffd400'); text(c, 'OF ACTION', W / 2, 1420, 56, '#ffffff')
    def s_rest(c, lt, t):
        vgrad(c, '#16407a', '#0b2a55'); tv(c, W / 2, 900, 1.6, 'ADVERT')
        for i, w in enumerate(['HUDDLE', 'ADVERT', 'REPLAY']):
            if lt > i * 0.35: label_pill(c, w, 250 + i * 290, 1350, 54, ['#ffd400', '#ff5964', '#06d6a0'][i])
    def s_hit(c, lt, t):
        vgrad(c, '#6cc04a', '#4f9a35'); k = clamp(lt / 0.6)
        nfl_player(c, lerp(200, 480, k), 1450, 3.0, t); nfl_player(c, lerp(880, 600, k), 1450, 3.0, t, seed=6)
        if k >= 1: burst(c, 540, 1100, 80, 380, 16, '#ffd400', 0.9, width=12); label_pill(c, 'WAY HARDER', W / 2, 430, 80, '#ff5964', '#ffffff')

    S = [(0.0, t2, s_hook), (t2, t3, s_pick), (t3, t4, s_km), (t4, t5, s_nfl), (t5, t6, s_11), (t6, t7, s_rest), (t7, t8, s_hit), (t8, END, lambda c, lt, t: face_off(c, lt, t, 'L'))]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "whistle", "t": 0.1}, {"kind": "pop", "t": T('Pick one')}, {"kind": "pop", "t": T('Pick one') + 0.45}, {"kind": "pop", "t": T('Pick one') + 0.9},
            {"kind": "reveal", "t": T('A Premier') + 1.0}, {"kind": "fail", "t": T('An NFL player') + 1.5}, {"kind": "impact", "t": T('Thats because') + 1.0}, {"kind": "bang", "t": T('But NFL') + 0.6}]
