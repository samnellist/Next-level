"""HH 06: hypercar top speeds >480 km/h (Bugatti Chiron Super Sport 300+: 490 km/h, 2019); F1 top speeds ~350-370 km/h; F1 cornering up to ~5-6 g lateral thanks to downforce, so F1 cars lap far faster."""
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
    t1 = T('Which is'); t2 = T('Pick one'); t3 = T('On a straight'); t4 = T('Some have'); t5 = T('An F1 car tops'); t6 = T('But put'); t7 = T('An F1 car has'); t8 = T('Over one lap'); t9 = T('Did you')

    def face_off(c, lt, t, crown=None):
        vs_split(c, t, '#e63946', '#2f6fe0')
        f1_car(c, 270, 1150, 0.68, t); hypercar(c, 810, 1150, 0.7, t, flip=True)
        name_tag(c, 'F1 CAR', 250, 450, '#a4161a'); name_tag(c, 'HYPERCAR', 830, 450, '#16407a')
        vs_badge(c, W / 2, 800, 0.85, t)
        if crown: winner(c, 270 if crown == 'L' else 810, 700, 1.0, lt)

    def straight(c, lt, t, lead):
        road(c, 900, t, scroll=t * 4); speed_lines(c, t, 24, '#ffffff', 0.5, 900, 1700, speed=4000)
        k = clamp(lt / 2.0); hypercar(c, 420 + (260 * k if lead else 0), 1500, 0.7, t); f1_car(c, 420 - (120 * k if lead else 0), 1700, 0.7, t)
    def s_hook(c, lt, t): face_off(c, lt, t)
    def s_pick(c, lt, t): face_off(c, lt, t); countdown(c, lt)
    def s_straight(c, lt, t): straight(c, lt, t, True); label_pill(c, 'STRAIGHT LINE', W / 2, 430, 64, '#ffd400')
    def s_480(c, lt, t): stats_bg(c); speedo(c, W / 2, 850, 280, 490 * ease_out(clamp(lt / 1.4)), vmax=500); hypercar(c, W / 2, 1450, 0.7, t)
    def s_370(c, lt, t): stats_bg(c); speedo(c, W / 2, 850, 280, 370 * ease_out(clamp(lt / 1.4)), vmax=500); f1_car(c, W / 2, 1450, 0.7, t)
    def s_track(c, lt, t):
        vgrad(c, '#6cc04a', '#4f9a35'); p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect(140, 500, 940, 1500), 300, 300))
        c.drawPath(p, paint('#3a3f4b', stroke=110)); c.drawPath(p, paint('#ffffff', stroke=4))
        m = skia.PathMeasure(p, False); L = m.getLength()
        for q, fn in ((t * 0.45, f1_car), (t * 0.3, hypercar)):
            pos, tan = m.getPosTan(L * (q % 1)); ang = math.degrees(math.atan2(tan.y(), tan.x()))
            with at(c, pos.x(), pos.y(), rot=ang): fn(c, 0, 20, 0.34, t)
        label_pill(c, 'ON A TRACK', W / 2, 380, 70, '#ffd400')
    def s_g(c, lt, t):
        stats_bg(c); f1_car(c, W / 2, 1300, 0.9, t)
        for i in range(4): line(c, [(250 + i * 180, 700), (250 + i * 180, 1050)], 14, '#4fb3ff', 0.8); poly(c, [(250 + i * 180, 1110), (220 + i * 180, 1050), (280 + i * 180, 1050)], '#4fb3ff', lw=0)
        big_number(c, '5G', W / 2, 520, 180, '#ffd400'); label_pill(c, 'DOWNFORCE', W / 2, 1600, 60, '#4fb3ff', '#ffffff')

    S = [(0.0, t2, s_hook), (t2, t3, s_pick), (t3, t4, s_straight), (t4, t5, s_480), (t5, t6, s_370), (t6, t7, s_track), (t7, t8, s_g), (t8, t9, lambda c, lt, t: face_off(c, lt, t, 'L')), (t9, END, s_hook)]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T
    return [{"kind": "flyby", "t": 0.1}, {"kind": "pop", "t": T('Pick one')}, {"kind": "pop", "t": T('Pick one') + 0.45}, {"kind": "pop", "t": T('Pick one') + 0.9},
            {"kind": "flyby", "t": T('On a straight')}, {"kind": "riser", "t": T('Some have')}, {"kind": "whoosh", "t": T('But put')}, {"kind": "impact", "t": T('An F1 car has')}, {"kind": "cheer", "t": T('Over one lap')}]
