"""Helpers for the v2 asset packs (realistic PS1-style + cartoon). Same API as realpoly_assets / lp_assets.

    import sys; sys.path.insert(0, '/workspace/assets_v2')
    import v2_assets as V
    cat = V.append_asset('real_characters', 'Cat_Tabby', (0, 0, 0), rot_z=180)
    V.pose(cat, 'loaf'); V.pose(cat, 'look_left', add=True)   # presets in the pack README, or {bone: (x, y, z) deg}
    V.set_expression(cat, 'slow_blink')                       # shape keys + Blink/Wide on the lid bones
    V.gaze(cat, (0.5, -1, 0.3))                                # aim both eye bones at a world point / object
    bro = V.append_asset('toon_characters', 'Brother', (1, 0, 0)); V.set_expression(bro, 'grin')
    V.walk(cat, start=1, cycles=3)                             # keyframed walk cycle (cats, dog, humans, robot)
    car = V.append_asset('toon_vehicles', 'Toon_Car'); V.spin_wheels(car, 1, 48, metres=6)
    V.set_pixel_filter('Closest'); V.render_setup(); V.ps1_upscale('/tmp/a.png', '/tmp/a_1080.png')
Units: 1 Blender unit = 1 metre, Z up, characters/vehicles face -Y, origins at the base centre (floors: top surface at z=0).
"""
import json, math, os
try:
    import bpy
    from mathutils import Euler, Vector, Quaternion, Matrix
except ImportError:   # plain python: only ps1_upscale / caption are usable
    bpy = None
ROOT = os.path.dirname(os.path.abspath(__file__))
PACKS = ['real_characters', 'real_characters2', 'real_animals', 'real_kitchen', 'real_bathroom', 'real_backyard', 'real_garage', 'real_office',
         'real_livingroom', 'real_kidsbedroom', 'real_porch', 'real_store', 'real_street_night',
         'toon_characters', 'toon_classroom', 'toon_grocery', 'toon_desert', 'toon_vehicles']
PACKS_V4 = ['real_zombies', 'real_robbers', 'real_weapons_props', 'real_fx', 'real_abandoned_mall', 'real_abandoned_shops', 'real_bunker', 'real_anatomy', 'real_pets_gear', 'real_nature', 'real_weather_fx', 'real_hospital', 'real_school', 'real_body_science', 'real_space', 'real_apocalypse_extras']
PACKS += [p for p in PACKS_V4 if os.path.isdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), p))]
CAPTION_FONT = '/usr/share/fonts/truetype/sand-box/google/Archivo Black/ArchivoBlack-Regular.ttf'

def list_assets(pack=None):
    if pack is None: return {p: list_assets(p) for p in PACKS}
    A = json.load(open(f'{ROOT}/{pack}/assets.json'))
    return [a['name'] for a in A] if isinstance(A, list) else list(A)

def append_asset(pack, name, location=(0, 0, 0), rot_z=0.0, scale=1.0, collection=None, link=False):
    """Append one asset collection from <pack>.blend and place its top object (armature for characters).
    Returns the top object. Call again for more copies (names get .001 ...)."""
    path = f'{ROOT}/{pack}/{pack}.blend'
    with bpy.data.libraries.load(path, link=link) as (src, dst):
        if name not in src.collections:
            raise KeyError(f'{name} not in {pack}; have {list_assets(pack)}')
        dst.collections = [name]
    col = dst.collections[0]
    (collection or bpy.context.scene.collection).children.link(col)
    tops = [o for o in col.objects if o.parent is None]
    for o in col.all_objects:
        o.hide_render = False; o.hide_viewport = False
    for o in tops:
        o.location = location; o.rotation_euler = (0, 0, math.radians(rot_z)); o.scale = (scale,) * 3
    return tops[0] if tops else None

# ---------------- posing ----------------
def _bone_quat(arm, bone, rot_deg):
    Rb = arm.data.bones[bone].matrix_local.to_3x3()
    Rw = Euler([math.radians(a) for a in rot_deg], 'XYZ').to_matrix()
    return (Rb.inverted() @ Rw @ Rb).to_quaternion()

def presets(top):
    return json.loads(top.get('poses', '{}'))

