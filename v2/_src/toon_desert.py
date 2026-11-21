import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from toonkit import *
from v2lib import _obj, _xf, box_uv
reset(); PACK = 'toon_desert'
sand = TT('Sand', 't_sand', 0.25); rock = TT('Canyon', 't_canyon', 5.0); road = TT('Road', 't_road', 1, interp='Linear')
cg = C('#5fa85a'); cgd = C('#3f8a4a'); brn = C('#a8703f'); bone = C('#f3ead6'); pink = C('#f2a1c0'); yel = C('#f6c443'); red = C('#e0473f'); rk = C('#c9825a'); wht = C('#fbf8f1'); blk = C('#2c2a2e')
def ground(w, d, amp=0.0, seed=1, n=24, m=sand):
    bm = bmesh.new(); rows = []
    for i in range(n + 1):
        rows.append([bm.verts.new((-w / 2 + w * j / n, -d / 2 + d * i / n, 0)) for j in range(n + 1)])
    for i in range(n):
        for j in range(n): bm.faces.new((rows[i][j], rows[i][j + 1], rows[i + 1][j + 1], rows[i + 1][j]))
    if amp:
        rr = random.Random(seed); bumps = [(rr.uniform(-w / 2, w / 2), rr.uniform(-d / 2, d / 2), rr.uniform(0.8, 2.0)) for _ in range(6)]
        for v in bm.verts:
            edge = min(1, (w / 2 - abs(v.co.x)) / 1.0, (d / 2 - abs(v.co.y)) / 1.0)
            v.co.z = amp * max(0, edge) * sum(math.exp(-((v.co.x - x) ** 2 + (v.co.y - y) ** 2) / r ** 2) for x, y, r in bumps)
    box_uv(bm, 0.25)
    return _obj(bm, m, True, None, name='ground')
tsimple('Desert_Ground', [ground(10, 10, 0.0)], 'structure', '10 x 10 m flat sand; top at z=0', origin=(0, 0, 0))
tsimple('Sand_Dunes', [ground(8, 8, 0.6, 3)], 'terrain', '8 x 8 m soft dunes, edges at z=0 (blend with Desert_Ground)', origin=(0, 0, 0))
def mesa(w, d, h, seed=1, steps=3):
    rr = random.Random(seed); P = []
    for i in range(steps):
        k = 1 - i * 0.18; z0 = h * i / steps; hh = h / steps
        P.append(lathe([(0, z0), (w * k / 2, z0), (w * k * 0.47, z0 + hh * 0.95), (w * k * 0.45, z0 + hh), (0, z0 + hh)], rock, 9, scale=(1, d / w, 1)))
    return P
tsimple('Mesa', mesa(6, 4, 4.5, 2), 'terrain', '6 x 4 x 4.5 m stepped mesa with red strata')
P = [lathe([(0, 0), (0.9, 0), (0.75, 3.0), (0.7, 3.2), (0, 3.2)], rock, 8, loc=(-1.6, 0, 0), scale=(1, 0.8, 1)), lathe([(0, 0), (0.9, 0), (0.75, 3.0), (0.7, 3.2), (0, 3.2)], rock, 8, loc=(1.6, 0, 0), scale=(1, 0.8, 1))]
P.append(torus(1.6, 0.55, (0, 0, 3.0), (R(90), 0, 0), rock, 16, 8, arc=math.pi, scale=(1, 1.2, 1)))
P[-1].data.transform(Matrix.Identity(4))
tsimple('Rock_Arch', P, 'terrain', '4.9 m wide natural rock arch (~4.7 m tall)')
P = [lathe([(0, 0), (3, 0), (2.85, 2.2), (2.95, 4.0), (2.7, 6.0), (0, 6.0)], rock, 10, scale=(1, 0.35, 1))]
tsimple('Canyon_Wall', [cube((8, 1.4, 6), (0, 0, 3), m=rock, bevel=0.3, bseg=2)] + [cube((8.2, 1.6, 0.25), (0, -0.05, z), m=TT('Canyon2', 't_canyon', 3.0), bevel=0.1) for z in (2.0, 4.1)],
        'terrain', '8 m long, 6 m tall canyon wall section (faces -Y)')
for i, (s, n) in enumerate(((0.9, 'Boulder_Large'), (0.4, 'Boulder_Small'))):
    tsimple(n, [ico(s, (0, 0, s * 0.7), rk, 2, scale=(1.2, 1, 0.8), rot=(0.3, 0.2, i))], 'terrain', f'rounded boulder ~{s * 2.4:.1f} m wide', ang=60)
def saguaro():
    P = [tube([Vector((0, 0, 0)), Vector((0, 0, 1.2)), Vector((0, 0, 2.4))], [0.2, 0.2, 0.19], [cg], sides=12, up=(0, 1, 0), cap=('flat', 'dome'))]
    for s, z0, z1 in ((1, 0.9, 1.9), (-1, 1.3, 2.1)):
        P.append(tube([Vector((0, 0, z0)), Vector((s * 0.3, 0, z0)), Vector((s * 0.5, 0, z0 + 0.12)), Vector((s * 0.56, 0, z0 + 0.35)), Vector((s * 0.56, 0, z1))], [0.14, 0.14, 0.14, 0.14, 0.13], [cg], sides=10, up=(0, 1, 0), cap=('flat', 'dome')))
    for a in range(8):
        aa = a * math.pi / 4; P.append(seg((math.cos(aa) * 0.195, math.sin(aa) * 0.195, 0.05), (math.cos(aa) * 0.18, math.sin(aa) * 0.18, 2.35), 0.018, m=cgd, sides=4))
    P.append(ball(0.06, (0, 0, 2.6), pink, 8, 6))
    return P
