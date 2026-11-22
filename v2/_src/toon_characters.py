# Cartoon characters v2 = the v1 lowpoly designs (same faceted flat-shaded Brother + construction Robot, same palette),
# polished: matte materials, more expressions, world-axis pose presets that rest on z=0, gaze-ready eyes, and new cast
# members built with the SAME v1 builder (Teacher, Kid_Student, Shopkeeper).
import sys, json, math, random
sys.path.insert(0, '/workspace/assets_v2/_src'); sys.path.insert(0, '/workspace/assets_lowpoly/_src')
import v2lib as V2
from v2lib import register, finish, ground_presets, apply_pose, bone_quat, R
import lplib
from mathutils import Vector, Matrix
import bpy
V2.reset()
PACK = 'toon_characters'
src = open('/workspace/assets_lowpoly/_src/characters.py').read()
part1 = src[src.index("WHITE_EYE ="):src.index("BRO = dict(")]
part2 = src[src.index("def robot("):src.index("rarm, rbody, rpuff = robot")]
# polish hooks inside the v1 builder: extra parts + a bun hairstyle
part1 = part1.replace("    body = join(P, name + '_Mesh', origin=None)\n    # shape keys",
                      "    for fn in st.get('extras', []): P.extend(fn(st))\n    body = join(P, name + '_Mesh', origin=None)\n    # shape keys", 1)
part1 = part1.replace("    elif hs == 'short':", "    elif hs == 'bun':\n        hair_clumps(P, hair, 24, 0.09, 0.12, 25, 21, flat=0.75)\n        for i, x in enumerate((-0.17, -0.06, 0.06, 0.17)): A(ico(0.095, (x, -0.13, 1.84 - abs(x) * 0.3), hair, 1, (1.1, 0.85, 0.7), vg='head'))\n        A(ico(0.16, (0, 0.25, 1.9), hair, 2, (1.05, 1, 0.92), vg='head')); A(torus(0.12, 0.03, (0, 0.2, 1.85), (math.radians(-50), 0, 0), hair, 10, 4, vg='head'))\n    elif hs == 'messy_full':\n        hair_clumps(P, hair, 26, 0.09, 0.13, 25, 3)\n        hair_clumps(P, hair, 30, 0.1, 0.14, -30, 11, front_cut=0.06, rad=0.28)\n        for i, x in enumerate((-0.17, -0.06, 0.06, 0.16)): A(ico(0.1, (x, -0.13, 1.85 - abs(x) * 0.3), hair, 1, (1.1, 0.9, 0.75), vg='head'))\n    elif hs == 'short':", 1)
ns = dict(vars(lplib)); ns['json'] = json; ns['random'] = random; ns['math'] = math
exec(part1, ns); exec(part2, ns)
mat, cube, cyl, ball, ico, torus = ns['mat'], ns['cube'], ns['cyl'], ns['ball'], ns['ico'], ns['torus']
HP = dict(ns['HUMAN_PRESETS'])
HP.update({'laugh': {'Smile': 1, 'MouthOpen': 0.6, 'Squint': 0.45, 'BrowsUp': 0.3}, 'excited': {'Smile': 1, 'MouthOpen': 0.45, 'BrowsUp': 1},
           'smug': {'Smile': 0.6, 'Squint': 0.5, 'BrowsAngry': 0.2}, 'sad': {'Frown': 1, 'BrowsWorried': 1, 'Blink': 0.25},
           'confused': {'BrowsWorried': 0.6, 'Frown': 0.25, 'LookLeft': 0.5}, 'eyes_closed': {'Blink': 1},
           'disgust': {'Frown': 0.7, 'BrowsAngry': 0.6, 'Squint': 0.5}, 'grin': {'Smile': 1, 'BrowsUp': 0.2, 'Squint': 0.2},
           'yell': {'MouthOpen': 1, 'BrowsAngry': 1, 'Squint': 0.3}, 'bored': {'Blink': 0.5, 'Frown': 0.15}, 'proud': {'Smile': 0.7, 'Squint': 0.35, 'BrowsUp': 0.3}})