def pose(top, preset, frame=None, add=False):
    """preset: name from presets(top) or {bone: (rx, ry, rz)} / {bone: {'rot':..,'loc':..,'scale':..}}.
    Rotations are degrees about WORLD axes at the rest pose (-X pitches a bone forward/up, +Z turns it to the
    character's left when it faces -Y). add=True layers on top of the current pose (e.g. 'sit' then 'look_left').
    Cat presets: stand sit lie lie_side look_left look_right look_up look_down.
    Human presets: stand stand_relaxed sit lie_back lie_sleep hold_phone point look_left/right/up/down."""
    p = presets(top).get(preset) if isinstance(preset, str) else preset
    if p is None: raise KeyError(f'{preset}; have {list(presets(top))}')
    if not add:
        for pb in top.pose.bones:
            pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
    for bn, v in p.items():
        if bn not in top.pose.bones: continue
        pb = top.pose.bones[bn]; pb.rotation_mode = 'QUATERNION'
        if not isinstance(v, dict): v = {'rot': v}
        if 'rot' in v:
            q = _bone_quat(top, bn, v['rot'])
            pb.rotation_quaternion = (pb.rotation_quaternion @ q) if add else q
        if 'loc' in v:
            l = top.data.bones[bn].matrix_local.to_3x3().inverted() @ Vector(v['loc'])
            pb.location = (pb.location + l) if add else l
        if 'scale' in v: pb.scale = v['scale']
    if frame is not None: key_pose(top, frame)

def key_pose(top, frame):
    for pb in top.pose.bones:
        pb.keyframe_insert('rotation_quaternion', frame=frame); pb.keyframe_insert('location', frame=frame); pb.keyframe_insert('scale', frame=frame)

def look(top, yaw=0, pitch=0, frame=None):
    """Turn a character's head: yaw + = its left, pitch + = down (degrees). Layers on the current pose."""
    split = {'neck': 0.4, 'head': 0.6} if 'neck' in top.pose.bones else {'head': 1.0}
    pose(top, {b: (pitch * f, 0, yaw * f) for b, f in split.items()}, frame=frame, add=True)

def walk(top, start=1, cycles=4, base='stand', speed=1.0):
    """Keyframe the cat walk cycle (24 f per cycle at speed 1) and move the cat forward along its facing (-Y local).
    Humans: simple arm/leg swing walk with the same call."""
    W = json.loads(top.get('walk', '{}') or '{}') or {'frames': 30, 'stride_m': 1.3, 'amp': 22, 'phase': {'L': 0, 'R': 0.5}, 'bob': 0.02}
    if W.get('cycle'):   # v4: alternating pose cycle (e.g. zombie crawler)
        return pose_cycle(top, W['cycle'], start=start, cycles=cycles, frames=W.get('frames', 28) / speed, stride_m=W.get('stride_m', 0.4))
    if base == 'stand' and W.get('base') in presets(top): base = W['base']   # v4: e.g. zombie 'shamble'
    F = W['frames'] / speed; amp = W['amp']; kind = top.get('rp_kind', 'cat')
    fwd = top.rotation_euler.to_matrix() @ Vector((0, -1, 0)); fwd.z = 0; fwd.normalize()
    p0 = top.location.copy()
    steps = 8
    for c in range(cycles):
        for i in range(steps):
            t = i / steps; fr = start + (c + t) * F
            pose(top, base)
            rot = {}
            if kind in ('cat', 'dog', 'quadruped'):
                for leg, ph in W['phase'].items():
                    a = math.sin(2 * math.pi * (t + ph))
                    lift = max(0.0, math.cos(2 * math.pi * (t + ph)))
                    rot[f'leg.{leg}'] = (-amp * a, 0, 0)
                    rot[f'paw.{leg}'] = ((35 if leg[0] == 'F' else -35) * lift * -1, 0, 0)
                rot['tail1'] = (-15, 0, W.get('tail_sway', 10) * math.sin(2 * math.pi * t))
                rot['tail2'] = (0, 0, W.get('tail_sway', 10) * math.sin(2 * math.pi * t - 0.8))
                rot['head'] = (3 * math.sin(4 * math.pi * t), 0, 0)
                rot['root'] = {'loc': (0, 0, W['bob'] * abs(math.sin(2 * math.pi * t)))}
            else:
                for side, ph in (('L', 0), ('R', 0.5)):
                    a = math.sin(2 * math.pi * (t + ph))
                    rot[f'thigh.{side}'] = rot[f'leg.{side}'] = (-amp * a, 0, 0); rot[f'shin.{side}'] = (max(0, math.cos(2 * math.pi * (t + ph))) * 30, 0, 0)
                    rot[f'upperarm.{side}'] = (amp * 0.7 * a, (-6 if side == 'L' else 6), 0); rot[f'forearm.{side}'] = (-15, 0, 0)
            pose(top, rot, add=True); key_pose(top, int(round(fr)))
            top.location = p0 + fwd * (W['stride_m'] * (c + t)); top.keyframe_insert('location', frame=int(round(fr)))
    fr = int(round(start + cycles * F)); pose(top, base); key_pose(top, fr)
    top.location = p0 + fwd * W['stride_m'] * cycles; top.keyframe_insert('location', frame=fr)
    if top.animation_data and top.animation_data.action:
        for fc in top.animation_data.action.fcurves:
            if fc.data_path == 'location':
                for k in fc.keyframe_points: k.interpolation = 'LINEAR'

