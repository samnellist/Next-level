"""Start-line kit for the sprint video: solved poses, blocks, speaker, starting gun, card, timing board, inner ear."""
import math, copy
import numpy as np, bpy
from mathutils import Vector, Matrix
import stage as S
from human import *
from sdf import *
R = math.radians
PADS = dict(L=(.115, .60), R=(-.115, .88))        # front and rear foot plate: (x, y of the plate centre); start line at y 0, runners face -Y

def solve(h, base, tgt, free, y, lift, hipw=.02):
    """adjust joint angles so named points hit world targets. tgt = [(bone, end, (x,y,z))], free = [(key, index)]"""
    def make(u):
        p = copy.deepcopy(base)
        for (k, i), a in zip(free, u):
            if i is None: p[k] = p.get(k, 0) + a
            else: q = list(tuple(p.get(k, (0, 0, 0))) + (0, 0, 0))[:3]; q[i] += a; p[k] = tuple(q)
        return p
    def err(u):
        h.pose(make(u[:-2]), at=(0, y + u[-2]), lift=lift + u[-1]); e = []
        for b, n, t in tgt: e += list((h.world(b, n) - Vector(t)) * 100)
        return np.array(e + list(np.array(u[:-2]) * hipw) + [u[-2] * 20, u[-1] * 20])
    n = len(free); st = np.array([1.] * n + [.01, .01]); x = np.zeros(n + 2); e = err(x); lam = .01
    for _ in range(40):                                                    # damped Gauss-Newton with steps big enough for single-precision matrices
        Jm = np.stack([(err(x + st * (np.arange(n + 2) == i)) - e) / st[i] for i in range(n + 2)], 1) * st; dx = np.linalg.solve(Jm.T @ Jm + lam * np.eye(n + 2), -Jm.T @ e); dx = np.clip(dx, -15, 15) * st; e2 = err(x + dx)
        if e2 @ e2 < e @ e: done = (e @ e - e2 @ e2) < 1e-4 * (e @ e); x, e, lam = x + dx, e2, lam * .3
        else: lam *= 6; done = lam > 1e4
        if done: break
    return make(x[:-2]), (0, y + x[-2]), lift + x[-1], float(np.abs(e[:3 * len(tgt)]).max())

LEGS = [(k + s, i) for s in 'LR' for k, i in (('thigh', 0), ('thigh', 1), ('knee', None))]; ARMS = [(k + s, i) for s in 'LR' for k, i in (('arm', 0), ('arm', 1), ('elbow', None))]
FT = dict(L=((.115, .635, .205), (.115, .520, .085)), R=((-.115, .925, .235), (-.115, .815, .105)))      # ankle and toe points when the soles sit on the plates
def poses(h):
    feet = [('foot' + s, n, FT[s][n]) for s in 'LR' for n in (0, 1)]; hands = [('hand' + s, 1, (x,   .060, -.024)) for s, x in (('L', .26), ('R', -.26))]
    st = dict(pitch=62, lean=38, head=(-34, 0), thighL=(122, 0), kneeL=88, footL=-10, thighR=(82, 0), kneeR=62, footR=-10, armL=(92, 4), armR=(92, 4), elbowL=6, elbowR=6, handL=0, handR=0)
    out = {}; out['set'] = solve(h, st, feet + hands, LEGS + ARMS + [('footL', None), ('footR', None)], .47, -.02)
    pu = dict(pitch=50, lean=18, head=(-26, 0), thighL=(75, 0), kneeL=60, footL=-20, thighR=(22, 0), kneeR=30, footR=-30, armL=(-30, 12), armR=(70, 10), elbowL=50, elbowR=70)
    out['push'] = solve(h, pu, feet, LEGS + [('footL', None), ('footR', None)], .10, .0)
    ex = dict(pitch=44, lean=8, head=(-24, 0), thighL=(6, 0), kneeL=10, footL=-34, thighR=(110, 0), kneeR=95, footR=5, armL=(95, 8), armR=(-70, 14), elbowL=80, elbowR=70)
    out['drive'] = solve(h, ex, [f for f in feet if f[0] == 'footL'], [q for q in LEGS if q[0][-1] == 'L'] + [('footL', None)], -.22, .0)
    return out

