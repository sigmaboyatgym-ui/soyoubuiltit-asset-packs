# Test scenes recreating refs (b), (c), (e) with the realpoly packs.  blender -b -P scenes.py -- b|c|e [full]
import sys, math; sys.path.insert(0, '/workspace/assets_realpoly'); sys.path.insert(0, '/workspace/assets_realpoly/_src')
import bpy
from mathutils import Vector
import realpoly_assets as RP
from rplib import overlaps
R = math.radians
OUT = '/workspace/assets_realpoly/test_scenes'
which = sys.argv[sys.argv.index('--') + 1]
FULL = 'full' in sys.argv
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
A = RP.append_asset

def camera(loc, target, lens=24):
    cd = bpy.data.cameras.new('Cam'); cd.lens = lens; cd.sensor_width = 36; cd.sensor_fit = 'AUTO'; cd.clip_start = 0.02; cd.clip_end = 200
    c = bpy.data.objects.new('Cam', cd); S.collection.objects.link(c); c.location = loc
    d = Vector(target) - Vector(loc); c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); S.camera = c; return c

def light(kind, loc, energy, color=(1, 1, 1), size=1.0, rot=None, target=None):
    L = bpy.data.lights.new(kind, kind); L.energy = energy; L.color = color
    if kind == 'AREA': L.size = size
    if kind == 'SUN': L.angle = R(size)
    o = bpy.data.objects.new(kind, L); o.location = loc; S.collection.objects.link(o)
    if rot: o.rotation_euler = [R(a) for a in rot]
    if target: o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o

def world(col, strength):
    w = bpy.data.worlds.new('W'); S.world = w; w.use_nodes = True
    bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (*col, 1); bg.inputs[1].default_value = strength

tops = {}
if which == 'b':
    # tabby on a dark floor beside a grey couch, red-brown notebook with a white paper, pile of bills
    tops['floor'] = A('interior', 'Floor_Wood_Dark', (0, 0.5, 0))
    tops['wall'] = A('interior', 'Wall_Beige', (0, 1.55, 0))
    tops['wallL'] = A('interior', 'Wall_Beige', (-1.6, 0.5, 0), rot_z=90)
    tops['couch'] = A('interior', 'Couch_Grey', (0.75, 1.0, 0))
    tops['pillow'] = A('props', 'Throw_Pillow', (1.55, 0.97, 0.518), rot_z=8)
    tops['cat'] = A('characters', 'Cat_Tabby', (-0.17, 0.02, 0), rot_z=35)
    RP.pose(tops['cat'], 'sit'); RP.look(tops['cat'], yaw=-10, pitch=22)
    tops['note'] = A('props', 'Notebook_Paper', (0.02, -0.33, 0), rot_z=-12)
    tops['money'] = A('props', 'Money_Pile', (0.28, 0.2, 0), rot_z=20)
    tops['lamp'] = A('props', 'Floor_Lamp', (-1.2, 1.25, 0))
    world((0.55, 0.55, 0.6), 0.55)
    light('AREA', (-1.0, -1.2, 2.2), 260, (1.0, 0.9, 0.78), 2.5, target=(0, 0.3, 0))
    light('POINT', (-1.2, 1.25, 1.5), 40, (1.0, 0.8, 0.55), 0.1)
    light('AREA', (1.5, -1.5, 1.2), 60, (0.85, 0.9, 1.0), 2.0, target=(0, 0.3, 0.3))
    camera((-0.02, -1.0, 0.5), (0.0, 0.3, 0.17), 26)
    text = 'he found where you hide the rent money'
elif which == 'c':
    # back of a tabby's head looking out a window at a grey house across the street
    tops['floor'] = A('interior', 'Floor_Wood_Light', (0, -1.5, 0))
    tops['wall'] = A('interior', 'Wall_Beige_Window', (0, 0, 0))
    tops['win'] = A('interior', 'Window_Curtains', (0, 0, 0))
    tops['table'] = A('interior', 'Table_Dining', (-0.2, -0.64, 0))
    tops['cat'] = A('characters', 'Cat_Tabby', (-0.26, -0.42, 0.751), rot_z=180)
    RP.pose(tops['cat'], 'sit'); RP.look(tops['cat'], yaw=-12, pitch=-4)
    # outside: front yard, sidewalk, street, house across
    for x in (-8, 0, 8):
        tops[f'lawn{x}'] = A('exterior', 'Lawn_Tile', (x, 4.1, 0))
        tops[f'walk{x}'] = A('exterior', 'Sidewalk', (x, 8.85, 0))
        tops[f'street{x}'] = A('exterior', 'Street', (x, 13.25, 0))
        tops[f'walk2{x}'] = A('exterior', 'Sidewalk', (x, 17.65, 0))
        tops[f'lawn2{x}'] = A('exterior', 'Lawn_Tile', (x, 22.4, 0))
        tops[f'lawn3{x}'] = A('exterior', 'Lawn_Tile', (x, 30.4, 0))
    tops['house'] = A('exterior', 'House_Suburban', (0.6, 26.5, 0))
    tops['drive'] = A('exterior', 'Driveway', (4.0, 21.45, 0))
    tops['step'] = A('exterior', 'Porch_Step', (0.8, 21.95, 0))
    tops['bushes'] = A('exterior', 'Bush_Row', (-2.6, 21.9, 0))
    tops['bush2'] = A('exterior', 'Bush_Round', (-4.9, 21.95, 0))
    tops['mail'] = A('exterior', 'Mailbox', (2.0, 18.6, 0), rot_z=180)
    tops['tree1'] = A('exterior', 'Tree_Maple', (-9.6, 21.6, 0))
    tops['tree2'] = A('exterior', 'Tree_Small', (6.0, 19.0, 0))
    tops['tree3'] = A('exterior', 'Tree_Pine', (8.5, 31.0, 0))
    tops['tree4'] = A('exterior', 'Tree_Maple', (-4.5, 5.0, 0), rot_z=60)
    tops['sky'] = A('exterior', 'Sky_Backdrop', (0, 2.0, 0))
    world((0.62, 0.7, 0.8), 0.7)
    light('SUN', (0, 0, 10), 3.2, (1.0, 0.96, 0.9), 20, rot=(48, 0, 200))
    light('AREA', (0.4, -2.2, 2.3), 140, (1.0, 0.94, 0.86), 2.0, target=(0, -0.4, 0.9))
    camera((-0.24, -1.32, 1.4), (-0.3, 3.0, 1.0), 30)
    text = 'he watches the neighbors like it is his job'
