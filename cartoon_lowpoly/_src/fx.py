import sys; sys.path.insert(0, '/workspace/assets_lowpoly/_src')
from lplib import *
from lplib import _obj
reset()
TX = '/workspace/assets_lowpoly/fx_props/textures/'
s = bpy.context.scene; s.frame_start = 1; s.frame_end = 240; s.render.fps = 24
def J(parts, n, cat='fx', note=''):
    return register(n, join(parts, n), cat, note)
def card(n, img, w, h, emit=0.0, note='', cross=False):
    m = tex_mat(n, TX + img, emit)
    P = [plane(w, h, (0, 0, 0), m=m)]
    if cross: P.append(plane(w, h, (0, 0, 0), (0, 0, R(90)), m=m))
    return J(P, n, 'fx_card', note)
card('Smoke_Card_Light', 'smoke_light.png', 2, 2, note='2x2 m alpha card (faces -Y). Scatter/billboard several, animate scale+alpha')
card('Smoke_Card_Dark', 'smoke_dark.png', 2, 2, note='dark smoke card for fires/explosions')
card('Dust_Card', 'dust_specks.png', 2, 2, emit=1.5, note='floating dust specks card (glows faintly in light shafts)')
card('Fire_Card', 'fire_card.png', 0.8, 1.2, emit=2.0, cross=True, note='crossed flame cards, emissive')
card('Rain_Sheet', 'rain_sheet.png', 3, 6, note='3x6 m rain streak card; put 2-3 layers in front of camera and scroll down')
# low-poly smoke puff
sm = mat('Smoke_Puff', (0.75, 0.76, 0.78), 0.95); sm2 = mat('Smoke_Puff_Dark', (0.3, 0.3, 0.32), 0.95)
rr = random.Random(2)
J([ico(rr.uniform(0.25, 0.45), (rr.uniform(-0.4, 0.4), rr.uniform(-0.3, 0.3), rr.uniform(0.3, 0.9)), sm, 1) for i in range(9)], 'SmokePuff_LowPoly', 'fx', 'stylized low-poly smoke cluster ~1.2 m')
J([ico(0.15 + i * 0.07, (math.sin(i * 1.3) * 0.12 * i, 0, 0.2 + i * 0.35), sm2 if i < 3 else sm, 1) for i in range(8)], 'SmokeColumn_LowPoly', 'fx', 'rising smoke column ~3 m')
# dust motes mesh
dm = mat('Dust_Mote', (1.0, 0.9, 0.7), 0.5, emit=3.0)
rr = random.Random(5)
J([ico(rr.uniform(0.004, 0.012), (rr.uniform(-1, 1), rr.uniform(-1, 1), rr.uniform(0, 2)), dm, 0) for i in range(120)], 'Dust_Motes', 'fx', '120 glowing motes in a 2x2x2 m volume')
# low-poly fire
fo = mat('Fire_Outer', (1.0, 0.22, 0.01), 0.5, emit=2.2); fm = mat('Fire_Mid', (1.0, 0.5, 0.03), 0.5, emit=2.8); fi = mat('Fire_Inner', (1.0, 0.85, 0.35), 0.5, emit=3.5)
logm = mat('Log', (0.3, 0.18, 0.08), 0.9); ember = mat('Ember', (1.0, 0.25, 0.05), 0.5, emit=5.0)
P = [cyl(0.07, 0.8, (0, 0, 0.07), (R(90), 0, R(a)), logm, 6) for a in (0, 60, 120)]
P += [ico(0.04, (math.cos(a) * 0.3, math.sin(a) * 0.3, 0.03), ember, 0) for a in range(0, 360, 45)]
rr = random.Random(9)
for i in range(6):
    a = i * 1.05; r = 0.12
    P.append(cyl(0.14, 0.7 + rr.random() * 0.3, (math.cos(a) * r, math.sin(a) * r, 0.45), (rr.uniform(-0.15, 0.15), rr.uniform(-0.15, 0.15), a), fo, 5, r2=0.0))
for i in range(4):
    a = i * 1.57 + 0.4; P.append(cyl(0.1, 0.6, (math.cos(a) * 0.06, math.sin(a) * 0.06, 0.42), (0, 0, a), fm, 5, r2=0.0))
