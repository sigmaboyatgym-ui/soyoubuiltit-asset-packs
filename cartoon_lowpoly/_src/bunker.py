import sys; sys.path.insert(0, '/workspace/assets_lowpoly/_src')
from lplib import *
reset()
conc = mat('Concrete', (0.42, 0.43, 0.46), 0.9); conc2 = mat('Concrete_Dark', (0.3, 0.31, 0.34), 0.9)
floorm = mat('Concrete_Floor', (0.26, 0.26, 0.28), 0.85); ceilm = mat('Concrete_Ceiling', (0.33, 0.33, 0.35), 0.9)
steel = mat('Steel', (0.38, 0.4, 0.44), 0.35, 0.8); steeld = mat('Steel_Dark', (0.18, 0.19, 0.21), 0.4, 0.7)
olive = mat('Olive', (0.24, 0.3, 0.17), 0.8); wood = mat('Wood', (0.55, 0.33, 0.14), 0.75); wood2 = mat('Wood_Dark', (0.4, 0.23, 0.1), 0.8)
canvas = mat('Canvas', (0.38, 0.4, 0.26), 0.9); blanket = mat('Blanket_Blue', (0.2, 0.3, 0.6), 0.9); pillow = mat('Pillow', (0.85, 0.83, 0.75), 0.9)
red = mat('Red', (0.75, 0.08, 0.05), 0.45); yellow = mat('Hazard_Yellow', (1.0, 0.7, 0.02), 0.5); black = mat('Black', (0.03, 0.03, 0.035), 0.5)
water = mat('Water_Jug', (0.35, 0.65, 1.0), 0.15, alpha=0.65); jugcap = mat('Jug_Cap', (0.1, 0.35, 0.85), 0.4)
emptyj = mat('Jug_Empty', (0.75, 0.85, 0.95), 0.15, alpha=0.3)
flame = mat('Lantern_Glow', (1.0, 0.62, 0.25), 0.3, emit=10.0); screen = mat('Phone_Screen', (0.55, 0.75, 1.0), 0.2, emit=3.0)
def J(parts, n, cat='prop', note=''):
    return register(n, join(parts, n), cat, note)

# ---- modular (2 m grid, wall height 2.5, thickness 0.2) ----
def wall(n, extra=None):
    P = [cube((2.0, 0.2, 2.5), (0, 0, 1.25), m=conc)]
    for z in (0.5, 1.0, 1.5, 2.0): P.append(cube((2.0, 0.215, 0.025), (0, 0, z), m=conc2))
    for r, z in enumerate((0.25, 0.75, 1.25, 1.75, 2.25)):
        for x in ((-0.5, 0.5) if r % 2 else (-0.75, 0.0, 0.75)) if False else ((-0.5, 0.5) if r % 2 else (0.0,)): P.append(cube((0.025, 0.215, 0.5), (x, 0, z), m=conc2))
    if extra: P += extra
    return J(P, n, 'modular', '2.0 x 0.2 x 2.5 m wall, centered on X, inner face -Y')
