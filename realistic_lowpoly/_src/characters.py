# Realpoly characters: tabby + orange cat (rig, poses, walk cycle), woman, man, POV legs.
import sys; sys.path.insert(0, '/workspace/assets_realpoly/_src')
from rplib import *
from rplib import _obj
reset()
PREVIEW_ONLY = '--sheet' in sys.argv

def shape_head(o, cz, r, jaw=0.28):
    """narrow the lower half (jaw/chin) of a head ball."""
    for v in o.data.vertices:
        t = (cz - v.co.z) / r
        if t > 0: v.co.x *= 1 - jaw * t; v.co.y = v.co.y * (1 - 0.1 * t)

# ======================= CATS =======================
CAT_PRESETS = {
    'stand': {},
    'sit': {'root': {'loc': (0, 0.0, -0.075)}, 'spine': (-42, 0, 0), 'chest': (8, 0, 0), 'neck': (14, 0, 0), 'head': (20, 0, 0),
            'leg.FL': {'rot': (34, 0, 0), 'scale': (1, 1.28, 1)}, 'leg.FR': {'rot': (34, 0, 0), 'scale': (1, 1.28, 1)},
            'paw.FL': (0, 0, 0), 'paw.FR': (0, 0, 0),
            'leg.BL': (-58, 0, 0), 'leg.BR': (-58, 0, 0), 'paw.BL': (100, 0, 0), 'paw.BR': (100, 0, 0),
            'tail1': (-45, 0, 0), 'tail2': (-20, 0, -25), 'tail3': (0, 0, -35), 'tail4': (0, 0, -30)},
    'lie': {'root': {'loc': (0, 0, -0.112)}, 'neck': (-6, 0, 0), 'head': (8, 0, 0),
            'leg.FL': (-82, 0, 0), 'leg.FR': (-82, 0, 0), 'paw.FL': (0, 0, 0), 'paw.FR': (0, 0, 0),
            'leg.BL': (-80, 0, 0), 'leg.BR': (-80, 0, 0), 'paw.BL': (170, 0, 0), 'paw.BR': (170, 0, 0),
            'tail1': (-62, 0, 20), 'tail2': (0, 0, 30), 'tail3': (0, 0, 30), 'tail4': (0, 0, 25)},
    'lie_side': {'root': {'rot': (0, -88, 0), 'loc': (0.205, 0, 0.088)}, 'head': (0, 12, 0), 'neck': (0, 8, 0),
                 'leg.FL': (-30, 38, 0), 'leg.FR': (-50, 20, 0), 'leg.BL': (25, 38, 0), 'leg.BR': (40, 20, 0),
                 'paw.FL': (0, 10, 0), 'paw.BL': (0, 10, 0), 'tail1': (-20, 25, 0), 'tail2': (0, 15, 0)},
    'look_left': {'neck': (0, 0, 20), 'head': (0, 0, 30)}, 'look_right': {'neck': (0, 0, -20), 'head': (0, 0, -30)},
    'look_up': {'neck': (-15, 0, 0), 'head': (-25, 0, 0)}, 'look_down': {'neck': (15, 0, 0), 'head': (25, 0, 0)},
}
# walk cycle, 24 frames: phase per leg (0..1), swing amplitude degrees
CAT_WALK = {'frames': 24, 'stride_m': 0.36, 'amp': 26, 'phase': {'FL': 0.0, 'BR': 0.06, 'FR': 0.5, 'BL': 0.56},
            'bob': 0.008, 'tail_sway': 12}