def walk_pose(top, phase=0.25):
    """Static mid-stride pose for stills (phase 0..1 of the walk cycle)."""
    W = json.loads(top.get('walk', '{}')); amp = W.get('amp', 24); rot = {}
    for leg, ph in W.get('phase', {}).items():
        a = math.sin(2 * math.pi * (phase + ph)); lift = max(0.0, math.cos(2 * math.pi * (phase + ph)))
        rot[f'leg.{leg}'] = (-amp * a, 0, 0); rot[f'paw.{leg}'] = (-(35 if leg[0] == 'F' else -35) * lift, 0, 0)
    rot['tail1'] = (-25, 0, 8); rot['tail2'] = (-15, 0, 10)
    pose(top, rot)

# ---------------- look ----------------
def set_pixel_filter(mode='Closest'):
    """Set every image texture node to 'Closest' (crunchy PS1 texels) or 'Linear'/'Cubic' (smooth)."""
    n = 0
    for m in bpy.data.materials:
        if m.use_nodes:
            for nd in m.node_tree.nodes:
                if nd.type == 'TEX_IMAGE': nd.interpolation = mode; n += 1
    return n

def render_setup(scene=None, res=(1080, 1920), scale=50, samples=16, threads=2):
    """EEVEE, matte look, AgX. scale=50 renders at half res for a PS1 crunch; then use ps1_upscale()."""
    s = scene or bpy.context.scene
    s.render.engine = 'BLENDER_EEVEE_NEXT'; s.eevee.taa_render_samples = samples
    s.render.resolution_x, s.render.resolution_y = res; s.render.resolution_percentage = scale
    s.render.filter_size = 0.6; s.render.threads_mode = 'FIXED'; s.render.threads = threads
    s.view_settings.view_transform = 'AgX'
    try: s.view_settings.look = 'AgX - Medium High Contrast'
    except Exception: pass
    s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGB'
    return s

def ps1_upscale(src, dst, size=(1080, 1920)):
    from PIL import Image
    Image.open(src).convert('RGB').resize(size, Image.NEAREST).save(dst)

