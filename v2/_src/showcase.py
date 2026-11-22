# Showcase scenes built only from the v2 packs via v2_assets. Usage: blender -b -P showcase.py -- <scene>
import sys, os, json, math
sys.path.insert(0, '/workspace/assets_v2'); sys.path.insert(0, '/workspace/assets_v2/_src')
import bpy
from mathutils import Vector, Euler
import v2_assets as V
from v2lib import asset_overlaps
R = math.radians
scene = sys.argv[sys.argv.index('--') + 1]
OUT = '/workspace/assets_v2/showcase'
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
S = bpy.context.scene; TOPS = []; PROPS_ON = {}
def add(pack, name, loc, rz=0, lift=0.0, sc=1.0):
    t = V.append_asset(pack, name, (loc[0], loc[1], loc[2] + lift), rot_z=rz, scale=sc); t['lp_asset'] = name; TOPS.append(t); return t
def cam(loc, target, lens=24):
    cd = bpy.data.cameras.new('Cam'); cd.lens = lens; cd.sensor_fit = 'AUTO'; cd.clip_start = 0.05; cd.clip_end = 200
    c = bpy.data.objects.new('Cam', cd); S.collection.objects.link(c); c.location = loc
    c.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); S.camera = c; return c
def sun(rot, e, col=(1, 0.95, 0.88), ang=20):
    L = bpy.data.lights.new('Sun', 'SUN'); L.energy = e; L.color = col; L.angle = R(ang)
    o = bpy.data.objects.new('Sun', L); o.rotation_euler = [R(a) for a in rot]; S.collection.objects.link(o)
def area(loc, target, e, size=2, col=(1, 0.95, 0.9)):
    L = bpy.data.lights.new('Area', 'AREA'); L.energy = e; L.size = size; L.color = col
    o = bpy.data.objects.new('Area', L); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(o)
def world(col, strength):
    w = bpy.data.worlds.new('W'); w.use_nodes = True; S.world = w
    bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (*col, 1); bg.inputs[1].default_value = strength
def head_pt(t, dz=0.0):
    hc = t.get('head_c'); return (t.matrix_world @ Vector(hc)) + Vector((0, 0, dz)) if hc else t.matrix_world.translation
toon = scene.startswith('toon')
if scene == 'real_kitchen_cat':
    K = 'real_kitchen'
    add(K, 'Kitchen_Floor', (0, 0, 0)); add(K, 'Kitchen_Floor', (0, -3, 0))
    add(K, 'Kitchen_Wall_Window', (0, 1.5 - 0.106, 0)); add(K, 'Kitchen_Wall', (-1.5 - 0.06, 0, 0), rz=90)
    cy = 1.5 - 0.212 - 0.3125 - 0.002
    add(K, 'Counter_Base', (-1.215, cy, 0)); add(K, 'Counter_Base_Wide', (-0.3, cy, 0)); add(K, 'Counter_Sink', (0.915, cy, 0))
    top = 0.91
    add(K, 'Fruit_Bowl', (-1.25, cy + 0.08, top), lift=0.002); add(K, 'Toaster', (-0.75, cy + 0.15, top), lift=0.002)
    add(K, 'Paper_Towel_Holder', (0.35, cy + 0.2, top), lift=0.002); add(K, 'Knife_Block', (-1.03, cy + 0.2, top), lift=0.002)
    add(K, 'Upper_Cabinet', (-1.0, 1.5 - 0.212 - 0.19, 1.45)); add(K, 'Kettle', (0.52, cy + 0.12, top), lift=0.002)
    mug = add(K, 'Mug', (0.16, cy - 0.25, top), rz=20, lift=0.002)
    cat = add('real_characters', 'Cat_Tabby', (-0.16, cy - 0.04, top + 0.002), rz=58)
    V.pose(cat, 'crouch_swipe'); V.set_expression(cat, 'judging')
    cat2 = add('real_characters', 'Cat_Orange', (0.35, cy - 0.85, 0), rz=25); V.pose(cat2, 'sit')
    cam((0.75, -1.05, 1.3), (-0.05, cy - 0.1, 0.85), lens=24)
    bpy.context.view_layer.update(); V.gaze(cat, mug.matrix_world.translation + Vector((0, 0, 0.05))); V.gaze(cat2, cat.matrix_world.translation + Vector((0, 0, 0.2)))
    world((0.85, 0.88, 0.95), 0.9); sun((55, 0, 150), 2.2); area((0, 0.6, 2.4), (0, 0.6, 0.9), 200, 2.0)
    area((1.5, -1.5, 2.0), (-0.3, 0.6, 1.0), 120, 3, (0.9, 0.95, 1.0))
