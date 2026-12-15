"""WWHI 04: What if money suddenly disappeared? (cartoon)
Fact check: prison economies have used stamps, ramen noodles and tinned mackerel ("macks") as currency.
Look: money greens, warm shop colours, cold grey prison, golden finish."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def build(ctx):
    T = ctx.T
    t_day = T('Day 1:'); t_cash = T('Cash is worthless'); t_shop = T('Shops close'); t_swap = T('So people start swapping')
    t_phone = T('Your phone'); t_prob = T("But there's a problem"); t_baker = T('what if the baker'); t_pick = T('So people pick')
    t_use = T('and use it as money'); t_pris = T('In prisons'); t_st = T('stamps,'); t_nood = T('noodles,'); t_fish = T('even tins')
    t_new = T('Within weeks'); t_paper = T('Because money'); t_trust = T("It's about trust"); END = ctx.total

    def warm_bg(c, a='#9be3a7', b='#effbe9'): vgrad(c, a, b)

    def s_flyaway(c, lt, t):
        warm_bg(c)
        r = random.Random(2)
        for i in range(9):
            k = clamp(lt / 1.4 - i * 0.03)
            banknote(c, 540 + r.uniform(-200, 200) + k * r.uniform(-300, 600), 900 - k * r.uniform(500, 900), 0.6, rot=r.uniform(-30, 30) + k * 200, a=1 - k)
        draw_max(c, W / 2, 1330, 0.95, 'shocked', t)

    def s_vault(c, lt, t):
        vgrad(c, '#3a4a5e', '#1e2836')
        k = ease(lt / 1.1)
        for i in range(30):
            r = random.Random(i)
            x = 180 + (i % 6) * 145; y = 1150 - (i // 6) * 90
            a = clamp(1 - (k * 1.6 - r.random() * 0.6))
            if a <= 0.02: continue
            coin(c, x, y, 60, 0.3, a=a) if i % 2 else banknote(c, x, y, 0.4, a=a)
        circle(c, W / 2, 520, 230, '#9aa3b5', lw=10)
        for k_ in range(6):
            with at(c, W / 2, 520, rot=k_ * 60 + t * 30): limb(c, [(0, 0), (0, -170)], 22, '#6c7489', lw=5)
        circle(c, W / 2, 520, 60, '#c0c7d1', lw=8)

    def s_card(c, lt, t):
        vgrad(c, '#ffd6d6', '#fff4f0')
        card_terminal(c, W / 2, 1000, 1.25, 'DECLINED' if lt > 0.4 else '...', t)
        calendar(c, 230, 430, 0.6, 'DAY', '1')

    def s_cash(c, lt, t):
        vgrad(c, '#cfe9d2', '#f6fbf4')
        banknote(c, W / 2, 820, 1.9, rot=-6 + math.sin(t * 2) * 2)
        k = back(clamp((lt - 0.25) / 0.3))
        if lt > 0.25:
            with at(c, W / 2, 820, rot=-14, s=max(0.05, k)):
                rrect(c, -330, -80, 660, 160, 20, '#ff5964', lw=8, a=0.92)
                text(c, 'WORTHLESS', 0, 0, 110, '#ffffff', ink=False)

    def s_shop(c, lt, t):
        sky(c, '#ffb38a', '#ffe7cf')
        ground(c, 1300, '#c9c2b5')
        shop(c, W / 2, 1300, 1.25, closed=ease(lt / 0.8), name='SUPERMARKET')

    def s_swap(c, lt, t):
        warm_bg(c, '#a9e3ff', '#f2fbff')
        ground(c, 1300, '#8fd07a')
        k = math.sin(clamp(lt / 1.4) * math.pi)
        person(c, 260, 1300, 2.4, seed=3)
        person(c, 820, 1300, 2.4, seed=7)
        coin_y = 760 - k * 80
        phone(c, lerp(330, 750, ease(lt / 1.4)), coin_y, 0.6, rot=10)
        food_bag(c, lerp(750, 330, ease(lt / 1.4)), coin_y + 160, 0.45)
        arc(c, W / 2, 560, 170, 70, 200, 140, 12, '#ffd400'); arc(c, W / 2, 600, 170, 70, 20, 140, 12, '#ffd400')

    def s_phone_food(c, lt, t):
        vgrad(c, '#ffe9b0', '#fff9ea')
        phone(c, 300, 760, 1.4, rot=-8 + math.sin(t * 3) * 3)
        text(c, '=', W / 2, 760, 170, '#ffd400', lw=14)
        food_bag(c, 790, 930, 1.05)
        calendar(c, 790, 420, 0.55, '1 WEEK', '7', head='#06d6a0')

    def s_problem(c, lt, t):
        vgrad(c, '#ffd0a6', '#fff0de')
        draw_max(c, 380, 1330, 0.95, 'think', t)
        warn(c, 800, 640, 1.0 + 0.05 * math.sin(t * 9))

    def s_baker(c, lt, t):
        vgrad(c, '#ffe3c2', '#fff7ec')
        ground(c, 1300, '#d9b38c')
        baker(c, 320, 1300, 1.5, t)
        with at(c, 760, 760):
            phone(c, 0, 0, 0.9, rot=12)
            k = back(clamp((lt - 0.3) / 0.3))
            if lt > 0.3:
                with at(c, 0, 0, s=max(0.05, k)):
                    line(c, [(-130, -130), (130, 130)], 30, '#ff5964'); line(c, [(130, -130), (-130, 130)], 30, '#ff5964')
        label_pill(c, 'NO THANKS', 330, 420, 54, '#ff5964', '#ffffff')

    def s_everyone(c, lt, t):
        vgrad(c, '#bde0fe', '#eef7ff')
        crowd(c, 1050, 1350, 40, t, seed=5, s0=0.9, s1=1.4)
        for i, (x, y) in enumerate(((220, 640), (540, 520), (860, 640))):
            k = back(clamp((lt - i * 0.15) / 0.3))
            if k > 0.02:
                bubble(c, x, y, 130, s=k)
                coin(c, x, y, 70, spin=0.35 * math.sin(t * 2 + i))

    def s_money_coin(c, lt, t):
        vgrad(c, '#ffd166', '#fff3c4')
        burst(c, W / 2, 800, 300, 900, 20, '#ffffff', 0.45, rot=t * 0.4)
        coin(c, W / 2, 800, 260, spin=t * 3, face='?')
        label_pill(c, 'NEW MONEY', W / 2, 400, 64, '#06d6a0', '#ffffff')

    def s_prison(c, lt, t):
        vgrad(c, '#5d6678', '#2b3140')
        c.drawRect(skia.Rect(0, 1280, W, H), paint('#454c5c'))
        draw_max(c, W / 2, 1330, 0.85, 'shrug', t)
        bars(c, 90, 990, 300, 1500, 7)

    def s_items(c, lt, t):
        vgrad(c, '#6b7489', '#3b4252')
        items = ((t_st, 270, 640, lambda: stamps(c, 0, 0, 1.1, rot=-8), 'STAMPS'),
                 (t_nood, 800, 760, lambda: noodles(c, 0, 120, 1.2), 'NOODLES'),
                 (t_fish, W / 2, 1040, lambda: fish_tin(c, 0, 60, 1.3), 'TINNED FISH'))
        for tt, x, y, fn, lab in items:
            if t < tt - 0.05: continue
            k = back(clamp((t - tt + 0.05) / 0.3))
            with at(c, x, y, s=max(0.05, k)):
                fn()

    def s_newcoin(c, lt, t):
        vgrad(c, '#2b2d42', '#111222')
        glow(c, W / 2, 800, 500, '#ffd166', 0.45)
        coin(c, W / 2, 800, 240, spin=t * 2.5, face='?', fill='#ffd166')
        for i in range(12):
            a = i * 0.52 + t; r_ = 330 + 30 * math.sin(t * 3 + i)
            circle(c, W / 2 + math.cos(a) * r_, 800 + math.sin(a) * r_, 10, '#fff3b0', ink=False, cel=False)
        calendar(c, 840, 400, 0.55, 'WEEKS', '3', head='#06d6a0')

    def s_paper(c, lt, t):
        vgrad(c, '#cfe9d2', '#f6fbf4')
        banknote(c, W / 2, 760, 1.6, rot=4)
        draw_max(c, W / 2, 1400, 0.75, 'point', t)

    def s_trust(c, lt, t):
        vgrad(c, '#ffcf6b', '#fff4d0')
        burst(c, W / 2, 760, 260, 900, 18, '#ffffff', 0.5, rot=t * 0.3)
        glow(c, W / 2, 760, 420, '#ffffff', 0.5)
        handshake(c, W / 2, 780, 1.0, t)
        label_pill(c, 'TRUST', W / 2, 420, 80, '#06d6a0', '#ffffff')

    TQ = T('What would happen')
    def HOOK(c, lt, t):
        vgrad(c, '#6b7489', '#3b4252')
        with at(c, W / 2, 800, s=max(0.05, back(clamp(lt / 0.35)))): fish_tin(c, 0, 60, 1.6)
        label_pill(c, '= DINNER', W / 2, 1060, 70, '#ffd400')
    S = [(0.0, TQ, HOOK), (TQ, TQ + 1.4, s_flyaway), (TQ + 1.4, t_day, s_vault), (t_day, t_cash, s_card), (t_cash, t_shop, s_cash), (t_shop, t_swap, s_shop),
         (t_swap, t_phone, s_swap), (t_phone, t_prob, s_phone_food), (t_prob, t_baker, s_problem), (t_baker, t_pick, s_baker),
         (t_pick, t_use, s_everyone), (t_use, t_pris, s_money_coin), (t_pris, t_st - 0.1, s_prison), (t_st - 0.1, t_new, s_items),
         (t_new, t_paper, s_newcoin), (t_paper, t_trust, s_paper), (t_trust, END, s_trust)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "impact", "t": T('Cash is worthless') + 0.25}, {"kind": "impact", "t": T('stamps,')},
            {"kind": "impact", "t": T('noodles,')}, {"kind": "impact", "t": T('even tins')}]
