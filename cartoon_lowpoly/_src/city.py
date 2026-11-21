import sys; sys.path.insert(0, '/workspace/assets_lowpoly/_src')
from lplib import *
reset()
asph = mat('Asphalt', (0.12, 0.12, 0.14), 0.9); line_w = mat('Road_Line_White', (0.95, 0.95, 0.92), 0.6); line_y = mat('Road_Line_Yellow', (1.0, 0.75, 0.1), 0.6)
side = mat('Sidewalk', (0.62, 0.62, 0.6), 0.9); curb = mat('Curb', (0.5, 0.5, 0.5), 0.9)
brick = mat('Brick_Red', (0.62, 0.22, 0.14), 0.85); brick2 = mat('Brick_Tan', (0.78, 0.62, 0.42), 0.85); conc = mat('Concrete_Bldg', (0.6, 0.62, 0.66), 0.85)
win = mat('Window_Dark', (0.08, 0.12, 0.18), 0.1, 0.3); winl = mat('Window_Lit', (1.0, 0.78, 0.4), 0.3, emit=4.0); glassb = mat('Glass_Blue', (0.3, 0.55, 0.8), 0.05, 0.0)
trim = mat('Trim_Light', (0.9, 0.88, 0.82), 0.6); dark = mat('Dark_Metal', (0.08, 0.08, 0.09), 0.4, 0.6); metal = mat('Metal', (0.6, 0.62, 0.65), 0.3, 0.9)
tire = mat('Tire', (0.04, 0.04, 0.04), 0.8); glass = mat('Car_Glass', (0.15, 0.22, 0.3), 0.05, 0.4)
hl = mat('Headlight', (1.0, 0.95, 0.8), 0.2, emit=5.0); tl = mat('Taillight', (1.0, 0.05, 0.03), 0.3, emit=3.0)
orange = mat('Safety_Orange', (1.0, 0.35, 0.02), 0.5); white = mat('White', (0.95, 0.95, 0.95), 0.6); yellow = mat('Construction_Yellow', (1.0, 0.72, 0.02), 0.45)
leaf = mat('Leaf_Green', (0.25, 0.55, 0.18), 0.8); leaf2 = mat('Leaf_Dark', (0.12, 0.38, 0.15), 0.8); bark = mat('Bark', (0.35, 0.22, 0.12), 0.9)
green = mat('Bin_Green', (0.15, 0.45, 0.25), 0.6); lamp = mat('Streetlamp_Glow', (1.0, 0.82, 0.5), 0.3, emit=10.0)
wood = mat('Fence_Wood', (0.6, 0.42, 0.25), 0.85)
def J(parts, n, cat='prop', note=''):
    return register(n, join(parts, n), cat, note)
rng = random.Random(7)
def windows(P, w, d, floors, fh, cols, z0=0.0, lit=0.25, front_only=False, wm=win, wsize=(0.9, 1.3)):
    for f in range(floors):
        z = z0 + f * fh + fh * 0.55
        for side_ in ((('F', 'B', 'L', 'R')) if not front_only else ('F',)):
            n = cols if side_ in 'FB' else max(1, int(cols * d / w))
            L = w if side_ in 'FB' else d
            for i in range(n):
                t = (i + 0.5) / n * L - L / 2
                m = winl if rng.random() < lit else wm
                if side_ == 'F': P.append(cube((wsize[0], 0.06, wsize[1]), (t, -d / 2 - 0.01, z), m=m)); P.append(cube((wsize[0] + 0.2, 0.15, 0.08), (t, -d / 2 - 0.05, z - wsize[1] / 2 - 0.04), m=trim))
                if side_ == 'B': P.append(cube((wsize[0], 0.06, wsize[1]), (t, d / 2 + 0.01, z), m=m))
                if side_ == 'L': P.append(cube((0.06, wsize[0], wsize[1]), (-w / 2 - 0.01, t, z), m=m))
                if side_ == 'R': P.append(cube((0.06, wsize[0], wsize[1]), (w / 2 + 0.01, t, z), m=m))
