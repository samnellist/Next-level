"""HH test: 100 men vs 1 gorilla, hybrid (fact visuals + fight sequence).
Facts: silverback ~160-220 kg; strength estimates vary (several times a human); gorilla bite estimated ~1,300 psi vs lion
~650 psi (estimates, hence "thought to be"); 100 x 75 kg = 7,500 kg = 37 gorillas; primatologists asked about the viral
debate said the men would most likely win through numbers and the gorilla tiring, with many injuries."""
import math, random, os
import skia
from toon import *
from props import *
from vs2 import img, draw_img, fighter, cover, has, BLUE, RED, GOLD
import fx, factviz as fv

BG = 'bg_arena' if has('bg_arena') else 'bg_jungle'
MEN = ['man1', 'man2', 'man3']


def seg(S, END):
    S = S + [(S[-1][1], END, S[0][2])] if S[-1][1] < END else S
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def build(ctx):
    T = ctx.T; END = ctx.total
    t_pick = T('Pick a side'); t_200 = T('A silverback weighs'); t_str = T('Its several'); t_bite = T('and its bite'); t_7 = T('But a hundred')
    t_35 = T('Thats more'); t_fight = T('So heres'); t_throw = T('The first men'); t_pile = T('Then the rest'); t_tire = T('The gorilla tires')
    t_down = T('and its dragged'); t_win = T('The men win'); t_hurt = T('but dozens'); t_did = T('Did you')

    def arena(c, t, dark=0.35, tint=True):
        cover(c, img(BG), 1.1 + 0.03 * math.sin(t * 0.3), math.sin(t * 0.25) * 25, 0)
        c.drawRect(skia.Rect(-60, -60, W + 60, H + 60), paint('#05060f', dark))
        if tint:
            for x0, colr in ((0, BLUE), (W, RED)):
                pp = skia.Paint(AntiAlias=True); pp.setShader(skia.GradientShader.MakeLinear([(x0, 0), (W / 2, 0)], [col(colr, 0.35), col(colr, 0.0)]))
                c.drawRect(skia.Rect(0, 0, W, H), pp)

    def brawl(c, lt, t, title=True):
        """the hook: the fight already happening"""
        c.save(); c.translate(*fx.shake_for(lt, [0.05, 0.75, 1.45, 2.15], 20)); arena(c, t)
        fighter(c, 'men', 760 + 30 * math.sin(t * 2), 1330, 700, 640, 1.0, False, 1.0, 0, None, 0, t, atk=True, run=1.0)
        draw_img(c, img('gorilla_throw' if has('gorilla_throw') else 'gorilla_atk'), 330, 1330 - 20 * abs(math.sin(t * 3)), 680, 700, 1.0, False, 1, 0, None, 3 * math.sin(t * 6))
        for i, t0 in enumerate([0.05, 0.75, 1.45, 2.15]):
            k = (lt - t0) / 0.9
            if 0 <= k <= 1: fx.fly(c, img('man_fly' if has('man_fly') else 'man1'), (520, 1000), (1100 if i % 2 else -100, 300 + 120 * i % 300), k, 260, 720, (280, 280), i % 2 == 0)
            fx.impact(c, 470, 950, lt - t0, 0.8)
        if title:
            with at(c, W / 2, 560, s=back(clamp(lt / 0.3)) if lt < 0.3 else 1.0, rot=-3):
                label_pill(c, '100 MEN  VS  1 GORILLA', 0, 0, 84, '#ffffff', '#0b0e1f')
        c.restore()

    def s_hook(c, lt, t): brawl(c, lt, t)

    def s_pick(c, lt, t):
        arena(c, t)
        fighter(c, 'gorilla', 290 + 15 * math.sin(t * 1.3), 1300, 560, 640, 1 + 0.02 * math.sin(t * 2.5), False, 1, 0, None, 2 * math.sin(t * 1.7), t)
        fighter(c, 'men', 800 + 15 * math.sin(t * 1.1), 1300, 600, 560, 1.0, False, 1, 0, None, 0, t)
        with at(c, W / 2, 860, s=back(clamp(lt / 0.3)) * (1 + 0.05 * math.sin(t * 8)) if lt < 0.3 else 1 + 0.05 * math.sin(t * 8)):
            glow(c, 0, 0, 180, GOLD, 0.5); text(c, 'VS', 0, 62, 200, '#ffffff', lw=16)
        label_pill(c, '1 GORILLA', 270, 520, 60, BLUE, '#ffffff'); label_pill(c, '100 MEN', 810, 520, 60, RED, '#ffffff')
        fx.countdown(c, t, t_pick, y=1720)

    def s_200(c, lt, t):
        arena(c, t, 0.55, False)
        top = fv.weigh_scale(c, 360, 960, 200, 250, 'KG', lt / 1.2, 420)
        draw_img(c, img('gorilla'), 360, top + 4 * math.sin(t * 20) * (lt < 1.2), 480, 560, 1.0)
        top2 = fv.weigh_scale(c, 820, 1010, 75, 250, 'KG', clamp((lt - 0.5) / 1.0), 260)
        draw_img(c, img('man1'), 820, top2, 220, 360, 1.0)
        label_pill(c, 'SILVERBACK', 360, 300, 56, BLUE, '#ffffff'); label_pill(c, 'AVERAGE MAN', 820, 520, 46, RED, '#ffffff')

    def s_str(c, lt, t):
        arena(c, t, 0.6, False)
        fv.power_bars(c, [('1 MAN', 1, RED, img('man2')), ('GORILLA', 6, BLUE, img('gorilla'))], W / 2, 1200, lt / 1.3, h=560, bw=240, gap=140)
        label_pill(c, 'STRENGTH', W / 2, 470, 70, GOLD)
        if lt > 1.0: label_pill(c, 'SEVERAL X STRONGER', W / 2, 600, 52, '#ffffff', '#0b0e1f')

    def s_bite(c, lt, t):
        arena(c, t, 0.6, False)
        fv.gauge(c, 290, 1050, 210, 650, 1500, 'LION', ' PSI', lt / 1.2)
        fv.gauge(c, 790, 1050, 210, 1300, 1500, 'GORILLA', ' PSI', clamp((lt - 0.4) / 1.2))
        draw_img(c, img('lion'), 290, 1260, 380, 220, 1.0); draw_img(c, img('gorilla'), 790, 1260, 300, 250, 1.0)
        label_pill(c, 'BITE (ESTIMATED)', W / 2, 470, 60, GOLD)

    def s_7t(c, lt, t):
        arena(c, t, 0.55, False)
        top = fv.weigh_scale(c, W / 2, 980, 7500, 8000, 'KG', lt / 1.4, 720)
        wob = 6 * math.sin(t * 25) * (lt < 1.4)
        fighter(c, 'men', W / 2, top + wob, 760, 520, 1.0, False, 1, 0, None, 0, t)
        label_pill(c, '100 MEN', W / 2, 300, 70, RED, '#ffffff')

    def s_35(c, lt, t):
        arena(c, t, 0.6, False)
        n = fv.icon_grid(c, img('gorilla'), 35, 40, 470, 1000, 820, lt / 1.4, cols=5)
        big_number(c, f'{max(n, 1)} GORILLAS', W / 2, 400, 110, GOLD)

    def s_fight(c, lt, t):
        arena(c, t, 0.45); fx.speed_streaks(c, t, 0.5)
        fighter(c, 'men', 760 - 120 * clamp(lt / 1.4), 1330, 760, 640, 1.0, False, 1, 0, None, 0, t, run=1.0)
        draw_img(c, img('gorilla_atk'), 300, 1330, 620, 560, 1.0, False, 1, 0, None, 0)
        fx.letterbox(c, lt / 0.3); fx.slam_title(c, 'THE FIGHT', lt, 520, 150, '#ff3b3b', '#ffffff', 1.1)

    def s_throw(c, lt, t):
        c.save(); hits = [0.15, 0.75, 1.35, 1.9]; c.translate(*fx.shake_for(lt, hits, 22)); arena(c, t, 0.4)
        fighter(c, 'men', 860, 1330, 520, 520, 1.0, False, 1, 0, None, 0, t, run=1.0)
        draw_img(c, img('gorilla_throw' if has('gorilla_throw') else 'gorilla_atk'), 340, 1330, 680, 700, 1.0, False, 1, 0, None, 4 * math.sin(t * 7))
        for i, h0 in enumerate(hits):
            d = lt - h0
            if -0.35 < d < 0:   # a man charging in
                draw_img(c, img(MEN[i % 3]), lerp(900, 560, (d + 0.35) / 0.35), 1330, 260, 420, 1.0, True)
            if 0 <= d <= 1.0: fx.fly(c, img('man_fly' if has('man_fly') else MEN[i % 3]), (560, 1050), (-80 if i % 2 else 1150, 250 + 90 * i), d, 320, 900, (300, 300), i % 2 == 1)
            fx.impact(c, 540, 1000, d, 0.9)
        fx.letterbox(c, 1); c.restore()

    def s_pile(c, lt, t):
        c.save(); c.translate(*fx.shake_for(lt, [0.2, 0.6, 1.0], 14)); arena(c, t, 0.4)
        draw_img(c, img('gorilla_atk'), W / 2, 1330, 660, 600, 1.0, False, 1, 0, None, 5 * math.sin(t * 9))
        fx.pile_on(c, [img(m) for m in MEN], W / 2, 1300, 14, lt / 1.3, t, 300, (240, 330))
        fx.letterbox(c, 1); c.restore()

    def s_tire(c, lt, t):
        arena(c, t, 0.45)
        draw_img(c, img('gorilla_tired' if has('gorilla_tired') else 'gorilla'), W / 2, 1330, 560, 560, 1 + 0.02 * math.sin(t * 6), False, 1, 0.2, None, 0)
        sweat(c, W / 2 + 120, 860, 1.6, t, n=4)
        for i in range(6):
            a = i * math.pi / 3 + t * 0.4; draw_img(c, img(MEN[i % 3]), W / 2 + math.cos(a) * 420, 1330 + math.sin(a) * 60, 220, 360, 1.0, math.cos(a) > 0)
        label_pill(c, 'TIRED', W / 2, 600, 80, '#ff3b3b', '#ffffff'); fx.letterbox(c, 1)

    def s_down(c, lt, t):
        c.save(); c.translate(*fx.shake_for(lt, [0.1], 30)); arena(c, t, 0.45)
        fall = ease_out(clamp(lt / 0.35)); draw_img(c, img('gorilla_tired'), W / 2 + 230 * fall, 1360, 600, 600, 1.0, False, 1, 0.3 * fall, None, -82 * fall)
        fx.pile_on(c, [img(m) for m in MEN], W / 2, 1280, 10, 0.4 + lt / 1.0, t, 330, (230, 320), seed=9)
        fx.impact(c, W / 2, 1150, lt - 0.1, 1.2); fx.dizzy_stars(c, W / 2 - 250, 1180, t)
        fx.letterbox(c, 1 - clamp((lt - 0.8) / 0.3)); c.restore()

    def s_win(c, lt, t):
        arena(c, t, 0.35)
        hop = abs(math.sin(t * 5)) * 50
        fighter(c, 'men', W / 2, 1330 - hop, 860, 660, 1.08, False, 1, 0, GOLD, 0, t, run=0.6)
        with at(c, W / 2, 620, s=back(clamp(lt / 0.35)) if lt < 0.35 else 1.0):
            poly(c, [(-110, 50), (-135, -70), (-60, -10), (0, -100), (60, -10), (135, -70), (110, 50)], GOLD, lw=8)
        with at(c, W / 2, 790, s=back(clamp(lt / 0.35)) if lt < 0.35 else 1.0): label_pill(c, 'MEN WIN', 0, 0, 120, GOLD)
        from vs2 import confetti; confetti(c, t, lt)

    def s_hurt(c, lt, t):
        arena(c, t, 0.4)
        fighter(c, 'men', W / 2, 1150, 820, 460, 0.9, False, 1, 0.2, None, 0, t, run=0.4)
        r = random.Random(2)
        for i in range(7):
            x = 120 + i * 140 + r.uniform(-20, 20); draw_img(c, img('man_hurt' if has('man_hurt') else 'man2'), x, 1420 + (i % 2) * 40, 240, 260, 1.0, i % 2 == 0)
            fx.dizzy_stars(c, x, 1250 + (i % 2) * 40, t + i, 50, 3)
        label_pill(c, 'DOZENS HURT', W / 2, 600, 80, '#ff3b3b', '#ffffff')

    S = [(0.0, t_pick, s_hook), (t_pick, t_200, s_pick), (t_200, t_str, s_200), (t_str, t_bite, s_str), (t_bite, t_7, s_bite), (t_7, t_35, s_7t),
         (t_35, t_fight, s_35), (t_fight, t_throw, s_fight), (t_throw, t_pile, s_throw), (t_pile, t_tire, s_pile), (t_tire, t_down, s_tire),
         (t_down, t_win, s_down), (t_win, t_hurt, s_win), (t_hurt, t_did, s_hurt), (t_did, END, lambda c, lt, t: brawl(c, lt, t, False))]
    return seg(S, END)


