# Extra places of Maple Hollow, built far from the street so a shot can cut to them (brandbook 02.12.2026, section 5).
# Exec'd by town_lib.py when <story>/town.json has "sets": [...]. Each set has an origin SET[name] = Vector; stage
# characters at SET['kitchen'] + Vector((x, y, 0)). Interiors are open towards +y (the camera side) only through a
# doorway-sized gap in the front wall, so reverse angles also work. Every set adds its furniture to SET_SOLIDS
# (pass them to SOLIDS in short.py so `collide` checks them).
#   kitchen   family home: counters, fridge with magnets, table + 4 chairs, window          origin (1000, 0)
#   living    family home: sofa, TV (screen material SET_TV for inserts), rug, lamp, shelf   origin (1400, 0)
#   kids      Max and Bea's room: two beds, desk, posters, toy chest                         origin (1800, 0)
#   school    school front: brick facade, "MAPLE HOLLOW ELEMENTARY", flagpole, steps, lawn    origin (2200, 0)
#   hallway   school hallway: blue lockers, checker floor, ceiling light strips, banners     origin (2600, 0)
#   classroom chalkboard (SET_BOARD text), 3x3 desks, teacher desk, windows, clock            origin (3000, 0)
#   downtown  plaza: clock tower, four shopfronts with awnings and signs, lamps, benches      origin (3400, 0)
#   outskirts field, dirt road, fence, water tower "MAPLE HOLLOW", red barn, firs             origin (3800, 0)
SET = {}; SET_SOLIDS = []; SET_TV = None; SET_BOARD = None
_SETS = TOWN.get('sets', [])
if _SETS == 'all' or _SETS is True:
    _SETS = ['kitchen', 'living', 'kids', 'school', 'hallway', 'classroom', 'downtown', 'outskirts']
TOWN_NAME = TOWN.get('town_name', 'MAPLE HOLLOW')
_FONT = None
for _fp in ('/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf', '/System/Library/Fonts/Supplemental/Arial Black.ttf'):
    if os.path.exists(_fp):
        _FONT = bpy.data.fonts.load(_fp, check_existing=True); break

def emis(name, rgb, strength=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Emission Color'].default_value = (*rgb, 1)
    b.inputs['Emission Strength'].default_value = strength; return m

def wood(name, base=(0.55, 0.33, 0.16), plank=1.4, rot=0.0):
    m, nt, b = principled(name); v = coords(nt, 1.0, rot)
    sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(v, sep.inputs[0])
    w_ = nt.nodes.new('ShaderNodeTexWave'); w_.wave_type = 'BANDS'; w_.bands_direction = 'X'; w_.inputs['Scale'].default_value = 0.6
    w_.inputs['Distortion'].default_value = 8; w_.inputs['Detail'].default_value = 4; nt.links.new(v, w_.inputs['Vector'])
    dv = nt.nodes.new('ShaderNodeMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = plank; nt.links.new(sep.outputs['Y'], dv.inputs[0])
    fr = nt.nodes.new('ShaderNodeMath'); fr.operation = 'FRACT'; nt.links.new(dv.outputs[0], fr.inputs[0])
    gap = nt.nodes.new('ShaderNodeMath'); gap.operation = 'LESS_THAN'; gap.inputs[1].default_value = 0.035; nt.links.new(fr.outputs[0], gap.inputs[0])
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*[c * 0.78 for c in base], 1); cr.color_ramp.elements[1].color = (*[min(1, c * 1.12) for c in base], 1)
    nt.links.new(w_.outputs['Fac'], cr.inputs['Fac'])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(gap.outputs[0], mx.inputs['Factor'])
    nt.links.new(cr.outputs['Color'], mx.inputs[6]); mx.inputs[7].default_value = (*[c * 0.4 for c in base], 1); nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.55; return m

def tiles(name, c1, c2, size=2.0):
    m, nt, b = principled(name); v = coords(nt, 1.0)
    ck = nt.nodes.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = 1.0 / size; ck.inputs['Color1'].default_value = (*c1, 1); ck.inputs['Color2'].default_value = (*c2, 1)
    nt.links.new(v, ck.inputs['Vector']); nt.links.new(ck.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.3; return m

def paint(name, rgb, var=0.025):
    return concrete(name, rgb, var, 6.0)

def text3d(name, s, loc, size, mat, rot=(math.pi / 2, 0, math.pi), extrude=0.05, align='CENTER', parent=None, font=None):
    """Upright text facing +y (towards the usual camera) by default."""
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = s; cu.size = size; cu.extrude = extrude; cu.align_x = align; cu.align_y = 'CENTER'
    if font or _FONT: cu.font = font or _FONT
    o = bpy.data.objects.new(name, cu); o.location = loc; o.rotation_euler = rot; link(o, parent); cu.materials.append(mat)
    o.visible_shadow = False  # painted-on text: no offset shadow ghost behind it
    return o

def cyl(name, r, h, loc, m, rot=(0, 0, 0), seg=32, parent=None):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=h)
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); o.location = loc; o.rotation_euler = rot; link(o, parent)
    for p in me.polygons: p.use_smooth = True
    me.materials.append(m); return o

def cone(name, r0, r1, h, loc, m, seg=32):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r0, radius2=r1, depth=h)
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); o.location = loc; link(o); me.materials.append(m)
    for p in me.polygons: p.use_smooth = True
    return o

def solid(o): SET_SOLIDS.append(o); return o

def area_light(name, loc, size, energy, rgb=(1.0, 0.96, 0.9), rot=(0, 0, 0), shape='RECTANGLE'):
    ld = bpy.data.lights.new(name, 'AREA'); ld.energy = energy; ld.color = rgb; ld.shape = shape
    ld.size, ld.size_y = size; o = bpy.data.objects.new(name, ld); o.location = loc; o.rotation_euler = rot; link(o); return o

SKYM = emis('set_sky', (0.55, 0.78, 1.0), 2.2)
WALL_T = 0.6

def wall_with_holes(name, o, axis, L, H, holes, m):
    """A wall of length L and height H along `axis` ('x' or 'y'), centred at o (floor level), with rectangular
    holes [(centre_along, z0, z1, width)]. Built from boxes around the holes."""
    cuts = sorted(holes); spans = []; a = -L / 2
    for c, z0, z1, wd in cuts:
        spans.append((a, c - wd / 2, 0, H)); spans.append((c - wd / 2, c + wd / 2, 0, z0)); spans.append((c - wd / 2, c + wd / 2, z1, H)); a = c + wd / 2
    spans.append((a, L / 2, 0, H))
    for i, (s0, s1, z0, z1) in enumerate(spans):
        if s1 - s0 < 1e-3 or z1 - z0 < 1e-3: continue
        mid = (s0 + s1) / 2; ln = s1 - s0
        if axis == 'x': box(f'{name}{i}', (ln, WALL_T, z1 - z0), (o.x + mid, o.y, o.z + (z0 + z1) / 2), m, 0)
        else: box(f'{name}{i}', (WALL_T, ln, z1 - z0), (o.x, o.y + mid, o.z + (z0 + z1) / 2), m, 0)

