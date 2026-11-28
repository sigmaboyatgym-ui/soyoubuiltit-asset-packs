# Realistic (PS1) VFX pack: layered fire (hot core / orange / dark smoke), not pastel blobs.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
import v2lib
from v2lib import _M, _matte, D, TEX
reset(); PACK = 'real_fx'
v2lib.EXPORT_ANIMS = True

# darker tile backdrop so emissive fire stays orange under AgX
_prev_tile = v2lib._tile_setup
def _fx_tiles(res, toon_style=False):
    _prev_tile(res, toon_style)
    w = bpy.context.scene.world
    if w and w.use_nodes:
        w.node_tree.nodes['Background'].inputs[0].default_value = (0.06, 0.06, 0.07, 1)
        w.node_tree.nodes['Background'].inputs[1].default_value = 0.22
    sun, fill = D.objects.get('TILE_Sun'), D.objects.get('TILE_Fill')
    if sun: sun.data.energy = 0.28
    if fill: fill.data.energy = 0.10
v2lib._tile_setup = _fx_tiles

def emit_tex(name, tex, strength=2.0):
    key = 'RP_' + name
    if key in _M: return _M[key]
    img = D.images.get(tex + '.png') or D.images.load(f'{TEX}/{tex}.png'); img.pack()
    m = D.materials.new(key); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = img; t.interpolation = 'Closest'; t.location = (-400, 200)
    b.inputs['Base Color'].default_value = (0, 0, 0, 1)
    nt.links.new(t.outputs['Color'], b.inputs['Emission Color'])
    b.inputs['Emission Strength'].default_value = strength
    if 'Alpha' in t.outputs:
        nt.links.new(t.outputs['Alpha'], b.inputs['Alpha'])
        try: m.surface_render_method = 'DITHERED'
        except Exception: pass
    _matte(b, 1.0); _M[key] = m; return m

smoke_t = T('FX_Smoke', 'v4_smoke', 0.6, emit=0.08)
dust_t = T('FX_Dust', 'v4_dust', 0.6, emit=0.05)
deb_t = T('FX_Deb', 'v4_debris', 0.4)
glass_t = T('FX_Glass', 'v4_glass_shard', 0.3)
# emission-only colours (black base) — strengths chosen to stay orange/yellow under AgX
core_e = pure_emit('FX_Core', (1.0, 0.78, 0.28), 3.2)
mid_e  = pure_emit('FX_Mid',  (1.0, 0.32, 0.04), 2.4)
out_e  = pure_emit('FX_Out',  (0.55, 0.07, 0.015), 1.6)
spark_m = pure_emit('FX_Spark', (1.0, 0.7, 0.22), 3.5)
red_e = pure_emit('FX_Red', (0.85, 0.04, 0.02), 2.4)
flash = pure_emit('FX_Flash', (1.0, 0.7, 0.22), 3.0)
white_e = pure_emit('FX_White', (1.0, 0.8, 0.35), 2.4)
ember_tex = T('FX_EmberTex', 'v4_fire', 0.4, emit=0.8)

def key_scale(o, keys):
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

def parent_root(name, parts, measure=None, disp='PLAIN_AXES', size=0.15):
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
    root.empty_display_type = disp; root.empty_display_size = size
    for o in parts:
        mw = o.matrix_world.copy(); o.parent = root; o.matrix_world = mw
    if measure: root['lp_measure_frame'] = measure
    return root

# ---------------- Explosion (one-shot, frames 1-28) ----------------
# Layered shells: hot yellow core, orange mid, dark-red outer, then dark smoke. Not a pile of pastel icos.
rr = random.Random(1)
parts = []
core = ico(0.11, (0, 0, 0.28), core_e, 1, scale=(1, 1, 1.05))
key_scale(core, [(1, 0.2), (3, 1.2), (7, 1.45), (14, 0.7), (24, 0.05)])
key_emit(core_e, [(1, 3.6), (4, 4.2), (10, 2.2), (24, 0)])
hide_after(core, 24); parts.append(core)