def caption(src, dst, text, font=CAPTION_FONT, size=80, y=0.70, max_words=3, color=(255, 221, 0), max_w=0.86):
    """Burn a TikTok-style caption: bold yellow, thick black outline, lower-middle, a few words per line."""
    from PIL import Image, ImageDraw, ImageFont
    im = Image.open(src).convert('RGB'); d = ImageDraw.Draw(im); W, H = im.size
    f = ImageFont.truetype(font, int(size * W / 1080)); sw = max(4, int(f.size * 0.1))
    lines, cur = [], []
    for w in text.upper().split():
        t = ' '.join(cur + [w])
        if cur and (len(cur) >= max_words or f.getlength(t) + 2 * sw > W * max_w): lines.append(' '.join(cur)); cur = [w]
        else: cur.append(w)
    if cur: lines.append(' '.join(cur))
    lh = int(f.size * 1.2); y0 = int(H * y) - lh * (len(lines) - 1) // 2
    for i, ln in enumerate(lines):
        d.text((W // 2, y0 + i * lh), ln, font=f, fill=color, anchor='mm', stroke_width=sw, stroke_fill=(0, 0, 0))
    im.save(dst)


# ---------------- faces ----------------
def _body(top):
    ms = [c for c in top.children if c.type == 'MESH' and 'SteamPuff' not in c.name]
    return next((c for c in ms if c.data.shape_keys), ms[0])

def expressions(top):
    return json.loads(top.get('expressions', '{}'))

def set_expression(top, preset=None, frame=None, **keys):
    """preset name (see expressions(top)) and/or explicit keys, e.g. set_expression(man, 'happy', MouthOpen=0.3).
    Shape keys: Smile Frown MouthOpen MouthWide BrowsUp BrowsAngry BrowsWorried CheekRaise (humans/robot; cats use their own set).
    Pseudo-keys Blink (0..1 closes lids) and Wide (0..1 opens wider) drive the lid bones."""
    E = dict(expressions(top).get(preset, {})) if preset else {}
    E.update(keys); body = _body(top)
    if body.data.shape_keys:
        for kb in body.data.shape_keys.key_blocks[1:]:
            kb.value = E.get(kb.name, 0.0)
            if frame is not None: kb.keyframe_insert('value', frame=frame)
    for k in ('L', 'R'):
        bn = f'lid.{k}'
        if bn in top.pose.bones:
            pb = top.pose.bones[bn]; pb.rotation_mode = 'QUATERNION'
            pb.rotation_quaternion = _bone_quat(top, bn, (E.get('Blink', 0) * 62 - E.get('Wide', 0) * 14, 0, 0))
            if frame is not None: pb.keyframe_insert('rotation_quaternion', frame=frame)
    return E

def gaze(top, target, max_deg=30.0, frame=None):
    """Aim the eyes at target (world point or object). Realistic packs: rotates eye.L / eye.R bones.
    Toon packs (v1 design, no eye bones): moves the pupils with a 'Gaze' shape key (same method as lp_assets.gaze)."""
    if hasattr(target, 'matrix_world'): target = target.matrix_world.translation
    if 'eye.L' not in top.pose.bones: return _gaze_shape(top, target, max_deg=max_deg, frame=frame)
    bpy.context.view_layer.update(); T = Vector(target)
    for k in ('L', 'R'):
        bn = f'eye.{k}'
        if bn not in top.pose.bones: continue
        pb = top.pose.bones[bn]; pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1, 0, 0, 0)
        bpy.context.view_layer.update()
        M = top.matrix_world @ pb.matrix; head = M.translation; fwd = (M.to_3x3() @ Vector((0, 1, 0))).normalized()
        want = (T - head).normalized(); ang = fwd.angle(want)
        if ang < 1e-4: continue
        axis_w = fwd.cross(want).normalized(); ang = min(ang, math.radians(max_deg))
        axis_b = (M.to_3x3().inverted() @ axis_w).normalized()
        pb.rotation_quaternion = Quaternion(axis_b, ang)
        if frame is not None: pb.keyframe_insert('rotation_quaternion', frame=frame)

def steam(robot_top, on=True, frame=None):
    """Put a Steam_Puff (toon_characters) on the Robot's hat vent; returns it. on=False hides an existing puff."""
    for c in robot_top.children:     # toon Robot (v1 design): built-in SteamPuff child mesh
        if 'SteamPuff' in c.name:
            c.hide_render = c.hide_viewport = not on
            if frame is not None: c.keyframe_insert('hide_render', frame=frame); c.keyframe_insert('hide_viewport', frame=frame)
            return c
    name = robot_top.name + '_Steam'
    o = bpy.data.objects.get(name)
    if o is None and on:
        o = append_asset('toon_characters', 'Steam_Puff'); o.name = name
        o.parent = robot_top; o.parent_type = 'BONE'; o.parent_bone = 'head'
        bpy.context.view_layer.update()
        hb = robot_top.data.bones['head']; o.matrix_world = robot_top.matrix_world @ Matrix.Translation((0.12, 0.12, 1.51))
    if o is not None:
        o.hide_render = o.hide_viewport = not on
        if frame is not None: o.keyframe_insert('hide_render', frame=frame); o.keyframe_insert('hide_viewport', frame=frame)
    return o

def spin_wheels(vehicle_top, f0, f1, metres):
    """Keyframe the vehicle's wheel children to roll `metres` between frames f0..f1 (wheels spin about local X)."""
    for wn in json.loads(vehicle_top.get('wheels', '[]')):
        w = bpy.data.objects.get(wn) or next((c for c in vehicle_top.children if c.name.startswith(wn)), None)
        if w is None: continue
        r = max(0.05, w.dimensions.z / 2); w.rotation_mode = 'XYZ'
        w.rotation_euler.x = 0; w.keyframe_insert('rotation_euler', index=0, frame=f0)
        w.rotation_euler.x = -metres / r; w.keyframe_insert('rotation_euler', index=0, frame=f1)

# ---- shape-key gaze for the toon characters (from lp_assets) ----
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

def _gaze_shape(top, target, name='Gaze', max_deg=32.0, frame=None, value=1.0, others_off=True):
    """Aim both pupils at a world-space point (Vector/tuple), e.g. a prop, another character's head, or the camera location.
    Creates/overwrites shape key `name`. Zeroes LookLeft/LookRight/LookUp. Pose the character first (uses the current pose)."""
    from mathutils import Vector, Matrix
    face = _body(top)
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


# ---------------- doorbell-camera look ----------------
def doorbell_cam(loc, target, lens=11.0, scene=None):
    """Very wide 'video doorbell' camera (EEVEE has no fisheye, so render wide and run doorbell_overlay() for the barrel warp)."""
    S = scene or bpy.context.scene
    cd = bpy.data.cameras.new('DoorbellCam'); cd.lens = lens; cd.sensor_fit = 'AUTO'; cd.clip_start = 0.03; cd.clip_end = 100
    c = bpy.data.objects.new('DoorbellCam', cd); S.collection.objects.link(c); c.location = loc
    c.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); S.camera = c; return c