def start_table(h, P, n=13):
    """the push out of the blocks, solved step by step so the shoes stay on the plates. Returns fn(u): u 0 = first twitch, .20 = rear foot leaves, .36 = front foot leaves"""
    T = []; feet = lambda ss: [('foot' + s, n_, FT[s][n_]) for s in ss for n_ in (0, 1)]
    for i in range(n):
        u = .36 * i / (n - 1); a, b, k = ('set', 'push', u / .20) if u <= .20 else ('push', 'drive', (u - .20) / .16); k = ease(k) if a == 'set' else k; m = mix(P[a][0], P[b][0], k); y = P[a][1][1] + (P[b][1][1] - P[a][1][1]) * k; l = P[a][2] + (P[b][2] - P[a][2]) * k; ss = 'LR' if u <= .20 else 'L'
        T.append(solve(h, m, feet(ss), [q for q in LEGS if q[0][-1] in ss] + [('foot' + s, None) for s in ss], y, l)[:3])
    D0 = -T[-1][1][1]
    def fn(u, x=0.):
        """-> dict for Human.pose"""
        if u < .36:
            q = max(0, u) / .36 * (n - 1); i = min(n - 2, int(q)); a, b, k = T[i], T[i + 1], q - i; return dict(pose=mix(a[0], b[0], k), at=(x, a[1][1] + (b[1][1] - a[1][1]) * k), lift=a[2] + (b[2] - a[2]) * k)
        w = u - .36; dist = 3.7 * w + 3.4 * (w - .9 * (1 - math.exp(-w / .9))); v = 3.7 + 3.4 * (1 - math.exp(-w / .9)); ph = .77 + dist / (stride_len(v) * .86); g = gait(ph, 5.5 + v * .4); g['pitch'] = 25 + 20 * math.exp(-w / .9); [g.__setitem__('thigh' + q, (g['thigh' + q][0] + .62 * g['pitch'], 1)) for q in 'LR']; g['head'] = (-30 - 8 * math.exp(-w), g['head'][1]); k = min(1, w / .14); p = mix(T[-1][0], g, ease(k)); l0 = T[-1][2]
        h.pose(p); ground = -min(h.soles()) * h.k; return dict(pose=p, at=(x, -D0 - dist), lift=l0 * (1 - ease(k)) + (ground + gait_lift(ph, v) * .7) * ease(k))
    return fn

def blocks(x, led=(.02, .02, .02)):
    """aluminium rail, two angled foot plates with a sensor light"""
    al = S.mat('alu', (.55, .57, .60), rough=.35, metal=.8); rb = S.mat('plate', (.02, .02, .025), rough=.8, bump=.4, bscale=300); O = [S.box('rail', (.07, 1.05, .03), (x, .72, .022), al, .006), S.box('foot', (.26, .05, .02), (x, .26, .016), al, .005), S.box('foot', (.26, .05, .02), (x, 1.2, .016), al, .005)]
    for s, (px, _) in PADS.items():
        a, t = np.array(FT[s][0]), np.array(FT[s][1]); d = a - t; d /= np.linalg.norm(d); ang = math.degrees(math.atan2(d[2], d[1])); nrm = np.array([0, -math.sin(R(ang)), math.cos(R(ang))]); c = (a + t) / 2 - nrm * .072; c[2] = max(c[2], .095); c[0] = x + px
        O += [S.box('pad', (.125, .235, .016), c, rb, .005, (ang, 0, 0)), S.box('padb', (.115, .22, .014), c - nrm * .015, al, .004, (ang, 0, 0)), S.box('strut', (.036, .038, max(.05, c[2])), (c[0] * .6 + x * .4, c[1] + .035, c[2] / 2), al, .004), S.box('arm', (abs(px) + .03, .03, .03), (x + px / 2, c[1] + .035, .04), al, .004)]
    return O

