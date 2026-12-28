"""Head To Head v2: animated fight-card engine using AI-generated cut-out fighters.

A scenes.py only declares the fighters, background and stat values:

    from vs2 import make
    build, SFX = make('gorilla', 'men', 'bg_jungle', values=[('SEVERAL x', '1 MAN'), ...], flip=(False, True))

Rounds, round winners, overall winner and names come from the video's json
(rounds: [[STAT, 'L'|'R'|'B'], ...], winner: 'L'|'R'|'D', names: [L, R]).
Timings come from the voice: "Pick", "Round one/two/three", each "Point ...", the final score line."""
import math, random, os
import skia
from toon import *

ASSET = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'hh')
BLUE, RED, GOLD = '#2f7bff', '#ff3b3b', '#ffd400'
_cache = {}


def img(name):
    if name not in _cache: _cache[name] = skia.Image.open(os.path.join(ASSET, name + '.png'))
    return _cache[name]


SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def draw_img(c, im, cx, base, box_w, box_h, scale=1.0, flip=False, alpha=1.0, grey=0.0, glow_col=None, rot=0.0):
    """draw a cut-out with its feet at `base`, fitted into box_w x box_h, centred on cx"""
    k = min(box_w / im.width(), box_h / im.height()) * scale
    w, h = im.width() * k, im.height() * k
    p = skia.Paint(AntiAlias=True); p.setAlphaf(alpha)
    if grey > 0:
        g = grey; m = [1 - g + g * .3, g * .59, g * .11, 0, 0, g * .3, 1 - g + g * .59, g * .11, 0, 0, g * .3, g * .59, 1 - g + g * .11, 0, 0, 0, 0, 0, 1, 0]
        p.setColorFilter(skia.ColorFilters.Matrix(m))
    c.save(); c.translate(cx, base); c.rotate(rot)
    if flip: c.scale(-1, 1)
    if glow_col:
        gp = skia.Paint(AntiAlias=True); gp.setImageFilter(skia.ImageFilters.DropShadowOnly(0, 0, 26, 26, col(glow_col, 0.9)))
        c.drawImageRect(im, skia.Rect(-w / 2, -h, w / 2, 0), SAMP, gp)
    c.drawImageRect(im, skia.Rect(-w / 2, -h, w / 2, 0), SAMP, p)
    c.restore()


def cover(c, im, z=1.0, dx=0, dy=0):
    k = max(W / im.width(), H / im.height()) * z; w, h = im.width() * k, im.height() * k
    c.drawImageRect(im, skia.Rect((W - w) / 2 + dx, (H - h) / 2 + dy, (W + w) / 2 + dx, (H + h) / 2 + dy), SAMP, skia.Paint())


def plate(c, x, y, w, h, colr, a=1.0):
    p = path_poly([(x - w / 2 + 24, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2 - 24, y + h / 2), (x - w / 2, y + h / 2)])
    c.drawPath(p, paint(colr, a)); c.drawPath(p, paint('#ffffff', a * 0.9, stroke=5))


def confetti(c, t, k, seed=4):
    r = random.Random(seed)
    for i in range(120):
        x = r.uniform(0, W) + math.sin(t * 2 + i) * 40; y = (r.uniform(-H, 0) + k * 2400 * r.uniform(0.7, 1.3)) % (H + 200) - 100
        cc = r.choice([GOLD, BLUE, RED, '#06d6a0', '#ffffff'])
        with at(c, x, y, rot=t * 300 * r.uniform(-1, 1)): c.drawRect(skia.Rect(-10, -5, 10, 5), paint(cc))


def sparks(c, t, seed=2):
    r = random.Random(seed)
    for i in range(40):
        q = (t * r.uniform(0.08, 0.2) + r.random()) % 1
        x = r.uniform(0, W) + math.sin(t + i) * 30; y = H * (1 - q)
        c.drawCircle(x, y, r.uniform(2, 5), paint(r.choice(['#ffd27a', '#ffffff', '#ff9a3c']), 0.7 * math.sin(q * math.pi)))


CROWD = {'men': ['man1', 'man2', 'man3']}


def has(name): return os.path.exists(os.path.join(ASSET, name + '.png'))


