"""Align a script's phrases to detected speech segments (no ASR needed)."""
import re

def phrases(script):
    # split after , . ? ! : … keeping punctuation
    parts = re.split(r'(?<=[,.?!:…])\s+', script.strip())
    out = []
    for p in parts:
        # split '3… 2… 1… jump.' style runs further
        out += [q for q in re.split(r'(?<=…)\s*', p) if q.strip()]
    return [p.strip() for p in out if p.strip()]

def _len(p): return max(3, len(re.sub(r'[^A-Za-z0-9]', '', p)) + 2)

def align(script, segs, maxg=4):
    P = phrases(script); S = segs
    tot_c = sum(_len(p) for p in P); tot_t = sum(b - a for a, b in S)
    r = tot_t / tot_c
    n, m = len(P), len(S)
    INF = 1e18
    dp = [[INF] * (m + 1) for _ in range(n + 1)]; bk = [[None] * (m + 1) for _ in range(n + 1)]
    dp[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            if dp[i][j] >= INF: continue
            for a in range(1, maxg + 1):
                if i + a > n: break
                for b in range(1, maxg + 1):
                    if j + b > m: break
                    if a > 1 and b > 1: continue
                    exp = sum(_len(p) for p in P[i:i + a]) * r
                    act = S[j + b - 1][1] - S[j][0]
                    c = (exp - act) ** 2 / max(exp, 0.3) + 0.15 * (a - 1) + 0.25 * (b - 1)
                    if dp[i][j] + c < dp[i + a][j + b]:
                        dp[i + a][j + b] = dp[i][j] + c; bk[i + a][j + b] = (i, j)
    i, j = n, m; groups = []
    while (i, j) != (0, 0):
        pi, pj = bk[i][j]
        groups.append((S[pj][0], S[j - 1][1], P[pi:i], pi)); i, j = pi, pj
    groups.reverse()
    return groups, P

def phrase_times(groups):
    """start time of each phrase index (phrases sharing a segment get proportional times)"""
    t = {}
    for a, b, ps, pi in groups:
        L = sum(_len(p) for p in ps); acc = 0
        for k, p in enumerate(ps):
            t[pi + k] = a + (b - a) * acc / L; acc += _len(p)
    return t
