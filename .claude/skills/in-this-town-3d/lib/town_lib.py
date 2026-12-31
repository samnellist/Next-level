# The town: street, three houses, trees, sky, sun, materials and render settings. Exec'd by kit.py.
# Units are studs (a block figure is about 6 tall). Textures, trees and the sky come from Poly Haven (CC0)
# in ../assets (or $TOWN_ASSETS).
import bpy, bmesh, math, os, sys, time
import numpy as np
from mathutils import Vector, Euler

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(LIB_FILE if 'LIB_FILE' in globals() else __file__)))
A = os.environ.get('TOWN_ASSETS') or os.path.join(ROOT, 'assets'); OUT = os.path.join(ROOT, 'out')
FPS = 60; NF = 240  # kit.py sets the real length
# A story can change the town with <story>/town.json (all keys optional; without it the town is the original one):
#   "houses": three walls, left to right on screen is +x to -x: [r, g, b] siding or "brick"  (default green, brick, beige)
#   "door": [r, g, b]   "light": "day" | "golden" (low warm sun) | "overcast"   "ground": "grass" | "autumn" | "snow"
#   "fence": true (white picket fence along the lawns, open at the path)
_tp = os.path.join(STORY, 'town.json') if 'STORY' in globals() else ''
TOWN = json.load(open(_tp)) if _tp and os.path.exists(_tp) else {}
_LIGHT = TOWN.get('light', 'day'); _GROUND = TOWN.get('ground', 'grass')

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = NF

# ---------------- materials ----------------
def principled(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']; return m, nt, b

def img(nt, path, non_color=False, proj='BOX'):
    n = nt.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(path, check_existing=True)
    if non_color: n.image.colorspace_settings.name = 'Non-Color'
    n.projection = proj
    if proj == 'BOX': n.projection_blend = 0.15
    return n

def coords(nt, size, rot=0.0):
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (1 / size, 1 / size, 1 / size)
    mp.inputs['Rotation'].default_value = (0, 0, rot)
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); return mp.outputs['Vector']

def tex_mat(name, folder, size, color='diff.jpg', tint=None, hsv=None, rough_add=0.0, normal=1.0):
    m, nt, b = principled(name); v = coords(nt, size)
    d = img(nt, os.path.join(A, 'tex', folder, color)); nt.links.new(v, d.inputs['Vector']); col = d.outputs['Color']
    if hsv:
        h = nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Hue'].default_value, h.inputs['Saturation'].default_value, h.inputs['Value'].default_value = hsv
        nt.links.new(col, h.inputs['Color']); col = h.outputs['Color']
    if tint:
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1
        mx.inputs[7].default_value = (*tint, 1); nt.links.new(col, mx.inputs[6]); col = mx.outputs[2]
    nt.links.new(col, b.inputs['Base Color'])
    r = img(nt, os.path.join(A, 'tex', folder, 'rough.jpg'), True); nt.links.new(v, r.inputs['Vector'])
    if rough_add:
        ma = nt.nodes.new('ShaderNodeMath'); ma.operation = 'ADD'; ma.use_clamp = True; ma.inputs[1].default_value = rough_add
        nt.links.new(r.outputs['Color'], ma.inputs[0]); nt.links.new(ma.outputs[0], b.inputs['Roughness'])
    else: nt.links.new(r.outputs['Color'], b.inputs['Roughness'])
    nm = img(nt, os.path.join(A, 'tex', folder, 'nor.jpg'), True); nt.links.new(v, nm.inputs['Vector'])
    nn = nt.nodes.new('ShaderNodeNormalMap'); nn.inputs['Strength'].default_value = normal
    nt.links.new(nm.outputs['Color'], nn.inputs['Color']); nt.links.new(nn.outputs['Normal'], b.inputs['Normal'])
    return m

def flat(name, rgb, rough=0.6, spec=0.5):
    m, nt, b = principled(name); b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    return m

