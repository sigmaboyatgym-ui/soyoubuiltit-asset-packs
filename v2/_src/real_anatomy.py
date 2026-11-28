# Realistic low-poly anatomy pack for explainer videos (skull, brain, heart, body x-ray, coin).
import sys, math, json, random
sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
from v2lib import TEX, tmat
from mathutils import Vector, Euler, Matrix
import bpy

# refresh crunchy textures (self-contained)
# textures are written by gen_anatomy_tex.py (system python, not Blender)

reset(); PACK = 'real_anatomy'

bone  = T('A_Bone',  'v4_bone', 0.28)
boned = T('A_BoneD', 'v4_bone_dark', 0.30)
# almost-black sockets so the eyes read in a cutaway
sock  = T('A_Sock',  'v4_bone_dark', 0.35, tint=(0.35, 0.28, 0.22))
brn   = T('A_Brain', 'v4_brain', 0.14)
cer   = T('A_Cer',   'v4_cerebellum', 0.10)
hrt   = T('A_Heart', 'v4_heart', 0.12)
fat   = T('A_Fat',   'v4_heart_fat', 0.20)
coinm = T('A_Coin',  'v4_coin', 1.0)
coine = T('A_CoinE', 'v4_coin_edge', 0.5)
# artery / vessel: textured dark red with a little emission (stays saturated, not a white glow)
art   = T('A_Art',   'v4_heart', 0.18, emit=0.25, tint=(0.85, 0.2, 0.18))

def xray_mat():
    m = T('A_XrayB', 'v4_xray_body', 0.6)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Alpha'].default_value = 0.20
    b.inputs['Roughness'].default_value = 0.95
    try: b.inputs['Metallic'].default_value = 0.0
    except Exception:
        pass
    try: m.surface_render_method = 'BLENDED'
    except Exception:
        try: m.blend_method = 'BLEND'
        except Exception:
            pass
    try: m.show_transparent_back = False
    except Exception:
        pass
    return m

xbody = xray_mat()
# amygdala: black base so AgX keeps the orange, modest strength (no white clip)
amy_e = pure_emit('A_Amy', (1.0, 0.22, 0.04), 1.8)
ves_e = pure_emit('A_Ves', (0.95, 0.10, 0.05), 1.6)
ner_e = pure_emit('A_Ner', (0.95, 0.85, 0.35), 1.2)
# cooler vessel for pack preview of "calm" is not baked — scene keys the colour
blood_e = pure_emit('A_Blood', (1.0, 0.12, 0.04), 2.0)
aorta_m = art

def label_mat():
    key = 'RP_A_Label'
    if key in bpy.data.materials:
        return bpy.data.materials[key]
    m = bpy.data.materials.new(key)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    img = bpy.data.images.load(f'{TEX}/v4_amygdala_label.png')
    img.pack()
    t = nt.nodes.new('ShaderNodeTexImage')
    t.image = img
    t.interpolation = 'Closest'
    t.location = (-400, 200)
    nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    nt.links.new(t.outputs['Color'], b.inputs['Emission Color'])
    b.inputs['Emission Strength'].default_value = 0.85
    b.inputs['Roughness'].default_value = 1.0
    nt.links.new(t.outputs['Alpha'], b.inputs['Alpha'])
    try: m.surface_render_method = 'BLENDED'
    except Exception:
        try: m.blend_method = 'BLEND'
        except Exception:
            pass
    try: m.show_transparent_back = True
    except Exception:
        pass
    try: m.use_backface_culling = False
    except Exception:
        pass
    m.diffuse_color = (1, 0.9, 0.6, 1)
    return m

def root_of(name, parts, note, cat='prop', measure=None, origin='base'):
    """Parent parts to an empty, ground to z=0 if origin=='base', register."""
    root = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(root)
    root.empty_display_type = 'PLAIN_AXES'
    root.empty_display_size = 0.08
    for o in parts:
        mw = o.matrix_world.copy()
        o.parent = root
        o.matrix_world = mw
    bpy.context.view_layer.update()
    if origin == 'base':
        zs = []
        for o in parts:
            if o.type != 'MESH':
                continue
            mw = o.matrix_world
            for v in o.data.vertices:
                zs.append((mw @ v.co).z)
        if zs:
            off = min(zs)
            for o in parts:
                o.location.z -= off
    if measure:
        root['lp_measure_frame'] = measure
    register(name, root, cat, note)
    return root

