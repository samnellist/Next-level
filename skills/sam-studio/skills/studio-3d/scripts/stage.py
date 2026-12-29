"""Blender (bpy) studio: scene, materials, lights, sets, cameras, true-to-physics helpers and a resumable renderer.
Units are metres and seconds, 30 fps, frame = round(t*30). Nothing here needs a GPU or a download.

    import stage as S
    S.new(); S.day(); S.pitch(); cam = S.camera(50); ...animate with keyframes...; S.cli(DUR, setup)"""
import argparse, glob, math, os, sys, time
import bpy, numpy as np
from mathutils import Vector, Matrix

R = math.radians; FPS = 30; W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
G9 = 9.81; GRAVITY = dict(earth=9.81, moon=1.62, mars=3.71, jupiter=24.8, sun=274.0)
scene = None


def new(look='AgX - Punchy'):
    global scene
    bpy.ops.wm.read_factory_settings(use_empty=True); scene = s = bpy.context.scene; r = s.render
    try: bpy.ops.preferences.addon_enable(module='cycles')
    except Exception: pass
    r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = W, H; r.fps = FPS; r.use_persistent_data = True; c = s.cycles
    c.device = 'CPU'; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.use_adaptive_sampling = True; c.adaptive_threshold = .08
    c.max_bounces = 3; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.transmission_bounces = 4; c.transparent_max_bounces = 6; c.caustics_reflective = c.caustics_refractive = False
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = look; s.view_settings.exposure = .55
    r.use_motion_blur = True; r.motion_blur_shutter = .35; r.motion_blur_position = 'START'; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 95; s.frame_start = 0
    w = bpy.data.worlds.new('world'); s.world = w; w.use_nodes = True; _mats.clear(); return s


# ------------------------------------------------------------------ materials
_mats = {}
def mat(name, col=None, rough=.5, metal=0, sss=0, bump=0, bscale=60, sheen=0, coat=0, spec=.5, emit=0, glass=0, ior=1.45, alpha=1):
    """col=None uses the mesh's own colours. Same name returns the same material."""
    if name in _mats: return _mats[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; lk = m.node_tree.links.new; b = N['Principled BSDF']
    for k, v in {'Roughness': rough, 'Metallic': metal, 'Specular IOR Level': spec, 'Coat Weight': coat, 'Sheen Weight': sheen, 'Transmission Weight': glass, 'IOR': ior, 'Alpha': alpha}.items(): b.inputs[k].default_value = v
    if col is None: a = N.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; lk(a.outputs[0], b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value = (*col, 1)
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (1, .35, .2); b.inputs['Subsurface Scale'].default_value = .012
    if emit: b.inputs['Emission Color'].default_value = (*(col or (1, 1, 1)), 1); b.inputs['Emission Strength'].default_value = emit
    if bump:
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bscale; t = N.new('ShaderNodeTexCoord'); lk(t.outputs['Object'], n.inputs['Vector'])
        p = N.new('ShaderNodeBump'); p.inputs['Strength'].default_value = bump; p.inputs['Distance'].default_value = .004; lk(n.outputs[0], p.inputs['Height']); lk(p.outputs[0], b.inputs['Normal'])
    _mats[name] = m; return m


def tissue(name, col=(.55, .07, .06)): return mat(name, col, rough=.28, coat=.5, sss=.2, bump=.5, bscale=55)          # wet inside-the-body look
def bone_mat(): return mat('bone', (.80, .72, .55), rough=.55, bump=.3, bscale=90)
def glass(name='glass', col=(1, 1, 1)): return mat(name, col, rough=.02, glass=1)
def water_mat(): return mat('water', (.55, .80, .88), rough=.03, glass=1, ior=1.33, bump=.35, bscale=3)


# ------------------------------------------------------------------ objects
def link(o, parent=None): scene.collection.objects.link(o); o.parent = parent; return o


def obj(name, verts, faces, m, parent=None, cols=None, smooth=True):
    me = bpy.data.meshes.new(name); v = np.asarray(verts, np.float32); f = np.asarray(faces, np.int32); k = f.shape[1]
    me.vertices.add(len(v)); me.vertices.foreach_set('co', v.ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.ravel()); me.polygons.add(len(f))
    me.polygons.foreach_set('loop_start', np.arange(0, f.size, k, dtype=np.int32)); me.polygons.foreach_set('use_smooth', np.full(len(f), smooth)); me.update(calc_edges=True)
    if cols is not None: a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[cols, np.ones(len(cols))].astype(np.float32).ravel())
    if m: me.materials.append(m)
    return link(bpy.data.objects.new(name, me), parent)


def sculpt(name, f, bounds, res, m=None, col=(.8, .8, .8), parent=None):
    """an sdf.py shape straight into the scene; col can be a function of position"""
    from sdf import mesh
    v, t, c = mesh(f, bounds, res, col); return obj(name, v, t, m or mat(name, None), parent, c)


def _grid(n, k): i, j = np.meshgrid(np.arange(n - 1), np.arange(k), indexing='ij'); q = (j + 1) % k; return np.stack([i * k + j, i * k + q, (i + 1) * k + q, (i + 1) * k + j], -1).reshape(-1, 4)


def ball(name, r, m, at=(0, 0, 0), sc=(1, 1, 1), n=20):
    a, b = np.meshgrid(np.linspace(0, np.pi, n), np.linspace(0, 2 * np.pi, 2 * n, endpoint=False), indexing='ij'); v = np.c_[(r * np.sin(a) * np.cos(b)).ravel(), (r * np.sin(a) * np.sin(b)).ravel(), (r * np.cos(a)).ravel()]
    o = obj(name, v, _grid(n, 2 * n)[:, ::-1], m); o.location = at; o.scale = sc; return o


def spline(pts, n=60):
    P = np.array(pts, float); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []
    for u in np.linspace(0, len(pts) - 1 - 1e-6, n):
        i = int(u); t = u - i; a, b, c, d = P[i:i + 4]; out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out)


