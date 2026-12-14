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
        self.total = round(self.vend + 2.9, 2)

    def T(self, phrase, nth=0, end=False):
        want = [C.norm(w) for w in phrase.split()]
        ns = [C.norm(w) for w, _ in self.tw]; hits = 0
        for i in range(len(ns) - len(want) + 1):
            if ns[i:i + len(want)] == want:
                if hits == nth:
                    return self.tw[i + len(want) - 1][1][1] if end else self.tw[i][1][0]
                hits += 1
        raise KeyError(phrase)


def load(key):
    cfgp = os.path.join(ROOT, 'videos', key + '.json')
    cfg, words, d = C.load(cfgp)
    spec = importlib.util.spec_from_file_location('scenes_' + key, os.path.join(ROOT, 'videos', key, 'scenes.py'))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    ctx = Ctx(cfg, words)
    shots = mod.build(ctx)
    cfg['total'] = ctx.total
    cfg['cuts'] = [a for a, b, f in shots[1:]]
    cfg['sfx'] = getattr(mod, 'SFX', lambda ctx: [])(ctx) if callable(getattr(mod, 'SFX', None)) else getattr(mod, 'SFX', [])
    cfg['extras'] = getattr(mod, 'EXTRAS', lambda ctx: [])(ctx) if callable(getattr(mod, 'EXTRAS', None)) else []
    return cfg, words, d, shots, ctx


def draw(shots, t):
    for i, (a, b, fn) in enumerate(shots):
        if a <= t < b or i == len(shots) - 1:
            F = toon.Frame(); fn(F.c, t - a, t)
            return Image.fromarray(np.ascontiguousarray(toon.to_rgb(F.image())))


def main():
    key = sys.argv[1]
    cfg, words, d, shots, ctx = load(key)
    ov = C.Overlay(cfg, words)
    if '--stills' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--stills') + 1].split(',')]
        sd = os.path.join(ROOT, d, 'stills') if not os.path.isabs(d) else os.path.join(d, 'stills'); os.makedirs(sd, exist_ok=True)
        paths = []
        for t in ts:
            p = os.path.join(sd, f'{key}_{t:05.2f}.jpg'); ov.frame(draw(shots, t), t).save(p, quality=90); paths.append(p)
        print('\n'.join(paths)); return
    dur = ov.dur; nfr = int(round(dur * FPS))
    wav = os.path.join(d, 'mix.wav'); C.mix(cfg, wav, cfg['cuts'], dur)
    os.makedirs(OUT, exist_ok=True); out = os.path.join(OUT, cfg['name'] + '.mp4')
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-i', wav, '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                            '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    t0 = time.time()
    for k in range(nfr):
        t = k / FPS
        enc.stdin.write(ov.frame(draw(shots, t), t).tobytes())
    enc.stdin.close(); enc.wait()
    print(f'wrote {out}  ({nfr} frames, {time.time() - t0:.0f}s)')


if __name__ == '__main__':
    main()
