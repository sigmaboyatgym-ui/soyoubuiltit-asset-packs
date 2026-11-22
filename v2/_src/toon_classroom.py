import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from toonkit import *
reset(); PACK = 'toon_classroom'
wood = TT('FloorWood', 't_floor_wood', 0.5); wallc = C('#f3e6c8'); trim = C('#b5835a'); desk_w = C('#e0a96d'); desk_l = C('#5a8fd6'); metal = C('#8a96a8')
board = TT('Chalkboard', 't_chalkboard', 1, interp='Linear'); frame = C('#9b6a44'); red = C('#e0473f'); grn = C('#5fb36a'); yel = C('#f6c443'); blu = C('#4f8fe0'); wht = C('#fbf8f1'); blk = C('#2c2a2e')
P = [floor_slab(6, 6, wood, 0.04)]; tsimple('Class_Floor', P, 'structure', '6 x 6 m wood floor; top at z=0', origin=(0, 0, 0))
tsimple('Class_Wall', wall(6, 3, wallc, 0.14, base_m=trim, band=(0.9, C('#9cc3a8'))), 'structure', '6 m wall with green wainscot')
P = wall(6, 3, wallc, 0.14, hole=(-1.6, 1.6, 1.0, 2.4), base_m=trim, band=(0.9, C('#9cc3a8'))) + window_frame(-1.6, 1.6, 1.0, 2.4, 0.14, C('#ffffff'), glass_mat('ToonGlass', (0.7, 0.88, 1.0), 0.3), trim)
tsimple('Class_Wall_Window', P, 'structure', '6 m wall with big window')
P = [uv_planar(rbox((2.4, 0.05, 1.2), (0, 0, 0.6), board, 0.1)), rbox((2.52, 0.08, 0.07), (0, 0, 0.0), frame, 0.3), rbox((2.52, 0.08, 0.07), (0, 0, 1.2), frame, 0.3)]
P += [rbox((0.07, 0.08, 1.27), (s * 1.24, 0, 0.6), frame, 0.3) for s in (-1, 1)] + [rbox((2.3, 0.12, 0.04), (0, -0.06, -0.03), frame, 0.3)]
P += [rbox((0.08, 0.025, 0.025), (0.6 + i * 0.12, -0.08, 0.005), wht, 0.4) for i in range(2)] + [rbox((0.12, 0.05, 0.035), (0.95, -0.08, 0.01), C('#6b4b8a'), 0.3)]
for p_ in P: p_.data.transform(Matrix.Translation((0, 0, 0.035)))
tsimple('Chalkboard', P, 'wall', '2.4 x 1.2 m chalkboard with tray, chalk + eraser (hang base ~0.85 m)')
P = [rbox((1.4, 0.7, 0.05), (0, 0, 0.75), desk_w, 0.3)] + [rbox((0.05, 0.6, 0.72), (s * 0.65, 0, 0.36), desk_w, 0.25) for s in (-1, 1)] + [rbox((1.25, 0.03, 0.4), (0, 0.3, 0.5), desk_w, 0.3)]
P += [rbox((0.4, 0.6, 0.35), (0.42, 0, 0.55), C('#c98d55'), 0.12), rbox((0.12, 0.03, 0.03), (0.42, -0.31, 0.6), metal, 0.4)]
tsimple('Teacher_Desk', P, 'furniture', '1.4 m teacher desk, top 0.775 m')
P = [rbox((0.65, 0.48, 0.035), (0, 0, 0.7), desk_w, 0.35), rbox((0.6, 0.4, 0.12), (0, 0.02, 0.62), desk_l, 0.15)]
for sx in (-1, 1):
    for sy in (-1, 1): P.append(cyl(0.018, 0.56, (sx * 0.27, sy * 0.19, 0.28), m=metal, seg=10))
tsimple('Student_Desk', P, 'furniture', '0.65 m student desk with book box, top 0.72 m')
P = [rbox((0.4, 0.38, 0.04), (0, 0, 0.44), desk_l, 0.35), rbox((0.38, 0.035, 0.24), (0, 0.18, 0.7), desk_l, 0.35)]
for sx in (-1, 1):
    for sy in (-1, 1): P.append(cyl(0.015, 0.43, (sx * 0.17, sy * 0.16, 0.215), m=metal, seg=10))
    P.append(cyl(0.015, 0.3, (sx * 0.17, 0.17, 0.6), m=metal, seg=10))