mid = ico(0.18, (0, 0, 0.30), mid_e, 1, scale=(1.15, 0.95, 0.9))
key_scale(mid, [(1, 0.15), (4, 1.15), (8, 1.45), (16, 1.0), (26, 0.1)])
m_mid = mid_e  # unique-ish; shared ok, keys describe the mid burst
key_emit(mid_e, [(1, 2.6), (6, 2.8), (16, 1.2), (26, 0)])
hide_after(mid, 26); parts.append(mid)

outer = ico(0.24, (0, 0, 0.32), out_e, 1, scale=(1.2, 1.05, 0.85))
key_scale(outer, [(1, 0.12), (5, 1.15), (10, 1.55), (18, 1.25), (28, 0.2)])
# unique mat so emit keys don't fight the mid
out2 = pure_emit('FX_Out2', (0.45, 0.05, 0.01), 1.4)
# reassign by replacing material — easier to give outer its own mat at creation; redo:
# (outer already has out_e; give it a dedicated mat)
outer.data.materials[0] = out2
key_emit(out2, [(1, 1.6), (8, 2.0), (18, 0.8), (28, 0)])
hide_after(outer, 28); parts.append(outer)

# a few irregular orange licks that expand then fade (stay in the shell, not a marshmallow scatter)
for i in range(5):
    a = 2 * math.pi * i / 5 + 0.2
    col = (1.0, 0.28 - i * 0.03, 0.04)
    m = pure_emit(f'FX_Lick{i}', col, 2.2)
    o = ico(0.10, (math.cos(a) * 0.08, math.sin(a) * 0.08, 0.28 + (i % 2) * 0.06), m, 0,
            scale=(1.0, 0.7, 1.3))
    d = Vector((math.cos(a) * 0.22, math.sin(a) * 0.22, 0.18 + 0.08 * (i % 3)))
    o.scale = (0.15, 0.15, 0.15); o.keyframe_insert('scale', frame=1); o.keyframe_insert('location', frame=1)
    o.location = Vector(o.location) + d * 0.5; o.scale = (1.1, 0.8, 1.4)
    o.keyframe_insert('location', frame=6); o.keyframe_insert('scale', frame=6)
    o.location = Vector(o.location) + d * 0.4 + Vector((0, 0, 0.1)); o.scale = (0.7, 0.5, 1.0)
    o.keyframe_insert('location', frame=14); o.keyframe_insert('scale', frame=14)
    o.scale = (0.1, 0.1, 0.1); o.keyframe_insert('scale', frame=24)
    key_emit(m, [(1, 2.6), (6, 2.4), (24, 0)]); hide_after(o, 24); parts.append(o)

# dark smoke after the flash
for i in range(5):
    a = 2 * math.pi * i / 5 + 0.4
    o = ico(0.24, (math.cos(a) * 0.12, math.sin(a) * 0.12, 0.35), smoke_t, 1, scale=(1, 1, 0.85))
    o.scale = (0.15, 0.15, 0.15); o.keyframe_insert('scale', frame=6); o.keyframe_insert('location', frame=6)
    o.location = Vector((math.cos(a) * 0.4, math.sin(a) * 0.4, 0.7 + i * 0.06)); o.scale = (1.5, 1.5, 1.3)
    o.keyframe_insert('scale', frame=16); o.keyframe_insert('location', frame=16)
    o.location = Vector((math.cos(a) * 0.55, math.sin(a) * 0.55, 1.25)); o.scale = (2.1, 2.1, 1.7)
    o.keyframe_insert('scale', frame=28); o.keyframe_insert('location', frame=28)
    hide_after(o, 28); parts.append(o)

# crunchy fire cards through the mid fireball (smaller, several angles so they don't slash flat)
for i, (tex, rx, rz) in enumerate((('v4_fire_card', 75, 20), ('v4_fire_card2', 105, -55), ('v4_fire_card3', 90, 110))):
    m = emit_tex(f'FX_ExCard{i}', tex, 2.4)
    o = plane(0.38, 0.48, loc=(0.02 * (i - 1), 0.02 * (i % 2), 0.34), rot=(R(rx), R(12 * (i - 1)), R(rz)), m=m)
    key_scale(o, [(1, 0.1), (4, 1.05), (8, 1.2), (18, 0.8), (26, 0.05)])
    key_emit(m, [(1, 2.6), (6, 2.8), (18, 0.8), (26, 0)])
    hide_after(o, 26); parts.append(o)