def tube(name, path, rad, m, parent=None, k=14):
    """pipe along a path: blood vessels, nerves, ropes, trails"""
    P = np.asarray(path, float); r = np.array(np.broadcast_to(rad, len(P)), float); r[0] = r[-1] = 1e-4; T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    n = np.cross(T[0], (0, 0, 1.) if abs(T[0][2]) < .8 else (1., 0, 0)); V = []; a = np.linspace(0, 2 * np.pi, k, endpoint=False)[:, None]
    for p, t, q in zip(P, T, r): n = n - t * (n @ t); n /= np.linalg.norm(n); V.append(p + q * (np.cos(a) * n + np.sin(a) * np.cross(t, n)))
    return obj(name, np.concatenate(V), _grid(len(P), k), m, parent)


def box(name, size, at, m, bevel=.0, rot=(0, 0, 0)):
    x, y, z = [q / 2 for q in size]; v = [(a, b, c) for a in (-x, x) for b in (-y, y) for c in (-z, z)]; f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    o = obj(name, v, f, m, smooth=False); o.location = at; o.rotation_euler = [R(a) for a in rot]
    if bevel: b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 3
    return o


def plane(name, sx, sy, at, m, rot=(0, 0, 0)):
    o = obj(name, [(-sx / 2, -sy / 2, 0), (sx / 2, -sy / 2, 0), (sx / 2, sy / 2, 0), (-sx / 2, sy / 2, 0)], [(0, 1, 2, 3)], m, smooth=False); o.location = at; o.rotation_euler = [R(a) for a in rot]; return o


_font = [None]
def text(body, size, m, at, rot=(90, 0, 0), extrude=.01, align='CENTER'):
    c = bpy.data.curves.new('text', 'FONT'); c.body = body; c.size = size; c.extrude = extrude; c.align_x = align; c.align_y = 'CENTER'; f = os.path.join(HERE, 'fonts', 'Anton-Regular.ttf')
    if os.path.exists(f):
        try: _font[0] and _font[0].name
        except ReferenceError: _font[0] = None
        _font[0] = _font[0] or bpy.data.fonts.load(f); c.font = _font[0]
    c.materials.append(m); o = link(bpy.data.objects.new('text', c)); o.location = at; o.rotation_euler = [R(a) for a in rot]; return o


