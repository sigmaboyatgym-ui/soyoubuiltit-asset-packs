# v4 showcase scenes (realistic PS1 / poly-shorts look). blender -b -P showcase_v4.py -- <scene> [preview]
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
def cam(loc, target, lens=32):
    cd = bpy.data.cameras.new('Cam'); cd.lens = lens; cd.sensor_fit = 'AUTO'; cd.clip_start = 0.05; cd.clip_end = 200
    c = bpy.data.objects.new('Cam', cd); S.collection.objects.link(c); c.location = loc
    c.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); S.camera = c; return c
def sun(rot, e, col=(1, 0.95, 0.88), ang=20):
    L = bpy.data.lights.new('Sun', 'SUN'); L.energy = e; L.color = col; L.angle = R(ang)
    o = bpy.data.objects.new('Sun', L); o.rotation_euler = [R(a) for a in rot]; S.collection.objects.link(o)
def area(loc, target, e, size=2, col=(1, 0.95, 0.9)):
    L = bpy.data.lights.new('Area', 'AREA'); L.energy = e; L.size = size; L.color = col
    o = bpy.data.objects.new('Area', L); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(o)
def point(loc, e, col=(1, 0.8, 0.55), r=0.08):
    L = bpy.data.lights.new('Pt', 'POINT'); L.energy = e; L.color = col; L.shadow_soft_size = r
    o = bpy.data.objects.new('Pt', L); o.location = loc; S.collection.objects.link(o)
def world(col, strength):
    w = bpy.data.worlds.new('W'); w.use_nodes = True; S.world = w
    bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (*col, 1); bg.inputs[1].default_value = strength
def head_pt(t, dz=0.0):
    hc = t.get('head_c')
    return (t.matrix_world @ Vector(hc)) + Vector((0, 0, dz)) if hc else t.matrix_world.translation + Vector((0, 0, 1.5))
CAPTION = ''; POST = None; SEATED = set(); FRAME = 1

if scene == 'v4_zombies_mall':
    M = 'real_abandoned_mall'
    add(M, 'Mall_Floor', (0, 0, 0)); add(M, 'Mall_Floor', (0, -8, 0))
    add(M, 'Storefront_Shoes', (0, 4.0, 0))
    add(M, 'Storefront_Games', (-3.0, -2.0, 0), rz=90)
    add(M, 'Mall_Wall', (3.0, 0, 0), rz=-90)
    add(M, 'Mall_Column_Tall', (-2.2, 2.2, 0)); add(M, 'Mall_Column', (2.2, 2.2, 0))
    add(M, 'Mall_Upper_Floor', (0, 2.9, 4.4))
    add(M, 'Mall_Railing', (0, 1.8, 4.4))
    add(M, 'Fountain_Dead', (0.0, 2.2, 0))
    add(M, 'Escalator_Broken', (2.5, -3.2, 0), rz=0)
    add(M, 'Mall_Bench', (-2.15, -1.5, 0), rz=18)
    add(M, 'Mall_Bench_Overturned', (2.35, 2.15, 0), rz=-40)
    add(M, 'Dead_Plant', (-2.45, 2.0, 0))
    add(M, 'Trash_Bag', (-1.7, 0.15, 0), rz=40)
    add(M, 'Debris_Pile', (2.15, -1.7, 0))
    add(M, 'Cardboard_Scatter', (-2.15, 0.85, 0), rz=25)
    add(M, 'Graffiti_DeadMall', (2.92, 0.7, 1.1), rz=-90)
    add(M, 'Flicker_Light', (0, -1.2, 4.25))
    add(M, 'Flicker_Light', (1.5, 2.0, 4.25))
    z1 = add('real_zombies', 'Zombie_Office', (-1.15, -1.55, 0), rz=16); V.pose(z1, 'shamble'); V.set_expression(z1, 'zombie_blank')
    z2 = add('real_zombies', 'Zombie_MallCop', (0.1, -0.85, 0), rz=-6); V.pose(z2, 'arms_out'); V.set_expression(z2, 'zombie_groan')
    z3 = add('real_zombies', 'Zombie_Teen', (0.95, -1.05, 0), rz=18); V.pose(z3, 'idle_sway'); V.set_expression(z3, 'zombie_blank')
    z4 = add('real_zombies', 'Zombie_Construction', (-1.95, 0.35, 0), rz=-30); V.pose(z4, 'lunge'); V.set_expression(z4, 'zombie_snarl')
    z5 = add('real_zombies', 'Zombie_Crawler', (1.95, -0.85, 0), rz=195); V.pose(z5, 'crawl_a'); V.set_expression(z5, 'zombie_groan')
    cam((0.15, -4.55, 1.52), (0.05, 0.55, 1.15), lens=26)
    bpy.context.view_layer.update()
    V.gaze(z1, S.camera.location); V.gaze(z2, S.camera.location); V.gaze(z3, head_pt(z2)); V.gaze(z4, S.camera.location)
    world((0.45, 0.42, 0.38), 0.45)
    sun((50, 0, 160), 0.7, (1.0, 0.9, 0.7), 12)
    area((0, -1, 4.0), (0, 0, 1.0), 180, 3.0, (1.0, 0.95, 0.8))
    area((2, -2.5, 2.2), (0, 0, 1.0), 80, 2.0, (0.85, 0.9, 1.0))
    point((0, -1.2, 4.1), 40, (1.0, 0.95, 0.8))
    CAPTION = 'they never left the food court'
    SEATED = {('Mall_Upper_Floor', 'Mall_Railing'), ('Mall_Upper_Floor', 'Mall_Column_Tall'),
              ('Mall_Upper_Floor', 'Mall_Column'), ('Mall_Floor', 'Escalator_Broken')}