root = parent_root('Explosion', parts, measure=8, disp='SPHERE', size=0.15)
register('Explosion', root, 'fx',
         'one-shot explosion, frames 1-28: layered fireball (hot yellow core, orange mid, dark-red shell, then rising dark smoke). Place the empty at the blast centre. V.fx_play(fx, start=N) shifts object and emission keys. After frame 28 the meshes hide. assets.json size is measured at frame 8 (peak).')

# ---------------- Smoke plume (loop 48f) ----------------
parts = []
for i in range(7):
    o = ico(0.22 + i * 0.04, (0.02 * (i % 3 - 1), 0, 0.15 + i * 0.28), smoke_t, 1, scale=(1 + i * 0.15, 1 + i * 0.15, 0.8))
    z0 = 0.15 + i * 0.28
    for f, off in ((1, 0.0), (24, 0.35), (48, 0.7)):
        o.location = (0.05 * math.sin(i + off * 3), 0.04 * math.cos(i + off * 2), z0 + off)
        sc = 0.8 + 0.15 * i + 0.25 * off
        o.scale = (sc, sc, sc * 0.85); o.keyframe_insert('location', frame=f); o.keyframe_insert('scale', frame=f)
    cycle_obj(o, 48); parts.append(o)
root = parent_root('Smoke_Plume', parts, measure=24, size=0.2)
register('Smoke_Plume', root, 'fx', 'looping 48-frame smoke plume, ~2 m tall, rises along +Z. Place the empty on the floor or on a source')

# ---------------- Fire (loop 24f flicker) ----------------
parts = []
# glowing ember / log base
base = ico(0.16, (0, 0, 0.05), ember_tex, 0, scale=(1.3, 1.1, 0.45)); parts.append(base)
# inner yellow-white core
c = ico(0.08, (0, 0, 0.16), pure_emit('FX_FireCore', (1.0, 0.82, 0.35), 3.0), 0, scale=(1, 1, 1.5))
for f, k in ((1, 1.0), (5, 1.18), (10, 0.86), (15, 1.22), (20, 0.92), (24, 1.0)):
    c.scale = (k, k * 0.9, k * 1.55); c.keyframe_insert('scale', frame=f)
cycle_obj(c, 24); parts.append(c)
key_emit(c.data.materials[0], [(1, 2.8), (6, 3.4), (12, 2.4), (18, 3.6), (24, 2.8)], cycle=True)
# mid orange tongues
for i, (x, y, z, sx) in enumerate(((-0.04, 0.02, 0.22, 1.0), (0.05, -0.02, 0.28, 0.85), (0.0, 0.03, 0.34, 0.7), (-0.03, -0.03, 0.26, 0.75))):
    m = pure_emit(f'FX_Flame{i}', (1.0, 0.28 + 0.08 * (i % 2), 0.04), 2.2)
    o = ico(0.09 * sx, (x, y, z), m, 0, scale=(0.85, 0.7, 1.6 * sx))
    for f, k in ((1, 1.0), (4 + i, 1.2), (9 + i % 3, 0.8), (14, 1.15), (19, 0.9), (24, 1.0)):
        sc = k * sx; o.scale = (sc * 0.85, sc * 0.7, sc * 1.7); o.keyframe_insert('scale', frame=f)
    key_emit(m, [(1, 2.0 + i * 0.1), (7, 2.6), (13, 1.6), (19, 2.5), (24, 2.0 + i * 0.1)], cycle=True)
    cycle_obj(o, 24); parts.append(o)
# dark-red outer licks
for i, (x, z) in enumerate(((-0.07, 0.20), (0.08, 0.24))):
    m = pure_emit(f'FX_Outer{i}', (0.5, 0.06, 0.015), 1.5)
    o = ico(0.10, (x, 0, z), m, 0, scale=(0.9, 0.6, 1.4))
    for f, k in ((1, 1.0), (6, 0.82), (12, 1.15), (18, 0.9), (24, 1.0)):
        o.scale = (k * 0.9, k * 0.6, k * 1.4); o.keyframe_insert('scale', frame=f)
    cycle_obj(o, 24); parts.append(o)
