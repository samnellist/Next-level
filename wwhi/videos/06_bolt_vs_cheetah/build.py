"""WWHI 06: Bolt vs Cheetah (Blender remake).

  blender -b -P build.py -- --stills 3.5,15.5,28.3,33.2     # check frames (PNG)
  blender -b -P build.py -- --shots all                     # one MP4 per shot
  blender -b -P build.py -- --shots S09,S14                 # re-render some shots
  blender -b -P build.py -- --save                          # just save the .blend
Race maths (real data):
  Bolt, Berlin 2009 (9.58): 10 m splits 1.89 2.88 3.78 4.64 5.47 6.29 7.10 7.92 8.75 9.58
  Sarah the cheetah, Cincinnati Zoo 2012: 100 m in 5.95 s
"""
import bpy, bmesh, math, os, sys, json, random
from mathutils import Vector, Euler
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'pipeline'))
import blib as B
from blib import R, fr
from config import ASSETS, ROOT

OUT = os.path.join(ROOT, 'build', '06_bolt')
TOTAL = 37.0

# ------------------------------------------------------------------ race model
SPL_T = [0.146, 1.89, 2.88, 3.78, 4.64, 5.47, 6.29, 7.10, 7.92, 8.75, 9.58]
SPL_D = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100]


def bolt_x(t):
    if t <= SPL_T[0]: return 0.0
    if t < SPL_T[1]:  # drive phase: smooth acceleration out of the blocks
        q = (t - SPL_T[0]) / (SPL_T[1] - SPL_T[0]); return 10 * q ** 1.45
    for i in range(1, len(SPL_T) - 1):
        if t < SPL_T[i + 1]:
            q = (t - SPL_T[i]) / (SPL_T[i + 1] - SPL_T[i]); return SPL_D[i] + 10 * q
    over = t - 9.58; return 100 + 11.6 * over - 1.6 * over * over if over < 3 else 120


V_CH, TAU = 22.3, 1.5   # x(5.95) = 100 m


def cheetah_x(t):
    if t <= 0: return 0.0
    if t <= 5.95: return V_CH * (t - TAU * (1 - math.exp(-t / TAU)))
    o = t - 5.95; v = V_CH * (1 - math.exp(-5.95 / TAU))
    return 100 + v * o - 4.0 * o * o if o < 2.5 else 100 + v * 2.5 - 25


assert abs(cheetah_x(5.95) - 100) < 0.6, cheetah_x(5.95)

# ------------------------------------------------------------------ timeline
# shot: (name, t0, t1)
SHOTS = [('S01', 0.0, 1.3), ('S02', 1.3, 2.7), ('S03', 2.7, 4.6), ('S04', 4.6, 7.2), ('S05', 7.2, 9.5),
         ('S06', 9.5, 12.5), ('S07', 12.5, 14.1), ('S08', 14.1, 16.3), ('S09', 16.3, 18.4), ('S10', 18.4, 20.4),
         ('S11', 20.4, 22.9), ('S12', 22.9, 24.9), ('S13', 24.9, 27.1), ('S14', 27.1, 30.3), ('S15', 30.3, 32.4),
         ('S16', 32.4, TOTAL)]


def shot_at(t):
    for n, a, b in SHOTS:
        if a <= t < b: return n, t - a
    return SHOTS[-1][0], t - SHOTS[-1][1]


def pw(t, pts):
    """piecewise-linear map from list of (t, value)"""
    if t <= pts[0][0]: return pts[0][1]
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if t <= b: return x + (y - x) * (t - a) / (b - a)
    return pts[-1][1]


