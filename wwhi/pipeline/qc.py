"""Quality check for finished Shorts: length, loudness, first-frame motion, 16-frame contact sheet.
  python wwhi/pipeline/qc.py wwhi/out/VIDEO.mp4 [...]"""
import sys, subprocess, json, os
import numpy as np
from PIL import Image


def run(cmd): return subprocess.run(cmd, capture_output=True, text=True).stdout + subprocess.run(cmd, capture_output=True, text=True).stderr


def frame(path, t, w=270):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', path, '-frames:v', '1', '-vf', f'scale={w}:-1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    h = len(raw) // (w * 3)
    return Image.frombytes('RGB', (w, h), raw) if h else None


for p in sys.argv[1:]:
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
    ebu = subprocess.run(['ffmpeg', '-nostats', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    lufs = [l for l in ebu.splitlines() if l.strip().startswith('I:')]
    f0, f1 = frame(p, 0.0), frame(p, 0.3)
    motion = float(np.abs(np.asarray(f0, float) - np.asarray(f1, float)).mean()) if f0 and f1 else 0
    busy = float(np.asarray(f0, float).std()) if f0 else 0
    frames = [frame(p, dur * i / 16) for i in range(16)]
    sheet = Image.new('RGB', (270 * 8, frames[0].height * 2))
    for i, f in enumerate(frames): sheet.paste(f, ((i % 8) * 270, (i // 8) * f.height))
    out = os.path.splitext(p)[0] + '_qc.jpg'; sheet.save(out, quality=82)
    flags = []
    if not 17 <= dur <= 30: flags.append('LENGTH')
    if lufs and not -16.5 <= float(lufs[-1].split()[1]) <= -13.5: flags.append('LOUDNESS')
    if motion < 2: flags.append('STATIC_OPENING')
    if busy < 25: flags.append('EMPTY_FIRST_FRAME')
    print(f"{os.path.basename(p)}: {dur:.1f}s | {lufs[-1].strip() if lufs else '?'} LUFS | first-frame motion {motion:.1f} | detail {busy:.0f} | "
          f"{'OK' if not flags else 'CHECK: ' + ', '.join(flags)} | sheet {out}")
