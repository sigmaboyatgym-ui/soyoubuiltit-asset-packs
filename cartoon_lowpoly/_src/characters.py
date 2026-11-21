import sys; sys.path.insert(0, '/workspace/assets_lowpoly/_src')
from lplib import *
import json
reset()
WHITE_EYE = mat('EyeWhite', (0.97, 0.97, 0.97), 0.3)
PUPIL = mat('Pupil', (0.01, 0.01, 0.015), 0.2)
HL = mat('EyeHighlight', (1, 1, 1), 0.2, emit=2.0)
MOUTH = mat('Mouth', (0.25, 0.03, 0.04), 0.5)

HUMAN_KEYS = ['Smile', 'Frown', 'MouthOpen', 'BrowsUp', 'BrowsAngry', 'BrowsWorried', 'Blink', 'Squint', 'LookLeft', 'LookRight']
HUMAN_PRESETS = {
    'neutral': {}, 'happy': {'Smile': 1, 'BrowsUp': 0.4}, 'worried': {'BrowsWorried': 1, 'Frown': 0.5},
    'shock': {'MouthOpen': 1, 'BrowsUp': 1}, 'angry': {'BrowsAngry': 1, 'Frown': 0.7, 'Squint': 0.35},
    'determined': {'BrowsAngry': 0.55, 'Smile': 0.25}, 'scared': {'BrowsWorried': 1, 'MouthOpen': 0.6},
    'sleepy': {'Blink': 0.65, 'Frown': 0.2}, 'suspicious': {'Squint': 0.7, 'BrowsAngry': 0.3, 'LookLeft': 1}}

def hair_clumps(P, m, n, rmin, rmax, elmin, seed, front_cut=-0.12, center=(0, 0, 1.54), rad=0.29, flat=0.8, vg='head', sub=1):
    rr = random.Random(seed)
    for i in range(n):
        a = rr.uniform(0, 2 * math.pi); el = rr.uniform(R(elmin), R(88))
        x = math.cos(a) * math.cos(el) * rad; y = math.sin(a) * math.cos(el) * rad; z = math.sin(el) * rad
        if y < front_cut and el < R(55): continue
        P.append(ico(rr.uniform(rmin, rmax), (center[0] + x, center[1] + y, center[2] + z), m, sub=sub, scale=(1, 1, flat), rot=(rr.uniform(0, 3), rr.uniform(0, 3), 0), vg=vg))