def cat(name, fur_t, fur_l, eye_t, seed=0):
    F = tmat(name + '_Fur', fur_t, 0.16); FL = tmat(name + '_FurLight', fur_l, 0.18)
    N = tmat('CatNose', 'cat_nose', 0.05); E = tmat(name + '_Eye', eye_t, 1)
    P = []; A = P.append
    A(ball(1, (0, -0.085, 0.215), F, 9, 6, (0.085, 0.14, 0.095), vg='chest'))
    A(ball(1, (0, 0.085, 0.205), F, 9, 6, (0.09, 0.14, 0.092), vg='spine'))
    A(ball(1, (0, -0.2, 0.2), FL, 8, 5, (0.055, 0.04, 0.075), vg='chest'))           # bib
    A(ball(1, (0, -0.075, 0.15), FL, 8, 5, (0.06, 0.14, 0.04), vg='chest'))          # belly
    A(ball(1, (0, -0.205, 0.275), F, 8, 6, (0.058, 0.065, 0.068), vg='neck'))
    hd = ball(1, (0, -0.255, 0.335), F, 10, 7, (0.068, 0.062, 0.058), vg='head'); shape_head(hd, 0.335, 0.058, 0.12); A(hd)
    A(ball(1, (0, -0.268, 0.313), F, 9, 5, (0.072, 0.045, 0.036), vg='head'))        # cheeks
    A(ball(1, (0, -0.302, 0.312), FL, 8, 5, (0.032, 0.026, 0.022), vg='head'))       # muzzle
    A(ball(1, (0, -0.292, 0.297), FL, 6, 4, (0.022, 0.02, 0.012), vg='head'))        # chin
    A(cube((0.018, 0.012, 0.012), (0, -0.326, 0.323), m=N, taper=(1.4, 0.6), vg='head'))
    for s in (1, -1):
        A(cyl(0.03, 0.055, (s * 0.04, -0.243, 0.398), (R(-8), R(s * 16), 0), F, 4, r2=0.003, scale=(1, 0.55, 1), vg='head'))
        A(cyl(0.019, 0.038, (s * 0.04, -0.255, 0.393), (R(-8), R(s * 16), 0), N, 4, r2=0.002, scale=(1, 0.25, 1), vg='head'))
        A(ball(0.0155, (s * 0.028, -0.309, 0.345), E, 8, 6, (1, 0.6, 0.85), vg='head', uv='front'))
        # legs
        x = s * 0.05; k = 'L' if s > 0 else 'R'
        A(seg((x, -0.13, 0.225), (x, -0.135, 0.11), 0.03, 0.023, F, 7, vg=f'leg.F{k}'))
        A(ball(0.024, (x, -0.135, 0.11), F, 6, 4, vg=f'paw.F{k}'))
        A(seg((x, -0.135, 0.11), (x, -0.14, 0.022), 0.021, 0.019, F, 7, vg=f'paw.F{k}'))
        A(ball(1, (x, -0.152, 0.014), FL, 7, 4, (0.022, 0.03, 0.014), vg=f'paw.F{k}'))
        xb = s * 0.056
        A(ball(1, (xb, 0.135, 0.175), F, 8, 5, (0.04, 0.075, 0.075), vg=f'leg.B{k}'))     # haunch
        A(seg((xb, 0.15, 0.14), (xb, 0.17, 0.10), 0.026, 0.022, F, 7, vg=f'leg.B{k}'))
        A(ball(0.022, (xb, 0.17, 0.10), F, 6, 4, vg=f'paw.B{k}'))
        A(seg((xb, 0.17, 0.10), (xb, 0.155, 0.022), 0.02, 0.018, F, 7, vg=f'paw.B{k}'))
        A(ball(1, (xb, 0.142, 0.014), FL, 7, 4, (0.022, 0.03, 0.014), vg=f'paw.B{k}'))
    tp = [(0, 0.215, 0.235), (0, 0.27, 0.205), (0, 0.32, 0.16), (0, 0.355, 0.105), (0, 0.375, 0.045)]
    for i in range(4):
        A(seg(tp[i], tp[i + 1], 0.02 - i * 0.0015, 0.0185 - i * 0.0015, F, 6, vg=f'tail{i + 1}'))
        A(ball(0.0185 - i * 0.0015, tp[i + 1], F, 6, 4, vg=f'tail{i + 1}'))
    body = join(P, name + '_Body', origin=None)
    bones = [('root', (0, 0, 0), (0, 0.1, 0), None),
             ('spine', (0, 0.17, 0.205), (0, 0.0, 0.215), 'root'),
             ('chest', (0, 0.0, 0.215), (0, -0.17, 0.235), 'spine'),
             ('neck', (0, -0.17, 0.245), (0, -0.225, 0.3), 'chest'),
             ('head', (0, -0.225, 0.3), (0, -0.31, 0.34), 'neck')]
    for s, k in ((1, 'L'), (-1, 'R')):
        x = s * 0.05; xb = s * 0.056
        bones += [(f'leg.F{k}', (x, -0.13, 0.225), (x, -0.135, 0.11), 'chest'), (f'paw.F{k}', (x, -0.135, 0.11), (x, -0.15, 0.015), f'leg.F{k}'),
                  (f'leg.B{k}', (xb, 0.14, 0.18), (xb, 0.17, 0.10), 'spine'), (f'paw.B{k}', (xb, 0.17, 0.10), (xb, 0.145, 0.015), f'leg.B{k}')]
    par = 'spine'
    for i in range(4):
        bones.append((f'tail{i + 1}', tp[i], tp[i + 1], par)); par = f'tail{i + 1}'
    arm = make_armature(name, bones); bind(body, arm)
    arm['rp_kind'] = 'cat'; arm['poses'] = json.dumps(CAT_PRESETS); arm['walk'] = json.dumps(CAT_WALK)
    return arm