# crunchy fire cards — smaller, mixed tilts so a side view isn't a flat orange slash
for i, (tex, rx, ry, rz) in enumerate((
        ('v4_fire_card', 78, 8, 20),
        ('v4_fire_card2', 102, -10, -50),
        ('v4_fire_card3', 90, 0, 80),
        ('v4_fire_card', 70, 18, 140))):
    m = emit_tex(f'FX_FCard{i}', tex, 2.2)
    o = plane(0.16, 0.26, loc=(0.02 * (i % 2 - 0.5), 0.015 * (i - 1.5), 0.24 + 0.02 * i), rot=(R(rx), R(ry), R(rz)), m=m)
    for fr, k in ((1, 1.0), (5 + i, 1.10), (11, 0.90), (17, 1.12), (24, 1.0)):
        o.scale = (k, 1, k); o.keyframe_insert('scale', frame=fr)
    key_emit(m, [(1, 2.0), (8, 2.5), (16, 1.7), (24, 2.0)], cycle=True)
    cycle_obj(o, 24); parts.append(o)
# a little smoke at the top
sm = ico(0.12, (0.02, 0, 0.55), smoke_t, 1, scale=(1, 1, 0.8))
for f, z, sc in ((1, 0.50, 0.8), (12, 0.62, 1.1), (24, 0.50, 0.8)):
    sm.location = (0.02, 0, z); sm.scale = (sc, sc, sc * 0.8)
    sm.keyframe_insert('location', frame=f); sm.keyframe_insert('scale', frame=f)
cycle_obj(sm, 24); parts.append(sm)
root = parent_root('Fire', parts, measure=6, size=0.15)
register('Fire', root, 'fx', 'looping 24-frame fire: hot core, orange tongues, dark-red outer licks, crunchy fire cards, a little smoke. Place the empty on the floor. Add a point light if you want the scene lit by it. assets.json size is measured at frame 6.')

# ---------------- Muzzle flash (one-shot, frames 1-5) ----------------
parts = []
# hot core
star = ico(0.035, (0, 0, 0), white_e, 0)
# disc facing -Y
disc = cyl(0.07, 0.008, (0, -0.015, 0), (R(90), 0, 0), flash, 8)
# cone along -Y
cone = cyl(0.035, 0.14, (0, -0.09, 0), (R(90), 0, 0), mid_e if False else pure_emit('FX_MuzCone', (1.0, 0.4, 0.08), 2.6), 7, r2=0.006)
# star spikes in the XZ plane around the barrel (and a couple vertical)
spike_m = pure_emit('FX_MuzSpike', (1.0, 0.45, 0.08), 2.8)
spikes = []
for i in range(6):
    a = i * math.pi / 3
    # thin cone/box pointing radially in the plane perpendicular to -Y, i.e. XZ
    o = cube((0.01, 0.01, 0.12), (math.sin(a) * 0.05, -0.01, math.cos(a) * 0.05),
             rot=(0, a, 0), m=spike_m, bevel=0.001)
    spikes.append(o)
for o, s1, s2 in ((star, 0.4, 1.3), (disc, 0.3, 1.15), (cone, 0.3, 1.05), *[(sp, 0.25, 1.2) for sp in spikes]):
    o.scale = (0.02, 0.02, 0.02); o.keyframe_insert('scale', frame=1)
    o.scale = (s1, s1, s1); o.keyframe_insert('scale', frame=2)
    o.scale = (s2, s2, s2); o.keyframe_insert('scale', frame=3)
    o.scale = (0.02, 0.02, 0.02); o.keyframe_insert('scale', frame=5)
    hide_after(o, 5); parts.append(o)
key_emit(flash, [(1, 3.2), (3, 2.6), (5, 0)])
key_emit(white_e, [(1, 3.4), (3, 2.8), (5, 0)])
root = parent_root('Muzzle_Flash', parts, measure=3, disp='SPHERE', size=0.04)
register('Muzzle_Flash', root, 'fx',
         '5-frame muzzle flash, one-shot (hidden after frame 5): hot core, orange disc, cone along -Y, star spikes. Place the empty at the barrel tip, -Y along the barrel. V.fx_play(fx, start=shot_frame). assets.json size is measured at frame 3.')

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
root = parent_root('Sparks', parts, measure=6, disp='SPHERE', size=0.05)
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
    land = Vector((o.location.x * 1.15, o.location.y * 1.15, sz * 0.6))
    o.location = land; o.keyframe_insert('location', frame=20)
    parts.append(o)