RP_ = dict(ns['ROBOT_PRESETS'])
RP_.update({'curious': {'LookUp': 0.6, 'PupilsSmall': 0.3}, 'proud': {'LidsHalf': 0.35, 'LookUp': 0.3}, 'eyes_closed': {'Blink': 1},
            'worried': {'LidsSad': 0.7, 'PupilsSmall': 0.4}, 'shock': {'PupilsSmall': 1, 'GrillOpen': 1}, 'happy': {'LidsSad': 0.25, 'LookUp': 0.4}})
# world-axis presets (same convention as the realistic packs / v2_assets.pose); missing bones are ignored
HUMAN_POSES = {
    'stand': {}, 'stand_relaxed': {'upperarm.L': (0, -4, 0), 'upperarm.R': (0, 4, 0), 'forearm.L': (-8, 0, 0), 'forearm.R': (-8, 0, 0), 'head': (2, 0, -3)},
    'wave': {'upperarm.R': (0, 140, 0), 'forearm.R': (0, 25, 0), 'head': (0, 0, -4)},
    'point': {'upperarm.R': (-85, 0, 4), 'forearm.R': (-6, 0, 0), 'head': (0, 0, -6)},
    'arms_crossed': {'upperarm.L': (-34, 0, 14), 'upperarm.R': (-30, 0, -14), 'forearm.L': (-92, 0, -84), 'forearm.R': (-96, 0, 80)},
    'hands_on_hips': {'upperarm.L': (6, -40, 0), 'upperarm.R': (6, 40, 0), 'forearm.L': (6, 80, 0), 'forearm.R': (6, -80, 0)},
    'shrug': {'upperarm.L': (-8, -20, 0), 'upperarm.R': (-8, 20, 0), 'forearm.L': (-75, 0, -35), 'forearm.R': (-75, 0, 35), 'head': (0, 10, 0)},
    'facepalm': {'upperarm.R': (-62, 0, -24), 'forearm.R': (-108, 0, 40), 'head': (20, 0, 0)},
    'reach': {'upperarm.R': (-110, 0, 0), 'forearm.R': (-10, 0, 0), 'spine': (6, 0, 0)},
    'hold_phone': {'upperarm.R': (-28, 0, -8), 'forearm.R': (-92, 0, 18), 'head': (18, 0, 0)},
    'sit': {'thigh.L': (-88, 0, -4), 'thigh.R': (-88, 0, 4), 'shin.L': (88, 0, 0), 'shin.R': (88, 0, 0), 'upperarm.L': (-14, -4, 0), 'upperarm.R': (-14, 4, 0),
            'forearm.L': (-62, 0, 6), 'forearm.R': (-62, 0, -6)},
    'run': {'thigh.L': (-45, 0, 0), 'shin.L': (60, 0, 0), 'thigh.R': (30, 0, 0), 'shin.R': (30, 0, 0), 'upperarm.L': (40, 0, 0), 'upperarm.R': (-50, 0, 0),
            'forearm.R': (-40, 0, 0), 'forearm.L': (-30, 0, 0), 'spine': (-10, 0, 0)},
    'walk': {'thigh.L': (-22, 0, 0), 'shin.L': (8, 0, 0), 'thigh.R': (16, 0, 0), 'shin.R': (24, 0, 0), 'upperarm.L': (16, 0, 0), 'upperarm.R': (-16, 0, 0)},
    'scared': {'upperarm.L': (-40, -10, 20), 'upperarm.R': (-40, 10, -20), 'forearm.L': (-100, 0, -30), 'forearm.R': (-100, 0, 30), 'spine': (8, 0, 0), 'head': (10, 0, 0)},
    'cheer': {'upperarm.L': (0, -150, 0), 'upperarm.R': (0, 150, 0), 'forearm.L': (0, -15, 0), 'forearm.R': (0, 15, 0), 'head': (-10, 0, 0)},
    'look_left': {'head': (0, 0, 28)}, 'look_right': {'head': (0, 0, -28)}, 'look_up': {'head': (-22, 0, 0)}, 'look_down': {'head': (22, 0, 0)},
}
ROBOT_POSES = {
    'stand': {}, 'wave': {'upperarm.R': (0, 140, 0), 'forearm.R': (0, 25, 0)}, 'point': {'upperarm.R': (-85, 0, 4)},
    'arms_crossed': {'upperarm.L': (-34, 0, 14), 'upperarm.R': (-30, 0, -14), 'forearm.L': (-92, 0, -84), 'forearm.R': (-96, 0, 80)},
    'hands_on_hips': {'upperarm.L': (6, -40, 0), 'upperarm.R': (6, 40, 0), 'forearm.L': (6, 80, 0), 'forearm.R': (6, -80, 0)},
    'shrug': {'upperarm.L': (-8, -20, 0), 'upperarm.R': (-8, 20, 0), 'forearm.L': (-75, 0, -35), 'forearm.R': (-75, 0, 35), 'head': (0, 10, 0)},
    'tantrum': {'upperarm.L': (0, -35, 0), 'upperarm.R': (0, 35, 0), 'forearm.L': (-20, 0, 0), 'forearm.R': (-20, 0, 0), 'body': (6, 0, 0)},
    'think': {'head': (0, 0, 15), 'hat': (-12, 0, 0), 'upperarm.R': (-50, 0, -20), 'forearm.R': (-100, 0, 30)},
    'walk': {'leg.L': (-20, 0, 0), 'leg.R': (16, 0, 0), 'upperarm.L': (14, 0, 0), 'upperarm.R': (-14, 0, 0)},
    'look_left': {'head': (0, 0, 28)}, 'look_right': {'head': (0, 0, -28)}, 'look_up': {'head': (-20, 0, 0)}, 'look_down': {'head': (20, 0, 0)},
}
# ---- extras (built with the v1 primitives, rigid on the spine/head bones like v1 hoodie strings) ----
def glasses(st):
    g = mat('Glasses', (0.12, 0.06, 0.04), 0.9); P = []
    for s in (1, -1): P.append(torus(0.075, 0.012, (s * 0.11, -0.3, 1.57), (math.pi / 2, 0, 0), g, 12, 4, vg='head'))
    P.append(cube((0.07, 0.015, 0.015), (0, -0.305, 1.585), m=g, vg='head'))
    for s in (1, -1): P.append(cube((0.015, 0.25, 0.015), (s * 0.19, -0.18, 1.59), m=g, vg='head'))
    return P
