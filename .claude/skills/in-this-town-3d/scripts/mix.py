#!/usr/bin/env python3
"""Voice + music bed + sound effects -> voice/mix.wav (48 kHz stereo). make.sh final runs it.
   python3 scripts/mix.py <story_dir>
Reads voice/narration.wav and voice/sounds.json (written by `make.sh <story> sounds`).
The bed sits about 6 LU under (before ducking) the voice and ducks a little more while someone speaks, like the hits
(their quietest moments are only 9-13 dB under the voice: the music never stops)."""
import json, os, re, subprocess, sys

SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
story = os.path.abspath(sys.argv[1]); vd = os.path.join(story, 'voice')
voice = os.path.join(vd, 'narration.wav'); S = json.load(open(os.path.join(vd, 'sounds.json')))
end = float(S['end'])


def lufs(path):
    out = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[0-9.]+) LUFS', out)[-1])


inputs = ['-i', voice]; chains = []; mixes = ['[v]']
chains.append(f'[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={end:.3f},asplit=2[v][key]')
k = 1
if S.get('music'):
    mp = os.path.join(SK, 'music', S['music'] + '.mp3')
    g = (lufs(voice) - 6.0) - lufs(mp) + float(S.get('music_gain', 0.0))
    inputs += ['-stream_loop', '-1', '-i', mp]
    # MUSIC_OFF in short.py: the bed cuts out (a story beat like "the music stopped") and comes back hard
    off = ''.join(f",volume='if(between(t,{a:.3f},{b:.3f}),0,1)':eval=frame" for a, b in S.get('music_off', []))
    chains.append(f'[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{end:.3f},volume={g:.1f}dB,'
                  f'afade=t=in:d=0.4,afade=t=out:st={max(0, end - 1.2):.3f}:d=1.2' + off + '[m0]')
    chains.append('[m0][key]sidechaincompress=threshold=0.04:ratio=3:attack=30:release=450:makeup=1[m]')
    mixes.append('[m]'); k += 1
else:
    chains.append('[key]anullsink')
by_file = {}
for t, name, gain in S['cues']:
    if t >= end: continue
    by_file.setdefault(name, []).append((t, gain))
for name, cues in by_file.items():
    p = os.path.join(SK, 'sfx', name + '.mp3')
    if not os.path.exists(p): print('missing sound, skipped:', name, '(scripts/sfx.py list)'); continue
    inputs += ['-i', p]
    labels = [f'[s{k}_{i}]' for i in range(len(cues))]
    chains.append(f'[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit={len(cues)}' + ''.join(labels) if len(cues) > 1
                  else f'[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo{labels[0]}')
    for i, (t, gain) in enumerate(cues):
        ms = int(round(t * 1000))
        chains.append(f'{labels[i]}volume={gain - 4:.1f}dB,adelay={ms}|{ms}[c{k}_{i}]'); mixes.append(f'[c{k}_{i}]')
    k += 1
chains.append(''.join(mixes) + f'amix=inputs={len(mixes)}:normalize=0:duration=first,atrim=0:{end:.3f},alimiter=limit=0.95[out]')
out = os.path.join(vd, 'mix.wav')
fc = os.path.join(vd, 'mix_filter.txt'); open(fc, 'w').write(';\n'.join(chains))
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *inputs, '-filter_complex_script', fc, '-map', '[out]', '-ar', '48000', out], check=True)
n = sum(len(v) for v in by_file.values())
print(f'MIX {out}  {end:.2f} s, music {S.get("music")}, {n} effects ({sum(len(v) for k_, v in by_file.items() if k_.startswith("step"))} footsteps)')
