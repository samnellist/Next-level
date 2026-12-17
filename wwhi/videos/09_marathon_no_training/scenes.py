"""WWHI 09: What if you ran a marathon without training? (cartoon, brutal version)
Facts: a marathon is 26.2 miles. Untrained runners start too fast; side stitches, burning lungs and blisters are
common; around mile 18-20 glycogen runs low ('the wall': weakness, dizziness, shaking); calf cramps are common late;
untrained finishers often take 5-6+ hours; DOMS makes stairs painful for days; runners' toenails can turn black
and fall off.
Look: morning city -> grey countryside -> blood-orange finish; screen gets redder and shakier mile by mile."""
import math, random
from toon import *
from props import *
from max2d import draw_max

HZ = 900


def pain(c, k, t):
    """red pulsing edges; k 0..1 = how much it hurts"""
    if k <= 0: return
    beat = 0.5 + 0.5 * max(0, math.sin(t * 2 * math.pi * 1.6)) ** 4
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((W / 2, H * 0.45), H * 0.7,
                [col('#ff0000', 0), col('#ff0000', 0), col('#b00000', min(0.75, k * (0.45 + 0.3 * beat)))], [0, 0.45, 1]))
    c.drawRect(skia.Rect(0, 0, W, H), p)


def shake(t, amt):
    return math.sin(t * 47) * amt, math.cos(t * 39) * amt


class shaken:
    """camera shake that zooms in a touch so the frame edges never show"""
    def __init__(self, c, t, amt, rot=0.0):
        self.c, self.t, self.amt, self.rot = c, t, amt, rot
    def __enter__(self):
        dx, dy = shake(self.t, self.amt); z = 1 + (self.amt * 2.6 + abs(self.rot) * 18) / W
        self.c.save(); self.c.translate(W / 2 + dx, H / 2 + dy); self.c.rotate(self.rot); self.c.scale(z, z); self.c.translate(-W / 2, -H / 2)
        return self.c
    def __exit__(self, *a): self.c.restore()


def tears(c, x, y, s, t):
    hx, hy = x, y - 528 * s
    for sx in (-40, 40):
        for i in range(2):
            q = (t * 1.8 + i * 0.5) % 1
            with at(c, hx + sx * s + (8 if sx > 0 else -8) * s, hy + (20 + q * 140) * s, s=s * 0.8):
                c.drawPath(path_poly([(0, -18), (12, 4), (0, 16), (-12, 4)], True, smooth=0.5), paint('#6fc3ff', 1 - q * 0.6))


def dizzy(c, x, y, s, t):
    hx, hy = x, y - 700 * s
    for i in range(4):
        a = t * 4 + i * math.pi / 2
        with at(c, hx + math.cos(a) * 140 * s, hy + math.sin(a) * 40 * s, rot=t * 200, s=s):
            poly(c, [(0, -26), (8, -8), (26, -6), (12, 6), (16, 24), (0, 14), (-16, 24), (-12, 6), (-26, -6), (-8, -8)], '#ffd400', lw=4)


def concrete_legs(c, x, y, s):
    for sx in (-34, 34):
        rrect(c, x + sx * s - 30 * s, y - 230 * s, 60 * s, 215 * s, 14 * s, '#9aa0ad', lw=5)
        for k in range(3): line(c, [(x + sx * s - 20 * s, y - (200 - k * 60) * s), (x + sx * s + 12 * s, y - (180 - k * 60) * s)], 3, '#6c7280')