def doorbell_overlay(src, dst, stamp='11/21/2026  6:42 PM', label='Front Door', k=0.32, size=(1080, 1920), crop=None):
    """Post-process a render into a doorbell-cam frame: barrel distortion (fisheye), vignette, slight desat + noise,
    timestamp + 'LIVE' tag. crop=(x0,y0,x1,y1) in 0..1 picks a portrait window out of a square/landscape render."""
    from PIL import Image, ImageDraw, ImageFont
    import numpy as np
    im = Image.open(src).convert('RGB')
    if crop:
        W0, H0 = im.size; im = im.crop((int(crop[0] * W0), int(crop[1] * H0), int(crop[2] * W0), int(crop[3] * H0)))
    im = im.resize(size, Image.BILINEAR); a = np.asarray(im).astype(np.float32) / 255; H, W = a.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); nx = (xx - W / 2) / (W / 2); ny = (yy - H / 2) / (W / 2)
    r2 = nx * nx + ny * ny; f = 1 / (1 + k * r2) * (1 + k * 0.25)
    sx = np.clip((nx * f) * (W / 2) + W / 2, 0, W - 1).astype(int); sy = np.clip((ny * f) * (W / 2) + H / 2, 0, H - 1).astype(int)
    a = a[sy, sx]
    g = a.mean(axis=2, keepdims=True); a = a * 0.8 + g * 0.2
    a = a * np.clip(1.15 - 0.55 * r2[..., None] ** 0.9, 0.25, 1.0)
    a = a + np.random.default_rng(3).normal(0, 0.018, a.shape)
    out = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(out)
    fnt = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
    f = ImageFont.truetype(fnt, int(W * 0.034)); f2 = ImageFont.truetype(fnt, int(W * 0.03))
    d.text((int(W * 0.05), int(H * 0.035)), stamp, font=f, fill=(240, 240, 240), stroke_width=2, stroke_fill=(0, 0, 0))
    d.text((int(W * 0.05), int(H * 0.035) + int(W * 0.05)), label, font=f2, fill=(220, 220, 220), stroke_width=2, stroke_fill=(0, 0, 0))
    rx = int(W * 0.8); ry = int(H * 0.04); d.ellipse((rx, ry, rx + int(W * 0.03), ry + int(W * 0.03)), fill=(230, 30, 30))
    d.text((rx + int(W * 0.04), ry - 2), 'LIVE', font=f, fill=(240, 240, 240), stroke_width=2, stroke_fill=(0, 0, 0))
    out.save(dst); return dst