# ---- buildings (front faces -Y) ----
P = [cube((8, 8, 10), (0, 0, 5), m=brick), cube((8.3, 8.3, 0.4), (0, 0, 10.2), m=trim), cube((8.1, 8.1, 0.3), (0, 0, 3.4), m=trim)]
windows(P, 8, 8, 3, 3.3, 4); P += [cube((1.4, 0.2, 2.4), (0, -4.05, 1.2), m=mat('Door_Green', (0.1, 0.35, 0.25), 0.6)), cube((2.0, 1.0, 0.1), (0, -4.5, 2.6), m=dark)]
P += [cube((1.2, 1.2, 1.0), (2, 1.5, 10.9), m=metal), cyl(0.5, 1.6, (-2, 1.5, 11.2), m=mat('WaterTower', (0.5, 0.35, 0.2), 0.8), seg=10)]
J(P, 'Building_Brick', 'building', '8x8x10 m 3-story brick walkup, front -Y')
P = [cube((8, 8, 22), (0, 0, 11), m=glassb)]
for z in range(1, 22, 3): P.append(cube((8.08, 8.08, 0.25), (0, 0, z + 0.0), m=conc))
for x in (-2, 0, 2): P += [cube((0.25, 8.1, 22), (x, 0, 11), m=conc), cube((8.1, 0.25, 22), (0, x, 11), m=conc)]
P += [cube((0.35, 0.35, 22), (sx * 3.95, sy * 3.95, 11), m=conc) for sx in (-1, 1) for sy in (-1, 1)]
P += [cube((8.4, 8.4, 0.5), (0, 0, 22.25), m=conc), cube((3, 3, 1.5), (0, 0, 23.2), m=metal), cyl(0.05, 3, (2.5, 2.5, 24), m=dark, seg=4)]
P += [cube((3, 0.2, 2.8), (0, -4.1, 1.4), m=win)]
J(P, 'Building_Office', 'building', '8x8x22 m glass office tower')
P = [cube((8, 6, 4.5), (0, 0, 2.25), m=brick2), cube((8.2, 6.2, 0.4), (0, 0, 4.6), m=mat('Store_Trim', (0.15, 0.35, 0.55), 0.6))]
P += [cube((5.4, 0.08, 2.2), (-0.8, -3.02, 1.5), m=winl), cube((1.2, 0.08, 2.3), (2.9, -3.02, 1.15), m=glass)]
for i in range(7): P.append(cube((1.2, 1.5, 0.08), (-3.6 + i * 1.2 + 0.6, -3.7, 3.0), rot=(R(-25), 0, 0), m=(mat('Awning_Red', (0.85, 0.12, 0.1), 0.7) if i % 2 else white)))
P += [cube((4, 0.15, 0.7), (0, -3.1, 3.9), m=mat('Sign', (1.0, 0.85, 0.2), 0.4, emit=2.0))]
J(P, 'Building_Store', 'building', '8x6x4.6 m corner store w/ awning + lit window')
P = [cube((8, 8, 13), (0, 0, 6.5), m=conc), cube((8.3, 8.3, 0.3), (0, 0, 13.15), m=dark)]
windows(P, 8, 8, 4, 3.2, 3, z0=0.2, lit=0.3, wm=win, wsize=(1.2, 1.4))
for f in range(1, 4):  # fire escape
    z = f * 3.2 + 0.2
    P += [cube((3.0, 1.0, 0.06), (-1.5, -4.5, z), m=dark), cube((3.0, 0.04, 0.9), (-1.5, -5.0, z + 0.45), m=dark)]
    P += [cube((0.5, 2.9, 0.06), (-2.6, -4.5, z - 1.6), rot=(R(-58), 0, 0), m=dark) if False else cube((0.5, 0.06, 3.6), (-2.7, -4.6, z - 1.5), rot=(0, R(30), 0), m=dark)]
J(P, 'Building_Apartments', 'building', '8x8x13 m apartment block w/ fire escape')
# ---- streets (8x8 m tiles; base at z=0, top of asphalt 0.05, sidewalk 0.15) ----
def street(n, crossing=False):
    P = [cube((8, 8, 0.05), (0, 0, 0.025), m=asph)]
    if not crossing:
        P += [cube((1.5, 8, 0.15), (s * 3.25, 0, 0.075), m=side) for s in (-1, 1)] + [cube((0.12, 8, 0.16), (s * 2.5, 0, 0.08), m=curb) for s in (-1, 1)]
        P += [cube((0.12, 1.2, 0.01), (0, -3 + i * 2, 0.055), m=line_y) for i in range(4)]
        P += [cube((1.5, 0.03, 0.005), (s * 3.25, y, 0.152), m=curb) for s in (-1, 1) for y in (-2, 0, 2)]
    else:
        for sx in (-1, 1):
            for sy in (-1, 1): P.append(cube((1.5, 1.5, 0.15), (sx * 3.25, sy * 3.25, 0.075), m=side))
        for i in range(6):
            P += [cube((0.35, 1.4, 0.01), (-1.9 + i * 0.75, s * 3.25, 0.055), m=line_w) for s in (-1, 1)]
            P += [cube((1.4, 0.35, 0.01), (s * 3.25, -1.9 + i * 0.75, 0.055), m=line_w) for s in (-1, 1)]
    return J(P, n, 'modular', '8x8 m street tile (road 5 m + 1.5 m sidewalks), road runs along Y')