def state(t):
    """everything that depends on story time t -> dict"""
    s, lt = shot_at(t)
    st = dict(shot=s, lt=lt, bolt=None, cheetah=None, rt=0.0, board=None, head=0.0, bracket=None, stand=False,
              max=None)
    if s in ('S01', 'S05'):
        st['stand'] = True
    if s == 'S02':
        st['bolt'] = 0.0; st['cheetah'] = 0.0; st['max'] = ((-48.4, -6.5), 15, 'shocked')
    if s == 'S03':  # Bolt solo, mid-race, slow motion
        rt = pw(t, [(2.7, 3.3), (4.6, 4.3)]); st.update(rt=rt, bolt=bolt_x(rt))
    if s == 'S04':  # Bolt solo finishing, board reads 9.58
        rt = pw(t, [(4.6, 8.85), (5.6, 9.58), (7.2, 10.4)]); st.update(rt=rt, bolt=bolt_x(rt), board=min(rt, 9.58))
    if s == 'S06':  # cheetah solo at full speed
        rt = pw(t, [(9.5, 2.6), (12.5, 4.6)]); st.update(rt=rt, cheetah=cheetah_x(rt))
    if s == 'S07':
        st.update(bolt=0.0, cheetah=0.0, max=((-48.2, -6.0), -55, 'wave'))
    if s in ('S08', 'S09'):  # race 1
        rt = pw(t, [(14.1, 0.0), (16.3, 3.6), (17.4, 5.95), (18.4, 6.25)])
        st.update(rt=rt, bolt=bolt_x(rt), cheetah=cheetah_x(rt), board=min(rt, 5.95))
    if s == 'S10':  # rewind
        rt = pw(t, [(18.4, 6.25), (18.9, 6.25), (20.2, 0.0)])
        st.update(rt=rt, bolt=bolt_x(rt), cheetah=cheetah_x(rt), max=((1.5, -6.3), 25, 'think'))
    if s in ('S11', 'S12', 'S13', 'S14'):  # race 2, Bolt +40 m
        rt = pw(t, [(22.9, 0.0), (24.9, 2.6), (27.1, 5.4), (28.0, 5.95), (30.3, 6.29 + 0.03)])
        st.update(rt=rt, head=40.0, bolt=40 + bolt_x(rt), cheetah=cheetah_x(rt))
        if s == 'S11': st['bracket'] = 40
        if s == 'S14': st['board'] = min(rt, 5.95)
    if s in ('S15', 'S16'):
        st.update(head=45.0, bolt=45.0, cheetah=0.0, bracket=45)
        st['max'] = ((-46.0, -6.2), 35, 'think') if s == 'S15' else ((ux(15.6), -10.6), -15, 'cheer')
    return st


# ------------------------------------------------------------------ world build
LANE = 1.22
Y_BOLT, Y_CH = -0.61, 0.61          # lane 4 / lane 5
X0 = -50.0                          # start line world X; finish at +50


def ux(u): return X0 + u


def build_set():
    s = B.new_scene()
    B.hdri_world(os.path.join(ASSETS, 'hdri', 'kloofendal_48d_partly_cloudy_puresky_4k.exr'), 1.0, rot_z=R(130))
    B.sun((52, 0, 38), energy=4.2, angle=1.5)

    # tartan track
    tart = bpy.data.materials.new('tartan'); tart.use_nodes = True; nt = tart.node_tree
    bsdf = nt.nodes['Principled BSDF']; bsdf.inputs['Roughness'].default_value = 0.9
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 40; nz.inputs['Detail'].default_value = 8
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (0.34, 0.07, 0.04, 1); ramp.color_ramp.elements[1].color = (0.52, 0.13, 0.07, 1)
    nt.links.new(nz.outputs['Fac'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], bsdf.inputs['Base Color'])
    fine = nt.nodes.new('ShaderNodeTexNoise'); fine.inputs['Scale'].default_value = 1500
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.25
    nt.links.new(fine.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], bsdf.inputs['Normal'])
    B.plane('track', (220, 8 * LANE + 1.0), (25, 0, 0), tart)
    B.plane('apron', (220, 3.5), (25, 4.88 + 0.5 + 1.75, -0.002), tart)
    white = B.pmat('line_white', (0.95, 0.95, 0.95), 0.6)
    for i in range(9):
        B.plane(f'lane{i}', (200, 0.05), (25, (i - 4) * LANE, 0.003), white)
    B.plane('startline', (0.05, 8 * LANE), (ux(0), 0, 0.004), white)
    # finish line with black/white photo-finish ticks
    B.plane('finishline', (0.05, 8 * LANE), (ux(100), 0, 0.004), white)
    # distance labels every 10 m, flat on the track inside lane 1
    for d in range(10, 100, 10):
        B.text(f'dist{d}', f'{d}m', (ux(d), -4.88 + 0.45, 0.004), 0.55, white, rot=(0, 0, R(90)), extrude=0.0)
        B.plane(f'tick{d}', (0.06, 0.6), (ux(d), -4.88 + 0.3, 0.004), white)
        B.text(f'distb{d}', f'{d}', (ux(d), 4.88 - 0.4, 0.004), 0.45, white, rot=(0, 0, R(90)), extrude=0.0)
    for i in range(8):
        B.text(f'lanenum{i}', str(i + 1), (ux(-1.6), (i - 3.5) * LANE, 0.004), 0.7, white, rot=(0, 0, R(-90)), extrude=0.0)
        B.text(f'lanenumf{i}', str(i + 1), (ux(101.4), (i - 3.5) * LANE, 0.004), 0.7, white, rot=(0, 0, R(-90)), extrude=0.0)

    # grass infield + outer grass
    grass = B.pbr_mat('grass', os.path.join(ASSETS, 'textures', 'grass'), 'leafy_grass', scale=90)
    B.plane('infield', (400, 160), (25, -4.88 - 0.5 - 80, -0.003), grass)
    B.plane('outfield', (400, 400), (25, 0, -0.03), B.pmat('far_grass', (0.12, 0.22, 0.06), 0.9))
    # kerb
    B.box('kerb', (200, 0.08, 0.06), (25, -4.88 - 0.5, 0.03), B.pmat('kerb', (0.9, 0.9, 0.9), 0.4))

    # barrier with banners
    wallm = B.pmat('wall', (0.02, 0.18, 0.42), 0.5)
    B.box('wall', (220, 0.25, 1.1), (25, 8.4, 0.55), wallm)
    cyan = B.pmat('banner_txt', (0.0, 0.8, 1.0), 0.4, emit=1.5)
    yel = B.pmat('banner_y', (1.0, 0.78, 0.0), 0.4, emit=1.2)
    for i, x in enumerate(range(-90, 140, 14)):
        B.text(f'ban{i}', 'WHAT IF?' if i % 2 == 0 else 'WHAT WOULD HAPPEN', (x, 8.26, 0.58), 0.55,
               cyan if i % 2 == 0 else yel, rot=(R(90), 0, 0), extrude=0.005)
    crowd_and_stands()
    gantry()
    return s


