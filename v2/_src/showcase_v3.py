# v3 showcase scenes (realistic PS1 / poly-shorts look), built only from the v2 packs. blender -b -P showcase_v3.py -- <scene> [preview]
import sys, os, json, math
sys.path.insert(0, '/workspace/assets_v2'); sys.path.insert(0, '/workspace/assets_v2/_src')
import bpy
from mathutils import Vector, Euler
import v2_assets as V
from v2lib import asset_overlaps
R = math.radians
args = sys.argv[sys.argv.index('--') + 1:]; scene = args[0]; PREVIEW = 'preview' in args
OUT = '/workspace/assets_v2/showcase'; os.makedirs(OUT, exist_ok=True)
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
S = bpy.context.scene; TOPS = []
def add(pack, name, loc, rz=0, lift=0.0, sc=1.0):
    t = V.append_asset(pack, name, (loc[0], loc[1], loc[2] + lift), rot_z=rz, scale=sc); t['lp_asset'] = name; TOPS.append(t); return t
def cam(loc, target, lens=24):
    cd = bpy.data.cameras.new('Cam'); cd.lens = lens; cd.sensor_fit = 'AUTO'; cd.clip_start = 0.03; cd.clip_end = 200
    c = bpy.data.objects.new('Cam', cd); S.collection.objects.link(c); c.location = loc
    c.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); S.camera = c; return c
def sun(rot, e, col=(1, 0.95, 0.88), ang=20):
    L = bpy.data.lights.new('Sun', 'SUN'); L.energy = e; L.color = col; L.angle = R(ang)
    o = bpy.data.objects.new('Sun', L); o.rotation_euler = [R(a) for a in rot]; S.collection.objects.link(o)
def area(loc, target, e, size=2, col=(1, 0.95, 0.9)):
    L = bpy.data.lights.new('Area', 'AREA'); L.energy = e; L.size = size; L.color = col
    o = bpy.data.objects.new('Area', L); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(o)
def point(loc, e, col=(1, 0.8, 0.55), r=0.05):
    L = bpy.data.lights.new('Pt', 'POINT'); L.energy = e; L.color = col; L.shadow_soft_size = r
    o = bpy.data.objects.new('Pt', L); o.location = loc; S.collection.objects.link(o)
def world(col, strength):
    w = bpy.data.worlds.new('W'); w.use_nodes = True; S.world = w
    bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (*col, 1); bg.inputs[1].default_value = strength
def head_pt(t, dz=0.0):
    hc = t.get('head_c')
    if hc is None:
        for c in t.children:
            pass
    return (t.matrix_world @ Vector(hc)) + Vector((0, 0, dz)) if hc else t.matrix_world.translation + Vector((0, 0, 1.5))
CAPTION = ''; POST = None; SEATED = set()
if scene == 'v3_cat_cup':
    K = 'real_kitchen'
    add(K, 'Kitchen_Floor', (0, 0, 0)); add(K, 'Kitchen_Floor', (0, -3, 0))
    add(K, 'Kitchen_Wall_Window', (0, 1.5 - 0.106, 0)); add(K, 'Kitchen_Wall', (-1.5 - 0.06, 0, 0), rz=90)
    cy = 1.5 - 0.212 - 0.3125 - 0.002
    add(K, 'Counter_Base', (-1.215, cy, 0)); add(K, 'Counter_Base_Wide', (-0.3, cy, 0)); add(K, 'Counter_Sink', (0.915, cy, 0))
    top = 0.91
    add(K, 'Fruit_Bowl', (-1.2, cy + 0.08, top), lift=0.002); add(K, 'Toaster', (-0.78, cy + 0.15, top), lift=0.002); add(K, 'Kettle', (0.55, cy + 0.12, top), lift=0.002)
    add(K, 'Upper_Cabinet', (-1.0, 1.5 - 0.212 - 0.19, 1.45)); add(K, 'Paper_Towel_Holder', (0.3, cy + 0.2, top), lift=0.002)
    cat = add('real_characters', 'Cat_Tabby', (-0.2, cy - 0.1, top + 0.002), rz=-35); V.pose(cat, 'swipe'); V.set_expression(cat, 'judging')
    mug = add(K, 'Mug', (-0.42, cy - 0.46, 0.8), rz=30); mug.rotation_euler = (R(-60), R(25), R(30))
    gl = add(K, 'Glass_Cup', (-0.05, cy - 0.2, top), lift=0.002)
    cam((0.45, cy - 1.25, 1.22), (-0.26, cy - 0.3, 0.86), lens=30)
    bpy.context.view_layer.update(); V.gaze(cat, S.camera.location)
    world((0.8, 0.84, 0.92), 0.55); sun((55, 0, 150), 1.3); area((0, 0.4, 2.4), (0, 0.6, 0.9), 80, 2.0); area((1.2, -1.2, 1.6), (-0.3, 0.6, 1.0), 50, 2, (0.9, 0.95, 1.0))
    CAPTION = 'he looked me dead in the eyes'