def football(r=.11, at=(0, 0, .11)):
    """a proper 32-panel ball"""
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1); L0 = bm.edges[:][0].calc_length()
    bmesh.ops.bevel(bm, geom=bm.verts[:], offset=L0 / 3, segments=1, affect='VERTICES'); pent = {f.index for f in bm.faces if len(f.verts) == 5}
    for f in bm.faces: f.material_index = 1 if len(f.verts) == 5 else 0
    bmesh.ops.inset_individual(bm, faces=bm.faces[:], thickness=.018, depth=.0); seam = [f for f in bm.faces if len(f.verts) == 4]
    for f in seam: f.material_index = 2
    bmesh.ops.triangulate(bm, faces=bm.faces[:]); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=3, use_grid_fill=True)
    for v in bm.verts: v.co = v.co.normalized() * r
    me = bpy.data.meshes.new('football'); bm.to_mesh(me); bm.free()
    for m in (mat('ballwhite', (.88, .88, .88), rough=.35, coat=.3), mat('ballblack', (.02, .02, .025), rough=.35, coat=.3), mat('ballseam', (.10, .10, .11), rough=.7)): me.materials.append(m)
    me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); o = link(bpy.data.objects.new('football', me)); o.location = at; return o


# ------------------------------------------------------------------ light and sets
def _bg(): return scene.world.node_tree.nodes['Background']
def sky(top, bottom, strength=1.0):
    nt = scene.world.node_tree; N = nt.nodes; lk = nt.links.new; t = N.new('ShaderNodeTexCoord'); s = N.new('ShaderNodeSeparateXYZ'); r = N.new('ShaderNodeValToRGB'); lk(t.outputs['Generated'], s.inputs[0]); lk(s.outputs['Z'], r.inputs[0])
    e = r.color_ramp.elements; e[0].position = .0; e[0].color = (*bottom, 1); e[1].position = .55; e[1].color = (*top, 1); lk(r.outputs[0], _bg().inputs[0]); _bg().inputs[1].default_value = strength
def sun(elev=42, az=-40, power=4.5, col=(1, .94, .84), soft=1.5):
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = power; l.angle = R(soft); l.color = col; o = link(bpy.data.objects.new('sun', l)); o.rotation_euler = (R(90 - elev), 0, R(az)); return o
def area(at, tgt, size, power, col=(1, 1, 1)):
    l = bpy.data.lights.new('area', 'AREA'); l.size = size; l.energy = power; l.color = col; o = link(bpy.data.objects.new('area', l)); o.location = at; aim(o, tgt); return o
def day(): sky((.035, .16, .58), (.40, .62, .90), .8); return sun(power=5.5)
def sunset(): sky((.10, .14, .40), (1.0, .42, .16), .8); return sun(12, -65, 4.5, (1, .60, .32), 2)
def night(tgt=(0, 0, 1)):  # floodlit
    sky((.004, .008, .03), (.012, .025, .07), 1); [area((x, y, 11), tgt, 1.6, 2600, (.92, .96, 1)) for x, y in ((-9, -8), (9, -8), (-8, 9), (8, 9))]
def space(): sky((0, 0, 0), (0, 0, 0), 0); return sun(28, -55, 5.5, (1, 1, .97), .5)
def studio(tgt=(0, 0, 1), bg=(.05, .13, .22), s=1.0):
    """clean dark-blue explainer look: key, fill, two rims. For bodies, objects and cutaways. s = scene size in metres"""
    sky(bg, tuple(c * .35 for c in bg), .8); T = Vector(tgt)
    for o, sz, p, c in (((-1.6, -2.2, 1.8), 1.0, 62, (1, .94, .86)), ((2.2, -1.8, .3), 1.6, 14, (.75, .87, 1)), ((1.5, 1.9, 1.6), .8, 85, (.65, .85, 1)), ((-1.8, 1.6, 1.0), .8, 40, (1, .8, .6))): area(T + Vector(o) * s, T, sz * s, p * s * s, c)


def _ground(name, build, size=240, rough=.9, bump=.6, bscale=30):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; lk = nt.links.new; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = .15
    g = N.new('ShaderNodeNewGeometry'); lk(build(N, lk, g.outputs['Position']), b.inputs['Base Color']); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bscale; n.inputs['Detail'].default_value = 6; lk(g.outputs['Position'], n.inputs['Vector'])
    p = N.new('ShaderNodeBump'); p.inputs['Strength'].default_value = bump; p.inputs['Distance'].default_value = .03; lk(n.outputs[0], p.inputs['Height']); lk(p.outputs[0], b.inputs['Normal']); return plane(name, size, size, (0, 0, 0), m)
def _noisemix(N, lk, pos, a, b, scale):
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 5; lk(pos, n.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); lk(n.outputs[0], r.inputs[0]); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .65
    r.color_ramp.elements[0].color = (*a, 1); r.color_ramp.elements[1].color = (*b, 1); return r.outputs[0]