def humanoid(name, st):
    skin = mat(st['skin_name'], st['skin'], 0.55)
    top = mat(st['top_name'], st['top'], 0.75); top2 = mat(st['top_name'] + '_Dark', [c * 0.72 for c in st['top']], 0.8)
    pants = mat(st['pants_name'], st['pants'], 0.8); shoe = mat(st['shoe_name'], st['shoe'], 0.5)
    sole = mat(st['shoe_name'] + '_Sole', st.get('sole', (0.55, 0.035, 0.04)), 0.6)
    hair = mat(st['hair_name'], st['hair'], 0.6)
    brow = mat(st['hair_name'] + '_Brow', [c * 0.8 for c in st['hair']], 0.6)
    eyew = mat('EyeWhiteZ', (0.85, 0.82, 0.55), 0.4) if st.get('zombie') else WHITE_EYE
    P = []; A = P.append
    # legs
    for s, k in ((1, 'L'), (-1, 'R')):
        x = s * 0.11
        A(ball(1, (x, 0, 0.5), pants, 8, 6, (0.1, 0.1, 0.18), vg=f'thigh.{k}'))
        A(ball(1, (x, 0, 0.23), pants, 8, 6, (0.092, 0.092, 0.17), vg=f'shin.{k}'))
        A(cube((0.17, 0.3, 0.13), (x, -0.05, 0.075), m=shoe, bevel=0.04, bseg=1, vg=f'shin.{k}'))
        A(cube((0.175, 0.31, 0.03), (x, -0.05, 0.015), m=sole, bevel=0.01, vg=f'shin.{k}'))
    # torso
    A(ico(1, (0, 0, 0.92), top, 2, (0.28, 0.21, 0.34), vg='spine'))
    style = st.get('top_style', 'hoodie')
    if style == 'hoodie':
        A(cube((0.3, 0.05, 0.12), (0, -0.185, 0.79), m=top2, bevel=0.03, vg='spine'))
        A(torus(0.17, 0.06, (0, 0.03, 1.2), (R(20), 0, 0), top2, 12, 6, vg='spine'))
        for s in (1, -1): A(cyl(0.012, 0.16, (s * 0.05, -0.2, 1.05), (R(8), 0, 0), mat('String', (0.92, 0.92, 0.9)), 5, vg='spine'))
    elif style == 'shirt':
        A(torus(0.11, 0.035, (0, -0.02, 1.2), (R(15), 0, 0), top2, 10, 5, vg='spine'))
        for z in (1.08, 0.96, 0.84): A(ball(0.018, (0, -0.205, z), mat('Button', (0.95, 0.9, 0.8)), 6, 4, vg='spine'))
    elif style == 'jacket':
        A(cube((0.025, 0.04, 0.5), (0, -0.2, 0.92), m=mat('Zipper', (0.85, 0.85, 0.88), 0.3, 0.8), vg='spine'))
        A(torus(0.15, 0.06, (0, 0.0, 1.2), (R(15), 0, 0), top2, 12, 6, vg='spine'))
    if st.get('zombie'):
        rr = random.Random(st['seed'])
        blood = mat('ZombieWound', (0.35, 0.02, 0.03), 0.4); torn = mat('ZombieTorn', (0.12, 0.1, 0.09), 0.9)
        for i in range(4):
            a = rr.uniform(-1.2, 1.2); z = rr.uniform(0.75, 1.1)
            A(ball(1, (math.sin(a) * 0.27, -math.cos(a) * 0.2, z), torn if i % 2 else blood, 8, 5, (0.06, 0.03, 0.05), rot=(0, 0, a), vg='spine'))
        for i in range(7):  # jagged hem
            a = -1.4 + i * 0.47
            A(cyl(0.05, 0.12, (math.sin(a) * 0.25, -math.cos(a) * 0.19, 0.6), (math.pi, 0, 0), top, 3, r2=0.0, vg='spine'))
    # arms
    for s, k in ((1, 'L'), (-1, 'R')):
        sh = Vector((s * 0.27, 0, 1.14)); dv = Vector((s * math.sin(R(10)), 0, -math.cos(R(10))))
        A(ball(1, sh + dv * 0.12, top, 8, 6, (0.085, 0.085, 0.15), rot=(0, R(-s * 10), 0), vg=f'upperarm.{k}'))
        A(ball(1, sh + dv * 0.33, top if not st.get('short_sleeve') else skin, 8, 6, (0.075, 0.075, 0.14), rot=(0, R(-s * 10), 0), vg=f'forearm.{k}'))
        hand_m = mat(st['glove_name'], st['glove']) if st.get('glove') else skin
        A(ico(0.075, sh + dv * 0.49, hand_m, 1, vg=f'forearm.{k}'))
        if st.get('zombie'):
            A(ball(1, sh + dv * 0.43, top2, 6, 4, (0.08, 0.08, 0.025), vg=f'forearm.{k}'))
    # head
    A(ball(0.07, (0, 0, 1.25), skin, 8, 5, vg='head'))
    A(ico(0.3, (0, 0, 1.54), skin, 2, (1, 0.95, 1), vg='head'))
    for s in (1, -1): A(ball(0.06, (s * 0.3, 0, 1.53), skin, 8, 5, (0.6, 1, 1), vg='head'))
    A(ico(0.035, (0, -0.3, 1.48), skin, 1, vg='head'))
    hs = st['hair_style']
    if hs == 'messy':
        hair_clumps(P, hair, 26, 0.09, 0.13, 25, 3)
        for i, x in enumerate((-0.17, -0.06, 0.06, 0.16)): A(ico(0.1, (x, -0.13, 1.85 - abs(x) * 0.3), hair, 1, (1.1, 0.9, 0.75), vg='head'))
    elif hs == 'gray_sides':
        for x, z in ((-0.26, 1.58), (0.26, 1.58), (-0.21, 1.7), (0.21, 1.7), (-0.24, 1.47), (0.24, 1.47)): A(ico(0.1, (x, 0.06, z), hair, 1, vg='head'))
        A(ball(1, (0, -0.255, 1.42), hair, 8, 5, (0.11, 0.045, 0.035), vg=['head']))
        A(cube((0.5, 0.06, 0.03), (0, -0.05, 1.78), m=mat('CapBrim', (0.2, 0.35, 0.65)), bevel=0.01, vg='head', rot=(R(-10), 0, 0)))
        A(ball(0.27, (0, 0.02, 1.72), mat('Cap', (0.2, 0.35, 0.65), 0.7), 10, 6, (1, 1, 0.55), vg='head'))
    elif hs == 'ponytail':
        hair_clumps(P, hair, 30, 0.1, 0.14, 15, 11, front_cut=-0.1, flat=0.85)
        for i, x in enumerate((-0.18, -0.08, 0.05, 0.17)): A(ico(0.1, (x, -0.14, 1.84 - abs(x) * 0.35), hair, 1, (1.15, 0.85, 0.7), vg='head'))
        A(ico(0.11, (0, 0.33, 1.6), hair, 1, (0.8, 0.9, 1.6), rot=(R(-25), 0, 0), vg='head'))
        A(torus(0.05, 0.02, (0, 0.3, 1.7), (R(70), 0, 0), mat('Scrunchie', (1.0, 0.45, 0.6)), 8, 4, vg='head'))
    elif hs == 'short':
        hair_clumps(P, hair, 18, 0.07, 0.1, 35, 7, flat=0.6, rad=0.29)
    elif hs == 'bald':
        rr = random.Random(5)
        for i in range(5): A(cyl(0.012, 0.12, (rr.uniform(-0.12, 0.12), rr.uniform(-0.1, 0.1), 1.86), (rr.uniform(-0.5, 0.5), rr.uniform(-0.5, 0.5), 0), hair, 4, vg='head'))
        A(ball(1, (0.12, -0.18, 1.72), mat('ZombieWound', (0.35, 0.02, 0.03), 0.4), 8, 5, (0.07, 0.03, 0.05), rot=(R(-30), 0, 0), vg='head'))
    # face
    for s, k in ((1, 'L'), (-1, 'R')):
        ex, ey, ez = s * 0.11, -0.24, 1.57
        if st.get('zombie'):
            A(ball(1, (ex, ey + 0.012, ez), mat('ZombieSocket', (0.2, 0.18, 0.12), 0.8), 10, 6, (0.105, 0.07, 0.125), vg='head'))
        A(ball(1, (ex, ey, ez), eyew, 12, 8, (0.09, 0.07, 0.11), vg=['head', f'F_eye.{k}'], smooth=True))
        ps = 0.45 if st.get('zombie') else 1.0
        A(ball(1, (ex, ey - 0.06, ez), PUPIL, 10, 6, (0.042 * ps, 0.02, 0.05 * ps), vg=['head', f'F_eye.{k}', f'F_pup.{k}'], smooth=True))
        if not st.get('zombie'):
            A(ico(0.011, (ex + 0.016, ey - 0.078, ez + 0.022), HL, 1, vg=['head', f'F_eye.{k}', f'F_pup.{k}']))
        A(cube((0.12, 0.035, 0.032), (ex, -0.285, 1.70), m=brow, bevel=0.01, vg=['head', f'F_brow.{k}'], rot=(0, R(s * (-8 if st.get('zombie') else 0)), 0)))
    A(ball(1, (0, -0.275, 1.38), MOUTH, 12, 6, (0.06, 0.02, 0.03), vg=['head', 'F_mouth'], smooth=True))
    if st.get('zombie'):
        for i in range(3): A(cube((0.018, 0.012, 0.018), ((i - 1) * 0.025, -0.293, 1.394), m=mat('ZombieTeeth', (0.85, 0.8, 0.6)), vg=['head', 'F_mouth']))
    body = join(P, name + '_Mesh', origin=None)
    # shape keys
    def curve(a):
        return lambda co, c: Vector((c.x + (co.x - c.x) * 1.12, co.y, co.z + a * (((co.x - c.x) / 0.065) ** 2) - a * 0.4))
    add_shape(body, 'Smile', [('F_mouth', curve(0.045))])
    add_shape(body, 'Frown', [('F_mouth', curve(-0.035))])
    add_shape(body, 'MouthOpen', [('F_mouth', lambda co, c: Vector((c.x + (co.x - c.x) * 0.85, co.y, c.z + (co.z - c.z) * 2.6 - 0.015)))])
    up = lambda co, c: Vector((co.x, co.y, co.z + 0.035))
    add_shape(body, 'BrowsUp', [('F_brow.L', up), ('F_brow.R', up)])
    tilt = lambda k, dz: (lambda co, c: Vector((co.x, co.y, co.z + k * (co.x - c.x) * (1 if c.x > 0 else -1) + dz)))
    add_shape(body, 'BrowsAngry', [('F_brow.L', tilt(0.45, -0.012)), ('F_brow.R', tilt(0.45, -0.012))])
    add_shape(body, 'BrowsWorried', [('F_brow.L', tilt(-0.45, 0.012)), ('F_brow.R', tilt(-0.45, 0.012))])
    sq = lambda f: (lambda co, c: Vector((co.x, co.y, c.z + (co.z - c.z) * f)))
    add_shape(body, 'Blink', [('F_eye.L', sq(0.1)), ('F_eye.R', sq(0.1))])
    add_shape(body, 'Squint', [('F_eye.L', sq(0.55)), ('F_eye.R', sq(0.55))])
    mv = lambda dx: (lambda co, c: Vector((co.x + dx, co.y + abs(dx) * 0.3, co.z)))
    add_shape(body, 'LookLeft', [('F_pup.L', mv(0.032)), ('F_pup.R', mv(0.032))])
    add_shape(body, 'LookRight', [('F_pup.L', mv(-0.032)), ('F_pup.R', mv(-0.032))])
    strip_groups(body)
    arm = make_armature(name, [
        ('root', (0, 0, 0), (0, 0.3, 0), None), ('hips', (0, 0, 0.62), (0, 0, 0.8), 'root'),
        ('spine', (0, 0, 0.8), (0, 0, 1.2), 'hips'), ('head', (0, 0, 1.22), (0, 0, 1.86), 'spine'),
        *[b for s, k in ((1, 'L'), (-1, 'R')) for b in (
            (f'upperarm.{k}', (s * 0.27, 0, 1.14), (s * 0.31, 0, 0.9), 'spine'),
            (f'forearm.{k}', (s * 0.31, 0, 0.9), (s * 0.355, 0, 0.66), f'upperarm.{k}'),
            (f'thigh.{k}', (s * 0.11, 0, 0.62), (s * 0.11, 0, 0.36), 'hips'),
            (f'shin.{k}', (s * 0.11, 0, 0.36), (s * 0.11, 0, 0.06), f'thigh.{k}'))]])
    bind(body, arm)
    arm['expressions'] = json.dumps(HUMAN_PRESETS); arm['face_mesh'] = body.name
    return arm, body