elif scene == 'v3_doorbell':
    P = 'real_porch'; dz = 0.45
    add(P, 'Front_Lawn', (0, -4.2, 0)); add(P, 'Front_Lawn', (6, -4.2, 0)); add(P, 'Front_Lawn', (-6, -4.2, 0)); add(P, 'Front_Walkway', (0, -3.2, 0))
    add(P, 'Porch_Deck', (0, 0, 0)); add(P, 'Porch_Steps', (0, -1.2, 0)); add(P, 'House_Front_Door', (0, 1.27, dz))
    d = add(P, 'Front_Door', (-0.46, 1.25, dz))
    add(P, 'Porch_Light', (-0.85, 1.15, dz + 1.75)); add(P, 'Door_Mat', (0, 0.85, dz), lift=0.001)
    add(P, 'Porch_Railing', (-1.92, 0.1, dz), rz=90); add(P, 'Porch_Railing', (1.92, 0.1, dz), rz=90); add(P, 'Porch_Roof', (0, -0.11, dz + 2.5))
    add(P, 'Porch_Column', (-1.86, -1.08, dz)); add(P, 'Porch_Column', (1.86, -1.08, dz))
    add(P, 'Porch_Planter', (-1.5, 0.95, dz), lift=0.001); add(P, 'Hedge_Row', (-3.3, -0.4, 0)); add(P, 'Mailbox', (1.4, -4.6, 0))
    drv = add('real_characters2', 'Delivery_Driver', (0.75, -0.9, dz), rz=200); V.pose(drv, 'carry'); V.set_expression(drv, 'surprised'); box = add('real_characters2', 'Parcel_Box', (0.75, -0.9, dz + 1)); V.hold(drv, box)
    pk = add(P, 'Package_Large', (-0.3, 0.12, dz), rz=12, lift=0.001)
    add(P, 'Package_Small', (0.3, 0.35, dz), rz=-8, lift=0.001)
    rac = add('real_animals', 'Raccoon', (0.02, -0.2, dz + 0.001), rz=165); V.pose(rac, 'sit_up')
    tree = None
    cpos = (0.6, 1.16, dz + 1.18)
    V.doorbell_cam(cpos, (0.1, -1.5, dz + 0.5), lens=12.5)
    add(P, 'Doorbell_Camera', (0.6, 1.2 - 0.015, dz + 1.08))
    bpy.context.view_layer.update(); V.gaze(rac, S.camera.location); V.gaze(drv, head_pt(rac))
    world((0.45, 0.5, 0.62), 0.6); sun((62, 0, 205), 1.4, (1.0, 0.72, 0.5), 6); point((-0.85, 1.09, dz + 1.85), 80)
    area((0.2, -0.3, dz + 2.4), (0, -0.4, dz), 140, 2.0, (1, 0.85, 0.7)); area((0.6, 0.6, dz + 1.3), (0.2, -1.0, dz + 0.8), 60, 1.0, (0.9, 0.92, 1.0))
    CAPTION = 'who ordered the raccoon'; POST = 'doorbell'; SEATED = {('Porch_Roof', 'Porch_Column'), ('Delivery_Driver', 'Parcel_Box')}
elif scene == 'v3_husky_kitten':
    L = 'real_livingroom'
    for x in (-2.5, 2.5):
        for y in (0, -5): add(L, 'LR_Floor', (x, y, 0))
    add(L, 'LR_Wall_Window', (0, 2.0, 0)); add(L, 'LR_Wall', (-2.56, 0, 0), rz=90)
    add(L, 'Rug_Persian', (0, 0.25, 0), lift=0.0005)
    add(L, 'Couch', (0, 1.45, 0)); add(L, 'Floor_Lamp', (1.35, 1.6, 0)); add(L, 'House_Plant', (-1.55, 1.65, 0)); add(L, 'Side_Table_Lamp', (-1.6, 0.6, 0)) if False else None
    add(L, 'Coffee_Table', (0, 0.15, 0.012));
    hus = add('real_animals', 'Husky', (-0.2, 1.28, 0.472), rz=60); V.pose(hus, 'sit'); V.set_expression(hus, 'neutral')
    kit = add('real_animals', 'Kitten', (0.62, 1.22, 0.472), rz=-110); V.pose(kit, 'sit')
    cam((0.3, -0.95, 1.2), (0.1, 1.3, 0.7), lens=28)
    bpy.context.view_layer.update(); V.gaze(hus, S.camera.location); V.gaze(kit, head_pt(hus))
    world((0.8, 0.82, 0.9), 0.7); sun((50, 0, 160), 2.0); area((0.0, 0.2, 2.6), (0, 1.2, 0.6), 180, 2.5); point((1.35, 1.6, 1.42), 40)
    CAPTION = 'she said no more pets'; SEATED = {('Couch', 'Husky'), ('Couch', 'Kitten'), ('Couch', 'Throw_Pillow_Rust'), ('Coffee_Table', 'Remote'), ('Rug_Persian', 'Coffee_Table')}