def speaker(x, y=1.85, k=1.):
    d = S.mat('spk', (.022, .024, .03), rough=.55, bump=.3, bscale=400); g = S.mat('spkrim', (.35, .36, .38), rough=.3, metal=.7); cm = S.mat('cone', (.045, .045, .05), rough=.7); e = S.link(bpy.data.objects.new('speaker', None)); e.location = (x, y, 0); e.scale = (k,) * 3
    O = [S.box('cab', (.34, .26, .44), (0, 0, .23), d, .02)]
    a = np.linspace(0, 2 * np.pi, 60); 
    for r, z, w in ((.125, .175, .010), (.052, .375, .006)): O.append(S.obj('rim', *mesh(lambda p, r=r, z=z, w=w: torus(p, (0, -.133, z), r, w, axis=1), ((-.15, .15), (-.15, -.115), (z - .15, z + .15)), .004)[:2], g))
    cone = S.sculpt('cone', lambda p: np.abs(p[1] - (-.012 - .035 * (1 - np.clip(L(p[0], p[2]) / .118, 0, 1)) * -1) ) - .004 + np.maximum(0, L(p[0], p[2]) - .118) , ((-.13, .13), (-.05, .05), (-.13, .13)), .004, cm); dome = S.ball('dome', .036, S.mat('dome', (.10, .10, .11), rough=.35), (0, .018, 0), (1, .6, 1)); dome.parent = cone; cone.location = (0, -.128, .175)
    O += [cone, S.ball('tweet', .042, cm, (0, -.128, .375), (1, .4, 1)), S.box('badge', (.05, .004, .012), (.12, -.132, .43), S.mat('led', (.05, .9, .2), emit=2.))]
    for o in O: o.parent = e
    e['cone'] = 1; return e, cone

def wave_mat():
    m = bpy.data.materials.get('wave')
    if m: return m
    m = bpy.data.materials.new('wave'); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; N.remove(N['Principled BSDF']); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (.35, .85, 1, 1); e.inputs[1].default_value = 1.6; tr = N.new('ShaderNodeBsdfTransparent'); s = N.new('ShaderNodeMixShader'); oi = N.new('ShaderNodeObjectInfo'); nt.links.new(oi.outputs['Alpha'], s.inputs[0]); nt.links.new(tr.outputs[0], s.inputs[1]); nt.links.new(e.outputs[0], s.inputs[2]); nt.links.new(s.outputs[0], N['Material Output'].inputs[0]); return m
def waves(at, t0, t1, speed=1.6, gap=.22, n=5, axis='y', rmax=2.2, th=.012, arc=None, start=.12):
    """sound rings leaving a speaker (slowed down): widening circles, fading as they go"""
    out = []; a = np.linspace(*(R(arc[0]), R(arc[1])) if arc else (0, 2 * math.pi), 72)
    for i in range(n):
        o = S.tube('ring', np.c_[np.cos(a), np.sin(a) if axis == 'z' else a * 0, np.sin(a) if axis == 'y' else a * 0], th, wave_mat(), k=8); o.visible_shadow = False
        for f in range(round(t0 * 30), round(t1 * 30) + 1):
            u = (f / 30 - t0 - i * gap) * speed; on = 0 < u < rmax; r = start + u * (.42 if axis == 'y' else 1) if on else .001; o.scale = (r,) * 3; o.location = Vector(at) + Vector((0, -u if axis == 'y' and on else 0, 0)); o.color = (1, 1, 1, max(0, .95 * (1 - u / rmax)) if on else 0)
            for c in ('scale', 'location', 'color'): o.keyframe_insert(c, frame=f)
        out.append(o)
    return out