elif scene == 'v4_robbers_vault':
    S_ = 'real_abandoned_shops'
    add(S_, 'Bank_Floor', (0, 0, 0)); add(S_, 'Bank_Floor', (0, -8, 0))
    add('real_bunker', 'Bunker_Ceiling', (0, 0, 3.42))
    add(S_, 'Bank_Wall', (0, 4.22, 0))
    add(S_, 'Vault_Door', (0, 3.85, 0))
    add(S_, 'Bank_Wall', (-4.09, 0, 0), rz=90)
    add(S_, 'Bank_Wall', (4.09, 0, 0), rz=-90)
    add(S_, 'Bank_Teller', (2.85, 0.9, 0), rz=-90)
    add(S_, 'Sign_Bank', (0, 4.10, 3.05))
    al = add('real_fx', 'Alarm_Light', (-1.15, 3.7, 2.55)); FRAME = 16
    bomb = add('real_weapons_props', 'Timer_Bomb', (0.55, 2.55, 0), rz=-20)
    add('real_weapons_props', 'Duffel_Cash', (-0.85, 1.55, 0), rz=30)
    add('real_weapons_props', 'Safe_Open', (2.1, 2.6, 0), rz=-20)
    add('real_weapons_props', 'Cash_Stack', (0.95, 2.55, 0), rz=15)
    r1 = add('real_robbers', 'Robber_SkiMask', (0.25, 2.15, 0), rz=205); V.pose(r1, 'aiming'); V.set_expression(r1, 'determined')
    gun = add('real_weapons_props', 'Pistol', (0, 0, 0)); V.hold(r1, gun)
    r2 = add('real_robbers', 'Robber_Hoodie', (1.25, 1.95, 0), rz=170); V.pose(r2, 'crouch_sneak'); V.set_expression(r2, 'suspicious')
    r3 = add('real_robbers', 'Robber_Stripes', (-1.2, 1.05, 0), rz=25); V.pose(r3, 'carry_duffel'); V.set_expression(r3, 'smug')
    bag = add('real_weapons_props', 'Duffel_Cash', (0, 0, 0)); V.hold(r3, bag, bones=('hand.R',), align='upright')
    g = add('real_robbers', 'Security_Guard', (0.85, 0.2, 0), rz=-160); V.pose(g, 'hands_up'); V.set_expression(g, 'scared')
    cam((-1.65, -1.45, 1.52), (0.15, 2.1, 1.25), lens=26)
    bpy.context.view_layer.update()
    V.gaze(r1, Vector((0, 3.9, 1.3))); V.gaze(r2, Vector((0, 3.9, 1.2))); V.gaze(r3, S.camera.location); V.gaze(g, head_pt(r1))
    world((0.25, 0.22, 0.22), 0.4)
    sun((55, 0, 140), 0.5, (1.0, 0.85, 0.7), 10)
    area((0, 0, 3.2), (0, 1.5, 1.0), 200, 3.0, (1.0, 0.9, 0.75))
    point((-1.15, 3.7, 2.6), 60, (1.0, 0.15, 0.08), 0.15)  # alarm glow
    point((0.55, 2.55, 0.2), 25, (1.0, 0.2, 0.1), 0.05)
    CAPTION = 'the alarm is probably fine'
    SEATED = {('Robber_SkiMask', 'Pistol'), ('Robber_Stripes', 'Duffel_Cash'), ('Security_Guard', 'Bank_Teller'),
              ('Vault_Door', 'Bank_Wall'), ('Bank_Teller', 'Bank_Wall')}

