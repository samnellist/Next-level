#!/usr/bin/env python3
"""voice/narration.wav -> voice/words.json [[start, end, word], ...] and voice/words.txt (numbered list).
   python3 scripts/words.py <story_dir>
whisper.cpp hears the timings; the words themselves are the story's own (whisper writes "20" for "twenty",
the captions must not). Shots are timed with w(i) = start of word i from words.txt."""
import difflib, json, os, re, subprocess, sys

story = os.path.abspath(sys.argv[1]); vd = os.path.join(story, 'voice')
wav = os.path.join(vd, 'narration.wav')
model = os.environ.get('WHISPER_MODEL', os.path.expanduser('~/.cache/in-this-town-3d/models/ggml-large-v3-turbo-q5_0.bin'))
if not os.path.exists(model): sys.exit(f'No whisper model at {model}: set WHISPER_MODEL (any ggml model works, large-v3-turbo is best)')
base = os.path.join(vd, 'whisper')
subprocess.run(['whisper-cli', '-m', model, '-f', wav, '-l', 'en', '-ml', '1', '-sow', '-oj', '-of', base, '-np', '-t', '8'],
               check=True, capture_output=True)
toks = []
for s in json.load(open(base + '.json'))['transcription']:
    tx = s['text']; a = s['offsets']['from'] / 1000; b = s['offsets']['to'] / 1000
    if not tx.strip() or tx.strip().startswith('['): continue
    if toks and not tx.startswith(' '): toks[-1][2] += tx.strip(); toks[-1][1] = b  # "'s", "?" glue to the word
    else: toks.append([a, b, tx.strip()])

script = open(os.path.join(story, 'story.txt')).read().split()
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower().replace('’', "'"))
A = [norm(x) for x in script]; B = [norm(t[2]) for t in toks]
times = [None] * len(A); matched = 0
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(a=A, b=B, autojunk=False).get_opcodes():
    if tag == 'equal' or (tag == 'replace' and i2 - i1 == j2 - j1):
        for k in range(i2 - i1): times[i1 + k] = (toks[j1 + k][0], toks[j1 + k][1])
        if tag == 'equal': matched += i2 - i1
    elif tag == 'replace':  # e.g. "twenty years" heard as "20 years" -> spread the heard time over the written words
        a, b, n = toks[j1][0], toks[j2 - 1][1], i2 - i1
        for k in range(n): times[i1 + k] = (a + (b - a) * k / n, a + (b - a) * (k + 1) / n)
for i in range(len(times)):  # words whisper missed: between their neighbours
    if times[i] is None:
        j = i
        while j < len(times) and times[j] is None: j += 1
        a = times[i - 1][1] if i > 0 else 0.0
        b = times[j][0] if j < len(times) else a + 0.3 * (j - i)
        for k in range(i, j): times[k] = (a + (b - a) * (k - i) / (j - i), a + (b - a) * (k - i + 1) / (j - i))

words = [[round(t[0], 3), round(t[1], 3), s] for t, s in zip(times, script)]
json.dump(words, open(os.path.join(vd, 'words.json'), 'w'))
lines = []
for i, (a, b, s) in enumerate(words):
    lines.append(f'{i:4d}  {a:6.2f}  {s}' + ('   <- sentence ends' if re.search(r'[.?!]["”]?$', s) else ''))
open(os.path.join(vd, 'words.txt'), 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
print(f'WORDS {len(words)}, heard exactly {matched} ({100 * matched / max(1, len(words)):.0f}%), voice ends at {words[-1][1]:.2f} s')
if matched < 0.85 * len(words): print('WARNING: the recording does not follow story.txt word for word; fix story.txt to match what was said')