def concrete(name, base, var=0.06, size=4.0):
    m, nt, b = principled(name); v = coords(nt, size)
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3; nz.inputs['Detail'].default_value = 8
    nt.links.new(v, nz.inputs['Vector'])
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*[c - var for c in base], 1); cr.color_ramp.elements[1].color = (*[c + var * 0.5 for c in base], 1)
    nt.links.new(nz.outputs['Fac'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.92
    bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = 0.15
    nz2 = nt.nodes.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value = 60; nt.links.new(v, nz2.inputs['Vector'])
    nt.links.new(nz2.outputs['Fac'], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
    return m

def siding(name, rgb, board=0.9):
    m, nt, b = principled(name); v = coords(nt, 1.0)
    sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(v, sep.inputs[0])
    mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'DIVIDE'; mu.inputs[1].default_value = board; nt.links.new(sep.outputs['Z'], mu.inputs[0])
    fr = nt.nodes.new('ShaderNodeMath'); fr.operation = 'FRACT'; nt.links.new(mu.outputs[0], fr.inputs[0])
    cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements
    e[0].position = 0.0; e[0].color = (*[c * 0.55 for c in rgb], 1); e[1].position = 0.12; e[1].color = (*rgb, 1)
    nt.links.new(fr.outputs[0], cr.inputs['Fac'])
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 18; nt.links.new(v, nz.inputs['Vector'])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'OVERLAY'; mx.inputs['Factor'].default_value = 0.12
    nt.links.new(cr.outputs['Color'], mx.inputs[6]); nt.links.new(nz.outputs['Color'], mx.inputs[7]); nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.75
    bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = 0.35; nt.links.new(fr.outputs[0], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
    return m

def hair_mat(name, rgb):
    m, nt, b = principled(name); v = coords(nt, 1.0)
    w = nt.nodes.new('ShaderNodeTexWave'); w.wave_type = 'BANDS'; w.bands_direction = 'X'; w.inputs['Scale'].default_value = 9; w.inputs['Distortion'].default_value = 6; w.inputs['Detail'].default_value = 3
    nt.links.new(v, w.inputs['Vector'])
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*[c * 0.55 for c in rgb], 1); cr.color_ramp.elements[1].color = (*[min(1, c * 1.25) for c in rgb], 1)
    nt.links.new(w.outputs['Fac'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.55
    bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = 0.5; nt.links.new(w.outputs['Fac'], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
    return m

def glass(name):
    m, nt, b = principled(name)
    b.inputs['Base Color'].default_value = (0.06, 0.16, 0.32, 1); b.inputs['Roughness'].default_value = 0.04
    try: b.inputs['Specular IOR Level'].default_value = 0.9
    except Exception: pass
    return m

# ---------------- faces: drawn into images with numpy ----------------
def face_image(name, kind, size=512):
    H = W = size; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); x = (xx - W / 2) / (W / 2); y = (H / 2 - yy) / (H / 2)
    rgba = np.zeros((H, W, 4), np.float32)
    def paint(mask, col):
        a = np.clip(mask, 0, 1)[..., None]; rgba[..., :3] = rgba[..., :3] * (1 - a) + np.array(col[:3]) * a; rgba[..., 3:] = np.maximum(rgba[..., 3:], a)
    def ell(cx, cy, rx, ry, soft=0.012):
        d = np.sqrt(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2); return np.clip((1 - d) / (soft / min(rx, ry)), 0, 1)
    ink = (0.03, 0.03, 0.04)
    if kind in ('smile', 'smug'):
        for s in (-1, 1):
            if kind == 'smug':
                paint(ell(s * 0.3, 0.12, 0.13, 0.035), ink)  # half-closed lids
                paint(ell(s * 0.3, 0.08, 0.09, 0.07) * (y < 0.12), ink)
            else:
                paint(ell(s * 0.3, 0.12, 0.085, 0.13), ink); paint(ell(s * 0.3 + 0.03, 0.18, 0.025, 0.035), (1, 1, 1))
        r = np.sqrt(x ** 2 + (y + 0.05) ** 2); band = np.clip(1 - np.abs(r - 0.32) / 0.03, 0, 1) * (y < -0.12) * (np.abs(x) < 0.27)
        paint(band, ink)
    elif kind == 'laugh':
        for s in (-1, 1):  # closed happy eyes ^ ^
            r = np.sqrt((x - s * 0.3) ** 2 + (y - 0.05) ** 2); paint(np.clip(1 - np.abs(r - 0.11) / 0.028, 0, 1) * (y > 0.07), ink)
        mouth = ell(0, -0.27, 0.28, 0.22) * (y < -0.2); paint(mouth, ink)
        paint(ell(0, -0.4, 0.14, 0.07) * (y < -0.2), (0.85, 0.25, 0.3))
        paint(np.clip(1 - np.abs(y + 0.215) / 0.03, 0, 1) * (np.abs(x) < 0.23), (1, 1, 1))
    elif kind == 'focus':
        for s in (-1, 1):
            paint(ell(s * 0.3, 0.1, 0.075, 0.12), ink); paint(ell(s * 0.3 + 0.025, 0.16, 0.022, 0.03), (1, 1, 1))
            t = np.clip(1 - np.abs((y - 0.33) - s * 0.45 * (x - s * 0.3)) / 0.03, 0, 1) * (np.abs(x - s * 0.3) < 0.13); paint(t, ink)
        paint(ell(0, -0.3, 0.12, 0.035), ink)
    im = bpy.data.images.new(name, W, H, alpha=True); im.pixels = np.flipud(rgba).ravel().tolist()
    im.pack(); return im

def head_mat(name, skin, faces):
    """Skin with drawn faces projected from the front. A Value node picks the face; it is animated."""
    m, nt, b = principled(name); b.inputs['Roughness'].default_value = 0.55
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0])
    # u = x / 1.15 + 0.5, v = z / 1.15 + 0.5 (head centre at the origin, face spans about 1.15 studs)
    def lin(sock, k, c):
        mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY_ADD'; mu.inputs[1].default_value = k; mu.inputs[2].default_value = c
        nt.links.new(sock, mu.inputs[0]); return mu.outputs[0]
    u = lin(sep.outputs['X'], 1 / 1.6, 0.5); vv = lin(sep.outputs['Z'], 1 / 1.6, 0.47)
    cmb = nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(u, cmb.inputs['X']); nt.links.new(vv, cmb.inputs['Y'])
    front = nt.nodes.new('ShaderNodeMath'); front.operation = 'LESS_THAN'; front.inputs[1].default_value = -0.05
    gm = nt.nodes.new('ShaderNodeNewGeometry'); vtr = nt.nodes.new('ShaderNodeVectorTransform'); vtr.convert_from = 'WORLD'; vtr.convert_to = 'OBJECT'; vtr.vector_type = 'NORMAL'
    nt.links.new(gm.outputs['Normal'], vtr.inputs[0]); s2 = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(vtr.outputs[0], s2.inputs[0])
    neg = nt.nodes.new('ShaderNodeMath'); neg.operation = 'MULTIPLY'; neg.inputs[1].default_value = -1; nt.links.new(s2.outputs['Y'], neg.inputs[0])
    nt.links.new(neg.outputs[0], front.inputs[0])  # the face points to local +Y: -(-Y) < -0.05 -> facing +Y
    pick = nt.nodes.new('ShaderNodeValue'); pick.name = 'FacePick'; pick.outputs[0].default_value = 0
    col = (*skin, 1); col_sock = None; alpha_sock = None
    for i, f in enumerate(faces):
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = f; t.extension = 'CLIP'; t.interpolation = 'Cubic'; nt.links.new(cmb.outputs[0], t.inputs['Vector'])
        if col_sock is None: col_sock, alpha_sock = t.outputs['Color'], t.outputs['Alpha']; continue
        eq = nt.nodes.new('ShaderNodeMath'); eq.operation = 'COMPARE'; eq.inputs[1].default_value = i; eq.inputs[2].default_value = 0.5; nt.links.new(pick.outputs[0], eq.inputs[0])
        mc = nt.nodes.new('ShaderNodeMix'); mc.data_type = 'RGBA'; nt.links.new(eq.outputs[0], mc.inputs['Factor']); nt.links.new(col_sock, mc.inputs[6]); nt.links.new(t.outputs['Color'], mc.inputs[7])
        ma = nt.nodes.new('ShaderNodeMix'); ma.data_type = 'FLOAT'; nt.links.new(eq.outputs[0], ma.inputs['Factor']); nt.links.new(alpha_sock, ma.inputs[2]); nt.links.new(t.outputs['Alpha'], ma.inputs[3])
        col_sock, alpha_sock = mc.outputs[2], ma.outputs[0]
    fa = nt.nodes.new('ShaderNodeMath'); fa.operation = 'MULTIPLY'; nt.links.new(alpha_sock, fa.inputs[0]); nt.links.new(front.outputs[0], fa.inputs[1])
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.inputs[6].default_value = col
    nt.links.new(fa.outputs[0], mix.inputs['Factor']); nt.links.new(col_sock, mix.inputs[7]); nt.links.new(mix.outputs[2], b.inputs['Base Color'])
    return m, pick

# ---------------- geometry helpers ----------------
def link(o, parent=None):
    if o.name not in sc.collection.objects: sc.collection.objects.link(o)
    if parent: o.parent = parent
    return o

def box(name, size, loc, m, bevel=0.04, parent=None):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); o.location = loc; link(o, parent)
    if bevel:
        bv = o.modifiers.new('bev', 'BEVEL'); bv.width = bevel; bv.segments = 2; bv.limit_method = 'ANGLE'
    me.materials.append(m); return o

def empty(name, loc, parent=None):
    o = bpy.data.objects.new(name, None); o.empty_display_size = 0.3; o.location = loc; return link(o, parent)

def rounded_cyl(name, r, h, loc, m, bevel=0.25, parent=None):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=r, radius2=r, depth=h)
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); o.location = loc; link(o, parent)
    bv = o.modifiers.new('bev', 'BEVEL'); bv.width = bevel; bv.segments = 6; bv.limit_method = 'ANGLE'
    for p in me.polygons: p.use_smooth = True
    me.materials.append(m); return o

