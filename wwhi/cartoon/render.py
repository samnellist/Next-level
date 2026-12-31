"""Render a cartoon WWHI Short.

  python render.py 02_everyone_jumps                 # full MP4 -> out/
  python render.py 02_everyone_jumps --stills 3,10,20  # PNG/JPG check frames (with overlays)

Each video has videos/<key>/scenes.py defining:
  build(ctx) -> list of (t0, t1, draw_fn(c, lt, t))   and optional  SFX = [...]
ctx.T('words in script') gives the time that phrase starts (from the voice word timings).
"""
import os, sys, json, re, subprocess, importlib.util, time
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'pipeline'))
import toon
import compose as C
from config import ROOT, OUT, W, H, FPS


class Ctx:
    def __init__(self, cfg, words):
        self.cfg = cfg; self.words = words; self.vend = words['dur']
        self.tw = C.align_words(cfg['script'], words['words'])
        self.total = round(self.vend + cfg.get('endcard', 1.8), 2)   # short end card: viewers swipe at the end

    def T(self, phrase, nth=0, end=False):
        want = [C.norm(w) for w in phrase.split()]
        ns = [C.norm(w) for w, _ in self.tw]; hits = 0
        for i in range(len(ns) - len(want) + 1):
            if ns[i:i + len(want)] == want:
                if hits == nth:
                    return self.tw[i + len(want) - 1][1][1] if end else self.tw[i][1][0]
                hits += 1
        raise KeyError(phrase)


def load(key, v2=False):
    cfgp = os.path.join(ROOT, 'videos', key + '.json')
    cfg, words, d = C.load(cfgp)
    spec = importlib.util.spec_from_file_location('scenes_' + key, os.path.join(ROOT, 'videos', key, 'scenes.py'))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    ctx = Ctx(cfg, words); ctx.v2 = v2
    shots = mod.build(ctx)
    if v2:
        cfg['flash'] = False; cfg['audio'] = 'real'
        if hasattr(mod, 'MUSIC_MUTE'): cfg['music_mute'] = mod.MUSIC_MUTE(ctx)
    cfg['total'] = ctx.total
    cfg['cuts'] = [a for a, b, f in shots[1:]]
    cfg['sfx'] = getattr(mod, 'SFX', lambda ctx: [])(ctx) if callable(getattr(mod, 'SFX', None)) else getattr(mod, 'SFX', [])
    cfg['extras'] = getattr(mod, 'EXTRAS', lambda ctx: [])(ctx) if callable(getattr(mod, 'EXTRAS', None)) else []
    return cfg, words, d, shots, ctx


def draw_raw(shots, t, idx=None):
    for i, (a, b, fn) in enumerate(shots):
        if (idx is None and (a <= t < b or i == len(shots) - 1)) or idx == i:
            F = toon.Frame(); fn(F.c, t - a, t)
            return np.ascontiguousarray(toon.to_rgb(F.image())).astype(np.float32)


TR = 0.14   # transition half-length (s)


def hblur(img, dx):
    """cheap horizontal motion blur + shift"""
    out = np.zeros_like(img); n = 6
    for k in range(n):
        out += np.roll(img, int(dx * (0.6 + 0.4 * k / (n - 1))), axis=1)
    return out / n


def zoom_img(img, z):
    if abs(z - 1) < 1e-3: return img
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    cw, ch = W / z, H / z; x0, y0 = (W - cw) / 2, (H - ch) / 2
    return np.asarray(im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))).astype(np.float32)


_post = {}