elif which == 'e':
    # POV from bed: viewer's legs on a tiger-print blanket, cat walking to an open wooden door, purple walls
    tops['floor'] = A('interior', 'Floor_Wood_Light', (0, -1.5, 0))
    tops['floor2'] = A('interior', 'Floor_Wood_Light', (0, -5.5, 0))
    tops['bed'] = A('interior', 'Bed_Queen_Tiger', (0.25, 0.4, 0))
    tops['legs'] = A('characters', 'POV_Legs', (0.25, 0.1, 0.567))
    tops['wallF'] = A('interior', 'Wall_Purple_Door', (0.2, -3.0, 0), rot_z=180)
    tops['door'] = A('interior', 'Door_Wood_Open', (0.2, -3.0, 0), rot_z=180)
    tops['wallL'] = A('interior', 'Wall_Purple', (-1.6, -1.0, 0), rot_z=90)
    tops['wallR'] = A('interior', 'Wall_Purple_Window', (2.1, -1.0, 0), rot_z=-90)
    tops['winR'] = A('interior', 'Window_Curtains', (2.1, -1.0, 0), rot_z=-90)
    tops['hall'] = A('interior', 'Wall_Beige', (0.2, -5.0, 0), rot_z=180)
    tops['night'] = A('interior', 'Nightstand', (-1.25, 1.2, 0))
    tops['lampT'] = A('props', 'Table_Lamp', (-1.25, 1.2, 0.551))
    tops['cat'] = A('characters', 'Cat_Tabby', (-0.4, -1.95, 0), rot_z=28)
    RP.walk_pose(tops['cat'], 0.2)
    tops['bowl'] = A('props', 'Food_Bowl', (-1.1, -2.6, 0))
    tops['toy'] = A('props', 'Cat_Toy_Mouse', (1.1, -1.2, 0), rot_z=40)
    world((0.5, 0.48, 0.55), 0.5)
    light('AREA', (2.0, -1.0, 1.6), 220, (1.0, 0.95, 0.88), 1.2, target=(0.2, -1.5, 0.3))
    light('POINT', (-1.25, 1.2, 1.0), 35, (1.0, 0.75, 0.5), 0.1)
    light('AREA', (0.2, -4.2, 2.5), 80, (1.0, 0.92, 0.8), 1.0, target=(0.2, -4.2, 0))
    light('AREA', (0.2, 0.0, 2.6), 90, (1.0, 0.92, 0.85), 2.0, target=(0.2, -1.6, 0))
    camera((0.3, 1.4, 1.4), (-0.3, -3.0, 0.2), 24)
    text = '4am and he decided it is time to go'

bpy.context.view_layer.update()
# overlap check between different assets (contacts with floors/ground are expected and excluded)
skip = ('floor', 'lawn', 'walk', 'street', 'drive', 'sky')
objs = []; owner = {}
for k, t in tops.items():
    if k.startswith(skip): continue
    for o in [t] + list(t.children_recursive):
        if o.type == 'MESH': objs.append(o); owner[o.name] = k
res = [(owner[a], owner[b], n) for a, b, n in overlaps(objs) if owner[a] != owner[b]]
print('OVERLAPS', which, res)
RP.render_setup(scale=100 if FULL else 50, samples=24)
S.render.filepath = f'{OUT}/_raw_{which}.png'
bpy.ops.render.render(write_still=True)
names = {'b': 'scene_b_cat_money', 'c': 'scene_c_window_house', 'e': 'scene_e_pov_bed'}
base = f'{OUT}/{names[which]}'
bpy.ops.wm.save_as_mainfile(filepath=base + '.blend', compress=True)
import subprocess   # Blender's python has no PIL: post-process with the system python
subprocess.run(['python3', '-c', f"""import sys; sys.path.insert(0, '/workspace/assets_realpoly'); import realpoly_assets as RP, shutil
src = {S.render.filepath!r}; base = {base!r}
(shutil.copy(src, base + '_nocap.png') if {FULL} else RP.ps1_upscale(src, base + '_nocap.png'))
RP.caption(base + '_nocap.png', base + '.png', {text!r})"""], check=True)
print('DONE', base)
