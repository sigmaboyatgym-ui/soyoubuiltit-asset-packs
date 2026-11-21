# Extra realistic animal builders (hamster, parrot, goldfish bowl) in the same rig conventions as bodies.py.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from rc_cast import *

SIT_UP = {'hips': (-62, 0, 0), 'spine': (-14, 0, 0), 'chest': (-8, 0, 0), 'neck': (30, 0, 0), 'head': (34, 0, 0),
          'leg.FL': (70, 0, 6), 'leg.FR': (70, 0, -6), 'lower.FL': (-60, 0, 0), 'lower.FR': (-60, 0, 0), 'paw.FL': (20, 0, 0), 'paw.FR': (20, 0, 0),
          'leg.BL': (-30, 0, -10), 'leg.BR': (-30, 0, 10), 'lower.BL': (92, 0, 0), 'lower.BR': (92, 0, 0), 'paw.BL': (-62, 0, 0), 'paw.BR': (-62, 0, 0),
          'tail1': (70, 0, 0), 'tail2': (10, 0, 0)}

def add_poses(arm, extra):
    P = json.loads(arm['poses']); P.update(extra); arm['poses'] = json.dumps(P)

def _eyeball(er, ec, m, vg):
    e = ball(er, (0, 0, 0), m, 12, 8, rot=(R(90), 0, 0), vg=vg, uv=None)
    me = e.data; ul = me.uv_layers.new(name='UVMap').data
    for p in me.polygons:
        for li in p.loop_indices:
            c = me.vertices[me.loops[li].vertex_index].co
            ul[li].uv = (0.5 + c.x / (2 * er), 0.5 + c.z / (2 * er)) if c.y < 0 else (0.02, 0.5)
    e.data.transform(Matrix.Translation(ec)); return e

