"""Helpers for the realpoly asset packs (low-poly + crunchy photo textures, PS1 / early-Sims look).

    import sys; sys.path.insert(0, '/workspace/assets_realpoly')
    import realpoly_assets as RP
    cat = RP.append_asset('characters', 'Cat_Tabby', (0, 0, 0), rot_z=180)
    RP.pose(cat, 'sit'); RP.pose(cat, 'look_left', add=True)      # presets (see README) or {bone: (x, y, z) deg}
    RP.walk(cat, start=1, cycles=3)                                # keyframed walk cycle, moves along the cat's facing
    RP.append_asset('interior', 'Couch_Grey', (0.6, 0.9, 0))
    RP.set_pixel_filter('Closest')                                 # crunchy texels (default in the packs)
    RP.render_setup(); RP.ps1_upscale('/tmp/a.png', '/tmp/a_1080.png')
    RP.caption('/tmp/a_1080.png', '/tmp/a_cap.png', 'he found the rent money')
"""
import json, math, os
try:
    import bpy
    from mathutils import Euler, Vector, Quaternion
except ImportError:   # plain python: only ps1_upscale / caption are usable
    bpy = None
ROOT = os.path.dirname(os.path.abspath(__file__))
PACKS = ['characters', 'interior', 'props', 'exterior']
CAPTION_FONT = '/usr/share/fonts/truetype/sand-box/google/Archivo Black/ArchivoBlack-Regular.ttf'

def list_assets(pack=None):
    if pack is None: return {p: list_assets(p) for p in PACKS}
    return [a['name'] for a in json.load(open(f'{ROOT}/{pack}/assets.json'))]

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
    W = json.loads(top.get('walk', '{}')) or {'frames': 30, 'stride_m': 1.3, 'amp': 22, 'phase': {'L': 0, 'R': 0.5}, 'bob': 0.02}
    F = W['frames'] / speed; amp = W['amp']; kind = top.get('rp_kind', 'cat')
    fwd = top.rotation_euler.to_matrix() @ Vector((0, -1, 0)); fwd.z = 0; fwd.normalize()
    p0 = top.location.copy()
    steps = 8
    for c in range(cycles):
        for i in range(steps):
            t = i / steps; fr = start + (c + t) * F
            pose(top, base)
            rot = {}
            if kind == 'cat':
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
                    rot[f'thigh.{side}'] = (-amp * a, 0, 0); rot[f'shin.{side}'] = (max(0, math.cos(2 * math.pi * (t + ph))) * 30, 0, 0)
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