elif scene == 'real_backyard_dog':
    B = 'real_backyard'
    for x in (-4, 0, 4):
        for y in (0, -4): add(B, 'Lawn', (x, y, 0))
    for i, x in enumerate((-4.24, -2.12, 0, 2.12, 4.24)):
        add(B, 'Fence_Panel', (x, 2.0, 0)) if i != 3 else add(B, 'Fence_Gate', (x, 2.0, 0))
    for x in (-3.18, -1.06, 1.06, 3.18): add(B, 'Fence_Post', (x, 2.0, 0))
    add(B, 'Tree', (-2.0, 3.4, 0)); add(B, 'Bush', (-1.35, 1.25, 0)); add(B, 'Flower_Bed', (0.15, 1.55, 0))
    add(B, 'Dog_House', (1.65, 0.75, 0), rz=-25); add(B, 'Dog_Water_Bowl', (0.95, 0.15, 0), lift=0.001)
    dog = add('real_characters', 'Dog_Golden', (0.05, -0.05, 0), rz=-15); V.pose(dog, 'happy'); V.set_expression(dog, 'happy')
    add(B, 'Tennis_Ball', (0.42, -0.62, 0), lift=0.001); add(B, 'Ball', (-1.55, 0.25, 0), lift=0.001)
    kid = add('real_characters', 'Kid', (-0.85, 0.35, 0), rz=-10); V.pose(kid, 'wave'); V.set_expression(kid, 'excited')
    cam((0.3, -2.3, 0.8), (-0.2, 0.6, 0.72), lens=24)
    bpy.context.view_layer.update(); V.gaze(dog, S.camera.location); V.gaze(kid, dog.matrix_world.translation + Vector((0, 0, 0.5)))
    world((0.55, 0.72, 0.95), 0.85); sun((50, 0, 30), 2.5, ang=8)
elif scene == 'toon_classroom':
    C_ = 'toon_classroom'
    add(C_, 'Class_Floor', (0, 0, 0)); add(C_, 'Class_Floor', (0, -6, 0))
    add(C_, 'Class_Wall', (0, 3.0 - 0.07, 0)); add(C_, 'Class_Wall_Window', (-3.0 - 0.07, 0, 0), rz=-90); add(C_, 'Class_Wall', (3.07, 0, 0), rz=90)
    ce = add('toon_grocery', 'Store_Floor', (0, 0, 3.0)); ce.rotation_euler = (math.pi, 0, 0)
    ce2 = add('toon_grocery', 'Store_Floor', (0, -6, 3.0)); ce2.rotation_euler = (math.pi, 0, 0)
    add(C_, 'Chalkboard', (-0.2, 3.0 - 0.14 - 0.05, 0.82)); add(C_, 'Wall_Clock', (1.55, 2.86 - 0.03, 1.95)); add(C_, 'Bunting_Banner', (-0.2, 2.82, 2.25))
    add(C_, 'Art_Poster', (2.0, 2.855 - 0.012, 1.1)); add(C_, 'Bookshelf_Low', (-2.25, 2.62, 0))
    add(C_, 'Teacher_Desk', (1.55, 1.7, 0), rz=-10); add(C_, 'Globe', (1.95, 1.75, 0.775), lift=0.002); add(C_, 'Apple', (1.25, 1.55, 0.775), lift=0.002)
    add(C_, 'Book_Stack', (1.6, 1.85, 0.775), rz=12, lift=0.002)
    bro = add('toon_characters', 'Brother', (-0.95, 2.0, 0), rz=10); V.pose(bro, 'shrug'); V.set_expression(bro, 'confused')
    rob = add('toon_characters', 'Robot', (0.3, 1.9, 0), rz=-15); V.pose(rob, 'point'); V.set_expression(rob, 'curious'); V.steam(rob, False)
    for i, (x, y) in enumerate(((-1.4, 0.2), (0.2, 0.2), (1.6, -0.3))):
        add(C_, 'Student_Desk', (x, y, 0), rz=180); add(C_, 'Student_Chair', (x, y - 0.5, 0), rz=180)
    add(C_, 'Pencil_Cup', (0.35, 0.25, 0.7175), lift=0.002); add(C_, 'Backpack', (-0.85, -0.55, 0), rz=150)
    kid = add('toon_characters', 'Kid_Student', (-1.4, -0.33, 0), rz=180); V.pose(kid, 'sit'); V.set_expression(kid, 'excited')
    bpy.context.view_layer.update(); kb = V._body(kid); dg = bpy.context.evaluated_depsgraph_get(); me = kb.evaluated_get(dg).to_mesh()
    gi = {kb.vertex_groups[g].index for g in ('thigh.L', 'thigh.R') if g in kb.vertex_groups}
    tz = min((kb.matrix_world @ me.vertices[v.index].co).z for v in kb.data.vertices if any(x.group in gi and x.weight > 0.5 for x in v.groups))
    kid.location.z += 0.462 - tz + 0.004
    cam((-0.35, -2.5, 1.32), (-0.75, 1.34, 0.78), lens=22)
    bpy.context.view_layer.update(); V.gaze(bro, rob.matrix_world.translation + Vector((0, 0, 1.3))); V.gaze(rob, bro.matrix_world.translation + Vector((0, 0, 1.55))); V.gaze(kid, bro.matrix_world.translation + Vector((0, 0, 1.5)))
    world((0.92, 0.9, 0.86), 0.9); sun((50, 0, 200), 2.4); area((0, -1, 2.9), (0, 1.5, 0.8), 400, 4)
