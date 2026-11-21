"""Helpers for using the low-poly asset packs from a Blender (bpy) script.

    import sys; sys.path.insert(0, '/workspace/assets_lowpoly')
    import lp_assets as LP
    bro = LP.append_asset('characters', 'Brother', location=(0, 0, 0), rot_z=0)
    LP.set_expression(bro, 'worried')            # shape-key preset
    LP.pose(bro, {'upperarm.L': (-60, 0, 0)})     # bone rotations in degrees
    rob = LP.append_asset('characters', 'Robot', (0.9, 0.2, 0), rot_z=-20)
    LP.set_expression(rob, 'unimpressed'); LP.steam(rob, False)
    LP.append_asset('bunker', 'Bunker_Wall', (0, 1.6, 0))
    LP.apply_rig(target=(0.4, 0, 1.2))            # lights + vertical camera + fog + render settings
"""
import bpy, json, math, os
ROOT = os.path.dirname(os.path.abspath(__file__))
PACKS = ['characters', 'bunker', 'apartment', 'city', 'fx_props']

def list_assets(pack):
    return [a['name'] for a in json.load(open(f'{ROOT}/{pack}/assets.json'))]

def append_asset(pack, name, location=(0, 0, 0), rot_z=0.0, scale=1.0, collection=None, link=False):
    """Append one asset collection from <pack>.blend and place its top object. Returns the top object
    (armature for characters, mesh for props). Call repeatedly for copies."""
    path = f'{ROOT}/{pack}/{pack}.blend'
    with bpy.data.libraries.load(path, link=link) as (src, dst):
        if name not in src.collections:
            raise KeyError(f'{name} not in {pack}; have {list_assets(pack)}')
        dst.collections = [name]
    col = dst.collections[0]
    (collection or bpy.context.scene.collection).children.link(col)
    tops = [o for o in col.objects if o.parent is None]
    for o in tops:
        o.location = location; o.rotation_euler = (0, 0, math.radians(rot_z)); o.scale = (scale,) * 3
    return tops[0] if tops else None

def _face(top):
    n = top.get('face_mesh')
    return bpy.data.objects.get(n) if n else None

def set_expression(top, preset=None, frame=None, **keys):
    """Character face preset (see README) and/or explicit shape keys, e.g. set_expression(bro, 'happy', Blink=1).
    Pass frame= to keyframe it. Appended copies get .001 names; this follows the child mesh automatically."""
    face = next((c for c in top.children if c.type == 'MESH' and c.data.shape_keys and 'SteamPuff' not in c.name), None)
    if face is None: return
    vals = dict(json.loads(top.get('expressions', '{}')).get(preset, {})) if preset else {}
    vals.update(keys)
    for kb in face.data.shape_keys.key_blocks[1:]:
        kb.value = vals.get(kb.name, 0.0)
        if frame is not None: kb.keyframe_insert('value', frame=frame)

def pose(top, rots, frame=None):
    """rots: {bone: (x, y, z) degrees}. Bones: root hips spine head upperarm.L/R forearm.L/R thigh.L/R shin.L/R
    (robot: root body head hat upperarm.L/R forearm.L/R leg.L/R)."""
    for bn, r in rots.items():
        pb = top.pose.bones[bn]; pb.rotation_mode = 'XYZ'; pb.rotation_euler = [math.radians(a) for a in r]
        if frame is not None: pb.keyframe_insert('rotation_euler', frame=frame)

def steam(robot_top, on=True, frame=None):
    for c in robot_top.children:
        if 'SteamPuff' in c.name:
            c.hide_render = not on; c.hide_viewport = not on
            if frame is not None: c.keyframe_insert('hide_render', frame=frame); c.keyframe_insert('hide_viewport', frame=frame)

def apply_rig(target=(0, 0, 1.2), location=(0, 0, 0), fog=True, set_render=True):
    """Append the lighting + vertical camera rig and make it the scene camera. Returns dict of rig objects."""
    path = f'{ROOT}/rig/lighting_camera_rig.blend'
    with bpy.data.libraries.load(path) as (src, dst):
        dst.collections = ['RIG_Lighting_Camera']; dst.worlds = ['RIG_World']
    col = dst.collections[0]; bpy.context.scene.collection.children.link(col)
    s = bpy.context.scene; s.world = dst.worlds[0]
    objs = {o.name.split('.')[0]: o for o in col.objects}
    objs['RIG_Root'].location = location
    objs['CAM_Target'].location = target
    s.camera = objs['CAM_Vertical']
    if not fog: objs['FOG_Volume'].hide_render = True
    if set_render: vertical_render(s)
    return objs