def fighter(c, name, cx, by, bw, bh, sc, flip, alpha, grey, glw, rot, t, atk=False, run=0.0):
    """draw one fighter (or a charging crowd). atk swaps to the attack pose if one exists; run adds a gallop bob"""
    if name in CROWD and all(has(m) for m in CROWD[name]):
        r = random.Random(3); rows = [(0.62, -150, 0.35, 5), (0.78, -75, 0.18, 5), (0.95, 0, 0.0, 4)]
        for ri, (k, dy, gr, n) in enumerate(rows):
            for i in range(n):
                m = CROWD[name][(i + ri) % 3]; ph = r.uniform(0, 6.3)
                x = cx + (i - (n - 1) / 2) * bw / n * 1.05 + r.uniform(-14, 14)
                bob = abs(math.sin(t * (9 if run else 3) + ph)) * (26 if run else 8)
                draw_img(c, img(m), x, by + dy - bob, bw / n * 1.9, bh * 0.62 * k, sc, flip, alpha, min(1, grey + gr), glw if ri == 2 else None,
                         rot + math.sin(t * 9 + ph) * (5 if run else 1.5))
        return
    nm = name + '_atk' if atk and has(name + '_atk') else name
    bob = abs(math.sin(t * 16)) * 28 * run
    draw_img(c, img(nm), cx, by - bob, bw, bh, sc, flip, alpha, grey, glw, rot)


def dust(c, x, y, k, a=1.0):
    r = random.Random(int(x) % 97)
    for i in range(9):
        ang = r.uniform(3.4, 6.0); d = 30 + 140 * k * r.uniform(0.6, 1.2)
        c.drawCircle(x + math.cos(ang) * d, y + math.sin(ang) * d * 0.35, (18 + 26 * k) * r.uniform(0.6, 1.1), paint('#d9c7a6', a * (1 - k) * 0.7))