elif scene == 'toon_desert':
    D_ = 'toon_desert'
    for x in (-10, 0, 10):
        for y in (0, 10, 20, -10): add(D_, 'Desert_Ground', (x, y, 0))
    for y in (0, 8, 16, 24): add(D_, 'Desert_Road', (0.6, y - 2, 0.003))
    add(D_, 'Mesa', (-6.5, 15, 0), sc=1.8); add(D_, 'Rock_Arch', (5.5, 14, 0), rz=-20, sc=1.4); add(D_, 'Canyon_Wall', (0, 26, 0), sc=2.0); add(D_, 'Mesa', (10, 24, 0), rz=40, sc=2.2)
    add(D_, 'Sand_Dunes', (-6, 6, 0.0))
    add(D_, 'Cactus_Saguaro', (-2.6, 3.2, 0)); add(D_, 'Cactus_Barrel', (-1.7, 0.3, 0)); add(D_, 'Cactus_Prickly_Pear', (3.4, 3.8, 0))
    add(D_, 'Tumbleweed', (3.0, -0.2, 0), lift=0.002); add(D_, 'Road_Sign', (2.75, 6.5, 0), rz=-10); add(D_, 'Boulder_Large', (-3.5, 6.5, 0))
    add(D_, 'Cow_Skull', (-1.0, -0.6, 0), rz=30, lift=0.002)
    car = add('toon_vehicles', 'Toon_Car', (0.7, 3.4, 0.004), rz=-160)
    bro = add('toon_characters', 'Brother', (-0.55, 0.65, 0), rz=-12); V.pose(bro, 'wave'); V.set_expression(bro, 'grin')
    rob = add('toon_characters', 'Robot', (1.95, 0.35, 0), rz=12); V.pose(rob, 'hands_on_hips'); V.set_expression(rob, 'proud'); V.steam(rob, False)
    cam((0.6, -3.6, 1.2), (0.6, 2.0, 1.55), lens=24)
    bpy.context.view_layer.update(); V.gaze(bro, S.camera.location); V.gaze(rob, bro.matrix_world.translation + Vector((0, 0, 1.55)))
    world((0.62, 0.78, 0.95), 1.1); sun((52, 0, 35), 3.4, (1, 0.93, 0.8), 6)
bpy.context.view_layer.update()
# --- clipping check between assets (floors/grounds share their top plane with things resting on them, so skip pairs that only touch it) ---
ov = asset_overlaps(TOPS)
ignore = ('Floor', 'Lawn', 'Ground', 'Road', 'Wall', 'Dunes')
seated = {('Student_Chair', 'Kid_Student')}
real = [o for o in ov if not (any(k in o[0] for k in ignore) or any(k in o[1] for k in ignore)) and (o[0], o[1]) not in seated]
json.dump({'all': ov, 'non_floor': real}, open(f'{OUT}/{scene}_overlaps.json', 'w'), indent=1)
print('OVERLAPS', scene, real)
V.render_setup(S, res=(1080, 1920), scale=100 if toon else 50, samples=32 if toon else 24, threads=3)
S.render.film_transparent = False
try: S.eevee.use_gtao = True; S.eevee.use_shadows = True
except Exception: pass
if not toon: V.set_pixel_filter('Closest')
raw = f'{OUT}/{scene}_raw.png'; S.render.filepath = raw
bpy.ops.render.render(write_still=True)
if toon: os.replace(raw, f'{OUT}/{scene}.png')
bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/{scene}.blend', compress=True)
print('SHOWCASE_DONE', scene)