tsimple('Cactus_Saguaro', saguaro(), 'plant', '2.6 m saguaro with 2 arms + flower')
P = [ball(1, (0, 0, 0.25), cg, 14, 9, (0.3, 0.3, 0.28))] + [seg((math.cos(a * 0.785) * 0.265, math.sin(a * 0.785) * 0.265, 0.08), (math.cos(a * 0.785) * 0.17, math.sin(a * 0.785) * 0.17, 0.48), 0.014, m=cgd, sides=4) for a in range(8)]
P += [ball(0.05, (math.cos(a) * 0.08, math.sin(a) * 0.08, 0.53), yel, 8, 5) for a in (0, 2.1, 4.2)]
tsimple('Cactus_Barrel', P, 'plant', '0.55 m barrel cactus with yellow flowers')
P = []
for i, (c, r, rot) in enumerate((((0, 0, 0.2), 0.2, 0), ((0.12, 0, 0.5), 0.17, -0.4), ((-0.13, 0, 0.47), 0.15, 0.5), ((0.05, 0, 0.75), 0.13, -0.1))):
    P.append(ball(1, c, cg, 12, 8, (r, 0.05, r * 1.25), rot=(0, rot, 0)))
    P.append(ball(0.03, Vector(c) + Vector((0, 0, r * 1.2)), pink, 6, 4))
tsimple('Cactus_Prickly_Pear', P, 'plant', '0.9 m prickly pear with pads')
rr = random.Random(7); P = []
for i in range(26):
    a, b = rr.uniform(0, 6.28), rr.uniform(-1.2, 1.2); d = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b)))
    P.append(seg(Vector((0, 0, 0.35)) - d * 0.33, Vector((0, 0, 0.35)) + d * 0.33, 0.012, m=brn, sides=4))
tsimple('Tumbleweed', P, 'plant', '0.7 m tumbleweed')
P = [ball(1, (0, 0, 0.1), bone, 12, 8, (0.12, 0.16, 0.1)), ball(1, (0, -0.17, 0.07), bone, 10, 7, (0.08, 0.1, 0.06))]
for s in (-1, 1):
    P += [ball(1, (s * 0.06, -0.12, 0.13), blk, 8, 5, (0.03, 0.02, 0.03)), tube([Vector((s * 0.1, 0.05, 0.16)), Vector((s * 0.3, 0.05, 0.2)), Vector((s * 0.38, 0.0, 0.33))], [0.035, 0.025, 0.008], [bone], sides=8)]
tsimple('Cow_Skull', P, 'prop', 'cartoon cow skull with horns (0.8 m wide)')
rd = rbox((4, 8, 0.04), (0, 0, -0.02), road, 0.02); uv_planar(rd, 'xy')
tsimple('Desert_Road', [rd], 'structure', '4 m x 8 m two-lane road tile; top at z=0, tiles along Y', origin=(0, 0, 0))
P = [cyl(0.04, 2.2, (0, 0, 1.1), m=C('#b7c0ca'), seg=8), rbox((0.7, 0.03, 0.7), (0, -0.05, 2.0), yel, 0.1, rot=(0, R(45), 0)), rbox((0.75, 0.025, 0.75), (0, -0.04, 2.0), blk, 0.1, rot=(0, R(45), 0))]
P += [rbox((0.08, 0.01, 0.3), (0.0, -0.07, 2.02), blk, 0.3), rbox((0.18, 0.01, 0.07), (0.0, -0.07, 2.14), blk, 0.3)]
tsimple('Road_Sign', P, 'sign', '2.5 m diamond warning sign')
P = [rbox((0.08, 0.08, 1.4), (s * 0.5, 0, 0.7), brn, 0.2) for s in (-1, 1)] + [rbox((1.3, 0.05, 0.4), (0, -0.06, 1.15), C('#c99060'), 0.15, rot=(0, R(4), 0))]
tsimple('Wooden_Sign', P, 'sign', '1.4 m blank wooden sign (add text/decal)')
P = [cyl(0.25, 0.05, (0, 0, 0.025), m=C('#8a96a8'), seg=12)]
for i in range(6):
    a = i * 1.047; P.append(cyl(0.035, 0.45, (math.cos(a) * 0.13, math.sin(a) * 0.13, 0.08), (R(80), 0, a + R(90)), brn, 6))
P += [lathe([(0, 0.05), (0.14, 0.05), (0.08, 0.3), (0.0, 0.48)], C('#ff5a14', 0.25), 8), lathe([(0, 0.05), (0.08, 0.05), (0.04, 0.22), (0.0, 0.32)], C('#ffc020', 0.3), 8)]
tsimple('Campfire', P, 'prop', 'campfire with emissive flames')
P = [poly([(-1, -1, 0), (1, -1, 0), (0, -1, 1.3), (-1, 1, 0), (1, 1, 0), (0, 1, 1.3)], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], C('#4f8fe0'), solidify=0.02)]
P.append(poly([(-0.35, -1.01, 0), (0.35, -1.01, 0), (0, -1.01, 0.9)], [(0, 1, 2)], C('#2f5f9a'), solidify=0.01))
tsimple('Tent', P, 'prop', '2 m A-frame tent, door at -Y')
P = [lathe([(0, 0), (0.12, 0), (0.15, 0.08), (0.14, 0.5), (0.1, 0.55), (0.0, 0.56)], C('#8a96a8'), 12), cyl(0.04, 0.06, (0, 0, 0.58), m=blk, seg=8)]
tsimple('Water_Jug', P, 'prop', 'canteen water jug 0.6 m')
finish(PACK)