def hamster(name='Hamster'):
    fur = tmat('Hamster_Fur', 'v3_fur_hamster', 0.06); wht = tmat('Hamster_White', 'v3_fur_hamster_white', 0.05)
    pink = tmat('Hamster_Pink', 'v3_pink_skin', 0.02); eye = tmat('Eye_Beady', 'v3_eye_beady', 1, interp='Linear')
    parts = []; A = parts.append
    bc = Vector((0, 0.012, 0.042)); bax = Vector((0.042, 0.06, 0.04))
    def bshape(n):
        x, y, z = n.x, n.y, n.z
        if z < -0.4: z = -0.4 - (z + 0.4) * 0.55                 # flat belly
        return Vector((x, y, z))
    A(latlong(bc, bax, [-75, -55, -35, -15, 5, 25, 45, 65, 80], 16, bshape, [fur, wht], vg='body',
              mat_fn=lambda n: 1 if n.z < -0.35 else 0, name='hbody'))
    hc = Vector((0, -0.045, 0.05)); hax = Vector((0.034, 0.032, 0.03))
    def hshape(n):
        x, y, z = n.x, n.y, n.z
        if y < 0: y *= 1 + 0.25 * sstep(-0.3, -0.9, y) * gauss(z + 0.2, 0.4)   # snout
        if z < 0.1: x *= 1 + 0.18 * gauss(z + 0.25, 0.3)                    # cheek pouches
        return Vector((x, y, z))
    head = latlong(hc, hax, [-75, -55, -35, -15, 5, 25, 45, 65, 80], 16, hshape, [fur, wht], vg='head',
                   mat_fn=lambda n: 1 if (n.z < -0.05 and n.y < 0.2) or (n.y < -0.6 and n.z < 0.25) else 0, name='hhead')
    A(head); surf = Surface(head)
    A(ball(1, hc + Vector((0, -hax.y * 1.25, -hax.z * 0.12)), pink, 6, 4, (0.005, 0.004, 0.004), vg='head'))
    eyes = {}
    for sx, k in ((1, 'L'), (-1, 'R')):
        ec = hc + Vector((sx * hax.x * 0.62, -hax.y * 0.6, hax.z * 0.25)); eyes[k] = ec
        A(_eyeball(0.0055, ec, eye, f'eye.{k}'))
        A(ball(1, hc + Vector((sx * hax.x * 0.62, hax.y * 0.05, hax.z * 0.92)), fur, 8, 5, (0.011, 0.004, 0.011), rot=(0, sx * R(-20), 0), vg=f'ear.{k}'))
        A(ball(1, hc + Vector((sx * hax.x * 0.62, hax.y * 0.0, hax.z * 0.92)), pink, 8, 5, (0.0075, 0.0025, 0.0075), rot=(0, sx * R(-20), 0), vg=f'ear.{k}'))
        for key, y, vgp in (('F', -0.03, f'paw.F{k}'), ('B', 0.045, f'paw.B{k}')):
            A(tube([Vector((sx * 0.024, y, 0.016)), Vector((sx * 0.027, y - 0.004, 0.006)), Vector((sx * 0.027, y - 0.012, 0.003))], [0.007, 0.0055, 0.004], [pink], sides=6,
                   up=(0, -1, 0), vg=vgp, cap=('flat', 'dome'), uv_tile=0.02))
    wm = mat('Whisker', (0.92, 0.9, 0.86))
    for sx in (1, -1):
        o = hc + Vector((sx * hax.x * 0.45, -hax.y * 1.05, -hax.z * 0.15))
        for dz in (0.004, 0.0, -0.004): A(seg(o, o + Vector((sx * 0.03, 0.006, dz)), 0.0004, 0.0002, wm, 3, vg='head'))
    A(ball(1, Vector((0, 0.07, 0.03)), pink, 6, 4, (0.004, 0.006, 0.004), vg='body'))
    bones = [('root', (0, 0, 0), (0, 0, 0.02), None), ('body', (0, 0.06, 0.035), (0, -0.02, 0.045), 'root'), ('head', (0, -0.02, 0.048), (0, -0.08, 0.05), 'body')]
    for sx, k in ((1, 'L'), (-1, 'R')):
        bones += [(f'ear.{k}', tuple(hc + Vector((sx * 0.02, 0, 0.02))), tuple(hc + Vector((sx * 0.024, 0, 0.04))), 'head'),
                  (f'eye.{k}', tuple(eyes[k]), tuple(eyes[k] + Vector((0, -0.012, 0))), 'head'),
                  (f'paw.F{k}', (sx * 0.024, -0.03, 0.02), (sx * 0.027, -0.042, 0.003), 'body'), (f'paw.B{k}', (sx * 0.024, 0.045, 0.02), (sx * 0.027, 0.033, 0.003), 'body')]
    arm = make_armature(name, bones); body = join(parts, name + '_Body', origin=None)
    smooth_weights(body, arm, {'head': 0.012}, rigid=('root', 'eye.L', 'eye.R', 'ear.L', 'ear.R', 'paw.FL', 'paw.FR', 'paw.BL', 'paw.BR'))
    bind(body, arm)
    arm['rp_kind'] = 'hamster'; arm['head_c'] = list(hc); arm['head_axes'] = list(hax)
    arm['poses'] = json.dumps({'stand': {}, 'sit_up': {'body': (-55, 0, 0), 'head': (40, 0, 0), 'paw.FL': (60, 0, 10), 'paw.FR': (60, 0, -10)},
                               'eat': {'body': (-55, 0, 0), 'head': (50, 0, 0), 'paw.FL': (100, 0, 25), 'paw.FR': (100, 0, -25)},
                               'sleep': {'head': (25, 0, 10), 'ear.L': (0, -20, 0), 'ear.R': (0, 20, 0)},
                               'look_left': {'head': (0, 0, 30)}, 'look_right': {'head': (0, 0, -30)}, 'look_up': {'head': (-25, 0, 0)}})
    arm['expressions'] = json.dumps({'neutral': {}})
    arm['walk'] = json.dumps({'frames': 12, 'stride_m': 0.05, 'amp': 30, 'phase': {'FL': 0.0, 'BR': 0.05, 'FR': 0.5, 'BL': 0.55}, 'bob': 0.003, 'tail_sway': 0})
    return arm, body

