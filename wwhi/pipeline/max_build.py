"""Build Max (the mascot) once and save him to assets/max.blend.

Max: stylised kid, big head, brown hair, cyan hoodie with a "?" on the chest.
Every body part is a smooth subdivided mesh parented to a bone, so poses and
expressions are plain bone actions that any video can reuse:
  stand, run, wave, cheer, think, slump, jump, shocked
Run:  blender -b -P max_build.py      (or: python max_build.py with the bpy module)
"""
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix, Euler
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import ASSETS, FONTS

R = math.radians
CYAN = (0.0, 0.62, 0.86); CYAN_D = (0.0, 0.42, 0.62)
SKIN = (0.95, 0.66, 0.50); HAIR = (0.20, 0.10, 0.04)
JEANS = (0.06, 0.10, 0.22); WHITE = (0.92, 0.92, 0.92); IRIS = (0.18, 0.09, 0.03)


def mat(name, col, rough=0.6, sss=0.0, sheen=0.0, emit=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1)
    b.inputs['Roughness'].default_value = rough
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Radius'].default_value = (0.9, 0.35, 0.2)
        b.inputs['Subsurface Scale'].default_value = 0.03
    if sheen:
        b.inputs['Sheen Weight'].default_value = sheen
    if emit:
        b.inputs['Emission Color'].default_value = (*col, 1)
        b.inputs['Emission Strength'].default_value = emit
    return m


def finish(o, m, sub=2, smooth=True):
    o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
    if sub:
        md = o.modifiers.new('sub', 'SUBSURF'); md.levels = 1; md.render_levels = sub
    return o


def sphere(name, loc, r, scale=(1, 1, 1), m=None, seg=24):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.scale = scale
    return finish(o, m, sub=1) if m else o


def capsule(name, a, b, r, m, r2=None):
    """rounded limb from point a to b"""
    a, b = Vector(a), Vector(b); L = (b - a).length
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=r, radius2=r2 or r, depth=L)
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.location = (a + b) / 2
    o.rotation_euler = (b - a).to_track_quat('Z', 'Y').to_euler()
    finish(o, m, sub=2)
    # end caps as spheres so joints look round
    ca = sphere(name + '_ca', a, r, m=m)
    cb = sphere(name + '_cb', b, r2 or r, m=m)
    return o, ca, cb


def torus(name, loc, R1, r1, rot, m, arc=None):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    n, k = 32, 12
    verts = []
    for i in range(n + (1 if arc else 0)):
        a = (arc[0] + (arc[1] - arc[0]) * i / n) if arc else 2 * math.pi * i / n
        ring = []
        for j in range(k):
            bb = 2 * math.pi * j / k
            ring.append(bm.verts.new(((R1 + r1 * math.cos(bb)) * math.cos(a), (R1 + r1 * math.cos(bb)) * math.sin(a), r1 * math.sin(bb))))
        verts.append(ring)
    rng = range(len(verts) - 1) if arc else range(len(verts))
    for i in rng:
        A = verts[i]; B = verts[(i + 1) % len(verts)]
        for j in range(k):
            bm.faces.new((A[j], A[(j + 1) % k], B[(j + 1) % k], B[j]))
    if arc:
        bm.faces.new(verts[0][::-1]); bm.faces.new(verts[-1])
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    return finish(o, m, sub=1)


def rbox(name, loc, size, m, bevel=0.03, rot=(0, 0, 0)):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.scale = size; o.rotation_euler = rot
    bpy.context.view_layer.objects.active = o
    md = o.modifiers.new('bev', 'BEVEL'); md.width = bevel; md.segments = 3; md.affect = 'EDGES'
    return finish(o, m, sub=2)