P.append(cyl(0.08, 0.4, (0, 0, 0.32), m=fi, seg=5, r2=0.0))
fire = J(P, 'Fire_LowPoly', 'fx', 'campfire: logs + stylized emissive flame cones + flickering point light child')
L = D.lights.new('Fire_Light', 'POINT'); L.energy = 150; L.color = (1.0, 0.5, 0.15); L.shadow_soft_size = 0.2
lo = D.objects.new('Fire_Light', L); s.collection.objects.link(lo); lo.parent = fire; lo.location = (0, 0, 0.5)
def noisy(datablock, path, base, strength, scale=2.0, phase=0.0):
    datablock.keyframe_insert(path, frame=1)
    fc = None
    ad = datablock.id_data.animation_data if hasattr(datablock, 'id_data') else datablock.animation_data
    for f in ad.action.fcurves:
        if f.data_path.endswith(path.split('.')[-1]) or f.data_path == path: fc = f
    md = fc.modifiers.new('NOISE'); md.strength = strength; md.scale = scale; md.phase = phase; md.blend_type = 'ADD'
    return fc
L.energy = 60; noisy(L, 'energy', 60, 40, 1.5)
# sparks
sp = mat('Spark', (1.0, 0.55, 0.12), 0.3, emit=5.0)
rr = random.Random(11); P = []
for i in range(28):
    th = rr.uniform(0, 2 * math.pi); ph = rr.uniform(R(10), R(80)); L_ = rr.uniform(0.08, 0.3); d = rr.uniform(0.1, 0.6)
    dirv = Vector((math.cos(th) * math.cos(ph), math.sin(th) * math.cos(ph), math.sin(ph)))
    q = dirv.to_track_quat('Z', 'Y').to_euler()
    P.append(cyl(0.006, L_, tuple(dirv * d + Vector((0, 0, 0.05))), tuple(q), sp, 4, r2=0.002))
P.append(ico(0.05, (0, 0, 0.05), mat('Spark_Core', (1.0, 0.85, 0.5), 0.3, emit=8.0), 1))
J(P, 'Sparks_Burst', 'fx', 'static spark burst (radial emissive streaks), ~1.2 m wide')
# particle sparks emitter (blend-only)
inst = D.collections.new('FX_Instances'); s.collection.children.link(inst)
streak = cyl(0.008, 0.12, (0, 0, 0), (R(90), 0, 0), sp, 4, r2=0.002); streak.name = 'Spark_Streak'
for c in list(streak.users_collection): c.objects.unlink(streak)
inst.objects.link(streak)
drop = cyl(0.006, 0.35, (0, 0, 0), (R(90), 0, 0), mat('Raindrop', (0.75, 0.85, 1.0), 0.1, emit=0.6, alpha=0.6), 4, r2=0.003); drop.name = 'Rain_Streak'
for c in list(drop.users_collection): c.objects.unlink(drop)
inst.objects.link(drop)
inst.hide_render = True
def emitter(n, size, count, life, vel, rand, inst_obj, scale, frames=(1, 240), grav=1.0, note=''):
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=size / 2)
    o = _obj(bm, mat('Emitter_Hidden', (0.2, 0.9, 0.3), 0.5), name=n); o.name = n
    o.modifiers.new('ps', 'PARTICLE_SYSTEM'); ps = o.particle_systems[0].settings
    ps.count = count; ps.frame_start = frames[0]; ps.frame_end = frames[1]; ps.lifetime = life; ps.lifetime_random = 0.4
    ps.normal_factor = vel; ps.factor_random = rand; ps.render_type = 'OBJECT'; ps.instance_object = inst_obj
    ps.particle_size = scale; ps.size_random = 0.5; ps.use_rotations = True; ps.rotation_mode = 'VEL'; ps.effector_weights.gravity = grav
    ps.emit_from = 'FACE'; o.show_instancer_for_render = False; o['lp_nobounds'] = 1
    return o