# ======================= HUMANS =======================
HUMAN_PRESETS = {
    'stand': {'upperarm.L': (0, -6, 0), 'upperarm.R': (0, 6, 0), 'forearm.L': (-8, 0, 0), 'forearm.R': (-8, 0, 0)},
    'stand_relaxed': {'upperarm.L': (4, -5, 0), 'upperarm.R': (-3, 5, 0), 'forearm.L': (-14, 0, 0), 'forearm.R': (-6, 0, 0),
                      'hips': (0, 0, 4), 'thigh.R': (-4, 0, 0), 'shin.R': (8, 0, 0), 'head': (0, 0, -6)},
    'sit': {'root': {'loc': (0, 0, -0.415)}, 'thigh.L': (-88, 0, 3), 'thigh.R': (-88, 0, -3), 'shin.L': (88, 0, 0), 'shin.R': (88, 0, 0),
            'upperarm.L': (-18, -4, 0), 'upperarm.R': (-18, 4, 0), 'forearm.L': (-55, 0, 0), 'forearm.R': (-55, 0, 0), 'spine': (4, 0, 0)},
    'lie_back': {'root': {'rot': (-90, 0, 0), 'loc': (0, 0, 0.12)}, 'upperarm.L': (0, -10, 0), 'upperarm.R': (0, 10, 0),
                 'head': (-8, 0, 0), 'foot.L': (-50, 0, 0), 'foot.R': (-50, 0, 0)},
    'lie_sleep': {'root': {'rot': (-90, 0, 0), 'loc': (0, 0, 0.12)}, 'upperarm.L': (0, -35, 0), 'forearm.L': (0, 0, 0),
                  'upperarm.R': (-150, 0, 20), 'forearm.R': (-60, 0, 0), 'head': (0, 0, 25), 'neck': (-5, 0, 0),
                  'thigh.L': (-15, 0, 4), 'shin.L': (25, 0, 0), 'foot.L': (-45, 0, 0), 'foot.R': (-50, 0, 0)},
    'hold_phone': {'upperarm.L': (0, -6, 0), 'upperarm.R': (-10, 8, 0), 'forearm.R': (-110, 0, 28), 'hand.R': (0, 0, 0),
                   'forearm.L': (-8, 0, 0), 'head': (18, 0, 0)},
    'point': {'upperarm.R': (-85, 0, 10), 'forearm.R': (-5, 0, 0), 'upperarm.L': (0, -6, 0)},
    'look_left': {'head': (0, 0, 30)}, 'look_right': {'head': (0, 0, -30)}, 'look_down': {'head': (25, 0, 0)}, 'look_up': {'head': (-20, 0, 0)},
}