def build(ctx):
    T = ctx.T
    t_q = T('What would happen'); t_m1 = T('Mile 1:'); t_m3 = T('Mile 3:'); t_m6 = T('Mile 6:'); t_m10 = T('Mile 10:')
    t_m13 = T('Mile 13:'); t_walk = T("You're walking"); t_m20 = T('Mile 20:'); t_dizzy = T("You're dizzy"); t_m24 = T('Mile 24:')
    t_m26 = T('Mile 26.2:'); t_line = T('you stagger'); t_days = T('And for days'); t_toe = T('Some toenails'); t_fall = T('and fall off')
    END = ctx.total
    SKIES = {1: ('#7cc6ff', '#fff1d6'), 3: ('#6ab8f7', '#eaf6ff'), 6: ('#7a9cc6', '#e0e8f2'), 10: ('#8a9ab8', '#d8dde6'),
             13: ('#8c8fa8', '#e6d6c2'), 20: ('#6a5a8a', '#e0a078'), 24: ('#a8503a', '#e88a5a'), 26: ('#c8553d', '#ffb070')}

    def mx(c, x, y, s, pose, t, **kw): draw_max(c, x, y, s, pose, t, tg=t, bib=26, **kw)

    def energy(c, level):
        with at(c, 960, 420, s=0.38): battery(c, 0, 0, 1.0, level)

    def scene(mile, pose, expr, level, hurt, sh=0.0, speed=1.0, city=False, extra=None, sweaty=False, cry=False):
        def f(c, lt, t):
            with shaken(c, t, sh):
                top, bot = SKIES[mile]
                road(c, HZ, t, scroll=t * 0.6 * speed, sky_top=top, sky_bot=bot, city=city, grass='#7ccf5c' if mile < 6 else '#8fa86a')
                if not city:
                    for i, x in enumerate((90, 990)): tree(c, x, HZ + 60, 0.7 + 0.2 * i, '#4caf50' if mile < 10 else '#6b8f4a')
                mile_sign(c, 860, 1250, mile if mile != 26 else '26.2', 0.75)
                mx(c, 430, 1420, 1.0, pose, t * speed, expr=expr)
                if sweaty: sweat(c, 430, 700, 0.9, t, n=4)
                if cry: tears(c, 430, 1420, 1.0, t)
                if extra: extra(c, lt, t)
            pain(c, hurt, t)
            energy(c, level)
        return f

    def s_hook(c, lt, t):  # straight into the wall, screen goes red
        with shaken(c, t, 10 if lt > 0.85 else 0):
            road(c, HZ, t, scroll=t * 0.6, sky_top='#6a5a8a', sky_bot='#e0a078')
            brick_wall(c, 140, 520, 800, 760, crack=ease_out(clamp((lt - 0.85) / 0.3)))
            text(c, 'MILE 20', W / 2, 650, 120, '#ffffff', lw=12)
            if lt < 0.85: mx(c, W / 2, 1500 - lt * 60, 1.0, 'run', t)
            else:
                k = clamp((lt - 0.85) / 0.5)
                with at(c, W / 2, 1450 + 60 * k, rot=-20 * k): mx(c, 0, 0, 1.0, 'shocked', t)
                dizzy(c, W / 2, 1450, 1.0, t)
        pain(c, 0.9 if lt > 0.85 else 0, t)
        energy(c, 0.0 if lt > 0.85 else 0.3)

    def s_start(c, lt, t):
        road(c, HZ, t, sky_top='#7cc6ff', sky_bot='#fff1d6', city=True)
        crowd(c, HZ + 40, HZ + 260, 80, t, seed=4, s0=0.35, s1=0.7, wave=True)
        finish_arch(c, W / 2, 1300, 1.0, txt='START')
        mx(c, W / 2, 1460, 0.9, 'flex', t, expr='grin')
        label_pill(c, '26.2 MILES', W / 2, 400, 70, '#ffd400')

    def fast_extra(c, lt, t):
        crowd(c, HZ + 20, HZ + 200, 50, t, seed=7, s0=0.3, s1=0.55, x0=-50, x1=300, wave=True)
        speed_lines(c, t, 24, '#ffffff', 0.55, 1000, 1500, speed=3800)

    def lungs_extra(c, lt, t):
        puff(c, 520, 810, t, 1.3); puff(c, 520, 800, t + 0.25, 1.1)
        for sx in (-1, 1):
            glow(c, 430 + sx * 45, 1060, 80 + 20 * math.sin(t * 10), '#ff2b2b', 0.6)

    def stitch_extra(c, lt, t):
        glow(c, 500, 1120, 90, '#ff2b2b', 0.7)
        for i in range(3):
            if int(t * 6 + i) % 2: bolt_icon(c, 540 + i * 30, 1080 + i * 40, 0.4)

    def s_blisters(c, lt, t):
        with shaken(c, t, 3):
            vgrad(c, '#4a3b45', '#2b2230')
            with at(c, W / 2, 900, s=2.4):
                rrect(c, -150, -60, 300, 110, 50, '#e9e2d8', lw=6)
                rrect(c, -160, 30, 330, 30, 12, '#3ec8f0', lw=5, cel=False)
                for i in range(4): line(c, [(-60 + i * 30, -50), (-40 + i * 30, -20)], 4, INK)
                for i, (bx, by) in enumerate(((-90, -10), (20, -30), (110, 0))):
                    k = clamp((lt - 0.25 - i * 0.25) / 0.2)
                    if k > 0: burst(c, bx, by, 8, 8 + 30 * k, 8, '#ff5964', 1 - k * 0.5, width=5)
            label_pill(c, 'MILE 10', W / 2, 420, 64, '#06d6a0', '#ffffff')
        pain(c, 0.5, t)

    def s_concrete(c, lt, t):
        with shaken(c, t, 2):
            road(c, HZ, t, scroll=t * 0.25, sky_top=SKIES[13][0], sky_bot=SKIES[13][1])
            mile_sign(c, 860, 1250, 13, 0.75)
            mx(c, 430, 1420, 1.0, 'tired', t * 0.5)
            concrete_legs(c, 430, 1420, 1.0)
            sweat(c, 430, 700, 0.9, t, n=4)
            label_pill(c, 'CONCRETE', 430, 1560, 48, '#9aa0ad', '#ffffff')
        pain(c, 0.55, t); energy(c, 0.35)

    def s_wall(c, lt, t):
        with shaken(c, t, 8, rot=math.sin(t * 3) * 3):
            road(c, HZ, t, sky_top=SKIES[20][0], sky_bot=SKIES[20][1])
            brick_wall(c, 140, 520, 800, 760, crack=1.0)
            text(c, 'THE WALL', W / 2, 650, 120, '#ffffff', lw=12)
            with at(c, W / 2, 1490, rot=-12): mx(c, 0, 0, 1.0, 'tired', t)
            dizzy(c, W / 2, 1490, 1.0, t)
        pain(c, 0.85, t); energy(c, 0.02)

    def s_shaking(c, lt, t):
        with shaken(c, t, 14):
            vgrad(c, '#3a2f4a', '#6a4a5a')
            battery(c, 300, 820, 1.1, 0.0, color='#ff2b2b')
            mx(c, 760, 1420, 0.85, 'tired', t * 2.5)
            dizzy(c, 760, 1420, 0.85, t)
            tears(c, 760, 1420, 0.85, t)
        pain(c, 0.95, t)

    def lock_extra(c, lt, t):
        for sx in (-40, 40):
            with at(c, 430 + sx, 1300):
                rrect(c, -26, -10, 52, 44, 8, '#ffd166', lw=5, cel=False); arc(c, 0, -12, 16, 20, 180, 180, 7)
            if int(t * 7) % 2: bolt_icon(c, 430 + sx * 2.2, 1240, 0.4)

    def s_finish(c, lt, t):
        top, bot = SKIES[26]
        road(c, HZ, t, sky_top=top, sky_bot=bot, city=True)
        crowd(c, HZ + 40, HZ + 260, 70, t, seed=9, s0=0.35, s1=0.7, wave=True)
        finish_arch(c, W / 2, 1300, 1.0)
        rrect(c, 300, 330, 480, 150, 24, '#1b1d3a', lw=6, cel=False)
        h = 5 + ease_out(lt / 1.2) * 1.0; hh = int(h); mm = int((h - hh) * 60)
        text(c, f'{hh}:{mm:02d}:{int(t * 37) % 60:02d}', W / 2, 405, 96, '#ffd400', ink=False)
        k = clamp((lt - 1.2) / 0.5)
        if k <= 0:
            with at(c, W / 2 + math.sin(t * 5) * 40, 1460, rot=math.sin(t * 5) * 12): mx(c, 0, 0, 0.9, 'tired', t * 0.4)
        else:
            with at(c, lerp(W / 2, 860, ease(k)), lerp(1460, 1230, ease(k)), rot=-85 * ease(k)): mx(c, 0, 0, 0.9, 'tired', t)
        pain(c, 0.6, t)

    def s_stairs(c, lt, t):
        vgrad(c, '#d6cfc4', '#efe9df')
        stairs(c, 330, 1400, 9, (90, 100), face=True, t=t)
        mx(c, 200, 1400, 0.75, 'sore', t)
        tears(c, 200, 1400, 0.75, t)
        calendar(c, 260, 430, 0.5, 'DAYS', '2-3', head='#4361ee')

    def s_toe(c, lt, t):
        vgrad(c, '#2b2230', '#4a3b45')
        with at(c, W / 2, 1000, s=2.0):
            poly(c, [(-170, 40), (-160, -60), (-40, -110), (150, -90), (190, -20), (170, 50)], '#f0c09a', lw=6, smooth=0.6)
            for i, x in enumerate((90, 128, 155)):
                circle(c, x, -70 + i * 10, 18, '#f0c09a', lw=4, cel=False)
                c.drawOval(skia.Rect(x - 10, -82 + i * 10, x + 10, -66 + i * 10), paint('#1b1d3a' if i == 0 else '#5a3a4a'))
        k = clamp((t - t_fall + 0.1) / 1.0)
        if k > 0:
            with at(c, W / 2 + 180 + k * 220, 860 - 500 * 4 * k * (1 - k) * 0.6, rot=k * 600):
                rrect(c, -26, -20, 52, 40, 14, '#1b1d3a', lw=5, cel=False)
        label_pill(c, 'BLACK TOENAIL', W / 2, 420, 58, '#1b1d3a', '#ffffff')
        mx(c, 200, 1520, 0.55, 'shocked', t)

    S = [(0.0, t_q, s_hook), (t_q, t_m1, s_start),
         (t_m1, t_m3, scene(1, 'run', 'grin', 1.0, 0.0, speed=1.7, city=True, extra=fast_extra)),
         (t_m3, t_m6, scene(3, 'run', 'determined', 0.8, 0.2, sh=1, extra=lungs_extra, sweaty=True)),
         (t_m6, t_m10, scene(6, 'sore', 'sad', 0.65, 0.35, sh=2, speed=0.8, extra=stitch_extra, sweaty=True)),
         (t_m10, t_m13, s_blisters), (t_m13, t_walk, s_concrete),
         (t_walk, t_m20, scene(13, 'walk', 'tired', 0.3, 0.55, sh=2, speed=0.4, sweaty=True, cry=True)),
         (t_m20, t_dizzy, s_wall), (t_dizzy, t_m24, s_shaking),
         (t_m24, t_m26, scene(24, 'sore', 'sad', 0.05, 0.85, sh=5, speed=0.3, extra=lock_extra, cry=True)),
         (t_m26, t_days, s_finish), (t_days, t_toe, s_stairs), (t_toe, END, s_toe)]
    return [(a - 0.05 if i else a, b - 0.05 if i < len(S) - 1 else b, f) for i, (a, b, f) in enumerate(S)]


def SFX(ctx):
    T = ctx.T
    return [{"kind": "boom", "t": 1.2}, {"kind": "cheer", "t": T('Mile 1:') + 0.5}, {"kind": "impact", "t": T('a stitch')},
            {"kind": "pop", "t": T('blisters') + 0.3}, {"kind": "pop", "t": T('blisters') + 0.55}, {"kind": "pop", "t": T('blisters') + 0.8},
            {"kind": "boom", "t": T('you hit the wall')}, {"kind": "fail", "t": T("You're dizzy") + 0.4}, {"kind": "impact", "t": T('both calves')},
            {"kind": "groan", "t": T('you stagger') + 1.3}, {"kind": "whistle", "t": T('and fall off')}]
