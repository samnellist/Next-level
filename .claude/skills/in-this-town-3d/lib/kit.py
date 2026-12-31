# Blender side of the in-this-town-3d skill. Builds the town, the cast of a story and runs its shots.
#   blender -b --factory-startup -P lib/kit.py -- <story_dir> cast             -> check/cast_*.jpg
#   blender -b --factory-startup -P lib/kit.py -- <story_dir> stills [3,7,12]  -> check/shotNN{a,b}.jpg
#   blender -b --factory-startup -P lib/kit.py -- <story_dir> frame <sec>      -> check/frame_<sec>.jpg (full size)
#   blender -b --factory-startup -P lib/kit.py -- <story_dir> anim [f0 f1]     -> frames/f_####.png (resumes)
# The story's own file is <story_dir>/short.py: CAST, SHOTS and shot(t). Everything below is in its scope.
import bpy, os, sys, math, time, json
from mathutils import Vector, Matrix, Euler

LIB = os.path.dirname(os.path.abspath(__file__)); LIB_FILE = os.path.abspath(__file__)
_a = sys.argv[sys.argv.index('--') + 1:]
STORY = os.path.abspath(_a[0]); MODE = _a[1] if len(_a) > 1 else 'stills'; ARGS = _a[2:]
exec(open(os.path.join(LIB, 'town_lib.py')).read())
exec(open(os.path.join(LIB, 'chars.py')).read())
FPS = 60
CHECK = os.path.join(STORY, 'check'); FR = os.path.join(STORY, 'frames')
os.makedirs(CHECK, exist_ok=True)

# ---------------- the narration's words ----------------
# words_picture.json (if present) pins the times a finished render was staged with, so re-aligning the captions
# later never moves the cuts or the sound cues of an already rendered Short.
_wp = os.path.join(STORY, 'voice', 'words_picture.json')
if not os.path.exists(_wp): _wp = os.path.join(STORY, 'voice', 'words.json')
WORDS = json.load(open(_wp)) if os.path.exists(_wp) else []  # [[start, end, word], ...] from scripts/align.py


def w(i):
    """Start time (s) of word i (numbering in voice/words.txt)."""
    return WORDS[i][0]


def w_end(i):
    return WORDS[i][1]


END_T = round(WORDS[-1][1] + 1.1, 2) if WORDS else 10.0  # the story may override it

# ---------------- sound bookkeeping (mode "sounds") ----------------
_REC = MODE == 'sounds'; _steps = {}; _pending = []; CUES = []
SOUNDS = []        # the story's own cues: [(time, 'name', gain_db), ...] names from sfx/library.json
MUSIC = 'playful'  # music bed from music/: 'playful', 'tense' or None
STEPS = True       # automatic footsteps for every walk()
CUT_WHOOSH = -13   # a soft whoosh on every cut, gain in dB (None: off); skipped where a story cue is near the cut
FACE_POP = -11     # a pop when a visible face changes mid-shot (None: off)

