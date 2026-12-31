#!/usr/bin/env python3
"""voice/narration_raw.wav -> voice/narration.wav in the hits' voice: fast, a little high, no dead pauses.
   python3 scripts/voice_fx.py <story_dir>            (voice.py runs it; run it again to retune, it is free)
   VOICE_STYLE=fast (default) | calm (the raw voice, pauses only trimmed)
   WPM=260 target pace (the hits measure 244-282 words a minute, normal talk is ~150)
   PITCH=1.12 how much higher (1.0 = none; 1.12 is about two semitones, the "Roblox voice" of the hits)
How: long pauses are cut to 0.09 s, then asetrate raises pitch and speed together (the classic sped-up voice),
then atempo sets the rest of the pace without touching the pitch."""
import os, re, subprocess, sys

story = os.path.abspath(sys.argv[1]); vd = os.path.join(story, 'voice')
raw = os.path.join(vd, 'narration_raw.wav'); out = os.path.join(vd, 'narration.wav')
if not os.path.exists(raw):
    if not os.path.exists(out): sys.exit(f'No {raw}: run scripts/voice.py first (or save a recording there)')
    os.rename(out, raw)  # a recording saved as narration.wav becomes the raw take
style = os.environ.get('VOICE_STYLE', 'fast')
target = float(os.environ.get('WPM', '260')); pitch = float(os.environ.get('PITCH', '1.12'))
n_words = len(open(os.path.join(story, 'story.txt')).read().split())


def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)


def ff(af, src, dst):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-af', af, '-ar', '48000', '-ac', '1', dst], check=True)


tight = os.path.join(vd, 'narration_tight.wav')
gap = 0.09 if style == 'fast' else 0.25
ff(f'silenceremove=stop_periods=-1:stop_duration={gap + 0.05}:stop_threshold=-42dB:stop_silence={gap}:detection=rms,'
   'adelay=60', raw, tight)
d0, d1 = dur(raw), dur(tight)
wpm0 = n_words / d1 * 60
if style == 'fast':
    total = max(1.0, target / wpm0)                 # never slow a voice down
    p = min(pitch, total) if pitch >= 1 else pitch  # the pitch step also speeds up; do not overshoot the pace with it
    tempo = min(1.6, max(0.85, total / p))
    ff(f'asetrate={48000 * p:.0f},aresample=48000,atempo={tempo:.4f}', tight, out)
else:
    os.replace(tight, out); p, tempo = 1.0, 1.0
if os.path.exists(tight): os.remove(tight)
d2 = dur(out)
print(f'VOICE_FX {style}: {d0:.2f} s raw -> {d1:.2f} s without long pauses ({wpm0:.0f} wpm) -> {d2:.2f} s '
      f'at {n_words / d2 * 60:.0f} wpm (pitch x{p:.2f}, tempo x{tempo:.2f})')
if n_words / d2 * 60 < 230 and style == 'fast': print('NOTE: slower than the hits (244-282 wpm); raise WPM or VOICE_SPEED')