def crowd_and_stands():
    conc = B.pmat('concrete', (0.42, 0.42, 0.44), 0.85)
    me = bpy.data.meshes.new('stands'); bm = bmesh.new()
    for r in range(16):
        y = 9.2 + r * 0.9; z = 0.9 + r * 0.48
        bmesh.ops.create_cube(bm, size=1.0, matrix=__import__('mathutils').Matrix.LocRotScale(Vector((25, y + 0.45, z / 2)), None, Vector((240, 0.9, z))))
    bm.to_mesh(me); bm.free()
    o = B.link(bpy.data.objects.new('stands', me)); me.materials.append(conc)
    # crowd: one mesh, a body + head box per seat, random shirt colours
    rnd = random.Random(3)
    me = bpy.data.meshes.new('crowd'); bm = bmesh.new()
    col = bm.loops.layers.color.new('col')
    shirts = [(0.9, 0.85, 0.1), (0.05, 0.45, 0.15), (0.85, 0.1, 0.1), (0.1, 0.2, 0.7), (0.95, 0.95, 0.95), (0.05, 0.05, 0.05),
              (0.0, 0.6, 0.85), (0.9, 0.45, 0.1)]
    skins = [(0.95, 0.75, 0.6), (0.55, 0.35, 0.2), (0.3, 0.18, 0.1), (0.8, 0.6, 0.45)]
    from mathutils import Matrix
    for r in range(16):
        y = 9.2 + r * 0.9 + 0.45; z = 0.9 + r * 0.48
        x = -95.0
        while x < 145:
            x += rnd.uniform(0.45, 0.7)
            if rnd.random() < 0.12: continue
            h = rnd.uniform(0.5, 0.62); c = rnd.choice(shirts); sk = rnd.choice(skins)
            stand = rnd.random() < 0.25
            zz = z + (0.25 if stand else 0)
            for (sz, loc, cc) in (((0.38, 0.25, h), (x, y, zz + h / 2), c), ((0.2, 0.2, 0.22), (x, y - 0.02, zz + h + 0.12), sk)):
                res = bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.LocRotScale(Vector(loc), None, Vector(sz)))
                fs = {f for v in res['verts'] for f in v.link_faces}
                for f in fs:
                    for lp in f.loops: lp[col] = (*cc, 1)
    bm.to_mesh(me); bm.free()
    o = B.link(bpy.data.objects.new('crowd', me))
    m = bpy.data.materials.new('crowd'); m.use_nodes = True; nt = m.node_tree
    a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'col'
    nt.links.new(a.outputs['Color'], nt.nodes['Principled BSDF'].inputs['Base Color'])
    nt.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.8
    me.materials.append(m)
    # roof + floodlights
    roof = B.box('roof', (240, 9, 0.3), (25, 19.5, 10.5), B.pmat('roof', (0.15, 0.16, 0.18), 0.6), rot=(R(-8), 0, 0))
    lightm = B.pmat('flood', (1, 1, 0.95), 0.3, emit=8)
    for x in (-80, -20, 40, 100):
        B.box(f'mast{x}', (0.5, 0.5, 26), (x, 26, 13), B.pmat('mast', (0.5, 0.5, 0.52), 0.4, metal=0.8))
        B.box(f'lamp{x}', (4.5, 0.4, 2.2), (x, 25.6, 26.5), lightm, rot=(R(20), 0, 0))


BOARD = {}
GANTRY = []


