"""mix.py <story_dir>: picture + voice + music + sounds -> out/<name>.mp4 and out/<name>_no_music.mp4.
sounds.json: {"music": [[first line, "bounce"], [9, "worry"], [17, null], ...], "cues": [[line, seconds after it starts, "boom", dB], ...]}"""
import json, os, subprocess, sys
S = os.path.abspath(sys.argv[1]); O = S + '/out'; L = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
T = json.load(open(O + '/timing.json')); C = json.load(open(O + '/cuts.json')); J = json.load(open(S + '/sounds.json')); end = T['end']; at = lambda l: T['lines'][l]['start'] if l else 0
cues = [(at(l) + o, n, g) for l, o, n, g in J['cues']]
cues += [(max(0, c - .12), 'whoosh', -15) for c in C['cuts'][1:] if all(abs(c - q[0]) > .25 for q in cues)]
def go(name, music):
    inp = ['-i', O + '/picture.mp4', '-i', O + '/narration.wav']; f = ['[1:a]aresample=48000,loudnorm=I=-15:TP=-2,aresample=48000[v]']; mix = '[v]'; n = 2
    M = J['music'] if music else []
    for i, (l, m) in enumerate(M):
        if not m: continue
        a, b = at(l), at(M[i + 1][0]) if i + 1 < len(M) else end; inp += ['-stream_loop', '-1', '-i', f'{L}/music/{m}.mp3']
        f.append(f'[{n}:a]aresample=48000,loudnorm=I=-23:TP=-6,aresample=48000,atrim=0:{b - a:.3f},afade=t=out:st={max(0, b - a - .25):.3f}:d=0.25,adelay={int(a * 1000)}:all=1[m{n}]'); mix += f'[m{n}]'; n += 1
    for t, s, g in cues: inp += ['-i', f'{L}/sfx/{s}.mp3']; f.append(f'[{n}:a]aresample=48000,volume={g}dB,adelay={int(max(0, t) * 1000)}:all=1[m{n}]'); mix += f'[m{n}]'; n += 1
    f.append(f'{mix}amix=inputs={n - 1}:normalize=0:duration=longest,atrim=0:{end},alimiter=limit=0.8:level=0[a]'); out = f'{O}/{name}.mp4'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *inp, '-filter_complex', ';'.join(f), '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(end), '-movflags', '+faststart', out], check=True); print(out, os.path.getsize(out) // 1024, 'KB')
b = os.path.basename(S); go(b, True); go(b + '_no_music', False)