def window_in(name, o, axis, along, z0, z1, wd, inward, trim_m, curtains=None):
    """Frame + sky plane behind a hole made by wall_with_holes; `inward` = +1/-1 along the wall normal."""
    zc = (z0 + z1) / 2; h = z1 - z0
    if axis == 'x':
        p = Vector((o.x + along, o.y, o.z + zc)); out = Vector((0, -inward, 0))
        for dz in (-h / 2, h / 2): box(name + f'_fr{dz}', (wd + 0.6, 0.9, 0.35), p + Vector((0, 0, dz)), trim_m, 0.03)
        for dx in (-wd / 2, wd / 2): box(name + f'_fs{dx}', (0.35, 0.9, h), p + Vector((dx, 0, 0)), trim_m, 0.03)
        box(name + '_mul', (0.25, 0.4, h), p, trim_m, 0.02); box(name + '_mul2', (wd, 0.4, 0.25), p, trim_m, 0.02)
        box(name + '_sky', (wd + 6, 0.1, h + 6), p + out * 5, SKYM, 0)
        if curtains:
            for sg in (-1, 1): box(name + f'_cur{sg}', (wd * 0.28, 0.35, h + 1.6), p + Vector((sg * (wd / 2 + 0.6), inward * 0.7, 0.3)), curtains, 0.08)
    else:
        p = Vector((o.x, o.y + along, o.z + zc)); out = Vector((-inward, 0, 0))
        for dz in (-h / 2, h / 2): box(name + f'_fr{dz}', (0.9, wd + 0.6, 0.35), p + Vector((0, 0, dz)), trim_m, 0.03)
        for dy in (-wd / 2, wd / 2): box(name + f'_fs{dy}', (0.9, 0.35, h), p + Vector((0, dy, 0)), trim_m, 0.03)
        box(name + '_mul', (0.4, 0.25, h), p, trim_m, 0.02); box(name + '_mul2', (0.4, wd, 0.25), p, trim_m, 0.02)
        box(name + '_sky', (0.1, wd + 6, h + 6), p + out * 5, SKYM, 0)
        if curtains:
            for sg in (-1, 1): box(name + f'_cur{sg}', (0.35, wd * 0.28, h + 1.6), p + Vector((inward * 0.7, sg * (wd / 2 + 0.6), 0.3)), curtains, 0.08)
    return p

def room(name, O, W, D, H, wall_m, floor_m, ceil_m, back_windows=(), left_windows=(), right_windows=(), door_front=True,
         trim_m=None, light=1.0, warm=(1.0, 0.95, 0.88), curtains=None):
    """A box room centred at O (floor at O.z): back wall at y = -D/2, front wall (door gap) at y = +D/2."""
    trim_m = trim_m or trim
    box(name + '_floor', (W + 1.2, D + 1.2, 0.4), O + Vector((0, 0, -0.2)), floor_m, 0)
    box(name + '_ceil', (W + 1.2, D + 1.2, 0.4), O + Vector((0, 0, H + 0.2)), ceil_m, 0)
    wh = [(c, z0, z1, wd) for c, z0, z1, wd in back_windows]
    wall_with_holes(name + '_wb', O + Vector((0, -D / 2, 0)), 'x', W, H, wh, wall_m)
    wall_with_holes(name + '_wf', O + Vector((0, D / 2, 0)), 'x', W, H, [(0, 0, 9.2, 6.0)] if door_front else [], wall_m)
    wall_with_holes(name + '_wl', O + Vector((-W / 2, 0, 0)), 'y', D, H, list(left_windows), wall_m)
    wall_with_holes(name + '_wr', O + Vector((W / 2, 0, 0)), 'y', D, H, list(right_windows), wall_m)
    for i, (c, z0, z1, wd) in enumerate(back_windows): window_in(f'{name}_wbw{i}', O + Vector((0, -D / 2, 0)), 'x', c, z0, z1, wd, 1, trim_m, curtains)
    for i, (c, z0, z1, wd) in enumerate(left_windows): window_in(f'{name}_wlw{i}', O + Vector((-W / 2, 0, 0)), 'y', c, z0, z1, wd, 1, trim_m, curtains)
    for i, (c, z0, z1, wd) in enumerate(right_windows): window_in(f'{name}_wrw{i}', O + Vector((W / 2, 0, 0)), 'y', c, z0, z1, wd, -1, trim_m, curtains)
    # skirting
    for sg in (-1, 1):
        box(name + f'_skx{sg}', (W, 0.25, 0.7), O + Vector((0, sg * (D / 2 - 0.4), 0.35)), trim_m, 0.02)
        box(name + f'_sky{sg}', (0.25, D, 0.7), O + Vector((sg * (W / 2 - 0.4), 0, 0.35)), trim_m, 0.02)
    # light: a soft panel under the ceiling + a fill from the camera side (flat, bright, like the hits)
    area_light(name + '_key', O + Vector((0, 0, H - 0.4)), (W * 0.8, D * 0.8), 2600 * light * W * D / 900, warm)
    area_light(name + '_fill', O + Vector((0, D / 2 - 1.0, H * 0.55)), (W * 0.7, H * 0.6), 900 * light * W * H / 400, (0.95, 0.97, 1.0),
               rot=(math.radians(-90), 0, 0))

def picture(name, loc, w, h, rgb, frame_rgb=(0.15, 0.1, 0.06), facing='y'):
    fm = flat(name + '_fm', frame_rgb, 0.5); pm = paint(name + '_pm', rgb, 0.08)
    if facing == 'y':
        box(name + '_f', (w + 0.5, 0.25, h + 0.5), loc, fm, 0.03); box(name + '_p', (w, 0.3, h), loc + Vector((0, 0.04, 0)), pm, 0)
    else:
        box(name + '_f', (0.25, w + 0.5, h + 0.5), loc, fm, 0.03); box(name + '_p', (0.3, w, h), loc + Vector((facing, 0, 0)), pm, 0)

def chair(name, loc, yaw, seat_m, leg_m, h=2.6):
    e = empty(name, loc); e.rotation_euler = (0, 0, yaw)
    box(name + '_seat', (2.4, 2.4, 0.35), (0, 0, h), seat_m, 0.06, e)
    box(name + '_back', (2.4, 0.3, 2.6), (0, -1.05, h + 1.45), seat_m, 0.06, e)
    for sx in (-1, 1):
        for sy in (-1, 1): box(name + f'_leg{sx}{sy}', (0.25, 0.25, h), (sx * 1.0, sy * 1.0, h / 2), leg_m, 0.02, e)
    return e