def gantry():
    dark = B.pmat('board', (0.02, 0.02, 0.025), 0.4)
    metal = B.pmat('metal', (0.6, 0.6, 0.62), 0.3, metal=0.9)
    # finish posts + FINISH banner over the line (high, so runners stay clear)
    for y in (5.6,):
        GANTRY.append(B.box(f'fpost{y}', (0.18, 0.18, 4.6), (ux(100), y, 2.3), metal))
    GANTRY.append(B.box('fbanner', (0.12, 11.4, 0.9), (ux(100), 0, 4.4), B.pmat('fban', (0.0, 0.45, 0.75), 0.5)))
    GANTRY.append(B.text('finish_txt', 'FINISH', (ux(100) - 0.08, 0, 4.4), 0.7, B.pmat('white_e', (1, 1, 1), 0.4, emit=2),
           rot=(R(90), 0, R(-90)), extrude=0.005))
    GANTRY.append(B.text('finish_txt2', 'FINISH', (ux(100) + 0.08, 0, 4.4), 0.7, bpy.data.materials['white_e'],
           rot=(R(90), 0, R(90)), extrude=0.005))
    # timing board just before the finish, outside the track, facing the infield
    B.box('board', (5.2, 0.4, 2.0), (ux(96), 7.4, 3.1), dark, bevel=0.05)
    for x in (ux(94), ux(98)): B.box(f'bleg{x}', (0.25, 0.25, 2.2), (x, 7.5, 1.1), metal)
    t = B.text('board_txt', '0.00', (ux(96), 7.17, 3.05), 1.35, B.pmat('led', (1.0, 0.75, 0.05), 0.3, emit=12),
               rot=(R(90), 0, 0), font='Anton-Regular.ttf', extrude=0.01)
    BOARD['txt'] = t
    # second board behind the start for the wide shots
    B.text('board_lbl', 'OFFICIAL TIME', (ux(96), 7.17, 3.85), 0.28, bpy.data.materials['white_e'], rot=(R(90), 0, 0), extrude=0.003)


def brackets():
    yel = B.pmat('bracket', (1.0, 0.82, 0.0), 0.3, emit=3.0)
    out = {}
    for d in (40, 45):
        objs = [B.plane(f'br{d}', (d, 0.22), (ux(d / 2), Y_BOLT - 0.45, 0.006), yel),
                B.plane(f'br{d}a', (0.22, 1.1), (ux(0), Y_BOLT, 0.006), yel),
                B.plane(f'br{d}b', (0.22, 1.1), (ux(d), Y_BOLT, 0.006), yel)]
        # flat label (overhead shot) + upright label (3/4 shot)
        objs.append(B.text(f'brt{d}', f'{d} m', (ux(d / 2), Y_BOLT - 2.2, 0.01), 2.4, yel, rot=(0, 0, R(90)), extrude=0.0))
        if d == 40:
            objs.append(B.text(f'bru{d}', f'{d} m', (ux(d / 2), -3.2, 1.6), 2.2, yel, rot=(R(90), 0, R(-70)), extrude=0.08))
        else:
            objs.append(B.text(f'bru{d}', f'{d} m HEAD START', (ux(d / 2) - 2, -2.6, 2.4), 1.6, yel, rot=(R(90), 0, R(-15)), extrude=0.06))
        out[d] = objs
    return out


# ------------------------------------------------------------------ actors
def cheetah_coat(objs):
    """Procedural cheetah coat on the galloping model (tan, white belly, solid black spots)."""
    m = bpy.data.materials.new('cheetah_coat'); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 0.75
    b.inputs['Sheen Weight'].default_value = 0.12; b.inputs['Sheen Roughness'].default_value = 0.5
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'], sep.inputs['Vector'])
    vor = nt.nodes.new('ShaderNodeTexVoronoi'); vor.inputs['Scale'].default_value = 42; vor.inputs['Randomness'].default_value = 0.9
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (0.28, 1.0, 0.68)
    nt.links.new(tc.outputs['Generated'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], vor.inputs['Vector'])
    spot = nt.nodes.new('ShaderNodeMath'); spot.operation = 'LESS_THAN'; spot.inputs[1].default_value = 0.36
    nt.links.new(vor.outputs['Distance'], spot.inputs[0])
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 12
    base = nt.nodes.new('ShaderNodeValToRGB')
    base.color_ramp.elements[0].color = (0.55, 0.30, 0.08, 1); base.color_ramp.elements[1].color = (0.78, 0.50, 0.17, 1)
    nt.links.new(nz.outputs['Fac'], base.inputs['Fac'])
    geo = nt.nodes.new('ShaderNodeNewGeometry'); nsep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(geo.outputs['Normal'], nsep.inputs['Vector'])
    belly = nt.nodes.new('ShaderNodeMapRange'); belly.inputs['From Min'].default_value = -0.75; belly.inputs['From Max'].default_value = -0.35
    belly.inputs['To Min'].default_value = 0.0; belly.inputs['To Max'].default_value = 1.0
    nt.links.new(nsep.outputs['Z'], belly.inputs['Value'])
    mix1 = nt.nodes.new('ShaderNodeMix'); mix1.data_type = 'RGBA'
    mix1.inputs['B'].default_value = (0.93, 0.88, 0.76, 1)
    inv = nt.nodes.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
    nt.links.new(belly.outputs['Result'], inv.inputs[1]); inv.inputs[0].default_value = 1.0
    nt.links.new(inv.outputs[0], mix1.inputs['Factor']); nt.links.new(base.outputs['Color'], mix1.inputs['A'])
    mix2 = nt.nodes.new('ShaderNodeMix'); mix2.data_type = 'RGBA'; mix2.inputs['B'].default_value = (0.02, 0.015, 0.01, 1)
    nt.links.new(spot.outputs[0], mix2.inputs['Factor']); nt.links.new(mix1.outputs['Result'], mix2.inputs['A'])
    nt.links.new(mix2.outputs['Result'], b.inputs['Base Color'])
    for o in objs:
        if o.type == 'MESH' and o.name.startswith('Bone'): o.hide_render = True
        elif o.type == 'MESH':
            o.data.materials.clear(); o.data.materials.append(m)
            for p in o.data.polygons: p.use_smooth = True