street('Street_Straight'); street('Street_Crossing', True)
J([cube((4, 4, 0.15), (0, 0, 0.075), m=side)] + [cube((4, 0.03, 0.005), (0, y, 0.152), m=curb) for y in (-1, 1)] + [cube((0.03, 4, 0.005), (x, 0, 0.152), m=curb) for x in (-1, 1)], 'Sidewalk_4x4', 'modular')
J([cube((8, 8, 0.05), (0, 0, 0.025), m=mat('Grass', (0.3, 0.55, 0.2), 0.95))], 'Grass_8x8', 'modular')
# ---- street furniture ----
P = [cyl(0.15, 0.3, (0, 0, 0.15), m=dark, seg=8), cyl(0.07, 5.5, (0, 0, 2.9), m=dark, seg=8), cube((1.4, 0.1, 0.1), (0.65, 0, 5.6), m=dark),
     cube((0.5, 0.25, 0.12), (1.3, 0, 5.55), m=dark, bevel=0.03), cube((0.4, 0.2, 0.03), (1.3, 0, 5.48), m=lamp)]
J(P, 'Streetlight', 'prop', '5.7 m streetlight, lamp head +X (add spot light at (1.3,0,5.4) pointing down)')
def car(n, body_col, kind='sedan'):
    bm_ = mat('Car_' + n, body_col, 0.3)
    P = []
    if kind == 'sedan':
        P += [cube((1.8, 4.3, 0.6), (0, 0, 0.55), m=bm_, bevel=0.08, bseg=2), cube((1.6, 2.2, 0.55), (0, 0.15, 1.1), m=bm_, bevel=0.06, taper=(0.92, 0.75))]
        P += [cube((1.62, 2.0, 0.42), (0, 0.15, 1.1), m=glass, taper=(0.92, 0.75))]
    elif kind == 'hatch':
        P += [cube((1.7, 3.6, 0.65), (0, 0, 0.57), m=bm_, bevel=0.1, bseg=2), cube((1.55, 2.3, 0.6), (0, 0.45, 1.15), m=bm_, bevel=0.08, taper=(0.92, 0.8))]
        P += [cube((1.57, 2.1, 0.45), (0, 0.45, 1.15), m=glass, taper=(0.92, 0.8))]
    else:  # pickup
        P += [cube((1.9, 5.0, 0.7), (0, 0, 0.65), m=bm_, bevel=0.08, bseg=2), cube((1.75, 1.6, 0.65), (0, -0.4, 1.3), m=bm_, bevel=0.06, taper=(0.95, 0.85)),
              cube((1.77, 1.4, 0.48), (0, -0.4, 1.3), m=glass, taper=(0.95, 0.85))]
        P += [cube((1.8, 2.0, 0.12), (0, 1.4, 1.0), m=dark)]
    L = {'sedan': 4.3, 'hatch': 3.6, 'pickup': 5.0}[kind]
    for x in (-0.82, 0.82):
        for y in (-L * 0.32, L * 0.32):
            P += [cyl(0.34, 0.25, (x * (1.05 if kind == 'pickup' else 1), y, 0.34), (0, R(90), 0), tire, 12), cyl(0.2, 0.26, (x * (1.05 if kind == 'pickup' else 1), y, 0.34), (0, R(90), 0), metal, 8)]
    for x in (-0.6, 0.6):
        P += [cube((0.35, 0.06, 0.15), (x, -L / 2 - 0.01, 0.65), m=hl), cube((0.3, 0.06, 0.12), (x, L / 2 + 0.01, 0.7), m=tl)]
    P += [cube((1.85, 0.12, 0.15), (0, -L / 2 - 0.03, 0.35), m=dark), cube((1.85, 0.12, 0.15), (0, L / 2 + 0.03, 0.35), m=dark)]
    return J(P, n, 'vehicle', f'{kind}, front faces -Y, {L} m long')