def hold(top, prop, bones=('hand.L', 'hand.R'), offset=(0, 0, 0.02), parent_bone='chest', align='auto'):
    """Place a prop at the midpoint of the given bones after posing the character, and parent it so it follows.
    If the prop has a `grip` point (guns, duffel, bat), that point lands on the midpoint; otherwise the prop origin
    is used and the prop is lowered by half its height (boxes).
    align='auto' (default): a gripped weapon points along the character's facing (-Y); a bag/box stays upright.
    align='gun': force the barrel along facing. align='upright': yaw with the character only.
    For a two-handed aim: V.pose(r, 'aiming'); V.hold(r, pistol). For a duffel: V.pose(r, 'carry_duffel'); V.hold(r, bag, bones=('hand.R',), align='upright')."""
    bpy.context.view_layer.update()
    pb = top.pose.bones; mw = top.matrix_world
    pts = [mw @ ((pb[b].head + pb[b].tail) / 2) for b in bones if b in pb]
    mid = sum(pts, Vector()) / len(pts) + Vector(offset)
    facing = (mw.to_3x3() @ Vector((0, -1, 0))); facing.z = 0
    facing = facing.normalized() if facing.length > 1e-4 else Vector((0, -1, 0))
    has_grip = 'grip' in prop.keys() if hasattr(prop, 'keys') else False
    if not has_grip:
        try: has_grip = bool(prop.get('grip'))
        except Exception: has_grip = False
    if align == 'auto':
        align = 'gun' if has_grip and 'Duffel' not in prop.name and 'Bag' not in prop.name and 'Cash' not in prop.name else 'upright'
    if align == 'gun':
        # barrel -Y in prop space points along character facing; Z up
        y = facing; z = Vector((0, 0, 1)); x = y.cross(z).normalized(); z = x.cross(y)
        rm = Matrix((x, y, z)).transposed()
    else:
        rm = Matrix.Rotation(top.rotation_euler.z, 3, 'Z')
    g = Vector(prop.get('grip', (0, 0, 0))) if has_grip else Vector((0, 0, 0))
    if not has_grip:
        h = max((v.co.z for c in [prop] + list(prop.children_recursive) if c.type == 'MESH' for v in c.data.vertices), default=0.2)
        mid = mid - Vector((0, 0, h * prop.scale.z / 2))
    prop.matrix_world = Matrix.Translation(mid - rm @ (g * prop.scale.x)) @ rm.to_4x4() @ Matrix.Diagonal((*prop.scale, 1))
    bpy.context.view_layer.update()
    wm = prop.matrix_world.copy(); prop.parent = top; prop.parent_type = 'BONE'; prop.parent_bone = parent_bone
    bpy.context.view_layer.update(); prop.matrix_world = wm
    return prop


# ---------------- v4: action packs (zombies, robbers, weapons, fx) ----------------
def pose_cycle(top, poses, start=1, cycles=3, frames=28, stride_m=0.4):
    """Keyframe a list of pose presets in a loop (e.g. ['crawl_a', 'crawl_b'] or ['run', 'run_b']) and move the
    character forward along its facing (-Y local) by stride_m per full cycle. frames = frames per full cycle."""
    fwd = top.rotation_euler.to_matrix() @ Vector((0, -1, 0)); fwd.z = 0; fwd.normalize(); p0 = top.location.copy(); n = len(poses)
    for c in range(cycles):
        for i, pn in enumerate(poses):
            fr = int(round(start + (c + i / n) * frames)); pose(top, pn); key_pose(top, fr)
            top.location = p0 + fwd * stride_m * (c + i / n); top.keyframe_insert('location', frame=fr)
    fr = int(round(start + cycles * frames)); pose(top, poses[0]); key_pose(top, fr)
    top.location = p0 + fwd * stride_m * cycles; top.keyframe_insert('location', frame=fr)
    if top.animation_data and top.animation_data.action:
        for fc in top.animation_data.action.fcurves:
            if fc.data_path == 'location':
                for k in fc.keyframe_points: k.interpolation = 'LINEAR'

