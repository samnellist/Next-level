"""h10 brain freeze, real 3D. One function pose(t) sets the whole scene for time t, so every frame is repeatable.
  python build.py --stills 0.5,2.6 [--pct 40] [--spp 16]      check frames -> build/.../stills
  python build.py --frames 0:590 [--pct 67] [--spp 20]        frames -> build/.../frames (skips finished ones)"""
import argparse, time, json
from scene import *
import scene
ap = argparse.ArgumentParser(); ap.add_argument('--stills', default=''); ap.add_argument('--frames', default=''); ap.add_argument('--pct', type=int, default=67); ap.add_argument('--spp', type=int, default=20); ap.add_argument('--threads', type=int, default=0); ap.add_argument('--dir', default='frames'); ap.add_argument('--step', type=int, default=1)
A = ap.parse_args()
OUTD = os.path.join(ROOT, 'build', 'h10_brain_freeze_3d')
from shots import CUTS, END, clamp, ease, seg, SH
S = reset(); S.render.resolution_percentage = A.pct; S.cycles.samples = A.spp
if A.threads: S.render.threads_mode = 'FIXED'; S.render.threads = A.threads
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background']; BG.inputs[0].default_value = (.45, .6, .8, 1); BG.inputs[1].default_value = .45
cam = camera('c', 50); S.camera = cam
M = Max(); C = Cut(); V = Vessel()
bdM = backdrop('bdM', (.10, .62, .72), (.015, .16, .36), 7, 'y', z=-.6, size=26); bdC = backdrop('bdC', (.05, .20, .32), (.004, .02, .06), -4, 'x', z=0, size=24)
LM = [area('key', (-3, -5, 3.2), (0, 0, -.4), 2.5, 420, (1, .93, .84)), area('fill', (4, -4, .5), (0, 0, -.6), 4, 120, (.8, .9, 1)), area('rim', (2.5, 4, 3), (0, 0, 0), 2, 420, (.7, .9, 1))]
LC = [area('key', (5, -4, 4), (0, 0, 0), 2.5, 420, (1, .95, .88)), area('fill', (5, 4, -1), (0, 0, -.3), 4, 130, (.7, .85, 1)), area('rim', (-1.5, -3, 3), (0, 0, 0), 2, 200, (.6, .85, 1))]
LV = [area('k', (-4, -6, 4), (0, 0, 0), 3, 700, (1, .94, .88)), area('f', (4, -5, -3), (0, 0, 0), 4, 300, (.8, .9, 1))]
cur = [None]
def use(kind):
    M.show(kind == 'M'); C.show(kind == 'C'); V.show(kind == 'V'); bdM.hide_render = kind != 'M'; bdC.hide_render = kind != 'C'
    for k, L_ in (('M', LM), ('C', LC), ('V', LV)):
        for l in L_: l.hide_render = k != kind
    for g in scene.G: glow(g, 0)
def look(a, b, k, lens=50):
    """camera from pose a=(loc, target) to b with progress k"""
    cam.data.lens = lens; cam.location = Vector(a[0]).lerp(Vector(b[0]), k); look_at(cam, Vector(a[1]).lerp(Vector(b[1]), k))
def head(rx=0, ry=0, rz=0, z=0): M.head.rotation_euler = (R(rx), R(ry), R(rz)); M.head.location = (0, 0, z)