car('Car_Sedan', (0.15, 0.4, 0.85)); car('Car_Hatch', (0.95, 0.75, 0.1), 'hatch'); car('Car_Pickup', (0.8, 0.12, 0.1), 'pickup')
J([cube((0.4, 0.4, 0.04), (0, 0, 0.02), m=orange), cyl(0.15, 0.6, (0, 0, 0.34), m=orange, seg=8, r2=0.035), cyl(0.118, 0.1, (0, 0, 0.27), m=white, seg=8, r2=0.1), cyl(0.07, 0.07, (0, 0, 0.47), m=white, seg=8, r2=0.055)], 'Traffic_Cone', 'prop', '0.64 m cone')
J([cube((0.6, 0.7, 1.0), (0, 0, 0.55), m=green, bevel=0.03, taper=(1.08, 1.08)), cube((0.68, 0.78, 0.07), (0, 0, 1.08), m=green, bevel=0.02), cube((0.6, 0.06, 0.06), (0, 0.4, 1.0), m=dark)] +
  [cyl(0.1, 0.06, (x, 0.3, 0.1), (0, R(90), 0), tire, 10) for x in (-0.3, 0.3)], 'Trash_Bin_Wheelie', 'prop')
J([cyl(0.28, 0.85, (0, 0, 0.425), m=metal, seg=10, r2=0.3), cyl(0.31, 0.05, (0, 0, 0.87), m=metal, seg=10), torus(0.07, 0.015, (0, 0, 0.92), (R(90), 0, 0), metal, 8, 4)] + [torus(0.29, 0.012, (0, 0, z), (0, 0, 0), metal, 12, 4) for z in (0.25, 0.6)], 'Trash_Can_Metal', 'prop')
def tree(n, kind):
    P = [cyl(0.15, 2.0 if kind == 'round' else 1.2, (0, 0, 1.0 if kind == 'round' else 0.6), m=bark, seg=6, r2=0.1)]
    if kind == 'round':
        rr = random.Random(3)
        P += [ico(1.4, (0, 0, 3.2), leaf, 1), ico(0.9, (0.9, 0.3, 2.8), leaf2, 1), ico(0.9, (-0.8, -0.4, 3.0), leaf, 1), ico(0.8, (0.2, -0.6, 3.9), leaf2, 1)]
    else:
        for i, (r, z) in enumerate(((1.4, 1.2), (1.1, 2.3), (0.8, 3.3), (0.5, 4.2))): P.append(cyl(r, 1.4, (0, 0, z + 0.7), m=(leaf2 if i % 2 else leaf), seg=7, r2=0.0))
    return J(P, n, 'nature')
tree('Tree_Round', 'round'); tree('Tree_Pine', 'pine')
J([ico(0.6, (0, 0, 0.45), leaf, 1, (1, 1, 0.75)), ico(0.4, (0.45, 0.1, 0.35), leaf2, 1)], 'Bush', 'nature')
P = [cyl(0.03, 2.0, (x, 0, 1.0), m=metal, seg=6) for x in (-1, 1)] + [cyl(0.02, 2.0, (0, 0, z), (0, R(90), 0), metal, 6) for z in (0.05, 1.95)]
P += [cube((2.0, 0.01, 1.9), (0, 0, 1.0), m=mat('Chainlink', (0.7, 0.72, 0.75), 0.4, 0.8, alpha=0.35))]
J(P, 'Fence_Chainlink', 'modular', '2 m chain-link panel (translucent mesh)')
P = [cube((0.08, 0.08, 1.2), (x, 0.05, 0.6), m=wood) for x in (-0.96, 0.96)] + [cube((2.0, 0.04, 0.08), (0, 0.02, z), m=wood) for z in (0.3, 0.9)]
P += [cube((0.14, 0.025, 1.1), (-0.9 + i * 0.18 + 0.0, -0.02, 0.55), m=wood, taper=(1, 1)) for i in range(11)]
J(P, 'Fence_Wood', 'modular', '2 m picket fence panel')
# ---- construction ----
J([ball(0.15, (0, 0, 0.02), yellow, 10, 6, (1, 1.15, 0.85), half=True), cyl(0.17, 0.02, (0, -0.03, 0.02), m=yellow, seg=12, scale=(1, 1.25, 1)), cube((0.03, 0.26, 0.04), (0, 0, 0.145), m=yellow, bevel=0.01)] + [cube((0.26, 0.02, 0.02), (0, -0.01, 0.03), m=mat('HardHat_Band', (0.1, 0.1, 0.1), 0.6))], 'Hard_Hat', 'construction', "brother's hard hat (apartment Part 2 road shot)")
def lattice(h, w, m):
    P = [cube((0.08, 0.08, h), (sx * w / 2, sy * w / 2, h / 2), m=m) for sx in (-1, 1) for sy in (-1, 1)]
    n = int(h / w)
    for i in range(n):
        z = i * w + w / 2
        for (a, b, rot) in ((0, -w / 2, (0, R(45), 0)), (0, w / 2, (0, R(-45), 0)), (-w / 2, 0, (R(45), 0, 0)), (w / 2, 0, (R(-45), 0, 0))):
            P.append(cube((0.05, 0.05, w * 1.41) if rot[0] else (0.05, 0.05, w * 1.41), (a, b, z), rot=rot, m=m))
        P += [cube((w, 0.05, 0.05), (0, s * w / 2, i * w), m=m) for s in (-1, 1)] + [cube((0.05, w, 0.05), (s * w / 2, 0, i * w), m=m) for s in (-1, 1)]
    return P