def table(name, loc, w, d, h, top_m, leg_m):
    box(name + '_top', (w, d, 0.4), loc + Vector((0, 0, h)), top_m, 0.08)
    for sx in (-1, 1):
        for sy in (-1, 1): box(name + f'_leg{sx}{sy}', (0.45, 0.45, h), loc + Vector((sx * (w / 2 - 0.6), sy * (d / 2 - 0.6), h / 2)), leg_m, 0.03)
    return solid(empty(name + '_solid', loc + Vector((0, 0, h / 2))))

def kitchen(O):
    wall = paint('k_wall', (1.0, 0.86, 0.38)); fl = wood('k_floor', (0.62, 0.4, 0.2)); ce = emis('k_ceil', (0.97, 0.96, 0.93), 0.55)
    room('kitchen', O, 38, 28, 12, wall, fl, ce, back_windows=[(9, 4.6, 10.0, 7.0)], left_windows=[(-2, 4.6, 10.0, 6.0)],
         curtains=flat('k_cur', (0.9, 0.25, 0.2), 0.9))
    cab = flat('k_cab', (0.95, 0.95, 0.93), 0.4); top = flat('k_top', (0.25, 0.22, 0.2), 0.3); handle = flat('k_h', (0.75, 0.75, 0.78), 0.2)
    by = O.y - 14 + 1.6
    for i, x in enumerate((-15, -11.2, -7.4, -3.6, 0.2)):  # lower cabinets along the back wall
        box(f'k_low{i}', (3.6, 3.0, 3.8), O + Vector((x, -14 + 1.8, 1.9)), cab, 0.05)
        box(f'k_lh{i}', (1.2, 0.2, 0.2), O + Vector((x, -14 + 3.35, 3.2)), handle, 0.02)
        box(f'k_up{i}', (3.6, 1.8, 3.4), O + Vector((x, -14 + 1.2, 9.3)), cab, 0.05)
    box('k_counter', (19.6, 3.4, 0.4), O + Vector((-7.4, -14 + 1.9, 4.0)), top, 0.04)
    box('k_sink', (3.0, 2.0, 0.3), O + Vector((-7.4, -14 + 1.9, 4.1)), flat('k_steel', (0.7, 0.72, 0.75), 0.15, ), 0.05)
    cyl('k_tap', 0.15, 1.6, O + Vector((-7.4, -14 + 0.9, 4.9)), handle)
    box('k_stove', (3.6, 0.2, 2.2), O + Vector((-11.2, -14 + 3.36, 2.0)), flat('k_oven', (0.08, 0.08, 0.09), 0.2), 0.03)
    for i, x in enumerate((-12, -10.4)): cyl(f'k_burn{i}', 0.6, 0.06, O + Vector((x, -14 + 1.9, 4.24)), flat('k_burnm', (0.05, 0.05, 0.05), 0.4))
    # fridge with magnets
    FX = 16.2
    fr = box('k_fridge', (4.4, 3.4, 9.0), O + Vector((FX, -14 + 2.0, 4.5)), flat('k_fr', (0.92, 0.93, 0.95), 0.25), 0.15); solid(fr)
    box('k_frline', (4.3, 0.1, 0.12), O + Vector((FX, -14 + 3.72, 6.0)), handle, 0)
    rng_ = np.random.default_rng(11)
    for i in range(9):
        c_ = [(0.95, 0.2, 0.2), (0.2, 0.6, 0.95), (0.98, 0.8, 0.1), (0.3, 0.8, 0.35), (0.95, 0.5, 0.8)][i % 5]
        box(f'k_mag{i}', (rng_.uniform(0.5, 1.0), 0.15, rng_.uniform(0.5, 1.0)), O + Vector((FX + rng_.uniform(-1.6, 1.6), -14 + 3.76, rng_.uniform(3.5, 8.0))), flat(f'k_magm{i}', c_, 0.5), 0.03)
    box('k_note', (1.6, 0.1, 2.0), O + Vector((FX - 0.8, -14 + 3.78, 7.4)), flat('k_paper', (0.98, 0.97, 0.9), 0.9), 0)
    # table with 4 chairs
    tm = wood('k_table', (0.7, 0.45, 0.22)); lm = wood('k_tleg', (0.5, 0.3, 0.14))
    table('k_tab', O + Vector((4, 1, 0)), 9.0, 5.6, 3.6, tm, lm)
    seat = flat('k_seat', (0.85, 0.2, 0.18), 0.6)
    for i, (dx, dy, yaw) in enumerate(((-2.2, -4.4, 0), (2.2, -4.4, 0), (-2.2, 4.4, math.pi), (2.2, 4.4, math.pi))):
        chair(f'k_ch{i}', O + Vector((4 + dx, 1 + dy, 0)), yaw, seat, lm)
    bowl = flat('k_bowl', (0.95, 0.95, 0.9), 0.3); ellipsoid('k_bowl', (1.0, 1.0, 0.35), O + Vector((4, 1, 4.0)), bowl)
    for i, c_ in enumerate(((0.95, 0.15, 0.1), (0.98, 0.75, 0.1), (0.4, 0.8, 0.2))):
        ellipsoid(f'k_fruit{i}', (0.38, 0.38, 0.38), O + Vector((3.6 + i * 0.4, 1 + (i % 2) * 0.3, 4.4)), flat(f'k_fm{i}', c_, 0.4))
    # clock on the right wall
    cyl('k_clock', 1.2, 0.3, O + Vector((19 - 0.5, -3, 9)), flat('k_clockm', (0.98, 0.98, 0.95), 0.4), rot=(0, math.pi / 2, 0))
    box('k_clockh', (0.1, 0.12, 0.9), O + Vector((19 - 0.75, -3, 9.3)), flat('k_hand', (0.05, 0.05, 0.05), 0.4), 0)
    picture('k_pic', O + Vector((12, -14 + 0.5, 8.5)), 3.4, 2.6, (0.3, 0.6, 0.9))