tsimple('Student_Chair', P, 'furniture', 'student chair, seat 0.46 m')
P = [rbox((1.2, 0.35, 0.03), (0, 0, z), desk_w, 0.3) for z in (0.015, 0.45, 0.9)] + [rbox((0.035, 0.35, 0.92), (s * 0.6, 0, 0.46), desk_w, 0.3) for s in (-1, 1)]
rr = random.Random(5); cols = ['#e0473f', '#4f8fe0', '#5fb36a', '#f6c443', '#9b6ad6', '#f08a3c']
for z in (0.03, 0.465):
    x = -0.55
    while x < 0.5:
        w_ = rr.uniform(0.04, 0.07); h = rr.uniform(0.26, 0.36)
        P.append(rbox((w_ - 0.004, 0.24, h), (x + w_ / 2, -0.03, z + h / 2), C(rr.choice(cols)), 0.2)); x += w_
tsimple('Bookshelf_Low', P, 'furniture', '1.2 x 0.92 m low bookshelf with books')
P = [cyl(0.1, 0.02, (0, 0, 0.01), m=C('#9b6a44'), seg=16, bevel=0.006), cyl(0.012, 0.08, (0, 0, 0.06), m=C('#9b6a44'), seg=8)]
P.append(ball(0.15, (0, 0, 0.26), C('#4f8fe0'), 16, 10))
for i in range(5):
    rr2 = random.Random(i); a = rr2.uniform(0, 6.28); b = rr2.uniform(-0.6, 0.8)
    d = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b)))
    P.append(ball(1, Vector((0, 0, 0.26)) + d * 0.135, grn, 10, 6, (0.06, 0.06, 0.03), rot=d.to_track_quat('Z', 'Y').to_euler()))
P.append(torus(0.17, 0.008, (0, 0, 0.26), (R(90), R(23), 0), C('#d0a040'), 20, 5, arc=math.pi * 1.2))
tsimple('Globe', P, 'prop', '0.43 m desk globe')
P = [ball(0.04, (0, 0, 0.04), red, 14, 9, (1, 1, 0.92)), cyl(0.004, 0.025, (0, 0, 0.085), m=C('#6b4a2a'), seg=6), ball(1, (0.015, 0, 0.09), grn, 8, 5, (0.018, 0.008, 0.008), rot=(0, R(-30), 0))]
tsimple('Apple', P, 'prop', 'red apple 8 cm')
P = []
for i, c in enumerate(('#e0473f', '#4f8fe0', '#5fb36a', '#f6c443')):
    P += [rbox((0.24, 0.17, 0.035), (0.004 * math.sin(i * 2), 0.003 * i, 0.018 + i * 0.036), C(c), 0.2, rot=(0, 0, R(5 * math.sin(i * 1.7))))]
    P += [rbox((0.23, 0.162, 0.03), (0.004 * math.sin(i * 2) + 0.006, 0.003 * i, 0.018 + i * 0.036), wht, 0.1, rot=(0, 0, R(5 * math.sin(i * 1.7))))]
tsimple('Book_Stack', P, 'prop', 'stack of 4 books')
P = [cyl(0.0045, 0.16, (0, 0, 0.0045), (0, R(90), 0), yel, 6), cyl(0.0045, 0.02, (-0.088, 0, 0.0045), (0, R(90), 0), C('#f2a1a8'), 8),
     cyl(0.0047, 0.012, (-0.074, 0, 0.0045), (0, R(90), 0), C('#c0c4cc'), 8), cyl(0.0045, 0.022, (0.091, 0, 0.0045), (0, R(90), 0), C('#f4dcb0'), 6, r2=0.0008)]
tsimple('Pencil', P, 'prop', '19 cm pencil lying along X')
P = [lathe([(0, 0), (0.04, 0), (0.042, 0.11), (0.038, 0.11), (0.036, 0.006), (0, 0.006)], C('#5a8fd6'), 14)]
for i in range(4):
    a = i * 1.57 + 0.3; P.append(cyl(0.0045, 0.17, (math.cos(a) * 0.018, math.sin(a) * 0.018, 0.09), (R(6) * math.sin(a), R(6) * math.cos(a), 0), C(cols[i]), 6))