def backpack(st):
    b = mat('Backpack_Green', (0.08, 0.35, 0.12), 0.9); d = mat('Backpack_Strap', (0.03, 0.18, 0.06), 0.9)
    P = [cube((0.36, 0.16, 0.42), (0, 0.27, 0.95), m=b, bevel=0.05, bseg=1, vg='spine'), cube((0.26, 0.06, 0.16), (0, 0.37, 0.86), m=d, bevel=0.03, vg='spine')]
    for s in (1, -1): P.append(cube((0.05, 0.36, 0.035), (s * 0.13, 0.03, 1.15), m=d, rot=(math.radians(-8), 0, 0), vg='spine'))
    return P
def apron(st):
    a = mat('Apron_Blue', (0.06, 0.2, 0.55), 0.9); t = mat('ApronTie', (0.9, 0.9, 0.86), 0.9)
    return [cube((0.36, 0.03, 0.46), (0, -0.215, 0.86), m=a, bevel=0.02, vg='spine'), cube((0.3, 0.035, 0.03), (0, -0.23, 0.72), m=t, vg='spine'),
            cube((0.14, 0.035, 0.1), (0, -0.235, 0.92), m=t, bevel=0.01, vg='spine')]
def mustache(st):
    m = mat(st['hair_name'] + '_Stache', [c * 0.9 for c in st['hair']], 0.9)
    return [ball(1, (s * 0.045, -0.29, 1.43), m, 8, 5, (0.06, 0.03, 0.025), rot=(0, s * math.radians(-12), 0), vg='head') for s in (1, -1)]
BRO = dict(skin_name='Skin', skin=(0.93, 0.62, 0.45), top_name='Hoodie_Red', top=(0.75, 0.06, 0.06), pants_name='Jeans', pants=(0.06, 0.09, 0.2),
           shoe_name='Sneaker', shoe=(0.92, 0.92, 0.9), hair_name='Hair_Brown', hair=(0.07, 0.025, 0.008), hair_style='messy', top_style='hoodie')