def post(img, t):
    """v2 finish: soft vignette + fine film grain"""
    if 'v' not in _post:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H * 0.45) / (H * 0.7)) ** 2)
        _post['v'] = (1 - 0.28 * np.clip(d - 0.35, 0, 1) ** 1.5)[..., None]
        _post['g'] = [np.random.default_rng(i).normal(0, 4.0, (H // 2, W // 2, 1)).astype(np.float32) for i in range(6)]
    g = _post['g'][int(t * 24) % 6].repeat(2, 0).repeat(2, 1)
    return img * _post['v'] + g


def draw(shots, t, v2=False):
    if not v2:
        return Image.fromarray(np.clip(draw_raw(shots, t), 0, 255).astype(np.uint8))
    cuts = [a for a, b, f in shots[1:]]
    img = None
    for ci, cut in enumerate(cuts):
        if abs(t - cut) < TR:
            kind = 'zoom' if ci % 3 == 2 else ('whipL' if ci % 2 else 'whipR')
            before = t < cut
            u = (t - (cut - TR)) / TR if before else (t - cut) / TR     # 0..1 within each half
            idx = ci if before else ci + 1
            base = draw_raw(shots, t, idx)
            if kind.startswith('whip'):
                sgn = -1 if kind == 'whipL' else 1
                dx = (sgn * W * 0.5 * toon.ease_in(u)) if before else (-sgn * W * 0.5 * (1 - toon.ease_out(u)))
                img = hblur(base, dx)
            else:
                img = zoom_img(base, 1 + 0.5 * toon.ease_in(u)) if before else zoom_img(base, 1 + 0.35 * (1 - toon.ease_out(u)))
                fade = (1 - abs(t - cut) / TR) * 0.35
                img = img * (1 - fade) + 255 * fade
            break
    if img is None: img = draw_raw(shots, t)
    return Image.fromarray(np.clip(post(img, t), 0, 255).astype(np.uint8))


def talk_env(d):
    """mouth openness from the voice track (per 1/30 s), for Max's lip-sync"""
    import soundfile as sf
    a, sr = sf.read(os.path.join(d, 'voice.wav'), dtype='float32')
    hop = sr // FPS
    e = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop, hop)])
    e = e / (np.percentile(e, 95) + 1e-9)
    e = np.convolve(e, [0.25, 0.5, 0.25], 'same')
    def f(t):
        i = int(t * FPS)
        if i < 0 or i >= len(e): return 0.0
        v = float(e[i]); return 0.0 if v < 0.12 else min(1.0, v)
    return f


def main():
    key = sys.argv[1]; v2 = '--classic' not in sys.argv   # upgraded style is the default; --classic = old look
    tag = sys.argv[sys.argv.index('--tag') + 1] if '--tag' in sys.argv else ''
    cfg, words, d, shots, ctx = load(key, v2)
    if v2:
        import max2d; max2d.TALK = talk_env(d)
    ov = C.Overlay(cfg, words)
    if '--stills' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--stills') + 1].split(',')]
        sd = os.path.join(ROOT, d, 'stills') if not os.path.isabs(d) else os.path.join(d, 'stills'); os.makedirs(sd, exist_ok=True)
        paths = []
        for t in ts:
            p = os.path.join(sd, f'{key}{tag}_{t:05.2f}.jpg'); ov.frame(draw(shots, t, v2), t).save(p, quality=90); paths.append(p)
        print('\n'.join(paths)); return
    dur = ov.dur; nfr = int(round(dur * FPS))
    wav = os.path.join(d, f'mix{tag}.wav'); C.mix(cfg, wav, cfg['cuts'], dur)
    os.makedirs(OUT, exist_ok=True); out = os.path.join(OUT, cfg['name'] + tag + '.mp4')
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-i', wav, '-c:v', 'libx264', '-crf', '23', '-preset', 'slow', '-pix_fmt', 'yuv420p',
                            '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    t0 = time.time()
    jobs = int(sys.argv[sys.argv.index('--jobs') + 1]) if '--jobs' in sys.argv else 1   # --jobs 3 = draw on 3 cores, same frames
    global _one
    def _one(k):
        t = k / FPS
        return ov.frame(draw(shots, t, v2), t).tobytes()
    if jobs > 1:
        import multiprocessing as mp
        with mp.get_context('fork').Pool(jobs) as pool:
            for i in range(0, nfr, jobs * 8):   # small batches keep memory low
                for fr in pool.map(_one, range(i, min(nfr, i + jobs * 8)), chunksize=1): enc.stdin.write(fr)
    else:
        for k in range(nfr): enc.stdin.write(_one(k))
    enc.stdin.close(); enc.wait()
    print(f'wrote {out}  ({nfr} frames, {time.time() - t0:.0f}s)')


if __name__ == '__main__':
    main()