def human(name, H, wid, skin_t, face_t, hair_t, top_t, low_t, foot_t, female):
    k = H / 1.65; w = wid
    S = tmat(name + '_Skin', skin_t, 0.3); FC = tmat(name + '_Face', face_t, 1); HR = tmat(name + '_Hair', hair_t, 0.25)
    TOP = tmat(name + '_Top', top_t, 0.5); LOW = tmat(name + '_Lower', low_t, 0.5); FT = tmat(name + '_Feet', foot_t, 0.3)
    P = []; A = P.append
    z = lambda v: v * k
    for s, kk in ((1, 'L'), (-1, 'R')):
        x = s * 0.09 * w
        A(cube((0.085, 0.235 * k, 0.07), (x, -0.045 * k, 0.035), m=FT, taper=(0.85, 0.6), bevel=0.012, vg=f'foot.{kk}'))
        A(ball(0.04, (x, 0, z(0.07)), FT, 7, 5, (1, 1.1, 1), vg=f'shin.{kk}'))
        shin_m = LOW if female else S
        A(seg((x, 0, z(0.07)), (x, 0.0, z(0.47)), 0.034, 0.052, shin_m, 8, vg=f'shin.{kk}'))
        A(ball(0.052, (x, 0, z(0.47)), shin_m, 8, 6, vg=f'shin.{kk}'))
        if female:
            A(seg((x, 0, z(0.47)), (x * 0.95, 0.0, z(0.88)), 0.054, 0.08, LOW, 8, vg=f'thigh.{kk}'))
        else:
            A(seg((x, 0, z(0.47)), (x, 0.0, z(0.62)), 0.054, 0.064, S, 8, vg=f'thigh.{kk}'))
            A(seg((x, 0, z(0.58)), (x * 0.95, 0.0, z(0.88)), 0.074, 0.088, LOW, 8, vg=f'thigh.{kk}'))
        # arms
        xs = s * 0.18 * w
        A(ball(0.05 * w, (xs, 0, z(1.345)), S if female else S, 8, 6, vg=f'upperarm.{kk}'))
        A(seg((xs, 0, z(1.35)), (s * 0.19 * w, 0, z(1.08)), 0.043 * w, 0.036 * w, S, 8, vg=f'upperarm.{kk}'))
        A(ball(0.036 * w, (s * 0.19 * w, 0, z(1.08)), S, 7, 5, vg=f'forearm.{kk}'))
        A(seg((s * 0.19 * w, 0, z(1.08)), (s * 0.195 * w, 0, z(0.84)), 0.035 * w, 0.026 * w, S, 8, vg=f'forearm.{kk}'))
        A(cube((0.03, 0.075, 0.1 * k), (s * 0.197 * w, -0.005, z(0.84) - 0.05 * k), m=S, taper=(0.8, 0.85), bevel=0.01, vg=f'hand.{kk}'))
    # torso
    A(ball(1, (0, 0, z(0.9)), LOW, 10, 6, (0.165 * w, 0.11 * w, 0.11 * k), vg='hips'))
    A(seg((0, 0, z(0.9)), (0, 0, z(1.12)), 0.125 * w, 0.135 * w, TOP, 10, vg='spine', scale_xy=(1, 0.72)))
    A(seg((0, 0, z(1.12)), (0, 0, z(1.30)), 0.135 * w, 0.15 * w, TOP, 10, vg='spine', scale_xy=(1, 0.7)))
    if female:
        for s in (1, -1): A(ball(0.052, (s * 0.058, -0.072, z(1.2)), TOP, 8, 6, (1, 0.9, 0.95), vg='spine'))
    A(ball(1, (0, 0, z(1.33)), S, 10, 7, (0.17 * w, 0.095 * w, 0.075 * k), vg='spine'))
    # tank-top straps: thin band cut from a finer copy of the shoulder ball
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=24, radius=1)
    bmesh.ops.scale(bm, vec=Vector((0.17 * w * 1.035, 0.095 * w * 1.06, 0.075 * k * 1.06)), verts=bm.verts)
    bmesh.ops.translate(bm, vec=Vector((0, 0, z(1.33))), verts=bm.verts)
    sx = 0.085 * w if female else 0.1 * w; sw = 0.016 if female else 0.032
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if not (abs(abs(f.calc_center_median().x) - sx) < sw and f.calc_center_median().z > z(1.3))], context='FACES')
    A(_obj(bm, TOP, False, 'spine'))
    A(seg((0, 0, z(1.36)), (0, 0.005, z(1.48)), 0.047 * w, 0.045 * w, S, 8, vg='neck'))
    hz = z(1.54); hr = 0.11 * k
    hd = ball(1, (0, 0, hz), FC, 10, 8, (0.08 * w, 0.097 * k, hr), vg='head', uv='front'); shape_head(hd, hz, hr, 0.3); A(hd)
    A(poly([(0, -0.094 * k, hz + 0.03), (-0.015, -0.093 * k, hz - 0.018), (0.015, -0.093 * k, hz - 0.018), (0, -0.115 * k, hz - 0.014)],
           [(0, 1, 3), (0, 3, 2), (1, 2, 3)], S, vg='head'))
    for s in (1, -1): A(ball(1, (s * 0.079 * w, 0.005, hz), S, 6, 5, (0.012, 0.024, 0.033), vg='head'))
    # hair shell (face opening cut out)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=9, radius=1)
    hs = (0.088 * w, 0.104 * k, 0.118 * k) if female else (0.086 * w, 0.102 * k, 0.116 * k)
    bmesh.ops.scale(bm, vec=Vector(hs), verts=bm.verts); bmesh.ops.translate(bm, vec=Vector((0, 0.008, hz + 0.008)), verts=bm.verts)
    cut = hz + (0.055 if female else 0.07) * k
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.calc_center_median().y < -0.02 and f.calc_center_median().z < cut], context='FACES')
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.calc_center_median().z < hz - (0.02 if female else 0.0) * k and f.calc_center_median().y < 0.04], context='FACES')
    A(_obj(bm, HR, False, 'head'))
    if female:
        A(ball(1, (0, 0.085, hz - 0.04 * k), HR, 8, 6, (0.075, 0.04, 0.09 * k), vg='head'))       # back hair volume
        A(seg((0, 0.1, hz + 0.03), (0, 0.135, hz - 0.2 * k), 0.032, 0.01, HR, 6, vg='head'))        # ponytail
        A(cyl(0.03, 0.018, (0, 0.098, hz + 0.035), (R(70), 0, 0), mat('HairTie', (0.05, 0.05, 0.06)), 8, vg='head'))
    else:
        rr = random.Random(5)
        for i in range(26):
            a = rr.uniform(0, 2 * math.pi); el = rr.uniform(R(25), R(85))
            if math.sin(a) < -0.5 and el < R(50): continue
            p = (math.cos(a) * math.cos(el) * 0.079, 0.008 + math.sin(a) * math.cos(el) * 0.094, hz + 0.008 + math.sin(el) * 0.1 * k)
            A(ico(rr.uniform(0.018, 0.026), p, HR, 1, (1.3, 1.3, 0.4), (rr.uniform(0, 3), rr.uniform(0, 3), 0), vg='head'))
    body = join(P, name + '_Body', origin=None)
    bones = [('root', (0, 0, 0), (0, 0.15, 0), None), ('hips', (0, 0, z(0.9)), (0, 0, z(1.0)), 'root'),
             ('spine', (0, 0, z(1.0)), (0, 0, z(1.33)), 'hips'), ('neck', (0, 0, z(1.36)), (0, 0, z(1.45)), 'spine'),
             ('head', (0, 0, z(1.45)), (0, 0, z(1.65)), 'neck')]
    for s, kk in ((1, 'L'), (-1, 'R')):
        x = s * 0.09 * w
        bones += [(f'upperarm.{kk}', (s * 0.18 * w, 0, z(1.35)), (s * 0.19 * w, 0, z(1.08)), 'spine'),
                  (f'forearm.{kk}', (s * 0.19 * w, 0, z(1.08)), (s * 0.195 * w, 0, z(0.84)), f'upperarm.{kk}'),
                  (f'hand.{kk}', (s * 0.195 * w, 0, z(0.84)), (s * 0.197 * w, 0, z(0.74)), f'forearm.{kk}'),
                  (f'thigh.{kk}', (x, 0, z(0.88)), (x, 0, z(0.47)), 'hips'), (f'shin.{kk}', (x, 0, z(0.47)), (x, 0, z(0.07)), f'thigh.{kk}'),
                  (f'foot.{kk}', (x, 0, z(0.07)), (x, -0.15 * k, 0.02), f'shin.{kk}')]
    arm = make_armature(name, bones); bind(body, arm)
    arm['rp_kind'] = 'human'; arm['poses'] = json.dumps(HUMAN_PRESETS); arm['height_m'] = H
    return arm

