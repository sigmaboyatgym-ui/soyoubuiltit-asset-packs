import sys; sys.path.insert(0, '/workspace/assets_lowpoly/_src'); sys.path.insert(0, '/workspace/assets_lowpoly')
from lplib import *
import lp_assets as LP
reset(); s = bpy.context.scene
col = D.collections.new('RIG_Lighting_Camera'); s.collection.children.link(col)
def add(o, parent=None):
    col.objects.link(o)
    if parent: o.parent = parent
    return o
def emp(n, loc, parent=None, disp='PLAIN_AXES', size=0.3):
    o = D.objects.new(n, None); o.location = loc; o.empty_display_type = disp; o.empty_display_size = size; return add(o, parent)
root = emp('RIG_Root', (0, 0, 0), disp='ARROWS', size=1.0)
tgt = emp('CAM_Target', (0, 0, 1.2), root, 'SPHERE', 0.15)
def track(o):
    c = o.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
dolly = emp('CAM_Dolly', (0.35, -4.2, 1.35), root, 'CUBE', 0.15)
shake = emp('CAM_Shake', (0, 0, 0), dolly, 'PLAIN_AXES', 0.1)
cd = D.cameras.new('CAM_Vertical'); cd.lens = 30; cd.sensor_width = 24; cd.sensor_fit = 'HORIZONTAL'; cd.clip_start = 0.02; cd.clip_end = 300
cd.dof.use_dof = True; cd.dof.focus_object = tgt; cd.dof.aperture_fstop = 2.8
cam = D.objects.new('CAM_Vertical', cd); add(cam, shake); track(cam)
# slow push-in on the dolly (frames 1-120) + subtle handheld noise on the shake empty
dolly.keyframe_insert('location', frame=1); dolly.location = (0.2, -3.6, 1.3); dolly.keyframe_insert('location', frame=120); dolly.location = (0.35, -4.2, 1.35)
for fc in dolly.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation = 'BEZIER'; k.easing = 'EASE_IN_OUT'
shake.keyframe_insert('rotation_euler', frame=1)
for i, fc in enumerate(shake.animation_data.action.fcurves):
    md = fc.modifiers.new('NOISE'); md.strength = 0.012; md.scale = 18; md.phase = i * 7.3
def light(n, kind, loc, energy, col_, size=1.0, aimed=True, **kw):
    L = D.lights.new(n, kind); L.energy = energy; L.color = col_
    if kind == 'AREA': L.size = size; L.shape = kw.get('shape', 'DISK')
    if kind == 'SPOT': L.spot_size = R(kw.get('angle', 45)); L.spot_blend = 0.5; L.shadow_soft_size = kw.get('radius', 0.15)
    if kind == 'POINT': L.shadow_soft_size = kw.get('radius', 0.1)
    o = D.objects.new(n, L); o.location = loc; add(o, root)
    if aimed: track(o)
    return o