root = parent_root('Debris_Chunks', parts, measure=16, size=0.2)
for o in parts: o['fx_chunk'] = 1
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
root = parent_root('Dust_Cloud', parts, measure=12, size=0.2)
register('Dust_Cloud', root, 'fx', 'one-shot low dust / debris cloud, frames 1-30, spreads along the floor from the empty')

# ---------------- Glass shards ----------------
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
register('Glass_Shards', root, 'prop',
         'static scatter of 12 broken glass shards on the floor, ~1 m across. Origin at the base centre.')

# ---------------- Decals ----------------
def decal(name, tex, w, h, note):
    m = tmat(name, tex, 1, alpha=True, interp='Closest')
    o = plane(w, h, loc=(0, 0, 0.001), rot=(0, 0, 0), m=m)
    return simple(name, [o], 'decor', note)

decal('Bullet_Hole', 'v4_decal_bullet', 0.18, 0.18,
      'bullet-hole decal, 18 cm. Default lies on the floor (faces +Z). For a wall: rotate 90° around X so it faces -Y, and sit it 2 mm off the surface')
decal('Scorch_Mark', 'v4_decal_scorch', 0.8, 0.8,
      'scorch / blast-mark decal, 80 cm. Default lies on the floor (faces +Z). For a wall: rotate 90° around X')

# ---------------- Alarm light: rotating red beacon + cone beam ----------------
# Hierarchy (do not join): root -> housing/dome, root -> rotor -> cone
parts_static = []
parts_static.append(cyl(0.075, 0.035, (0, 0, 0.155), m=mat('FX_AlarmBase', (0.16, 0.16, 0.17)), seg=10))
parts_static.append(cyl(0.04, 0.03, (0, 0, 0.12), m=mat('FX_AlarmStem', (0.12, 0.12, 0.13)), seg=8))
dome = ball(0.085, (0, 0, 0.08), red_e, 10, 6, half=True)
parts_static.append(dome)
key_emit(red_e, [(1, 3.2), (12, 1.4), (24, 3.2), (36, 1.4), (48, 3.2)], cycle=True)

root = bpy.data.objects.new('Alarm_Light', None); bpy.context.scene.collection.objects.link(root)
root.empty_display_type = 'PLAIN_AXES'; root.empty_display_size = 0.08
# lift so the empty sits at the base (housing bottom ~ z=0)
# housing top is at 0.17; base of stand at z=0.155-0.017=0.138... the dome is at 0.08, half-ball above 0.08.
# Add a thin foot at z=0 so origin is the base:
foot = cyl(0.08, 0.02, (0, 0, 0.01), m=mat('FX_AlarmFoot', (0.1, 0.1, 0.11)), seg=10)
parts_static.append(foot)
for o in parts_static:
    mw = o.matrix_world.copy(); o.parent = root; o.matrix_world = mw

rotor = bpy.data.objects.new('Alarm_Rotor', None); bpy.context.scene.collection.objects.link(rotor)
rotor.empty_display_type = 'PLAIN_AXES'; rotor.empty_display_size = 0.04
rotor.parent = root; rotor.location = (0, 0, 0.08)
# cone beam along +X, short so it doesn't dominate the 17 cm lamp in previews
beam_m = pure_emit('FX_Beam', (0.95, 0.05, 0.02), 1.6, alpha=0.32)
beam = cyl(0.015, 0.22, (0.14, 0, 0), (0, R(90), 0), beam_m, 8, r2=0.05)
mw = beam.matrix_world.copy(); beam.parent = rotor; beam.matrix_world = mw
# spin the rotor around Z, 360 deg / 48 frames, linear, looping
rotor.rotation_euler = (0, 0, 0); rotor.keyframe_insert('rotation_euler', frame=1)
rotor.rotation_euler = (0, 0, R(360)); rotor.keyframe_insert('rotation_euler', frame=49)
if rotor.animation_data and rotor.animation_data.action:
    for fc in rotor.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation = 'LINEAR'
        m = fc.modifiers.new(type='CYCLES'); m.mode_after = 'REPEAT'; m.mode_before = 'REPEAT'