def pov_legs():
    PANTS = tmat('POV_Pants', 'pants_dark', 0.5); SK = tmat('POV_Socks', 'socks_grey', 0.3)
    P = []
    for s in (1, -1):
        x = s * 0.11
        P.append(seg((x, 0, 0.09), (x * 1.05, -0.45, 0.16), 0.085, 0.062, PANTS, 8))      # thigh (knee slightly up)
        P.append(ball(0.062, (x * 1.05, -0.45, 0.16), PANTS, 8, 6))
        P.append(seg((x * 1.05, -0.45, 0.16), (x * 1.1, -0.92, 0.075), 0.06, 0.045, PANTS, 8))
        P.append(ball(1, (x * 1.1, -0.95, 0.075), SK, 7, 5, (0.045, 0.05, 0.05)))
        P.append(cube((0.09, 0.07, 0.2), (x * 1.12, -0.985, 0.13), m=SK, taper=(0.85, 0.6), bevel=0.015))   # foot pointing up
    o = join(P, 'POV_Legs', origin=None)
    for v in o.data.vertices: v.co.z += 0.0
    set_origin(o, 'base')
    return o

tabby = register('Cat_Tabby', cat('Cat_Tabby', 'fur_tabby', 'fur_tabby_light', 'eye_cat_green'), 'character', 'brown tabby, rig + poses + walk cycle, ~0.42 m tall at ears')
orange = register('Cat_Orange', cat('Cat_Orange', 'fur_orange', 'fur_orange_light', 'eye_cat_amber'), 'character', 'orange tabby, same rig as Cat_Tabby')
woman = register('Woman', human('Woman', 1.65, 1.0, 'skin_light', 'face_woman', 'hair_darkbrown', 'fabric_black', 'leggings_beige', 'socks_black', True),
                 'character', 'black tank top, beige leggings, black socks, dark ponytail; 1.65 m')