def hollow(o, thick=0.013):
    m = o.modifiers.new('Sol', 'SOLIDIFY')
    m.thickness = thick
    m.offset = 0.0
    m.use_rim = True
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.object.modifier_apply(modifier=m.name)
    o.select_set(False)
    return o

def orient(o, direction, axis='Z'):
    """Rotate object so `axis` points along world `direction`."""
    d = Vector(direction)
    if d.length < 1e-8:
        return o
    d.normalize()
    up = Vector((0, 0, 1)) if axis == 'Z' else Vector((0, 1, 0))
    if abs(d.dot(up)) > 0.95:
        up = Vector((1, 0, 0))
    q = d.to_track_quat(axis, 'X' if abs(d.z) > 0.9 else 'Z')
    # simpler: track -Y / Z with to_track_quat
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    return o


# ---------------- SKULL ----------------
def make_vault():
    """Cranium shell: rounded vault, brow, zygomatic arches. Hollow so a cutaway shows a cavity."""
    P = []
    # main vault
    P.append(ico(0.100, (0, 0.005, 0.128), bone, 2, (0.95, 1.18, 1.06)))
    # forehead / frontal
    P.append(ico(0.062, (0, -0.045, 0.168), bone, 1, (0.95, 0.72, 0.52)))
    # brow ridge
    P.append(cube((0.145, 0.038, 0.028), (0, -0.092, 0.158), m=bone, bevel=0.007))
    # occiput
    P.append(ico(0.055, (0, 0.095, 0.110), bone, 1, (1.15, 0.70, 0.85)))
    # temples
    P.append(ico(0.032, (-0.082, -0.025, 0.125), bone, 1, (0.8, 0.75, 0.9)))
    P.append(ico(0.032, ( 0.082, -0.025, 0.125), bone, 1, (0.8, 0.75, 0.9)))
    # zygomatic arches
    P.append(cyl(0.009, 0.078, (-0.095, -0.015, 0.108), (R(90), 0, R(16)), bone, 6))
    P.append(cyl(0.009, 0.078, ( 0.095, -0.015, 0.108), (R(90), 0, R(-16)), bone, 6))
    # maxilla / midface (around the nasal cavity)
    P.append(cube((0.078, 0.055, 0.048), (0, -0.072, 0.058), m=bone, bevel=0.007))
    # nasal bone
    P.append(cube((0.022, 0.040, 0.042), (0, -0.108, 0.118), rot=(R(14), 0, 0), m=bone, bevel=0.004))
    v = join(P, 'VaultTmp', origin=None)
    return hollow(v, 0.013)

def jaw_and_face():
    P = []
    # nasal opening (dark)
    P.append(ico(0.016, (0, -0.112, 0.092), sock, 1, (0.65, 0.5, 1.05)))
    # eye sockets — deep, dark, clearly recessed
    for x in (-0.038, 0.038):
        P.append(ico(0.028, (x, -0.092, 0.128), sock, 1, (1.05, 0.62, 0.92)))
        # socket rim
        P.append(cyl(0.030, 0.010, (x, -0.078, 0.128), (R(90), 0, 0), bone, 8, r2=0.024))
    # upper teeth
    for x in [-0.030, -0.022, -0.014, -0.006, 0.006, 0.014, 0.022, 0.030]:
        P.append(cube((0.006, 0.007, 0.010), (x, -0.098, 0.038), m=bone))
    # mandible
    P.append(cube((0.082, 0.052, 0.030), (0, -0.058, 0.016), m=bone, bevel=0.005))
    P.append(cube((0.018, 0.052, 0.074), (-0.050, -0.038, 0.042), rot=(0, R(-12), 0), m=bone, bevel=0.004))
    P.append(cube((0.018, 0.052, 0.074), ( 0.050, -0.038, 0.042), rot=(0, R(12), 0), m=bone, bevel=0.004))
    P.append(ico(0.020, (0, -0.092, 0.010), bone, 1, (1.15, 0.8, 0.7)))
    # lower teeth
    for x in [-0.024, -0.016, -0.008, 0.0, 0.008, 0.016, 0.024]:
        P.append(cube((0.006, 0.007, 0.009), (x, -0.088, 0.030), m=bone))
    # foramen magnum ring
    P.append(cyl(0.022, 0.010, (0, 0.028, 0.004), (0, 0, 0), boned, 8, r2=0.013))
    return P