light('KEY_Warm', 'AREA', (-2.2, -2.6, 3.0), 450, (1.0, 0.72, 0.45), 1.5)
light('RIM_Cold', 'SPOT', (2.2, 2.6, 2.9), 1400, (0.5, 0.72, 1.0), angle=40, radius=0.1)
light('RIM_Warm_Kicker', 'SPOT', (-2.4, 2.2, 1.6), 450, (1.0, 0.55, 0.25), angle=45)
light('FILL_Cold', 'AREA', (2.8, -2.0, 1.4), 70, (0.5, 0.65, 1.0), 3.0)
light('PRACTICAL_Warm', 'POINT', (0.7, -0.6, 0.6), 40, (1.0, 0.55, 0.22), aimed=False, radius=0.05)
fm = D.materials.new('RIG_Fog'); fm.use_nodes = True; nt = fm.node_tree
for n in list(nt.nodes): nt.nodes.remove(n)
v = nt.nodes.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value = 0.035; v.inputs['Color'].default_value = (0.85, 0.9, 1.0, 1); v.inputs['Anisotropy'].default_value = 0.5
o_ = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(v.outputs[0], o_.inputs['Volume'])
fog = cube((14, 14, 7), (0, 0, 3.5), m=fm); fog.name = 'FOG_Volume'; fog.visible_shadow = False; fog.display_type = 'BOUNDS'
for c in list(fog.users_collection): c.objects.unlink(fog)
add(fog, root)
# world gradient (deep blue top, warm-dark bottom)
w = D.worlds.new('RIG_World'); s.world = w; w.use_nodes = True; wn = w.node_tree
for n in list(wn.nodes): wn.nodes.remove(n)
tc = wn.nodes.new('ShaderNodeTexCoord'); sep = wn.nodes.new('ShaderNodeSeparateXYZ'); wn.links.new(tc.outputs['Generated'], sep.inputs[0])
mr = wn.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.35; mr.inputs['From Max'].default_value = 0.85; wn.links.new(sep.outputs['Z'], mr.inputs['Value'])
cr = wn.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (0.03, 0.02, 0.02, 1); cr.color_ramp.elements[1].color = (0.05, 0.09, 0.18, 1)
wn.links.new(mr.outputs['Result'], cr.inputs['Fac'])
bg = wn.nodes.new('ShaderNodeBackground'); bg.inputs['Strength'].default_value = 0.6; wn.links.new(cr.outputs['Color'], bg.inputs['Color'])
wo = wn.nodes.new('ShaderNodeOutputWorld'); wn.links.new(bg.outputs[0], wo.inputs['Surface'])
w.use_fake_user = True
s.camera = cam; s.frame_start = 1; s.frame_end = 120
LP.vertical_render(s)
bpy.ops.wm.save_as_mainfile(filepath='/workspace/assets_lowpoly/rig/lighting_camera_rig.blend', compress=True)
# ---------- demo scene using the packs (also validates lp_assets helpers) ----------
reset(); s = bpy.context.scene
for x in (-1, 1):
    for y in (-1, 1): LP.append_asset('bunker', 'Bunker_Floor_2x2', (x, y, 0))
for x in (-1, 1): LP.append_asset('bunker', 'Bunker_Wall', (x, 2.1, 0))
LP.append_asset('bunker', 'Bunker_Wall', (-2.1, 1.0, 0), rot_z=-90)
LP.append_asset('bunker', 'Bunker_Shelf', (-1.6, 1.7, 0.1))
LP.append_asset('bunker', 'Can_Stack', (-1.9, 1.7, 0.72)); LP.append_asset('bunker', 'WaterJug', (-1.3, 1.7, 0.22)); LP.append_asset('bunker', 'WaterJug', (-1.55, 1.75, 0.22))
LP.append_asset('bunker', 'Bunker_Ladder', (1.2, 1.85, 0.1)); LP.append_asset('bunker', 'Crate', (0.9, -0.3, 0.1), rot_z=15)
LP.append_asset('bunker', 'Lantern', (0.9, -0.35, 0.55)); LP.append_asset('bunker', 'Generator', (-1.4, -0.2, 0.1), rot_z=30)
bro = LP.append_asset('characters', 'Brother', (-0.35, 0.1, 0.1), rot_z=-12)
LP.set_expression(bro, 'worried', LookLeft=1); LP.pose(bro, {'upperarm.L': (-55, 0, -15), 'forearm.L': (-60, 0, 0), 'head': (8, 0, -14)})
ph = LP.append_asset('bunker', 'Phone', (-0.1, -0.33, 1.05), rot_z=-30); ph.rotation_euler.x = math.radians(-20)
rob = LP.append_asset('characters', 'Robot', (0.55, 0.35, 0.1), rot_z=25)
LP.set_expression(rob, 'unimpressed', LookRight=0.6); LP.steam(rob, False); LP.pose(rob, {'head': (0, 0, 12)})
LP.append_asset('fx_props', 'Dust_Motes', (0, 0, 0.3))
rig = LP.apply_rig(target=(0.1, 0.1, 1.25))
rig['CAM_Dolly'].animation_data_clear(); rig['CAM_Dolly'].location = (0.35, -3.9, 1.45)
s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath='/workspace/assets_lowpoly/rig/demo_scene.blend', compress=True)
s.render.resolution_percentage = 50; s.eevee.taa_render_samples = 24
s.render.threads_mode = 'FIXED'; s.render.threads = 2
s.render.filepath = '/workspace/assets_lowpoly/rig/preview_rig_demo.png'
bpy.ops.render.render(write_still=True)
print('RIG DONE')
