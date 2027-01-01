"""make_audio.py: writes the original music beds (music/) and extra sounds (sfx/). All made from maths, so they are free to use."""
import os, subprocess, numpy as np
R = 44100; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); rng = np.random.default_rng(3)
def save(a, p): a = np.tanh(a / np.abs(a).max() * 1.2) * .85; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(R), '-ac', '1', '-i', '-', '-b:a', '160k', os.path.join(D, p)], input=a.astype(np.float32).tobytes(), check=True)
T = lambda s: np.arange(int(s * R)) / R
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def verb(x, s=1.2, g=.35): n = rng.standard_normal(int(s * R)) * np.exp(-T(s) * 5 / s); N = len(x) + len(n); y = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(lp(n, 6), N), N); return np.pad(x, (0, len(n))) + y / np.abs(y).max() * np.abs(x).max() * g
def key(m, s, soft=1): t = T(s); f = hz(m) * (1 + .003 * np.sin(2 * np.pi * 4.5 * t)); ph = 2 * np.pi * np.cumsum(f) / R; return (np.sin(ph) + .4 * np.sin(2 * ph) * np.exp(-t * 5) + .16 * np.sin(4 * ph) * np.exp(-t * 9)) * np.exp(-t * 2.2 * soft) * np.minimum(1, t / .006) * np.minimum(1, (s - t) / .02)
def kick(): t = T(.28); return np.sin(2 * np.pi * (48 * t + 9 * (1 - np.exp(-t * 32)))) * np.exp(-t * 11)
def snare(): t = T(.2); return (rng.standard_normal(len(t)) * .7 + np.sin(2 * np.pi * 190 * t)) * np.exp(-t * 22)
def hat(d=60): t = T(.09); n = rng.standard_normal(len(t)); return (n - lp(n, 5)) * np.exp(-t * d)
def bed(bpm, chords, tune, drums, bass=1, bars=8):
    b = 60 / bpm; out = np.zeros(int((bars * 4 * b + 1) * R))
    def put(x, at, g): i = int(at * b * R); x = x[:len(out) - i]; out[i:i + len(x)] += x * g
    for bar in range(bars):
        o = bar * 4; c = chords[bar % len(chords)]
        for h in (0, 1.5, 2.5): [put(key(n, b * 1.3), o + h, .2) for n in c]
        if bass: [put(key(c[0] - 24, b * .9, .6), o + h, .55) for h in (0, 1.5, 2, 3.5)]
        for i, n in enumerate(tune[bar % len(tune)]):
            if n: put(key(n, b * .9, 1.6), o + i * .5, .3)
        for h, w in drums: put({'k': kick, 's': snare, 'h': hat}[w](), o + h, {'k': .9, 's': .32, 'h': .13}[w])
    n = int(bars * 4 * b * R); out[:len(out) - n] += out[n:]; return out[:n]
groove = [(0, 'k'), (1, 's'), (1.75, 'k'), (2.5, 'k'), (3, 's')] + [(i / 2, 'h') for i in range(8)]
save(bed(112, [[65, 69, 72, 76], [64, 67, 71, 74], [62, 65, 69, 72], [67, 71, 74, 77]], [[84, 0, 81, 0, 79, 81, 0, 76], [0, 79, 0, 76, 74, 0, 71, 0], [77, 0, 76, 0, 74, 72, 0, 69], [0, 71, 74, 0, 79, 0, 77, 74]], groove), 'music/bounce.mp3')
save(bed(112, [[57, 60, 64], [57, 60, 65], [56, 59, 64], [57, 60, 64]], [[69, 0, 0, 72, 0, 0, 71, 0], [69, 0, 0, 65, 0, 0, 64, 0], [68, 0, 0, 71, 0, 0, 74, 0], [72, 0, 71, 0, 69, 0, 0, 0]], [(0, 'k'), (.5, 'k'), (2, 'k'), (2.5, 'k')] + [(i / 4, 'h') for i in range(16)]), 'music/worry.mp3')
t = T(1.6); save(verb(np.sin(2 * np.pi * (42 * t + 10 * (1 - np.exp(-t * 16)))) * np.exp(-t * 3.2) + lp(rng.standard_normal(len(t)), 60) * np.exp(-t * 9) * 3, 1.8, .5), 'sfx/boom.mp3')
fail = np.concatenate([lp(np.sign(np.sin(2 * np.pi * np.cumsum(hz(m) * (1 + .012 * np.sin(2 * np.pi * 6 * T(d)) * (d > .5))) / R)), 14) * np.minimum(1, T(d) / .03) * np.minimum(1, (d - T(d)) / .06) for m, d in ((58, .28), (57, .28), (56, .28), (55, .95))]); save(verb(fail, .6, .2), 'sfx/fail.mp3')
t = T(.9); save(np.sin(2 * np.pi * np.cumsum(200 + 1500 * (t / .9) ** 2) / R) * .4 * (t / .9) + np.concatenate([lp(rng.standard_normal(len(t)), 4)]) * (t / .9) ** 2, 'sfx/rewind.mp3')
beat = np.zeros(int(1.7 * R))
for a, g in ((0, 1), (.24, .7), (.85, 1), (1.09, .7)): x = kick() * g; i = int(a * R); beat[i:i + len(x)] += x
save(lp(beat, 20), 'sfx/heartbeat.mp3')
sp = np.zeros(int(1.2 * R))
for i, m in enumerate((84, 88, 91, 96, 100)): x = key(m, .7, 2); j = int(i * .06 * R); sp[j:j + len(x)] += x
save(verb(sp, 1, .3), 'sfx/sparkle.mp3')
t = T(7); n = rng.standard_normal(len(t)); w = lp(n, 90) * 5 * (1 + .5 * np.sin(2 * np.pi * .7 * t)) + (lp(n, 9) - lp(n, 26)) * (.5 + .5 * np.sin(2 * np.pi * .33 * t)); save(w * np.minimum(1, t / .4) * np.minimum(1, (7 - t) / .8), 'sfx/wind.mp3')
# growl, bounce, swish, blast
t = T(1.9); f = 52 + 16 * np.sin(np.pi * t / 1.9) + 3 * np.sin(2 * np.pi * 5 * t); ph = np.cumsum(f) / R; g = (2 * (ph % 1) - 1) * (.55 + .45 * np.sin(2 * np.pi * 23 * t)) + lp(rng.standard_normal(len(t)), 30) * 3 * (.5 + .5 * np.sin(2 * np.pi * 27 * t)); save(verb(lp(g, 16) * np.sin(np.pi * t / 1.9) ** .6, 1, .3), 'sfx/growl.mp3')
t = T(.16); save(np.sin(2 * np.pi * (95 * t + 3.2 * (1 - np.exp(-t * 60)))) * np.exp(-t * 26) + lp(rng.standard_normal(len(t)), 8) * np.exp(-t * 90) * .7, 'sfx/bounce.mp3')
t = T(.5); n = rng.standard_normal(len(t)); save((lp(n, 3) - lp(n, 14)) * np.minimum(1, t / .05) * np.exp(-t * 9), 'sfx/swish.mp3')
t = T(1.3); save(verb(np.sin(2 * np.pi * np.cumsum(70 + 1500 * np.exp(-t * 14)) / R) * np.exp(-t * 5) + lp(rng.standard_normal(len(t)), 7) * np.exp(-t * 8) * 1.3, 1.6, .5), 'sfx/blast.mp3')
print('ok')