BRO = dict(skin_name='Skin', skin=(0.93, 0.62, 0.45), top_name='Hoodie_Red', top=(0.75, 0.06, 0.06), pants_name='Jeans', pants=(0.06, 0.09, 0.2),
           shoe_name='Sneaker', shoe=(0.92, 0.92, 0.9), hair_name='Hair_Brown', hair=(0.07, 0.025, 0.008), hair_style='messy', top_style='hoodie')
CHARS = [
    ('Brother', BRO, 'hero: red hoodie, messy hair (matches brother_bunker4_3d)'),
    ('Zombie_A', dict(skin_name='ZSkin_Green', skin=(0.45, 0.6, 0.35), top_name='ZShirt_Blue', top=(0.25, 0.35, 0.5), pants_name='ZPants_Brown', pants=(0.3, 0.22, 0.15),
                      shoe_name='ZShoe', shoe=(0.3, 0.28, 0.25), sole=(0.15, 0.13, 0.12), hair_name='ZHair', hair=(0.12, 0.1, 0.08), hair_style='short', top_style='shirt', zombie=True, seed=2), 'generic zombie, torn office shirt'),
    ('Zombie_B', dict(skin_name='ZSkin_Gray', skin=(0.55, 0.58, 0.5), top_name='ZTee_Mustard', top=(0.7, 0.55, 0.15), pants_name='ZJeans', pants=(0.15, 0.2, 0.3),
                      shoe_name='ZShoe2', shoe=(0.5, 0.15, 0.1), sole=(0.2, 0.2, 0.2), hair_name='ZHair2', hair=(0.3, 0.3, 0.28), hair_style='bald', top_style='tee', short_sleeve=True, zombie=True, seed=9), 'generic zombie, bald, t-shirt'),
    ('Neighbor_Old', dict(skin_name='NSkin', skin=(0.85, 0.6, 0.48), top_name='NShirt_Green', top=(0.25, 0.42, 0.3), pants_name='NPants_Khaki', pants=(0.42, 0.36, 0.28),
                          shoe_name='NBoot', shoe=(0.35, 0.22, 0.12), sole=(0.15, 0.1, 0.06), hair_name='NHair_Gray', hair=(0.75, 0.75, 0.72), hair_style='gray_sides', top_style='shirt', glove_name='NGlove', glove=(0.35, 0.7, 0.3)), 'older neighbor, cap, mustache, garden gloves'),
    ('Neighbor_Woman', dict(skin_name='CSkin', skin=(0.55, 0.36, 0.24), top_name='CJacket_Purple', top=(0.42, 0.2, 0.62), pants_name='CLeggings', pants=(0.08, 0.08, 0.1),
                            shoe_name='CSneaker', shoe=(0.2, 0.75, 0.7), sole=(0.95, 0.95, 0.95), hair_name='CHair_Black', hair=(0.03, 0.02, 0.02), hair_style='ponytail', top_style='jacket'), 'civilian, purple jacket, ponytail'),
]
rigs = {}
for n, st, note in CHARS:
    arm, body = humanoid(n, st); rigs[n] = (arm, body); register(n, arm, 'character', note)