root['lp_measure_frame'] = 16
register('Alarm_Light', root, 'fx',
         'rotating red beacon, looping 48-frame spin + pulse, with a short conical beam (~22 cm). Origin at the base, ~17 cm tall. Sit it on a wall bracket or a ceiling (rotate 180). Add a red point light if you want the room to strobe.')

# preview items: show explosion mid-burst, fire lit, etc.
def fx_item(label, top, frame, view=(0.7, -1, 0.4)):
    def prep(fr=frame):
        bpy.context.scene.frame_set(fr)
    def post():
        bpy.context.scene.frame_set(1)
    return dict(label=label, tops=[top], prep=prep, post=post, view=view)

A = {n: t for n, t, c, nt in ASSETS}
items = [
    fx_item('Explosion (f8)', A['Explosion'], 8, (1.1, -1.0, 0.55)),
    fx_item('Smoke_Plume (f24)', A['Smoke_Plume'], 24, (0.8, -1, 0.4)),
    fx_item('Fire (f6)', A['Fire'], 6, (0.5, -1, 0.4)),
    fx_item('Muzzle_Flash (f3)', A['Muzzle_Flash'], 3, (0.25, -1, 0.15)),
    fx_item('Sparks (f6)', A['Sparks'], 6, (0.7, -1, 0.4)),
    fx_item('Debris_Chunks (f16)', A['Debris_Chunks'], 16, (1.0, -1, 0.4)),
    fx_item('Dust_Cloud (f12)', A['Dust_Cloud'], 12, (1.0, -1, 0.35)),
    dict(label='Glass_Shards', tops=[A['Glass_Shards']], view=(0.6, -1, 0.5)),
    dict(label='Bullet_Hole', tops=[A['Bullet_Hole']], view=(0.2, -1, 0.8)),
    dict(label='Scorch_Mark', tops=[A['Scorch_Mark']], view=(0.6, -1, 0.8)),
    fx_item('Alarm_Light (f16)', A['Alarm_Light'], 16, (0.9, -1.4, 0.55)),
]

# patch save_export to allow animations (v2lib default is export_animations=False)
def _save(pack, per_asset=True):
    d = f'{v2lib.ROOT}/{pack}'; os.makedirs(d + '/glb', exist_ok=True)
    meta = v2lib.dims_table()
    for o in list(bpy.data.objects):
        if o.name.startswith('TILE') or o.name.startswith('TileCam'): bpy.data.objects.remove(o)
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
            'Faceted PS1 VFX built to read as fire under AgX: Explosion (28-frame layered fireball — hot core, orange mid, dark-red shell, then smoke), looping Smoke_Plume and Fire (core + tongues + fire cards), a 5-frame Muzzle_Flash (core, disc, cone, star spikes), Sparks, Dust_Cloud, baked Debris_Chunks (or V.debris_physics for a rigid-body burst), a Glass_Shards scatter, Bullet_Hole and Scorch_Mark decals, and a rotating red Alarm_Light with a cone beam. '
            'Effects use emission-only materials (black base) so they stay orange/yellow instead of blowing out to pastel. One-shot scale starts near 0; assets.json sizes are measured at the peak frame (see measure_frame). Shift a copy with V.fx_play(top, start=N) — this also shifts material emission keys. The .glb files include the animations. Fictional, cartoon/video-game style — no gore.',
            usage=["ex = V.append_asset('real_fx', 'Explosion', (0, 0, 0)); V.fx_play(ex, start=40)",
                   "V.append_asset('real_fx', 'Fire', (1, 0, 0))          # already loops",
                   "flash = V.append_asset('real_fx', 'Muzzle_Flash', (0, 0, 0)); V.fx_play(flash, start=12)",
                   "deb = V.append_asset('real_fx', 'Debris_Chunks', (0, 0, 0)); V.debris_physics(deb, start=40)"],
            cols=6)
