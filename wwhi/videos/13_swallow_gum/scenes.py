"""WWHI 13: What if you swallowed chewing gum? The 7-year myth is false: gum base isn't digested but passes through
in a few days. Large amounts swallowed often (with other things) have caused intestinal blockages ('bezoars') in
children (Milov et al., Pediatrics 1998). Look: pink / teal, cartoon gut tour."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def build(ctx):
    T = ctx.T
    t_7 = T("You've heard"); t_no = T("It doesn't."); t_stom = T('Your stomach'); t_true = T('that part is true'); t_need = T("But it doesn't need")
    t_gut = T('Your gut'); t_days = T('and within'); t_out = T('out the other end'); t_danger = T('The real danger'); t_docs = T('Doctors have')
    t_one = T('One piece?'); t_pack = T('A whole pack?'); t_trouble = T("That's trouble."); t_follow = T('Follow for'); t_now = T('Now…'); END = ctx.total

    def mx(c, x, y, s, pose, t, **kw): draw_max(c, x, y, s, pose, t, tg=t, **kw)
    def pink(c): vgrad(c, '#ffd6e8', '#fff2f8')
    def teal(c): vgrad(c, '#06d6a0', '#bff5e6')

    def s_gulp(c, lt, t):
        pink(c)
        mx(c, W / 2, 1360, 1.0, 'shocked', t)
        k = clamp(lt / 1.2)
        gum_blob(c, W / 2, lerp(500, 820, ease_in(k)), lerp(60, 20, k), t)

    def s_seven(c, lt, t):
        teal(c)
        calendar(c, W / 2, 760, 1.5 * back(clamp(lt / 0.35)) + 0.01, 'YEARS', '7', head='#ff5964')

    def s_nope(c, lt, t):
        teal(c)
        calendar(c, W / 2, 760, 1.5, 'YEARS', '7', head='#ff5964')
        with at(c, W / 2, 760, s=max(0.05, back(clamp(lt / 0.3)))):
            line(c, [(-300, -300), (300, 300)], 50, '#ff5964'); line(c, [(300, -300), (-300, 300)], 50, '#ff5964')
        label_pill(c, 'MYTH', W / 2, 380, 80, '#ff5964', '#ffffff')

    def s_stomach(c, lt, t):
        vgrad(c, '#5a1f3a', '#2b0f1f')
        with at(c, W / 2, 820, s=2.4):
            c.drawPath(path_poly([(0, -170), (120, -140), (180, -40), (120, 70), (-40, 80), (-80, 0), (-40, -120)], True, smooth=0.8), paint('#ff7a9a'))
            c.drawPath(path_poly([(0, -170), (120, -140), (180, -40), (120, 70), (-40, 80), (-80, 0), (-40, -120)], True, smooth=0.8), paint(INK, stroke=5))
            for i in range(8):
                q = (t * 0.8 + i / 8) % 1
                c.drawCircle(-40 + (i * 23) % 180, 60 - q * 150, 8, paint('#c6ff6b', 0.8 * (1 - q)))
            gum_blob(c, 50, -20, 30, t)
        label_pill(c, "CAN'T DIGEST GUM", W / 2, 400, 56, '#ffd400')

    def s_true(c, lt, t):
        pink(c)
        mx(c, W / 2, 1360, 0.95, 'think', t)
        label_pill(c, 'TRUE', W / 2, 430, 80, '#06d6a0', '#ffffff')

    def s_need(c, lt, t):
        pink(c)
        mx(c, W / 2, 1360, 0.95, 'point', t)

    def s_tour(c, lt, t):
        vgrad(c, '#ffe3ee', '#fff5f9')
        gut_map(c, W / 2, 1050, 0.95, t, pos=clamp(0.15 + lt / (t_out - t_gut) * 0.8))
        k = ease(clamp(lt / 2.5)); d = 1 + int(k * 2)
        calendar(c, 900, 360, 0.45, 'DAYS', str(d), head='#06d6a0')

    def s_out(c, lt, t):
        vgrad(c, '#e9f7ff', '#ffffff')
        toilet(c, W / 2, 1300, 1.4)
        k = clamp(lt / 0.8)
        if k < 1: gum_blob(c, W / 2, lerp(700, 980, ease_in(k)), 30, t)
        label_pill(c, 'GONE IN DAYS', W / 2, 420, 64, '#06d6a0', '#ffffff')

    def s_danger(c, lt, t):
        teal(c)
        r = random.Random(3)
        for i in range(min(18, int(lt * 12) + 1)): gum_pack(c, r.uniform(160, 920), r.uniform(500, 1200), 0.6, rot=r.uniform(-30, 30))
        warn(c, W / 2, 380, 0.9)

    def s_docs(c, lt, t):
        vgrad(c, '#e9f7ff', '#cfe9ff')
        doctor(c, 270, 1360, 3.2, t)
        k = ease_out(clamp(lt / 1.6))
        gum_blob(c, 720, 880, 60 + 120 * k, t)
        label_pill(c, 'GIANT GUM BALL', 720, 560, 52, '#ff8fc1', '#ffffff')

    def s_one(c, lt, t):
        pink(c)
        gum_blob(c, 330, 760, 70, t)
        with at(c, 760, 760): circle(c, 0, 0, 120, '#06d6a0', lw=8, cel=False); line(c, [(-55, 0), (-15, 45), (60, -50)], 22, '#ffffff')
        mx(c, W / 2, 1400, 0.7, 'grin', t) if False else mx(c, W / 2, 1400, 0.7, 'wave', t)

    def s_pack(c, lt, t):
        teal(c)
        gum_pack(c, 330, 760, 1.1, rot=-10)
        with at(c, 790, 760): circle(c, 0, 0, 120, '#ff5964', lw=8, cel=False); line(c, [(-50, -50), (50, 50)], 22, '#ffffff'); line(c, [(50, -50), (-50, 50)], 22, '#ffffff')

    def s_trouble(c, lt, t):
        pink(c)
        mx(c, W / 2, 1360, 0.95, 'sore', t)
        gum_blob(c, W / 2 + 30, 1050, 50, t)

    def s_end(c, lt, t):
        pink(c)
        mx(c, W / 2, 1360, 1.0, 'shocked', t)
        text(c, '?', 800, 560, 220, '#ff5964', lw=16)

    S = [(0.0, t_7, s_gulp), (t_7, t_no, s_seven), (t_no, t_stom, s_nope), (t_stom, t_true, s_stomach), (t_true, t_need, s_true),
         (t_need, t_gut, s_need), (t_gut, t_out, s_tour), (t_out, t_danger, s_out), (t_danger, t_docs, s_danger), (t_docs, t_one, s_docs),
         (t_one, t_pack, s_one), (t_pack, t_trouble, s_pack), (t_trouble, t_now, s_trouble), (t_now, END, s_end)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "pop", "t": 0.9}, {"kind": "reveal", "t": T("You've heard") + 0.3}, {"kind": "fail", "t": T("It doesn't.")},
            {"kind": "whistle", "t": T('and within')}, {"kind": "pop", "t": T('out the other end')}, {"kind": "boom", "t": T('Doctors have') + 1.0},
            {"kind": "sparkle", "t": T('One piece?') + 0.4}, {"kind": "fail", "t": T('A whole pack?') + 0.4}]