wall('Bunker_Wall')
wall('Bunker_Wall_Pipes', [cyl(0.06, 2.0, (0, -0.18, z), (0, R(90), 0), steel, 8) for z in (1.9, 2.1)] + [cyl(0.08, 0.06, (x, -0.18, 2.0), (0, R(90), 0), steeld, 8) for x in (-0.6, 0.6)] + [cube((0.04, 0.12, 0.3), (x, -0.13, 2.0), m=steeld) for x in (-0.6, 0.6)])
J([cube((0.3, 0.3, 2.5), (0, 0, 1.25), m=conc2, bevel=0.02)], 'Bunker_Wall_Corner', 'modular', '0.3 m corner pillar')
J([cube((2.0, 2.0, 0.1), (0, 0, 0.05), m=floorm)] + [cube((2.0, 0.02, 0.012), (0, y, 0.1), m=conc2) for y in (-0.5, 0.5)], 'Bunker_Floor_2x2', 'modular', '2x2 m tile, 0.1 thick (top at z=0.1)')
J([cube((2.0, 2.0, 0.12), (0, 0, 0.06), m=ceilm)], 'Bunker_Ceiling_2x2', 'modular', '2x2 m ceiling tile 0.12 thick, place at z=2.5')
hs = 0.8; P = []
for (cx, cy, sx, sy) in ((0, -0.7, 2.0, 0.6), (0, 0.7, 2.0, 0.6), (-0.7, 0, 0.6, 0.8), (0.7, 0, 0.6, 0.8)): P.append(cube((sx, sy, 0.12), (cx, cy, 0.06), m=ceilm))
for (cx, cy, sx, sy) in ((0, -0.44, 0.96, 0.08), (0, 0.44, 0.96, 0.08), (-0.44, 0, 0.08, 0.8), (0.44, 0, 0.08, 0.8)): P.append(cube((sx, sy, 0.4), (cx, cy, 0.2), m=conc2))
J(P, 'Bunker_Ceiling_Hatch', 'modular', '2x2 m ceiling tile with 0.8 m hatch opening + collar')
# hatch: origin at hinge line
P = [cube((0.9, 0.9, 0.07), (0, -0.45, 0.035), m=steel, bevel=0.015), cube((0.7, 0.7, 0.02), (0, -0.45, 0.08), m=steeld),
     torus(0.2, 0.025, (0, -0.45, -0.06), (0, 0, 0), red, 12, 5), cube((0.4, 0.03, 0.03), (0, -0.45, -0.06), m=red), cube((0.03, 0.4, 0.03), (0, -0.45, -0.06), m=red),
     cyl(0.04, 0.035, (0, -0.45, -0.025), m=steeld, seg=8)] + [cyl(0.03, 0.15, (x, 0, 0.035), (0, R(90), 0), steeld, 8) for x in (-0.3, 0.3)]
o = join(P, 'Bunker_Hatch', origin=None); set_origin(o, point=(0, 0, 0)); register('Bunker_Hatch', o, 'modular', 'origin on hinge axis: rotate X to open (-110 deg = open)')
P = []
for s in (-1, 1): P.append(cube((0.06, 0.06, 2.8), (s * 0.22, 0, 1.4), m=steel, bevel=0.01))
for i in range(9): P.append(cyl(0.022, 0.44, (0, 0, 0.25 + i * 0.3), (0, R(90), 0), steeld, 6))
J(P, 'Bunker_Ladder', 'modular', '2.8 m steel ladder')
P = [cube((1.2, 0.25, 2.1), (0, 0, 1.05), m=steel, bevel=0.02), cube((1.0, 0.27, 1.9), (0, 0, 1.05), m=steeld, bevel=0.01), cyl(0.18, 0.06, (0, -0.15, 1.1), (R(90), 0, 0), yellow, 10),
     cube((0.36, 0.04, 0.05), (0, -0.19, 1.1), m=yellow)] + [cube((0.08, 0.1, 0.25), (0.6, -0.08, z), m=steeld) for z in (0.5, 1.6)]
J(P, 'Bunker_BlastDoor', 'modular', '1.2 x 2.1 m blast door, set into wall')

# ---- furniture / props ----
P = []
for x in (-0.45, 0.45):
    for y in (-0.95, 0.95): P.append(cube((0.05, 0.05, 1.6), (x, y, 0.8), m=steel))
for z in (0.35, 1.2):
    P += [cube((0.95, 2.0, 0.06), (0, 0, z), m=steeld), cube((0.85, 1.9, 0.12), (0, 0, z + 0.09), m=canvas, bevel=0.03),
          cube((0.86, 1.1, 0.07), (0, -0.35, z + 0.18), m=blanket, bevel=0.03), cube((0.5, 0.3, 0.1), (0, 0.72, z + 0.2), m=pillow, bevel=0.04, bseg=2)]