CAST = [
    ('Brother', BRO, 1.0, 'hero: red hoodie, messy hair (same design as v1 / the balloon + coffee videos)'),
    ('Teacher', dict(skin_name='TSkin', skin=(0.8, 0.52, 0.38), top_name='Cardigan_Teal', top=(0.05, 0.35, 0.33), pants_name='TSlacks', pants=(0.2, 0.18, 0.22),
                     shoe_name='TFlats', shoe=(0.25, 0.08, 0.06), sole=(0.12, 0.05, 0.04), hair_name='THair_Auburn', hair=(0.25, 0.07, 0.03), hair_style='bun', top_style='jacket',
                     extras=[glasses]), 1.0, 'teacher: teal cardigan, glasses, hair bun'),
    ('Kid_Student', dict(skin_name='KSkin', skin=(0.95, 0.7, 0.52), top_name='KTee_Yellow', top=(0.9, 0.6, 0.03), pants_name='KShorts', pants=(0.1, 0.25, 0.55),
                         shoe_name='KSneaker', shoe=(0.8, 0.08, 0.06), sole=(0.95, 0.95, 0.95), hair_name='KHair_Black', hair=(0.015, 0.012, 0.012), hair_style='messy_full',
                         top_style='tee', short_sleeve=True, extras=[backpack]), 0.72, 'kid (~1.34 m): yellow tee, green backpack'),
    ('Shopkeeper', dict(skin_name='SSkin', skin=(0.62, 0.4, 0.27), top_name='SShirt_White', top=(0.85, 0.84, 0.8), pants_name='SPants_Brown', pants=(0.22, 0.14, 0.08),
                        shoe_name='SShoe', shoe=(0.12, 0.08, 0.06), sole=(0.06, 0.04, 0.03), hair_name='SHair', hair=(0.1, 0.06, 0.03), hair_style='short', top_style='shirt',
                        extras=[apron, mustache]), 1.0, 'shopkeeper: white shirt, blue apron, mustache'),
]
def scale_rig(arm, body, k):
    body.data.transform(Matrix.Scale(k, 4), shape_keys=True)
    bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT')
    for eb in arm.data.edit_bones: eb.head *= k; eb.tail *= k
    bpy.ops.object.mode_set(mode='OBJECT')
def child_reshape(arm, body, head_k=1.15, leg_k=0.8, arm_k=0.86):
    # v1 builder makes adults; a kid gets a bigger head and shorter legs/arms (same parts, same faceted look)
    drop = (0.62 - 0.06) * (1 - leg_k)
    def leg(p): return Vector((p.x, p.y, p.z if p.z <= 0.06 else 0.06 + (p.z - 0.06) * leg_k))
    def f(p, g):
        p = Vector(p)
        if g.startswith(('thigh', 'shin')) or (g in ('hips', 'root') and p.z < 0.62): return leg(p)
        if g == 'head': p = Vector((0, 0, 1.22)) + (p - Vector((0, 0, 1.22))) * head_k
        elif g.startswith(('upperarm', 'forearm')):
            S = Vector((0.27 if g.endswith('L') else -0.27, 0, 1.14)); p = S + (p - S) * arm_k
        return Vector((p.x, p.y, p.z - drop)) if p.z > 0.06 else p
    names = {vg.index: vg.name for vg in body.vertex_groups}
    grp = []
    for v in body.data.vertices:
        gs = [(g.weight, names[g.group]) for g in v.groups if g.group in names]
        grp.append(max(gs)[1] if gs else 'spine')
    me = body.data
    if me.shape_keys:
        for kb in me.shape_keys.key_blocks:
            for i, d in enumerate(kb.data): d.co = f(d.co, grp[i])
    for i, v in enumerate(me.vertices): v.co = f(v.co, grp[i])
    bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT')
    for eb in arm.data.edit_bones:
        g = eb.name; eb.head = f(eb.head, g if g != 'head' else 'spine'); eb.tail = f(eb.tail, g)
    bpy.ops.object.mode_set(mode='OBJECT')
    return 1.22 - drop + 0.64 * head_k
