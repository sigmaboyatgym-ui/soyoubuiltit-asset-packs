# Realistic (PS1) VFX pack: faceted emissive meshes with baked keyframes (explosion, fire, smoke, muzzle, sparks, debris, decals, alarm).
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
import v2lib
reset(); PACK = 'real_fx'
v2lib.EXPORT_ANIMS = True

fire_t = T('FX_Fire', 'v4_fire', 0.5, emit=4.0)
fire2_t = T('FX_Fire2', 'v4_fire2', 0.5, emit=3.5)
smoke_t = T('FX_Smoke', 'v4_smoke', 0.6, emit=0.15)
dust_t = T('FX_Dust', 'v4_dust', 0.6, emit=0.08)
deb_t = T('FX_Deb', 'v4_debris', 0.4)
glass_t = T('FX_Glass', 'v4_glass_shard', 0.3)
# extra emissive colours (matte-ish, no gloss)
ember = emit_mat('FX_Ember', (1.0, 0.35, 0.05), 3.5)
flash = emit_mat('FX_Flash', (1.0, 0.75, 0.25), 4.0)
spark_m = emit_mat('FX_Spark', (1.0, 0.7, 0.2), 5.0)
red_e = emit_mat('FX_Red', (0.85, 0.04, 0.02), 3.0)
orange = emit_mat('FX_Orange', (1.0, 0.3, 0.04), 3.0)
white_e = emit_mat('FX_White', (1.0, 0.85, 0.45), 3.5)

def key_scale(o, keys):
    """keys: [(frame, scale_xyz or float)]"""
    for f, s in keys:
        o.scale = (s, s, s) if isinstance(s, (int, float)) else s
        o.keyframe_insert('scale', frame=f)
        o.keyframe_insert('location', frame=f)
    if o.animation_data and o.animation_data.action:
        for fc in o.animation_data.action.fcurves:
            for k in fc.keyframe_points: k.interpolation = 'BEZIER'

def key_loc(o, keys):
    for f, loc in keys:
        o.location = loc; o.keyframe_insert('location', frame=f)
    if o.animation_data and o.animation_data.action:
        for fc in o.animation_data.action.fcurves:
            if 'location' in fc.data_path:
                for k in fc.keyframe_points: k.interpolation = 'BEZIER'

def key_emit(mat, keys, cycle=False, interp='BEZIER'):
    b = mat.node_tree.nodes['Principled BSDF']; inp = b.inputs['Emission Strength']
    for f, v in keys:
        inp.default_value = v; inp.keyframe_insert('default_value', frame=f)
    if mat.animation_data and mat.animation_data.action:
        for fc in mat.animation_data.action.fcurves:
            for k in fc.keyframe_points: k.interpolation = interp
            if cycle:
                m = fc.modifiers.new(type='CYCLES'); m.mode_after = 'REPEAT'; m.mode_before = 'REPEAT'

def cycle_obj(o, period):
    if o.animation_data and o.animation_data.action:
        for fc in o.animation_data.action.fcurves:
            if any(m.type == 'CYCLES' for m in fc.modifiers): continue
            m = fc.modifiers.new(type='CYCLES'); m.mode_after = 'REPEAT'; m.mode_before = 'REPEAT'

def hide_after(o, frame):
    o.hide_render = False; o.hide_viewport = False
    o.keyframe_insert('hide_render', frame=1); o.keyframe_insert('hide_viewport', frame=1)
    o.keyframe_insert('hide_render', frame=frame); o.keyframe_insert('hide_viewport', frame=frame)
    o.hide_render = True; o.hide_viewport = True
    o.keyframe_insert('hide_render', frame=frame + 1); o.keyframe_insert('hide_viewport', frame=frame + 1)