def build_skull(name, do_cut=False, note=''):
    vault = make_vault()
    parts = [vault] + jaw_and_face()
    o = join(parts, name, origin='base')
    if do_cut:
        bpy.context.view_layer.update()
        # open the right-front quarter of the vault so a Brain reads from a 3/4 +X,-Y camera
        cut(o, lambda c: not (c.x > 0.000 and c.y < 0.070 and c.z > 0.048))
    register(name, o, 'prop', note)
    return o

sk = build_skull('Skull', False,
    'stylized low-poly human skull, hollow ~22 cm, faces -Y, origin at the base (foramen). Ivory bone texture, dark recessed sockets. Pair with Brain (sits in the cavity).')
skc = build_skull('Skull_Cutaway', True,
    'hollow skull with the right-front quarter of the vault removed so a Brain reads from a 3/4 front-right camera. Origin at the base, faces -Y. Dark eye sockets.')


# ---------------- BRAIN ----------------
def gyri(center, rx, ry, rz, mat, n=12, seed=1):
    """Elongated fold ridges on an ellipsoid hemisphere."""
    rr = random.Random(seed)
    out = []
    for i in range(n):
        # point on ellipsoid (avoid the very bottom)
        z = rr.uniform(-0.15, 0.85)
        th = (i / n) * 2 * math.pi + rr.uniform(-0.25, 0.25)
        rxy = math.sqrt(max(0.05, 1.0 - z * z))
        loc = Vector((
            center[0] + math.cos(th) * rx * rxy * 0.92,
            center[1] + math.sin(th) * ry * rxy * 0.92,
            center[2] + z * rz,
        ))
        # elongate along a roughly horizontal tangent
        length = 0.028 + rr.uniform(0, 0.016)
        o = ico(0.011, loc, mat, 1, (0.55, 1.8 + rr.uniform(0, 0.5), 0.5))
        # yaw so the long axis follows the tangent
        o.rotation_euler = Euler((rr.uniform(-0.3, 0.3), 0, th + math.pi / 2))
        out.append(o)
    return out

def brain_parts():
    P = []
    # hemispheres
    hemiL = ico(0.056, (-0.032, 0.006, 0.042), brn, 2, (0.95, 1.18, 0.92))
    hemiR = ico(0.056, ( 0.032, 0.006, 0.042), brn, 2, (0.95, 1.18, 0.92))
    P += [hemiL, hemiR]
    P += gyri((-0.032, 0.006, 0.042), 0.053, 0.066, 0.051, brn, 11, seed=3)
    P += gyri(( 0.032, 0.006, 0.042), 0.053, 0.066, 0.051, brn, 11, seed=4)
    # frontal poles
    P.append(ico(0.030, (-0.026, -0.052, 0.032), brn, 1, (0.95, 0.82, 0.72)))
    P.append(ico(0.030, ( 0.026, -0.052, 0.032), brn, 1, (0.95, 0.82, 0.72)))
    # temporal lobes
    P.append(ico(0.028, (-0.055, -0.008, 0.004), brn, 1, (0.82, 1.05, 0.70)))
    P.append(ico(0.028, ( 0.055, -0.008, 0.004), brn, 1, (0.82, 1.05, 0.70)))
    # cerebellum — finer folds via texture
    P.append(ico(0.034, (0, 0.058, -0.006), cer, 2, (1.22, 0.82, 0.70)))
    # brainstem
    P.append(cyl(0.010, 0.048, (0, 0.022, -0.032), (R(18), 0, 0), boned, 6))
    # midline gap (dark)
    P.append(cube((0.005, 0.092, 0.072), (0, 0.0, 0.038), m=boned))
    # left amygdala — almond, slightly oversized so it reads, in the left temporal area
    # (visible through the right-front cutaway from a 3/4 camera if we also see past the midline)
    amy = ico(0.020, (-0.018, -0.030, 0.010), amy_e, 1, (1.45, 0.80, 0.78))
    amy.name = 'Amygdala'
    P.append(amy)
    amyR = ico(0.015, (0.018, -0.030, 0.010), amy_e, 1, (1.45, 0.80, 0.78))
    amyR.name = 'Amygdala_R'
    P.append(amyR)
    return P, amy