SEG = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abcdfg'}
class Board:
    """trackside timing display. set(text, colour, frame)"""
    def __init__(s, at, yaw=0, k=1., title='REACTION TIME', limit=True):
        s.e = S.link(bpy.data.objects.new('board', None)); bk = S.mat('bcase', (.012, .013, .018), rough=.35, coat=.3); off = S.mat('segoff', (.035, .035, .04), rough=.6); C = dict(r=S.mat('segr', (1, .0, .0), emit=.9), g=S.mat('segg', (.02, 1, .12), emit=1.2), w=S.mat('segw', (1, .62, .10), emit=1.5)); wt = S.mat('btxt', (.92, .92, .92), emit=.6); s.O = []
        def add(o): o.parent = s.e; s.O.append(o); return o
        add(S.box('case', (1.72, .14, 1.12), (0, 0, 1.0), bk, .03)); add(S.box('frame', (1.80, .10, 1.20), (0, .035, 1.0), S.mat('bframe', (.45, .47, .50), rough=.3, metal=.8), .03)); [add(S.box('leg', (.07, .07, .5), (x, .03, .22), S.mat('bframe', None), .01)) for x in (-.7, .7)]
        add(S.text(title, .17, wt, (0, -.078, 1.43))); limit and add(S.text('LIMIT  0.100', .15, wt, (0, -.078, .555)))
        s.dig = []; w, h, t = .23, .46, .042
        for i, x in enumerate((-.60, -.21, .12, .45)):
            G = {}
            for n, (dx, dz, hor) in dict(a=(0, h / 2, 1), b=(w / 2, h / 4, 0), c=(w / 2, -h / 4, 0), d=(0, -h / 2, 1), e=(-w / 2, -h / 4, 0), f=(-w / 2, h / 4, 0), g=(0, 0, 1)).items():
                sz = (w - t * .7, .012, t) if hor else (t, .012, h / 2 - t * .7); G[n] = {c: add(S.box('seg', sz, (x + dx + .05 * dz, -.076 - (.004 if c != 'off' else 0), 1.0 + dz), m, .006)) for c, m in dict(C, off=off).items()}
            s.dig.append(G)
        s.dot = {c: add(S.box('dot', (.05, .012, .05), (-.405, -.080, .775), m, .008)) for c, m in C.items()}; s.e.location = at; s.e.rotation_euler = (0, 0, R(yaw)); s.e.scale = (k,) * 3; s.last = None
    def set(s, val, col, f):
        T_ = f'{val:.3f}'.replace('.', ''); 
        if (T_, col) == s.last: return
        s.last = (T_, col)
        for ch, G in zip(T_, s.dig):
            for n, M in G.items():
                for c, o in M.items():
                    if c != 'off': o.hide_render = not (c == col and n in SEG[ch]); o.keyframe_insert('hide_render', frame=f)
        for c, o in s.dot.items(): o.hide_render = c != col; o.keyframe_insert('hide_render', frame=f)