def matte_all():
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        b = m.node_tree.nodes.get('Principled BSDF')
        if not b: continue
        b.inputs['Roughness'].default_value = max(0.85, b.inputs['Roughness'].default_value); b.inputs['Metallic'].default_value = 0.0
        try: b.inputs['Specular IOR Level'].default_value = 0.1
        except Exception: pass
        m.roughness = 0.9; m.metallic = 0.0
chars = {}
for n, st, k, note in CAST:
    arm, body = ns['humanoid'](n, st)
    hgt = 1.86
    if n == 'Kid_Student': hgt = child_reshape(arm, body)
    if k != 1.0: scale_rig(arm, body, k)
    arm['expressions'] = json.dumps(HP); arm['poses'] = json.dumps(HUMAN_POSES); arm['rp_kind'] = 'human'; arm['height_m'] = round(hgt * k, 2)
    arm['walk'] = json.dumps({'frames': 24, 'stride_m': round(0.9 * k, 2), 'amp': 26, 'phase': {'L': 0, 'R': 0.5}, 'bob': 0.02})
    ground_presets(arm, body); register(n, arm, 'character', note); chars[n] = (arm, body)
rarm, rbody, rpuff = ns['robot']('Robot')
rarm['expressions'] = json.dumps(RP_); rarm['poses'] = json.dumps(ROBOT_POSES); rarm['rp_kind'] = 'robot'; rarm['height_m'] = 1.7
rarm['walk'] = json.dumps({'frames': 28, 'stride_m': 0.6, 'amp': 18, 'phase': {'L': 0, 'R': 0.5}, 'bob': 0.01})
register('Robot', rarm, 'character', 'yellow construction robot with hard hat (v1 design, calm by default); Robot_SteamPuff child = optional steam (hide/show)')
chars['Robot'] = (rarm, rbody)
matte_all()
for n, (a, b) in chars.items(): lplib.set_shapes(b, {})
rpuff.hide_render = True; rpuff['lp_hidden'] = True
# ---- tiles ----
def T(label, n, pose=None, expr=None, view=(0.45, -1, 0.15), box=None, steam=False):
    arm, body = chars[n]
    def prep():
        apply_pose(arm, json.loads(arm['poses']).get(pose, {}) if pose else {})
        lplib.set_shapes(body, json.loads(arm['expressions']).get(expr, {}) if expr else {})
        rpuff.hide_render = not (steam and n == 'Robot')
    def post():
        apply_pose(arm, {}); lplib.set_shapes(body, {}); rpuff.hide_render = True
    return dict(label=label, tops=[arm], prep=prep, post=post, view=view, box=box)
items = [T(n, n) for n in ('Brother', 'Robot', 'Teacher', 'Kid_Student', 'Shopkeeper')]
items += [T('Brother (wave, grin)', 'Brother', 'wave', 'grin'), T('Robot (tantrum + steam)', 'Robot', 'tantrum', 'angry', steam=True),
          T('Teacher (arms_crossed)', 'Teacher', 'arms_crossed', 'suspicious'), T('Kid_Student (sit)', 'Kid_Student', 'sit', 'excited', view=(1, -0.7, 0.15)),
          T('Shopkeeper (hands_on_hips)', 'Shopkeeper', 'hands_on_hips', 'proud'), T('Brother (run)', 'Brother', 'run', 'determined')]
for n, exs in (('Brother', ('happy', 'laugh', 'shock', 'angry', 'sad', 'smug', 'confused', 'scared')), ('Teacher', ('happy', 'shock')), ('Kid_Student', ('excited', 'sad')),
               ('Shopkeeper', ('happy', 'angry'))):
    k = 0.72 if n == 'Kid_Student' else 1.0
    for e in exs: items.append(T(f'{n}: {e}', n, None, e, (0.25, -1, 0.12), ((-0.42 * k, -0.4 * k, 1.12 * k), (0.42 * k, 0.4 * k, 1.98 * k))))
for e in ('unimpressed', 'curious', 'surprised', 'sad', 'proud'):
    items.append(T(f'Robot: {e}', 'Robot', None, e, (0.25, -1, 0.12), ((-0.62, -0.4, 0.9), (0.62, 0.4, 1.8))))
finish(PACK, items, res=360)