def kit_material(obj):
    """Jamaica kit on the low-poly runner, painted by rest-pose height (local units)."""
    me = obj.data
    bm = bmesh.new(); bm.from_mesh(me)                       # weld split faces (else subsurf looks scaly)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.02)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    vs = [v.co for v in me.vertices]
    mn = Vector([min(v[i] for v in vs) for i in range(3)]); mx = Vector([max(v[i] for v in vs) for i in range(3)])
    m = bpy.data.materials.new('kit'); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 0.55
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = mx - mn; mp.inputs['Location'].default_value = mn
    nt.links.new(tc.outputs['Generated'], mp.inputs['Vector'])
    sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(mp.outputs['Vector'], sep.inputs['Vector'])
    # build colour with a chain of "if z in band" mixes
    def band(lo, hi):
        a = nt.nodes.new('ShaderNodeMath'); a.operation = 'GREATER_THAN'; a.inputs[1].default_value = lo
        c = nt.nodes.new('ShaderNodeMath'); c.operation = 'LESS_THAN'; c.inputs[1].default_value = hi
        nt.links.new(sep.outputs['Z'], a.inputs[0]); nt.links.new(sep.outputs['Z'], c.inputs[0])
        mm = nt.nodes.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'
        nt.links.new(a.outputs[0], mm.inputs[0]); nt.links.new(c.outputs[0], mm.inputs[1]); return mm
    absx = nt.nodes.new('ShaderNodeMath'); absx.operation = 'ABSOLUTE'; nt.links.new(sep.outputs['X'], absx.inputs[0])
    torso = nt.nodes.new('ShaderNodeMath'); torso.operation = 'LESS_THAN'; torso.inputs[1].default_value = 1.45
    nt.links.new(absx.outputs[0], torso.inputs[0])
    vest = band(0.4, 4.1); vt = nt.nodes.new('ShaderNodeMath'); vt.operation = 'MULTIPLY'
    nt.links.new(vest.outputs[0], vt.inputs[0]); nt.links.new(torso.outputs[0], vt.inputs[1])
    trim = band(0.4, 0.75)
    shorts = band(-2.4, 0.4); shoes = band(-99, -6.85); hair = band(6.0, 99)
    layers = [((0.33, 0.17, 0.09), None), ((0.02, 0.02, 0.02), shoes), ((0.0, 0.42, 0.18), shorts),
              ((1.0, 0.78, 0.0), vt), ((0.0, 0.42, 0.18), trim), ((0.04, 0.03, 0.02), hair)]
    prev = None
    for colr, msk in layers:
        if msk is None:
            rgb = nt.nodes.new('ShaderNodeRGB'); rgb.outputs[0].default_value = (*colr, 1); prev = rgb.outputs[0]; continue
        mx_ = nt.nodes.new('ShaderNodeMix'); mx_.data_type = 'RGBA'; mx_.inputs['B'].default_value = (*colr, 1)
        nt.links.new(msk.outputs[0], mx_.inputs['Factor']); nt.links.new(prev, mx_.inputs['A']); prev = mx_.outputs['Result']
    nt.links.new(prev, b.inputs['Base Color'])
    me.materials.clear(); me.materials.append(m)
    for p in me.polygons: p.use_smooth = True
    sub = obj.modifiers.new('sub', 'SUBSURF'); sub.levels = 1; sub.render_levels = 2
    # keep the armature deform first
    while obj.modifiers[0].name == 'sub' and len(obj.modifiers) > 1:
        bpy.ops.object.modifier_move_down({'object': obj}, modifier='sub') if False else None
        break