elif scene == 'v3_bedroom_night':
    B = 'real_kidsbedroom'
    for x in (-2, 2):
        for y in (0, -4): add(B, 'KB_Floor', (x, y, 0))
    add(B, 'KB_Wall_Window_Night', (0, 2.0, 0)); add(B, 'KB_Wall_Stars', (-2.06, 0, 0), rz=90)
    add(B, 'Kid_Bed_Sleeper', (-1.2, 0.88, 0)); add(B, 'Nightstand', (-0.25, 1.65, 0)); add(B, 'Night_Lamp', (-0.25, 1.65, 0.5), lift=0.001)
    add(B, 'Poster_Space', (-2.0 + 0.003, 0.4, 1.2), rz=-90); add(B, 'Rug_Round', (0.5, 0.2, 0), lift=0.0005)
    add(B, 'Toy_Blocks', (0.55, 0.0, 0.012), rz=20); add(B, 'Teddy_Bear', (0.95, 0.55, 0.012), rz=-150); add(B, 'Toy_Truck', (0.2, -0.35, 0.012), rz=35)
    add(B, 'Toy_Chest', (1.3, 1.6, 0)); add(B, 'Kid_Bookshelf', (1.6, 0.4, 0), rz=-90)
    kid = add('real_characters2', 'Kid_Girl', (-1.2, 0.73, 0.502)); V.pose(kid, 'lie_sleep'); add(B, 'Blanket_Over', (-1.2, 0.88 - 0.3, 0.47), lift=0); V.set_expression(kid, 'sleep') if 'sleep' in V.expressions(kid) else V.set_expression(kid, 'neutral')
    cat = add('real_animals', 'Black_Cat', (-1.0, 0.42, 0.768), rz=-30); V.pose(cat, 'sit'); V.set_expression(cat, 'alert')
    cam((-0.2, -0.75, 1.42), (-1.0, 0.95, 0.62), lens=24)
    bpy.context.view_layer.update(); V.gaze(cat, S.camera.location)
    world((0.06, 0.08, 0.18), 0.7); sun((60, 0, 200), 0.5, (0.55, 0.65, 1.0), 4); point((-0.25, 1.62, 0.78), 70, (1, 0.72, 0.42)); area((0.0, 1.7, 1.5), (-1.1, 0.4, 0.5), 40, 1.1, (0.55, 0.65, 1.0)); area((0.4, -0.6, 2.2), (-1.0, 0.5, 0.5), 25, 2, (0.5, 0.6, 1.0))
    CAPTION = "3am and she's watching again"; SEATED = {('Kid_Bed_Sleeper', 'Kid_Girl'), ('Kid_Bed_Sleeper', 'Black_Cat'), ('Blanket_Over', 'Kid_Girl'), ('Kid_Bed_Sleeper', 'Blanket_Over'), ('Blanket_Over', 'Black_Cat'), ('Nightstand', 'Night_Lamp')}
bpy.context.view_layer.update()
ov = asset_overlaps(TOPS)
ignore = ('Floor', 'Lawn', 'Walkway', 'Wall', 'Rug', 'Deck')
real = [o for o in ov if not (any(k in o[0] for k in ignore) or any(k in o[1] for k in ignore)) and (o[0], o[1]) not in SEATED and (o[1], o[0]) not in SEATED]
json.dump({'all': ov, 'non_floor': real}, open(f'{OUT}/{scene}_overlaps.json', 'w'), indent=1)
print('OVERLAPS', scene, real)
V.render_setup(S, res=(1080, 1920), scale=25 if PREVIEW else 50, samples=8 if PREVIEW else 24, threads=3)
S.render.film_transparent = False
try: S.eevee.use_gtao = True; S.eevee.use_shadows = True
except Exception: pass
V.set_pixel_filter('Closest')
raw = f'{OUT}/{scene}_raw.png'; S.render.filepath = raw
bpy.ops.render.render(write_still=True)
json.dump(dict(raw=raw, caption=CAPTION, post=POST, out=f'{OUT}/{scene}.png'), open(f'{OUT}/{scene}_post.json', 'w'))
if not PREVIEW: bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/{scene}.blend', compress=True)
print('SHOWCASE_DONE', scene)