# --------------------------------------------------------------------------- rig
BONES = {  # name: (head, tail, parent)
    'root':   ((0, 0, 0), (0, 0.25, 0), None),
    'hips':   ((0, 0, 0.56), (0, 0, 0.74), 'root'),
    'chest':  ((0, 0, 0.74), (0, 0, 0.98), 'hips'),
    'head':   ((0, 0, 1.0), (0, 0, 1.42), 'chest'),
    'brow.L': ((0.075, -0.19, 1.27), (0.075, -0.19, 1.31), 'head'),
    'brow.R': ((-0.075, -0.19, 1.27), (-0.075, -0.19, 1.31), 'head'),
    'mouth':  ((0, -0.20, 1.10), (0, -0.20, 1.13), 'head'),
    'mouth_o': ((0, -0.20, 1.095), (0, -0.20, 1.125), 'head'),
    'eyes':   ((0, -0.15, 1.20), (0, -0.15, 1.24), 'head'),
}
for s, x in (('L', 1), ('R', -1)):
    BONES[f'arm_up.{s}'] = ((0.2 * x, 0, 0.93), (0.22 * x, 0, 0.72), 'chest')
    BONES[f'arm_lo.{s}'] = ((0.22 * x, 0, 0.72), (0.23 * x, 0, 0.53), f'arm_up.{s}')
    BONES[f'leg_up.{s}'] = ((0.085 * x, 0, 0.56), (0.085 * x, 0, 0.31), 'hips')
    BONES[f'leg_lo.{s}'] = ((0.085 * x, 0, 0.31), (0.085 * x, 0, 0.06), f'leg_up.{s}')


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    ad = bpy.data.armatures.new('Max_rig'); arm = bpy.data.objects.new('Max', ad)
    sc.collection.objects.link(arm); bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='EDIT')
    for n, (h, t, p) in BONES.items():
        b = ad.edit_bones.new(n); b.head = h; b.tail = t
        if p: b.parent = ad.edit_bones[p]; b.use_connect = False
    bpy.ops.object.mode_set(mode='OBJECT')
    ad.display_type = 'STICK'

    hood = mat('max_hoodie', CYAN, 0.85, sheen=0.4); hood_d = mat('max_hoodie_dark', CYAN_D, 0.85, sheen=0.4)
    skin = mat('max_skin', SKIN, 0.5, sss=0.25); hair = mat('max_hair', HAIR, 0.55)
    jeans = mat('max_jeans', JEANS, 0.8); white = mat('max_white', WHITE, 0.35)
    eyew = mat('max_eyewhite', (0.97, 0.97, 0.97), 0.15); iris = mat('max_iris', IRIS, 0.1)
    pupil = mat('max_pupil', (0.01, 0.01, 0.01), 0.05); shine = mat('max_shine', (1, 1, 1), 0.1, emit=6)
    mouth = mat('max_mouth', (0.35, 0.05, 0.06), 0.5); sole = mat('max_sole', (0.0, 0.55, 0.78), 0.5)

    parts = {}  # bone -> objects

    def add(bone, *objs):
        parts.setdefault(bone, []).extend(objs)

    # head
    add('head', sphere('head', (0, 0, 1.20), 0.21, (1.0, 0.94, 0.97), skin, seg=40))
    add('head', sphere('cheek.L', (0.11, -0.13, 1.13), 0.06, (1, 0.6, 0.8), mat('max_blush', (0.98, 0.55, 0.45), 0.5, sss=0.2)))
    add('head', sphere('cheek.R', (-0.11, -0.13, 1.13), 0.06, (1, 0.6, 0.8), bpy.data.materials['max_blush']))
    add('head', sphere('ear.L', (0.205, 0.0, 1.19), 0.045, (0.6, 1, 1.1), skin))
    add('head', sphere('ear.R', (-0.205, 0.0, 1.19), 0.045, (0.6, 1, 1.1), skin))
    add('head', sphere('nose', (0, -0.205, 1.165), 0.026, (1.1, 0.9, 0.85), skin))
    # hair: cap + swept fringe tufts
    cap = sphere('hair_cap', (0, 0.015, 1.235), 0.222, (1.04, 1.0, 0.95), None, seg=40)
    bm = bmesh.new(); bm.from_mesh(cap.data)
    kill = [v for v in bm.verts if (v.co.z < -0.02 and v.co.y < 0.0) or v.co.z < -0.12 or (v.co.y < -0.12 and v.co.z < 0.07)]
    bmesh.ops.delete(bm, geom=kill, context='VERTS'); bm.to_mesh(cap.data); bm.free()
    so = cap.modifiers.new('sol', 'SOLIDIFY'); so.thickness = 0.03; so.offset = 1
    finish(cap, hair, sub=2); add('head', cap)
    for i, (x, z, rx, ry, s) in enumerate([(-0.11, 1.33, 30, 20, 0.075), (-0.03, 1.35, 35, 5, 0.085), (0.06, 1.345, 30, -15, 0.08),
                                           (0.13, 1.31, 25, -30, 0.065), (0.0, 1.40, 10, 0, 0.09), (-0.15, 1.27, 40, 40, 0.06)]):
        t = sphere(f'tuft{i}', (x, -0.14, z), s, (0.9, 1.4, 0.55), hair)
        t.rotation_euler = (R(rx), R(ry), 0); add('head', t)
    # eyes (big and expressive)
    for s, x in (('L', 0.078), ('R', -0.078)):
        add('eyes', sphere(f'eye.{s}', (x, -0.162, 1.21), 0.058, (1, 0.62, 1.12), eyew, seg=32))
        add('eyes', sphere(f'iris.{s}', (x * 0.97, -0.197, 1.205), 0.034, (1, 0.35, 1.1), iris))
        add('eyes', sphere(f'pupil.{s}', (x * 0.97, -0.207, 1.205), 0.018, (1, 0.3, 1.1), pupil))
        add('eyes', sphere(f'shine.{s}', (x * 0.97 + 0.012, -0.214, 1.222), 0.008, (1, 0.5, 1), shine))
        add(f'brow.{s}', rbox(f'brow.{s}', (x, -0.196, 1.29), (0.055, 0.02, 0.014), hair, 0.006, rot=(0, R(-8 if x > 0 else 8), 0)))
    add('mouth', torus('mouth_smile', (0, -0.198, 1.125), 0.048, 0.011, (R(90), 0, 0), mouth, arc=(math.pi * 1.15, math.pi * 1.85)))
    add('mouth_o', sphere('mouth_o', (0, -0.186, 1.105), 0.03, (1, 0.45, 1.25), mat('max_mouth_in', (0.12, 0.02, 0.03), 0.6)))

    # torso / hoodie
    add('chest', sphere('torso', (0, 0, 0.80), 0.2, (1.0, 0.78, 1.15), hood, seg=32))
    add('hips', sphere('belly', (0, 0, 0.64), 0.19, (1.0, 0.8, 0.6), hood))
    add('chest', torus('hood', (0, 0.05, 0.99), 0.13, 0.05, (R(-20), 0, 0), hood_d))
    add('hips', rbox('pocket', (0, -0.168, 0.655), (0.17, 0.018, 0.06), hood_d, 0.012, rot=(R(-20), 0, 0)))
    add('hips', torus('hem', (0, 0, 0.56), 0.175, 0.028, (0, 0, 0), hood_d))
    for x in (0.04, -0.04):
        add('chest', *capsule(f'string{x}', (x, -0.17, 0.97), (x * 1.3, -0.19, 0.86), 0.007, white))
    add('chest', sphere('neck', (0, 0, 1.0), 0.07, (1, 1, 1), skin))
    # "?" on the chest
    cu = bpy.data.curves.new('qmark', 'FONT'); cu.body = '?'; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    fp = os.path.join(FONTS, 'Anton-Regular.ttf')
    if os.path.exists(fp): cu.font = bpy.data.fonts.load(fp)
    cu.size = 0.17; cu.extrude = 0.006; cu.bevel_depth = 0.002
    q = bpy.data.objects.new('qmark', cu); sc.collection.objects.link(q)
    q.location = (0, -0.163, 0.82); q.rotation_euler = (R(80), 0, 0)
    q.data.materials.append(mat('max_qmark', (1, 1, 1), 0.4)); add('chest', q)

    # limbs
    for s, x in (('L', 1), ('R', -1)):
        h, t, _ = BONES[f'arm_up.{s}']; add(f'arm_up.{s}', *capsule(f'arm_up.{s}', h, t, 0.06, hood, 0.055))
        h, t, _ = BONES[f'arm_lo.{s}']; add(f'arm_lo.{s}', *capsule(f'arm_lo.{s}', h, t, 0.055, hood, 0.05))
        add(f'arm_lo.{s}', torus(f'cuff.{s}', (t[0], t[1], t[2] + 0.02), 0.048, 0.016, (0, 0, 0), hood_d))
        add(f'arm_lo.{s}', sphere(f'hand.{s}', (t[0], t[1] - 0.005, t[2] - 0.045), 0.05, (0.85, 1.0, 1.15), skin))
        add(f'arm_lo.{s}', sphere(f'thumb.{s}', (t[0] - 0.01 * x, t[1] - 0.04, t[2] - 0.03), 0.02, (1, 1, 1.4), skin))
        h, t, _ = BONES[f'leg_up.{s}']; add(f'leg_up.{s}', *capsule(f'leg_up.{s}', h, t, 0.075, jeans, 0.068))
        h, t, _ = BONES[f'leg_lo.{s}']; add(f'leg_lo.{s}', *capsule(f'leg_lo.{s}', h, (t[0], t[1], t[2] + 0.03), 0.066, jeans, 0.06))
        add(f'leg_lo.{s}', rbox(f'shoe.{s}', (t[0], t[1] - 0.04, 0.045), (0.11, 0.22, 0.09), white, 0.035))
        add(f'leg_lo.{s}', rbox(f'sole.{s}', (t[0], t[1] - 0.04, 0.012), (0.115, 0.225, 0.025), sole, 0.01))

    # parent to bones, keeping world placement
    bpy.context.view_layer.update()
    for bone, objs in parts.items():
        b = ad.bones[bone]
        pm = arm.matrix_world @ b.matrix_local @ Matrix.Translation((0, b.length, 0))
        for o in objs:
            o.parent = arm; o.parent_type = 'BONE'; o.parent_bone = bone
            o.matrix_parent_inverse = pm.inverted()
    bpy.context.view_layer.update()
    for o in sc.objects:
        if o is not arm and o.parent is None: o.parent = arm
    # put everything in one collection so videos can append/instance it
    col = bpy.data.collections.new('MAX'); sc.collection.children.link(col)
    for o in list(sc.collection.objects):
        sc.collection.objects.unlink(o); col.objects.link(o)
    make_actions(arm)
    return arm