def ellipsoid(name, scale, loc, m, parent=None, rot=(0, 0, 0)):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=1)
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); o.location = loc; o.scale = scale; o.rotation_euler = rot; link(o, parent)
    for p in me.polygons: p.use_smooth = True
    me.materials.append(m); return o

# ---------------- world and light ----------------
w = bpy.data.worlds.new('world'); sc.world = w; w.use_nodes = True; wt = w.node_tree
env = wt.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(os.path.join(A, 'hdri', 'kloofendal_2k.hdr'))
mp = wt.nodes.new('ShaderNodeMapping'); tcw = wt.nodes.new('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value = (0, 0, math.radians(200))
wt.links.new(tcw.outputs['Generated'], mp.inputs['Vector']); wt.links.new(mp.outputs['Vector'], env.inputs['Vector'])
wt.links.new(env.outputs['Color'], wt.nodes['Background'].inputs['Color'])
wt.nodes['Background'].inputs['Strength'].default_value = {'day': 0.9, 'golden': 0.55, 'overcast': 1.25}[_LIGHT]

sun_d = Vector({'day': (-0.45, -0.55, -0.62), 'golden': (-0.75, -0.5, -0.28), 'overcast': (-0.3, -0.4, -0.85)}[_LIGHT]).normalized()
sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = {'day': 4.2, 'golden': 3.6, 'overcast': 0.9}[_LIGHT]
sun.color = {'day': (1.0, 0.93, 0.82), 'golden': (1.0, 0.62, 0.36), 'overcast': (0.9, 0.95, 1.0)}[_LIGHT]
sun.angle = math.radians({'day': 3.5, 'golden': 2.5, 'overcast': 25}[_LIGHT])
if _LIGHT == 'golden':  # warm the sky light too
    _mx = wt.nodes.new('ShaderNodeMix'); _mx.data_type = 'RGBA'; _mx.blend_type = 'MULTIPLY'; _mx.inputs['Factor'].default_value = 1
    _mx.inputs[7].default_value = (1.0, 0.72, 0.5, 1); wt.links.new(env.outputs['Color'], _mx.inputs[6])
    wt.links.new(_mx.outputs[2], wt.nodes['Background'].inputs['Color'])
so = bpy.data.objects.new('sun', sun); so.rotation_euler = sun_d.to_track_quat('-Z', 'Y').to_euler(); link(so)

# ---------------- the street ----------------
grass = (concrete('snow', (0.86, 0.88, 0.93), 0.04, 6.0) if _GROUND == 'snow' else
         tex_mat('grass', 'aerial_grass_rock', 10, hsv=(0.5, 1.5, 0.75), rough_add=0.2) if _GROUND == 'autumn' else
         tex_mat('grass', 'aerial_grass_rock', 10, hsv=(0.585, 1.6, 0.7), rough_add=0.2))
asphalt = tex_mat('asphalt', 'asphalt_02', 14, tint=(0.75, 0.75, 0.8))
slab = concrete('slab', (0.66, 0.64, 0.6)); curbm = concrete('curb', (0.6, 0.58, 0.55))
seam = flat('seam', (0.25, 0.24, 0.22), 0.95); yellow = flat('yellow', (0.85, 0.62, 0.08), 0.6)
box('ground', (600, 400, 1), (0, -204, -0.5), grass, 0)
box('road', (600, 60, 0.6), (0, 35, -0.3), asphalt, 0)
for i in range(-18, 19): box(f'line{i}', (6, 0.5, 0.05), (i * 12, 36, 0.02), yellow, 0)
box('curb', (600, 0.8, 0.9), (0, 4.6, -0.05), curbm, 0.06)
box('seambed', (600, 9, 0.5), (0, 0, 0.0), seam, 0)
for i in range(-40, 41): box(f'slab{i}', (7.85, 8.8, 0.6), (i * 8, 0, 0.0), slab, 0.08)
# lawn path to the door
for j in range(5): box(f'path{j}', (5, 3.9, 0.5), (0, -6.5 - j * 4.1, 0.0), slab, 0.08)

def gable(name, w_, d_, h_, loc, m):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    v = [bm.verts.new(p) for p in [(-w_ / 2, -d_ / 2, 0), (w_ / 2, -d_ / 2, 0), (w_ / 2, d_ / 2, 0), (-w_ / 2, d_ / 2, 0), (-w_ / 2, 0, h_), (w_ / 2, 0, h_)]]
    for f in [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)]: bm.faces.new([v[i] for i in f])
    bm.normal_update(); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); o.location = loc; link(o); me.materials.append(m)
    so_ = o.modifiers.new('sol', 'SOLIDIFY'); so_.thickness = 0.5; return o

