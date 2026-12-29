"""Blender scene for h10: loads the sculpted meshes, builds the sets. Imported by build.py."""
import os, sys, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'pipeline'))
import bpy
from mathutils import Vector, Matrix, Euler
from blib import R, text, camera, look_at
MESH = os.path.join(ROOT, 'build', 'h10_brain_freeze_3d', 'mesh')
SSS = False   # skin scattering doubles render time
S = None; G = {}         # G: glow name -> list of node sockets setters

def reset():
    global S
    bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
    r = S.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = 1080, 1920; r.fps = 30; r.use_persistent_data = True
    S.cycles.use_denoising = True; S.cycles.denoiser = 'OPENIMAGEDENOISE'; S.cycles.use_adaptive_sampling = True
    S.cycles.max_bounces = 3; S.cycles.diffuse_bounces = 1; S.cycles.glossy_bounces = 1; S.cycles.adaptive_threshold = .03; S.cycles.caustics_reflective = False; S.cycles.caustics_refractive = False
    S.view_settings.view_transform = 'Standard'; S.view_settings.look = 'None'
    r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96
    return S

def empty(name, parent=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, None); S.collection.objects.link(o); o.parent = parent; o.location = loc; return o

def material(name, rough=.45, col=None, sss=0, bump=0, bscale=40, glows=(), ref=None, emit=0, spec=.5, coat=0):
    """Vertex-colour (or flat) material. glows = [(key, centre, radius, colour)] animated with glow(key, v)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; lk = nt.links.new
    b = N['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = spec; b.inputs['Coat Weight'].default_value = coat
    if col is None: a = N.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; src = a.outputs['Color']
    else: a = N.new('ShaderNodeRGB'); a.outputs[0].default_value = (*col, 1); src = a.outputs[0]
    if sss and SSS: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (1, .35, .2); b.inputs['Subsurface Scale'].default_value = .06
    if bump:
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bscale; tc0 = N.new('ShaderNodeTexCoord'); lk(tc0.outputs['Object'], n.inputs['Vector'])
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .02
        lk(n.outputs[0], bp.inputs['Height']); lk(bp.outputs[0], b.inputs['Normal'])
    em = None
    for key, cen, rad, gc, es in glows:
        tc = N.new('ShaderNodeTexCoord'); tc.object = ref
        d = N.new('ShaderNodeVectorMath'); d.operation = 'SUBTRACT'; lk(tc.outputs['Object'], d.inputs[0]); d.inputs[1].default_value = cen
        dv = N.new('ShaderNodeVectorMath'); dv.operation = 'DIVIDE'; lk(d.outputs[0], dv.inputs[0]); dv.inputs[1].default_value = rad if hasattr(rad, '__len__') else (rad,) * 3
        ln = N.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; lk(dv.outputs[0], ln.inputs[0])
        mr = N.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHERSTEP'; lk(ln.outputs['Value'], mr.inputs['Value']); mr.inputs['From Min'].default_value = 0; mr.inputs['From Max'].default_value = 1; mr.inputs['To Min'].default_value = 1; mr.inputs['To Max'].default_value = 0
        mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; lk(mr.outputs[0], mu.inputs[0]); mu.inputs[1].default_value = 0
        G.setdefault(key, []).append(mu.inputs[1])
        mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; lk(mu.outputs[0], mx.inputs[0]); lk(src, mx.inputs[6]); mx.inputs[7].default_value = (*gc, 1); src = mx.outputs[2]
        ev = N.new('ShaderNodeVectorMath'); ev.operation = 'SCALE'; ev.inputs[0].default_value = tuple(c * es for c in gc); lk(mu.outputs[0], ev.inputs['Scale'])
        if em is None: em = ev.outputs[0]
        else: ad = N.new('ShaderNodeVectorMath'); lk(em, ad.inputs[0]); lk(ev.outputs[0], ad.inputs[1]); em = ad.outputs[0]
    lk(src, b.inputs['Base Color'])
    if em is not None: lk(em, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1
    if emit: b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
    return m

def glow(key, v):
    for s in G.get(key, []): s.default_value = float(v)

def obj(name, verts, faces, m, parent=None, cols=None):
    me = bpy.data.meshes.new(name); verts = np.asarray(verts, np.float32); faces = np.asarray(faces, np.int32); k = faces.shape[1]
    me.vertices.add(len(verts)); me.vertices.foreach_set('co', verts.ravel())
    me.loops.add(faces.size); me.loops.foreach_set('vertex_index', faces.ravel())
    me.polygons.add(len(faces)); me.polygons.foreach_set('loop_start', np.arange(0, faces.size, k, dtype=np.int32))
    me.polygons.foreach_set('use_smooth', np.ones(len(faces), bool)); me.update(calc_edges=True)
    if cols is not None:
        a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[cols, np.ones(len(cols))].astype(np.float32).ravel())
    me.materials.append(m); o = bpy.data.objects.new(name, me); S.collection.objects.link(o); o.parent = parent; return o

def load(name, m, parent=None):
    d = np.load(os.path.join(MESH, name + '.npz')); return obj(name, d['v'], d['f'], m, parent, d['c'])

def setv(o, v): o.data.vertices.foreach_set('co', np.asarray(v, np.float32).ravel()); o.data.update()

def grid_faces(n, k, closed=True):
    i, j = np.meshgrid(np.arange(n - 1), np.arange(k if closed else k - 1), indexing='ij'); j2 = (j + 1) % k
    return np.stack([i * k + j, i * k + j2, (i + 1) * k + j2, (i + 1) * k + j], -1).reshape(-1, 4)

def spline(pts, n):
    P = np.array(pts, float); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []
    for u in np.linspace(0, len(pts) - 1 - 1e-6, n):
        i = int(u); t = u - i; a, b, c, d = P[i:i + 4]
        out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out)

def tube_verts(path, rad, k=16):
    path = np.asarray(path, float); rad = np.broadcast_to(rad, len(path)); T = np.gradient(path, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    up = np.array([0, 0, 1.]) if abs(T[0][2]) < .8 else np.array([1., 0, 0]); n = np.cross(T[0], up); V = []
    for p, t, r in zip(path, T, rad):
        n = n - t * (n @ t); n /= np.linalg.norm(n); b = np.cross(t, n); a = np.linspace(0, 2 * np.pi, k, endpoint=False)[:, None]
        V.append(p + r * (np.cos(a) * n + np.sin(a) * b))
    return np.concatenate(V)

def tube(name, path, rad, m, parent=None, k=16):
    r = np.array(np.broadcast_to(rad, len(path)), float); r[0] = r[-1] = .001
    return obj(name, tube_verts(path, r, k), grid_faces(len(path), k), m, parent)

def ball(name, r, m, parent=None, loc=(0, 0, 0), sc=(1, 1, 1), n=24):
    th = np.linspace(0, np.pi, n); ph = np.linspace(0, 2 * np.pi, n * 2, endpoint=False)
    v = np.array([[r * np.sin(a) * np.cos(b), r * np.sin(a) * np.sin(b), r * np.cos(a)] for a in th for b in ph])
    o = obj(name, v, grid_faces(n, n * 2)[:, ::-1], m, parent); o.location = loc; o.scale = sc; return o

def tooth(m, parent, loc, size):
    n = 16; pw = lambda c, e: np.sign(c) * np.abs(c) ** e; th = np.linspace(-np.pi / 2, np.pi / 2, n); ph = np.linspace(0, 2 * np.pi, 28, endpoint=False)
    v = np.array([[.5 * size[0] * pw(np.cos(a), .35) * pw(np.cos(b), .45), .5 * size[1] * pw(np.cos(a), .35) * pw(np.sin(b), .6), .5 * size[2] * pw(np.sin(a), .4)] for a in th for b in ph])
    o = obj('tooth', v, grid_faces(n, 28), m, parent); o.location = loc; return o

def area(name, loc, tgt, size, power, col=(1, 1, 1)):
    l = bpy.data.lights.new(name, 'AREA'); l.size = size; l.energy = power; l.color = col
    o = bpy.data.objects.new(name, l); S.collection.objects.link(o); o.location = loc; look_at(o, tgt); return o

def backdrop(name, top, bot, dist, axis, z=0, size=14):
    """camera-facing gradient card (emissive, so its colour never changes with the lights)"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes; lk = nt.links.new
    tc = N.new('ShaderNodeTexCoord'); g = N.new('ShaderNodeVectorMath'); g.operation = 'LENGTH'; sb = N.new('ShaderNodeVectorMath'); sb.operation = 'SUBTRACT'; sb.inputs[1].default_value = (.5, .5, 0)
    lk(tc.outputs['UV'], sb.inputs[0]); lk(sb.outputs[0], g.inputs[0]); r = N.new('ShaderNodeValToRGB'); lk(g.outputs['Value'], r.inputs[0])
    r.color_ramp.elements[0].color = (*top, 1); r.color_ramp.elements[1].color = (*bot, 1); r.color_ramp.elements[0].position = .02; r.color_ramp.elements[1].position = .42; r.color_ramp.interpolation = 'EASE'
    e = N.new('ShaderNodeEmission'); o = N.new('ShaderNodeOutputMaterial'); lk(r.outputs[0], e.inputs[0]); lk(e.outputs[0], o.inputs[0])
    from blib import plane
    p = plane(name, (size, size), (0, 0, 0), m); p.rotation_euler = (R(90), 0, 0) if axis == 'y' else (R(90), 0, R(90)); p.location = (0, dist, z) if axis == 'y' else (dist, 0, z)
    p.visible_diffuse = False; p.visible_glossy = False; p.visible_shadow = False
    return p