# ----------------------------------------------------------------------- actions
# A pose is {bone: (rx, ry, rz)} in degrees (+ optional 'loc': {bone: (x,y,z)}).
# Bone local axes: arms/legs point down their length (local Y), so local X swings
# them forward/back and local Z swings them out sideways.
NEUTRAL_FACE = {'brow.L': 0, 'brow.R': 0, 'smile': 1, 'o': 0}
FACES = {
    'happy':   dict(brow=0.0, tilt=0, smile=1.0, o=0.0),
    'shocked': dict(brow=0.025, tilt=0, smile=0.0, o=1.0),
    'think':   dict(brow=0.012, tilt=-14, smile=0.7, o=0.0),
    'sad':     dict(brow=-0.004, tilt=18, smile=0.0, o=0.35),
    'cheer':   dict(brow=0.02, tilt=0, smile=1.3, o=0.6),
}


def key_pose(arm, f, rot, face='happy', loc=None):
    pb = arm.pose.bones
    for b in pb:
        b.rotation_mode = 'XYZ'
    for n in BONES:
        if n in ('root',) or n.startswith(('brow', 'mouth', 'eyes')): continue
        r = rot.get(n, (0, 0, 0))
        if n.startswith('arm'): r = (r[0], r[1], -r[2])  # +z = outward for both arms
        pb[n].rotation_euler = Euler([R(v) for v in r])
        pb[n].keyframe_insert('rotation_euler', frame=f)
    L = loc or {}
    for n in ('root', 'hips'):
        pb[n].location = L.get(n, (0, 0, 0)); pb[n].keyframe_insert('location', frame=f)
    fc = FACES[face]
    for s, sg in (('L', 1), ('R', -1)):
        pb[f'brow.{s}'].location = (0, fc['brow'], 0)
        pb[f'brow.{s}'].rotation_euler = (0, 0, R(fc['tilt'] * sg) * 0)
        pb[f'brow.{s}'].rotation_euler = (0, R(-fc['tilt'] * sg), 0)
        pb[f'brow.{s}'].keyframe_insert('location', frame=f); pb[f'brow.{s}'].keyframe_insert('rotation_euler', frame=f)
    sm = max(fc['smile'], 0.001); pb['mouth'].scale = (sm, 1, sm ** 0.5 if sm > 0.01 else 0.001)
    pb['mouth'].keyframe_insert('scale', frame=f)
    o = max(fc['o'], 0.001); pb['mouth_o'].scale = (o, o, o); pb['mouth_o'].keyframe_insert('scale', frame=f)