tsimple('Pencil_Cup', P, 'prop', 'pencil cup with 4 pencils')
P = [cyl(0.2, 0.05, (0, 0, 0), (R(90), 0, 0), wht, 24, bevel=0.01), torus(0.2, 0.02, (0, 0, 0), (R(90), 0, 0), red, 24, 6)]
P += [rbox((0.012, 0.01, 0.03), (math.sin(i * 0.5236) * 0.16, -0.026, math.cos(i * 0.5236) * 0.16), blk, 0.3, rot=(0, -i * 0.5236, 0)) for i in range(12)]
P += [rbox((0.012, 0.01, 0.12), (0.03, -0.032, 0.04), blk, 0.4, rot=(0, R(-40), 0)), rbox((0.01, 0.01, 0.15), (-0.045, -0.035, 0.055), blk, 0.4, rot=(0, R(40), 0))]
for p_ in P: p_.data.transform(Matrix.Translation((0, 0, 0.22)))
tsimple('Wall_Clock', P, 'wall', '40 cm wall clock (base at z=0; hang ~2.2 m)')
P = [cyl(0.006, 2.4, (0, 0, 0.3), (0, R(90), 0), C('#c9b28a'), 6)]
for i in range(8):
    x = -1.05 + i * 0.3; P.append(poly([(x - 0.12, 0, 0.3), (x + 0.12, 0, 0.3), (x, 0, 0.02)], [(0, 1, 2)], C(cols[i % 6]), solidify=0.004))
tsimple('Bunting_Banner', P, 'wall', '2.4 m triangle bunting')
P = [lathe([(0, 0), (0.15, 0), (0.18, 0.4), (0.17, 0.4), (0.14, 0.01), (0, 0.01)], C('#5fb36a'), 16)]
tsimple('Trash_Can', P, 'prop', '0.4 m classroom bin')
P = [rbox((0.12, 0.03, 0.09), (0, 0, 0.045), yel, 0.2)] + [cyl(0.005, 0.1, (-0.045 + i * 0.013, 0, 0.09), m=C(cols[i % 6]), seg=6) for i in range(8)]
tsimple('Crayon_Box', P, 'prop', 'box of 8 crayons')
pa = C('#4f9be0'); pk = C('#2a5f9e'); ps = C('#e0473f')
P = []
for s_ in (1, -1):  # two wings with a dihedral (tips up) so they catch light differently, red racing stripe on each
    P.append(poly([(0, -0.12, 0), (s_ * 0.085, 0.1, 0.014), (0, 0.1, 0.0)], [(0, 1, 2)], pa, solidify=0.002))
    P.append(poly([(s_ * 0.012, -0.04, 0.0038), (s_ * 0.022, -0.04, 0.0054), (s_ * 0.05, 0.1, 0.01005), (s_ * 0.036, 0.1, 0.0077)], [(0, 1, 2, 3)], ps, solidify=0.001))
P.append(poly([(0, -0.12, -0.001), (0, 0.1, -0.001), (0, 0.1, -0.034)], [(0, 1, 2)], pk, solidify=0.003))
for p_ in P: p_.data.transform(Matrix.Translation((0, 0, 0.032)))
tsimple('Paper_Airplane', P, 'prop', 'blue paper airplane with red stripes, nose -Y')
P = [rbox((0.3, 0.03, 0.004), (0, 0, 0.002), C('#f6d36b'), 0.3)] + [cube((0.001, 0.008 if i % 5 else 0.014, 0.001), (-0.145 + i * 0.01, -0.011, 0.0045), m=blk) for i in range(30)]
tsimple('Ruler', P, 'prop', '30 cm ruler')
P = [rbox((0.3, 0.14, 0.4), (0, 0, 0.2), C('#e0473f'), 0.3), rbox((0.22, 0.05, 0.18), (0, -0.09, 0.13), C('#b8362f'), 0.3)]
P += [tube([Vector((s * 0.09, 0.05, 0.36)), Vector((s * 0.1, 0.13, 0.3)), Vector((s * 0.1, 0.12, 0.08))], [0.015] * 3, [C('#8a2a24')], sides=6, cap=('flat', 'flat')) for s in (-1, 1)]
tsimple('Backpack', P, 'prop', 'red school backpack 0.4 m')
P = [rbox((0.6, 0.02, 0.8), (0, 0, 0.4), C('#e9f2fb'), 0.2), rbox((0.64, 0.025, 0.04), (0, 0.003, 0.82), C('#f6c443'), 0.3)]
rr = random.Random(9)
for i in range(3):
    P.append(ball(1, (-0.12 + i * 0.12, -0.012, 0.55 - 0.1 * (i % 2)), C(cols[i]), 10, 6, (0.07, 0.004, 0.07)))
P.append(rbox((0.5, 0.004, 0.12), (0, -0.012, 0.2), C('#5fb36a'), 0.3))
for p_ in P: p_.data.transform(Matrix.Translation((0, 0, 0.0)))
tsimple('Art_Poster', P, 'wall', '0.6 x 0.8 m kids drawing poster')
finish(PACK)