def make(left, right, bg, values, flip=(False, False), box=((520, 700), (520, 700)), base=1250):
    def build(ctx):
        cfg = ctx.cfg; END = ctx.total; tw = ctx.tw
        rounds = cfg['rounds']; names = cfg['names']; final = cfg['winner']
        words = [C_norm(w) for w, _ in tw]
        def start(i): return tw[i][1][0]
        def find_all(word): return [i for i, w in enumerate(words) if w == word]
        t_pick = start(find_all('pick')[0])
        nums = ['one', 'two', 'three']
        t_round = []
        for k in range(len(rounds)):
            for i in find_all('round'):
                if i + 1 < len(words) and words[i + 1] == nums[k] and (not t_round or start(i) > t_round[-1]):
                    t_round.append(start(i)); break
        t_point = [start(i) for i in find_all('point')][:len(rounds)]
        last_pt = find_all('point')[len(rounds) - 1]
        j = last_pt
        while j < len(tw) - 1 and not tw[j][0].rstrip().endswith(('.', '!', '?')): j += 1
        t_final = start(j + 1) if j + 1 < len(tw) else END - 3
        t_end = start(find_all('did')[-1]) if find_all('did') else END - 1.5

        def score_at(t):
            l = r_ = 0
            for k, tp in enumerate(t_point):
                if t >= tp + 0.25:
                    w_ = rounds[k][1]
                    if w_ in ('L', 'B'): l += 1
                    if w_ in ('R', 'B'): r_ += 1
            return l, r_

        def draw(c, lt, t):
            # ---- camera shake on impacts
            shake = 0.0
            for ti in [0.55] + [tp + 0.15 for tp in t_point] + [t_final]:
                d = t - ti
                if 0 <= d < 0.35: shake = max(shake, (1 - d / 0.35) * 18)
            c.save(); c.translate(math.sin(t * 90) * shake, math.cos(t * 77) * shake)
            # ---- background: slow push-in, team tints
            cover(c, img(bg), 1.08 + 0.04 * (t / END), math.sin(t * 0.3) * 20, 0)
            c.drawRect(skia.Rect(-40, -40, W + 40, H + 40), paint('#05060f', 0.45))
            for x0, colr in ((0, BLUE), (W / 2, RED)):
                pp = skia.Paint(AntiAlias=True); pp.setShader(skia.GradientShader.MakeLinear([(x0 if x0 == 0 else W, 0), (W / 2, 0)], [col(colr, 0.45), col(colr, 0.0)]))
                c.drawRect(skia.Rect(0, 0, W, H), pp)
            sparks(c, t)
            # ---- state
            l_sc, r_sc = score_at(t)
            in_final = t >= t_final
            kin = ease_out(clamp(t / 0.5))
            # who just scored (for reactions)
            react = {}
            for k, tp in enumerate(t_point):
                d = t - tp
                if 0 <= d < 1.2:
                    w_ = rounds[k][1]; react = dict(win=w_, d=d)
            # ---- fighters (action)
            HOME, CONTACT = 270, 95
            for side in ('L', 'R'):
                sgn = -1 if side == 'L' else 1; ph = 0 if side == 'L' else 1.3
                name = left if side == 'L' else right
                bw, bh = box[0] if side == 'L' else box[1]
                fl = flip[0] if side == 'L' else flip[1]
                # idle: pacing, bob, sway, breathing, an occasional hop
                cx = W / 2 + sgn * (HOME + 22 * math.sin(t * 1.1 + ph))
                by = base - 10 * abs(math.sin(t * 2.2 + ph))
                hp = (t + ph) % 2.8
                if hp < 0.35: by -= 45 * math.sin(hp / 0.35 * math.pi)
                sc = 1.0 + 0.018 * math.sin(t * 2.6 + ph); rot = 2.0 * math.sin(t * 1.7 + ph)
                alpha, grey, glw, atk, run = 1.0, 0.0, None, False, 0.0
                fx = []   # dust puffs
                # opening: charge in from off-screen, clash in the middle, bounce back
                if t < 0.55:
                    k = (t / 0.55) ** 1.3; cx = lerp(W / 2 + sgn * (HOME + 230), W / 2 + sgn * CONTACT, k); atk, run = True, 1.0; rot = -sgn * 6
                elif t < 1.0:
                    k = ease_out((t - 0.55) / 0.45); cx = lerp(W / 2 + sgn * (CONTACT + 60), W / 2 + sgn * HOME, k); by -= 70 * math.sin(k * math.pi); rot = sgn * 10 * (1 - k)
                    fx.append(((t - 0.55) / 0.45))
                # round start: square up (lean in)
                for tr in t_round:
                    d = t - tr
                    if 0 <= d < 0.6: cx -= sgn * 35 * math.sin(d / 0.6 * math.pi)
                # points: winner charges and hits, loser is knocked back
                for k_, tp in enumerate(t_point):
                    d = t - tp; w_ = rounds[k_][1]
                    if not (-0.2 <= d < 1.0): continue
                    won = w_ in (side, 'B')
                    if won:
                        if d < 0: cx += sgn * 50 * ease(-d / 0.2) * 0 + sgn * 50 * ease((d + 0.2) / 0.2); atk = True
                        elif d < 0.15: cx = lerp(W / 2 + sgn * (HOME + 50), W / 2 + sgn * (CONTACT if w_ != 'B' else 60), ease_in(d / 0.15)); atk, run = True, 1.0; rot = -sgn * 8
                        elif d < 0.75: cx = lerp(W / 2 + sgn * CONTACT, cx, ease_out((d - 0.15) / 0.6)); atk = d < 0.45; glw = GOLD; by -= 50 * math.sin(clamp((d - 0.15) / 0.6) * math.pi)
                        else: glw = GOLD
                    elif d >= 0.15:
                        q = d - 0.15; kb = math.exp(-q * 4.5)
                        cx += sgn * 170 * kb; rot = sgn * 22 * kb; grey = 0.6 * kb; by -= 30 * math.sin(clamp(q / 0.4) * math.pi)
                        if q < 0.5: fx.append(q / 0.5)
                # final: winner celebrates in the middle, loser is knocked down; a draw keeps clashing
                if in_final:
                    k = ease(clamp((t - t_final) / 0.6)); d = t - t_final
                    if final == 'D':
                        cyc = (d % 1.1) / 1.1
                        cx = lerp(W / 2 + sgn * HOME, W / 2 + sgn * CONTACT, math.sin(cyc * math.pi) ** 2); atk = cyc < 0.5; glw = GOLD
                    elif final == side:
                        continue   # drawn on top below
                    else:
                        cx = W / 2 + sgn * (HOME + 160 * k); rot = sgn * 70 * k; by += 40 * k; grey = k; alpha = 1 - 0.5 * k
                ground_shadow(c, cx, base + 6, bw * 0.38 * sc, 26, a=0.35 * alpha)
                for q in fx: dust(c, cx, base, q)
                if run > 0:   # motion ghosts
                    for g in (1, 2):
                        fighter(c, name, cx + sgn * 60 * g, by, bw, bh, sc, fl, 0.18 / g, grey, None, rot, t, atk, run)
                fighter(c, name, cx, by, bw, bh, sc, fl, alpha, grey, glw, rot, t, atk, run)
            if in_final and final in ('L', 'R'):
                side = final; sgn = -1 if side == 'L' else 1; k = ease(clamp((t - t_final) / 0.6)); d = t - t_final
                bw, bh = box[0] if side == 'L' else box[1]
                hop = abs(math.sin(d * 4.5)) * 70 * k
                fighter(c, left if side == 'L' else right, lerp(W / 2 + sgn * HOME, W / 2, k), lerp(base, base + 60, k) - hop, bw, bh,
                        1 + 0.3 * k + 0.015 * math.sin(t * 2.6), flip[0] if side == 'L' else flip[1], 1.0, 0.0, GOLD, 4 * math.sin(d * 4.5), t, atk=(d % 1.6) < 0.5)
            # impact flashes at each hit
            for tp in [0.55] + [tp + 0.15 for tp in t_point]:
                d = t - tp
                if 0 <= d < 0.4:
                    burst(c, W / 2, base - 300, 50, 60 + 420 * ease_out(clamp(d / 0.3)), 16, GOLD, 1 - d / 0.4, width=12)
                    if d < 0.08: c.drawRect(skia.Rect(-50, -50, W + 50, H + 50), paint('#ffffff', 0.35 * (1 - d / 0.08)))
            # ---- opening clash burst + VS
            if t < 2.6 and not in_final:
                d = t - 0.55
                k = back(clamp((t - 0.5) / 0.3)) if t > 0.5 else 0
                if k > 0:
                    with at(c, W / 2, 900, s=k * (1 + 0.05 * math.sin(t * 9))):
                        glow(c, 0, 0, 200, GOLD, 0.5); text(c, 'VS', 0, 70, 230, '#ffffff', lw=18)
            # ---- HUD scoreboard
            hud_a = clamp((t - 0.2) / 0.3)
            if hud_a > 0:
                for side, nm, sc_, colr in (('L', names[0], l_sc, BLUE), ('R', names[1], r_sc, RED)):
                    sgn = -1 if side == 'L' else 1; x = W / 2 + sgn * 255
                    plate(c, x, 390, 440, 96, colr, hud_a)
                    text(c, nm, x + sgn * 45, 412, 50 if len(nm) < 10 else 40, '#ffffff', lw=6, a=hud_a)
                    pop = 1.0
                    for k, tp in enumerate(t_point):
                        d = t - tp - 0.25
                        if 0 <= d < 0.35 and rounds[k][1] in (side, 'B'): pop = 1 + 0.6 * (1 - d / 0.35)
                    with at(c, W / 2 + sgn * 80, 392, s=pop):
                        rrect(c, -46, -52, 92, 104, 18, '#0b0e1f', lw=5, cel=False, a=hud_a); text(c, str(sc_), 0, 30, 84, GOLD, lw=6, a=hud_a)
                # round dots
                cur = sum(1 for tr in t_round if t >= tr)
                for k in range(len(rounds)):
                    x = W / 2 + (k - (len(rounds) - 1) / 2) * 46
                    c.drawCircle(x, 470, 12, paint(GOLD if k < cur else '#3a3f63', hud_a)); c.drawCircle(x, 470, 12, paint('#ffffff', hud_a, stroke=3))
            # ---- pick countdown
            if t_pick <= t < (t_round[0] if t_round else t_pick + 1.5):
                q = t - t_pick; n = 3 - int(q / 0.4)
                label_pill(c, 'PICK NOW!', W / 2, 1560, 74, GOLD)
                if n > 0: big_number(c, str(n), W / 2, 1720, 150, '#ffffff', s_=1 + 0.4 * (1 - (q % 0.4) / 0.4))
            # ---- round cards + stat values
            for k, tr in enumerate(t_round):
                t_next = t_round[k + 1] if k + 1 < len(t_round) else t_final
                if not (tr <= t < t_next): continue
                d = t - tr; stat = rounds[k][0]
                # slam-in banner, then shrink up under the HUD
                kk = ease(clamp((d - 1.0) / 0.4))
                y = lerp(900, 560, kk); s = lerp(1.0, 0.62, kk) * (back(clamp(d / 0.3)) if d < 0.3 else 1.0)
                with at(c, W / 2, y, s=s):
                    plate(c, 0, -70, 360, 70, '#0b0e1f'); text(c, f'ROUND {k + 1}', 0, -48, 54, GOLD, lw=6)
                    plate(c, 0, 20, 700, 110, GOLD); text(c, stat, 0, 56, 96 if len(stat) < 12 else 72, '#0b0e1f', ink=False)
                if d > 1.1:
                    va = clamp((d - 1.1) / 0.25)
                    pw = t_point[k] if k < len(t_point) else 99
                    for side, v in (('L', values[k][0]), ('R', values[k][1])):
                        sgn = -1 if side == 'L' else 1
                        won = t >= pw + 0.25 and rounds[k][1] in (side, 'B')
                        with at(c, W / 2 + sgn * 270, 690, s=(back(va) if va < 1 else 1.0) * (1.12 if won else 1.0)):
                            label_pill(c, v, 0, 0, 58 if len(v) < 12 else 44, GOLD if won else '#ffffff', '#0b0e1f')
                    # +1 flying to the scoreboard
                    dd = t - pw - 0.0
                    if 0 <= dd < 0.5:
                        for side in ('L', 'R'):
                            if rounds[k][1] in (side, 'B'):
                                sgn = -1 if side == 'L' else 1; q = ease_in(dd / 0.5)
                                text(c, '+1', lerp(W / 2 + sgn * 270, W / 2 + sgn * 80, q), lerp(820, 420, q), 110, GOLD, lw=10, a=1 - q * 0.3)
            # ---- final result
            if in_final:
                d = t - t_final; k = back(clamp(d / 0.35)) if d < 0.35 else 1.0
                if final == 'D':
                    with at(c, W / 2, 760, s=k): plate(c, 0, 0, 640, 170, '#ffffff'); text(c, "IT'S A DRAW", 0, 52, 120, '#0b0e1f', ink=False)
                else:
                    with at(c, W / 2, 640, s=k):
                        poly(c, [(-110, 50), (-135, -70), (-60, -10), (0, -100), (60, -10), (135, -70), (110, 50)], GOLD, lw=8)
                    with at(c, W / 2, 800, s=k): plate(c, 0, 0, 560, 150, GOLD); text(c, 'WINNER', 0, 50, 128, '#0b0e1f', ink=False)
                confetti(c, t, d)
            c.restore()
        return [(0.0, END, draw)]

    def SFX(ctx):
        tw = ctx.tw; words = [C_norm(w) for w, _ in tw]
        out = [{"kind": "whoosh", "t": 0.05}, {"kind": "impact", "t": 0.55}]
        pk = [tw[i][1][0] for i, w in enumerate(words) if w == 'pick'][:1]
        for p in pk: out += [{"kind": "pop", "t": p + q} for q in (0.0, 0.4, 0.8)]
        for i, w in enumerate(words):
            if w == 'round' and i + 1 < len(words) and words[i + 1] in ('one', 'two', 'three'): out.append({"kind": "bang", "t": tw[i][1][0]})
            if w == 'point': out.append({"kind": "reveal", "t": tw[i][1][0] + 0.2})
        d = [tw[i][1][0] for i, w in enumerate(words) if w == 'did']
        if d: out.append({"kind": "cheer", "t": max(0.0, d[-1] - 2.4)})
        return out

    return build, SFX


def C_norm(w):
    import re
    return re.sub(r"[^a-z0-9.]", '', w.lower().replace('’', "'").replace("'", '')).strip('.')