def gun_hand(skin=(.60, .30, .185), sleeve=(.75, .76, .78)):
    """electronic starting gun in a gripping hand, barrel along +X, 1 unit = 11 cm; returns the parent empty and the trigger light"""
    e = S.link(bpy.data.objects.new('gunE', None)); gx = lambda z: -.02 - .22 * z
    def gf(p):
        d = box(p, (.42, 0, .20), (.62, .12, .15), .07); d = smin(d, box([p[0] + .22 * p[2], p[1], p[2]], (-.02, 0, -.28), (.15, .10, .42), .06), .04); d = smin(d, np.maximum(np.abs(L(p[0] - .27, p[2] + .02) - .15) - .026, np.abs(p[1]) - .045), .02); d = np.minimum(d, box(p, (.40, 0, .365), (.42, .045, .03), .02)); return cut(d, cap(p, (.99, 0, .20), (1.3, 0, .20), .075), .01)
    def gc(p): c = np.repeat([(.60, .62, .65)], len(p[0]), 0).astype(float); c[(p[2] < -.02) & (p[0] < .20)] = (.02, .02, .024); c[p[2] > .335] = (.02, .02, .024); c[(p[0] > .55) & (p[0] < .66)] = (.85, .05, .03); return c
    def hf(p):
        d = ell(p, (-.16, .02, -.22), (.16, .19, .28)); d = smin(d, cap(p, (-.22, .02, -.32), (-.44, .04, -.95), .135, .125), .10)
        for z in (-.20, -.355, -.51): c = gx(z); d = smin(d, chain(p, [(c - .10, -.13, z), (c + .08, -.165, z), (c + .195, -.10, z), (c + .20, .05, z)], [.072, .076, .070, .058], .01), .012)
        d = smin(d, chain(p, [(-.12, -.12, -.06), (.08, -.165, -.02), (.20, -.115, -.01), (.245, -.03, -.01)], [.07, .068, .060, .048], .01), .014); return smin(d, chain(p, [(-.18, .10, -.10), (-.02, .155, .03), (.16, .155, .06)], [.085, .072, .055], .01), .03)
    def sf(p): return np.maximum(cap(p, (-.36, .035, -.72), (-.75, .06, -1.85), .20, .27) + .012 * np.sin(18 * p[2] + 5 * p[0]) , -cap(p, (-.30, .03, -.5), (-.40, .035, -.80), .15))
    O = [S.sculpt('gun', gf, ((-.4, 1.12), (-.2, .2), (-.8, .5)), .011, S.mat('gunm', None, rough=.32, coat=.3), gc), S.sculpt('ghand', hf, ((-.75, .45), (-.35, .35), (-1.15, .2)), .011, S.mat('gskin', skin, rough=.48, sss=.1, bump=.05, bscale=60)), S.sculpt('gsleeve', sf, ((-1.1, .0), (-.35, .45), (-1.9, -.45)), .02, S.mat('gsl', sleeve, rough=.85, bump=.2, bscale=60))]
    fl = S.ball('flash', .072, S.mat('flash', (1, .97, .85), emit=30), (1.02, 0, .20), (.4, 1, 1)); O.append(fl)
    for o in O: o.parent = e
    return e, fl

def hair_cells(at, k=1.):
    """a row of inner-ear hair cells: pink cells, each with a stepped bundle of stiff hairs on top. bend(f, a) tips the bundles"""
    e = S.link(bpy.data.objects.new('ear', None)); e.location = at; e.scale = (k,) * 3; cm = S.tissue('cellm', (.62, .16, .24)); hm = S.mat('cilia', (.95, .72, .34), rough=.35, coat=.4, sss=.2, emit=.10); B = []; me = None; bm_ = None
    v, f, _ = mesh(lambda p: smin(np.maximum(L(p[0], p[1]) - (.40 + .03 * np.sin(p[2] * 4)), p[2] + .10 * L(p[0], p[1]) ** 2 * 6), ell(p, (0, 0, -.10), (.42, .42, .16)), .08), ((-.5, .5), (-.5, .5), (-1.4, .15)), .03)
    HV, HF = [], []; n0 = 0
    for r_, hgt in enumerate((.42, .62, .86)):
        for j in range(-3, 4):
            x = j * .098; y = -.16 + r_ * .13 + .018 * abs(j) ** 1.3; z = np.linspace(.0, hgt - .02 * abs(j), 9); rad = .026 * np.clip(1 - ((z / z[-1]) - .5) ** 10 * 900, .15, 1) * (.65 + .35 * z / z[-1]); a = np.linspace(0, 2 * np.pi, 10, endpoint=False)
            V = np.concatenate([np.c_[x + q * np.cos(a), y + q * np.sin(a), np.full(10, zz)] for q, zz in zip(rad, z)]); V = np.vstack([V, [[x, y, z[-1] + .015]]]); F_ = S._grid(9, 10); cap_ = np.array([[80 + i, 80 + (i + 1) % 10, 90, 90] for i in range(10)]); HV.append(V); HF.append(np.vstack([F_, cap_]) + n0); n0 += len(V)
    hv, hf_ = np.concatenate(HV), np.concatenate(HF); tri = np.vstack([hf_[:, [0, 1, 2]], hf_[:, [0, 2, 3]]]); tri = tri[(tri[:, 0] != tri[:, 1]) & (tri[:, 1] != tri[:, 2]) & (tri[:, 0] != tri[:, 2])]
    for i in range(-3, 4):
        for j in range(0, 4):
            loc = (i * .92 + (j % 2) * .46, j * .95, -.04 * j)
            if me is None: o = S.obj('cell', v, f, cm); me = o.data; b = S.obj('bundle', hv, tri, hm); bm_ = b.data
            else: o = S.link(bpy.data.objects.new('cell', me)); b = S.link(bpy.data.objects.new('bundle', bm_))
            o.location = loc; o.parent = e; b.location = (loc[0], loc[1], loc[2] + .02); b.parent = e; B.append((b, i, j))
    fl = S.ball('floor', 1, S.tissue('cellfloor', (.45, .07, .12)), (0, 1.2, -1.15), (6, 4, .75), 40); fl.parent = e
    def bend(f, t, amp):
        for b, i, j in B: b.rotation_euler = (R(amp * math.sin(t * 17 - i * .9 - j * .5)) + 0, R(amp * .35 * math.sin(t * 17 - i * .9 + .6)), 0); b.keyframe_insert('rotation_euler', frame=f)
    return e, bend