def living(O):
    wall = paint('l_wall', (0.45, 0.72, 0.98)); fl = wood('l_floor', (0.55, 0.34, 0.17)); ce = emis('l_ceil', (0.97, 0.96, 0.93), 0.55)
    room('living', O, 40, 28, 12, wall, fl, ce, back_windows=[(-10, 4.0, 10.0, 8.0)], right_windows=[(0, 4.0, 10.0, 7.0)],
         curtains=flat('l_cur', (0.98, 0.85, 0.3), 0.9))
    rug = paint('l_rug', (0.75, 0.15, 0.2), 0.08); box('l_rug', (18, 12, 0.08), O + Vector((2, 1, 0.04)), rug, 0.02)
    sof = flat('l_sofa', (0.15, 0.42, 0.75), 0.85); cush = flat('l_cush', (0.18, 0.5, 0.88), 0.85)
    S = O + Vector((2, -9.5, 0))
    box('l_sofa_base', (14, 4.4, 2.4), S + Vector((0, 0, 1.2)), sof, 0.4); box('l_sofa_back', (14, 1.6, 3.6), S + Vector((0, -1.9, 3.4)), sof, 0.5)
    for sx in (-1, 1): box(f'l_arm{sx}', (1.4, 4.4, 3.4), S + Vector((sx * 7.2, 0, 1.9)), sof, 0.5)
    for i in range(3): box(f'l_cush{i}', (4.3, 3.6, 0.9), S + Vector((-4.4 + i * 4.4, 0.4, 2.8)), cush, 0.35)
    solid(empty('l_sofa_solid', S + Vector((0, 0, 1.5))))
    box('l_pillow', (1.8, 0.8, 1.8), S + Vector((-5.4, -0.6, 4.0)), flat('l_pil', (0.98, 0.8, 0.15), 0.8), 0.35)
    tm = wood('l_ctab', (0.45, 0.27, 0.12)); table('l_ctab', O + Vector((2, 0, 0)), 6.0, 3.4, 1.8, tm, tm)
    # TV on a stand against the front-right; the screen material is SET_TV (story can swap its image/colour)
    global SET_TV
    SET_TV = emis('l_screen', (0.2, 0.35, 0.6), 1.6)
    T = O + Vector((2, 9.5, 0))
    box('l_tvstand', (9, 3, 2.6), T + Vector((0, 0, 1.3)), wood('l_stand', (0.3, 0.18, 0.1)), 0.06)
    box('l_tv', (10, 0.5, 5.8), T + Vector((0, 0, 6.0)), flat('l_tvb', (0.03, 0.03, 0.035), 0.3), 0.08)
    box('l_tvscr', (9.4, 0.1, 5.2), T + Vector((0, -0.3, 6.0)), SET_TV, 0)
    solid(empty('l_tv_solid', T + Vector((0, 0, 2))))
    # floor lamp, bookshelf, family photos
    lm = flat('l_lamp', (0.1, 0.1, 0.1), 0.4); cyl('l_lamp_pole', 0.15, 8, O + Vector((-14, -10, 4)), lm)
    cone('l_shade', 1.4, 0.9, 1.8, O + Vector((-14, -10, 8.6)), emis('l_shadem', (1.0, 0.85, 0.55), 2.5))
    sh = wood('l_shelf', (0.6, 0.38, 0.18)); box('l_shelf', (6, 2, 9), O + Vector((-17, 4, 4.5)), sh, 0.05)
    for j in range(3):
        for i in range(5):
            c_ = [(0.8, 0.15, 0.15), (0.15, 0.4, 0.8), (0.95, 0.75, 0.15), (0.2, 0.6, 0.3), (0.5, 0.25, 0.6)][(i + j) % 5]
            box(f'l_book{j}{i}', (0.35, 1.4, 1.8 + 0.3 * ((i * 7 + j) % 3)), O + Vector((-16.9 + 0.75, 2.2 + i * 0.6 + j * 0.15, 1.6 + j * 2.9)), flat(f'l_bm{j}{i}', c_, 0.6), 0.02)
    for i, (x, c_) in enumerate(((-2, (0.95, 0.7, 0.3)), (2.5, (0.4, 0.75, 0.45)), (7, (0.9, 0.45, 0.55)))): picture(f'l_ph{i}', O + Vector((x, -14 + 0.5, 9.0)), 2.6, 2.0, c_)

def kids(O):
    wall = paint('r_wall', (0.7, 0.55, 0.98)); fl = wood('r_floor', (0.7, 0.5, 0.28)); ce = emis('r_ceil', (0.97, 0.96, 0.93), 0.55)
    room('kids', O, 34, 26, 12, wall, fl, ce, back_windows=[(0, 4.5, 10.0, 7.0)], curtains=flat('r_cur', (0.25, 0.65, 0.95), 0.9))
    fr = wood('r_bed', (0.85, 0.6, 0.35)); mat_ = flat('r_mat', (0.98, 0.98, 0.98), 0.9)
    for nm, x, blanket in (('max', -10, (0.12, 0.35, 0.85)), ('bea', 10, (0.98, 0.4, 0.65))):
        B = O + Vector((x, -6.5, 0))
        box(f'r_{nm}_frame', (6, 11, 1.6), B + Vector((0, 0, 1.0)), fr, 0.1); box(f'r_{nm}_head', (6, 0.6, 4.4), B + Vector((0, -5.6, 2.2)), fr, 0.1)
        box(f'r_{nm}_mat', (5.6, 10.4, 1.0), B + Vector((0, 0, 2.2)), mat_, 0.3)
        box(f'r_{nm}_blank', (5.9, 7.0, 0.5), B + Vector((0, 1.8, 2.75)), flat(f'r_{nm}_bl', blanket, 0.9), 0.2)
        box(f'r_{nm}_pil', (4.0, 2.0, 0.9), B + Vector((0, -4.0, 3.0)), mat_, 0.4)
        solid(empty(f'r_{nm}_solid', B + Vector((0, 0, 1.5))))
    dk = wood('r_desk', (0.95, 0.95, 0.92)); table('r_desk', O + Vector((-10, 7.5, 0)), 7, 3.4, 3.4, dk, dk)
    chair('r_chair', O + Vector((-10, 4.6, 0)), math.pi, flat('r_chm', (0.98, 0.75, 0.1), 0.5), flat('r_chl', (0.2, 0.2, 0.22), 0.4))
    box('r_chest', (5, 3, 3), O + Vector((10, 8, 1.5)), flat('r_chest', (0.9, 0.3, 0.2), 0.6), 0.2); solid(empty('r_chest_s', O + Vector((10, 8, 1.5))))
    rug = paint('r_rug', (0.98, 0.85, 0.25), 0.05); cyl('r_rug', 5.5, 0.08, O + Vector((0, 1, 0.05)), rug)
    for i, (x, c_) in enumerate(((-6, (0.95, 0.3, 0.2)), (-1, (0.2, 0.7, 0.4)), (12, (0.25, 0.5, 0.95)))): picture(f'r_post{i}', O + Vector((x, -13 + 0.5, 8.0)), 3.0, 4.0, c_, (0.95, 0.95, 0.95))
    text3d('r_name', 'MAX', O + Vector((-10, -13 + 0.55, 10.4)), 1.3, flat('r_namem', (0.12, 0.35, 0.85), 0.5))
    text3d('r_name2', 'BEA', O + Vector((10, -13 + 0.55, 10.4)), 1.3, flat('r_namem2', (0.98, 0.35, 0.6), 0.5))