def SFX(ctx):
    T = ctx.T; t_throw = T('The first men')
    return ([{"kind": "impact", "t": 0.05}, {"kind": "bang", "t": 0.75}, {"kind": "cheer", "t": 0.3}] +
            [{"kind": "pop", "t": T('Pick a side') + q} for q in (0, 0.4, 0.8)] +
            [{"kind": "reveal", "t": T('A silverback weighs') + 1.0}, {"kind": "riser", "t": T('Its several')}, {"kind": "boom", "t": T('and its bite') + 1.2},
             {"kind": "reveal", "t": T('But a hundred') + 1.2}, {"kind": "pop", "t": T('Thats more') + 0.6}, {"kind": "whoosh", "t": T('So heres')},
             {"kind": "boom", "t": T('So heres') + 0.1}] +
            [{"kind": "bang", "t": t_throw + h} for h in (0.15, 0.75, 1.35, 1.9)] +
            [{"kind": "impact", "t": T('Then the rest') + q} for q in (0.2, 0.6, 1.0)] +
            [{"kind": "groan", "t": T('The gorilla tires')}, {"kind": "boom", "t": T('and its dragged') + 0.1}, {"kind": "cheer", "t": T('The men win')},
             {"kind": "applause", "t": T('The men win') + 0.3}])
