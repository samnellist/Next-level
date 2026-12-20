"""WWHI 15: What if a football match never stopped? Pros cover ~10-13 km per game. 168 h / 1.5 h = 112 matches.
Guinness record: longest football marathon, 168 hours, Germany, 2019 (per the brief's source). Look: floodlit pitch."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def build(ctx):
    T = ctx.T
    t_11 = T('A pro footballer'); t_week = T('Now keep going'); t_112 = T("That's 112"); t_h6 = T('By hour six'); t_cram = T('legs are cramping')
    t_d2 = T('By day two'); t_mist = T('nobody has slept'); t_real = T('And this actually'); t_2019 = T('In 2019'); t_168 = T('168 hours')
    t_full = T('a full week'); t_shift = T('sleeping in shifts'); t_rec = T("That's the world record"); t_follow = T('Follow for'); END = ctx.total

    def mx(c, x, y, s, pose, t, **kw): draw_max(c, x, y, s, pose, t, tg=t, **kw)

    def game(c, t, hours, night=None, tired=0.0, n=6):
        if night is None: night = 1.0 if (hours % 24) > 12 else 0.0
        pitch(c, 700, night, t)
        r = random.Random(5)
        for i in range(n):
            x = (r.uniform(100, 980) + math.sin(t * (1.5 - tired) + i) * 120 * (1 - tired * 0.7)) % W
            y = r.uniform(950, 1350)
            player(c, x, y, 0.75 + (y - 950) / 1500, seed=i, kit='#ef233c' if i % 2 else '#118ab2', t=t * (1 - tired * 0.6), tired=tired)
        football(c, W / 2 + math.sin(t * 2) * 200, 1150 + math.cos(t * 3) * 60, 22, rot=t * 400)

    def s_open(c, lt, t):
        hours = lt * 40
        game(c, t, hours, night=1.0 if int(lt * 2.5) % 2 else 0.0)
        scoreboard(c, W / 2, 480, 0.9, hours, '57 - 61')

    def s_km(c, lt, t):
        game(c, t, 1.0, night=0.0)
        k = ease_out(clamp(lt / 1.6))
        big_number(c, f'{11 * k:.1f} km', W / 2, 400, 140, '#ffd400')

    def s_week(c, lt, t):
        vgrad(c, '#1d2a6b', '#4fb3ff')
        for i, d in enumerate(('MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN')):
            k = back(clamp((lt - i * 0.12) / 0.25))
            if k > 0.02:
                with at(c, 170 + (i % 4) * 250, 620 + (i // 4) * 380, s=k * 0.55): calendar(c, 0, 0, 1.0, d, '⚽' if False else '90+', head='#06d6a0')

    def s_112(c, lt, t):
        game(c, t, 30, night=1.0)
        n = int(112 * ease_out(lt / 1.6))
        big_number(c, str(n), W / 2, 380, 220, '#ffd400')
        text(c, 'MATCHES', W / 2, 540, 70, '#ffffff')

    def s_h6(c, lt, t):
        game(c, t, 6 + lt, night=0.0, tired=0.3)
        scoreboard(c, W / 2, 330, 0.9, 6 + lt * 0.5, '9 - 8')

    def s_cramp(c, lt, t):
        vgrad(c, '#ffe3c2', '#fff6ea')
        mx(c, 330, 1380, 0.95, 'sore', t)
        for i in range(min(9, int(lt * 5) + 1)):
            r = random.Random(i); food_bag(c, 640 + (i % 3) * 140, 1200 - (i // 3) * 180, 0.45)
        label_pill(c, '1000s OF CALORIES', W / 2, 420, 56, '#ff5964', '#ffffff')

    def s_d2(c, lt, t):
        game(c, t, 30 + lt, night=1.0, tired=0.8)
        scoreboard(c, W / 2, 330, 0.9, 30 + lt * 2, '31 - 33')

    def s_mistake(c, lt, t):
        pitch(c, 700, 1.0, t)
        goal(c, W / 2, 1150, 1.2)
        k = clamp(lt / 1.2)
        football(c, lerp(W / 2 - 200, W / 2 + 500, k), lerp(1400, 700, k), 30, rot=t * 500)
        player(c, 330, 1380, 1.8, seed=3, kit='#ef233c', t=t, tired=1, run=False)
        label_pill(c, 'MISS!', W / 2, 420, 80, '#ff5964', '#ffffff')

    def s_real(c, lt, t):
        vgrad(c, '#ffd166', '#fff3c4')
        burst(c, W / 2, 800, 260, 900, 16, '#ffffff', 0.5, rot=t * 0.3)
        mx(c, W / 2, 1380, 0.95, 'shocked', t)
        label_pill(c, 'IT HAPPENED', W / 2, 420, 70, '#ef476f', '#ffffff')

    def s_2019(c, lt, t):
        game(c, t, lt * 60, night=1.0 if int(lt * 3) % 2 else 0.0, tired=0.5)
        calendar(c, 230, 400, 0.6, 'GERMANY', '2019', head='#1b1d3a')
        scoreboard(c, 700, 330, 0.7, min(168, lt * 60), '')

    def s_168(c, lt, t):
        vgrad(c, '#0b1030', '#1d2a6b')
        v = min(168, 168 * ease_out(lt / 1.6))
        scoreboard(c, W / 2, 760, 1.4, v, 'FULL TIME?')
        label_pill(c, '168 HOURS', W / 2, 420, 80, '#ffd400')

    def s_shifts(c, lt, t):
        pitch(c, 700, 1.0, t)
        rrect(c, 60, 1180, 960, 60, 16, '#8b5a2b', lw=6, cel=False)
        for i in range(4):
            with at(c, 180 + i * 240, 1170, rot=-80): person(c, 0, 0, 1.1, seed=i + 2, face=True)
        for i in range(3):
            q = (t * 0.6 + i / 3) % 1; text(c, 'Z', 300 + i * 220 + q * 60, 1000 - q * 160, 50 + 30 * q, '#ffffff', a=1 - q)
        label_pill(c, 'SLEEP IN SHIFTS', W / 2, 420, 60, '#8e7dff', '#ffffff')

    def s_record(c, lt, t):
        vgrad(c, '#ffd166', '#fff3c4')
        burst(c, W / 2, 760, 260, 900, 18, '#ffffff', 0.5, rot=t * 0.4)
        trophy(c, W / 2, 1050, 1.6 * back(clamp(lt / 0.35)) + 0.01)
        label_pill(c, 'WORLD RECORD', W / 2, 420, 70, '#ef476f', '#ffffff')

    def s_end(c, lt, t):
        game(c, t, 100 + lt, night=1.0, tired=0.9, n=4)
        with at(c, 860, 1420):
            mx(c, 0, 0, 0.8, 'tired', t)
            limb(c, [(130, -380), (130, -560)], 10, '#ffd400', lw=4); poly(c, [(130, -560), (230, -530), (130, -500)], '#ffd400', lw=4)

    S = [(0.0, t_11, s_open), (t_11, t_week, s_km), (t_week, t_112, s_week), (t_112, t_h6, s_112), (t_h6, t_cram, s_h6), (t_cram, t_d2, s_cramp),
         (t_d2, t_mist, s_d2), (t_mist, t_real, s_mistake), (t_real, t_2019, s_real), (t_2019, t_168, s_2019), (t_168, t_full + 0.6, s_168),
         (t_full + 0.6, t_rec, s_shifts), (t_rec, t_follow, s_record), (t_follow, END, s_end)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "cheer", "t": 0.2}, {"kind": "pop", "t": T("That's 112")}, {"kind": "groan", "t": T('nobody has slept') + 1.0},
            {"kind": "reveal", "t": T('And this actually')}, {"kind": "impact", "t": T('168 hours')}, {"kind": "applause", "t": T("That's the world record")}]