man = register('Man', human('Man', 1.8, 1.12, 'skin_fair', 'face_man', 'hair_redbrown', 'fabric_charcoal', 'shorts_navy', 'skin_fair', False),
               'character', 'red-brown messy hair, dark tank top, navy shorts, barefoot; 1.8 m')
legs = register('POV_Legs', pov_legs(), 'character', "first-person viewer's legs (dark pants, grey socks) lying flat, feet toward -Y, hips at y=+0.53; origin = base centre. Camera ~0.5 m behind the hip end, ~0.5 m up")

if PREVIEW_ONLY:
    # pose sheet for checking presets
    items = []
    for cname, top, poses in (('Cat_Tabby', tabby, ['stand', 'sit', 'lie', 'lie_side', 'look_up']),
                              ('Woman', woman, ['stand', 'sit', 'lie_back', 'hold_phone']), ('Man', man, ['stand_relaxed', 'lie_sleep'])):
        pr = json.loads(top['poses'])
        for p in poses:
            items.append(dict(label=f'{cname} {p}', tops=[top], prep=(lambda t=top, q=pr[p]: apply_pose(t, q)),
                              view=(0.9, -1.0, 0.35) if 'lie' not in p else (0.9, -0.6, 1.2)))
    items.append(dict(label='POV_Legs', tops=[legs]))
    render_tiles('characters', items, res=320, sub='_posecheck')
    sys.exit(0)