def vertical_render(s=None, samples=32, fps=24, glare=True):
    s = s or bpy.context.scene
    s.render.engine = 'BLENDER_EEVEE_NEXT'; s.render.resolution_x = 1080; s.render.resolution_y = 1920; s.render.resolution_percentage = 100
    s.render.fps = fps; s.eevee.taa_render_samples = samples
    e = s.eevee
    for k, v in (('use_shadows', True), ('use_volumetric_shadows', True), ('volumetric_tile_size', '8'), ('volumetric_samples', 48),
                 ('volumetric_end', 40.0), ('use_gtao', True), ('gtao_distance', 0.6)):
        try: setattr(e, k, v)
        except Exception: pass
    s.view_settings.view_transform = 'AgX'
    try: s.view_settings.look = 'AgX - Punchy'
    except Exception: pass
    if glare:
        s.use_nodes = True; nt = s.node_tree
        for n in list(nt.nodes): nt.nodes.remove(n)
        rl = nt.nodes.new('CompositorNodeRLayers'); g = nt.nodes.new('CompositorNodeGlare')
        g.glare_type = 'FOG_GLOW'; g.quality = 'MEDIUM'; g.threshold = 0.9; g.size = 8; g.mix = -0.6
        el = nt.nodes.new('CompositorNodeEllipseMask'); el.width = 1.2; el.height = 1.0
        bl = nt.nodes.new('CompositorNodeBlur'); bl.size_x = 200; bl.size_y = 200
        mx = nt.nodes.new('CompositorNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 0.45
        out = nt.nodes.new('CompositorNodeComposite')
        nt.links.new(rl.outputs['Image'], g.inputs['Image']); nt.links.new(el.outputs['Mask'], bl.inputs['Image'])
        nt.links.new(g.outputs['Image'], mx.inputs[1]); nt.links.new(bl.outputs['Image'], mx.inputs[2]); nt.links.new(mx.outputs['Image'], out.inputs['Image'])
    return s

# ---------------- eye gaze ----------------
# The face presets only had LookLeft/LookRight/LookUp offsets and no way to aim the eyes, so with low camera angles the
# front-mounted pupils read as "staring at the ceiling". gaze() rotates each pupil (and its highlight) over the eyeball
# toward a world-space target, clamped so the pupil never leaves the eye white.
def _face_mesh(top):
    return next((c for c in top.children if c.type == 'MESH' and c.data.shape_keys and 'SteamPuff' not in c.name), None)

def _eye_data(face):
    """Eye whites / pupils found by material (EyeWhite, Pupil, EyeHighlight); split left/right by mesh-space x."""
    from mathutils import Vector
    me = face.data
    def idx(key): return {i for i, m in enumerate(me.materials) if m and key in m.name}
    wi, pi = idx('EyeWhite'), idx('Pupil') | idx('EyeHighlight')
    wv, pv = set(), set()
    for p in me.polygons:
        if p.material_index in wi: wv.update(p.vertices)
        elif p.material_index in pi: pv.update(p.vertices)
    eyes = {}
    for side, sgn in (('L', 1), ('R', -1)):
        w = [me.vertices[i].co for i in wv if me.vertices[i].co.x * sgn > 0]
        pup = [i for i in pv if me.vertices[i].co.x * sgn > 0]
        if not w or not pup: continue
        lo = Vector((min(c.x for c in w), min(c.y for c in w), min(c.z for c in w)))
        hi = Vector((max(c.x for c in w), max(c.y for c in w), max(c.z for c in w)))
        eyes[side] = dict(center=(lo + hi) / 2, rad=(hi - lo) / 2, pup=pup)
    return eyes

def gaze(top, target, name='Gaze', max_deg=32.0, frame=None, value=1.0, others_off=True):
    """Aim both pupils at a world-space point (Vector/tuple), e.g. a prop, another character's head, or the camera location.
    Creates/overwrites shape key `name`. Zeroes LookLeft/LookRight/LookUp. Pose the character first (uses the current pose)."""
    from mathutils import Vector, Matrix
    face = _face_mesh(top)
    if face is None: return
    bpy.context.view_layer.update()
    kbs = face.data.shape_keys.key_blocks
    for k in ('LookLeft', 'LookRight', 'LookUp'):
        if k in kbs:
            kbs[k].value = 0.0
            if frame is not None: kbs[k].keyframe_insert('value', frame=frame)
    if others_off:
        for kb in kbs:
            if kb.name.startswith('Gaze') and kb.name != name:
                kb.value = 0.0
                if frame is not None: kb.keyframe_insert('value', frame=frame)
    # rigid head deform: world = face.matrix_world @ (pb.matrix @ bone.matrix_local^-1) @ rest_co   (face parented to armature)
    pb = top.pose.bones['head']
    deform = top.matrix_world @ pb.matrix @ pb.bone.matrix_local.inverted() @ top.matrix_world.inverted() @ face.matrix_world
    inv = deform.inverted()
    tgt = inv @ Vector(target)
    basis = kbs[0].data
    kb = kbs.get(name) or face.shape_key_add(name=name, from_mix=False)
    for i, d in enumerate(kb.data): d.co = basis[i].co.copy()
    lim = math.radians(max_deg)
    for side, e in _eye_data(face).items():
        c, r = e['center'], e['rad']
        dirn = Vector(((tgt.x - c.x) / r.x, (tgt.y - c.y) / r.y, (tgt.z - c.z) / r.z)).normalized()
        fwd = Vector((0, -1, 0))   # characters face -Y
        ang = fwd.angle(dirn)
        if ang > lim:
            axis = fwd.cross(dirn).normalized(); dirn = Matrix.Rotation(lim, 3, axis) @ fwd
        rot = fwd.rotation_difference(dirn).to_matrix()
        for i in e['pup']:
            co = basis[i].co
            n = Vector(((co.x - c.x) / r.x, (co.y - c.y) / r.y, (co.z - c.z) / r.z))
            n = rot @ n
            kb.data[i].co = Vector((c.x + n.x * r.x, c.y + n.y * r.y, c.z + n.z * r.z))
    kb.value = value
    if frame is not None: kb.keyframe_insert('value', frame=frame)
    return kb
