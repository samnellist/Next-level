"""Shot list for h10 (no Blender needed). Times come from the voice word timings."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'build', 'h10_brain_freeze_3d')
END = round(json.load(open(os.path.join(D, 'words.json')))['dur'] + .15, 2)
f = lambda x: round(x * 30) / 30
_s = [(0, 'M_hook'), (1.27, 'M_eat'), (3.4, 'C_cold'), (5.6, 'V_squeeze'), (7.9, 'V_swell'), (9.5, 'C_nerve'), (11.1, 'C_feel'), (12.2, 'M_ouch'), (13.0, 'C_press'), (15.8, 'V_calm'), (16.95, 'M_relief'), (17.95, 'M_end')]
SH = [(f(t), f(_s[i + 1][0]) if i + 1 < len(_s) else END, k) for i, (t, k) in enumerate(_s)]
CUTS = [a for a, b, k in SH[1:]]
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def seg(t): return max(i for i, (a, b, k) in enumerate(SH) if t >= a - 1e-6)