# ---------------- motion helpers ----------------
def sm(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)          # smooth 0..1
def ease_out(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def lerp(a, b, k): return a + (b - a) * k
def ramp(t, t0, dur=0.35): return sm((t - t0) / dur)                    # 0 before t0, eases to 1
def pulse(t, t0, t1, dur=0.3): return sm((t - t0) / dur) * (1 - sm((t - t1) / dur))  # up at t0, down at t1
def yaw_to(dx, dy): return math.atan2(-dx, dy)                          # yaw that makes a figure face (dx, dy)
WEST, EAST, SOUTH, NORTH = math.radians(90), math.radians(-90), 0.0, math.radians(180)  # SOUTH faces the road / camera (+Y)


def place(c, x, y, yaw, z=0.3):
    c.root.location = (x, y, z); c.root.rotation_euler = (0, 0, yaw)


def stand(c, t, face=None, arms=((0, 0.06), (0, 0.06)), head=(0, 0), breath=True, lean=0.0, life=1.0):
    """Standing pose. arms: (forward, outward) radians per arm, left first. head: (pitch, > 0 looks down; yaw, > 0 to their left).
    Never fully frozen (the hits' photoreal look, ANIMATION.md): breathing, a slow head drift of +-4 deg and +-2 deg arm sway.
    life=0 turns that off (a statue, a frozen-in-fear beat)."""
    sd = fh(c.name) % 7
    b = math.sin(t * 2 * math.pi / 4.0 + sd) * 0.012 if breath else 0
    hy = math.sin(t * 2 * math.pi / 1.7 + sd * 1.3) * 0.07 * life; hp = math.sin(t * 2 * math.pi / 2.3 + sd) * 0.02 * life
    sw = math.sin(t * 2 * math.pi / 2.9 + sd * 0.7) * 0.035 * life
    arms = ((arms[0][0] + sw, arms[0][1]), (arms[1][0] - sw, arms[1][1]))
    c.pose(arms=arms, legs=(0, 0), head=(head[0] + hp, head[1] + hy), lean=lean + b)
    c.root.rotation_euler.y = 0.0
    if face: c.set_face(face)


def _gait(c, t, x0, y0, x1, y1, t0, t1, face, step_len, cad_lo, cad_hi, leg_amp, arm_amp, arm_hold, bob, lean, arm_base=0.0):
    """Shared walk/run: cadence follows the real speed so feet do not slide (stride = step_len body units)."""
    k = min(1, max(0, (t - t0) / (t1 - t0))); moving = 0 < (t - t0) < (t1 - t0)
    x = lerp(x0, x1, k); y = lerp(y0, y1, k); s_ = c.root.scale.x
    place(c, x, y, yaw_to(x1 - x0, y1 - y0))
    v = math.hypot(x1 - x0, y1 - y0) / max(1e-3, t1 - t0)
    cad = min(cad_hi, max(cad_lo, v / max(1e-3, step_len * s_)))   # steps per second
    ph = (t - t0) * math.pi * cad                                    # one step = pi
    sn = math.sin(ph) if moving else 0.0
    a = sn * leg_amp
    arm = math.copysign(abs(sn) ** arm_hold, sn) * arm_amp if moving else 0.0  # arm_hold < 1 holds at the ends
    c.pose(arms=((arm_base - arm, 0.06), (arm_base + arm, 0.06)), legs=(a, -a), head=(0, 0), lean=lean if moving else 0)
    c.root.location.z = 0.3 + (bob * s_ * (1 - abs(sn)) if moving else 0)          # lowest at contact
    c.root.rotation_euler.y = math.sin(ph * 0.5) * 0.02 if moving else 0.0          # side sway once per cycle
    if face: c.set_face(face)
    if moving and _REC:  # a foot lands once per step: queue a footstep (kept only if the walker is in the shot)
        n = int((ph + math.pi / 2) // math.pi)
        if _steps.get(c.name) != n: _steps[c.name] = n; _pending.append((t, c))


def walk(c, t, x0, y0, x1, y1, t0, t1, face=None, speed_phase=1.0, swing=None):
    """Walk from (x0, y0) at t0 to (x1, y1) at t1, facing the way it goes. Before t0 / after t1 it stands.
    Measured on the hits (ANIMATION.md): ~3.3 steps a second, legs +-30 deg, arms +-20 deg, bob 2% of height, small sway.
    The cadence follows the distance and time you give, so pick ~4-7 studs per second for an adult (kids slower)."""
    _gait(c, t, x0, y0, x1, y1, t0, t1, face, 2.0 / speed_phase, 2.4, 4.2, swing or 0.5, 0.35, 1.0, 0.12, 0.05)


def run(c, t, x0, y0, x1, y1, t0, t1, face=None, panic=False):
    """Run (3.2 steps/s, arms +-75 deg with a hold at each end, lean 5 deg) or panic=True: a sprint at ~6.5 steps/s,
    arms pumping in front of the chest, lean 11 deg (put the camera at knee height dollying back with them)."""
    if panic:
        _gait(c, t, x0, y0, x1, y1, t0, t1, face or 'scream', 3.0, 5.0, 7.5, 0.75, 0.55, 1.0, 0.22, 0.2, arm_base=0.75)
    else:
        _gait(c, t, x0, y0, x1, y1, t0, t1, face, 3.2, 2.8, 4.5, 0.7, 1.3, 0.55, 0.24, 0.09)


def gesture(c, t, t0, pose, face=None, dur=0.45, back=None, head=(0, 0)):
    """Go into a POSES pose over `dur` (24-36 frames at 60 fps in the hits: even speed, no overshoot) starting at t0,
    hold it; with back=t2 return to rest from t2. Face switches at t0."""
    k = sm((t - t0) / dur) * (1 - (sm((t - back) / dur) if back else 0))
    act(c, t, pose, face if t >= t0 else None, head=head, k=k)


def bounce(c, t, height=0.18, speed=6.0):
    """Little hops (excited kid, laughing). Call after stand()."""
    c.root.location.z = 0.3 + abs(math.sin(t * speed)) * height


POSES = {  # (left arm, right arm) as (forward, outward) radians, plus a body lean (> 0 forward)
    'rest': (((0.05, 0.08), (0.05, 0.08)), 0.0),
    'cheer': (((2.85, 0.6), (2.85, 0.6)), -0.04),        # both arms up, wide so the face stays clear
    'panic': (((3.05, 0.95), (3.05, 0.95)), -0.08),      # arms flung straight up in a V, face clear (use bounce)
    'scared': (((2.55, 0.45), (2.55, 0.45)), -0.14),     # hands up beside the head, leaning back
    'shrug': (((0.55, 0.95), (0.55, 0.95)), 0.0),
    'point': (((0.05, 0.08), (1.55, 0.0)), 0.04),        # right arm points ahead
    'wave': (((0.05, 0.08), (2.75, 0.55)), 0.0),         # wiggle it with act(..., wiggle=1)
    'akimbo': (((-0.25, 0.55), (-0.25, 0.55)), 0.0),    # arms out and back (block arms cannot do real hands-on-hips)
    'think': (((0.05, 0.08), (1.95, -0.55)), 0.0),       # hand to the chin (keep the camera off that side)
    'facepalm': (((0.05, 0.08), (2.65, -0.35)), 0.08),
    'reach': (((1.45, 0.12), (1.45, 0.12)), 0.1),
    'stop': (((1.65, -0.05), (0.05, 0.08)), -0.04),      # left arm out, palm towards someone
    'flex': (((0.15, 1.45), (0.15, 1.45)), 0.0),         # arms out to the sides
    'sneak': (((0.9, 0.25), (0.9, 0.25)), 0.22),         # hunched, arms forward
}


def act(c, t, pose='rest', face=None, head=(0, 0), lean=None, wiggle=0.0, k=1.0):
    """Stand in a named pose (POSES). k blends from rest (0) to the pose (1): ramp it in with ramp(t, t0).
    wiggle > 0 shakes the arms (waving, panic, laughing)."""
    (la, ra), ln = POSES[pose]; (l0, r0), _ = POSES['rest']
    wv = math.sin(t * 14 + fh(c.name) % 5) * 0.25 * wiggle
    arms = ((lerp(l0[0], la[0], k) + wv, lerp(l0[1], la[1], k)), (lerp(r0[0], ra[0], k) - wv, lerp(r0[1], ra[1], k)))
    stand(c, t, face, arms=arms, head=head, lean=(ln * k if lean is None else lean))


def hide_all_but(names):
    """Every shot starts with this: whoever is not listed is moved far away."""
    for k, c in C.items():
        if k not in names: place(c, 0, -400, 0)


def head_pos(c):
    bpy.context.view_layer.update(); return c.head.matrix_world.translation.copy()


def aim(pos, tgt, lens=32, fstop=1.4, focus=None, roll=0.0):
    cam.location = pos; q = (Vector(tgt) - Vector(pos)).to_track_quat('-Z', 'Y')
    cam.rotation_euler = (q.to_matrix().to_4x4() @ Matrix.Rotation(roll, 4, 'Z')).to_euler()
    cam_d.lens = lens; cam_d.dof.aperture_fstop = fstop; cam_d.dof.focus_distance = focus or (Vector(tgt) - Vector(pos)).length


def push(t, t0, t1, a, b):
    """Camera position eased from a to b across a shot: the camera never freezes."""
    k = (t - t0) / max(1e-3, t1 - t0); k = 1 - (1 - min(1, max(0, k))) ** 2
    return Vector(a).lerp(Vector(b), k)


def close_up(c, t, t0, t1, side=0.8, dist=(6.6, 5.6), up=-0.1, lens=32, fstop=1.4):
    """Chest-up shot of one character from in front of them, slowly pushing in. Works for any yaw."""
    hp = head_pos(c); yaw = c.root.rotation_euler.z; s = c.root.scale.x
    fwd = Vector((-math.sin(yaw), math.cos(yaw), 0)); right = Vector((math.cos(yaw), math.sin(yaw), 0))
    a = hp + (fwd * dist[0] + right * side + Vector((0, 0, up))) * s
    b = hp + (fwd * dist[1] + right * side * 0.8 + Vector((0, 0, up))) * s
    aim(push(t, t0, t1, a, b), hp + Vector((0, 0, -0.35 * s)), lens=lens, fstop=fstop)


def toss(obj, t, t0, p0, v, g=26.0, floor=0.55, spin=(4.5, 1.2, 0.0)):
    """Throw an object (a hat) from p0 with velocity v at time t0; it lands on the ground and stays."""
    tt = max(0.0, t - t0); pos = Vector(p0) + Vector(v) * tt + Vector((0, 0, -0.5 * g * tt * tt))
    if pos.z < floor: pos.z = floor
    k = min(tt, 0.9); obj.matrix_world = Matrix.Translation(pos) @ Euler((k * spin[0], k * spin[1], k * spin[2])).to_matrix().to_4x4()


def cast_spec(**kw): return kw


# ---------------- no arms through people (runs after shot(t) on every frame) ----------------
# Two problems it fixes, both found on real Shorts: people staged closer than their bodies allow (an arm sits
# inside the neighbour's arm even when both hang down), and a raised or swinging arm that goes into someone.
# 1) Bodies with arms hanging must not overlap: the pair is pushed apart along the line between them.
# 2) An arm that still goes into someone is eased towards hanging, just far enough to clear (found by bisection,
#    so it moves smoothly frame to frame; nothing is remembered between frames, renders can resume anywhere).
# touch('kid', 'ivy') inside a shot lets those two touch (a hug, holding hands). UNCLIP = False turns it off.
UNCLIP = True; TOUCH = set(); UNCLIP_LOG = {}
_REST = (0.0, 0.05); _GAP = 0.05


def touch(a, b): TOUCH.add(frozenset((a, b)))


_bbcache = {}
def _obb(obj, M):
    if obj.name not in _bbcache:
        bb = [Vector(v) for v in obj.bound_box]
        lo = Vector([min(v[i] for v in bb) for i in range(3)]); hi = Vector([max(v[i] for v in bb) for i in range(3)])
        _bbcache[obj.name] = ((lo + hi) / 2, (hi - lo) / 2)
    cen, half = _bbcache[obj.name]; R = M.to_3x3()
    ax = [R.col[i].copy() for i in range(3)]; h = [half[i] * ax[i].length for i in range(3)]
    return [M @ cen, [a.normalized() for a in ax], h]


def _hit(A, B, off=None):
    """Oriented boxes overlap (separating axis test), with a small gap. off moves B."""
    ca, ua, ha = A; cb, ub, hb = B
    T = (cb + off if off is not None else cb) - ca
    axes = ua + ub + [x.cross(y) for x in ua for y in ub]
    for L in axes:
        if L.length < 1e-6: continue
        L = L.normalized()
        ra = sum(ha[i] * abs(ua[i].dot(L)) for i in range(3)); rb = sum(hb[i] * abs(ub[i].dot(L)) for i in range(3))
        if abs(T.dot(L)) > ra + rb + _GAP: return False
    return True


def _parts(c):
    if not hasattr(c, '_meshes'):
        o = bpy.data.objects; n = c.name
        c._meshes = [o[n + '_torso'], o[n + '_leg-1'], o[n + '_leg1'], o[n + '_head']]
        c._armmesh = [o[n + '_arm-1'], o[n + '_arm1']]
    return c._meshes, c._armmesh


def _arm_box(c, i, fwd_out=None):
    p = c.arms[i]; side = (-1, 1)[i]; m = _parts(c)[1][i]
    rot = p.rotation_euler if fwd_out is None else Euler((fwd_out[0], -fwd_out[1] * side, 0))
    M = p.parent.matrix_world @ Matrix.LocRotScale(p.location, rot, p.scale) @ m.matrix_basis
    return _obb(m, M)


def _boxes(c, rest_arms=False):
    out = [_obb(m, m.matrix_world) for m in _parts(c)[0]]
    return out + [_arm_box(c, i, _REST if rest_arms else None) for i in (0, 1)]


def _unclip(t):
    if not UNCLIP: return
    vis = [c for c in C.values() if c.root.location.y > -300]
    if len(vis) < 2: return
    bpy.context.view_layer.update()
    pairs = [(a, b) for i, a in enumerate(vis) for b in vis[i + 1:]
             if frozenset((a.name, b.name)) not in TOUCH
             and (a.root.location.xy - b.root.location.xy).length < 4.6 * max(a.root.scale.x, b.root.scale.x)]
    moved = False
    for a, b in pairs:  # 1) bodies
        A = _boxes(a, True); B = _boxes(b, True)
        clash = lambda off: any(_hit(x, y, off) for x in A for y in B)
        if not clash(Vector((0, 0, 0))): continue
        d = (b.root.location - a.root.location); d.z = 0
        d = d.normalized() if d.length > 1e-3 else Vector((1, 0, 0))
        lo, hi = 0.0, 4.0
        for _ in range(10):
            mid = (lo + hi) / 2
            if clash(d * mid): lo = mid
            else: hi = mid
        a.root.location -= d * (hi / 2); b.root.location += d * (hi / 2); moved = True
        UNCLIP_LOG.setdefault('push', []).append((round(t, 2), a.name, b.name, round(hi, 2)))
    if moved: bpy.context.view_layer.update()
    for c in vis:  # 2) arms
        others = [o for o in vis if o is not c and frozenset((c.name, o.name)) not in TOUCH
                  and (c.root.location.xy - o.root.location.xy).length < 6 * max(c.root.scale.x, o.root.scale.x)]
        if not others: continue
        for i in (0, 1):
            OB = [x for o in others for x in _boxes(o)]
            if not any(_hit(_arm_box(c, i), y) for y in OB): continue
            r = c.arms[i].rotation_euler; side = (-1, 1)[i]; cur = (r.x, -r.y * side)
            pose = lambda k: (lerp(cur[0], _REST[0], k), lerp(cur[1], _REST[1], k))
            lo, hi = 0.0, 1.0
            for _ in range(8):
                mid = (lo + hi) / 2
                if any(_hit(_arm_box(c, i, pose(mid)), y) for y in OB): lo = mid
                else: hi = mid
            f, o_ = pose(hi); c.arms[i].rotation_euler = (f, -o_ * side, 0)
            UNCLIP_LOG.setdefault('arm', []).append((round(t, 2), c.name, round(hi, 2)))
            bpy.context.view_layer.update()

# ---------------- the story ----------------
exec(open(os.path.join(STORY, 'short.py')).read())
SCALE = globals().get('SCALE', {})
C = {k: Character(k, v, (0, -200, 0.3), 0, SCALE.get(k, 1.0)) for k, v in CAST.items()}
for c in C.values():
    c.cap_home = c.cap.matrix_basis.copy() if c.cap else None
    c.base = c.root.scale.x; c.halo = None


def size(c, s):
    """Grow or shrink someone this frame (1 = their CAST size). Reset every frame."""
    c.root.scale = (c.base * s,) * 3


def glow(c, k, rgb=(1.0, 0.8, 0.45)):
    """Someone glows this frame: k 0..1.5. Their own colours light up (faces stay readable) and a warm light
    falls on them and the ground around. Reset every frame."""
    if c.halo is None:
        L = bpy.data.lights.new(c.name + '_glow', 'POINT'); L.shadow_soft_size = 3.0
        lo = bpy.data.objects.new(c.name + '_glowL', L); lo.location = (0, 0.0, 2.6); link(lo, c.root); L.use_shadow = False  # from inside: lights the ground around, not the face
        bs = []; stack = [c.root]; seen = set()
        while stack:
            o = stack.pop(); stack.extend(o.children)
            for sl in getattr(o, 'material_slots', []):
                m = sl.material
                if not m or not m.use_nodes or m.name in seen: continue
                seen.add(m.name)
                for n in m.node_tree.nodes:
                    if n.type == 'BSDF_PRINCIPLED':
                        bc = n.inputs['Base Color']; nt_ = m.node_tree
                        mx = nt_.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1.0
                        mx.inputs[7].default_value = (1.0, 0.74, 0.36, 1)  # golden
                        if bc.links: nt_.links.new(bc.links[0].from_socket, mx.inputs[6])
                        else: mx.inputs[6].default_value = bc.default_value
                        nt_.links.new(mx.outputs[2], n.inputs['Emission Color'])
                        n.inputs['Emission Strength'].default_value = 0.0; bs.append(n)
        c.halo = (L, bs)
    L, bs = c.halo
    k = max(0.0, min(1.5, k)); L.energy = 1800 * k; L.color = rgb
    for n in bs: n.inputs['Emission Strength'].default_value = 0.6 * k
def stone(c, k, rgb=(0.66, 0.64, 0.6)):
    """Turn someone to stone this frame: k 0..1, the gray crawls up (legs, then body and arms, then the head).
    The drawn face stays readable as a carving. Reset every frame (call with 0 to bring them back)."""
    if not hasattr(c, '_stone'):
        groups = {0: [], 1: [], 2: []}; seen = set(); stack = [c.root]
        while stack:
            o = stack.pop(); stack.extend(o.children); nm = o.name
            g = 0 if ('_leg' in nm or '_shoe' in nm or '_hip' in nm) else (1 if ('_torso' in nm or '_arm' in nm or '_shoulder' in nm) else 2)
            for sl in getattr(o, 'material_slots', []):
                m = sl.material
                if not m or not m.use_nodes or m.name in seen: continue
                seen.add(m.name); nt_ = m.node_tree
                for n in list(nt_.nodes):
                    if n.type != 'BSDF_PRINCIPLED': continue
                    bc = n.inputs['Base Color']
                    bw = nt_.nodes.new('ShaderNodeRGBToBW')
                    if bc.links: nt_.links.new(bc.links[0].from_socket, bw.inputs[0])
                    else: bw.inputs[0].default_value = bc.default_value
                    mr = nt_.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = 0.32; mr.inputs['To Max'].default_value = 0.95
                    nt_.links.new(bw.outputs[0], mr.inputs['Value'])
                    nz = nt_.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 9.0
                    nr = nt_.nodes.new('ShaderNodeMapRange'); nr.inputs['To Min'].default_value = 0.82; nr.inputs['To Max'].default_value = 1.08
                    nt_.links.new(nz.outputs['Fac'], nr.inputs['Value'])
                    m1 = nt_.nodes.new('ShaderNodeMath'); m1.operation = 'MULTIPLY'
                    nt_.links.new(mr.outputs['Result'], m1.inputs[0]); nt_.links.new(nr.outputs['Result'], m1.inputs[1])
                    tint = nt_.nodes.new('ShaderNodeMix'); tint.data_type = 'RGBA'; tint.blend_type = 'MULTIPLY'; tint.inputs['Factor'].default_value = 1.0
                    nt_.links.new(m1.outputs[0], tint.inputs[6]); tint.inputs[7].default_value = (*rgb, 1)
                    mx = nt_.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MIX'; mx.inputs['Factor'].default_value = 0.0
                    if bc.links: nt_.links.new(bc.links[0].from_socket, mx.inputs[6])
                    else: mx.inputs[6].default_value = bc.default_value
                    nt_.links.new(tint.outputs[2], mx.inputs[7]); nt_.links.new(mx.outputs[2], bc)
                    rg = n.inputs['Roughness']; r0 = rg.default_value
                    groups[g].append((mx, rg if not rg.links else None, r0))
        c._stone = groups
    k = max(0.0, min(1.0, k))
    for g, items in c._stone.items():
        kg = sm(k * 3 - g) if 0 < k < 1 else k
        for mx, rg, r0 in items:
            mx.inputs['Factor'].default_value = kg
            if rg is not None: rg.default_value = lerp(r0, 0.85, kg)


if globals().get('BLOOM'):  # BLOOM = dict(threshold=1.3, strength=0.6, size=7) in short.py: glowing things get a soft halo
    try:
        _B = dict(threshold=1.3, strength=0.6, size=7); _B.update(BLOOM)
        _ng = bpy.data.node_groups.new('comp', 'CompositorNodeTree')
        _ng.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
        _rl = _ng.nodes.new('CompositorNodeRLayers'); _gl = _ng.nodes.new('CompositorNodeGlare'); _go = _ng.nodes.new('NodeGroupOutput')
        _gl.inputs['Type'].default_value = 'Bloom'; _gl.inputs['Threshold'].default_value = _B['threshold']
        _gl.inputs['Strength'].default_value = _B['strength']; _gl.inputs['Size'].default_value = _B['size']
        _ng.links.new(_rl.outputs['Image'], _gl.inputs['Image']); _ng.links.new(_gl.outputs['Image'], _go.inputs[0])
        sc.compositing_node_group = _ng; sc.render.use_compositing = True
        print('BLOOM on', _B)
    except Exception as _e: print('BLOOM skipped:', _e)
NF = int(END_T * FPS)
sc.frame_start, sc.frame_end = 1, NF; sc.render.fps = FPS

cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); link(cam); sc.camera = cam
cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 24; cam_d.clip_end = 2000; cam_d.dof.use_dof = True
r = sc.render; r.resolution_x, r.resolution_y = 1080, 1920
try: sc.eevee.taa_render_samples = int(os.environ.get('SAMPLES', '16'))
except Exception: pass


def on_frame(scene, *a):
    for c in C.values():  # hats sit on heads unless the story throws them this frame
        if c.cap: c.cap.matrix_basis = c.cap_home
    for c in C.values():  # size, glow and lying down are per shot: back to normal before every frame
        c.root.scale = (c.base,) * 3
        if c.halo:
            c.halo[0].energy = 0
            for n in c.halo[1]: n.inputs['Emission Strength'].default_value = 0.0
    TOUCH.clear(); t = (scene.frame_current - 1) / FPS
    shot(t); _unclip(t)


bpy.app.handlers.frame_change_pre.clear(); bpy.app.handlers.frame_change_pre.append(on_frame)
SHOTS = list(SHOTS)
if SHOTS[-1] < END_T - 0.01: SHOTS.append(END_T)
_L = [b - a for a, b in zip(SHOTS, SHOTS[1:])]; _Ls = sorted(_L)
_long = [f'{i + 1}:{x:.1f}' for i, x in enumerate(_L) if x > 2.0]
print(f'STORY {os.path.basename(STORY)}: {len(C)} characters, {len(SHOTS) - 1} shots, {END_T:.2f} s, {NF} frames; '
      f'shot median {_Ls[len(_Ls) // 2]:.2f} s, longest {max(_L):.2f} s' + (f'; over 2 s (the hits cut every 1-1.6 s): {" ".join(_long)}' if _long else ''))

if MODE == 'cast':
    r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 92
    names = list(C); n = len(names); gap = 4.8  # the camera looks towards -Y, so +X is on the left of the picture
    for i, k in enumerate(names):
        x = -(i - (n - 1) / 2) * gap; place(C[k], x, 0.5, math.radians(-x * 1.6), 0.3)
        stand(C[k], 0.0, CAST[k].get('face', 'smile'), arms=((0.05, 0.12), (0.05, 0.12)))
    bpy.app.handlers.frame_change_pre.clear()
    span = (n - 1) * gap + 4
    aim((0, max(14, span * 1.35), 3.8), (0, 0.5, 3.1), lens=40, fstop=4.0)
    r.resolution_x, r.resolution_y = 1920, 1080; r.filepath = os.path.join(CHECK, 'cast_lineup.jpg'); bpy.ops.render.render(write_still=True)
    r.resolution_x, r.resolution_y = 1080, 1920
    for k in names:
        hide_all_but([k]); place(C[k], 0, 0.5, 0.0); stand(C[k], 0.0, CAST[k].get('face', 'smile'), arms=((0.05, 0.12), (0.05, 0.12)))
        s = C[k].root.scale.x; base = Vector((0, 0.5, 0.3))
        aim(base + Vector((0.8, 7.0 * s, 3.3 * s)), base + Vector((0, 0, 3.6 * s)), lens=30, fstop=1.2)
        r.filepath = os.path.join(CHECK, f'cast_one_{k}.jpg'); bpy.ops.render.render(write_still=True); print('CAST', k)
elif MODE == 'faces':  # every face on one character + the cast in their FUN poses (check/face_*.jpg, cast_fun.jpg)
    r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 92
    bpy.app.handlers.frame_change_pre.clear(); who = ARGS[0] if ARGS else list(C)[0]; c = C[who]
    r.resolution_x, r.resolution_y = 720, 720
    hide_all_but([who]); place(c, 0, 0.5, 0.0)
    for k in ([] if os.environ.get('NOFACES') else FACE_KINDS):  # NOFACES=1: only the full-body FUN renders
        stand(c, 0.0, k, arms=((0.05, 0.12), (0.05, 0.12)))
        hp = head_pos(c); s_ = c.root.scale.x
        aim(hp + Vector((0.6 * s_, 4.2 * s_, 0.1 * s_)), hp + Vector((0, 0, 0.05 * s_)), lens=50, fstop=2.0)
        r.filepath = os.path.join(CHECK, f'face_{k}.jpg'); bpy.ops.render.render(write_still=True); print('FACE', k)
    FUN = globals().get('FUN', {})
    r.resolution_x, r.resolution_y = 1080, 1920; r.resolution_percentage = 50
    for k in C:  # each character alone, full body, three-quarter view, in their FUN pose and face
        hide_all_but([k]); place(C[k], 0, 0.5, math.radians(22))
        po, fa = FUN.get(k, ('rest', CAST[k].get('face', 'smile'))); act(C[k], 0.3, po, fa)
        s_ = C[k].root.scale.x; base = Vector((0, 0.5, 0.3))
        aim(base + Vector((3.2 * s_, 10.5 * s_, 3.4 * s_)), base + Vector((0, 0, 3.0 * s_)), lens=35, fstop=2.2)
        r.filepath = os.path.join(CHECK, f'fun_{k}.jpg'); bpy.ops.render.render(write_still=True); print('FUN', k)
elif MODE == 'stills':
    r.image_settings.file_format = 'JPEG'; r.resolution_percentage = 40
    ONLY = [int(x) for x in ARGS[0].split(',')] if ARGS else None
    for i in range(len(SHOTS) - 1):
        if ONLY and (i + 1) not in ONLY: continue
        a, b = SHOTS[i], SHOTS[i + 1]
        for tag, tt in (('a', a + 0.15 * (b - a)), ('b', a + 0.8 * (b - a))):
            sc.frame_set(int(tt * FPS) + 1); r.filepath = os.path.join(CHECK, f'shot{i + 1:02d}{tag}.jpg')
            UNCLIP_LOG.clear(); bpy.ops.render.render(write_still=True)
            for kind, rows in UNCLIP_LOG.items():  # what the no-clipping pass had to change (fix the staging if it is big)
                for row in sorted(set(rows))[:4]: print(f'UNCLIP shot {i + 1}{tag} {kind}: {row}')
        print(f'SHOT {i + 1} {a:.2f}-{b:.2f}s')
elif MODE == 'collide':
    # Check the whole Short for things passing through each other, without rendering (about a minute):
    #  - two characters (a head through a leg, a body through a body), also pairs allowed to touch();
    #    for touch() pairs arms are let off (a hug's arms may overlap a body); heads, bodies and legs still count
    #  - a character through a solid prop or a house: SOLIDS = [objects or empties] in short.py, plus the houses
    #  - the camera inside a character or a solid (black frames)
    # Depth is how far the boxes go into each other, in studs; anything over TOL (0.12 x size) is reported.
    STEP = float(ARGS[0]) if ARGS else 0.1
    def _depth(A, B):
        ca, ua, ha = A; cb, ub, hb = B; T = cb - ca; best = 1e9
        for L in ua + ub + [x.cross(y) for x in ua for y in ub]:
            if L.length < 1e-6: continue
            L = L.normalized(); ra = sum(ha[i] * abs(ua[i].dot(L)) for i in range(3)); rb = sum(hb[i] * abs(ub[i].dot(L)) for i in range(3))
            d = ra + rb - abs(T.dot(L))
            if d < 0: return d
            best = min(best, d)
        return best
    def _inside(p, A):
        ca, ua, ha = A; d = p - ca
        return all(abs(d.dot(ua[i])) < ha[i] for i in range(3))
    def _meshes_of(o):
        out, st = [], [o]
        while st:
            x = st.pop(); st.extend(x.children)
            if x.type == 'MESH': out.append(x)
        return out
    SOL = []
    for o in globals().get('SOLIDS', []): SOL += _meshes_of(o)
    SOL += [o for o in bpy.data.objects if o.type == 'MESH' and o.name.split('.')[0].rstrip('0123456789-_').lower()
            in ('house', 'found', 'porchroof', 'door', 'doorframe', 'step')]
    PN = ['torso', 'leg-1', 'leg1', 'head', 'arm-1', 'arm1']
    hits = {}
    f_step = max(1, int(round(STEP * FPS)))
    for f in range(1, NF + 1, f_step):
        sc.frame_set(f); t = (f - 1) / FPS; bpy.context.view_layer.update()
        i_shot = max(k for k, s0 in enumerate(SHOTS[:-1]) if s0 <= t + 1e-6) + 1
        vis = [c for c in C.values() if c.root.location.y > -300]
        _bxs = {c.name: list(zip(PN, _boxes(c))) for c in vis}
        cam_p = cam.matrix_world.translation.copy()
        def add(key, d):
            h = hits.setdefault(key, [t, t, 0.0, i_shot]); h[1] = t; h[2] = max(h[2], d)
        for i, a in enumerate(vis):
            for pa, A in _bxs[a.name]:
                if _inside(cam_p, A): add(('camera', 'inside', a.name + ' ' + pa), 1.0)
            for b in vis[i + 1:]:
                if (a.root.location.xy - b.root.location.xy).length > 9 * max(a.root.scale.x, b.root.scale.x): continue
                tol = 0.12 * min(a.root.scale.x, b.root.scale.x) + 0.04; soft = frozenset((a.name, b.name)) in TOUCH
                for pa, A in _bxs[a.name]:
                    for pb, B in _bxs[b.name]:
                        if soft and ('arm' in pa or 'arm' in pb): continue
                        d = _depth(A, B)
                        if d > tol: add((a.name + ' ' + pa, b.name + ' ' + pb, 'touch' if soft else ''), d)
        for o in SOL:
            if o.matrix_world.translation.y < -300 or (o.parent and o.parent.matrix_world.translation.y < -300): continue
            S_ = _obb(o, o.matrix_world)
            if _inside(cam_p, S_): add(('camera', 'inside', o.name), 1.0)
            for c in vis:
                if (c.root.location.xy - S_[0].xy).length > 12 * c.root.scale.x + max(S_[2]): continue
                tol = 0.12 * c.root.scale.x + 0.04
                for pa, A in _bxs[c.name]:
                    d = _depth(A, S_)
                    if d > tol: add((c.name + ' ' + pa, o.name, 'prop'), d)
    rows = sorted(hits.items(), key=lambda kv: kv[1][0])
    for k, (a, b, d, sh) in rows:
        print(f'COLLIDE shot {sh} {a:6.2f}-{b:6.2f}s  depth {d:4.2f}  ' + ' | '.join(x for x in k if x))
    print(f'COLLIDE {len(rows)} problems' if rows else 'COLLIDE clean: nothing passes through anything')
elif MODE == 'frame':
    tt = float(ARGS[0]); r.image_settings.file_format = 'JPEG'
    sc.frame_set(int(tt * FPS) + 1); r.filepath = os.path.join(CHECK, f'frame_{tt:.2f}.jpg'); bpy.ops.render.render(write_still=True)
elif MODE == 'sounds':
    _face = {}; _last_pop = -9.0; cuts = SHOTS[1:-1]
    for f in range(1, NF + 1):
        _pending.clear(); t = (f - 1) / FPS
        for c in C.values():
            if c.cap: c.cap.matrix_basis = c.cap_home
        shot(t)
        for k, c in C.items():  # a face that changes mid-shot gets a pop (not at a cut: that is a new shot, not an action)
            fv = c.pick.outputs[0].default_value if c.root.location.y > -300 else None
            if (FACE_POP is not None and fv is not None and _face.get(k) is not None and fv != _face[k]
                    and min([abs(t - x) for x in cuts] + [9]) > 0.15 and t - _last_pop > 0.4
                    and all(abs(float(q[0]) - t) > 0.25 for q in SOUNDS)):  # the story's own cue already marks it
                CUES.append([round(t, 3), 'pop', float(FACE_POP)]); _last_pop = t
            _face[k] = fv
        if STEPS:
            for (tt, c) in _pending:
                if c.root.location.y < -300: continue  # hidden this shot
                d = (c.root.location - cam.location).length
                g = max(-26.0, min(-6.0, -8.0 - 20 * math.log10(max(d, 6.0) / 9.0)))
                CUES.append([round(tt, 3), 'step_a' if len(CUES) % 2 == 0 else 'step_b', round(g, 1)])
    for cue in SOUNDS:
        CUES.append([round(float(cue[0]), 3), cue[1], float(cue[2]) if len(cue) > 2 else 0.0])
    if CUT_WHOOSH is not None:  # the whoosh starts a little before the cut so its peak lands on it
        for x in cuts:
            if all(abs(float(q[0]) - x) > 0.25 for q in SOUNDS): CUES.append([round(max(0, x - 0.15), 3), 'whoosh', float(CUT_WHOOSH)])
    CUES.sort()
    out = {'end': END_T, 'music': MUSIC, 'music_gain': globals().get('MUSIC_GAIN', 0.0), 'cues': CUES,
           'music_off': [[float(a), float(b)] for a, b in globals().get('MUSIC_OFF', [])]}  # silent stretches ("the music stopped")
    os.makedirs(os.path.join(STORY, 'voice'), exist_ok=True)
    json.dump(out, open(os.path.join(STORY, 'voice', 'sounds.json'), 'w'), indent=0)
    n_ = lambda nm: sum(1 for c in CUES if c[1] == nm)
    print(f"SOUNDS {len(CUES)} cues: {sum(1 for c in CUES if c[1].startswith('step'))} footsteps, {n_('whoosh')} whooshes, "
          f"{n_('pop')} pops, {len(SOUNDS)} story cues; music {MUSIC}")
elif MODE == 'anim':
    os.makedirs(FR, exist_ok=True)
    s0 = int(ARGS[0]) if ARGS else 1; s1 = int(ARGS[1]) if len(ARGS) > 1 else NF
    sc.frame_start, sc.frame_end = s0, s1
    r.use_overwrite = bool(os.environ.get('OVERWRITE')); r.use_placeholder = False  # a second run skips frames already on disk (OVERWRITE=1 re-renders a range)
    r.image_settings.file_format = 'PNG'; r.image_settings.color_depth = '8'; r.filepath = os.path.join(FR, 'f_')
    t0 = time.time(); bpy.ops.render.render(animation=True); print(f'ANIM {s1 - s0 + 1} frames {time.time() - t0:.0f}s')