def exterior_ground(name, O, W=260, D=200, grass_m=None):
    box(name + '_ground', (W, D, 1), O + Vector((0, -D / 2 + 30, -0.5)), grass_m or grass, 0)

def school(O):
    exterior_ground('s', O)
    brick = tex_mat('s_brick', 'red_brick', 9); stone = concrete('s_stone', (0.82, 0.8, 0.74), 0.04, 5)
    for i in range(-12, 13): box(f's_slab{i}', (7.85, 8.8, 0.6), O + Vector((i * 8, 0, 0)), slab, 0.08)
    box('s_road', (220, 40, 0.6), O + Vector((0, 25, -0.3)), asphalt, 0)
    F = O + Vector((0, -30, 0)); Wf, Hf = 90, 24
    box('s_bld', (Wf, 18, Hf), F + Vector((0, -9, Hf / 2)), brick, 0.1); solid(empty('s_bld_s', F + Vector((0, -9, Hf / 2))))
    box('s_cornice', (Wf + 1.5, 19.5, 1.2), F + Vector((0, -9, Hf + 0.3)), stone, 0.06)
    box('s_entr', (20, 4, Hf + 4), F + Vector((0, 1.2, (Hf + 4) / 2)), stone, 0.1)
    text3d('s_sign', f'{TOWN_NAME}\nELEMENTARY', F + Vector((0, 3.35, 22.5)), 1.9, flat('s_signm', (0.1, 0.18, 0.4), 0.4))
    for sx in (-1, 1):
        box(f's_door{sx}', (3.6, 0.5, 8.0), F + Vector((sx * 2.0, 3.3, 4.6)), flat('s_doorm', (0.1, 0.32, 0.6), 0.4), 0.05)
        box(f's_doorw{sx}', (2.4, 0.6, 3.0), F + Vector((sx * 2.0, 3.4, 6.2)), glassm, 0)
    for i in range(5): box(f's_step{i}', (16 - i * 0.6, 1.6, 0.6), F + Vector((0, 6.0 - i * 1.2, 0.3 + i * 0.6)), stone, 0.04)
    for row, z in enumerate((6.5, 16.5)):
        for sx in (-1, 1):
            for k in range(3):
                x = sx * (17 + k * 9.5)
                box(f's_win{row}{sx}{k}', (6, 0.4, 5.6), F + Vector((x, 0.1, z)), glassm, 0)
                box(f's_winf{row}{sx}{k}', (6.8, 0.3, 6.4), F + Vector((x, 0.0, z)), trim, 0.03)
                box(f's_wins{row}{sx}{k}', (7.4, 0.9, 0.4), F + Vector((x, 0.35, z - 3.3)), stone, 0.03)
    pole = flat('s_pole', (0.85, 0.86, 0.9), 0.2); cyl('s_pole', 0.3, 34, O + Vector((-24, -8, 17)), pole); solid(empty('s_pole_s', O + Vector((-24, -8, 3))))
    fl = box('s_flag', (7, 0.1, 4.2), O + Vector((-20.2, -8, 31.5)), flat('s_flagm', (0.85, 0.12, 0.15), 0.8), 0)
    for i in range(5): box(f's_fs{i}', (7, 0.12, 0.42), O + Vector((-20.2, -8, 29.6 + i * 0.84)), flat('s_flagw', (0.95, 0.95, 0.95), 0.8), 0)
    box('s_flagc', (3, 0.14, 2.1), O + Vector((-22.2, -8, 32.55)), flat('s_flagb', (0.12, 0.2, 0.55), 0.8), 0)
    for (x, y, s) in [(-40, -14, 0.8), (40, -15, 0.85), (-62, -18, 0.9), (60, -20, 0.8)]: inst(oak, ko, lo_, O.x + x, O.y + y, rng.uniform(0, 6.28), s)
    for i in range(24):
        col_, k_, l_ = firs[int(rng.integers(len(firs)))]
        inst(col_, k_, l_, O.x - 120 + i * 10.5, O.y - 62 + rng.uniform(-4, 4), rng.uniform(0, 6.28), rng.uniform(1.0, 1.4))
    # yellow bus stop sign and bike rack for scale
    cyl('s_busp', 0.15, 8, O + Vector((16, 3.6, 4)), pole); box('s_bus', (2.4, 0.2, 1.4), O + Vector((16, 3.6, 7.6)), flat('s_busm', (0.98, 0.8, 0.1), 0.4), 0.05)

def hallway(O):
    wall = paint('h_wall', (0.98, 0.9, 0.6)); fl = tiles('h_floor', (0.95, 0.95, 0.92), (0.2, 0.45, 0.85), 3.0); ce = emis('h_ceil', (0.95, 0.95, 0.95), 0.55)
    L, D, H = 80, 18, 13
    room('hall', O, L, D, H, wall, fl, ce, light=1.15, warm=(1.0, 0.98, 0.95))
    locker = flat('h_lock', (0.12, 0.38, 0.85), 0.35); vent = flat('h_vent', (0.06, 0.2, 0.5), 0.4); hnd = flat('h_lh', (0.8, 0.8, 0.82), 0.2)
    for i in range(-16, 17):
        x = i * 2.3
        box(f'h_l{i}', (2.2, 2.2, 8.6), O + Vector((x, -D / 2 + 1.4, 4.3)), locker, 0.04)
        for k in range(3): box(f'h_v{i}{k}', (1.4, 0.12, 0.18), O + Vector((x, -D / 2 + 2.52, 7.4 + k * 0.4)), vent, 0)
        box(f'h_h{i}', (0.18, 0.2, 0.9), O + Vector((x + 0.7, -D / 2 + 2.55, 4.6)), hnd, 0.02)
    solid(empty('h_lock_s', O + Vector((0, -D / 2 + 1.4, 4.3))))
    for i in range(-3, 4): box(f'h_lamp{i}', (6, 1.4, 0.2), O + Vector((i * 11, 0, H - 0.15)), emis('h_lampm', (1, 0.98, 0.95), 4.0), 0)
    for i, (x, txt, c_) in enumerate(((-20, 'GO TIGERS!', (0.95, 0.55, 0.1)), (14, 'READ MORE', (0.2, 0.7, 0.35)))):
        box(f'h_ban{i}', (12, 0.2, 2.4), O + Vector((x, -D / 2 + 0.45, 10.6)), flat(f'h_banm{i}', c_, 0.7), 0.05)
        text3d(f'h_bant{i}', txt, O + Vector((x, -D / 2 + 0.62, 10.6)), 1.3, flat(f'h_bantm{i}', (0.98, 0.98, 0.98), 0.5))
    for i, x in enumerate((-28, 0, 28)):  # classroom doors on the front wall
        box(f'h_door{i}', (4.4, 0.4, 8.6), O + Vector((x, D / 2 - 0.45, 4.3)), wood(f'h_doorm{i}', (0.6, 0.38, 0.18)), 0.05)
        box(f'h_doorw{i}', (1.6, 0.5, 2.4), O + Vector((x - 0.8, D / 2 - 0.5, 6.0)), glassm, 0)
        text3d(f'h_room{i}', f'ROOM {101 + i}', O + Vector((x, D / 2 - 0.75, 10.0)), 0.8, flat('h_roomm', (0.15, 0.15, 0.18), 0.5), rot=(math.pi / 2, 0, 0))