# ------------------------------------------------------------------ exterior Max
EYE = (.36, -.70, .03); ER = .265
def lid_mesh(sign):
    """half-dome lid (pole = +Z), r slightly larger than the eye"""
    n, k = 14, 40; r = ER + .036; v = [[r * math.sin(a) * math.cos(b), r * math.sin(a) * math.sin(b), r * math.cos(a)] for a in np.linspace(.001, math.pi / 2, n) for b in np.linspace(0, 2 * math.pi, k, endpoint=False)]
    return np.array(v), grid_faces(n, k)[:, ::-1]

class Max:
    def __init__(s):
        s.body = empty('body'); s.head = empty('headE', s.body, (0, 0, 0))
        fore = ('forehead', (0, -.86, .44), (.66, .46, .34), (1, .03, .01), .5); s.skin = material('skin', .5, sss=.25, glows=[fore], ref=s.head)
        s.heads = {k: load('head_' + k, s.skin, s.head) for k in ('smile', 'open', 'grit', 'calm')}
        s.hair = load('hair', material('hair', .62, spec=.3, bump=.15, bscale=30), s.head); s.hood = load('hoodie', material('hoodie', .85, bump=.35, bscale=55), s.body)
        white = material('eyew', .12, (.93, .93, .93), coat=.6); iris = material('iris', .2, (.20, .075, .02), coat=.8); pup = material('pup', .08, (.004, .004, .004), coat=1); sh = material('sh', .1, (1, 1, 1), emit=1.5)
        lash = material('lash', .5, (.09, .035, .015)); lidm = material('lid', .5, (.90, .50, .35), sss=.2); teeth = material('teeth', .2, (.92, .90, .84), coat=.5); s.tm = material('tongueX', .3, (.80, .13, .14), coat=.4)
        s.shines = []; s.eyes = []; s.lids = []; s.brows = []; lv, lf = lid_mesh(1)
        for x in (1, -1):
            e = empty('eye', s.head, (EYE[0] * x, EYE[1], EYE[2])); g = empty('gaze', e); ball('eyeb', ER, white, g, n=32)
            for r, m, a in ((.142, iris, .013), (.074, pup, .020)):   # discs hugging the eyeball
                th = np.linspace(.001, 1, 12); ph = np.linspace(0, 2 * np.pi, 48, endpoint=False); v = []
                for q in th:
                    for b in ph: X, Z = q * r * np.cos(b), q * r * np.sin(b); v.append((X, -math.sqrt(ER ** 2 - X * X - Z * Z) - a * (1 - q ** 6), Z))
                obj('disc', v, grid_faces(12, 48), m, g)
            s.shines.append(ball('shine', .030, sh, e, (-.055, -ER - .008, .075), (1, .35, 1), 12))
            ups = []
            for sg in (1, -1):
                l = empty('lidE', e); obj('lid', lv, lf, lidm, l)
                if sg == 1:
                    ph = np.linspace(math.pi * 1.12, math.pi * 1.88, 28); r = ER + .040; P = np.c_[r * np.cos(ph), r * np.sin(ph), ph * 0]; tube('lash', P, .020 * np.sin(np.linspace(.25, math.pi - .25, 28)) ** .5, lash, l, 10)
                ups.append(l)
            s.eyes.append(g); s.lids.append(ups)
            b = empty('brow', s.head, (EYE[0] * x, -.93, .40)); u = np.linspace(-1, 1, 16); tube('browm', np.c_[u * .20, .10 * u ** 2 + 0 * u, .035 * (1 - u ** 2)], .043 * (1 - .55 * np.abs(u) ** 3), lash, b, 12); s.brows.append((b, x))
        s.mouthparts = {}
        up = [(-.31, .32, .0)]
        def teethrow(z, w, h, zc=0, n=6):
            e = empty('teeth', s.head)
            for i in range(n):
                X = (i - (n - 1) / 2) * w; tooth(teeth, e, (X, -.80 + .55 * X * X, z + zc * X * X), (w * .97, .10, h))
            return e
        s.mouthparts['smile'] = [teethrow(-.475, .095, .13)]
        s.mouthparts['grit'] = [teethrow(-.512, .092, .105, zc=.18), teethrow(-.616, .092, .105, zc=.18)]
        s.mouthparts['open'] = [teethrow(-.365, .085, .10, n=5)]; s.mouthparts['calm'] = []
        for k, z, w in (('smile', -.665, .20), ('open', -.74, .17)):
            s.mouthparts[k].append(ball('tng', .5, s.tm, s.head, (0, -.55, z), (w * 2, .5, .15)))
        w = material('str', .5, (.9, .9, .9))
        for x in (.17, -.17): tube('string', spline([(x, -.40, -1.50), (x * 1.2, -.545, -1.72), (x * 1.3, -.545, -2.0), (x * 1.3, -.53, -2.16)], 24), .024, w, s.body, 10); ball('agl', .034, w, s.body, (x * 1.3, -.53, -2.18), (1, 1, 1.7), 12)
        q = text('q', '?', (0, -.505, -2.62), .72, material('qm', .5, (.95, .95, .95)), rot=(R(90), 0, 0), extrude=.03); q.parent = s.body
        s.sleeve = None; s.hoodm = s.hood.data.materials[0]; s.cuffm = material('cuff', .85, (.0, .27, .46), bump=.3, bscale=55); s.sl = material('sleevem', .85, (.0, .44, .70), bump=.35, bscale=55)
        # cone + ice cream + hand
        s.cone = empty('cone'); sk = material('hand', .5, sss=.2); s.hand = load('hand', sk, s.cone)
        ic = material('ice', .35, sss=.15, bump=.25, bscale=28, coat=.25); s.ice = empty('iceE', s.cone, (0, 0, .28)); s.ices = [load('ice', ic, s.ice), load('bitten', ic, s.ice)]
        wf = material('wafer', .6, (.80, .42, .13)); n, k = 40, 48; V = []
        for i in range(n):
            z = -.95 + 1.23 * i / (n - 1); r0 = .012 + .30 * (i / (n - 1))
            for j in range(k):
                a = 2 * np.pi * j / k; q = max(abs(math.sin(4 * a + z * 11)), abs(math.sin(4 * a - z * 11))); r = r0 + .010 * (q > .93) + .0; V.append((r * math.cos(a), r * math.sin(a), z))
        obj('wafer', V, grid_faces(n, k), wf, s.cone); tube('rim', np.array([[.312 * math.cos(a), .312 * math.sin(a), .27] for a in np.linspace(0, 2 * math.pi, 60)]), .03, wf, s.cone, 10)
        P = spline([(0, 0, 0), (0, 0, 1), (0, 0, 2)], 56); s.sleeve = tube('sleeve', P, .2, s.sl, None, 28); s.cuff = tube('cuffo', P[:18], .2, s.cuffm, None, 28)
        s.arms = [obj('arm2', s.limb((x * .80, .22, -2.05), (x * 1.22, .22, -2.7), (x * 1.18, .05, -3.6), (x * 1.0, -.15, -4.8)), grid_faces(56, 28), s.sl) for x in (-1, 1)]
        s.all = [o for o in bpy.data.objects]
    def face(s, mouth, eu, el, brow=0, tilt=0, gaze=(0, 0)):
        for k, h in s.heads.items(): h.hide_render = (k != mouth) or s.hidden
        for k, L_ in s.mouthparts.items():
            for e in L_:
                for o in ([e] + list(e.children)): o.hide_render = (k != mouth) or s.hidden
        for g, (u, l) in zip(s.eyes, s.lids):
            g.rotation_euler = (R(gaze[1]), 0, R(gaze[0]))
            # dome pole points at elevation e; tilt about X: 0 = straight up, positive = towards the face (-Y)
            u.rotation_euler = (R(-eu), 0, 0); l.rotation_euler = (R(180 - el), 0, 0)
        for o in s.shines: o.hide_render = s.hidden or eu < 28
        for b, x in s.brows: b.location.z = .41 + brow; b.rotation_euler = (0, R(-tilt * x), 0)
    def arm(s, grip, rot=(0, 0, 0), shoulder=(.80, .22, -2.05)):
        s.cone.location = grip; s.cone.rotation_euler = [R(a) for a in rot]
        M = Matrix.Translation(grip) @ Euler([R(a) for a in rot]).to_matrix().to_4x4()
        w = M @ Vector((.50, .35, -.48)); w2 = M @ Vector((.60, .44, -.68)); d_ = (w2 - w).normalized()
        setv(s.sleeve, s.limb(Vector(shoulder), Vector(shoulder) + Vector((.50, .02, -.75)), w + d_ * 1.0, w + d_ * .10)); setv(s.cuff, s.ring(w + d_ * .20, w - d_ * .02))
    @staticmethod
    def limb(a, b, c, d):
        u = np.linspace(0, 1, 56)[:, None]; a, b, c, d = map(np.array, (a, b, c, d)); P = (1 - u) ** 3 * a + 3 * u * (1 - u) ** 2 * b + 3 * u * u * (1 - u) * c + u ** 3 * d; u = u[:, 0]
        r = (.35 - .16 * u) * np.clip(1 - ((u - .5) / .503) ** 16, 0, 1) ** .5; return tube_verts(P, np.maximum(r, .002), 28)
    @staticmethod
    def ring(a, b):
        q = (1 - np.cos(np.linspace(0, np.pi, 18))) / 2; return tube_verts(np.array(a) + (np.array(b) - np.array(a)) * q[:, None], np.maximum(.225 * np.clip(1 - (2 * q - 1) ** 6, 0, 1) ** .5, .002), 28)
    def show(s, on, cone=True, bite=False):
        s.hidden = not on
        for o in s.all: o.hide_render = not on
        for o in [s.cone, s.hand, *s.cone.children_recursive, s.sleeve, s.cuff]: o.hide_render = not (on and cone)
        s.arms[1].hide_render = not (on and not cone)      # the other arm hangs down when he is not holding the cone
        s.ices[0].hide_render = not (on and cone and not bite); s.ices[1].hide_render = not (on and cone and bite)