def ground_offset(root, arm, action, frames):
    s = bpy.context.scene; lo = 1e9
    ad = arm.animation_data or arm.animation_data_create(); ad.action = action
    meshes = [o for o in bpy.data.objects if o.type == 'MESH' and o.find_armature() == arm]
    for f in frames:
        s.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
        for o in meshes:
            oe = o.evaluated_get(dg); me = oe.to_mesh()
            mw = oe.matrix_world
            lo = min(lo, min((mw @ v.co).z for v in me.vertices)); oe.to_mesh_clear()
    ad.action = None
    return lo


def build_actors():
    acts_before = set(bpy.data.actions)
    ch_root, ch_objs = B.import_glb(os.path.join(ASSETS, 'models', 'cheetah_run.glb'), 'CHEETAH', 0.62)
    ch_act = [a for a in bpy.data.actions if a not in acts_before][0]
    cheetah_coat(ch_objs)
    ch_arm = B.armature_of(ch_objs)
    acts_before = set(bpy.data.actions)
    bo_root, bo_objs = B.import_glb(os.path.join(ASSETS, 'models', 'runner.glb'), 'BOLT', 0.684)
    bo_act = [a for a in bpy.data.actions if a.name.startswith('runnin')][0]
    bo_arm = B.armature_of(bo_objs)
    body = max([o for o in bo_objs if o.type == 'MESH' and o.name != 'Icosphere'], key=lambda o: len(o.data.vertices))
    kit_material(body)
    # stand cheetah (realistic textured, static) for the portrait shots
    st_root, st_objs = B.import_glb(os.path.join(ASSETS, 'models', 'cheetah_stand.glb'), 'CHEETAH_STAND', 10.0)
    # rest heights -> ground offsets
    ch_lo = ground_offset(ch_root, ch_arm, ch_act, range(0, 12))
    bo_lo = ground_offset(bo_root, bo_arm, bo_act, range(0, 20))
    st_lo = min((o.matrix_world @ Vector(c)).z for o in st_objs if o.type == 'MESH' for c in o.bound_box)
    st_len = max((o.matrix_world @ Vector(c)).y for o in st_objs if o.type == 'MESH' for c in o.bound_box) - \
        min((o.matrix_world @ Vector(c)).y for o in st_objs if o.type == 'MESH' for c in o.bound_box)
    print('offsets', ch_lo, bo_lo, st_lo, st_len)
    for arm in (ch_arm, bo_arm):
        for t in list(arm.animation_data.nla_tracks): arm.animation_data.nla_tracks.remove(t)
    return dict(ch=ch_root, ch_arm=ch_arm, ch_lo=ch_lo, ch_act=ch_act,
                bo=bo_root, bo_arm=bo_arm, bo_lo=bo_lo, bo_act=bo_act,
                st=st_root, st_lo=st_lo, st_len=st_len, st_objs=st_objs)


def build_max():
    arm = B.append_max('Max')
    tracks = {a: bpy.data.actions[a] for a in ('stand', 'shocked', 'wave', 'think', 'cheer')}
    root = bpy.data.objects.new('MAXROOT', None); B.link(root); arm.parent = root
    return root, arm, tracks