def parrot(name='Parrot'):
    red = tmat('Macaw_Red', 'v3_feather_red', 0.1); wingm = tmat('Macaw_Wing', 'v3_feather_macaw_wing', 0.1); tailm = tmat('Macaw_Tail', 'v3_feather_macaw_tail', 0.1)
    face = tmat('Macaw_Face', 'v3_face_macaw', 1); beak = tmat('Beak_Ivory', 'v3_beak_ivory', 0.05); beakd = tmat('Beak_Dark', 'v3_beak_dark', 0.05)
    foot = tmat('Bird_Foot', 'v3_bird_foot', 0.05); eye = tmat('Eye_Parrot', 'v3_eye_parrot', 1, interp='Linear')
    parts = []; A = parts.append
    # body: perched upright, slight forward lean
    bp = [Vector((0, 0.05, 0.12)), Vector((0, 0.035, 0.17)), Vector((0, 0.015, 0.24)), Vector((0, -0.005, 0.3)), Vector((0, -0.015, 0.34))]
    A(tube(bp, [(0.04, 0.042), (0.058, 0.055), (0.062, 0.058), (0.05, 0.048), (0.036, 0.036)], [red], sides=12, up=(0, -1, 0),
           vg=lambda c: 'body' if c.z < 0.31 else 'neck', cap=('dome', 'flat'), uv_tile=0.2))
    hc = Vector((0, -0.022, 0.375)); hax = Vector((0.036, 0.042, 0.04))
    head = latlong(hc, hax, [-70, -50, -30, -10, 10, 30, 50, 70], 16, None, [face, red], vg='head', mat_fn=lambda n: 0 if n.y < -0.25 else 1, name='phead')
    uv_front_faces(head, 0, ((hc.x - hax.x, hc.z - hax.z), (hc.x + hax.x, hc.z + hax.z))); A(head)
    A(tube([hc + Vector((0, -0.032, 0.012)), hc + Vector((0, -0.055, 0.01)), hc + Vector((0, -0.068, -0.012)), hc + Vector((0, -0.064, -0.034)), hc + Vector((0, -0.055, -0.042))],
           [(0.017, 0.016), (0.016, 0.014), (0.012, 0.01), (0.006, 0.005), (0.002, 0.002)], [beak], sides=8, up=(0, 0, 1), vg='head', cap=('flat', 'dome'), uv_tile=0.03))
    A(tube([hc + Vector((0, -0.03, -0.012)), hc + Vector((0, -0.048, -0.022)), hc + Vector((0, -0.05, -0.03))], [(0.011, 0.013), (0.008, 0.01), (0.004, 0.005)], [beakd],
           sides=8, up=(0, 0, 1), vg='head', cap=('flat', 'dome'), uv_tile=0.03))
    eyes = {}
    for sx, k in ((1, 'L'), (-1, 'R')):
        ec = hc + Vector((sx * hax.x * 0.82, -hax.y * 0.35, hax.z * 0.2)); eyes[k] = ec
        e = _eyeball(0.0065, Vector((0, 0, 0)), eye, f'eye.{k}'); e.data.transform(Matrix.Rotation(R(sx * 70), 4, 'Z')); e.data.transform(Matrix.Translation(ec)); A(e)
    # folded wings (flattened tubes along the sides), long tail
    for sx, k in ((1, 'L'), (-1, 'R')):
        wp = [Vector((sx * 0.048, -0.0, 0.31)), Vector((sx * 0.06, 0.02, 0.25)), Vector((sx * 0.058, 0.045, 0.17)), Vector((sx * 0.045, 0.075, 0.08)), Vector((sx * 0.03, 0.1, 0.0))]
        A(tube(wp, [(0.016, 0.034), (0.018, 0.042), (0.016, 0.04), (0.01, 0.03), (0.004, 0.012)], [wingm], sides=8, up=(sx, 0, 0), vg=f'wing.{k}', cap=('dome', 'dome'), uv_tile=0.34))
    tp = [Vector((0, 0.06, 0.12)), Vector((0, 0.09, 0.03)), Vector((0, 0.12, -0.08)), Vector((0, 0.15, -0.2))]
    A(tube(tp, [(0.012, 0.03), (0.01, 0.028), (0.007, 0.02), (0.002, 0.006)], [tailm], sides=6, up=(0, 1, 0.3), vg='tail', cap=('flat', 'dome'), uv_tile=0.34))
    for sx, k in ((1, 'L'), (-1, 'R')):
        A(tube([Vector((sx * 0.022, 0.01, 0.12)), Vector((sx * 0.024, 0.0, 0.07)), Vector((sx * 0.024, -0.004, 0.045))], [0.008, 0.006, 0.006], [foot], sides=6, up=(0, -1, 0),
               vg=f'leg.{k}', cap=('flat', 'flat'), uv_tile=0.03))
        for dy, dz in ((-0.022, -0.014), (-0.018, -0.008), (0.016, -0.012), (0.014, -0.006)):
            A(tube([Vector((sx * 0.024, -0.004, 0.045)), Vector((sx * 0.024 + sx * (0.006 if abs(dz) < 0.01 else -0.002), -0.004 + dy, 0.045 + dz))], [0.004, 0.0028], [foot], sides=5,
                   up=(0, 0, 1), vg=f'leg.{k}', cap=('flat', 'dome'), uv_tile=0.02))
    bones = [('root', (0, 0, 0), (0, 0, 0.04), None), ('body', (0, 0.04, 0.12), (0, -0.005, 0.31), 'root'), ('neck', (0, -0.005, 0.31), (0, -0.02, 0.345), 'body'),
             ('head', (0, -0.02, 0.345), (0, -0.03, 0.42), 'neck'), ('tail', (0, 0.06, 0.12), (0, 0.15, -0.2), 'body')]
    for sx, k in ((1, 'L'), (-1, 'R')):
        bones += [(f'wing.{k}', (sx * 0.048, 0.0, 0.31), (sx * 0.03, 0.1, 0.0), 'body'), (f'leg.{k}', (sx * 0.022, 0.01, 0.12), (sx * 0.024, -0.004, 0.045), 'body'),
                  (f'eye.{k}', tuple(eyes[k]), tuple(eyes[k] + Vector((sx * 0.012, -0.004, 0))), 'head')]
    arm = make_armature(name, bones); body = join(parts, name + '_Body', origin=None)
    smooth_weights(body, arm, {'neck': 0.02, 'head': 0.015, 'tail': 0.015}, rigid=('root', 'eye.L', 'eye.R', 'leg.L', 'leg.R', 'wing.L', 'wing.R'))
    bind(body, arm)
    arm['rp_kind'] = 'bird'; arm['head_c'] = list(hc); arm['head_axes'] = list(hax)
    arm['poses'] = json.dumps({'perch': {}, 'wings_open': {'wing.L': (0, -95, -20), 'wing.R': (0, 95, 20), 'tail': (-10, 0, 0), 'head': (-10, 0, 0)},
                               'flap_up': {'wing.L': (0, -150, -10), 'wing.R': (0, 150, 10)}, 'flap_down': {'wing.L': (0, -40, -30), 'wing.R': (0, 40, 30)},
                               'head_tilt': {'head': (0, 28, 0)}, 'bob': {'body': (18, 0, 0), 'head': (20, 0, 0)},
                               'look_left': {'neck': (0, 0, 25), 'head': (0, 0, 35)}, 'look_right': {'neck': (0, 0, -25), 'head': (0, 0, -35)},
                               'look_up': {'head': (-30, 0, 0)}, 'look_down': {'head': (35, 0, 0)}})
    arm['expressions'] = json.dumps({'neutral': {}})
    return arm, body