# ---------------- robot ----------------
def robot(name='Robot'):
    yel = mat('Robot_Yellow', (1.0, 0.55, 0.0), 0.35); yel2 = mat('Robot_Yellow2', (0.85, 0.48, 0.01), 0.45)
    gray = mat('Robot_Gray', (0.28, 0.3, 0.34), 0.35, 0.6); blk = mat('Robot_Black', (0.03, 0.03, 0.035), 0.4)
    hat = mat('Robot_HardHat', (1.0, 0.28, 0.02), 0.3); led = mat('Robot_LED', (1.0, 0.35, 0.05), 0.3, emit=8.0)
    P = []; A = P.append
    for s, k in ((1, 'L'), (-1, 'R')):
        x = s * 0.15
        A(cyl(0.05, 0.32, (x, 0, 0.22), m=gray, seg=8, vg=f'leg.{k}'))
        A(ico(0.065, (x, 0, 0.24), blk, 1, vg=f'leg.{k}'))
        A(cube((0.2, 0.3, 0.1), (x, -0.05, 0.05), m=yel, bevel=0.035, bseg=2, vg=f'leg.{k}'))
    A(cube((0.64, 0.46, 0.6), (0, 0, 0.7), m=yel, bevel=0.12, bseg=2, vg='body'))
    A(cube((0.665, 0.485, 0.1), (0, 0, 0.52), m=blk, bevel=0.03, vg='body'))
    for i in range(7):  # hazard stripes on band
        A(cube((0.04, 0.012, 0.1), (-0.27 + i * 0.09, -0.245, 0.52), rot=(0, R(35), 0), m=yel, vg='body'))
    A(cube((0.3, 0.02, 0.18), (0, -0.235, 0.76), m=yel2, bevel=0.02, vg='body'))
    A(cyl(0.045, 0.02, (0, -0.25, 0.76), (R(90), 0, 0), led, 10, vg='body'))
    for i in range(3): A(cube((0.03, 0.01, 0.03), ((i - 1) * 0.09, -0.247, 0.69), m=blk, vg='body'))
    A(cyl(0.15, 0.04, (0, 0.24, 0.74), (R(90), 0, 0), blk, 10, vg='body'))
    for i in range(4): A(cube((0.26, 0.012, 0.025), (0, 0.262, 0.74), rot=(0, R(i * 45), 0), m=gray, vg='body'))
    for s, k in ((1, 'L'), (-1, 'R')):
        sh = Vector((s * 0.38, 0, 0.88)); dv = Vector((s * math.sin(R(10)), 0, -math.cos(R(10))))
        A(ico(0.075, sh, blk, 1, vg=f'upperarm.{k}'))
        A(cyl(0.045, 0.2, sh + dv * 0.1, (0, R(-s * 10), 0), gray, 8, vg=f'upperarm.{k}'))
        A(ico(0.055, sh + dv * 0.2, blk, 1, vg=f'forearm.{k}'))
        A(cyl(0.045, 0.2, sh + dv * 0.3, (0, R(-s * 10), 0), gray, 8, vg=f'forearm.{k}'))
        A(ico(1, sh + dv * 0.42, gray, 1, (0.08, 0.06, 0.07), vg=f'forearm.{k}'))
        A(cube((0.03, 0.05, 0.06), sh + dv * 0.47 + Vector((0, -0.03, 0)), m=gray, vg=f'forearm.{k}'))
    A(cyl(0.07, 0.1, (0, 0, 1.08), m=blk, seg=8, vg='head'))
    A(cube((0.52, 0.42, 0.36), (0, 0, 1.29), m=yel, bevel=0.1, bseg=2, vg='head'))
    A(cube((0.14, 0.02, 0.05), (0, -0.21, 1.17), m=blk, bevel=0.01, vg=['head', 'F_mouth']))
    for s in (1, -1): A(cyl(0.03, 0.08, (s * 0.27, 0, 1.34), (0, R(90), 0), gray, 8, vg='head'))
    for s, k in ((1, 'L'), (-1, 'R')):
        ex, ez = s * 0.11, 1.31
        A(torus(0.085, 0.02, (ex, -0.21, ez), (R(90), 0, 0), blk, 14, 6, vg='head'))
        A(ball(1, (ex, -0.2, ez), WHITE_EYE, 12, 8, (0.078, 0.05, 0.078), vg=['head', f'F_eye.{k}'], smooth=True))
        A(ball(1, (ex, -0.243, ez - 0.012), PUPIL, 10, 6, (0.03, 0.015, 0.03), vg=['head', f'F_eye.{k}', f'F_pup.{k}'], smooth=True))
        A(ico(0.008, (ex + 0.012, -0.257, ez + 0.002), HL, 1, vg=['head', f'F_eye.{k}', f'F_pup.{k}']))
        A(ball(1, (ex, -0.206, ez + 0.066), gray, 12, 6, (0.083, 0.058, 0.016), vg=['head', f'F_lid.{k}'], smooth=True))
    A(ball(0.27, (0, 0, 1.44), hat, 12, 7, (1, 1, 0.8), vg='hat'))
    A(cyl(0.33, 0.035, (0, -0.03, 1.44), m=hat, seg=14, scale=(1, 1.08, 1), vg='hat'))
    A(cube((0.06, 0.5, 0.06), (0, 0, 1.6), m=hat, bevel=0.02, vg='hat'))
    A(ico(0.04, (0, 0, 1.665), hat, 1, vg='hat'))
    body = join(P, name + '_Mesh', origin=None)
    def lid(f, k=0.0):
        def fn(co, c):
            top = c.z + 0.016
            z = top - (top - co.z) * f
            return Vector((co.x, co.y - 0.004, z + k * (co.x - c.x) * (1 if c.x > 0 else -1)))
        return fn
    add_shape(body, 'LidsHalf', [('F_lid.L', lid(4.2)), ('F_lid.R', lid(4.2))])
    add_shape(body, 'LidsAngry', [('F_lid.L', lid(4.0, 0.45)), ('F_lid.R', lid(4.0, 0.45))])
    add_shape(body, 'LidsSad', [('F_lid.L', lid(3.6, -0.4)), ('F_lid.R', lid(3.6, -0.4))])
    add_shape(body, 'Blink', [('F_lid.L', lid(9.2)), ('F_lid.R', lid(9.2))])
    add_shape(body, 'PupilsSmall', [('F_pup.L', lambda co, c: Vector((c.x + (co.x - c.x) * 0.5, co.y, c.z + (co.z - c.z) * 0.5))),
                                    ('F_pup.R', lambda co, c: Vector((c.x + (co.x - c.x) * 0.5, co.y, c.z + (co.z - c.z) * 0.5)))])
    mv = lambda dx, dz=0: (lambda co, c: Vector((co.x + dx, co.y, co.z + dz)))
    add_shape(body, 'LookLeft', [('F_pup.L', mv(0.03)), ('F_pup.R', mv(0.03))])
    add_shape(body, 'LookRight', [('F_pup.L', mv(-0.03)), ('F_pup.R', mv(-0.03))])
    add_shape(body, 'LookUp', [('F_pup.L', mv(0, 0.03)), ('F_pup.R', mv(0, 0.03))])
    add_shape(body, 'GrillOpen', [('F_mouth', lambda co, c: Vector((co.x, co.y, c.z + (co.z - c.z) * 2.2)))])
    strip_groups(body)
    # steam puff (separate, hidden by default in renders you build; toggle hide_render/hide_viewport)
    steam = mat('Steam', (0.92, 0.94, 0.97), 0.9)
    SP = []; rr = random.Random(4)
    for s in (1, -1):
        for i in range(6):
            t = i / 5
            SP.append(ico(0.04 + t * 0.07, (s * (0.33 + t * 0.22) + rr.uniform(-0.02, 0.02), rr.uniform(-0.03, 0.03), 1.36 + t * 0.32 + rr.uniform(-0.02, 0.02)), steam, 1, vg='head'))
    puff = join(SP, name + '_SteamPuff', origin=None)
    arm = make_armature(name, [
        ('root', (0, 0, 0), (0, 0.3, 0), None), ('body', (0, 0, 0.4), (0, 0, 1.0), 'root'),
        ('head', (0, 0, 1.04), (0, 0, 1.44), 'body'), ('hat', (0, 0, 1.44), (0, 0, 1.7), 'head'),
        *[b for s, k in ((1, 'L'), (-1, 'R')) for b in (
            (f'upperarm.{k}', (s * 0.38, 0, 0.88), (s * 0.415, 0, 0.68), 'body'),
            (f'forearm.{k}', (s * 0.415, 0, 0.68), (s * 0.455, 0, 0.45), f'upperarm.{k}'),
            (f'leg.{k}', (s * 0.15, 0, 0.4), (s * 0.15, 0, 0.05), 'root'))]])
    bind(body, arm); bind(puff, arm)
    arm['expressions'] = json.dumps(ROBOT_PRESETS); arm['face_mesh'] = body.name; arm['steam_mesh'] = puff.name
    return arm, body, puff