# ------------------------------------------------------------------ cameras
def cam_state(name, t, st):
    """camera location, target, lens, focus distance (None = no DOF) for shot `name` at time t"""
    lt = st['lt']; bx = ux(st['bolt']) if st['bolt'] is not None else None
    cx = ux(st['cheetah']) if st['cheetah'] is not None else None
    if name == 'S01':
        k = B.ease(lt / 1.3); loc = B.lerp((ux(0.4), -3.6, 0.55), (ux(0.4), -2.9, 0.6), k)
        return loc, (ux(0.4), Y_CH, 0.62), 40, None
    if name == 'S02':
        mx, my = st['max'][0]; return (mx - 0.6, my - 3.9, 1.25), (mx + 0.1, my + 0.2, 0.8), 36, 3.9
    if name == 'S03':
        return (bx - 0.3, -7.2, 1.0), (bx - 0.3, Y_BOLT, 0.95), 40, 6.6
    if name == 'S04':
        return (ux(109), -3.6, 0.9), (ux(93), 1.0, 1.1), 35, None
    if name == 'S05':
        a = R(-35 + 25 * B.ease(lt / 2.3)); c = Vector((ux(0.4), Y_CH, 0.55))
        return (c.x + 4.6 * math.cos(a), c.y + 4.6 * math.sin(a), 0.75), (c.x, c.y, 0.55), 55, 4.6
    if name == 'S06':
        d = 16 - 6 * lt / 3.0; return (cx + d, -3.2, 0.55), (cx + 0.5, Y_CH, 0.85), 85, None
    if name == 'S07':
        return (ux(-12.0), -3.0, 1.2), (ux(2.0), -2.4, 0.8), 24, None
    if name == 'S08':
        m = (bx + cx) / 2; return (m - 13, -7.0, 9.5), (m + 3, 0, 0), 32, None
    if name == 'S09':
        return (ux(116), -1.4, 2.6), (ux(70), 0, 0.0), 50, None
    if name == 'S10':
        mx, my = st['max'][0]; return (mx + 1.2, my - 3.2, 1.3), (mx - 0.3, my + 0.5, 0.55), 40, 3.4
    if name == 'S11':
        k = B.ease(lt / 2.5)
        return B.lerp((ux(-14), -3.5, 9.0), (ux(-12.5), -3.2, 8.6), k), (ux(0.5), 0.2, 0.0), 16, None
    if name == 'S12':
        return (bx + 8.5, -3.4, 0.5), (bx, Y_BOLT, 1.1), 45, None
    if name == 'S13':
        return (bx + 26, -5.2, 1.1), (bx - 4.0, 0.2, 0.8), 135, None
    if name == 'S14':
        return (ux(100), -15.0, 1.4), (ux(100), 0.0, 0.95), 75, None
    if name == 'S15':
        mx, my = st['max'][0]; return (mx + 1.0, my - 2.6, 1.2), (mx - 0.1, my + 0.4, 0.7), 40, 2.8
    if name == 'S16':
        k = B.ease(lt / 4.6); return B.lerp((ux(13.5), -15.5, 2.6), (ux(14.5), -14.2, 2.4), k), (ux(19), -3.0, 1.5), 24, None
    raise KeyError(name)


# ------------------------------------------------------------------ bake
def bake(A, MX, brk):
    sc = bpy.context.scene
    ends = [fr(b) - 1 for _, a, b in SHOTS]
    bk = B.Baker(ends)
    cams = {}
    for n, a, b in SHOTS:
        cams[n] = B.camera('CAM_' + n, 35)
        cams[n].data.shift_y = -0.06
    B.bind_cameras([(n, a, b, cams[n]) for n, a, b in SHOTS])
    mroot, marm, mtr = MX
    nfr = fr(TOTAL)
    CH_STRIDE, BO_STRIDE = 6.6, 4.9         # metres per anim cycle
    CH_CYC, BO_CYC = 12.0, 20.0              # frames per cycle in the source actions
    PH = {'ch': {}, 'bo': {}, 'max': {}}
    for f in range(1, nfr + 1):
        t = (f - 1) / 30.0
        st = state(t)
        # cheetah
        vis = st['cheetah'] is not None
        bk.key(A['ch'], 'location', f, (ux(st['cheetah'] or 0), Y_CH, -A['ch_lo']) if vis else (0, 0, -50))
        PH['ch'][f] = ((st['cheetah'] or 0) / CH_STRIDE * CH_CYC + (9 if (st['cheetah'] or 0) < 0.05 else 0)) % CH_CYC
        # bolt
        vis = st['bolt'] is not None
        bk.key(A['bo'], 'location', f, (ux(st['bolt'] or 0), Y_BOLT, -A['bo_lo']) if vis else (0, 0, -50))
        lean = R(10) if (st['bolt'] is not None and st['rt'] > 0.15) else 0.0
        bk.key(A['bo'], 'rotation_euler', f, (lean, 0, R(90)))
        bu = (st['bolt'] or 0) - st['head']
        PH['bo'][f] = (bu / BO_STRIDE * BO_CYC) % BO_CYC
        # standing cheetah
        bk.key(A['st'], 'location', f, (ux(0.4), Y_CH, -A['st_lo']) if st['stand'] else (0, 0, -60))
        # max
        if st['max']:
            (x, y), yaw, act = st['max']
            bk.key(mroot, 'location', f, (x, y, 0.0)); bk.key(mroot, 'rotation_euler', f, (0, 0, R(yaw)))
        else:
            bk.key(mroot, 'location', f, (0, -200, -50))
        ma = st['max'][2] if st['max'] else 'stand'
        PH['max'][f] = (mtr[ma], 1 + (st['lt'] * 30.0) % (48 if ma in ('think', 'stand') else 24 if ma != 'cheer' else 20))
        for o in GANTRY:
            bk.key(o, 'hide_render', f, st['shot'] == 'S14')
        # brackets
        for d, objs in brk.items():
            for o in objs:
                bk.key(o, 'hide_render', f, st['bracket'] != d)
        # camera
        n = st['shot']; loc, tgt, lens, focus = cam_state(n, t, st)
        cam = cams[n]; cam.location = loc
        if tgt is None: cam.rotation_euler = (0, 0, R(-90))
        else: B.look_at(cam, tgt)
        bk.key(cam, 'location', f, tuple(loc)); bk.key(cam, 'rotation_euler', f, tuple(cam.rotation_euler))
        bk.key(cam.data, 'lens', f, lens)
        if focus is not None:
            cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 2.0
            bk.key(cam.data.dof, 'focus_distance', f, focus)
        # board
        BOARD.setdefault('vals', {})[f] = st['board']
    bk.write()
    B.bake_action(A['ch_arm'], range(1, nfr + 1), lambda f: (A['ch_act'], PH['ch'][f]), 'cheetah_baked', ends)
    B.bake_action(A['bo_arm'], range(1, nfr + 1), lambda f: (A['bo_act'], PH['bo'][f]), 'bolt_baked', ends)
    B.bake_action(marm, range(1, nfr + 1), lambda f: PH['max'][f], 'max_baked', ends)
    # camera DOF for focus objects
    for n in ('S01',):
        cams[n].data.dof.use_dof = True; cams[n].data.dof.focus_distance = 2.2; cams[n].data.dof.aperture_fstop = 2.4
    for n in ('S03', 'S06', 'S12', 'S13', 'S14'):
        c = cams[n].data; c.dof.use_dof = True; c.dof.aperture_fstop = 2.8
        c.dof.focus_object = A['ch'] if n == 'S06' else A['bo']
    cams['S14'].data.dof.focus_object = None; cams['S14'].data.dof.focus_distance = 15.0; cams['S14'].data.dof.aperture_fstop = 4
    return cams


