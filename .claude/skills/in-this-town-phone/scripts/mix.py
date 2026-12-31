"""mix.py <story_dir>: picture + voice + music + sounds -> out/<name>.mp4. sounds.json: {"music": "playful", "cues": [[line, offset, "boing", dB], ...]}"""
import json, os, subprocess, sys
S = os.path.abspath(sys.argv[1]); O = S + '/out'; L = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../in-this-town-3d')
T = json.load(open(O + '/timing.json')); C = json.load(open(O + '/cuts.json')); J = json.load(open(S + '/sounds.json')); end = T['end']
cues = [(T['lines'][l]['start'] + o, n, g) for l, o, n, g in J['cues']]
cues += [(max(0, c - .12), 'whoosh', -17) for c in C['cuts'][1:] if all(abs(c - q[0]) > .25 for q in cues)]
inp = ['-i', O + '/picture.mp4', '-i', O + '/narration.wav', '-stream_loop', '-1', '-i', f"{L}/music/{J['music']}.mp3"]; f = ['[1:a]aresample=48000,loudnorm=I=-15:TP=-2,aresample=48000[v]', f'[2:a]aresample=48000,loudnorm=I=-31:TP=-6,aresample=48000,atrim=0:{end},afade=t=out:st={end - 1}:d=1[m]']; mix = '[v][m]'
for i, (t, n, g) in enumerate(cues): inp += ['-i', f'{L}/sfx/{n}.mp3']; f.append(f'[{i + 3}:a]aresample=48000,volume={g}dB,adelay={int(max(0, t) * 1000)}:all=1[s{i}]'); mix += f'[s{i}]'
f.append(f'{mix}amix=inputs={len(cues) + 2}:normalize=0:duration=longest,atrim=0:{end},alimiter=limit=0.89[a]'); out = f'{O}/{os.path.basename(S)}.mp4'
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *inp, '-filter_complex', ';'.join(f), '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(end), '-movflags', '+faststart', out], check=True); print(out, os.path.getsize(out) // 1024, 'KB')