def _stripes(N, lk, pos, axis, width, a, b):
    s = N.new('ShaderNodeSeparateXYZ'); lk(pos, s.inputs[0]); m = N.new('ShaderNodeMath'); m.operation = 'PINGPONG'; lk(s.outputs[axis], m.inputs[0]); m.inputs[1].default_value = width; c = N.new('ShaderNodeMath'); c.operation = 'GREATER_THAN'; lk(m.outputs[0], c.inputs[0]); c.inputs[1].default_value = width / 2
    x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; lk(c.outputs[0], x.inputs[0]); lk(a, x.inputs[6]); lk(b, x.inputs[7]); return x.outputs[2]
LINE = lambda: mat('line', (.85, .85, .85), rough=.9)
def pitch(goal_y=None, blades=True, area_=(6, 8)):
    """mown grass; goal_y puts a full-size goal (7.32 x 2.44 m) with net facing -Y. Real grass blades within area_ metres of the origin."""
    _ground('grass', lambda N, lk, p: _stripes(N, lk, p, 1, 5.5, _noisemix(N, lk, p, (.030, .115, .018), (.055, .175, .028), 9), _noisemix(N, lk, p, (.050, .165, .028), (.085, .235, .045), 9)))
    if blades:
        rg = np.random.default_rng(1); n = int(area_[0] * area_[1] * 1500); x = rg.uniform(-area_[0] / 2, area_[0] / 2, n); y = rg.uniform(-area_[1] / 2, area_[1] / 2, n); a = rg.uniform(0, 6.28, n); h = rg.uniform(.018, .034, n); w = .0022; dx, dy = np.cos(a), np.sin(a); lx, ly = rg.normal(0, .010, n), rg.normal(0, .010, n)
        v = np.stack([np.c_[x - dx * w, y - dy * w, 0 * x], np.c_[x + dx * w, y + dy * w, 0 * x], np.c_[x + lx, y + ly, h]], 1).reshape(-1, 3); t = rg.uniform(.6, 1.25, n)[:, None]; stripe = (((y / 5.5) % 2 + 2) % 2); c = np.where(((np.abs(stripe - 1)) > .5)[:, None], (.050, .165, .028), (.075, .215, .042)) * t
        obj('blades', v, np.arange(3 * n).reshape(-1, 3), mat('blade', None, rough=.6, spec=.2), None, np.repeat(c, 3, 0), smooth=False)
    if goal_y is not None: goal(goal_y)
def goal(y, z=0):
    m = mat('post', (.9, .9, .9), rough=.3, coat=.4); hw, h, d = 3.66, 2.44, 2.0
    for x in (-hw, hw): tube('post', [(x, y, z - .001 + h * i / 9) for i in range(10)], .06, m)
    tube('bar', [(-hw - .06 + (2 * hw + .12) * i / 9, y, z + h) for i in range(10)], .06, m); V = []; E = []; nx, nz = 48, 20
    def quad(f, a, b):
        o = len(V)
        for i in range(a + 1):
            for j in range(b + 1): V.append(f(i / a, j / b))
        for i in range(a + 1):
            for j in range(b + 1):
                if i < a: E.append((o + i * (b + 1) + j, o + (i + 1) * (b + 1) + j))
                if j < b: E.append((o + i * (b + 1) + j, o + i * (b + 1) + j + 1))
    quad(lambda u, w: (-hw + 2 * hw * u, y + d * (1 - .45 * w), h * w + z), nx, nz); quad(lambda u, w: (-hw + 2 * hw * u, y + d * .55 * w, h + z), nx, 9)
    for x in (-hw, hw): quad(lambda u, w: (x, y + d * u * (1 - .45 * w), h * w + z), 12, nz)
    me = bpy.data.meshes.new('net'); me.from_pydata(V, E, []); o = link(bpy.data.objects.new('net', me)); g = o.modifiers.new('w', 'SKIN') if False else None
    c = o.modifiers.new('wire', 'NODES') if False else None; bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.convert(target='CURVE'); o = bpy.context.view_layer.objects.active; o.data.bevel_depth = .006; o.data.bevel_resolution = 0; o.data.materials.clear(); o.data.materials.append(mat('net', (.85, .85, .87), rough=.8)); return o
