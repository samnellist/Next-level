"""voice.py <story_dir>: story.txt (one line = one beat) -> out/narration.wav + out/timing.json. Free Kokoro voice."""
import json, os, re, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
S = sys.argv[1]; M = os.path.expanduser('~/.cache/in-this-town-phone/models/')
speed = float(os.environ.get('SPEED', '1.2')); voice = os.environ.get('VOICE', 'am_adam')
lines = [l.strip() for l in open(os.path.join(S, 'story.txt')) if l.strip()]
k = Kokoro(M + 'kokoro-v1.0.onnx', M + 'voices-v1.0.bin'); out = []; T = []; t = 0.0; words = 0
for i, l in enumerate(lines):
    a, r = k.create(l, voice=voice, speed=speed, lang='en-us')
    loud = np.where(np.abs(a) > 0.012)[0]; a = a[max(0, loud[0] - 400): loud[-1] + 1200]
    d = len(a) / r; W = l.split(); words += len(W)
    # word times: shared out by length, with extra after punctuation
    w = [len(re.sub(r'\W', '', x)) + 1.5 + (3 if x[-1] in '.!?,' and j < len(W) - 1 else 0) for j, x in enumerate(W)]
    c = np.concatenate([[0], np.cumsum(w)]) / sum(w) * d
    T.append(dict(text=l, start=t, end=t + d, words=[[x, t + c[j], t + c[j + 1]] for j, x in enumerate(W)]))
    gap = 0.14; out += [a, np.zeros(int(gap * r), dtype=a.dtype)]; t += d + gap
os.makedirs(os.path.join(S, 'out'), exist_ok=True); a = np.concatenate(out); a = a / np.abs(a).max() * 0.9
sf.write(os.path.join(S, 'out/narration.wav'), a, r); json.dump(dict(lines=T, end=t + 1.2), open(os.path.join(S, 'out/timing.json'), 'w'))
print(f'{len(lines)} lines, {words} words, {t:.1f}s, {words / t * 60:.0f} words a minute')