# ---------------- Explosion (one-shot, frames 1-28) ----------------
rr = random.Random(1)
parts = []; core = ico(0.15, (0, 0, 0.2), ember, 0)
key_scale(core, [(1, 0.15), (3, 1.6), (8, 2.4), (16, 1.2), (26, 0.2)])
key_emit(ember, [(1, 4), (4, 5), (12, 2.5), (26, 0)])
hide_after(core, 26); parts.append(core)
# fireball shells
for i in range(8):
    a = 2 * math.pi * i / 8; z = 0.15 + (i % 3) * 0.12
    m = emit_mat(f'FX_Ball{i}', (1.0, 0.35 - i * 0.03, 0.04), 3.0)
    o = ico(rr.uniform(0.18, 0.32), (math.cos(a) * 0.05, math.sin(a) * 0.05, z), m, 0,
            scale=(1, 1, rr.uniform(0.7, 1.1)))
    d = Vector((math.cos(a) * rr.uniform(0.4, 0.9), math.sin(a) * rr.uniform(0.4, 0.9), rr.uniform(0.3, 0.8)))
    o.location = Vector(o.location); o.keyframe_insert('location', frame=1); o.scale = (0.1, 0.1, 0.1); o.keyframe_insert('scale', frame=1)
    o.location = Vector(o.location) + d * 0.4; o.scale = (1, 1, 1); o.keyframe_insert('location', frame=5); o.keyframe_insert('scale', frame=5)
    o.location = Vector(o.location) + d * 0.7; o.scale = (1.4, 1.4, 1.3); o.keyframe_insert('location', frame=12); o.keyframe_insert('scale', frame=12)
    o.location = Vector(o.location) + d * 0.3 + Vector((0, 0, 0.3)); o.scale = (0.2, 0.2, 0.2); o.keyframe_insert('location', frame=24); o.keyframe_insert('scale', frame=24)
    key_emit(m, [(1, 8), (6, 6), (24, 0)]); hide_after(o, 24); parts.append(o)
# smoke puffs after the flash
for i in range(6):
    a = 2 * math.pi * i / 6 + 0.3
    o = ico(0.28, (math.cos(a) * 0.2, math.sin(a) * 0.2, 0.25), smoke_t, 1, scale=(1, 1, 0.8))
    o.scale = (0.1, 0.1, 0.1); o.keyframe_insert('scale', frame=4); o.keyframe_insert('location', frame=4)
    o.location = Vector((math.cos(a) * 0.55, math.sin(a) * 0.55, 0.55 + i * 0.08)); o.scale = (1.6, 1.6, 1.4)
    o.keyframe_insert('scale', frame=14); o.keyframe_insert('location', frame=14)
    o.location = Vector((math.cos(a) * 0.7, math.sin(a) * 0.7, 1.1)); o.scale = (2.2, 2.2, 1.8)
    o.keyframe_insert('scale', frame=28); o.keyframe_insert('location', frame=28)
    hide_after(o, 28); parts.append(o)
# parent empty at the base
root = bpy.data.objects.new('Explosion', None); bpy.context.scene.collection.objects.link(root)
root.empty_display_type = 'SPHERE'; root.empty_display_size = 0.15
for o in parts:
    mw = o.matrix_world.copy(); o.parent = root; o.matrix_world = mw
register('Explosion', root, 'fx',
         'one-shot explosion, frames 1-28: growing faceted fireball + rising smoke. Place the empty at the blast centre (or on the floor). V.fx_play(fx, start=N) shifts the keys. After frame 28 the meshes hide')

# ---------------- Smoke plume (loop 48f) ----------------
parts = []
for i in range(7):
    o = ico(0.22 + i * 0.04, (0.02 * (i % 3 - 1), 0, 0.15 + i * 0.28), smoke_t, 1, scale=(1 + i * 0.15, 1 + i * 0.15, 0.8))
    z0 = 0.15 + i * 0.28
    for f, off in ((1, 0.0), (24, 0.35), (48, 0.7)):
        o.location = (0.05 * math.sin(i + off * 3), 0.04 * math.cos(i + off * 2), z0 + off)
        sc = 0.8 + 0.15 * i + 0.25 * off
        o.scale = (sc, sc, sc * 0.85); o.keyframe_insert('location', frame=f); o.keyframe_insert('scale', frame=f)
    # wrap: at 48 go to where frame 1 + 0.7 would be, then cycles back — better: animate 1..48 and jump visually by overlapping
    cycle_obj(o, 48); parts.append(o)
root = bpy.data.objects.new('Smoke_Plume', None); bpy.context.scene.collection.objects.link(root)
root.empty_display_type = 'PLAIN_AXES'; root.empty_display_size = 0.2
for o in parts:
    mw = o.matrix_world.copy(); o.parent = root; o.matrix_world = mw