def goldfish_bowl(name='Goldfish_Bowl'):
    glass = glass_mat('Bowl_Glass', (0.82, 0.9, 0.92), 0.22); water = glass_mat('Bowl_Water', (0.55, 0.75, 0.85), 0.16)
    grav = tmat('Gravel', 'v3_gravel', 0.06); plant = tmat('Plant_Green', 'v3_plant_green', 0.05)
    sc = tmat('Goldfish_Scales', 'v3_scales_gold', 0.04); fin = tmat('Goldfish_Fin', 'v3_fin_orange', 0.03); eye = tmat('Eye_Fish', 'v3_eye_fish', 1, interp='Linear')
    prof = [(0.0, 0.0), (0.07, 0.0), (0.11, 0.025), (0.13, 0.07), (0.13, 0.12), (0.115, 0.165), (0.085, 0.2), (0.088, 0.206), (0.12, 0.17), (0.136, 0.12), (0.136, 0.07),
            (0.115, 0.02), (0.074, -0.005), (0.0, -0.005)]
    bowl = [lathe(prof, glass, 16, uv=None)]
    wprof = [(0.0, 0.004), (0.068, 0.004), (0.106, 0.028), (0.125, 0.07), (0.125, 0.12), (0.112, 0.155), (0.0, 0.155)]
    bowl.append(lathe(wprof, water, 16, uv=None))
    bowl.append(lathe([(0.0, 0.005), (0.07, 0.005), (0.095, 0.02), (0.0, 0.03)], grav, 16))
    for i, (x, y) in enumerate(((-0.05, 0.03), (-0.04, 0.045), (-0.06, 0.02))):
        bowl.append(tube([Vector((x, y, 0.02)), Vector((x + 0.005, y, 0.06)), Vector((x - 0.004, y + 0.003, 0.1 + 0.01 * i))], [(0.002, 0.008), (0.002, 0.009), (0.001, 0.003)],
                         [plant], sides=4, up=(0, 1, 0), cap=('flat', 'flat'), uv_tile=0.05))
    top = join(bowl, name, origin='base')
    # fish (own little rig, parented to the bowl)
    fp = []; F = fp.append; c = Vector((0.015, -0.01, 0.085))
    F(latlong(c, (0.011, 0.024, 0.014), [-70, -45, -20, 0, 20, 45, 70], 12, lambda n: Vector((n.x, n.y, n.z * (1 + 0.15 * max(0, -n.y)))), [sc], vg=lambda q: 'fish' if q.y < c.y + 0.012 else 'tail', name='fish', uv='side'))
    for sgn in (1, -1):
        F(poly([c + Vector((0, 0.02, 0)), c + Vector((0, 0.05, sgn * 0.022)), c + Vector((0, 0.044, 0))], [(0, 1, 2)], fin, solidify=0.0015, vg='tail'))
    F(poly([c + Vector((0, -0.008, 0.012)), c + Vector((0, 0.014, 0.022)), c + Vector((0, 0.016, 0.01))], [(0, 1, 2)], fin, solidify=0.0012, vg='fish'))
    for sx in (1, -1):
        F(poly([c + Vector((sx * 0.01, -0.008, -0.006)), c + Vector((sx * 0.02, 0.0, -0.012)), c + Vector((sx * 0.011, 0.002, -0.006))], [(0, 1, 2)], fin, solidify=0.001, vg='fish'))
        F(_eyeball(0.0032, c + Vector((sx * 0.0085, -0.014, 0.004)), eye, 'fish'))
    fbones = [('root', tuple(c - Vector((0, 0, 0.02))), tuple(c - Vector((0, 0, 0.005))), None), ('fish', tuple(c + Vector((0, 0.012, 0))), tuple(c + Vector((0, -0.024, 0))), 'root'),
              ('tail', tuple(c + Vector((0, 0.012, 0))), tuple(c + Vector((0, 0.05, 0))), 'fish')]
    farm = make_armature('Goldfish', fbones); fbody = join(fp, 'Goldfish_Body', origin=None)
    smooth_weights(fbody, farm, {'tail': 0.008}, rigid=('root',)); bind(fbody, farm)
    farm['rp_kind'] = 'fish'
    farm['poses'] = json.dumps({'swim': {}, 'tail_left': {'tail': (0, 0, 30)}, 'tail_right': {'tail': (0, 0, -30)}, 'turn_left': {'fish': (0, 0, 40), 'tail': (0, 0, 25)},
                                'turn_right': {'fish': (0, 0, -40), 'tail': (0, 0, -25)}, 'up': {'fish': (-20, 0, 0)}})
    farm['expressions'] = json.dumps({'neutral': {}})
    farm.parent = top; farm.matrix_parent_inverse = top.matrix_world.inverted()
    return top, farm

def parrot_perch(name='Parrot_Perch'):
    wood = tmat('Perch_Wood', 'v2_wood_walnut', 0.3); brass = tmat('Perch_Brass', 'v2_brass', 0.2)
    P = [cyl(0.2, 0.03, (0, 0, 0.015), m=wood, seg=14), cyl(0.018, 1.2, (0, 0, 0.63), m=brass, seg=8),
         seg((-0.22, 0, 1.24), (0.22, 0, 1.24), 0.018, m=wood, sides=8), cyl(0.06, 0.04, (0.2, 0, 1.2), m=brass, seg=10)]
    return join(P, name)