def classroom(O):
    wall = paint('c_wall', (0.62, 0.85, 0.62)); fl = tiles('c_floor', (0.95, 0.93, 0.86), (0.85, 0.3, 0.25), 2.6); ce = emis('c_ceil', (0.96, 0.96, 0.96), 0.55)
    room('class', O, 40, 32, 12.5, wall, fl, ce, left_windows=[(-7, 4.0, 10.4, 7.0), (6, 4.0, 10.4, 7.0)], light=1.1)
    global SET_BOARD
    box('c_board_f', (20, 0.4, 7.4), O + Vector((0, -16 + 0.5, 6.8)), wood('c_bf', (0.55, 0.36, 0.18)), 0.05)
    box('c_board', (19, 0.5, 6.4), O + Vector((0, -16 + 0.55, 6.8)), flat('c_boardm', (0.1, 0.25, 0.17), 0.85), 0)
    SET_BOARD = text3d('c_text', 'RULE #1', O + Vector((0, -16 + 0.85, 7.4)), 1.6, emis('c_chalk', (0.95, 0.95, 0.9), 0.6), extrude=0.0)
    box('c_tray', (19, 0.8, 0.25), O + Vector((0, -16 + 0.9, 3.5)), wood('c_tr', (0.55, 0.36, 0.18)), 0.02)
    dm = wood('c_desk', (0.85, 0.65, 0.4)); leg = flat('c_leg', (0.25, 0.25, 0.28), 0.3); seat = flat('c_seat', (0.2, 0.5, 0.9), 0.5)
    for r_ in range(3):
        for k in range(3):
            P = O + Vector((-10 + k * 10, -4 + r_ * 6.5, 0))
            table(f'c_d{r_}{k}', P, 4.4, 3.0, 3.0, dm, leg)
            chair(f'c_c{r_}{k}', P + Vector((0, 3.4, 0)), math.pi, seat, leg, h=2.0)
    table('c_teach', O + Vector((12, -10, 0)), 7, 3.6, 3.6, wood('c_tdesk', (0.45, 0.28, 0.14)), wood('c_tdl', (0.4, 0.25, 0.12)))
    ellipsoid('c_apple', (0.45, 0.45, 0.45), O + Vector((13.5, -10, 4.2)), flat('c_applem', (0.9, 0.1, 0.08), 0.3))
    cyl('c_clock', 1.2, 0.3, O + Vector((-14, -16 + 0.6, 10.0)), flat('c_clockm', (0.98, 0.98, 0.95), 0.4), rot=(math.pi / 2, 0, 0))
    for i, (x, c_) in enumerate(((-17, (0.95, 0.75, 0.1)), (16, (0.3, 0.7, 0.9)))): picture(f'c_post{i}', O + Vector((x, -16 + 0.5, 7.5)), 3.4, 4.2, c_, (0.95, 0.95, 0.95))
    # alphabet strip
    for i, ch in enumerate('ABCDEFGHIJ'):
        text3d(f'c_abc{i}', ch, O + Vector((11 - i * 2.45, -16 + 0.55, 11.3)), 0.9, flat(f'c_abcm{i}', [(0.9, 0.2, 0.2), (0.2, 0.5, 0.9), (0.2, 0.7, 0.3), (0.95, 0.7, 0.1)][i % 4], 0.5))

def shopfront(name, P, w, wall_rgb, awn_rgb, sign_txt):
    h = 16
    box(name + '_b', (w, 14, h), P + Vector((0, -7, h / 2)), paint(name + '_w', wall_rgb, 0.03), 0.1)
    box(name + '_win', (w * 0.62, 0.4, 6.0), P + Vector((-w * 0.12, 0.15, 4.6)), glassm, 0)
    box(name + '_door', (3.8, 0.4, 7.6), P + Vector((w * 0.32, 0.15, 3.8)), wood(name + '_dm', (0.5, 0.3, 0.14)), 0.04)
    am = flat(name + '_am', awn_rgb, 0.8); aw = flat(name + '_aw', (0.97, 0.97, 0.95), 0.8)
    for i in range(int(w / 1.6)):
        box(name + f'_awn{i}', (1.6, 3.4, 0.35), P + Vector((-w / 2 + 0.8 + i * 1.6, 1.7, 9.0)), am if i % 2 == 0 else aw, 0.02).rotation_euler = (math.radians(-18), 0, 0)
    box(name + '_sb', (w * 0.8, 0.5, 2.6), P + Vector((0, 0.2, 12.2)), flat(name + '_sbm', (0.97, 0.95, 0.88), 0.5), 0.06)
    text3d(name + '_st', sign_txt, P + Vector((0, 0.5, 12.2)), 1.7, flat(name + '_stm', awn_rgb, 0.4))
    solid(empty(name + '_s', P + Vector((0, -7, 4))))