def new_action(arm, name):
    act = bpy.data.actions.new(name); act.use_fake_user = True
    arm.animation_data_create(); arm.animation_data.action = act
    return act


def smooth(act, cyclic=False):
    for fc in _fcurves(act):
        for k in fc.keyframe_points: k.interpolation = 'BEZIER'; k.easing = 'AUTO'
        if cyclic: fc.modifiers.new('CYCLES')


def _fcurves(act):
    if hasattr(act, 'fcurves') and len(getattr(act, 'fcurves', [])):
        return list(act.fcurves)
    out = []  # Blender 4.4+/5 layered actions
    for layer in getattr(act, 'layers', []):
        for strip in layer.strips:
            for cb in strip.channelbags: out += list(cb.fcurves)
    return out


ARMS_DOWN = {'arm_up.L': (0, 0, 8), 'arm_up.R': (0, 0, -8), 'arm_lo.L': (-10, 0, 0), 'arm_lo.R': (-10, 0, 0)}


def make_actions(arm):
    # stand: gentle breathing / sway (48 frame loop)
    new_action(arm, 'stand')
    for f, k in ((1, 0), (25, 1), (49, 0)):
        p = dict(ARMS_DOWN); p['chest'] = (k * 2, 0, 0); p['head'] = (-k * 2, 0, k * 3)
        key_pose(arm, f, p, loc={'hips': (0, 0, -0.006 * k)})
    smooth(arm.animation_data.action, True)
    # run cycle (16 frames = 2 steps)
    new_action(arm, 'run')
    for i, f in enumerate((1, 5, 9, 13, 17)):
        ph = i / 4 * 2 * math.pi; s = math.sin(ph); c = math.cos(ph)
        p = {'chest': (12, 0, 6 * s), 'head': (-8, 0, -4 * s), 'hips': (0, 0, -6 * s),
             'arm_up.L': (-55 * s, 0, 10), 'arm_up.R': (55 * s, 0, -10), 'arm_lo.L': (-75, 0, 0), 'arm_lo.R': (-75, 0, 0),
             'leg_up.L': (50 * s, 0, 0), 'leg_up.R': (-50 * s, 0, 0),
             'leg_lo.L': (-max(0, -c) * 80 - 15, 0, 0), 'leg_lo.R': (-max(0, c) * 80 - 15, 0, 0)}
        key_pose(arm, f, p, 'happy', loc={'hips': (0, 0, 0.03 * abs(math.cos(ph)))})
    smooth(arm.animation_data.action, True)
    # wave (24 frame loop)
    new_action(arm, 'wave')
    for f, a in ((1, -20), (7, 20), (13, -20), (19, 20), (25, -20)):
        p = dict(ARMS_DOWN); p['arm_up.R'] = (0, 0, -150); p['arm_lo.R'] = (0, 0, a - 20); p['head'] = (0, 0, -6)
        key_pose(arm, f, p, 'happy')
    smooth(arm.animation_data.action, True)
    # cheer: both arms up, little hops (20 frame loop)
    new_action(arm, 'cheer')
    for f, k in ((1, 0), (6, 1), (11, 0), (16, 1), (21, 0)):
        p = {'arm_up.L': (0, 0, 155 + 10 * k), 'arm_up.R': (0, 0, -155 - 10 * k), 'arm_lo.L': (0, 0, 15), 'arm_lo.R': (0, 0, -15),
             'head': (-10, 0, 0), 'leg_lo.L': (-20 * (1 - k), 0, 0), 'leg_lo.R': (-20 * (1 - k), 0, 0), 'leg_up.L': (10 * (1 - k), 0, 0), 'leg_up.R': (10 * (1 - k), 0, 0)}
        key_pose(arm, f, p, 'cheer', loc={'root': (0, 0, 0.08 * k)})
    smooth(arm.animation_data.action, True)
    # think: hand on chin, head tilt (48 frames)
    new_action(arm, 'think')
    for f, k in ((1, 0), (25, 1), (49, 0)):
        p = dict(ARMS_DOWN); p['arm_up.R'] = (-55, 0, -25); p['arm_lo.R'] = (-125, 0, 0)
        p['arm_up.L'] = (-35, 0, 30); p['arm_lo.L'] = (-80, 0, -50)
        p['head'] = (-8 - 2 * k, 10, 8 + 3 * k)
        key_pose(arm, f, p, 'think')
    smooth(arm.animation_data.action, True)
    # slump
    new_action(arm, 'slump')
    for f, k in ((1, 0), (25, 1), (49, 0)):
        p = {'chest': (18 + 2 * k, 0, 0), 'head': (22, 0, 0), 'arm_up.L': (8, 0, 4), 'arm_up.R': (8, 0, -4), 'arm_lo.L': (-5, 0, 0), 'arm_lo.R': (-5, 0, 0)}
        key_pose(arm, f, p, 'sad', loc={'hips': (0, 0, -0.02 - 0.005 * k)})
    smooth(arm.animation_data.action, True)
    # jump (one shot, 24 frames)
    new_action(arm, 'jump')
    for f, h, cr in ((1, 0, 0), (6, -0.06, 1), (12, 0.35, -0.3), (18, 0.1, 0), (24, 0, 0.4)):
        p = {'leg_up.L': (35 * max(cr, 0), 0, 0), 'leg_up.R': (35 * max(cr, 0), 0, 0), 'leg_lo.L': (-70 * max(cr, 0), 0, 0), 'leg_lo.R': (-70 * max(cr, 0), 0, 0),
             'arm_up.L': (0, 0, 40 + 120 * (h > 0.2)), 'arm_up.R': (0, 0, -40 - 120 * (h > 0.2)), 'chest': (15 * max(cr, 0), 0, 0)}
        key_pose(arm, f, p, 'cheer', loc={'root': (0, 0, max(h, 0)), 'hips': (0, 0, min(h, 0))})
    smooth(arm.animation_data.action)
    # shocked: hands up to cheeks, eyes wide, O mouth (24 frame loop with tremble)
    new_action(arm, 'shocked')
    for f, k in ((1, 0), (7, 1), (13, 0), (19, 1), (25, 0)):
        p = {'arm_up.L': (-60, 0, 28), 'arm_up.R': (-60, 0, -28), 'arm_lo.L': (-118, 0, -18 + 3 * k), 'arm_lo.R': (-118, 0, 18 - 3 * k),
             'head': (-6, 0, 0), 'chest': (-6, 0, 0)}
        key_pose(arm, f, p, 'shocked', loc={'hips': (0, 0.0, 0.004 * k)})
    smooth(arm.animation_data.action, True)
    arm.animation_data.action = bpy.data.actions['stand']


if __name__ == '__main__':
    build()
    out = os.path.join(ASSETS, 'max.blend'); os.makedirs(ASSETS, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
    print('saved', out)