def attach(top, prop, bone='hand.R', align='bone', along=0.55, offset=(0, 0, 0), roll=0.0):
    """Put a real_weapons_props prop in a character's hand and parent it to the bone (pose the character first,
    e.g. V.pose(robber, 'aiming')). The prop's grip point (custom prop 'grip', also the <Name>_Grip empty) lands
    on the hand. align='bone': prop front (-Y) points along the hand (guns, bat, crowbar, flashlight);
    align='upright': keep the prop upright, only turned with the character (duffel bag, cash sack, walkie)."""
    bpy.context.view_layer.update()
    pb = top.pose.bones[bone]; mw = top.matrix_world
    hp = mw @ pb.head.lerp(pb.tail, along); d = (mw.to_3x3() @ (pb.tail - pb.head)).normalized()
    if align == 'bone':
        up = Vector((0, 0, 1)); up = (up - d * up.dot(d)); up = up.normalized() if up.length > 1e-3 else (mw.to_3x3() @ Vector((0, -1, 0))).normalized()
        y = -d; x = y.cross(up).normalized(); z = x.cross(y)
        rm = Matrix((x, y, z)).transposed() @ Matrix.Rotation(math.radians(roll), 3, 'Y')
    else:
        rm = Matrix.Rotation(top.rotation_euler.z + math.radians(roll), 3, 'Z')
    g = Vector(prop.get('grip', (0, 0, 0)))
    prop.matrix_world = Matrix.Translation(hp + Vector(offset) - rm @ (g * prop.scale.x)) @ rm.to_4x4() @ Matrix.Diagonal((*prop.scale, 1))
    bpy.context.view_layer.update()
    wm = prop.matrix_world.copy(); prop.parent = top; prop.parent_type = 'BONE'; prop.parent_bone = bone
    bpy.context.view_layer.update(); prop.matrix_world = wm
    return prop

def _fx_objs(top):
    return [top] + list(top.children_recursive)

def fx_play(top, start=1, speed=1.0):
    """Shift a real_fx effect's baked keyframes (they start at frame 1) so it plays from `start`. Looping fx (fire, smoke,
    alarm light, flicker) already cycle forever; this only changes the phase. Call once per placed copy.
    Also shifts material emission keys, so a fireball's glow stays in sync with its scale."""
    seen = set(); ids = []
    for o in _fx_objs(top):
        ids.extend([o, getattr(o, 'data', None)])
        if getattr(o, 'type', None) == 'MESH':
            for sl in o.material_slots:
                if sl.material: ids.append(sl.material)
    for idb in ids:
        if idb is None or id(idb) in seen: continue
        seen.add(id(idb))
        ad = getattr(idb, 'animation_data', None)
        if not ad or not ad.action: continue
        if ad.action.users > 1: ad.action = ad.action.copy()
        for fc in ad.action.fcurves:
            for k in fc.keyframe_points:
                k.co.x = 1 + (k.co.x - 1) / speed + (start - 1); k.handle_left.x = 1 + (k.handle_left.x - 1) / speed + (start - 1); k.handle_right.x = 1 + (k.handle_right.x - 1) / speed + (start - 1)

def debris_physics(top, start=1, ground=True, mass=0.6, burst=3.5):
    """Turn real_fx Debris_Chunks into rigid bodies: clears the baked burst keys, each chunk starts where it is at `start`
    and is kicked outward/upward (kinematic for 2 frames, then simulated). ground=True adds a passive floor at z=0."""
    s = bpy.context.scene
    if s.rigidbody_world is None: bpy.ops.rigidbody.world_add()
    s.rigidbody_world.point_cache.frame_start = start
    c = top.matrix_world.translation.copy()
    for o in top.children:
        if o.type != 'MESH': continue
        if o.animation_data: o.animation_data_clear()
        bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.rigidbody.object_add(); o.select_set(False)
        rb = o.rigid_body; rb.mass = mass; rb.collision_shape = 'CONVEX_HULL'; rb.friction = 0.8; rb.restitution = 0.2
        p = o.location.copy(); d = (o.matrix_world.translation - c); d.z = 0
        d = (d.normalized() if d.length > 1e-4 else Vector((0.3, 0, 0))) * burst / 24 + Vector((0, 0, burst / 30))
        rb.kinematic = True; rb.keyframe_insert('kinematic', frame=start); o.keyframe_insert('location', frame=start)
        o.location = p + top.matrix_world.to_3x3().inverted() @ d * 2; o.keyframe_insert('location', frame=start + 2)
        rb.kinematic = False; rb.keyframe_insert('kinematic', frame=start + 3); o.location = p
    if ground and not bpy.data.objects.get('FX_Ground'):
        bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0)); gp = bpy.context.active_object; gp.name = 'FX_Ground'; gp.hide_render = True
        bpy.ops.rigidbody.object_add(); gp.rigid_body.type = 'PASSIVE'