elif scene == 'v4_bunker_blast':
    B = 'real_bunker'
    add(B, 'Bunker_Floor', (0, 0, 0))
    add(B, 'Bunker_Wall', (0, 4.20, 0))
    add(B, 'Blast_Door', (0, 3.82, 0))
    add(B, 'Bunker_Wall', (-4.12, 0, 0), rz=90)
    add(B, 'Bunker_Wall', (4.12, 0, 0), rz=-90)
    add(B, 'Bunker_Ceiling', (0, 0, 3.0))
    add(B, 'Bunk_Beds', (-2.4, 1.3, 0), rz=90)
    add(B, 'Supply_Shelf', (2.5, 2.9, 0), rz=-20)
    add(B, 'Radio_Desk', (2.3, 0.4, 0), rz=-90)
    add(B, 'CRT_Monitor', (2.15, 0.15, 0.77), rz=-90)
    add(B, 'Metal_Chair', (1.55, 0.35, 0), rz=-80)
    add(B, 'Generator', (-2.5, -1.1, 0), rz=20)
    add(B, 'Sandbag_Stack', (-1.3, 3.2, 0), rz=10)
    add(B, 'Supply_Crate', (1.5, 2.6, 0), rz=25)
    add(B, 'Caged_Light', (0, 1.0, 2.79))
    add(B, 'Caged_Light', (-2.0, 2.0, 2.79))
    add(B, 'Wall_Map', (-4.0, 1.2, 1.2), rz=90)
    add(B, 'Jerrycan', (1.9, 2.15, 0), rz=40)
    add(B, 'First_Aid_Box', (4.0, 1.4, 1.4), rz=-90)
    ex = add('real_fx', 'Explosion', (0.1, 2.85, 0.4)); FRAME = 8
    add('real_fx', 'Debris_Chunks', (0.25, 2.55, 0))
    add('real_fx', 'Dust_Cloud', (0.15, 2.5, 0))
    # a figure reacting, not a fight
    z = add('real_zombies', 'Zombie_Office', (-0.75, 0.45, 0), rz=18); V.pose(z, 'idle_sway'); V.set_expression(z, 'zombie_blank')
    cam((0.2, -3.05, 1.5), (0.05, 2.2, 1.35), lens=28)
    bpy.context.view_layer.update(); V.gaze(z, Vector((0.1, 2.85, 1.0)))
    world((0.04, 0.04, 0.04), 0.18)
    sun((60, 0, 200), 0.12, (1.0, 0.7, 0.45), 8)
    area((0, 0.5, 2.8), (0, 1.5, 1.0), 35, 2.0, (1.0, 0.85, 0.6))
    point((0.1, 2.85, 1.1), 280, (1.0, 0.4, 0.08), 0.35)  # explosion light
    point((0, 1.0, 2.7), 18, (1.0, 0.9, 0.7))
    CAPTION = 'that was the blast door'
    SEATED = {('Radio_Desk', 'CRT_Monitor'), ('Radio_Desk', 'Metal_Chair'),
              ('Bunker_Ceiling', 'Caged_Light'), ('Explosion', 'Debris_Chunks'),
              ('Explosion', 'Dust_Cloud'), ('Debris_Chunks', 'Dust_Cloud'),
              ('Explosion', 'Fire'), ('Fire', 'Dust_Cloud'), ('Fire', 'Debris_Chunks'),
              ('Bunker_Floor', 'Blast_Door')}