organize('characters')
for t in (tabby, orange): apply_pose(t, {})
apply_pose(woman, HUMAN_PRESETS['stand']); apply_pose(man, HUMAN_PRESETS['stand'])
save_export('characters')
items = [dict(label='Cat_Tabby (stand)', tops=[tabby], view=(0.9, -1, 0.35)),
         dict(label='Cat_Tabby (sit)', tops=[tabby], prep=lambda: apply_pose(tabby, CAT_PRESETS['sit']), view=(0.9, -1, 0.35)),
         dict(label='Cat_Tabby (lie)', tops=[tabby], prep=lambda: apply_pose(tabby, CAT_PRESETS['lie']), view=(0.9, -1, 0.5)),
         dict(label='Cat_Orange (stand)', tops=[orange], view=(0.9, -1, 0.35)),
         dict(label='Cat_Orange (sit)', tops=[orange], prep=lambda: apply_pose(orange, CAT_PRESETS['sit']), view=(-0.9, -1, 0.35)),
         dict(label='Cat_Orange (lie_side)', tops=[orange], prep=lambda: apply_pose(orange, CAT_PRESETS['lie_side']), view=(0.4, -1, 1.0)),
         dict(label='Woman (stand)', tops=[woman], view=(0.5, -1, 0.15)),
         dict(label='Woman (sit)', tops=[woman], prep=lambda: apply_pose(woman, HUMAN_PRESETS['sit']), view=(1, -0.8, 0.2)),
         dict(label='Man (stand)', tops=[man], view=(0.5, -1, 0.15)),
         dict(label='Man (lie_sleep)', tops=[man], prep=lambda: apply_pose(man, HUMAN_PRESETS['lie_sleep']), view=(0.3, -0.3, 1.0)),
         dict(label='Woman face', tops=[woman], prep=lambda: apply_pose(woman, HUMAN_PRESETS['stand']), box=((-0.2, -0.2, 1.36), (0.2, 0.2, 1.72)), view=(0.35, -1, 0.05)),
         dict(label='Man face', tops=[man], prep=lambda: apply_pose(man, HUMAN_PRESETS['stand']), box=((-0.22, -0.2, 1.5), (0.22, 0.2, 1.88)), view=(0.35, -1, 0.05)),
         dict(label='POV_Legs', tops=[legs], view=(0.6, -1, 0.6))]
render_tiles('characters', items, res=400)
for t in (tabby, orange): apply_pose(t, {})
apply_pose(woman, HUMAN_PRESETS['stand']); apply_pose(man, HUMAN_PRESETS['stand'])
for o in bpy.context.scene.objects:
    if not o.name.startswith('TILE'): o.hide_render = False
for o in [o for o in bpy.context.scene.objects if o.name.startswith('Tile') or o.name.startswith('TILE')]: D.objects.remove(o)
bpy.ops.wm.save_as_mainfile(filepath=f'{ROOT}/characters/characters.blend', compress=True)
