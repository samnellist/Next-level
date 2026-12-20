"""WWHI 16: What if you stopped drinking water? Body ~60% water; ~2% fluid loss impairs focus/mood; dark urine,
fatigue and dizziness come first; blood volume drops (thicker) and heart rate rises; kidney injury risk by ~day 3;
typical survival without water ~3 days (varies), without food several weeks. Look: sand / aqua."""
import math, random
from toon import *
from props import *
from max2d import draw_max


def build(ctx):
    T = ctx.T
    t_60 = T('Your body is'); t_fast = T('and it notices'); t_2 = T('Lose just'); t_focus = T('worse focus'); t_d1 = T('Day one:')
    t_pee = T('and your pee'); t_d2 = T('Day two:'); t_heart = T('and your heart'); t_d3 = T('Day three:'); t_most = T('Most people')
    t_food = T('Without food?'); t_follow = T('Follow for'); t_grab = T('and grab a drink'); END = ctx.total

    def mx(c, x, y, s, pose, t, **kw): draw_max(c, x, y, s, pose, t, tg=t, **kw)
    def desert(c, t, heat=0.5):
        vgrad(c, '#ffb35a', '#ffe7b0'); glow(c, 820, 420, 380, '#fff2a0', 0.7 + 0.2 * heat); circle(c, 820, 420, 110, '#ffe27a', ink=False, cel=False)
        dunes(c, 1180, '#f0c27a')

    def s_open(c, lt, t):
        desert(c, t)
        glass(c, 800, 1150, 1.0, level=max(0, 0.8 - lt * 0.5), t=t)
        mx(c, 340, 1360, 0.95, 'shocked', t)

    def s_60(c, lt, t):
        vgrad(c, '#bff1ff', '#eafcff')
        water_body(c, W / 2, 1250, 1.0, 0.6 * ease_out(clamp(lt / 1.2)), t)
        big_number(c, '60%', W / 2, 420, 170, '#3aa0ff')

    def s_fast(c, lt, t):
        vgrad(c, '#bff1ff', '#eafcff')
        water_body(c, W / 2, 1250, 1.0, 0.6 - 0.05 * ease(clamp(lt / 1.6)), t)
        stopwatch(c, 860, 430, 120, 'FAST', hand=lt)

    def s_brain(c, lt, t):
        vgrad(c, '#4a3f70', '#2a2348')
        brain(c, W / 2, 760, 1.4, t)
        for i in range(6):
            r = random.Random(i); circle(c, W / 2 + r.uniform(-260, 260), 760 + r.uniform(-200, 200), 60 + r.random() * 40, '#c9c3d9', ink=False, cel=False, a=0.35 + 0.2 * math.sin(t * 2 + i))
        label_pill(c, '-2% = SLOWER BRAIN', W / 2, 400, 54, '#ffd400')

    def s_moody(c, lt, t):
        vgrad(c, '#c9c3d9', '#efeaf7')
        storm(c, 540, 420, 1.0, t)
        mx(c, W / 2, 1380, 0.95, 'tired', t)

    def s_d1(c, lt, t):
        desert(c, t, 0.7)
        mx(c, W / 2, 1380, 0.95, 'tired', t)
        sweat(c, W / 2, 700, 0.9, t)
        calendar(c, 230, 420, 0.55, 'DAY', '1', head='#ff8a3c')

    def s_pee(c, lt, t):
        vgrad(c, '#fff7e0', '#ffffff')
        pee_strip(c, W / 2, 780, 1.4, mark=min(5, int(lt * 3) + 2))
        label_pill(c, 'DARK = DRINK', W / 2, 420, 60, '#ff8a3c', '#ffffff')

    def s_d2(c, lt, t):
        vgrad(c, '#5a1020', '#2a0610')
        blood_drop(c, W / 2, 800, 2.0, thick=ease(clamp(lt / 1.2)))
        calendar(c, 230, 420, 0.55, 'DAY', '2', head='#ef233c')

    def s_heart(c, lt, t):
        vgrad(c, '#5a1020', '#2a0610')
        heart(c, W / 2, 820, 2.2, t, rate=1.2 + lt)
        label_pill(c, f'{int(80 + lt * 30)} BPM', W / 2, 420, 64, '#ef233c', '#ffffff')

    def s_d3(c, lt, t):
        vgrad(c, '#3a2f4a', '#1a1428')
        kidney(c, 380, 820, 1.6, k=1 - ease(clamp(lt / 1.6))); kidney(c, 700, 820, 1.6, k=1 - ease(clamp(lt / 1.6)))
        calendar(c, W / 2, 420, 0.55, 'DAY', '3', head='#6c6c78')

    def s_three(c, lt, t):
        desert(c, t, 1.0)
        big_number(c, '~3 DAYS', W / 2, 520, 170, '#ff5964')
        mx(c, W / 2, 1380, 0.9, 'tired', t, expr='sleep')

    def s_food(c, lt, t):
        vgrad(c, '#cfe9d2', '#f6fbf4')
        food_bag(c, 330, 1000, 1.1)
        calendar(c, 760, 760, 0.8, 'NO FOOD', 'WEEKS', head='#06d6a0')

    def s_grab(c, lt, t):
        vgrad(c, '#8fe4ff', '#e6fbff')
        glass(c, 780, 1180, 1.2, level=1.0, t=t)
        mx(c, 360, 1380, 0.95, 'cheer', t)

    S = [(0.0, t_60, s_open), (t_60, t_fast, s_60), (t_fast, t_2, s_fast), (t_2, t_focus, s_brain), (t_focus, t_d1, s_moody), (t_d1, t_pee, s_d1),
         (t_pee, t_d2, s_pee), (t_d2, t_heart, s_d2), (t_heart, t_d3, s_heart), (t_d3, t_most, s_d3), (t_most, t_food, s_three),
         (t_food, t_follow, s_food), (t_follow, END, s_grab)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "reveal", "t": T('Your body is') + 0.5}, {"kind": "fail", "t": T('Lose just')}, {"kind": "impact", "t": T('Day three:')},
            {"kind": "boom", "t": T('Most people') + 0.4}, {"kind": "pop", "t": T('and grab a drink')}]