bp, amy_mesh = brain_parts()
tgt = bpy.data.objects.new('Amygdala_Target', None)
bpy.context.scene.collection.objects.link(tgt)
tgt.empty_display_type = 'SPHERE'
tgt.empty_display_size = 0.01
tgt.location = Vector((-0.018, -0.030, 0.010))
bp.append(tgt)

# diagram label: a true XZ plane (faces -Y) with 0-1 UVs so AMYGDALA reads cleanly
def plane_xz(name, w, h, loc, m):
    me = bpy.data.meshes.new(name)
    hw, hh = w / 2, h / 2
    # winding (0, 3, 2, 1) so the normal faces -Y (toward a front camera)
    me.from_pydata([(-hw, 0, -hh), (hw, 0, -hh), (hw, 0, hh), (-hw, 0, hh)], [], [(0, 3, 2, 1)])
    me.update()
    uv = me.uv_layers.new(name='UVMap')
    # loops: v0 lb, v3 lt, v2 rt, v1 rb
    uv.data[0].uv = (0, 0); uv.data[1].uv = (0, 1)
    uv.data[2].uv = (1, 1); uv.data[3].uv = (1, 0)
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    o.location = Vector(loc)
    o.data.materials.append(m)
    return o
lbl = plane_xz('Amygdala_Label', 0.092, 0.024, (-0.012, -0.078, 0.036), label_mat())
# yaw a little toward a 3/4 +X,-Y camera
lbl.rotation_euler = Euler((0, 0, R(22)))
bp.append(lbl)

brain = root_of('Brain', bp,
    'low-poly brain with visible gyri, cerebellum, brainstem, a glowing left amygdala (child mesh Amygdala + empty Amygdala_Target) and a child plane Amygdala_Label. ~16 cm. Origin at the base. Sit it inside Skull, centre near z=0.10 of the skull.',
    origin='base')


# ---------------- HEART ----------------
def key_scale(o, keys):
    for f, s in keys:
        o.scale = (s, s, s) if not isinstance(s, tuple) else s
        o.keyframe_insert('scale', frame=f)
        if o.animation_data and o.animation_data.action:
            for fc in o.animation_data.action.fcurves:
                for k in fc.keyframe_points:
                    k.interpolation = 'BEZIER'
                    k.handle_left_type = k.handle_right_type = 'AUTO'

# aorta centreline in heart-local coords (before grounding). After root_of(base)
# the whole heart shifts so min z = 0; we'll store the path on the root after.
AORTA_PATH = [
    [0.000,  0.000, 0.128],
    [0.000,  0.005, 0.168],
    [0.010,  0.040, 0.200],
    [0.030,  0.072, 0.188],
    [0.042,  0.078, 0.145],
    [0.038,  0.055, 0.090],
]