# ------------------------------------------------------------------ cutaway head
def pal_z(y): return -.355 + .10 * np.exp(-((y + .50) / .24) ** 2)
class Cut:
    def __init__(s):
        n0 = set(bpy.data.objects); s.root = empty('cutroot')
        fore = ('forehead', (0, -.92, .36), (.4, .24, .34), (1, .03, .01), .9); cold = ('cold', (0, -.50, -.225), (.4, .34, .15), (.10, .55, 1), .55); warm = ('warm', (0, -.48, -.225), (.4, .36, .16), (1, .42, .05), .55)
        cm = material('cut', .5, spec=.35, coat=.1, bump=.12, bscale=45, glows=[fore, cold, warm], ref=s.root)
        load('cut', cm, s.root); load('cuthair', material('cuthair', .62, spec=.3), s.root); load('cuthood', material('cuthood', .85, bump=.3, bscale=55), s.root)
        s.brain = load('brain', material('brain', .32, sss=.1, coat=.35, glows=[('feel', (0, -.55, .42), (.8, .55, .5), (1, .30, .05), .6)], ref=s.root), s.root)
        tm = material('teethc', .2, (.93, .91, .85), coat=.5)
        for x, y in ((-.07, -.705), (-.18, -.685), (-.27, -.62), (-.32, -.51), (-.34, -.39)):
            tooth(tm, s.root, (x, y, -.425), (.10, .075, .135) if x > -.2 else (.10, .11, .12)); tooth(tm, s.root, (x, y + .025, -.595), (.10, .075, .135) if x > -.2 else (.10, .11, .12))
        s.tm = material('tongue', .35, (.78, .13, .14), coat=.4, bump=.35, bscale=60, glows=[('warm', (0, -.48, -.33), (.5, .42, .13), (1, .40, .06), .35)], ref=s.root)
        s.n, s.k = 44, 28; s.tongue = obj('tongue', s.tv(0), grid_faces(s.n, s.k), s.tm, s.root)
        s.ice = load('chunk', material('icec', .3, sss=.15, bump=.25, bscale=40, coat=.4), s.root)
        # palate blood vessels + nerves, lying on the cut face
        ys = np.linspace(-.72, -.27, 30); s.vm = material('ves', .3, (.80, .02, .03), coat=.4, glows=[('cold', (0, -.5, -.225), (.4, .33, .2), (.12, .35, .95), .2)], ref=s.root); s.vp = np.c_[ys * 0 + .010, ys, pal_z(ys) + .028]
        s.vp = np.vstack([s.vp, spline([s.vp[-1], (.010, -.215, -.27), (.010, -.17, -.12), (.010, -.13, -.05)], 14)[1:]]); s.ves = tube('ves', s.vp, .013, s.vm, s.root, 12)
        nm = material('nerve', .35, (1, .72, .10), coat=.3, emit=.12)
        ys = np.linspace(-.66, -.27, 24); a = np.c_[ys * 0 + .02, ys, pal_z(ys) + .078]
        s.np_ = spline(np.vstack([a[::6], [(.02, -.225, -.19), (.02, -.16, -.09), (.02, -.07, -.055), (.03, .02, -.05), (.05, .10, -.03)]]), 90); tube('nerve', s.np_, .0165, nm, s.root, 12)
        for y in (-.60, -.48, -.36): tube('twig', spline([(.02, y + .03, pal_z(y + .03) + .078), (.02, y, pal_z(y) + .058), (.015, y - .012, pal_z(y) + .040)], 12), .008, nm, s.root, 8)
        s.v1 = spline([(.03, .0, -.05), (.03, -.18, -.015), (.02, -.50, -.0), (.02, -.76, .06), (.015, -.855, .20), (.012, -.865, .40), (.010, -.80, .60)], 70); tube('v1', s.v1, .0135, nm, s.root, 12)
        ball('gang', .035, nm, s.root, (.02, -.06, -.05), (.8, 1.3, .9), 16)
        pm = material('pulse', .3, (1, .95, .55), emit=7); s.pulses = [ball('pulse', .030, pm, s.root, n=14) for _ in range(5)]
        s.all = [o for o in bpy.data.objects if o not in n0]
    def tv(s, press):
        """tongue surface; press 0 = resting on the mouth floor, 1 = flat against the roof"""
        x = -.235
        rest = np.array([(x, -.14, -.90), (x, -.13, -.76), (x, -.24, -.655), (x, -.42, -.625), (x, -.56, -.645), (x, -.63, -.66)])
        up = np.array([(x, -.14, -.90), (x, -.12, -.70), (x, -.24, pal_z(-.24) - .135), (x, -.42, pal_z(-.42) - .125), (x, -.55, pal_z(-.55) - .105), (x, -.645, pal_z(-.62) - .085)])
        P = spline(rest + (up - rest) * press, s.n); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N = np.c_[T[:, 0] * 0, T[:, 2], -T[:, 1]]
        u = np.linspace(0, 1, s.n); h = (.125 * (1 - .28 * u)) * np.clip(1 - u ** 7, 0, 1) ** .5; w = .235 * np.clip(1 - u ** 9, 0, 1) ** .5; a = np.linspace(0, 2 * np.pi, s.k, endpoint=False); V = []
        se = lambda c, e: np.sign(c) * np.abs(c) ** e
        for p, nn, hh, ww in zip(P, N, h, w): V.append(p + np.c_[ww * se(np.cos(a), .5), a * 0, a * 0] + (se(np.sin(a), .8) * hh)[:, None] * nn)
        return np.concatenate(V)
    def show(s, on):
        for o in s.all: o.hide_render = not on
    def pose(s, press=0, ice=None, ves=1.0, pulse=None):
        setv(s.tongue, s.tv(press)); s.ice.hide_render = ice is None
        if ice is not None: s.ice.location = ice[:3]; s.ice.scale = (ice[3],) * 3
        r = np.full(len(s.vp), .013 * ves); r[0] = r[-1] = .001; setv(s.ves, tube_verts(s.vp, r, 12))
        for i, b in enumerate(s.pulses):
            q = -1 if pulse is None else pulse - i * .16
            b.hide_render = not (0.02 < q < .99)
            if 0 <= q <= 1: b.location = s.np_[int(q * (len(s.np_) - 1))]