def board_handler(scene, *_):
    v = BOARD['vals'].get(scene.frame_current)
    BOARD['txt'].data.body = '' if v is None else f'{max(v, 0):.2f}'


def main():
    a = B.args()
    os.makedirs(OUT, exist_ok=True)
    build_set()
    brk = brackets()
    A = build_actors()
    MX = build_max()
    bake(A, MX, brk)
    bpy.app.handlers.frame_change_pre.clear()
    bpy.app.handlers.frame_change_pre.append(board_handler)
    sc = bpy.context.scene; sc.frame_start = 1; sc.frame_end = fr(TOTAL)
    if a.get('engine') == 'cycles':
        sc.render.engine = 'CYCLES'; sc.cycles.samples = int(a.get('samples', 32)); sc.cycles.use_denoising = True
    if a.get('fast'):    # cloud / no-GPU mode: lighter EEVEE settings
        e = sc.eevee
        for k, v in (('taa_render_samples', int(a.get('samples', 12))), ('use_raytracing', False), ('shadow_ray_count', 1),
                     ('shadow_step_count', 3), ('use_fast_gi', False)):
            try: setattr(e, k, v)
            except Exception: pass
    if a.get('res'):
        sc.render.resolution_percentage = int(a['res'])
    if a.get('save'):
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, '06_bolt.blend'))
    if a.get('stills'):
        os.makedirs(os.path.join(OUT, 'stills'), exist_ok=True)
        import time
        for ts in str(a['stills']).split(','):
            t0 = time.time(); p = os.path.join(OUT, 'stills', f'still_{float(ts):05.2f}.png')
            B.render_still(float(ts), p); print(f'STILL {ts}s {time.time() - t0:.1f}s -> {p}', flush=True)
    if a.get('bench'):   # time per frame + estimate for a 35 s video
        import time
        os.makedirs(os.path.join(OUT, 'stills'), exist_ok=True)
        times = []
        for t in (26.0, 26.0 + 1 / 30, 26.0 + 2 / 30):
            t0 = time.time(); B.render_still(t, os.path.join(OUT, 'stills', 'bench.png')); times.append(time.time() - t0)
        per = sum(times[1:]) / 2
        print(f'BENCH first frame (incl. shader compile) {times[0]:.1f}s, then {per:.1f}s per frame; '
              f'35 s video = {35 * 30} frames = about {35 * 30 * per / 60:.0f} min', flush=True)
    if a.get('shots'):
        want = [n for n, *_ in SHOTS] if a['shots'] == 'all' else a['shots'].split(',')
        log = os.path.join(OUT, 'shots', 'render_log.txt'); os.makedirs(os.path.dirname(log), exist_ok=True)
        import time
        for n, t0, t1 in SHOTS:
            if n not in want: continue
            p = os.path.join(OUT, 'shots', f'{n}.mp4')
            if os.path.exists(p) and a.get('resume'): continue
            s0 = time.time()
            ok = B.render_shot(fr(t0), fr(t1) - 1, p)
            with open(log, 'a') as fh: fh.write(f'{n} {"ok" if ok else "FAILED"} {time.time() - s0:.0f}s\n')
            print(f'SHOT {n} {"ok" if ok else "FAILED"} {time.time() - s0:.0f}s', flush=True)


main()