ROBOT_PRESETS = {'calm': {}, 'unimpressed': {'LidsHalf': 1}, 'annoyed': {'LidsAngry': 0.7, 'LookLeft': 1}, 'angry': {'LidsAngry': 1, 'GrillOpen': 0.6},
                 'surprised': {'PupilsSmall': 1, 'GrillOpen': 1}, 'sad': {'LidsSad': 1, 'LookRight': 0.5}, 'sleepy': {'Blink': 0.8}, 'thinking': {'LidsHalf': 0.5, 'LookUp': 1}}
rarm, rbody, rpuff = robot('Robot')
register('Robot', rarm, 'character', 'yellow construction robot w/ hard hat; Robot_SteamPuff child mesh = optional steam (hide/show)')
rpuff['lp_hidden'] = False

organize('characters', gap=0.5)
for n, (a, b) in rigs.items(): set_shapes(b, {})
save_export('characters')

# ---------------- previews ----------------
def P_(arm, body, preset, presets, rots=None, steam=None):
    def f():
        set_shapes(body, presets[preset]); pose(arm, rots or {})
        if steam is not None: steam.hide_render = not steam_on[0]
    return f
steam_on = [False]
items = []
items.append(dict(label='Brother', tops=[rigs['Brother'][0]], prep=P_(*rigs['Brother'], 'neutral', HUMAN_PRESETS)))
def rp(preset, steam=False, rots=None):
    def f():
        set_shapes(rbody, ROBOT_PRESETS[preset]); pose(rarm, rots or {}); rpuff.hide_render = not steam
    return f