J(lattice(6.0, 1.5, yellow), 'Crane_Mast_6m', 'construction', 'tower crane mast segment 1.5x1.5x6 m (stackable)')
P = [cube((12, 0.9, 0.08), (4.5, 0, 0.04), m=yellow), cube((12, 0.08, 0.08), (4.5, 0, 0.9), m=yellow)]
for i in range(12): P.append(cube((0.05, 0.9, 1.25), (-1.5 + i + 0.5, 0, 0.45), rot=(R(45 if i % 2 else -45), 0, 0), m=yellow) if False else cube((0.05, 0.05, 1.25), (-1.5 + i + 0.5, 0, 0.45), rot=(0, R(45 if i % 2 else -45), 0), m=yellow))
P += [cube((2.5, 1.5, 1.6), (-2.2, 0, 0.3), m=mat('Crane_Counterweight', (0.4, 0.42, 0.45), 0.8)), cube((1.6, 1.6, 1.6), (0, 0, -0.9), m=yellow, bevel=0.05), cube((1.5, 0.05, 0.9), (0, -0.8, -0.8), m=glass)]
o = join(P, 'Crane_Jib'); register('Crane_Jib', o, 'construction', 'crane jib + cab + counterweight; sits on top of a mast')
P = [cyl(0.008, 3.0, (x, 0, 1.5 + 0.6), m=dark, seg=4) for x in (-0.05, 0.05)] + [cube((0.3, 0.2, 0.25), (0, 0, 0.55), m=yellow, bevel=0.03), torus(0.1, 0.03, (0, 0, 0.25), (R(90), 0, 0), metal, 10, 5, arc=4.5)]
J(P, 'Crane_Hook', 'construction', 'hook block on cable')
J([cube((2.0, 0.6, 0.15), (0, 0, 0.075), m=conc), cube((2.0, 0.35, 0.5), (0, 0, 0.4), m=conc, taper=(1, 0.5)), cube((2.0, 0.15, 0.25), (0, 0, 0.8), m=conc)], 'Barrier_Jersey', 'construction', '2 m concrete jersey barrier')
P = [cube((1.6, 0.04, 0.25), (0, 0, 0.9), m=orange)] + [cube((0.2, 0.045, 0.25), (-0.6 + i * 0.4, 0, 0.9), rot=(0, R(30), 0), m=white) for i in range(4)]
P += [cube((0.05, 0.05, 1.05), (x, s * 0.15, 0.5), rot=(R(s * 10), 0, 0), m=white) for x in (-0.7, 0.7) for s in (-1, 1)]
J(P, 'Barricade_Sawhorse', 'construction')
P = [cube((0.05, 0.05, 2.0), (x, y, 1.0), m=metal) for x in (-0.9, 0.9) for y in (-0.5, 0.5)] + [cube((1.9, 1.0, 0.05), (0, 0, 2.0), m=wood)]
P += [cube((0.04, 0.04, 2.65), (0, s * 0.5, 1.0), rot=(0, R(48), 0), m=metal) for s in (-1, 1)]
J(P, 'Scaffold_2m', 'construction', '2 m scaffold bay with plank deck (stackable)')
J([cube((0.4, 0.4, 0.04), (0, 0, 0.02), m=dark), cyl(0.06, 1.0, (0, 0, 0.5), m=orange, seg=8), torus(0.06, 0.02, (0, 0, 0.75), (0, 0, 0), white, 8, 4), torus(0.06, 0.02, (0, 0, 0.55), (0, 0, 0), white, 8, 4)], 'Traffic_Delineator', 'construction')
organize('city', gap=1.0)
save_export('city')
items = default_items()
render_tiles('city', items, 'WORKBENCH', 400)
print('CITY DONE', len(ASSETS))