trim = flat('trim', (0.9, 0.9, 0.87), 0.45); glassm = glass('glass'); doorm = flat('door', tuple(TOWN.get('door', (0.32, 0.17, 0.08))), 0.5)
roofm = concrete('snowroof', (0.88, 0.9, 0.95), 0.03, 3.0) if _GROUND == 'snow' else tex_mat('roof', 'roof_slates_03', 8, tint=(0.55, 0.55, 0.6))
def window(x, z, front_y, wdt=5.0, hgt=6.0):
    box('wframe', (wdt + 0.8, 0.5, hgt + 0.8), (x, front_y + 0.2, z), trim, 0.05)
    box('wglass', (wdt, 0.2, hgt), (x, front_y + 0.4, z), glassm, 0)
    box('wmull', (0.35, 0.3, hgt), (x, front_y + 0.5, z), trim, 0.03); box('wmull2', (wdt, 0.3, 0.35), (x, front_y + 0.5, z), trim, 0.03)
    box('wsill', (wdt + 1.4, 1.0, 0.4), (x, front_y + 0.6, z - hgt / 2 - 0.5), trim, 0.05)

def house(cx, cy, W, D, H, wallm, roof_h=11):
    front = cy + D / 2
    box('house', (W, D, H), (cx, cy, H / 2), wallm, 0.1)
    box('found', (W + 0.6, D + 0.6, 1.2), (cx, cy, 0.4), curbm, 0.05)
    gable('roof', W + 3, D + 3, roof_h, (cx, cy, H), roofm)
    box('fascia', (W + 3.4, 0.6, 0.9), (cx, front + 1.6, H + 0.1), trim, 0.05)
    for wx in (-W / 3.2, W / 3.2):
        window(cx + wx, 5.2, front); window(cx + wx, 14.5, front)
    window(cx, 14.5, front, 4.0, 5.0)
    box('doorframe', (5.4, 0.5, 9.4), (cx, front + 0.2, 4.7), trim, 0.05)
    box('door', (4.2, 0.5, 8.4), (cx, front + 0.4, 4.2), doorm, 0.05)
    box('step', (7, 2.4, 0.8), (cx, front + 1.4, 0.3), curbm, 0.06)
    box('porchroof', (8, 3.4, 0.5), (cx, front + 1.7, 9.8), trim, 0.06)

