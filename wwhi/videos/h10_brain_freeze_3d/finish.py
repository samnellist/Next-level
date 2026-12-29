"""Joins the rendered frames, adds captions, labels, music and sound effects -> out/HTG_10_Brain_Freeze_3D.mp4"""
import os, sys, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'pipeline'))
import compose as C
from shots import SH, CUTS, END, D
from PIL import Image
cfg, words, d = C.load(os.path.join(ROOT, 'videos', 'h10_brain_freeze_3d.json')); cfg['total'] = END;
for w in words['words']:  # the aligner gave 'Scientists' no length, so its caption never showed; times read off the voice wave
    if w['w'] == 'Scientists': w['a'], w['b'] = 5.38, 5.92
    elif w['w'] == 'think' : w['a'] = 5.94
cfg['cuts'] = CUTS
s = {k: a for a, b, k in SH}; e = {k: b for a, b, k in SH}
L = lambda txt, a, b, y=430, fill=(255, 212, 0), tc=(20, 15, 10), size=66: dict(kind='label', text=txt, a=a, b=b, y=y, fill=fill, tc=tc, size=size, x=C.W / 2)
cfg['extras'] = [L('ROOF OF YOUR MOUTH', 4.35, e['C_cold'], y=250), L('BLOOD VESSEL', s['V_squeeze'] + .1, 6.8, y=250), L('SQUEEZE!', 6.95, e['V_squeeze'], y=250, fill=(120, 190, 255)),
                 L('SWELL!', 8.45, e['V_swell'], y=250, fill=(255, 70, 50), tc=(255, 255, 255)), L('NERVE', s['C_nerve'] + .5, e['C_nerve'], y=250), L('PRESS YOUR TONGUE UP', 13.7, e['C_press'], y=250, fill=(6, 214, 160), tc=(255, 255, 255))]
cfg['sfx'] = [dict(kind='impact', t=.03), dict(kind='pop', t=s['M_eat'] + .72), dict(kind='pop', t=s['M_eat'] + 1.5), dict(kind='reveal', t=4.3), dict(kind='riser', t=7.2), dict(kind='boom', t=8.2),
              dict(kind='whoosh', t=9.75), dict(kind='impact', t=s['M_ouch'] + .05), dict(kind='pop', t=14.05), dict(kind='sparkle', t=15.2), dict(kind='sparkle', t=s['M_end'] + .75)]
ov = C.Overlay(cfg, words); fr = os.path.join(D, 'frames'); n = int(round(END * 30))
if '--stills' in sys.argv:
    out = os.path.join(D, 'check'); os.makedirs(out, exist_ok=True); src = sys.argv[2]
    for f in sys.argv[3:]: ov.frame(Image.open(os.path.join(D, src, f'{float(f):05.2f}.jpg' if src == 'stills' else f'f{int(float(f) * 30):04d}.jpg')).convert('RGB').resize((C.W, C.H), Image.LANCZOS), float(f)).save(f'{out}/{f}.jpg')
    sys.exit()
miss = [i for i in range(n) if not os.path.exists(f'{fr}/f{i:04d}.jpg')]
if miss: sys.exit(f'{len(miss)} frames missing, first {miss[0]}')
wav = os.path.join(D, 'mix.wav'); C.mix(cfg, wav, CUTS, END); out = os.path.join(ROOT, 'out', cfg['name'] + '.mp4')
enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{C.W}x{C.H}', '-r', '30', '-i', '-', '-i', wav, '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                        '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
for i in range(n): enc.stdin.write(ov.frame(Image.open(f'{fr}/f{i:04d}.jpg').convert('RGB').resize((C.W, C.H), Image.LANCZOS), i / 30).tobytes())
enc.stdin.close(); sys.exit(enc.wait() or print('wrote', out))