def pose(t):
    i = seg(t); a, b, _ = SH[i]; lt = t - a; k = clamp(lt / (b - a)); e = ease(k); kind = SH[i][2]; use(kind[0]); sn = math.sin
    if kind == 'M_hook':
        M.show(True, bite=True); sh = 1.6 * sn(t * 41); head(5, sh, .8 * sn(t * 33)); M.face('grit', -9 + 1.2 * sn(t * 26), -9 + 1.2 * sn(t * 26), -.03 + .01 * sn(t * 30), -13); glow('forehead', .72 + .28 * sn(t * 11))
        M.arm((.92, -1.0, -2.02 + .01 * sn(t * 40)), (0, 0, 0)); look(((.9, -10.2, -.2), (.16, 0, -.80)), ((.5, -8.2, .1), (.10, 0, -.62)), e)
    elif kind == 'M_eat':
        b1, b2 = .72, 1.50; near = lambda x: max(0, 1 - abs(x) / .34); c = ease(max(near(lt - b1), near(lt - b2))); bit = lt > b1
        far = Vector((.34, -1.42, -1.78)); mo = Vector((0, -1.215, -1.40)); M.show(True, bite=bit); opening = c > .30 and not (0 <= lt - b1 < .12 or 0 <= lt - b2 < .12)
        chew = sn(lt * 22) * (1 - c); head(-3 * c + 1.2 * chew, 0, 0); M.face('open' if opening else 'calm', 50 - 10 * (1 - c), -58, .05 * c + .01 * chew, 0, (4 * (1 - c), 12 * (1 - c)))
        M.arm(far.lerp(mo, c), (0, 0, 0)); look(((-6.9, -8.2, .15), (.05, -.62, -.92)), ((-6.3, -7.4, .05), (.02, -.66, -.85)), e)
    elif kind == 'C_cold':
        q = ease(clamp(lt / .55)); y = -.42 - .04 * (1 - q); z = pal_z(y) - .118 - .055 * (1 - q); C.pose(0, (-.06, y, z, 1), 1); glow('cold', ease(clamp((lt - .45) / .9)) * (.88 + .12 * sn(t * 9)))
        e2 = .9 * ease(clamp((lt - .15) / 1.3)) + .1 * k; look(((10.5, -1.6, .3), (0, .0, -.28)), ((6.4, -1.3, -.15), (0, -.45, -.30)), e2, 58)
    elif kind in ('V_squeeze', 'V_swell', 'V_calm'):
        if kind == 'V_squeeze': r = 1 - .56 * ease(clamp((lt - 1.05) / .55)); cold = ease(clamp((lt - .75) / .7)); hot = 0; cam2 = ((1.7, -9.6, -2.0), (0, 0, 0)), ((1.1, -8.0, -1.2), (0, 0, 0))
        elif kind == 'V_swell': q = clamp((lt - .22) / .42); r = .44 + (1.34 - .44) * (ease(q) + .10 * sn(clamp((lt - .64) / .6) * math.pi * 2) * (q >= 1) * (1 - clamp((lt - .64) / .6))); cold = 1 - q; hot = ease(q); cam2 = ((-1.6, -9.6, 1.4), (0, 0, 0)), ((-1.2, -11.6, .9), (0, 0, 0))
        else: q = ease(clamp(lt / .9)); r = 1.34 - .34 * q; cold = 0; hot = 1 - q; cam2 = ((1.4, -11.0, 1.6), (0, 0, 0)), ((1.0, -10.0, 1.0), (0, 0, 0))
        V.pose(r, t * 1.05, t); glow('vcold', .42 * cold); glow('vhot', .75 * hot); look(*cam2, e, 50)
    elif kind == 'C_nerve':
        C.pose(0, None, 1.5, pulse=lt * 1.05); glow('cold', .25 * (1 - k)); glow('feel', ease(clamp((lt - 1.1) / .4)) * .8); look(((6.9, -1.5, -.1), (0, -.42, -.16)), ((7.6, -1.2, .2), (0, -.30, .0)), e, 58)
    elif kind == 'C_feel':
        C.pose(0, None, 1.4, pulse=.62 + lt * .9); glow('feel', .8); glow('forehead', ease(clamp((lt - .35) / .5)) * (.85 + .15 * sn(t * 12))); look(((8.6, -1.6, .3), (0, -.18, -.05)), ((7.4, -2.2, .4), (0, -.48, .12)), e, 55)
    elif kind == 'M_ouch':
        M.show(True, cone=False); head(6 + 1.0 * sn(t * 31), 1.4 * sn(t * 37), 0); M.face('grit', -9, -9, -.03 + .01 * sn(t * 28), -13); glow('forehead', .75 + .25 * sn(t * 12)); look(((-1.2, -8.2, .1), (0, 0, -.62)), ((-.7, -7.1, .1), (0, 0, -.56)), e)  # mouth stays above the caption
    elif kind == 'C_press':
        p = ease(clamp((lt - .55) / .55)); p2 = p + .015 * sn(lt * 9) * (p >= 1); C.pose(min(1, p2), None, 1.35); glow('warm', ease(clamp((lt - 1.15) / 1.1))); look(((7.6, -1.5, -.05), (0, -.24, -.32)), ((5.9, -1.3, -.2), (0, -.46, -.36)), (.88 * ease(clamp(lt / 1.6)) + .12 * k), 58)
    elif kind == 'M_relief':
        q = ease(clamp((lt - .15) / .45)); M.show(True, cone=False); head(-4 * sn(q * math.pi), 0, 0); M.face('grit' if q < .25 else 'calm', -9 + 49 * q, -9 - 46 * q, -.03 + .06 * q, -13 * (1 - q)); glow('forehead', .8 * (1 - ease(clamp(lt / .5)))); look(((-.7, -7.4, .3), (0, 0, -.30)), ((-.3, -8.0, .2), (0, 0, -.38)), e)
    elif kind == 'M_end':
        M.show(True, bite=True); q = ease(clamp(lt / .8)); wk = clamp((lt - .75) / .1) * clamp((1.25 - lt) / .1); head(0, 5 * q, 3 * sn(lt * 3)); M.face('smile', 40, -52, .03 + .02 * q, 0, (0, 0))
        g = ease(wk); M.lids[1][0].rotation_euler = (R(-(40 - 48 * g)), 0, 0); M.lids[1][1].rotation_euler = (R(180 - (-52 + 44 * g)), 0, 0); M.shines[1].hide_render = g > .25
        M.arm((.88, -1.2, -2.05 + .30 * q), (0, 0, 0)); look(((.4, -9.6, 0), (.16, 0, -.78)), ((.6, -8.8, .05), (.16, 0, -.72)), e)

def shoot(t, path):
    pose(t); tmp = path[:-4] + '_part.jpg'; S.render.filepath = tmp; bpy.ops.render.render(write_still=True); os.replace(tmp, path)
if A.stills:
    d = os.path.join(OUTD, 'stills'); os.makedirs(d, exist_ok=True)
    for x in A.stills.split(','):
        t0 = time.time(); shoot(float(x), f'{d}/{float(x):05.2f}.jpg'); print('T', x, round(time.time() - t0, 1), flush=True)
else:
    d = os.path.join(OUTD, A.dir); os.makedirs(d, exist_ok=True); f0, f1 = map(int, A.frames.split(':')); t0 = time.time(); n = 0
    for f in range(f0, f1, A.step):
        p = f'{d}/f{f:04d}.jpg'
        if os.path.exists(p): continue
        shoot(f / 30, p); n += 1
        if n % 10 == 0: print('F', f, round((time.time() - t0) / n, 2), 's/frame', flush=True)
    print('DONE', flush=True)