_H = TOWN.get('houses', [[0.42, 0.52, 0.43], 'brick', [0.78, 0.72, 0.6]])
_wall = lambda i, v: tex_mat(f'brick{i}', 'red_brick', 9) if v == 'brick' else siding(f'siding{i}', tuple(v))
house(0, -40, 34, 18, 20, _wall(0, _H[0]))
house(-46, -42, 30, 18, 19, _wall(1, _H[1]))
house(46, -43, 30, 18, 19, _wall(2, _H[2]))
if TOWN.get('fence'):  # white picket fence 1.5 studs behind the sidewalk, open where the path meets it
    for i in range(-60, 61):
        x = i * 1.25
        if abs(x) < 3.2: continue
        box(f"picket{i}", (0.55, 0.3, 2.6), (x, -6.2, 1.2), trim, 0.06)
    for zz in (0.8, 2.0):
        for sx in (-1, 1): box(f'rail{zz}{sx}', (72, 0.25, 0.35), (sx * (3.2 + 36), -6.35, zz), trim, 0.04)

# ---------------- trees from Poly Haven, instanced ----------------
def load_gltf(name, path, target_h, split=False):
    """Import a glTF into hidden collections. split=True: one collection per mesh (a file can hold several
    tree variants side by side), each moved so its footprint is centred on the origin."""
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    objs = [o for o in bpy.data.objects if o not in before]
    for o in objs:
        for c in list(o.users_collection): c.objects.unlink(o)
        if o.type == 'MESH':  # blended leaves draw over walls in EEVEE: use dithered rendering
            for m in o.data.materials:
                if m:
                    try: m.surface_render_method = 'DITHERED'
                    except Exception: pass
    meshes = [o for o in objs if o.type == 'MESH']
    groups = [[o] for o in meshes] if split else [objs]
    out = []
    for gi, g in enumerate(groups):
        col = bpy.data.collections.new(f'{name}{gi}')
        for o in g: col.objects.link(o)
        bpy.context.view_layer.update()
        pts = [o.matrix_world @ Vector(c) for o in g if o.type == 'MESH' for c in o.bound_box]
        cx = (min(p.x for p in pts) + max(p.x for p in pts)) / 2; cy = (min(p.y for p in pts) + max(p.y for p in pts)) / 2
        lo = min(p.z for p in pts); hi = max(p.z for p in pts)
        if split:
            for o in g:
                if o.parent is None: o.location.x -= cx; o.location.y -= cy
        out.append((col, target_h / (hi - lo), lo))
    return out if split else out[0]