def ghost_mat(col=(.35, .66, .95)):
    g = bpy.data.materials.new('ghostm'); g.use_nodes = True; N = g.node_tree.nodes; lk = g.node_tree.links.new; b = N['Principled BSDF']; b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = .3; b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = .30; w = N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .30; r = N.new('ShaderNodeMapRange'); lk(w.outputs[1], r.inputs[0]); r.inputs[3].default_value = .05; r.inputs[4].default_value = .70; lk(r.outputs[0], b.inputs['Alpha']); return g
class Ghost:
    """see-through runner in one fixed pose with brain, spine, leg bones and the nerve route; pulse(u, f) sends the signal ear -> brain -> spine -> legs"""
    def __init__(s, pose):
        h = s.h = Human('vest', name='ghost', hair=None); h.pose(**pose); g = ghost_mat()
        for n, o in h.parts.items():
            o.data.materials.clear(); o.data.materials.append(g); o.visible_shadow = False
            if n in ('top', 'trouserL', 'trouserR', 'socks', 'lids', 'pelvis'): bpy.data.objects.remove(o)
        for o in list(h.rig.children):
            if o.name.split('.')[0] in ('mouth', 'teeth', 'brow'): bpy.data.objects.remove(o)
        for e in h.eyes: [bpy.data.objects.remove(c) for c in list(e.children)]
        W = h.world; bn = S.bone_mat(); s.nm = S.mat('nervem', (1, .70, .08), rough=.35, emit=.8); s.O = []
        def gyr(p): q = np.sin(p[1] * 210 + 3.2 * np.sin(p[2] * 130)) * np.sin(p[2] * 190 + 3 * np.sin(p[1] * 110 + p[0] * 160)); return .0022 * np.exp(-(q / .25) ** 2)
        import anatomy as A
        s.bm = A.emissive('gbrain', (.80, .40, .38), (1, .55, .10)); br = S.sculpt('gbrain', lambda p: smin(ell([np.abs(p[0]), p[1], p[2]], (.028, .012, 1.755), (.034, .076, .058)), ell(p, (0, .055, 1.700), (.036, .028, .020)), .006) + gyr(p), ((-.075, .075), (-.09, .11), (1.67, 1.83)), .0022, s.bm); h._stick(br, 'head')
        hp, ck, nk, hd = W('hips', 0), W('chest', 0), W('neck', 0), W('head', 0); back = Vector((0, .055 * h.k, 0)); ctr = W('head', 0).lerp(W('head', 1), .55)
        up = Vector((0, 0, .062)); SP = S.spline([hp + up * .5, hp.lerp(ck, .5) + up * .8, ck + up, ck.lerp(nk, .5) + up * 1.05, nk + up * .55, hd + up * .15, hd.lerp(ctr, .55)], 80); s.O.append(S.tube('cord', SP, .0085, s.nm))
        vf = lambda p: smin(smin(np.maximum(L(p[0], p[1]) - .019, np.abs(p[2]) - .0105), cap(p, (0, .014, 0), (0, .045, -.008), .007, .005), .006), cap([np.abs(p[0]), p[1], p[2]], (.01, .014, 0), (.036, .022, .002), .006, .005), .006); v, f, _ = mesh(vf, ((-.05, .05), (-.03, .06), (-.02, .02)), .003); me = None
        for i in range(2, 66, 3):
            t = Vector(SP[min(79, i + 2)] - SP[max(0, i - 2)]).normalized()
            if me is None: o = S.obj('vert', v, f, bn); me = o.data
            else: o = S.link(bpy.data.objects.new('vert', me))
            x = Vector((1, 0, 0)); y = t.cross(x); o.matrix_world = Matrix.Translation(Vector(SP[i]) - Vector((0, 0, .016))) @ Matrix((x, y * 1, t)).transposed().to_4x4(); s.O.append(o)
        s.paths = []
        for sd in 'LR':
            a, b, c, d = W('thigh' + sd, 0), W('knee' + sd, 0), W('foot' + sd, 0), W('foot' + sd, 1)
            for p, q, r in ((a, b, .017), (b, c, .014)): P = [p.lerp(q, .04 + .92 * i / 23) for i in range(24)]; s.O.append(S.tube('bone', P, [r * (1 + .75 * (abs(i / 23 - .5) * 2) ** 6) for i in range(24)], bn))
            LP = S.spline([hp + up * .5, a.lerp(hp, .4) + Vector((0, .03, .04)), a.lerp(b, .35) + Vector((0, .038, .0)), a.lerp(b, .8) + Vector((0, .034, 0)), b.lerp(c, .3) + Vector((0, .034, .0)), b.lerp(c, .85) + Vector((0, .022, 0)), c.lerp(d, .3)], 80); s.O.append(S.tube('legnerve', LP, .0055, s.nm)); s.paths.append(LP)
        q = h.rig.matrix_world if False else None; ear = W('head', 0).lerp(W('head', 1), .38) + Vector((.080, 0, 0)); s.ear = ear; s.head = np.vstack([S.spline([ear, ear.lerp(ctr, .5), ctr], 30), SP[::-1]]); s.O.append(S.tube('earnerve', s.head[:30], .005, s.nm)); pm = S.mat('pulsem', (1, .95, .7), emit=14); s.P = [[S.ball('pul', .017, pm, n=12) for _ in range(3)] for _ in range(2)]
    def pulse(s, u, f):
        """u 0 ear, .25 brain, .62 bottom of the spine, 1 feet"""
        for j, L_ in enumerate(s.P):
            for i, b in enumerate(L_):
                v = u - i * .035; on = 0 < v < 1
                if v < .25: p = s.head[int(max(0, v) / .25 * 29)]
                elif v < .62: p = s.head[30 + int((v - .25) / .37 * 79)]
                else: p = s.paths[j][int(min(1, (v - .62) / .38) * 79)]
                b.location = p; b.scale = ((1 - .22 * i) if on else .001,) * 3; b.keyframe_insert('location', frame=f); b.keyframe_insert('scale', frame=f)
        import anatomy as A
        A.set_glow(s.bm, 2.2 * math.exp(-((u - .27) / .09) ** 2), f)

def tidy_shorts(h):
    """bent legs can push thigh skin through the shorts: drop the part of the leg that the shorts hide"""
    import bmesh
    for n in ('legL', 'legR', 'hands'):
        me = h.parts[n].data; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm, geom=[v for v in bm.verts if (v.co.z > .665 if n != 'hands' else v.co.z < 1.03 and abs(v.co.x) < .25)], context='VERTS'); bm.to_mesh(me); bm.free()