def downtown(O):
    plaza = tex_mat('d_plaza', 'pavement_02', 8)
    box('d_ground', (260, 200, 1), O + Vector((0, -70, -0.5)), plaza, 0)
    box('d_road', (260, 40, 0.62), O + Vector((0, 28, -0.3)), asphalt, 0)
    for i, (x, w, wc, ac, t) in enumerate(((-38, 20, (0.95, 0.85, 0.55), (0.85, 0.12, 0.12), 'DINER'), (-17, 20, (0.6, 0.82, 0.9), (0.15, 0.45, 0.85), 'BAKERY'),
                                           (17, 20, (0.92, 0.7, 0.75), (0.2, 0.6, 0.3), 'HARDWARE'), (38, 20, (0.75, 0.7, 0.92), (0.95, 0.55, 0.1), 'ARCADE'))):
        shopfront(f'd_shop{i}', O + Vector((x, -20, 0)), w, wc, ac, t)
    # clock tower in the middle of the back
    T = O + Vector((0, -32, 0)); brick = tex_mat('d_brick', 'red_brick', 9); stone = concrete('d_stone', (0.85, 0.82, 0.76), 0.04, 5)
    box('d_tower', (12, 12, 46), T + Vector((0, 0, 23)), brick, 0.1); solid(empty('d_tower_s', T + Vector((0, 0, 4))))
    box('d_tbase', (14, 14, 4), T + Vector((0, 0, 2)), stone, 0.08)
    box('d_tcap', (13.5, 13.5, 1.4), T + Vector((0, 0, 46.5)), stone, 0.06)
    cone('d_troof', 9.4, 0.0, 12, T + Vector((0, 0, 53)), flat('d_roofm', (0.2, 0.45, 0.35), 0.5), seg=4).rotation_euler = (0, 0, math.pi / 4)
    cyl('d_clock', 4.2, 0.5, T + Vector((0, 6.1, 38)), flat('d_clockm', (0.98, 0.96, 0.88), 0.4), rot=(math.pi / 2, 0, 0))
    hand = flat('d_hand', (0.05, 0.05, 0.06), 0.4)
    box('d_hh', (0.35, 0.3, 2.6), T + Vector((0, 6.45, 39.2)), hand, 0)
    box('d_mh', (3.4, 0.3, 0.3), T + Vector((1.6, 6.45, 38)), hand, 0)
    for k in range(12):
        a = k / 12 * 2 * math.pi; box(f'd_tick{k}', (0.3, 0.3, 0.7), T + Vector((math.sin(a) * 3.5, 6.4, 38 + math.cos(a) * 3.5)), hand, 0).rotation_euler = (0, -a, 0)
    text3d('d_tname', TOWN_NAME, T + Vector((0, 6.4, 30.5)), 1.5, flat('d_tnm', (0.98, 0.9, 0.6), 0.4))
    # lamp posts and benches
    lp = flat('d_lp', (0.08, 0.1, 0.1), 0.35); lglow = emis('d_lglow', (1.0, 0.88, 0.6), 3.0)
    for x in (-24, -12, 12, 24):
        cyl(f'd_lamp{x}', 0.3, 11, O + Vector((x, 2.5, 5.5)), lp); ellipsoid(f'd_lb{x}', (0.8, 0.8, 1.0), O + Vector((x, 2.5, 11.6)), lglow)
        solid(empty(f'd_lamp_s{x}', O + Vector((x, 2.5, 3))))
    bw = wood('d_bench', (0.6, 0.35, 0.15))
    for x in (-18, 18):
        box(f'd_bench{x}', (7, 2.0, 0.4), O + Vector((x, -6, 2.0)), bw, 0.05); box(f'd_benchb{x}', (7, 0.4, 2.0), O + Vector((x, -7, 3.2)), bw, 0.05)
        for sx in (-1, 1): box(f'd_bl{x}{sx}', (0.4, 2.0, 2.0), O + Vector((x + sx * 3, -6, 1.0)), lp, 0.02)
        solid(empty(f'd_bench_s{x}', O + Vector((x, -6, 1.5))))
    for (x, y, s) in [(-80, -40, 0.9), (82, -42, 0.9)]: inst(oak, ko, lo_, O.x + x, O.y + y, rng.uniform(0, 6.28), s)
    for i in range(18):
        col_, k_, l_ = firs[int(rng.integers(len(firs)))]
        inst(col_, k_, l_, O.x - 95 + i * 11, O.y - 75 + rng.uniform(-4, 4), rng.uniform(0, 6.28), rng.uniform(1.0, 1.4))

def outskirts(O):
    field = tex_mat('o_field', 'aerial_grass_rock', 10, hsv=(0.56, 1.7, 0.85), rough_add=0.2)
    exterior_ground('o', O, 320, 260, field)
    dirt = concrete('o_dirt', (0.55, 0.42, 0.28), 0.06, 5); box('o_road', (300, 12, 0.6), O + Vector((0, 6, -0.25)), dirt, 0)
    fw = wood('o_fence', (0.75, 0.6, 0.42))
    for i in range(-30, 31):
        box(f'o_post{i}', (0.5, 0.5, 3.6), O + Vector((i * 4, -2, 1.8)), fw, 0.04)
    for z in (1.4, 2.8): box(f'o_rail{z}', (240, 0.3, 0.4), O + Vector((0, -2, z)), fw, 0.03)
    # water tower
    W_ = O + Vector((-26, -40, 0)); steel = flat('o_steel', (0.7, 0.74, 0.8), 0.35); tank = flat('o_tank', (0.85, 0.88, 0.92), 0.75)
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = cyl(f'o_leg{sx}{sy}', 0.45, 30, W_ + Vector((sx * 6, sy * 6, 15)), steel); leg.rotation_euler = (sy * math.radians(-6), sx * math.radians(6), 0)
    for z in (10, 20): box(f'o_brace{z}', (12, 0.3, 0.3), W_ + Vector((0, 5.4, z)), steel, 0)
    cyl('o_tank', 10, 12, W_ + Vector((0, 0, 36)), tank, seg=48); cone('o_tankroof', 10.6, 0.8, 4.5, W_ + Vector((0, 0, 44.2)), tank, seg=48)
    cyl('o_ring', 10.2, 0.6, W_ + Vector((0, 0, 30.4)), steel, seg=48)
    text3d('o_name', TOWN_NAME, W_ + Vector((0, 10.25, 37)), 2.4, flat('o_namem', (0.12, 0.25, 0.65), 0.4), extrude=0.02)
    solid(empty('o_tower_s', W_ + Vector((0, 0, 3))))
    # red barn
    Bn = O + Vector((34, -46, 0)); red = paint('o_barn', (0.72, 0.12, 0.1), 0.04)
    box('o_barnb', (24, 18, 14), Bn + Vector((0, 0, 7)), red, 0.08)
    gable('o_barnr', 26, 20, 8, Bn + Vector((0, 0, 14)), flat('o_barnroof', (0.25, 0.22, 0.22), 0.7))
    box('o_barnd', (8, 0.4, 10), Bn + Vector((0, 9.1, 5)), red, 0.05)
    for d in (-1, 1): box(f'o_barnx{d}', (0.5, 0.5, 12.5), Bn + Vector((0, 9.4, 5)), trim, 0).rotation_euler = (0, d * math.radians(38), 0)
    solid(empty('o_barn_s', Bn + Vector((0, 0, 3))))
    for i in range(30):
        col_, k_, l_ = firs[int(rng.integers(len(firs)))]
        inst(col_, k_, l_, O.x - 150 + i * 10.5, O.y - 90 + rng.uniform(-6, 6), rng.uniform(0, 6.28), rng.uniform(1.0, 1.5))
    # entry sign
    box('o_sign', (14, 0.4, 5), O + Vector((22, 10, 5.5)), flat('o_signm', (0.15, 0.45, 0.25), 0.5), 0.1)
    text3d('o_signt', f'WELCOME TO\n{TOWN_NAME}', O + Vector((22, 10.25, 5.5)), 1.2, flat('o_signtm', (0.98, 0.98, 0.95), 0.5))
    for sx in (-1, 1): box(f'o_signp{sx}', (0.5, 0.5, 7), O + Vector((22 + sx * 5.5, 10, 3.5)), fw, 0.03)