def inst(col, k, lo, x, y, rot, s=1.0):
    e = bpy.data.objects.new('inst_' + col.name, None); e.instance_type = 'COLLECTION'; e.instance_collection = col
    e.scale = (k * s, k * s, k * s); e.location = (x, y, -lo * k * s); e.rotation_euler = (0, 0, rot); link(e); return e

rng = np.random.default_rng(3)
firs = load_gltf('fir', os.path.join(A, 'models', 'fir_sapling_medium', 'fir_sapling_medium.gltf'), 34, split=True)
oak, ko, lo_ = load_gltf('oak', os.path.join(A, 'models', 'island_tree_02', 'island_tree_02.gltf'), 22)
shrub, ks, ls = load_gltf('shrub', os.path.join(A, 'models', 'shrub_sorrel_01', 'shrub_sorrel_01.gltf'), 2.6)
for i in range(30):
    for (yy, s0, s1, dx) in ((-70, 0.9, 1.2, 0), (-86, 1.0, 1.35, 5), (-102, 1.1, 1.5, 2)):
        col_, k_, l_ = firs[int(rng.integers(len(firs)))]
        inst(col_, k_ * 34 / 34, l_, -150 + i * 10.5 + dx + rng.uniform(-3, 3), yy + rng.uniform(-5, 5), rng.uniform(0, 6.28), rng.uniform(s0, s1))
for (x, y, s) in [(-27, -13, 0.75), (29, -15, 0.8), (-72, -16, 0.8), (74, -18, 0.85)]: inst(oak, ko, lo_, x, y, rng.uniform(0, 6.28), s)
for i in range(16):
    x = -15 + i * 2.0; inst(shrub, ks, ls, x if abs(x) > 4 else x + 9, -29.5 + rng.uniform(-0.5, 0.5), rng.uniform(0, 6.28), rng.uniform(0.8, 1.3))


exec(open(os.path.join(os.path.dirname(os.path.abspath(LIB_FILE if 'LIB_FILE' in globals() else __file__)), 'sets.py')).read())

# ---------------- render settings ----------------
r = sc.render; r.resolution_x, r.resolution_y = 1080, 1920; r.engine = 'BLENDER_EEVEE'
e = sc.eevee
for k_, v_ in (('taa_render_samples', int(os.environ.get('SAMPLES', '24'))), ('use_raytracing', True), ('use_shadows', True),
               ('shadow_ray_count', 2), ('shadow_step_count', 8), ('use_fast_gi', True), ('fast_gi_method', 'GLOBAL_ILLUMINATION'),
               ('use_motion_blur', False)):
    try: setattr(e, k_, v_)
    except Exception as ex: print('skip', k_, ex)
try: e.ray_tracing_options.resolution_scale = '2'
except Exception: pass
sc.view_settings.view_transform = 'AgX'
for lk in ('AgX - Punchy', 'Punchy', 'AgX - Medium High Contrast', 'Medium High Contrast'):
    try: sc.view_settings.look = lk; break
    except Exception: pass
sc.view_settings.exposure = float(os.environ.get('EXPOSURE', '-0.15'))