def heart_parts():
    P = []
    # left ventricle (larger) with a pointed apex down and slightly to +X (character's right)
    body = ico(0.052, (-0.008, 0.000, 0.072), hrt, 2, (0.92, 0.78, 1.22), rot=(R(14), R(-16), R(-8)))
    body.name = 'Heart_Body'
    P.append(body)
    # right ventricle bulge (front)
    P.append(ico(0.038, (0.028, -0.016, 0.068), hrt, 1, (0.85, 0.78, 1.05), rot=(R(10), 0, 0)))
    # apex
    P.append(ico(0.026, (0.012, 0.002, 0.018), hrt, 1, (0.70, 0.62, 1.15), rot=(R(22), R(-12), 0)))
    # atria
    P.append(ico(0.026, (-0.022, 0.012, 0.122), hrt, 1, (1.05, 0.85, 0.72)))
    P.append(ico(0.024, ( 0.032, 0.000, 0.120), hrt, 1, (1.05, 0.85, 0.72)))
    # fat along the anterior sulcus
    P.append(cyl(0.007, 0.075, (0.006, -0.030, 0.072), (R(68), R(-18), 0), fat, 6))
    # aorta arch (candy-cane, readable)
    ao = tube([Vector(p) for p in AORTA_PATH],
              [0.011, 0.012, 0.011, 0.010, 0.010, 0.009],
              aorta_m, sides=8, cap=('flat', 'flat'))
    ao.name = 'Aorta'
    P.append(ao)
    # pulmonary trunk
    P.append(tube([
        Vector((0.018, -0.012, 0.118)),
        Vector((0.030, -0.022, 0.150)),
        Vector((0.052, -0.008, 0.158)),
    ], [0.007, 0.007, 0.006], aorta_m, sides=6, cap=('flat', 'flat')))
    # vena cava (darker, no glow)
    P.append(cyl(0.009, 0.048, (0.002, 0.032, 0.150), (0, 0, 0), boned, 6))
    P.append(cyl(0.009, 0.038, (0.002, 0.032, 0.022), (0, 0, 0), boned, 6))
    # coronary twigs
    P.append(cyl(0.003, 0.042, (-0.022, -0.024, 0.080), (R(58), 0, R(-22)), ves_e, 5))
    P.append(cyl(0.003, 0.032, ( 0.022, -0.020, 0.090), (R(48), 0, R(28)), ves_e, 5))
    return P

hp = heart_parts()
heart = root_of('Heart', hp,
    'low-poly anatomical heart (~14 cm) with a clear aorta arch, atria, ventricles and a baked lub-dub beat (24-frame cycle at 30 fps, ~75 bpm). Scale the action or change fps to go faster. Origin at the base. Apex points down and slightly to the character\'s right. Custom prop flow_path is the aorta centreline in root-local metres (for blood-particle shots).',
    measure=10, origin='base')
beats = []
for c in range(0, 73, 24):
    beats += [(c + 1, 1.0), (c + 6, 1.11), (c + 10, 1.0), (c + 14, 1.055), (c + 24, 1.0)]
key_scale(heart, beats)
if heart.animation_data and heart.animation_data.action:
    heart.animation_data.action.use_fake_user = True
    try:
        heart.animation_data.action.use_frame_range = True
        heart.animation_data.action.frame_start = 1
        heart.animation_data.action.frame_end = 73
    except Exception:
        pass
# flow_path: aorta points, shifted by the same z-grounding as the parts
bpy.context.view_layer.update()
# parts were shifted by -minz; AORTA_PATH was in pre-ground coords. Recover offset from Aorta object.
ao = next((c for c in heart.children_recursive if c.name.startswith('Aorta')), None)
# store path in root-local: after parenting+grounding, world of a path point ≈ root.matrix @ local
# We recorded pre-ground points; grounding subtracted minz from each part.location.z.
# Easier: convert AORTA_PATH by the heart's world after update, into root local.
# After root_of, heart is at origin, parts already grounded. Estimate minz from the original ungrounded apex (~0.018 - radius).
# Recompute: take current Aorta bbox and also just shift z by whatever the root did.
# We'll set flow_path by transforming original points with the Aorta's parent (heart) after measuring a known point.
# Practical: use the AORTA_PATH z's plus the current heart-local positions of the aorta mesh vertices' centroid path.
# Simplest reliable: store AORTA_PATH and also the z offset applied (min of original parts).
# root_of subtracted min(zs) from each part.location.z. Original min z of heart parts is near the apex bottom ≈ 0.018-0.026*1.15/2 ≈ 0.003.
heart['flow_path'] = json.dumps(AORTA_PATH)  # will adjust below
# measure a world-z of first path marker by placing a temporary empty? Instead, compute offset:
# After grounding, the apex ico sits on z≈0. Measure heart children min z (should be ~0) vs original.
# I'll bake flow_path in heart-local by converting world samples.
# Place temporary verts: use the path points as if they were shifted the same as parts (location.z -= off).
# We don't have `off` handy. Compute off as (original ungrounded min z). Approximate by:
zs_guess = 0.0  # after root_of, path must also be shifted. Let's measure Aorta world verts.
if ao:
    mw = ao.matrix_world
    zs = [(mw @ v.co).z for v in ao.data.vertices]
    xs = [(mw @ v.co).x for v in ao.data.vertices]
    # build a coarse path from the mesh itself — sort verts by a parameter along the arch (z then y)
    pts = sorted(((mw @ v.co) for v in ao.data.vertices), key=lambda p: (p.z + p.y * 0.5, p.x))
    # too messy. Keep designed path and shift z so the first point matches the aorta's lowest-top.
