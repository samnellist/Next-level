"""Head To Head v3: stats-only battle cards (fast to make, clean look).

Two portrait cards (full AI pictures cropped into glowing frames, no cut-outs), a VS badge, and stat rows that build up
one by one under the cards, each lighting up its winner, with a running score and a WINNER/DRAW stamp at the end.

json needs: names [L, R], stats [[LABEL, L_text, R_text, L_num|null, R_num|null, 'L'|'R'|'B'], ...],
            winner 'L'|'R'|'D', final_phrase (words that start the result line, e.g. "Final score").
Story videos (parts 1 and 2): left_img / right_img can be a list of [image, focus] steps, one for the opening, one per stat and
one for the final (a short list holds its last picture). Optional json: "start_score" [L, R] carries a score over,
"part" shows a badge ("PART 1"), and winner "P" ends on a "PART 2 DECIDES IT" stamp ("final_stamp") instead of a result.
Each stat row appears when the voice says its LABEL (first word must be spoken as written)."""
import math, random, os
import skia
from toon import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLUE, RED, GOLD, NAVY = '#2f7bff', '#ff3b3b', '#ffd400', '#070a1c'
SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
_cache = {}


def load(path):
    if path not in _cache: _cache[path] = skia.Image.open(os.path.join(ROOT, path))
    return _cache[path]


def norm(w):
    import re
    return re.sub(r"[^a-z0-9]", '', w.lower())


def card(c, im, x, y, w, h, colr, name, t, focus=(0.5, 0.35), grey=0.0, glow_a=0.6, rot=0.0, s=1.0):
    """portrait card: picture cropped to fill, glowing border, name banner, light sweep"""
    with at(c, x, y, rot=rot, s=s):
        r = skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), 30, 30)
        gp = skia.Paint(AntiAlias=True); gp.setImageFilter(skia.ImageFilters.DropShadowOnly(0, 0, 28, 28, col(colr, glow_a)))
        c.drawRRect(r, gp)
        c.save(); c.clipRRect(r, doAntiAlias=True)
        k = max(w / im.width(), h / im.height()); iw, ih = im.width() * k, im.height() * k
        ox = -w / 2 - (iw - w) * focus[0]; oy = -h / 2 - (ih - h) * focus[1]
        p = skia.Paint(AntiAlias=True)
        if grey > 0:
            g = grey; m = [1 - g + g * .3, g * .59, g * .11, 0, 0, g * .3, 1 - g + g * .59, g * .11, 0, 0, g * .3, g * .59, 1 - g + g * .11, 0, 0, 0, 0, 0, 1, 0]
            p.setColorFilter(skia.ColorFilters.Matrix(m))
        c.drawImageRect(im, skia.Rect(ox, oy, ox + iw, oy + ih), SAMP, p)
        # colour wash + bottom fade for the name
        pp = skia.Paint(AntiAlias=True); pp.setShader(skia.GradientShader.MakeLinear([(0, h * 0.05), (0, h / 2)], [col('#000000', 0.0), col('#000000', 0.85)]))
        c.drawRect(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), pp)
        # light sweep every ~3 s
        q = ((t * 0.33) % 1) * 2.4 - 0.7
        sp = skia.Paint(AntiAlias=True); sp.setShader(skia.GradientShader.MakeLinear([(w * (q - 0.25), -h / 2), (w * (q + 0.05), h / 2)], [col('#ffffff', 0), col('#ffffff', 0.28), col('#ffffff', 0)]))
        c.drawRect(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), sp)
        c.restore()
        c.drawRRect(r, paint(colr, stroke=9))
        text(c, name, 0, h / 2 - 34, 62 if len(name) < 10 else 48, '#ffffff', lw=8)


def tick(c, x, y, s, colr):
    circle(c, x, y, 22 * s, colr, lw=4, cel=False)
    line(c, [(x - 10 * s, y + 1 * s), (x - 3 * s, y + 9 * s), (x + 11 * s, y - 8 * s)], 5 * s, '#0b0e1f')