se = emitter('Sparks_Emitter', 0.1, 400, 18, 3.0, 2.5, streak, 1.0, (1, 240), 1.0)
register('Sparks_Emitter', se, 'fx_particles', 'Blender-only particle spark shower (400 sparks over 240 f). Move/rotate emitter; edit settings.frame_start/end')
re_ = emitter('Rain_Emitter', 12, 6000, 40, -2.0, 0.05, drop, 1.0, (-40, 240), 1.0)
re_.location = (0, 0, 0); re_.data.transform(Matrix.Translation((0, 0, 8)))
register('Rain_Emitter', re_, 'fx_particles', 'Blender-only rain: 12x12 m emitter at 8 m height, prerolled from frame -40')
# splash ring
J([torus(0.08 + i * 0.07, 0.008, (0, 0, 0.01), (0, 0, 0), mat('Splash', (0.8, 0.9, 1.0), 0.1, alpha=0.6), 12, 3) for i in range(3)], 'Rain_Splash_Rings', 'fx')
# flicker light rigs
glow = mat('Flicker_Bulb', (1.0, 0.75, 0.4), 0.2, emit=4.0)
b = J([cyl(0.005, 0.5, (0, 0, 0.32), m=mat('Cord', (0.03, 0.03, 0.03)), seg=4), cyl(0.028, 0.05, (0, 0, 0.065), m=mat('Socket', (0.15, 0.15, 0.16), 0.4, 0.7), seg=8), ico(0.05, (0, 0, 0.03), glow, 1)], 'Light_Flicker_Bulb', 'fx_light', 'hanging bulb + point light w/ noisy energy (frames 1-240) + emissive bulb flicker')
L = D.lights.new('Flicker_Light', 'POINT'); L.energy = 80; L.color = (1.0, 0.75, 0.45); L.shadow_soft_size = 0.05
lo = D.objects.new('Flicker_Light', L); s.collection.objects.link(lo); lo.parent = b; lo.location = (0, 0, 0.0)
fcL = noisy(L, 'energy', 80, 90, 0.6)
bsdf = glow.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
bsdf.keyframe_insert('default_value', frame=1)
fc = glow.node_tree.animation_data.action.fcurves[0]; md = fc.modifiers.new('NOISE'); md.strength = 4; md.scale = 0.6; md.blend_type = 'ADD'
P = [cube((1.3, 0.2, 0.08), (0, 0, 0.04 + 0.6), m=mat('Fixture', (0.85, 0.85, 0.85), 0.5)), cyl(0.025, 1.2, (0, -0.04, 0.58), (0, R(90), 0), mat('Fluoro_Tube', (0.7, 0.88, 1.0), 0.2, emit=3.0), 8),
     cyl(0.025, 1.2, (0, 0.04, 0.58), (0, R(90), 0), mat('Fluoro_Tube', (0.7, 0.88, 1.0), 0.2, emit=3.0), 8)] + [cyl(0.004, 0.6, (x, 0, 0.98), m=mat('Cord', (0.03, 0.03, 0.03)), seg=4) for x in (-0.5, 0.5)]
f = J(P, 'Light_Flicker_Fluoro', 'fx_light', 'cold fluorescent fixture + area light with stuttering on/off flicker')
L = D.lights.new('Fluoro_Light', 'AREA'); L.energy = 120; L.color = (0.75, 0.88, 1.0); L.shape = 'RECTANGLE'; L.size = 1.2; L.size_y = 0.15
lo = D.objects.new('Fluoro_Light', L); s.collection.objects.link(lo); lo.parent = f; lo.location = (0, 0, 0.55)
L.keyframe_insert('energy', frame=1)
fcf = L.animation_data.action.fcurves[0]
for fr, v in ((1, 120), (30, 120), (31, 5), (33, 120), (70, 120), (71, 0), (74, 0), (75, 120), (76, 10), (78, 120), (160, 120), (161, 0), (175, 0), (176, 120)):
    L.energy = v; L.keyframe_insert('energy', frame=fr)
for k in fcf.keyframe_points: k.interpolation = 'CONSTANT'
fcf.modifiers.new('CYCLES')
L.energy = 120
organize('fx_props', gap=0.6)
save_export('fx_props')
# tiles (EEVEE, dark bg)
w = D.worlds.new('TileWorld'); s.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (0.03, 0.035, 0.05, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 1.0
sun = D.lights.new('TILE_Sun', 'SUN'); sun.energy = 3.0; so = D.objects.new('TILE_Sun', sun); s.collection.objects.link(so); so.rotation_euler = (R(50), 0, R(30))
def at(fr):
    def f():
        for i in range(1, fr + 1): s.frame_set(i)
    return f
items = []
for n, t, c, nt in ASSETS:
    it = dict(label=n, tops=[t])
    if c == 'fx_card': it['view'] = (0, -1, 0.0)
    if n == 'Sparks_Emitter': it.update(prep=at(14), box=((-1.5, -1.5, -0.3), (1.5, 1.5, 1.6)))
    if n == 'Rain_Emitter': it.update(prep=at(8), box=((-6, -6, 0), (6, 6, 8)))
    items.append(it)
for it in items:
    if it['label'] == 'Sparks_Emitter':
        pass
# streak instance objects live at origin in FX_Instances; hide them in tiles
streak['lp_hidden'] = 1; drop['lp_hidden'] = 1
render_tiles('fx_props', items, 'EEVEE', 400)
print('FX DONE', len(ASSETS))