register('Smoke_Plume', root, 'fx', 'looping 48-frame smoke plume, ~2 m tall, rises along +Z. Place the empty on the floor or on a source')

# ---------------- Fire (loop 24f flicker) ----------------
parts = []
# unique emit mats so we can flicker independently
flames = []
for i, (r, z, s, col) in enumerate((
    (0.16, 0.18, 1.0, (1.0, 0.7, 0.2)), (0.12, 0.32, 0.85, (1.0, 0.45, 0.08)),
    (0.09, 0.46, 0.65, (1.0, 0.85, 0.4)), (0.11, 0.22, 0.7, (1.0, 0.35, 0.05)),
    (0.08, 0.38, 0.55, (1.0, 0.55, 0.15))
)):
    m = emit_mat(f'FX_Flame{i}', col, 2.8)
    o = ico(r, ((i - 2) * 0.05, (i % 2 - 0.5) * 0.04, z), m, 0, scale=(1, 1, 1.4 * s))
    # flicker scale
    for f, k in ((1, 1.0), (5, 1.15), (9, 0.85), (14, 1.2), (19, 0.9), (24, 1.0)):
        sc = k * s; o.scale = (sc * (0.9 + 0.1 * (i % 2)), sc, sc * 1.5); o.keyframe_insert('scale', frame=f)
    key_emit(m, [(1, 5 + i), (6, 8), (11, 4), (16, 9), (21, 5), (24, 5 + i)], cycle=True)
    cycle_obj(o, 24); parts.append(o)
# ember base
base = ico(0.18, (0, 0, 0.06), fire_t, 0, scale=(1.2, 1.2, 0.5)); parts.append(base)
root = bpy.data.objects.new('Fire', None); bpy.context.scene.collection.objects.link(root)
root.empty_display_type = 'PLAIN_AXES'; root.empty_display_size = 0.15
for o in parts:
    mw = o.matrix_world.copy(); o.parent = root; o.matrix_world = mw
register('Fire', root, 'fx', 'looping 24-frame campfire / burn (faceted emissive flames). Place the empty on the floor. Add a point light if you want the scene to be lit by it')

# ---------------- Muzzle flash (one-shot, frames 1-5) ----------------
parts = []
# disc + cone along -Y (gun barrel direction)
disc = cyl(0.09, 0.01, (0, -0.02, 0), (R(90), 0, 0), flash, 8)
cone = cyl(0.05, 0.16, (0, -0.1, 0), (R(90), 0, 0), white_e, 7, r2=0.01)
star = ico(0.07, (0, 0, 0), flash, 0)
for o, s1, s2 in ((disc, 0.2, 1.3), (cone, 0.2, 1.0), (star, 0.3, 1.4)):
    o.scale = (0.01, 0.01, 0.01); o.keyframe_insert('scale', frame=1)
    o.scale = (s1, s1, s1); o.keyframe_insert('scale', frame=2)
    o.scale = (s2, s2, s2); o.keyframe_insert('scale', frame=3)
    o.scale = (0.01, 0.01, 0.01); o.keyframe_insert('scale', frame=5)
    hide_after(o, 5); parts.append(o)
key_emit(flash, [(1, 5), (3, 3.5), (5, 0)])
root = bpy.data.objects.new('Muzzle_Flash', None); bpy.context.scene.collection.objects.link(root)
root.empty_display_type = 'SPHERE'; root.empty_display_size = 0.04
for o in parts:
    mw = o.matrix_world.copy(); o.parent = root; o.matrix_world = mw
register('Muzzle_Flash', root, 'fx',
         '3-frame muzzle flash, one-shot (hidden after frame 5). Place the empty at the barrel tip, -Y along the barrel. V.fx_play(fx, start=shot_frame). V.attach can also parent it to a gun')

# ---------------- Sparks (one-shot, frames 1-16) ----------------
parts = []
rr = random.Random(2)
for i in range(14):
    a = 2 * math.pi * i / 14; el = rr.uniform(0.2, 1.2)
    d = Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el) + 0.2)) * rr.uniform(0.4, 1.1)
    o = cube((0.02, 0.02, 0.05), (0, 0, 0.02), m=spark_m, bevel=0.002)
    o.location = (0, 0, 0.02); o.scale = (1, 1, 1); o.keyframe_insert('location', frame=1); o.keyframe_insert('scale', frame=1)
    o.location = d * 0.5; o.rotation_euler = (rr.uniform(0, 2), 0, a); o.keyframe_insert('location', frame=5); o.keyframe_insert('rotation_euler', frame=5)
    o.location = d * Vector((1, 1, 0.4)) + Vector((0, 0, -0.1)); o.scale = (0.3, 0.3, 0.3)
    o.keyframe_insert('location', frame=14); o.keyframe_insert('scale', frame=14)
    hide_after(o, 15); parts.append(o)
