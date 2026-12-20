"""WWHI 12: What if you fell through the ice? 1-10-1 rule (Gordon Giesbrecht): ~1 min of cold shock (gasping),
~10 min of useful movement, up to ~1 hour before unconsciousness from hypothermia. Get out the way you came in
(that ice held you), kick to get horizontal, slide/roll away, don't stand up.
Look: white / icy blue, frozen lake, under-ice view."""
import math, random
from toon import *
from props import *
from max2d import draw_max

ICE = 820


def build(ctx):
    T = ctx.T
    t_gasp = T("The first thing"); t_danger = T('and that gasp'); t_rule = T('Experts call'); t_1 = T('One minute:'); t_breath = T('just get your')
    t_10 = T('Ten minutes:'); t_window = T('so this is your'); t_back = T('Turn back'); t_held = T('because that ice'); t_kick = T('Kick your legs')
    t_slide = T('slide onto'); t_roll = T('and roll.'); t_dont = T("Don't stand up."); t_hour = T('One hour:'); t_follow = T('Follow for'); END = ctx.total
    HX, HY, HR = W / 2, ICE + 380, 230

    def mx(c, x, y, s, pose, t, **kw): draw_max(c, x, y, s, pose, t, tg=t, **kw)

    def in_hole(c, t, pose='shocked', expr=None, numb=0.0, bob=1.0):
        ice_lake(c, ICE, t, crack=1.0, hole=(HX, HY, HR))
        c.save(); c.clipRect(skia.Rect(0, 0, W, HY + 4))      # only what's above the waterline shows
        mx(c, HX, HY + 420 + math.sin(t * 3) * 10 * bob, 0.95, pose, t, expr=expr)
        if numb: frost(c, HX, HY + 420, 0.95, t, numb)
        c.restore()
        water_over(c, HX, HY, HR, t)

    def s_crack(c, lt, t):
        k = ease_out(clamp(lt / 0.8))
        ice_lake(c, ICE, t, crack=k, hole=(HX, HY, HR * clamp((lt - 0.7) / 0.3)) if lt > 0.7 else None)
        if lt < 0.85: mx(c, HX, HY + 60 + max(0, lt - 0.6) * 900, 0.85, 'shocked', t)
        else: water_over(c, HX, HY, HR, t) if False else in_hole(c, t)

    def s_under(c, lt, t):
        under_ice(c, t)
        with at(c, W / 2, 1300 - lt * 80, rot=math.sin(t * 2) * 10): mx(c, 0, 0, 0.9, 'shocked', t)

    def s_gasp(c, lt, t):
        in_hole(c, t, 'shocked')
        k = back(clamp(lt / 0.3))
        with at(c, W / 2, 470, s=max(0.05, k)): label_pill(c, 'GASP!', 0, 0, 110, '#ff5964', '#ffffff')

    def s_rule(c, lt, t):
        vgrad(c, '#0e3a5c', '#1b6aa0')
        one_ten_one(c, W / 2, 760, 1.0 * back(clamp(lt / 0.35)) + 0.01)

    def s_one(c, lt, t):
        in_hole(c, t, 'stand', expr='determined', bob=0.4)
        stopwatch(c, 840, 430, 130, '1 MIN', hand=lt / 4)
        for i in range(3):
            q = (t * 0.8 + i / 3) % 1
            circle(c, HX + 160 + q * 120, HY - 160 - q * 80, 20 + q * 30, '#ffffff', ink=False, cel=False, a=0.6 * (1 - q))

    def s_breath(c, lt, t):
        vgrad(c, '#0e3a5c', '#1b6aa0')
        one_ten_one(c, W / 2, 620, 0.9, hi=0)
        k = 0.5 + 0.5 * math.sin(t * 2.5)
        circle(c, W / 2, 1060, 80 + 50 * k, '#8fdcff', lw=6, cel=False, a=0.8)
        text(c, 'IN' if k > 0.5 else 'OUT', W / 2, 1060, 60, INK, ink=False)

    def s_ten(c, lt, t):
        in_hole(c, t, 'tired', numb=ease(clamp(lt / 2.0)), bob=0.5)
        stopwatch(c, 840, 430, 130, '10 MIN', hand=lt / 8)

    def s_window(c, lt, t):
        vgrad(c, '#0e3a5c', '#1b6aa0')
        one_ten_one(c, W / 2, 620, 0.9, hi=1)
        label_pill(c, 'GET OUT NOW', W / 2, 1000, 70, '#ff5964', '#ffffff')

    def s_back(c, lt, t):
        ice_lake(c, ICE, t, crack=1.0, hole=(HX, HY + 200, HR))
        for i in range(6): oval(c, HX - 30 + (i % 2) * 60, HY + 40 - i * 70, 22, 12, '#9fc7e0', lw=3, cel=False)
        k = ease(clamp(lt / 1.0))
        with at(c, HX, HY - 120 - k * 30):
            poly(c, [(0, -90), (60, 0), (24, 0), (24, 90), (-24, 90), (-24, 0), (-60, 0)], '#06d6a0', lw=6)
        label_pill(c, 'WAY YOU CAME', W / 2, 430, 60, '#06d6a0', '#ffffff')

    def s_held(c, lt, t):
        ice_lake(c, ICE, t)
        for i in range(8):
            line(c, [(200 + i * 90, ICE + 60), (220 + i * 90, H)], 6, '#ffffff', 0.6)
        label_pill(c, 'THIS ICE HELD YOU', W / 2, 600, 60, '#06d6a0', '#ffffff')
        line(c, [(300, ICE + 40), (300, 1500)], 10, '#06d6a0')

    def s_kick(c, lt, t):
        ice_lake(c, ICE, t, crack=1.0, hole=(HX - 160, HY + 160, HR))
        with at(c, HX - 160 + ease(clamp(lt / 1.5)) * 220, HY + 140, rot=-80 + math.sin(t * 9) * 4):
            mx(c, 0, 0, 0.8, 'run', t * 1.5, expr='determined')
        water_over(c, HX - 160, HY + 160, HR, t)
        label_pill(c, 'KICK FLAT', W / 2, 430, 64, '#ffd400')

    def s_roll(c, lt, t):
        ice_lake(c, ICE, t, crack=0.4)
        k = clamp(lt / 1.6)
        with at(c, lerp(260, 820, k), HY + 60, rot=-80 + k * 720): mx(c, 0, 0, 0.7, 'stand', t, expr='determined')
        label_pill(c, 'ROLL AWAY', W / 2, 430, 64, '#06d6a0', '#ffffff')

    def s_dont(c, lt, t):
        ice_lake(c, ICE, t, crack=0.8)
        mx(c, W / 2, HY + 300, 0.95, 'shocked', t)
        with at(c, W / 2, HY - 60, s=max(0.05, back(clamp(lt / 0.3)))):
            line(c, [(-260, -260), (260, 260)], 40, '#ff5964'); line(c, [(260, -260), (-260, 260)], 40, '#ff5964')
        label_pill(c, "DON'T STAND", W / 2, 430, 64, '#ff5964', '#ffffff')

    def s_hour(c, lt, t):
        vgrad(c, '#0e3a5c', '#1b6aa0')
        one_ten_one(c, W / 2, 560, 0.85, hi=2)
        with at(c, W / 2, 1360, s=0.75): draw_max(c, 0, 0, 1.0, 'tired', t, expr='sleep')
        for i in range(3):
            q = (t * 0.6 + i / 3) % 1; text(c, 'Z', W / 2 + 120 + q * 100, 900 - q * 200, 50 + 30 * q, '#ffffff', a=1 - q)

    def s_safe(c, lt, t):
        ice_lake(c, ICE, t)
        mx(c, W / 2, HY + 320, 0.95, 'cheer', t)
        rrect(c, W / 2 - 170, HY - 20, 340, 260, 60, '#ef476f', lw=6, cel=False, a=0.0)
        one_ten_one(c, W / 2, 470, 0.55)

    S = [(0.0, 1.3, s_crack), (1.3, t_gasp, s_under), (t_gasp, t_rule, s_gasp), (t_rule, t_1, s_rule), (t_1, t_breath, s_one),
         (t_breath, t_10, s_breath), (t_10, t_window, s_ten), (t_window, t_back, s_window), (t_back, t_held, s_back), (t_held, t_kick, s_held),
         (t_kick, t_roll, s_kick), (t_roll, t_dont, s_roll), (t_dont, t_hour, s_dont), (t_hour, t_follow, s_hour), (t_follow, END, s_safe)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "impact", "t": 0.7}, {"kind": "boom", "t": 0.75}, {"kind": "reveal", "t": T("The first thing") + 1.2},
            {"kind": "pop", "t": T('Experts call') + 0.3}, {"kind": "riser", "t": T('so this is your')}, {"kind": "pop", "t": T('and roll.')},
            {"kind": "fail", "t": T("Don't stand up.")}, {"kind": "sparkle", "t": T('Follow for')}]