items.append(dict(label='Robot', tops=[rarm], prep=rp('calm')))
for n in ('Zombie_A', 'Zombie_B'):
    a, b = rigs[n]
    items.append(dict(label=n, tops=[a], prep=P_(a, b, 'shock', HUMAN_PRESETS, {'upperarm.L': (-80, 0, 10), 'upperarm.R': (-75, 0, -10), 'forearm.L': (-10, 0, 0), 'forearm.R': (-15, 0, 0), 'head': (10, 0, 12)})))
for n in ('Neighbor_Old', 'Neighbor_Woman'):
    items.append(dict(label=n, tops=[rigs[n][0]], prep=P_(*rigs[n], 'happy', HUMAN_PRESETS)))
ba, bb = rigs['Brother']
for e in ('happy', 'worried', 'shock', 'angry', 'determined', 'suspicious', 'sleepy', 'scared'):
    items.append(dict(label=f'Brother: {e}', tops=[ba], prep=P_(ba, bb, e, HUMAN_PRESETS), view=(0.25, -1, 0.12), box=((-0.42, -0.4, 1.12), (0.42, 0.4, 1.98))))
items.append(dict(label='Brother: posed (run)', tops=[ba], prep=P_(ba, bb, 'determined', HUMAN_PRESETS, {'thigh.L': (-45, 0, 0), 'shin.L': (60, 0, 0), 'thigh.R': (30, 0, 0), 'shin.R': (30, 0, 0), 'upperarm.L': (40, 0, 0), 'upperarm.R': (-50, 0, 0), 'forearm.R': (-40, 0, 0), 'forearm.L': (-30, 0, 0), 'spine': (-10, 0, 0)})))
for e, st in (('unimpressed', False), ('annoyed', False), ('angry', True), ('surprised', False), ('sad', False), ('thinking', False)):
    items.append(dict(label=f'Robot: {e}' + (' + steam' if st else ''), tops=[rarm], prep=rp(e, st, {'upperarm.L': (0, 0, 35), 'upperarm.R': (0, 0, -35)} if e == 'angry' else ({'head': (0, 0, 15), 'hat': (-12, 0, 0)} if e == 'thinking' else None)), view=(0.25, -1, 0.12), box=((-0.62, -0.4, 0.9), (0.62, 0.4, 1.8)) if not st else None))
render_tiles('characters', items, 'WORKBENCH', 400)
print('CHARACTERS DONE', len(ASSETS))