elif scene == 'v4_fx_mall':
    M = 'real_abandoned_mall'
    add(M, 'Mall_Floor', (0, 0, 0)); add(M, 'Mall_Floor', (0, -8, 0))
    add(M, 'Storefront_Shoes', (0, 4.0, 0))
    add(M, 'Storefront_Games', (-3.0, -2.0, 0), rz=90)
    add(M, 'Mall_Wall', (3.0, 0, 0), rz=-90)
    add(M, 'Mall_Column_Tall', (-2.2, 2.2, 0)); add(M, 'Mall_Column', (2.2, 2.2, 0))
    add(M, 'Mall_Upper_Floor', (0, 2.9, 4.4))
    add(M, 'Mall_Railing', (0, 1.8, 4.4))
    add(M, 'Fountain_Dead', (0.0, 2.35, 0))
    add(M, 'Escalator_Broken', (2.5, -3.2, 0))
    add(M, 'Debris_Pile', (1.9, -1.5, 0))
    add(M, 'Mall_Bench', (-2.1, -1.3, 0), rz=18)
    add(M, 'Flicker_Light', (0, -1.2, 4.25))
    # explosion at the fountain, muzzle flash from a robber in the foreground
    ex = add('real_fx', 'Explosion', (0.15, 2.15, 0.25)); FRAME = 8
    add('real_fx', 'Dust_Cloud', (0.15, 2.0, 0))
    add('real_fx', 'Debris_Chunks', (0.3, 2.05, 0))
    r = add('real_robbers', 'Robber_SkiMask', (-0.55, -0.85, 0), rz=15); V.pose(r, 'aiming'); V.set_expression(r, 'determined')
    gun = add('real_weapons_props', 'Pistol', (0, 0, 0)); V.hold(r, gun)
    muz = add('real_fx', 'Muzzle_Flash', (0, 0, 0))
    # place muzzle at the barrel tip: slightly in front of the pistol along -Y of the gun
    bpy.context.view_layer.update()
    # parent flash to the pistol, offset along barrel (-Y)
    muz.matrix_world = gun.matrix_world @ __import__('mathutils').Matrix.Translation((0, -0.18, 0.09))
    wm = muz.matrix_world.copy(); muz.parent = gun; muz.matrix_world = wm
    cam((0.35, -3.6, 1.52), (0.1, 0.9, 1.15), lens=28)
    bpy.context.view_layer.update(); V.gaze(r, Vector((0.15, 2.15, 1.0)))
    world((0.35, 0.32, 0.28), 0.3)
    sun((50, 0, 160), 0.35, (1.0, 0.85, 0.65), 12)
    area((0, -1, 4.0), (0, 0, 1.0), 90, 3.0, (1.0, 0.9, 0.75))
    point((0.15, 2.15, 1.0), 220, (1.0, 0.4, 0.1), 0.35)
    point((-0.4, -0.6, 1.4), 40, (1.0, 0.7, 0.3), 0.05)
    CAPTION = 'everything must go'
    SEATED = {('Robber_SkiMask', 'Pistol'), ('Pistol', 'Muzzle_Flash'), ('Robber_SkiMask', 'Muzzle_Flash'),
              ('Explosion', 'Dust_Cloud'), ('Explosion', 'Debris_Chunks'), ('Debris_Chunks', 'Dust_Cloud'),
              ('Mall_Upper_Floor', 'Mall_Railing'), ('Mall_Upper_Floor', 'Mall_Column'),
              ('Mall_Upper_Floor', 'Mall_Column_Tall')}


S.frame_set(FRAME)
bpy.context.view_layer.update()
ov = asset_overlaps(TOPS)
ignore = ('Floor', 'Wall', 'Ceiling', 'Asphalt', 'Sidewalk', 'Lawn')
real = [o for o in ov if not (any(k in o[0] for k in ignore) or any(k in o[1] for k in ignore))
        and (o[0], o[1]) not in SEATED and (o[1], o[0]) not in SEATED]
json.dump({'all': ov, 'non_floor': real, 'frame': FRAME}, open(f'{OUT}/{scene}_overlaps.json', 'w'), indent=1)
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