for i in range(4): P.append(cyl(0.015, 0.92, (0.45, -0.95, 0.5 + i * 0.25), (R(90), 0, 0), steel, 6, scale=(1, 1, 1)) if False else cyl(0.015, 0.35, (0.45, -0.95, 1.35 + i * 0.0), (0, 0, 0), steel, 6))
J(P, 'Bunker_Bunk', 'prop', 'two-tier bunk bed 0.95 x 2.0 x 1.6 m')
J([cube((0.8, 2.0, 0.08), (0, 0, 0.42), m=canvas, bevel=0.02)] + [cyl(0.02, 0.42, (x, y, 0.21), m=steel, seg=6) for x in (-0.33, 0.33) for y in (-0.9, 0.9)] + [cube((0.75, 0.9, 0.08), (0, 0.4, 0.5), m=blanket, bevel=0.03)], 'Bunker_Cot', 'prop', 'folding cot')
P = [cube((1.2, 0.45, 0.035), (0, 0, z), m=steel) for z in (0.1, 0.6, 1.1, 1.6)] + [cube((0.04, 0.04, 1.8), (x, y, 0.9), m=steeld) for x in (-0.58, 0.58) for y in (-0.2, 0.2)]
J(P, 'Bunker_Shelf', 'prop', 'steel shelving 1.2 x 0.45 x 1.8 m, shelf tops z=0.12/0.62/1.12/1.62')
def can(n, col, label):
    lm = mat('CanLabel_' + label, col, 0.5)
    return [cyl(0.05, 0.13, (0, 0, 0.065), m=steel, seg=10), cyl(0.051, 0.08, (0, 0, 0.065), m=lm, seg=10)]
J(can('c', (0.85, 0.15, 0.08), 'Red'), 'Can_Red', 'prop', 'food can 10 cm')
J(can('c', (0.15, 0.4, 0.85), 'Blue'), 'Can_Blue', 'prop')
J(can('c', (0.2, 0.65, 0.2), 'Green'), 'Can_Green', 'prop')
P = []; cols = [(0.85, 0.15, 0.08), (0.15, 0.4, 0.85), (0.2, 0.65, 0.2)]
for row, n in enumerate((3, 2, 1)):
    for i in range(n):
        x = (i - (n - 1) / 2) * 0.105; z = row * 0.13
        names = ['Red', 'Blue', 'Green']; k = (row + i) % 3
        for p in can('c', cols[k], names[k]): p.location = (x, 0, z); P.append(p)
for p in P: p.data.transform(Matrix.Translation(p.location)); p.location = (0, 0, 0)
J(P, 'Can_Stack', 'prop', 'pyramid of 6 cans')
def jug(m):
    return [cube((0.2, 0.2, 0.3), (0, 0, 0.15), m=m, bevel=0.03), cyl(0.04, 0.05, (0, 0, 0.32), m=m, seg=8), cyl(0.045, 0.03, (0, 0, 0.355), m=jugcap, seg=8), torus(0.05, 0.012, (0, 0.06, 0.3), (0, R(90), 0), m, 8, 4)]
J(jug(water), 'WaterJug', 'prop', '5 gal water jug (translucent blue)'); J(jug(emptyj), 'WaterJug_Empty', 'prop')
P = [cube((0.3, 0.12, 0.18), (0, 0, 0.09), m=olive, bevel=0.015), cube((0.14, 0.01, 0.12), (-0.06, -0.06, 0.09), m=black)]
P += [cyl(0.006, 0.12, (-0.06 + dx, -0.066, 0.09), (0, 0, 0), steeld, 4) for dx in (-0.04, 0, 0.04)]
P += [cyl(0.022, 0.03, (0.08, -0.07, z), (R(90), 0, 0), black, 8) for z in (0.12, 0.06)] + [cube((0.05, 0.012, 0.02), (0.08, -0.062, 0.155), m=mat('Radio_Dial', (1.0, 0.75, 0.3), 0.3, emit=2.0))]
P += [cyl(0.006, 0.35, (0.12, 0.03, 0.35), (0, R(-15), 0), steel, 4), ico(0.012, (0.075, 0.03, 0.52), steel, 1), cube((0.2, 0.02, 0.02), (0, 0, 0.19), m=steeld)]
J(P, 'Radio', 'prop', 'emergency radio w/ antenna, glowing dial')
P = [cyl(0.07, 0.06, (0, 0, 0.03), m=red, seg=10), cyl(0.06, 0.18, (0, 0, 0.15), m=flame, seg=10), cyl(0.075, 0.04, (0, 0, 0.26), m=red, seg=10, r2=0.04),
     torus(0.06, 0.008, (0, 0, 0.3), (R(90), 0, 0), steel, 10, 4)] + [cyl(0.006, 0.18, (math.cos(a) * 0.065, math.sin(a) * 0.065, 0.15), m=steeld, seg=4) for a in (0.8, 2.4, 3.9, 5.5)]
