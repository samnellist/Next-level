"""Shared Blender helpers for WWHI videos (run inside Blender or with the bpy module).

Conventions
- One .blend timeline per video: frame 1 = 0.0 s, 30 fps.
- Shots = (name, t0, t1, camera). Camera switching uses timeline markers.
- Everything that moves is baked to keyframes per frame, with a CONSTANT key on
  each shot's last frame so motion blur never smears across a cut.
"""
import bpy, bmesh, math, os, sys, json
from mathutils import Vector, Matrix, Euler
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import ASSETS, FONTS, W, H, FPS

R = math.radians


def args():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    out = {}
    k = None
    for x in a:
        if x.startswith('--'): k = x[2:]; out[k] = True
        elif k: out[k] = x; k = None
    return out


def fr(t):
    """seconds -> frame number (frame 1 = t 0)"""
    return int(round(t * FPS)) + 1


# ------------------------------------------------------------------ scene setup
def new_scene(engine='EEVEE'):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.resolution_x, s.render.resolution_y = W, H
    s.render.fps = FPS
    s.render.engine = 'BLENDER_EEVEE' if engine == 'EEVEE' else 'CYCLES'
    s.view_settings.view_transform = 'AgX'
    s.view_settings.look = 'AgX - Medium High Contrast'
    s.render.use_motion_blur = True
    s.render.motion_blur_shutter = 0.5
    s.render.motion_blur_position = 'START'
    s.render.use_lock_interface = True
    e = s.eevee
    for k, v in dict(taa_render_samples=48, use_shadows=True, shadow_ray_count=2, shadow_step_count=6,
                     use_raytracing=True, use_gtao=True, gtao_distance=0.6, use_fast_gi=True,
                     motion_blur_steps=1, volumetric_tile_size='8').items():
        if hasattr(e, k):
            try: setattr(e, k, v)
            except Exception: pass
    if hasattr(e, 'ray_tracing_options'):
        e.ray_tracing_options.resolution_scale = '2'
    s.cycles.samples = 64 if hasattr(s, 'cycles') else 0
    bloom(s)
    return s


def bloom(s, strength=0.35):
    """Compositor glare (EEVEE Next has no built-in bloom)."""
    try:
        s.use_nodes = True
        tree = s.node_tree if getattr(s, 'node_tree', None) else None
        if tree is None:  # Blender 5: compositing node group
            tree = bpy.data.node_groups.new('comp', 'CompositorNodeTree'); s.compositing_node_group = tree
            gi = tree.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
            out = tree.nodes.new('NodeGroupOutput')
        else:
            out = tree.nodes.get('Composite') or tree.nodes.new('CompositorNodeComposite')
        rl = tree.nodes.get('Render Layers') or tree.nodes.new('CompositorNodeRLayers')
        g = tree.nodes.new('CompositorNodeGlare')
        for k, v in (('glare_type', 'BLOOM'), ('quality', 'MEDIUM'), ('mix', -0.85), ('threshold', 1.2), ('size', 7)):
            try: setattr(g, k, v)
            except Exception: pass
        for name, v in (('Strength', strength), ('Threshold', 1.0), ('Size', 0.5)):
            if name in g.inputs:
                try: g.inputs[name].default_value = v
                except Exception: pass
        tree.links.new(rl.outputs['Image'], g.inputs['Image'])
        tree.links.new(g.outputs['Image'], out.inputs[0])
    except Exception as ex:
        print('bloom skipped:', ex)


def hdri_world(path, strength=1.0, rot_z=0.0, sun_boost=None):
    w = bpy.data.worlds.new('world'); bpy.context.scene.world = w
    w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Rotation'].default_value = (0, 0, rot_z)
    env = nt.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(path)
    bg = nt.nodes.new('ShaderNodeBackground'); bg.inputs['Strength'].default_value = strength
    out = nt.nodes.new('ShaderNodeOutputWorld')
    nt.links.new(tc.outputs['Generated'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], env.inputs['Vector'])
    nt.links.new(env.outputs['Color'], bg.inputs['Color']); nt.links.new(bg.outputs['Background'], out.inputs['Surface'])
    return w


def sun(rot, energy=4.0, angle=2.0, color=(1.0, 0.95, 0.88)):
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = energy; l.angle = R(angle); l.color = color
    o = bpy.data.objects.new('sun', l); bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = Euler([R(x) for x in rot])
    return o


# ------------------------------------------------------------------- materials
def pmat(name, col, rough=0.5, metal=0.0, emit=0.0, sheen=0.0, spec=0.5):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col[:3], 1)
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = (*col[:3], 1); b.inputs['Emission Strength'].default_value = emit
    if sheen: b.inputs['Sheen Weight'].default_value = sheen
    return m