root = bpy.data.objects.new('Sparks', None); bpy.context.scene.collection.objects.link(root)
root.empty_display_type = 'SPHERE'; root.empty_display_size = 0.05
for o in parts:
    mw = o.matrix_world.copy(); o.parent = root; o.matrix_world = mw
register('Sparks', root, 'fx', 'one-shot spark burst, frames 1-15, sprays upward from the empty')

# ---------------- Debris chunks (baked burst + physics-ready) ----------------
parts = []
rr = random.Random(3)
for i in range(10):
    a = 2 * math.pi * i / 10
    sz = rr.uniform(0.06, 0.16)
    o = ico(sz, (math.cos(a) * 0.05, math.sin(a) * 0.05, sz), deb_t, 0,
            scale=(1, rr.uniform(0.6, 1.2), rr.uniform(0.5, 1.0)), rot=(rr.uniform(0, 3), 0, rr.uniform(0, 3)))
    d = Vector((math.cos(a) * rr.uniform(0.5, 1.2), math.sin(a) * rr.uniform(0.5, 1.2), rr.uniform(0.4, 1.0)))
    o.location = Vector((math.cos(a) * 0.05, math.sin(a) * 0.05, sz))
    o.keyframe_insert('location', frame=1); o.keyframe_insert('rotation_euler', frame=1)
    o.location = o.location + d; o.rotation_euler[0] += 1.2; o.rotation_euler[2] += 0.8
    o.keyframe_insert('location', frame=10); o.keyframe_insert('rotation_euler', frame=10)
    # land
    land = Vector((o.location.x * 1.15, o.location.y * 1.15, sz * 0.6))
    o.location = land; o.keyframe_insert('location', frame=20)
    parts.append(o)
root = bpy.data.objects.new('Debris_Chunks', None); bpy.context.scene.collection.objects.link(root)
root.empty_display_type = 'PLAIN_AXES'; root.empty_display_size = 0.2
for o in parts:
    o['fx_chunk'] = 1
    mw = o.matrix_world.copy(); o.parent = root; o.matrix_world = mw
register('Debris_Chunks', root, 'fx',
         '10 faceted concrete chunks with a baked 20-frame burst (they land on z~0). For a real rigid-body burst call V.debris_physics(fx, start=N) which clears the keys and simulates from that frame')

# ---------------- Dust cloud (one-shot 1-30) ----------------
parts = []
rr = random.Random(4)
for i in range(6):
    a = 2 * math.pi * i / 6
    o = ico(0.35, (math.cos(a) * 0.1, math.sin(a) * 0.1, 0.15), dust_t, 1, scale=(1.4, 1.4, 0.7))
    o.scale = (0.2, 0.2, 0.15); o.keyframe_insert('scale', frame=1); o.keyframe_insert('location', frame=1)
    o.location = Vector((math.cos(a) * 0.5, math.sin(a) * 0.5, 0.25)); o.scale = (1.6, 1.6, 0.8)
    o.keyframe_insert('scale', frame=10); o.keyframe_insert('location', frame=10)
    o.location = Vector((math.cos(a) * 0.8, math.sin(a) * 0.8, 0.35)); o.scale = (2.2, 2.2, 0.9)
    o.keyframe_insert('scale', frame=28); o.keyframe_insert('location', frame=28)
    hide_after(o, 30); parts.append(o)
root = bpy.data.objects.new('Dust_Cloud', None); bpy.context.scene.collection.objects.link(root)
root.empty_display_type = 'PLAIN_AXES'; root.empty_display_size = 0.2
for o in parts:
    mw = o.matrix_world.copy(); o.parent = root; o.matrix_world = mw
register('Dust_Cloud', root, 'fx', 'one-shot low dust / debris cloud, frames 1-30, spreads along the floor from the empty')