# After parenting to heart at origin, part local ≈ world. Aorta was built at AORTA_PATH then location.z -= off.
# off = min original z of ALL heart meshes. Let's set a conservative off by comparing first path z to aorta max z.
bpy.context.view_layer.update()
# Read one aorta vertex high point
if ao:
    worlds = [ao.matrix_world @ v.co for v in ao.data.vertices]
    # designed first point should sit near the aorta start (top of ventricles). Shift designed path by (0,0,-off)
    # Infer off: designed min z among heart parts. Apex ico r=0.026 scale z=1.15 at z=0.018 → bottom ≈ 0.018-0.030= -0.012
    # If current min z of all heart meshes is ~0, off ≈ that original min.
    allz = []
    for o in heart.children_recursive:
        if o.type != 'MESH':
            continue
        mw = o.matrix_world
        allz.extend((mw @ v.co).z for v in o.data.vertices)
    # current path should be AORTA_PATH with z' = z - (designed_min - current_min) wait
    # After shift, a designed point (x,y,z) is now (x,y,z-off) in world, with off such that min=0.
    # We don't know off exactly, but current_min ≈ 0 and designed points are in the same frame as the meshes were built,
    # so z_local = z_designed - (designed_min_z - 0). designed_min is unknown.
    # Infer off from Aorta: designed last/first point vs current aorta centroid of first/last.
    # Use current aorta bounds to remap.
    # I'll just store points sampled along the aorta mesh by walking the tube's vertex rings — skip.
    # PRACTICAL: store designed path and a z_shift custom prop computed as:
    #   z_shift = (current world z of aorta highest verts) - designed max z
    # designed max z ≈ 0.200, current highest should be 0.200-off.
    z_shift = max(p.z for p in worlds) - max(p[2] for p in AORTA_PATH)
    path = [[p[0], p[1], p[2] + z_shift] for p in AORTA_PATH]
    heart['flow_path'] = json.dumps(path)
    print('FLOW_PATH', path, 'z_shift', z_shift)


