#!/usr/bin/env python3
"""Checks story.txt (and the voice, once it exists) against the numbers of the hits. Run it before voicing.
   python3 scripts/check_story.py <story_dir>
Numbers: mr miro's study of 58 In This Town Shorts on 13 channels, our measurements of the hits (28.11.2026) and
the teardown of 105 hits vs flops of the same 22 channels (29.11.2026, references/itt-retention-2026-11-29).
FAIL lines must be fixed; NOTE lines are judgement calls."""
import json, os, re, sys

story = os.path.abspath(sys.argv[1])
lines = [l.strip() for l in open(os.path.join(story, 'story.txt')) if l.strip()]
text = ' '.join(lines); words = text.split(); n = len(words)
sents = [s.strip() for s in re.findall(r'[^.?!]+[.?!]+["”]?', text) if s.strip()]
low = text.lower(); fails = 0


def say(ok, msg, hard=True):
    global fails
    if not ok and hard: fails += 1
    print(('ok    ' if ok else ('FAIL  ' if hard else 'NOTE  ')) + msg)


say(420 <= n <= 600, f'{n} words (29.11.2026 teardown: hits median 556 words / 133 s, 54 of 62 hits over 100 s; our 210-word Shorts were a third of the genre)')
say(bool(re.match(r'in this (town|world|family|school|city)\b', lines[0].lower())) and len(lines[0].split()) <= 12,
    f'line 1 is the rule, said like it is normal: "{lines[0]}"')
avg = n / max(1, len(sents)); longs = [s for s in sents if len(s.split()) > 14]
say(avg <= 10, f'{avg:.1f} words per sentence on average (keep it under 10: a fast voice needs short sentences)')
for s in longs: say(False, f'long sentence ({len(s.split())} words): "{s}"', hard=False)
say(bool(re.search(r"\b(i|my|me|i'm|we|our)\b", low)), 'first person (the hits are told by "I": my dad, my brother)')
used = {'every lie / shrink': r'\blie|\bshrink', 'secrets turn to mice': r'secret.*\bmice|\bmice.*secret',
        'not allowed to speak': r'(allowed|law).{0,20}\b(speak|talk)', 'smiling is against the law (our first Short)': r'\bsmil'}
for k, pat in used.items():
    if re.search(pat, lines[0].lower()): say(False, f'the rule is already used by others: {k}. Pick a fresh one')
stop = set('in this town the a an is are was of to and my our every you your it its at on for be with that his her their'.split())
key1 = {re.sub(r'\W', '', x.lower()) for x in lines[0].split()} - stop - {''}
tail = ' '.join(lines[-2:]).lower()
hit = sorted(k for k in key1 if k[:4] in tail)  # first 4 letters: "smiling" calls back "smile"
say(bool(hit), f'the ending calls back the first line (44 of 58 hits do): shares {hit or "nothing"} with line 1', hard=False)
cut = int(n * 0.7); acc = 0
for i, l in enumerate(lines):
    acc += len(l.split())
    if acc > cut: print(f'CHECK twist: 70% of the story is word {cut} ("{words[cut]}"), line {i + 1}: "{l}". The twist (the rule flips, '
                       f'or what it really costs) must land in this line or the next one, not in the last two.'); break
print('CHECK stakes: someone risks something for someone else (a friend, a parent, a sibling). Name it in one line, or rewrite.')
print('CHECK jokes: a laugh or a surprise every 3-4 lines (a punch word after a full stop: "Finn doesn\'t have a dog. Shrunk.").')

wp = os.path.join(story, 'voice', 'words.json')
if os.path.exists(wp):
    W = json.load(open(wp)); d = W[-1][1] - W[0][0]; wpm = len(W) / d * 60
    say(230 <= wpm <= 300, f'voice {wpm:.0f} words a minute (hits 244-282; ours was 165 and that is the main gap). Retune: WPM=260 python3 scripts/voice_fx.py <story>')
    say(W[0][0] < 0.35, f'first word at {W[0][0]:.2f} s (the rule is spoken at second zero)')
    say(100 <= d + 1.1 <= 160, f'length {d + 1.1:.1f} s (hits median 133 s; only 4 of 62 hits under 70 s)', hard=False)
    gaps = [(W[i + 1][0] - W[i][1], W[i][2]) for i in range(len(W) - 1)]
    big = [f'{g:.2f}s after "{w_}"' for g, w_ in gaps if g > 0.35]
    say(not big, 'no dead pauses over 0.35 s' + (f': {", ".join(big[:6])}' if big else ''), hard=False)
print(f'RESULT {"PASS" if not fails else f"{fails} FAIL"}')