# ---------------- Glass shards (static scatter + a small baked burst child set) ----------------
parts = []; rr = random.Random(5)
for i in range(12):
    a = rr.uniform(0, 6.28); r = rr.uniform(0.05, 0.45)
    w, h = rr.uniform(0.04, 0.14), rr.uniform(0.05, 0.16)
    o = poly([Vector((-w/2, 0, 0)), Vector((w/2, 0, 0)), Vector((rr.uniform(-w/3, w/3), 0, h))],
             [(0, 1, 2)], glass_mat('FX_Shard', (0.7, 0.8, 0.82), 0.45), solidify=0.004)
    o.location = (math.cos(a) * r, math.sin(a) * r, 0.005)
    o.rotation_euler = (R(rr.uniform(-20, 20)), 0, a + rr.uniform(-1, 1))
    parts.append(o)
root = join(parts, 'Glass_Shards', origin='base')
# join() already registered? No, join doesn't register. simple would. Use register after join.
# wait I used join not simple - need register
register('Glass_Shards', root, 'prop',
         'static scatter of 12 broken glass shards on the floor, ~1 m across. Origin at the base centre. Also usable as physics pieces (separate shard meshes are joined — use Debris_Chunks + this as dressing)')

# ---------------- Decals ----------------
def decal(name, tex, w, h, note):
    m = tmat(name, tex, 1, alpha=True, interp='Closest')
    o = plane(w, h, loc=(0, 0, 0.001), rot=(0, 0, 0), m=m)  # lies on the floor, facing +Z
    # also useful on walls: rotate 90 deg so it faces -Y
    return simple(name, [o], 'decor', note)

decal('Bullet_Hole', 'v4_decal_bullet', 0.18, 0.18,
      'bullet-hole decal, 18 cm. Default lies on the floor (faces +Z). For a wall: rotate 90° around X so it faces -Y, and sit it 2 mm off the surface')
decal('Scorch_Mark', 'v4_decal_scorch', 0.8, 0.8,
      'scorch / blast-mark decal, 80 cm. Default lies on the floor (faces +Z). For a wall: rotate 90° around X')

# ---------------- Alarm light (looping 48f rotation) ----------------
parts = []
# base / housing
parts.append(cyl(0.08, 0.04, (0, 0, 0.14), m=mat('FX_AlarmBase', (0.15, 0.15, 0.16)), seg=10))
# red dome
dome = ball(0.09, (0, 0, 0.08), red_e, 10, 6, half=True)
# half=True is the top half? Need to check - if it's +Z hemisphere, rotate or place so dome is below the mount (hanging) or above (standing).
# Place as a ceiling-mount: origin at the mount, dome hanging down. Currently I put base at z=0.14 and dome at 0.08, so it's a floor/shelf unit standing up. Good. Also usable under a ceiling if placed at ceiling and rotated 180.
parts.append(dome)
# rotating beam: a thin red wedge / cone spinning around Z
beam = cyl(0.12, 0.02, (0.16, 0, 0.08), (0, R(90), 0), emit_mat('FX_Beam', (0.95, 0.08, 0.04), 2.5), 8, r2=0.015, scale=(1, 0.25, 1))
# keyframe Z rotation 0-360 over 48 frames
beam.rotation_euler = (0, 0, 0); beam.keyframe_insert('rotation_euler', frame=1)
beam.rotation_euler = (0, 0, R(360)); beam.keyframe_insert('rotation_euler', frame=49)
if beam.animation_data and beam.animation_data.action:
    for fc in beam.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation = 'LINEAR'
        m = fc.modifiers.new(type='CYCLES'); m.mode_after = 'REPEAT'; m.mode_before = 'REPEAT'
parts.append(beam)
# pulsing emit on the dome
key_emit(red_e, [(1, 8), (12, 3), (24, 8), (36, 3), (48, 8)], cycle=True)
root = join(parts, 'Alarm_Light', origin='base')
register('Alarm_Light', root, 'fx',
         'rotating red alarm light, looping 48-frame spin + pulse. Origin at the base, 16 cm tall. Sit it on a wall bracket or a ceiling (rotate 180). Add a red point light if you want the room to strobe')