# ---------------- BODY X-RAY ----------------
def body_parts():
    """Semi-transparent 1.79 m human silhouette (victim proportions) with vessels, nerves and a heart."""
    P = []
    # head / neck
    hd = ico(0.092, (0.00, 0.020, 1.695), xbody, 2, (0.88, 1.00, 1.12))
    hd.name = 'Xray_Head'
    P.append(hd)
    P.append(cyl(0.042, 0.085, (0.00, 0.015, 1.575), m=xbody, seg=8))
    # torso — shoulders, chest, waist, pelvis (human taper, not a box stack)
    P.append(ico(0.145, (0.00, 0.015, 1.470), xbody, 1, (1.55, 0.62, 0.42)))   # shoulders
    P.append(ico(0.125, (0.00, 0.020, 1.300), xbody, 1, (1.12, 0.62, 0.95)))   # chest
    P.append(ico(0.100, (0.00, 0.015, 1.080), xbody, 1, (1.05, 0.62, 0.70)))   # waist
    P.append(ico(0.115, (0.00, 0.010, 0.930), xbody, 1, (1.18, 0.68, 0.55)))   # pelvis
    # arms: upper + forearm + hand, slightly hanging
    # left
    P.append(cyl(0.040, 0.300, (-0.230, 0.000, 1.300), (0, R(16), 0), xbody, 6))
    P.append(cyl(0.032, 0.280, (-0.320, 0.010, 1.040), (0, R(12), 0), xbody, 6))
    hl = ico(0.038, (-0.385, 0.015, 0.880), xbody, 1, (1.15, 0.70, 0.55))
    hl.name = 'Xray_Hand.L'
    P.append(hl)
    # right
    P.append(cyl(0.040, 0.300, ( 0.230, 0.000, 1.300), (0, R(-16), 0), xbody, 6))
    P.append(cyl(0.032, 0.280, ( 0.320, 0.010, 1.040), (0, R(-12), 0), xbody, 6))
    hr = ico(0.038, ( 0.385, 0.015, 0.880), xbody, 1, (1.15, 0.70, 0.55))
    hr.name = 'Xray_Hand.R'
    P.append(hr)
    # legs: thigh + shin + foot
    P.append(cyl(0.055, 0.430, (-0.090, 0.000, 0.690), m=xbody, seg=6))
    P.append(cyl(0.045, 0.420, (-0.090, 0.000, 0.280), m=xbody, seg=6))
    P.append(cyl(0.055, 0.430, ( 0.090, 0.000, 0.690), m=xbody, seg=6))
    P.append(cyl(0.045, 0.420, ( 0.090, 0.000, 0.280), m=xbody, seg=6))
    P.append(cube((0.085, 0.190, 0.050), (-0.090, -0.045, 0.028), m=xbody, bevel=0.012))
    P.append(cube((0.085, 0.190, 0.050), ( 0.090, -0.045, 0.028), m=xbody, bevel=0.012))

    # --- heart inside the chest (anatomical-ish, glowing) ---
    hg = ico(0.055, (0.020, 0.030, 1.265), ves_e, 1, (0.85, 0.65, 1.10), rot=(R(12), R(-15), 0))
    hg.name = 'Xray_Heart'
    P.append(hg)
    P.append(ico(0.028, (0.045, 0.010, 1.230), ves_e, 1, (0.8, 0.7, 1.0)))  # right ventricle hint

    # --- vessels ---
    # aorta arch + descending
    P.append(tube([
        Vector((0.020, 0.030, 1.320)),
        Vector((0.000, 0.035, 1.470)),
        Vector((0.000, 0.040, 1.530)),
        Vector((-0.015, 0.025, 1.450)),
        Vector((0.000, 0.020, 1.200)),
        Vector((0.000, 0.015, 0.980)),
    ], [0.015, 0.014, 0.013, 0.014, 0.013, 0.012], ves_e, sides=6, cap=('flat', 'flat')))
    # carotids
    P.append(cyl(0.007, 0.250, (-0.022, 0.015, 1.600), (0, R(-8), 0), ves_e, 5))
    P.append(cyl(0.007, 0.250, ( 0.022, 0.015, 1.600), (0, R(8), 0), ves_e, 5))
    # subclavian / arms
    P.append(cyl(0.006, 0.300, (-0.230, 0.000, 1.310), (0, R(16), 0), ves_e, 5))
    P.append(cyl(0.005, 0.260, (-0.320, 0.010, 1.050), (0, R(12), 0), ves_e, 5))
    P.append(cyl(0.006, 0.300, ( 0.230, 0.000, 1.310), (0, R(-16), 0), ves_e, 5))
    P.append(cyl(0.005, 0.260, ( 0.320, 0.010, 1.050), (0, R(-12), 0), ves_e, 5))
    # iliacs / legs
    P.append(cyl(0.008, 0.400, (-0.090, 0.015, 0.700), m=ves_e, seg=5))
    P.append(cyl(0.007, 0.380, (-0.090, 0.015, 0.300), m=ves_e, seg=5))
    P.append(cyl(0.008, 0.400, ( 0.090, 0.015, 0.700), m=ves_e, seg=5))
    P.append(cyl(0.007, 0.380, ( 0.090, 0.015, 0.300), m=ves_e, seg=5))

    # --- nerves (spine + roots) ---
    P.append(cyl(0.010, 0.700, (0.000, 0.055, 1.250), m=ner_e, seg=5))
    P.append(cyl(0.006, 0.160, (0.000, 0.040, 1.640), m=ner_e, seg=5))
    for z, dx in ((1.480, 0.090), (1.320, 0.100), (1.160, 0.095), (1.000, 0.100)):
        P.append(cyl(0.004, 0.110, (-dx * 0.5, 0.055, z), (0, R(65), 0), ner_e, 4))
        P.append(cyl(0.004, 0.110, ( dx * 0.5, 0.055, z), (0, R(-65), 0), ner_e, 4))
    return P