def track(lanes=4, length=130, lane=1.22, start=-6):
    """red running track along +Y... runners face -Y, so race toward -Y. Lane centres: S.lane_x(i, lanes)"""
    _ground('infield', lambda N, lk, p: _noisemix(N, lk, p, (.035, .12, .02), (.06, .17, .03), 6)); w = lanes * lane; m = mat('rubber', (.42, .075, .04), rough=.85, bump=.8, bscale=120); plane('track', w + 1.2, length + 30, (0, -length / 2 + 10, .004), m)
    for i in range(lanes + 1): plane('laneline', .05, length + 30, (-w / 2 + i * lane, -length / 2 + 10, .008), LINE())
def lane_x(i, lanes=4, lane=1.22): return (-(lanes - 1) / 2 + i) * lane
def finish_line(y, width=6): plane('finish', width, .12, (0, y, .010), LINE()); return [box('post', (.08, .08, 1.5), (x, y, .75), mat('fpost', (.9, .9, .9))) for x in (-width / 2, width / 2)]
def street(): _ground('tarmac', lambda N, lk, p: _noisemix(N, lk, p, (.045, .045, .048), (.075, .075, .078), 14), bump=.8, bscale=90); [plane('dash', .12, 2, (0, y, .006), LINE()) for y in range(-60, 60, 5)]
def moon(size=70, n=300, seed=4, flat=2.5):
    """grey dust with real craters; the ground is level within `flat` metres of the origin so people can stand there"""
    rg = np.random.default_rng(seed); u = np.linspace(-1, 1, n); u = np.sign(u) * np.abs(u) ** 1.7 * size; X, Y = np.meshgrid(u, u, indexing='ij'); Z = np.zeros_like(X)
    for _ in range(170):
        r = min(6.5, .35 * rg.pareto(1.2) + .3); cx, cy = rg.uniform(-size * .7, size * .7, 2); d = np.hypot(X - cx, Y - cy) / r; Z += r * .20 * np.where(d < 1, d ** 2 - 1 + .28, .28 * np.exp(-((d - 1) / .32) ** 2)) * (d < 2.4)
    for f, a in ((.11, .5), (.31, .14), (.9, .035)): Z += a * np.sin(X * f + 2 * np.sin(Y * f * .7 + f)) * np.sin(Y * f * 1.1 + 1.7 * np.sin(X * f * .6))
    Z *= np.clip((np.hypot(X, Y) - flat) / 4, 0, 1) ** 1.5; F = np.array([(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)])
    return obj('moon', np.c_[X.ravel(), Y.ravel(), Z.ravel()], F, mat('moondust', (.20, .20, .205), rough=1, spec=.05, bump=.9, bscale=7))
def sand(): return _ground('sand', lambda N, lk, p: _noisemix(N, lk, p, (.50, .36, .20), (.64, .48, .29), 2.5), bump=.7, bscale=14)
def floor(col=(.10, .16, .22), rough=.35): m = mat('floor', col, rough=rough); return plane('floor', 300, 300, (0, 0, 0), m)
def crowd_wall(y=22, width=110, rows=9, z0=1.0, seed=3):
    """out-of-focus spectators behind the action: bodies and heads in rising rows, cheap to render"""
    rg = np.random.default_rng(seed); P = []; C = []; hd = []
    for r in range(rows):
        for x in np.arange(-width / 2, width / 2, .62): P.append((x + rg.uniform(-.12, .12), y + r * .8, z0 + r * .48 + rg.uniform(-.05, .08))); C.append(rg.choice([(.6, .05, .05), (.05, .15, .5), (.75, .75, .75), (.08, .08, .1), (.7, .5, .08), (.05, .35, .15)])); hd.append(rg.choice([(.65, .40, .28), (.35, .18, .10), (.75, .52, .40)]))
    u = np.linspace(0, np.pi, 7); w = np.linspace(0, 2 * np.pi, 10, endpoint=False); a, b = np.meshgrid(u, w, indexing='ij'); S0 = np.c_[(np.sin(a) * np.cos(b)).ravel(), (np.sin(a) * np.sin(b)).ravel(), np.cos(a).ravel()]; F0 = _grid(7, 10)[:, ::-1]; V, F, K = [], [], []
    for p, c, h in zip(P, C, hd):
        for q, sc, cc in ((p, (.23, .15, .36), c), ((p[0], p[1], p[2] + .48), (.105, .115, .135), h)): F.append(F0 + sum(map(len, V))) if len(V) < 1 else F.append(F0 + len(V) * len(S0)); V.append(S0 * sc + q); K.append(np.repeat([cc], len(S0), 0))
    obj('crowd', np.concatenate(V), np.concatenate(F), mat('crowd', None, rough=.9), None, np.concatenate(K)); m = mat('stand', (.05, .06, .08)); [box('step', (width, .8, .5), (0, y + r * .8, z0 - .55 + r * .48), m) for r in range(rows)]