J(P, 'Lantern', 'prop', 'camping lantern, emissive glass (add a warm point light ~60 W at z=0.15)')
P = [cube((0.6, 0.4, 0.04), (0, 0, z), m=yellow) for z in (0.05, 0.45)] + [cyl(0.02, 0.44, (x, y, 0.25), m=black, seg=6) for x in (-0.29, 0.29) for y in (-0.19, 0.19)]
P += [cube((0.32, 0.26, 0.24), (-0.07, 0, 0.22), m=steeld, bevel=0.02), cube((0.24, 0.3, 0.12), (0.05, 0, 0.53), m=red, bevel=0.03), cyl(0.03, 0.04, (0.1, 0, 0.6), m=black, seg=8),
      cyl(0.06, 0.12, (0.2, 0, 0.2), (0, R(90), 0), steel, 8), cube((0.06, 0.012, 0.08), (0.15, -0.2, 0.25), m=mat('Gen_Panel', (0.15, 0.9, 0.3), 0.3, emit=1.5)),
      cyl(0.07, 0.04, (-0.3, -0.21, 0.07), (R(90), 0, 0), black, 10), cyl(0.07, 0.04, (-0.3, 0.21, 0.07), (R(90), 0, 0), black, 10)]
J(P, 'Generator', 'prop', 'portable gas generator')
P = [cube((0.075, 0.01, 0.155), (0, 0, 0.0775), m=black, bevel=0.008), cube((0.066, 0.002, 0.14), (0, -0.0055, 0.0775), m=screen), cube((0.02, 0.002, 0.004), (0, -0.0062, 0.143), m=black)]
J(P, 'Phone', 'prop', 'smartphone 7.5 x 15.5 cm, upright, emissive screen faces -Y')
J([cube((0.6, 0.45, 0.45), (0, 0, 0.225), m=wood, bevel=0.015)] + [cube((0.62, 0.47, 0.05), (0, 0, z), m=wood2) for z in (0.06, 0.39)] + [cube((0.03, 0.47, 0.45), (x, 0, 0.225), m=wood2) for x in (-0.29, 0.29)], 'Crate', 'prop', 'wood supply crate')
P = [cyl(0.018, 1.1, (0, 0, 0.75), m=wood, seg=6), cube((0.12, 0.03, 0.03), (0, 0, 1.3), m=black), cube((0.22, 0.02, 0.28), (0, 0, 0.14), m=steel, bevel=0.03, taper=(0.5, 1), rot=(0, math.pi, 0))]
J(P, 'Shovel', 'prop')
J([cube((0.6, 0.22, 0.45), (0, 0, 0.225), m=olive, bevel=0.03), cyl(0.1, 0.05, (0.2, -0.13, 0.225), (R(90), 0, 0), steel, 10), cyl(0.07, 0.9, (0, 0, 0.9), m=steel, seg=8)], 'Air_Filter', 'prop', 'wall air filter + crank + pipe')
J([cyl(0.006, 0.35, (0, 0, 0.175 + 0.07), m=black, seg=4), cyl(0.025, 0.04, (0, 0, 0.08), m=steeld, seg=8), ico(0.05, (0, 0, 0.03), mat('Bulb_Glow', (1, 0.85, 0.6), 0.2, emit=6.0), 1)], 'Hanging_Bulb', 'prop', 'bare bulb on cord (hang from ceiling; origin at bulb bottom)')
J([cube((0.4, 0.3, 0.3), (0, 0, 0.15), m=red, bevel=0.02), cube((0.18, 0.012, 0.06), (0, -0.157, 0.2), m=mat('White', (0.95, 0.95, 0.95))), cube((0.07, 0.012, 0.25), (0, -0.155, 0.2), m=mat('White', (0.95, 0.95, 0.95))) if False else cube((0.06, 0.012, 0.18), (0, -0.157, 0.2), m=mat('White', (0.95, 0.95, 0.95))), cube((0.12, 0.04, 0.03), (0, 0, 0.31), m=black)], 'First_Aid_Kit', 'prop')
organize('bunker', gap=0.4)
save_export('bunker')
render_tiles('bunker', default_items(), 'WORKBENCH', 400)
print('BUNKER DONE', len(ASSETS))