def make(left_img, right_img, focus=((0.5, 0.35), (0.5, 0.35)), hook_bg=None):
    def build(ctx):
        cfg = ctx.cfg; END = ctx.total; tw = ctx.tw
        names, stats, final = cfg['names'], cfg['stats'], cfg['winner']
        words = [norm(w) for w, _ in tw]

        def find(phrase, after=0.0):
            want = [norm(x) for x in phrase.split()]
            for i in range(len(words) - len(want) + 1):
                if words[i:i + len(want)] == want and tw[i][1][0] >= after: return tw[i][1][0]
            return None
        t_pick = find('pick') or 2.0
        t_stat = []; last = t_pick
        for s in stats:
            tt = find(s[0].split()[0], last) or (last + 2.5); t_stat.append(tt); last = tt + 0.1
        t_final = find(cfg.get('final_phrase', 'final score'), last) or (END - 3)
        t_win = [ (t_stat[i + 1] - 0.45 if i + 1 < len(stats) else t_final - 0.3) for i in range(len(stats))]
        steps = [0.0] + t_stat + [t_final]

        def picture(src, fc, t):
            """current (image, focus, seconds since it changed); src is one path or a list of [path, focus] steps"""
            if isinstance(src, str): return load(src), fc, 9.0
            n = max(i for i, a in enumerate(steps) if t >= a); n = min(n, len(src) - 1)
            changed = n > 0 and src[n][0] != src[n - 1][0]
            return load(src[n][0]), src[n][1], (t - steps[n]) if changed else 9.0
        HB = load(hook_bg) if hook_bg else None

        def score(t):
            l, r = cfg.get('start_score', (0, 0))
            for i, s in enumerate(stats):
                if t >= t_win[i]:
                    if s[5] in ('L', 'B'): l += 1
                    if s[5] in ('R', 'B'): r += 1
            return l, r

        def draw(c, lt, t):
            # ---- background: navy, drifting grid, team glows, particles
            vgrad(c, '#0b1030', NAVY)
            for i in range(-2, 14):
                x = (i * 110 + t * 20) % (W + 220) - 110
                line(c, [(x, 0), (x - 300, H)], 2, '#ffffff', 0.04)
            rgrad(c, 120, 520, 700, BLUE, '#00000000') if False else None
            for (x, colr) in ((140, BLUE), (W - 140, RED)):
                gp = skia.Paint(AntiAlias=True); gp.setShader(skia.GradientShader.MakeRadial((x, 620), 620, [col(colr, 0.38), col(colr, 0.0)]))
                c.drawRect(skia.Rect(0, 0, W, H), gp)
            r = random.Random(2)
            for i in range(36):
                q = (t * r.uniform(0.05, 0.14) + r.random()) % 1
                c.drawCircle(r.uniform(0, W), H * (1 - q), r.uniform(2, 4.5), paint('#ffffff', 0.5 * math.sin(q * math.pi)))
            # hook backdrop (first second only)
            if HB is not None and t < 1.2:
                a = 1 - clamp((t - 0.7) / 0.5)
                k = max(W / HB.width(), H / HB.height()) * (1.15 - 0.1 * t); iw, ih = HB.width() * k, HB.height() * k
                p = skia.Paint(); p.setAlphaf(a * 0.55); c.drawImageRect(HB, skia.Rect((W - iw) / 2, (H - ih) / 2, (W + iw) / 2, (H + ih) / 2), SAMP, p)
            # ---- shake on the opening slam and on each win
            sh = 0
            for ti in [0.18] + t_win + [t_final]:
                d = t - ti
                if 0 <= d < 0.3: sh = max(sh, (1 - d / 0.3) * 16)
            c.save(); c.translate(math.sin(t * 90) * sh, math.cos(t * 77) * sh)
            # ---- cards
            CW, CH, CY = 476, 570, 515
            kin = ease_out(clamp(t / 0.18))
            in_final = t >= t_final; kf = ease(clamp((t - t_final) / 0.5))
            for side, src, nm, colr, fc in (('L', left_img, names[0], BLUE, focus[0]), ('R', right_img, names[1], RED, focus[1])):
                im, fc, fresh = picture(src, fc, t)
                sgn = -1 if side == 'L' else 1
                x = W / 2 + sgn * 262 + sgn * (1 - kin) * 260
                y = CY + 7 * math.sin(t * 1.8 + (0 if side == 'L' else 1.4))
                grey, rot, s_, ga, cc = 0.0, sgn * 1.5 * math.sin(t * 1.2), 1.0, 0.55, colr
                # pulse when this side wins a stat
                for i, tw_ in enumerate(t_win):
                    d = t - tw_
                    if 0 <= d < 0.6 and stats[i][5] in (side, 'B'): s_ *= 1 + 0.06 * math.sin(d / 0.6 * math.pi); ga = 1.0
                if fresh < 0.3: s_ *= 1 + 0.08 * (1 - fresh / 0.3)
                if in_final:
                    if final == 'P': ga = 0.9
                    elif final == 'D': cc = GOLD; ga = 0.9
                    elif final == side: s_ *= 1 + 0.07 * kf; cc = GOLD; ga = 1.0
                    else: grey = kf; rot = sgn * 6 * kf; s_ *= 1 - 0.06 * kf
                card(c, im, x, y, CW, CH, cc, nm, t, fc, grey, ga, rot, s_)
                if fresh < 0.22:   # white flash when the picture changes
                    with at(c, x, y, rot=rot, s=s_): rrect(c, -CW / 2, -CH / 2, CW, CH, 30, '#ffffff', lw=0, cel=False, a=0.8 * (1 - fresh / 0.22))
                if in_final and final not in ('D', side) and kf > 0.3 and False:
                    with at(c, x, y, rot=rot):
                        for (a0, a1) in (((-120, -200), (30, 40)), ((30, 40), (-60, 250)), ((30, 40), (160, 120))):
                            line(c, [a0, a1], 5, '#ffffff', 0.8 * kf)
            # ---- VS badge
            kv = back(clamp((t - 0.12) / 0.25)) if t > 0.12 else 0
            if kv > 0:
                with at(c, W / 2, CY + 10, s=kv * (1 + 0.05 * math.sin(t * 7))):
                    glow(c, 0, 0, 150, GOLD, 0.55)
                    poly(c, [(28, -130), (-50, 8), (4, 8), (-28, 130), (54, -22), (0, -22)], GOLD, lw=6)
                    text(c, 'VS', 0, 44, 130, '#ffffff', lw=14)
            # ---- running score
            l, r_ = score(t)
            for side, v, colr in (('L', l, BLUE), ('R', r_, RED)):
                sgn = -1 if side == 'L' else 1; pop = 1.0
                for i, tw_ in enumerate(t_win):
                    d = t - tw_
                    if 0 <= d < 0.3 and stats[i][5] in (side, 'B'): pop = 1 + 0.5 * (1 - d / 0.3)
                with at(c, W / 2 + sgn * 70, 862, s=pop * clamp(t / 0.3)):
                    rrect(c, -48, -50, 96, 100, 20, colr, lw=5, cel=False); text(c, str(v), 0, 0, 80, '#ffffff', lw=6)
            # ---- pick countdown (rows area is empty then)
            if t_pick <= t < (t_stat[0] if t_stat else t_pick + 1.4):
                q = t - t_pick; n = 3 - int(q / 0.4)
                label_pill(c, 'PICK A SIDE!', W / 2, 1080, 72, GOLD)
                if n > 0: big_number(c, str(n), W / 2, 1230, 120, '#ffffff', s_=1 + 0.35 * (1 - (q % 0.4) / 0.4))
            # ---- stat rows
            n = len(stats); RH = min(76, 372 / max(1, n)); y0 = 958
            for i, s in enumerate(stats):
                d = t - t_stat[i]
                if d < 0: continue
                a = clamp(d / 0.25); y = y0 + i * RH + (1 - ease_out(a)) * 60
                won = t >= t_win[i]; w_ = s[5]
                rrect(c, 40, y - RH / 2 + 4, W - 80, RH - 8, 16, '#11163a', lw=0, cel=False, a=0.85 * a)
                label_pill(c, s[0], W / 2, y, max(32, int(RH * 0.5)), '#ffffff', '#0b0e1f', a=a)
                # bars from the middle outwards
                if s[3] is not None and s[4] is not None:
                    m = max(s[3], s[4]) or 1; kb = ease_out(clamp((d - 0.15) / 0.6))
                    for side, v, colr in (('L', s[3], BLUE), ('R', s[4], RED)):
                        sgn = -1 if side == 'L' else 1; bw = 300 * v / m * kb
                        dim = 0.35 if won and w_ not in (side, 'B') else 1.0
                        x0 = W / 2 + sgn * 120
                        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(min(x0, x0 + sgn * bw), y - RH * 0.22, max(x0, x0 + sgn * bw), y + RH * 0.22), 10, 10), paint(colr, a * dim))
                for side, txt in (('L', s[1]), ('R', s[2])):
                    sgn = -1 if side == 'L' else 1
                    win_side = won and w_ in (side, 'B')
                    colr = GOLD if win_side else ('#ffffff' if not won else '#6b7096')
                    fs_ = int(min(RH * 0.62, 520 / max(4, len(txt)))); fs_ = max(28, fs_)
                    text(c, txt, W / 2 + sgn * 390, y, fs_, colr, lw=7, a=a, align='center')
            # ---- final stamp
            if in_final:
                d = t - t_final; k = back(clamp(d / 0.3)) if d < 0.3 else 1.0
                if final == 'P':
                    with at(c, W / 2, CY, s=k * (1 + 0.03 * math.sin(t * 8)), rot=-6): label_pill(c, cfg.get('final_stamp', 'PART 2 DECIDES IT'), 0, 0, 100, GOLD)
                elif final == 'D':
                    with at(c, W / 2, CY, s=k, rot=-8): label_pill(c, "IT'S A DRAW", 0, 0, 110, GOLD)
                else:
                    sgn = -1 if final == 'L' else 1; x = W / 2 + sgn * 262
                    with at(c, x, CY - 345, s=k):
                        poly(c, [(-90, 40), (-110, -55), (-48, -8), (0, -80), (48, -8), (110, -55), (90, 40)], GOLD, lw=7)
                    with at(c, x, CY + 40, s=k, rot=-10): label_pill(c, 'WINNER', 0, 0, 90, GOLD)
                if final != 'P':
                    from vs2 import confetti; confetti(c, t, d)
            # ---- part badge (once the hook pill has gone)
            if cfg.get('part') and t > 2.6 and not (in_final and final != 'P'):
                with at(c, W / 2, 150, s=back(clamp((t - 2.6) / 0.3)) if t < 2.9 else 1.0): label_pill(c, cfg['part'], 0, 0, 72, GOLD)
            c.restore()
        return [(0.0, END, draw)]

    def SFX(ctx):
        cfg = ctx.cfg; tw = ctx.tw; words = [norm(w) for w, _ in tw]
        def find(w, after=0):
            for i, x in enumerate(words):
                if x == norm(w) and tw[i][1][0] >= after: return tw[i][1][0]
        out = [{"kind": "whoosh", "t": 0.0}, {"kind": "impact", "t": 0.18}]
        tp = find('pick')
        if tp: out += [{"kind": "pop", "t": tp + q} for q in (0, 0.4, 0.8)]
        last = tp or 0
        for s in cfg['stats']:
            tt = find(s[0].split()[0], last)
            if tt: out.append({"kind": "pop", "t": tt}); last = tt + 0.1
        tf = find(cfg.get('final_phrase', 'final score').split()[0], last)
        if tf: out += [{"kind": "boom", "t": tf}, {"kind": "cheer", "t": tf + 0.2}][:1 if cfg['winner'] == 'P' else 2]
        return out

    return build, SFX