_ORIGINS = {'kitchen': (1000, 0), 'living': (1400, 0), 'kids': (1800, 0), 'school': (2200, 0), 'hallway': (2600, 0),
            'classroom': (3000, 0), 'downtown': (3400, 0), 'outskirts': (3800, 0)}
_BUILD = {'kitchen': kitchen, 'living': living, 'kids': kids, 'school': school, 'hallway': hallway, 'classroom': classroom,
          'downtown': downtown, 'outskirts': outskirts}
_before = set(bpy.data.objects)
for _s in _SETS:
    SET[_s] = Vector((*_ORIGINS[_s], 0.0)); _BUILD[_s](SET[_s]); print('SET', _s, tuple(SET[_s]))
# collide checks every new mesh people could walk into: walls, furniture, buildings (not floors, rugs, ceilings, sky, text)
_SKIP = ('floor', 'ceil', 'ground', 'road', 'slab', 'rug', '_sky', 'lamp', 'skx', 'sky', 'tick', 'mag', 'note', 'frline')
SET_SOLIDS[:] = [o for o in bpy.data.objects if o not in _before and o.type == 'MESH' and not any(k in o.name for k in _SKIP)]


# ---------------- the rule on screen: tags over heads, signs (brandbook section 7) ----------------
def head_tag(c, text, rgb=(1.0, 1.0, 1.0), bg=(0.07, 0.07, 0.09), size=0.55, up=2.4, name=None):
    """A label that floats over a character's head and always faces the camera (a counter, a name, a score).
    Returns the text object: change it per frame with head_tag_set(obj, '...')."""
    nm = name or f'tag_{c.name}_{len(SET_TAGS)}'
    e = empty(nm, (0, 0, HH / 2 + up), c.neck)
    con = e.constraints.new('COPY_ROTATION'); con.target = cam
    m = emis(nm + '_m', rgb, 1.4); pm = emis(nm + '_pm', bg, 0.3)
    t = text3d(nm + '_t', text, (0, 0, 0.06), size, m, rot=(0, 0, 0), extrude=0.0, parent=e)
    w0 = max(1.2, 0.62 * size * len(text) + 0.6)
    plate = box(nm + '_plate', (w0, size * 1.45, 0.08), (0, 0, 0), pm, 0.04, e)
    SET_TAGS.append((t, plate, size, w0)); return t

def head_tag_set(t, text):
    if t.data.body != text:
        t.data.body = text
        for tt, plate, size, w0 in SET_TAGS:
            if tt is t: plate.scale.x = max(1.2, 0.62 * size * len(text) + 0.6) / w0

def sign(name, text, loc, w, h, board_rgb=(0.97, 0.95, 0.88), ink=(0.85, 0.1, 0.1), yaw=0.0, post=True, size=None):
    """A standing sign (or a wall notice with post=False) with big text: the rule written in the world."""
    e = empty(name, loc); e.rotation_euler = (0, 0, yaw)
    box(name + '_board', (w, 0.3, h), (0, 0, 0), flat(name + '_bm', board_rgb, 0.6), 0.06, e)
    text3d(name + '_t', text, (0, 0.2, 0), size or min(h * 0.32, w / max(4, max(len(l) for l in text.split(chr(10)))) * 1.6), flat(name + '_tm', ink, 0.5), parent=e)
    if post:
        for sx in (-1, 1): box(name + f'_post{sx}', (0.35, 0.35, loc[2] + h / 2), (sx * (w / 2 - 0.4), -0.1, -(loc[2] + h / 2) / 2 - h / 2 + 0.1), flat(name + '_pm', (0.45, 0.3, 0.15), 0.6), 0.03, e)
    return e

SET_TAGS = []

# ---------------- battery over the head (a rule device: fill + percent, green/yellow/red) ----------------
BATS = {}
def _bat_build(c):
    nm = f'bat_{c.name}'; e = empty(nm, (0, 0, -500)); con = e.constraints.new('COPY_ROTATION'); con.target = cam
    dark = emis(nm + '_dk', (0.04, 0.04, 0.05), 0.2); fillm = emis(nm + '_fill', (0.02, 0.75, 0.08), 1.1); white = emis(nm + '_w', (1, 1, 1), 1.6)
    box(nm + '_case', (1.9, 0.95, 0.1), (0, 0, 0), dark, 0.12, e)
    box(nm + '_nub', (0.16, 0.42, 0.1), (1.03, 0, 0), dark, 0.03, e)
    fill = box(nm + '_bar', (1.7, 0.75, 0.1), (0, 0, 0.04), fillm, 0.06, e)
    txt = text3d(nm + '_t', '100%', (-0.05, -0.02, 0.13), 0.5, white, rot=(0, 0, 0), extrude=0.0, parent=e)
    for o in (e, fill, txt): o.hide_select = True
    BATS[c.name] = (e, fill, fillm, txt); return BATS[c.name]

def bats_off():
    """Call first in every shot: hides every battery (shown again by bat())."""
    for e, *_ in BATS.values(): e.location = (0, 0, -500)

def bat(c, pct, up=0.75, flicker=0.0, t=0.0, size=0.72, dx=0.0):
    """Show c's battery at pct (0-100, floats ok: animate it) floating over the head; colour follows the level."""
    e, fill, fm, txt = BATS.get(c.name) or _bat_build(c)
    bpy.context.view_layer.update(); s = c.root.scale.x
    e.location = c.head.matrix_world.translation + Vector((dx, 0, (HH / 2 + up) * s))
    e.scale = (max(0.5, s) * size,) * 3
    p = max(0.0, min(100.0, pct)); k = p / 100.0
    fill.scale.x = max(0.02, k); fill.location.x = -0.85 * (1 - max(0.02, k))
    col = (0.02, 0.75, 0.08) if p > 50 else ((1.0, 0.62, 0.0) if p > 19 else (1.0, 0.03, 0.02))
    fm.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (*col, 1)
    fm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*col, 1)
    on = 1.0 if flicker <= 0 else (1.0 if math.sin(t * 40) > -0.2 else 0.15)
    fm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.1 * on
    s_ = f'{int(round(p))}%'
    if txt.data.body != s_: txt.data.body = s_