# preview items: show explosion mid-burst, fire lit, etc.
def fx_item(label, top, frame, view=(0.7, -1, 0.4)):
    def prep(fr=frame):
        bpy.context.scene.frame_set(fr)
    def post():
        bpy.context.scene.frame_set(1)
    return dict(label=label, tops=[top], prep=prep, post=post, view=view)

A = {n: t for n, t, c, nt in ASSETS}
items = [
    fx_item('Explosion (f8)', A['Explosion'], 8, (1.0, -1.0, 0.5)),
    fx_item('Smoke_Plume (f24)', A['Smoke_Plume'], 24, (0.8, -1, 0.4)),
    fx_item('Fire (f6)', A['Fire'], 6, (0.5, -1, 0.35)),
    fx_item('Muzzle_Flash (f3)', A['Muzzle_Flash'], 3, (0.3, -1, 0.15)),
    fx_item('Sparks (f6)', A['Sparks'], 6, (0.7, -1, 0.4)),
    fx_item('Debris_Chunks (f16)', A['Debris_Chunks'], 16, (1.0, -1, 0.4)),
    fx_item('Dust_Cloud (f12)', A['Dust_Cloud'], 12, (1.0, -1, 0.35)),
    dict(label='Glass_Shards', tops=[A['Glass_Shards']], view=(0.6, -1, 0.5)),
    dict(label='Bullet_Hole', tops=[A['Bullet_Hole']], view=(0.2, -1, 0.8)),
    dict(label='Scorch_Mark', tops=[A['Scorch_Mark']], view=(0.3, -1, 0.8)),
    fx_item('Alarm_Light (f16)', A['Alarm_Light'], 16, (0.4, -1, 0.3)),
]

# patch save_export to allow animations (v2lib.EXPORT_ANIMS)
_orig = v2lib.save_export
def _save(pack, per_asset=True):
    # temporarily turn animations on for this pack's glb
    src = open(v2lib.__file__).read() if False else None
    d = f'{ROOT}/{pack}'; os.makedirs(d + '/glb', exist_ok=True)
    meta = v2lib.dims_table()
    for o in list(D.objects):
        if o.name.startswith('TILE') or o.name.startswith('TileCam'): D.objects.remove(o)
    bpy.ops.wm.save_as_mainfile(filepath=f'{d}/{pack}.blend', compress=True)
    kw = dict(export_format='GLB', export_apply=False, export_yup=True, export_skins=True, export_morph=True,
              export_lights=False, export_cameras=False, export_animations=True, export_extras=True)
    bpy.ops.export_scene.gltf(filepath=f'{d}/{pack}.glb', use_selection=False, **kw)
    if per_asset:
        for name, top, cat, note in v2lib.ASSETS:
            for o in bpy.context.scene.objects: o.select_set(False)
            home = top.location.copy(); top.location = (0, 0, 0)
            for o in v2lib.hier(top): o.select_set(True)
            bpy.context.view_layer.objects.active = top
            try: bpy.ops.export_scene.gltf(filepath=f'{d}/glb/{name}.glb', use_selection=True, **kw)
            except Exception as e: print('GLB FAIL', name, e)
            top.location = home
    json.dump(meta, open(f'{d}/assets.json', 'w'), indent=1)
v2lib.save_export = _save

finish_pack(PACK, items, 'Realistic low-poly: FX',
            'Faceted PS1 VFX: Explosion (28-frame fireball + smoke, then hides), looping Smoke_Plume and Fire, a 3-frame Muzzle_Flash, Sparks, Dust_Cloud, baked Debris_Chunks (or V.debris_physics for a rigid-body burst), a Glass_Shards scatter, Bullet_Hole and Scorch_Mark decals, and a rotating red Alarm_Light. All effects are low-poly emissive meshes with baked keyframes starting at frame 1. Shift them with V.fx_play(top, start=N). The .glb files include the animations. Fictional, cartoon/video-game style — no gore.',
            usage=["ex = V.append_asset('real_fx', 'Explosion', (0, 0, 0)); V.fx_play(ex, start=40)",
                   "V.append_asset('real_fx', 'Fire', (1, 0, 0))          # already loops",
                   "flash = V.append_asset('real_fx', 'Muzzle_Flash', (0, 0, 0)); V.fx_play(flash, start=12)",
                   "deb = V.append_asset('real_fx', 'Debris_Chunks', (0, 0, 0)); V.debris_physics(deb, start=40)"],
            cols=6)