def earth(r=1.0, at=(0, 0, 0)):
    m = bpy.data.materials.new('earth'); m.use_nodes = True; N = m.node_tree.nodes; lk = m.node_tree.links.new; b = N['Principled BSDF']; t = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.7 / r; n.inputs['Detail'].default_value = 9; lk(t.outputs['Object'], n.inputs['Vector'])
    q = N.new('ShaderNodeValToRGB'); lk(n.outputs[0], q.inputs[0]); e = q.color_ramp.elements; e[0].position = .50; e[0].color = (.008, .045, .16, 1); e[1].position = .53; e[1].color = (.05, .13, .03, 1); x = e.new(.62); x.color = (.22, .17, .08, 1); c = N.new('ShaderNodeTexNoise'); c.inputs['Scale'].default_value = 3 / r; c.inputs['Detail'].default_value = 8; c.inputs['Distortion'].default_value = 1.2; lk(t.outputs['Object'], c.inputs['Vector'])
    k = N.new('ShaderNodeMapRange'); lk(c.outputs[0], k.inputs[0]); k.inputs[1].default_value = .52; k.inputs[2].default_value = .72; mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; lk(k.outputs[0], mx.inputs[0]); lk(q.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (.9, .92, .95, 1); lk(mx.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .55
    o = ball('earth', r, m, at, n=64); a = bpy.data.materials.new('air'); a.use_nodes = True; N = a.node_tree.nodes; lk = a.node_tree.links.new; N.remove(N['Principled BSDF']); f = N.new('ShaderNodeLayerWeight'); f.inputs[0].default_value = .18; em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (.25, .55, 1, 1); em.inputs[1].default_value = 1.1; tr = N.new('ShaderNodeBsdfTransparent'); s = N.new('ShaderNodeMixShader'); p = N.new('ShaderNodeMath'); p.operation = 'MULTIPLY'; p.inputs[1].default_value = .55; lk(f.outputs[1], p.inputs[0]); lk(p.outputs[0], s.inputs[0]); lk(tr.outputs[0], s.inputs[1]); lk(em.outputs[0], s.inputs[2]); lk(s.outputs[0], N['Material Output'].inputs[0]); ball('air', r * 1.025, a, at, n=48); return o


# ------------------------------------------------------------------ camera
def aim(o, tgt, roll=0): o.rotation_euler = ((Vector(tgt) - Vector(o.location)).to_track_quat('-Z', 'Y').to_matrix().to_4x4() @ Matrix.Rotation(R(roll), 4, 'Z')).to_euler()
def camera(lens=50, fstop=None): c = bpy.data.cameras.new('cam'); c.lens = lens; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.clip_end = 5000; c.clip_start = .005; o = link(bpy.data.objects.new('cam', c)); scene.camera = o; c.dof.use_dof = bool(fstop); c.dof.aperture_fstop = fstop or 2.8; return o
def smooth(k): k = max(0, min(1, k)); return k * k * (3 - 2 * k)
def shot(cam, t0, t1, a, b=None, lens=None, shake=0, handheld=.0, focus=None):
    """one camera move, keyed on every frame of [t0, t1). a and b = (position, target); each may be a function of t (to track something).
    Cuts are hard: the next shot simply starts on its own first frame."""
    if callable(a): both_ = a; a = (lambda t: both_(t)[0], lambda t: both_(t)[1])   # one function giving (camera, target)
    b = b or a; g = lambda q, t: Vector(q(t) if callable(q) else q); f0, f1 = round(t0 * FPS), round(t1 * FPS)
    for f in range(f0, f1):
        t = f / FPS; k = smooth((f - f0) / max(1, f1 - 1 - f0)); p = g(a[0], t).lerp(g(b[0], t), k); q = g(a[1], t).lerp(g(b[1], t), k); d = (p - q).length
        s = shake * math.exp(-(t - t0) * 7) if shake else 0; j = Vector((math.sin(t * 2.1) * .6 + math.sin(t * 5.3) * .3, math.sin(t * 1.7 + 1) * .5, math.sin(t * 2.9 + 2) * .5 + math.sin(t * 6.1) * .25)) * handheld * d * .01 + Vector((math.sin(t * 97), 0, math.cos(t * 83))) * s * d * .02
        cam.location = p + j; aim(cam, q + j * .3); cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
        if lens: l = lens if not hasattr(lens, '__len__') else lens[0] + (lens[1] - lens[0]) * k; cam.data.lens = l; cam.data.keyframe_insert('lens', frame=f)
        if cam.data.dof.use_dof: cam.data.dof.focus_distance = (p - g(focus, t)).length if focus else d; cam.data.dof.keyframe_insert('focus_distance', frame=f)
    CUTS.add(f0)
CUTS = set()


def import_glb(path, height=None, at=(0, 0, 0), yaw=0):
    """free model (.glb). Returns a parent empty; scaled so it stands `height` metres tall. Write its licence in credits.txt."""
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=path); new_ = [o for o in bpy.data.objects if o not in old]; e = link(bpy.data.objects.new('model', None)); bpy.context.view_layer.update()
    P = [o.matrix_world @ Vector(c) for o in new_ if o.type == 'MESH' for c in o.bound_box]; lo = min(p.z for p in P); hi = max(p.z for p in P); k = height / (hi - lo) if height else 1
    for o in new_:
        if o.parent is None: o.parent = e
    e.scale = (k,) * 3; e.location = (at[0], at[1], at[2] - lo * k); e.rotation_euler = (0, 0, R(yaw)); return e
def key(o, path, val, f, idx=-1):
    if idx >= 0: getattr(o, path)[idx] = val; o.keyframe_insert(path, index=idx, frame=f)
    else: setattr(o, path, val); o.keyframe_insert(path, frame=f)
def bake(o, fn, t0, t1):
    """fn(t) -> dict(location=..., rotation_euler=..., scale=...), keyed every frame"""
    for f in range(round(t0 * FPS), round(t1 * FPS) + 1): [key(o, k, v, f) for k, v in fn(f / FPS).items()]
def visible(o, spans, dur):
    """show object (and children) only during [(t0, t1), ...]"""
    for q in [o, *o.children_recursive]:
        for f in sorted({0, *[round(x * FPS) for s in spans for x in s]}):
            v = not any(round(a * FPS) <= f < round(b * FPS) for a, b in spans); q.hide_render = v; q.keyframe_insert('hide_render', frame=f)


# ------------------------------------------------------------------ physics that is actually right
def ballistic(p0, v0, g=9.81): p0, v0 = Vector(p0), Vector(v0); return lambda t: p0 + v0 * t + Vector((0, 0, -.5 * g * t * t))
def flight(p0, v0, spin=(0, 0, 0), m=.43, r=.11, cd=.25, cl=1.0, g=9.81, rho=1.225, dur=3, dt=.002):
    """ball flight with air drag and spin swerve (Magnus). v in m/s, spin in rad/s as a vector. Returns fn(t) -> position.
    Defaults are a football; golf: m=.0459 r=.02135; cricket: m=.16 r=.036; tennis: m=.058 r=.033 cd=.55. rho=0 on the Moon."""
    p, v, w = np.array(p0, float), np.array(v0, float), np.array(spin, float); A = math.pi * r * r; P = [p.copy()]
    for _ in range(int(dur / dt)):
        s = np.linalg.norm(v) + 1e-9; a = np.array([0, 0, -g]) - .5 * rho * A * cd * s * v / m
        if np.linalg.norm(w) > 0: S_ = min(r * np.linalg.norm(w) / s, .5); a = a + .5 * rho * A * cl * S_ * s * np.cross(w / np.linalg.norm(w), v) / m
        v = v + a * dt; p = p + v * dt; P.append(p.copy())
    P = np.array(P); return lambda t: Vector(P[min(len(P) - 1, max(0, int(t / dt)))])
def aim_flight(p0, target, speed, spin=(0, 0, 0), side_guess=0, **kw):
    """solve the kick/throw/shot that goes from p0 through `target` at this speed and spin. Returns (fn, arrival time)."""
    p0, T = Vector(p0), Vector(target); d = T - p0; u = Vector((d.x, d.y, 0)).normalized(); sd = Vector((u.y, -u.x, 0)); D = math.hypot(d.x, d.y); az, el = R(side_guess), math.asin(max(-.9, min(.9, D * kw.get('g', 9.81) / speed ** 2))) / 2 + math.atan2(d.z, D)
    def go(az, el):
        v = (u * math.cos(az) + sd * math.sin(az)) * math.cos(el) * speed + Vector((0, 0, math.sin(el) * speed)); f = flight(p0, v, spin, **kw); t = 0; mx = kw.get('dur', 3)
        while t < mx and (f(t) - p0).dot(u) < D: t += .002
        q = f(t) - T; return f, t, q.dot(sd), q.z, t < mx
    for _ in range(40):
        f, t, a, b, ok = go(az, el)
        if not ok: el += .05; continue
        if abs(a) < .01 and abs(b) < .01: return f, t
        az -= max(-.2, min(.2, a / D * .9)); el -= max(-.1, min(.1, b / D * .9))
    raise SystemExit('no flight reaches that target: raise the speed or lower the spin')
def race_pos(time_100=None, top=None, accel=1.3, dist=100):
    """distance covered at time t for a runner: exponential run-up to top speed. Give the real time for `dist` metres and it solves the top speed."""
    f = lambda v, t: v * (t - accel * (1 - math.exp(-t / accel)))
    if top is None:
        lo, hi = 1, 80
        for _ in range(60): mid = (lo + hi) / 2; lo, hi = (mid, hi) if f(mid, time_100) < dist else (lo, mid)
        top = lo
    return lambda t: f(top, max(0, t))


# ------------------------------------------------------------------ rendering
def _render(path): tmp = path[:-4] + '_part.jpg'; scene.render.filepath = tmp; bpy.ops.render.render(write_still=True); os.replace(tmp, path)
def sheet(paths, out, cols=6, w=300):
    from PIL import Image, ImageDraw
    I = [Image.open(p).convert('RGB') for p in paths]; h = round(w * I[0].height / I[0].width); S_ = Image.new('RGB', (w * cols, h * math.ceil(len(I) / cols)))
    for i, (p, im) in enumerate(zip(paths, I)): S_.paste(im.resize((w, h)), (i % cols * w, i // cols * h)); ImageDraw.Draw(S_).text((i % cols * w + 6, i // cols * h + 4), os.path.basename(p)[:-4], fill=(255, 255, 0))
    S_.save(out, quality=88); print('sheet', out)
def cli(dur, out, samples=8, pct=60):
    """Put this last in a scene file.
      python scene.py --previs             whole video tiny and rough (~1 s a frame or less), then a contact sheet: fix everything here
      python scene.py --stills 0,2.5,7     full-quality stills + sheet
      python scene.py --frames             final frames, skips finished ones, safe to stop and restart
      add --part 0/2 and --part 1/2 to two processes to share the work"""
    a = argparse.ArgumentParser(); a.add_argument('--previs', action='store_true'); a.add_argument('--stills'); a.add_argument('--frames', action='store_true'); a.add_argument('--part', default='0/1'); a.add_argument('--every', type=int, default=0); a.add_argument('--spp', type=int, default=samples); a.add_argument('--pct', type=int, default=pct); a.add_argument('--threads', type=int, default=0); A = a.parse_args()
    n = round(dur * FPS); c = scene.cycles; r = scene.render
    if A.threads: r.threads_mode = 'FIXED'; r.threads = A.threads
    if A.previs: r.resolution_percentage = 22; c.samples = 4; r.use_motion_blur = False; fr = range(0, n, A.every or 6); d = 'previs'
    elif A.stills: r.resolution_percentage = A.pct; c.samples = A.spp; fr = [min(n - 1, round(float(x) * FPS)) for x in A.stills.split(',')]; d = 'stills'
    else: r.resolution_percentage = A.pct; c.samples = A.spp; i, k = map(int, A.part.split('/')); fr = range(i, n, k); d = 'frames'
    d = os.path.join(out, d); os.makedirs(d, exist_ok=True); t0 = time.time(); done = 0; P = []
    for f in fr:
        p = f'{d}/f{f:04d}.jpg'; P.append(p)
        if d.endswith('frames') and os.path.exists(p): continue
        r.use_motion_blur = not A.previs and (f + 1) not in CUTS and f < n - 1; scene.frame_set(f); _render(p); done += 1
        if done % 10 == 0 or not d.endswith('frames'): print(f'frame {f}  {(time.time() - t0) / done:.1f} s each', flush=True)
    if not d.endswith('frames'): sheet(P if len(P) <= 48 else P[::math.ceil(len(P) / 48)], d + '.jpg', cols=min(8, max(3, len(P))))
    import json; json.dump(sorted(c / FPS for c in CUTS if 0 < c < n), open(os.path.join(out, 'cuts.json'), 'w')); print('DONE', len(P), 'frames in', round(time.time() - t0), 's')