bx = root_of('Body_Xray', body_parts(),
    'semi-transparent 1.79 m standing human silhouette (victim proportions) with glowing vessels, a chest heart (child Xray_Heart) and yellow spinal nerves. Hands are Xray_Hand.L / Xray_Hand.R (jitter these for a tremor). Faces -Y, origin at the feet. Key emission colour from red to blue to show the stress response calming.',
    origin='base')


# ---------------- COIN ----------------
c_body = cyl(0.014, 0.0022, (0, 0, 0), m=coine, seg=16)
f1 = fit_uv(cyl(0.0136, 0.0004, (0, 0,  0.0013), m=coinm, seg=16), 'xy')
f2 = fit_uv(cyl(0.0136, 0.0004, (0, 0, -0.0013), m=coinm, seg=16), 'xy')
rim = cyl(0.0142, 0.0020, (0, 0, 0), m=coine, seg=16, r2=0.0134)
coin = root_of('Coin', [c_body, f1, f2, rim],
    'stylized gold coin (not real currency), 28 mm, star emblem, origin at the centre. Spin on local X or Y for a falling-coin shot.',
    origin='center')


items = default_items()
for it in items:
    if it['label'] in ('Skull', 'Skull_Cutaway', 'Brain', 'Heart', 'Coin'):
        it['view'] = (0.7, -1.0, 0.35)
        it['pad'] = 1.18
    if it['label'] == 'Heart':
        def _prep(fr=10):
            bpy.context.scene.frame_set(fr)
        it['prep'] = _prep
    if it['label'] == 'Body_Xray':
        it['view'] = (0.85, -2.2, 0.55)
        it['pad'] = 1.08
    if it['label'] == 'Coin':
        it['view'] = (0.8, -1.0, 0.6)
        it['pad'] = 1.4
    if it['label'] == 'Brain':
        it['view'] = (0.55, -0.85, 0.28)
        it['pad'] = 1.22
finish_pack(PACK, items,
    'Realistic low-poly: Anatomy',
    'Stylized skull (dark sockets, hollow cutaway), brain with visible folds, a glowing amygdala and AMYGDALA label, anatomical heart with aorta and a baked beat, a translucent human-silhouette body with vessels and nerves, and a spinning coin. Same faceted crunchy PS1 look as the other real_* packs. Built for explainer cutaways (danger response, heart rate, tunnel vision, time slowing).',
    usage=[
        'import sys; sys.path.insert(0, "/workspace/assets_v2"); import v2_assets as V',
        'sk = V.append_asset("real_anatomy", "Skull_Cutaway")',
        'br = V.append_asset("real_anatomy", "Brain", location=(0, 0.01, 0.08))',
        'ht = V.append_asset("real_anatomy", "Heart")  # beat is baked on the root; speed up with action scale or fps',
        'The Brain child mesh Amygdala (and empty Amygdala_Target) is the zoom target; Amygdala_Label is the diagram caption.',
        'Body_Xray child Xray_Heart is the chest glow; Xray_Hand.L / Xray_Hand.R can be jittered. Heart["flow_path"] is the aorta centreline in root-local metres.',
    ],
    cols=3, res=220)
print('ANATOMY_PACK_DONE')