def img_mat(name, path, rough=0.7, bump=0.0, scale=(1, 1), emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough
    tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = bpy.data.images.load(path)
    tex.interpolation = 'Cubic'
    if scale != (1, 1):
        tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
        mp.inputs['Scale'].default_value = (scale[0], scale[1], 1)
        nt.links.new(tc.outputs['UV'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], tex.inputs['Vector'])
    nt.links.new(tex.outputs['Color'], b.inputs['Base Color'])
    if emit:
        nt.links.new(tex.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    if bump:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 900
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump
        nt.links.new(n.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


def pbr_mat(name, folder, prefix, scale=1.0):
    """Poly Haven style diff / nor_gl / rough set, tiled by `scale` in UV space."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (scale, scale, 1)
    nt.links.new(tc.outputs['UV'], mp.inputs['Vector'])

    def tex(kind, non_color=False):
        p = os.path.join(folder, f'{prefix}_{kind}_1k.jpg')
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(p)
        if non_color: t.image.colorspace_settings.name = 'Non-Color'
        nt.links.new(mp.outputs['Vector'], t.inputs['Vector']); return t
    d = tex('diff'); nt.links.new(d.outputs['Color'], b.inputs['Base Color'])
    r = tex('rough', True); nt.links.new(r.outputs['Color'], b.inputs['Roughness'])
    n = tex('nor_gl', True); nm = nt.nodes.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = 0.8
    nt.links.new(n.outputs['Color'], nm.inputs['Color']); nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m


# ---------------------------------------------------------------------- geometry
def link(o, col=None):
    (col or bpy.context.scene.collection).objects.link(o); return o


def plane(name, size, loc, m, uv_scale=None):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
    uv = bm.loops.layers.uv.new()
    for f in bm.faces:
        for lp in f.loops:
            lp[uv].uv = (lp.vert.co.x + 0.5, lp.vert.co.y + 0.5)
    bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me)); o.scale = (size[0], size[1], 1); o.location = loc
    me.materials.append(m)
    return o


def box(name, size, loc, m, rot=(0, 0, 0), bevel=0.0):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0); bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me)); o.scale = size; o.location = loc; o.rotation_euler = rot
    me.materials.append(m)
    if bevel:
        md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = 2
    return o


def text(name, body, loc, size, m, rot=(R(90), 0, 0), font='Anton-Regular.ttf', extrude=0.02, align='CENTER'):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = body; cu.size = size; cu.extrude = extrude
    cu.align_x = align; cu.align_y = 'CENTER'
    fp = os.path.join(FONTS, font)
    if os.path.exists(fp): cu.font = bpy.data.fonts.load(fp, check_existing=True)
    o = link(bpy.data.objects.new(name, cu)); o.location = loc; o.rotation_euler = rot
    cu.materials.append(m)
    return o


# ---------------------------------------------------------------- imported models
def import_glb(path, name, scale=1.0, face='-Y'):
    """Import a glTF, wrap it under an empty `name` that faces +X, scaled."""
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    new = [o for o in bpy.data.objects if o not in before]
    root = bpy.data.objects.new(name, None); link(root)
    for o in new:
        if o.parent is None: o.parent = root
        if o.name == 'Icosphere': o.hide_render = True; o.hide_viewport = True
    root.scale = (scale,) * 3
    root.rotation_euler = (0, 0, {'-Y': R(90), '+Y': R(-90), '+X': 0, '-X': R(180)}[face])
    return root, new


def armature_of(objs):
    return [o for o in objs if o.type == 'ARMATURE'][0]


def nla_driven(arm, action, name):
    """Put `action` on an NLA strip whose time we key directly (per-object phase control)."""
    ad = arm.animation_data or arm.animation_data_create()
    ad.action = None
    if not name.startswith('max_'):
        for t in list(ad.nla_tracks): ad.nla_tracks.remove(t)   # importer stacks every clip
    tr = ad.nla_tracks.new(); tr.name = name
    st = tr.strips.new(name, 1, action)
    if hasattr(st, 'action_slot') and st.action_slot is None and len(getattr(action, 'slots', [])):
        st.action_slot = action.slots[0]          # Blender 4.4+: appended actions need their slot
    st.use_animated_time = True; st.use_animated_time_cyclic = True
    st.extrapolation = 'HOLD'; st.blend_type = 'REPLACE'
    return st


def append_max(name='Max'):
    path = os.path.join(ASSETS, 'max.blend')
    with bpy.data.libraries.load(path, link=False) as (src, dst):
        dst.collections = ['MAX']; dst.actions = list(src.actions)
    col = dst.collections[0]
    col.name = name + '_col'
    bpy.context.scene.collection.children.link(col)
    arm = [o for o in col.objects if o.type == 'ARMATURE'][0]
    arm.name = name
    return arm


# ------------------------------------------------------------------- keyframes
class Baker:
    """Collect per-frame values and write keyframes once.  CONSTANT keys on shot ends."""
    def __init__(self, shot_ends):
        self.ends = set(shot_ends); self.keys = []

    def key(self, obj, path, f, value, index=-1):
        self.keys.append((obj, path, f, value, index))

    def write(self):
        for obj, path, f, value, index in self.keys:
            if index >= 0:
                getattr(obj, path)[index] = value
            else:
                try: setattr(obj, path, value)
                except Exception:
                    getattr(obj, path)[:] = value
            obj.keyframe_insert(path, index=index, frame=f)
        # linear everywhere, constant at shot ends
        done = set()
        for obj, *_ in self.keys:
            if id(obj) in done: continue
            done.add(id(obj))
            ad = obj.id_data.animation_data if hasattr(obj, 'id_data') else obj.animation_data
            act = ad.action if ad else None
            if not act: continue
            for fc in fcurves(act):
                for k in fc.keyframe_points:
                    k.interpolation = 'CONSTANT' if int(round(k.co.x)) in self.ends else 'LINEAR'


def fcurves(act):
    if hasattr(act, 'fcurves'):
        try:
            if len(act.fcurves): return list(act.fcurves)
        except Exception: pass
    out = []
    for layer in getattr(act, 'layers', []):
        for strip in layer.strips:
            for cb in strip.channelbags: out += list(cb.fcurves)
    return out


# ------------------------------------------------------------------- cameras
def camera(name, lens=35, dof_obj=None, fstop=2.8):
    c = bpy.data.cameras.new(name); c.lens = lens; c.sensor_width = 36; c.sensor_fit = 'VERTICAL'
    c.clip_start = 0.05; c.clip_end = 2000
    o = link(bpy.data.objects.new(name, c))
    if dof_obj is not None:
        c.dof.use_dof = True; c.dof.aperture_fstop = fstop
        if isinstance(dof_obj, (int, float)): c.dof.focus_distance = dof_obj
        else: c.dof.focus_object = dof_obj
    return o


def look_at(cam, target, roll=0.0):
    d = Vector(target) - cam.location
    q = d.to_track_quat('-Z', 'Y'); e = q.to_euler(); e.rotate_axis('Z', roll); cam.rotation_euler = e


def bind_cameras(shots):
    s = bpy.context.scene
    for name, t0, t1, cam in shots:
        m = s.timeline_markers.new(name, frame=fr(t0)); m.camera = cam


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def lerp(a, b, t):
    return [a[i] + (b[i] - a[i]) * t for i in range(len(a))]


# --------------------------------------------------------------------- render
def render_still(t, path):
    s = bpy.context.scene; s.frame_set(fr(t)); s.render.filepath = path
    s.render.image_settings.file_format = 'PNG'
    bpy.ops.render.render(write_still=True)


def render_shot(f0, f1, path):
    """Render one shot straight to MP4 (temp name, renamed on success)."""
    s = bpy.context.scene
    s.frame_start, s.frame_end = f0, f1
    tmp = path[:-4] + '.part.mp4'
    s.render.filepath = tmp
    st = s.render.image_settings
    st.file_format = 'FFMPEG'
    ff = s.render.ffmpeg
    ff.format = 'MPEG4'; ff.codec = 'H264'; ff.constant_rate_factor = 'HIGH'; ff.ffmpeg_preset = 'GOOD'
    ff.gopsize = 15; ff.audio_codec = 'NONE'
    s.render.use_file_extension = False
    bpy.ops.render.render(animation=True)
    if os.path.exists(tmp):
        os.replace(tmp, path)
        return True
    return False


def bake_action(obj, frames, sampler, name, ends=()):
    """Bake a pose animation straight to keyframes.
    sampler(f) -> (source_action, source_frame).  Every fcurve of the source is evaluated at
    source_frame and written at output frame f.  Keys on shot-end frames are CONSTANT so motion
    blur never streaks across a cut.  (Keyframing NLA strip time is unreliable in Blender 5.)"""
    data = {}
    for f in frames:
        act, p = sampler(f)
        for fc in fcurves(act):
            data.setdefault((fc.data_path, fc.array_index), []).append((f, fc.evaluate(p)))
    ad = obj.animation_data or obj.animation_data_create()
    for t in list(ad.nla_tracks): ad.nla_tracks.remove(t)
    new = bpy.data.actions.new(name); ad.action = new
    ends = set(ends)
    for (dp, i), pts in data.items():
        if hasattr(new, 'fcurve_ensure_for_datablock'):
            fc = new.fcurve_ensure_for_datablock(obj, dp, index=i)
        else:
            fc = new.fcurves.new(dp, index=i)
        fc.keyframe_points.add(len(pts))
        fc.keyframe_points.foreach_set('co', [v for pt in pts for v in pt])
        for k in fc.keyframe_points:
            k.interpolation = 'CONSTANT' if int(round(k.co.x)) in ends else 'LINEAR'
        fc.update()
    return new
