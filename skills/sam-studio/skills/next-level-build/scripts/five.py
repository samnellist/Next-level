"""One change, five sport apps, no half-finished jobs.

  python five.py apply <folder> <edit.json> [--write]   same edit in every sport, all or nothing (without --write it only checks)
  python five.py drift <folder> [function]              functions that should match in all five but don't
  python five.py build <folder>                         compile the source files into dist/ and check each one parses

edit.json: [{"find": "...", "replace": "...", "only": ["cricket"]}]    "only" is optional
In find/replace use {sport} {Sport} {SPORT} where the sport's name goes: the code calls the same thing CricketApp, FootballApp...
Each find must match exactly once in each app, or nothing is written."""
import collections, difflib, json, os, re, subprocess, sys
SP = ['cricket', 'football', 'rugby', 'hockey', 'golf']
OPEN = '<script type="text/babel" data-presets="react">'; BABEL = re.compile(r'<script[^>]*babel\.min\.js[^>]*></script>\n?')
def fill(t, s): return t.replace('{sport}', s).replace('{Sport}', s.capitalize()).replace('{SPORT}', s.upper())
def src(d, s):
    t = open(f'{d}/{s}.html', encoding='utf8', newline='').read()
    if OPEN not in t: sys.exit(f'{s}.html is a compiled copy, not the source. Find the source branch first.')
    return t


def apply(d, e, write=False):
    E = json.load(open(e)); T = {s: src(d, s) for s in SP}; N = dict(T); bad = []
    for i, x in enumerate(E):
        for s in x.get('only', SP):
            f = fill(x['find'], s); n = N[s].count(f)
            if n != 1: bad.append(f'edit {i + 1}, {s}: found {n} times, needs exactly 1')
            else: N[s] = N[s].replace(f, fill(x['replace'], s))
    if bad: sys.exit('NOTHING WRITTEN:\n' + '\n'.join(bad))
    for s in SP: a = sum(l[0] in '+-' and l[:3] not in ('+++', '---') for l in difflib.unified_diff(T[s].splitlines(), N[s].splitlines(), lineterm='', n=0)); print(f'{s}: {a} lines change')
    if not write: print('Checked only. Add --write to save.'); return
    for s in SP: open(f'{d}/{s}.html', 'w', encoding='utf8', newline='').write(N[s])
    print('Saved. Now: build, then smoke.js.')


def funcs(t, s):
    L = t[t.index(OPEN):].split('\n'); out = {}; i = 0
    while i < len(L):
        m = re.match(r'(?:async )?function (\w+)', L[i])
        if m:
            j = i
            while j < len(L) and L[j].rstrip() != '}' and not (j == i and L[j].rstrip().endswith('}')): j += 1
            b = '\n'.join(L[i:j + 1]); n = lambda q: q.replace(s.upper(), '{SPORT}').replace(s.capitalize(), '{Sport}').replace(s, '{sport}'); out[n(m[1])] = n(b); i = j
        i += 1
    return out
def drift(d, name=None):
    F = {s: funcs(src(d, s), s) for s in SP}; all_ = collections.Counter(k for f in F.values() for k in f); same = 0; bad = []
    for k in all_:
        if name and k != name: continue
        g = collections.defaultdict(list); [g[F[s].get(k)].append(s) for s in SP]
        if len(g) == 1: same += 1; continue
        bad.append((k, g))
    for k, g in sorted(bad, key=lambda x: x[0]): print(k + ': ' + ' | '.join(('missing in ' if b is None else 'same in ') + ', '.join(v) for b, v in g.items()))
    if name and bad:
        v = [b for b in bad[0][1] if b]; print('\n'.join(difflib.unified_diff(v[0].split('\n'), v[1].split('\n'), lineterm='', n=1)) if len(v) > 1 else '')
    print(f'{same} functions match in all five, {len(bad)} differ. A difference can be right (golf has no team); check before "fixing" one.')


def build(d):
    b = f'{d}/node_modules/.bin/esbuild'; os.makedirs(f'{d}/dist', exist_ok=True)
    if not os.path.exists(b): subprocess.run(['npm', 'i', '--no-save', '--silent', 'esbuild'], cwd=d, check=True)
    for s in SP:
        t = src(d, s); i = t.index(OPEN); j = t.index('</script>', i); r = subprocess.run([b, '--loader=jsx', '--target=es2017', '--minify', '--legal-comments=none'], input=t[i + len(OPEN):j], capture_output=True, text=True)
        if r.returncode: sys.exit(f'{s} does not compile:\n{r.stderr[:1500]}')
        o, n = BABEL.subn('', t[:i] + '<script>' + r.stdout.replace('</script', '<\\/script') + t[j:])
        if n != 1: sys.exit(f'{s}: expected one Babel tag, found {n}')
        open(f'{d}/dist/{s}.html', 'w', encoding='utf8').write(o); print(f'{s}: built, {len(o) // 1024} KB')


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if x != '--write']; w = '--write' in sys.argv
    if len(a) == 3 and a[0] == 'apply': apply(a[1], a[2], w)
    elif len(a) in (2, 3) and a[0] == 'drift': drift(*a[1:])
    elif len(a) == 2 and a[0] == 'build': build(a[1])
    else: sys.exit(__doc__)