# ------------------------------------------------------------------ inside a blood vessel
SEED = 54
class Vessel:
    def __init__(s):
        n0 = set(bpy.data.objects); s.z = np.linspace(-5, 5, 120); a1 = np.radians(np.linspace(-14, 194, 40)); s.co = np.r_[a1, a1[::-1]]; s.outw = np.r_[np.ones(40), np.zeros(40)]
        s.m = material('vwall', .32, (.72, .06, .07), coat=.45, bump=.25, bscale=5, glows=[('vcold', (0, 0, 0), (9, 9, 7), (.16, .34, .85), .10), ('vhot', (0, 0, 0), (9, 9, 6), (1, .10, .04), .22)])
        s.w = obj('vwall', s.verts(1), grid_faces(120, 80), s.m); s.cm = material('rbc', .35, coat=.4); d = np.load(os.path.join(MESH, 'rbc.npz')); s.cells = []; base = obj('rbc', d['v'], d['f'], s.cm, None, d['c']); r = np.random.default_rng(SEED)
        s.n = 27
        for i in range(s.n):
            o = base if i == 0 else bpy.data.objects.new('rbc', base.data)
            if i: S.collection.objects.link(o)
            s.cells.append((o, (i * 2.399963) % math.pi, .35 + .65 * r.random(), r.uniform(0, 6, 3), r.uniform(.5, 1.4, 3)))
        tis = material('tissue', .5, (.80, .30, .28), bump=.9, bscale=2.2, coat=.25, glows=[('vcold', (0, 2, 0), (9, 9, 7), (.30, .45, .85), .05)])
        n = 90; X = np.linspace(-6, 6, n); Z = np.linspace(-8, 8, n); v = [(x, 1.9 + .22 * math.sin(2.1 * x + 1.3 * math.sin(1.7 * z)) * math.sin(1.9 * z + x), z) for x in X for z in Z]; obj('tissue', v, grid_faces(n, n, False), tis)
        s.all = [o for o in bpy.data.objects if o not in n0]
    def rad(s, z, k): return 1.02 * k * (1 + .035 * np.sin(z * 1.7)) if k >= 1 else 1.02 * (k + (1 - k) * .10 * np.sin(z * 2.6) ** 2)
    def verts(s, k):
        V = []
        for z in s.z: r = s.rad(z, k); q = r + .20 * s.outw; V.append(np.c_[q * np.cos(s.co), q * np.sin(s.co), s.co * 0 + z])
        return np.concatenate(V)
    def show(s, on):
        for o in s.all: o.hide_render = not on
    def pose(s, k, travel, t):
        setv(s.w, s.verts(k)); L_ = 10.0
        for i, (o, a, f, r0, dr) in enumerate(s.cells):
            z = (i * L_ / s.n + travel) % L_ - L_ / 2; q = max(0, s.rad(z, k) - .29) * f
            o.location = (q * math.cos(a), max(.0, q * math.sin(a)), z); c_ = min(1, max(0, (.95 - k) / .4)); o.rotation_euler = [(math.sin(r0[j] + dr[j] * t) * (1.3 * (1 - c_) + .22 * c_)) if j < 2 else r0[2] for j in range(3)]; o.scale = (1.15,) * 3
