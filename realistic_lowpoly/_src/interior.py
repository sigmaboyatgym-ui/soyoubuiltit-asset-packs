# Realpoly interior pack: floors, walls, door, window+curtains, bed, couch, tables, kitchen counter, rug.
import sys; sys.path.insert(0, '/workspace/assets_realpoly/_src')
from rplib import *
from rplib import _obj
reset()
PACK = 'interior'

def floor(name, tex, tile, note):
    m = tmat(name, tex, tile, rough=0.85)
    o = poly([(-2, -2, 0), (2, -2, 0), (2, 2, 0), (-2, 2, 0)], [(0, 1, 2, 3)], m)
    o.name = name; return register(name, o, 'floor', note)

floor('Floor_Wood_Light', 'floor_wood_light', 1.6, '4x4 m light oak planks (ref e)')
floor('Floor_Wood_Dark', 'floor_wood_dark', 1.6, '4x4 m dark wood planks (ref b dark floor)')
floor('Floor_Grey', 'floor_grey', 1.2, '4x4 m grey concrete/vinyl (ref a)')
floor('Floor_Carpet', 'carpet_beige', 0.8, '4x4 m beige carpet')

TRIM = tmat('Trim', 'paint_white', 0.5, rough=0.8)
def wall(name, tex, tile, hole=None, note=''):
    m = tmat(name.split('_')[0] + '_' + name.split('_')[1], tex, tile)
    W, H, T = 4.0, 2.7, 0.1
    P = wall_with_hole(W, H, T, hole, m) if hole else [cube((W, T, H), (0, 0, H / 2), m=m)]
    # baseboard on the front face, interrupted by a door hole
    segs = [(-W / 2, W / 2)] if not hole or hole[2] > 0.01 else [(-W / 2, hole[0]), (hole[1], W / 2)]
    for a, b in segs:
        P.append(cube((b - a, 0.014, 0.09), ((a + b) / 2, -T / 2 - 0.007, 0.045), m=TRIM))
    o = join(P, name); return register(name, o, 'wall', note + ' 4 m x 2.7 m x 0.1 m, front face at y=-0.05')

wall('Wall_Purple', 'stucco_purple', 1.2, note='purple stucco (refs d, e).')
wall('Wall_Purple_Window', 'stucco_purple', 1.2, (-0.6, 0.6, 0.9, 2.1), 'purple stucco, 1.2x1.2 window hole (sill 0.9 m) for Window_Curtains.')
wall('Wall_Purple_Door', 'stucco_purple', 1.2, (-0.45, 0.45, 0, 2.05), 'purple stucco, 0.9x2.05 door hole for Door_Wood.')
wall('Wall_Beige', 'wall_beige', 1.2, note='beige painted wall.')
wall('Wall_Beige_Window', 'wall_beige', 1.2, (-0.6, 0.6, 0.9, 2.1), 'beige, 1.2x1.2 window hole for Window_Curtains.')
wall('Wall_Brick', 'brick', 1.4, note='red brick wall.')

# ---- door ----
DW = tmat('DoorWood', 'wood_door', 0.9); BR = tmat('Brass', 'metal_brass', 0.2, rough=0.45)
def door(name, open_deg):
    P = []
    # casing (frame) fills the 0.9 x 2.05 hole of Wall_Purple_Door, proud 1.5 cm both faces
    P.append(cube((0.06, 0.13, 2.05), (-0.42, 0, 1.025), m=TRIM)); P.append(cube((0.06, 0.13, 2.05), (0.42, 0, 1.025), m=TRIM))
    P.append(cube((0.9, 0.13, 0.06), (0, 0, 2.02), m=TRIM))
    for s in (1, -1): P.append(cube((0.07, 0.015, 2.12), (s * 0.485, -0.0725, 1.06), m=TRIM))
    P.append(cube((1.04, 0.015, 0.08), (0, -0.0725, 2.09), m=TRIM))
    frame = join(P, name)
    # leaf: hinge at x=-0.39 (left jamb), y=-0.02. Raised 6-panel faces on both sides.
    L = [cube((0.78, 0.04, 1.99), (0.39, 0, 0.995 + 0.003), m=DW)]
    for (cx, cz, w, h) in ((0.2, 1.62, 0.26, 0.5), (0.58, 1.62, 0.26, 0.5), (0.2, 0.98, 0.26, 0.6), (0.58, 0.98, 0.26, 0.6), (0.2, 0.36, 0.26, 0.48), (0.58, 0.36, 0.26, 0.48)):
        for sy in (1, -1): L.append(cube((w, 0.012, h), (cx, sy * 0.025, cz), m=DW, bevel=0.006))
    for sy in (1, -1):
        L.append(cyl(0.008, 0.04, (0.71, sy * 0.04, 0.98), (R(90), 0, 0), BR, 8))
        L.append(ball(0.028, (0.71, sy * 0.068, 0.98), BR, 8, 6))
    leaf = join(L, name + '_Leaf', origin=None)
    set_origin(leaf, point=(0, 0, 0)); leaf.location = (-0.39, -0.02, 0.0)
    leaf.parent = frame; leaf.matrix_parent_inverse = frame.matrix_world.inverted()
    leaf.rotation_euler.z = R(open_deg)
    return register(name, frame, 'door', f'wooden 6-panel door in casing; child {name}_Leaf pivots on hinge (rotation_euler.z, + opens into -Y room). Fits Wall_Purple_Door hole.' + (f' Opened {open_deg} deg.' if open_deg else ''))
door('Door_Wood', 0); door('Door_Wood_Open', 70)

# ---- window with curtains ----
GL = glass_mat()
CU = tmat('Curtain', 'curtain_cream', 1.0)
def pleat(x0, x1, z0, z1, y, folds=7, amp=0.03):
    n = folds * 2; vs = []; fs = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n; yy = y + (amp if i % 2 else -amp)
        vs += [(x, yy, z0), (x, yy, z1)]
    for i in range(n): fs.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
    return poly(vs, fs, CU)
def window(name, curtains=True, open_frac=0.0):
    P = []; T = 0.1
    for s in (1, -1): P.append(cube((0.06, T, 1.2), (s * 0.57, 0, 1.5), m=TRIM))
    P.append(cube((1.08, T, 0.06), (0, 0, 2.07), m=TRIM)); P.append(cube((1.08, T, 0.06), (0, 0, 0.93), m=TRIM))
    P.append(cube((0.04, 0.05, 1.08), (0, 0, 1.5), m=TRIM)); P.append(cube((1.08, 0.05, 0.04), (0, 0, 1.5), m=TRIM))
    P.append(cube((1.4, 0.2, 0.04), (0, -0.09, 0.88), m=TRIM))                     # interior sill
    for s in (1, -1): P.append(cube((0.07, 0.015, 1.34), (s * 0.635, -0.0575, 1.49), m=TRIM))
    P.append(cube((1.34, 0.015, 0.07), (0, -0.0575, 2.135), m=TRIM))
    P.append(poly([(-0.54, 0.012, 0.96), (0.54, 0.012, 0.96), (0.54, 0.012, 2.04), (-0.54, 0.012, 2.04)], [(0, 1, 2, 3)], GL))
    if curtains:
        RD = tmat('RodMetal', 'phone_body', 0.2, rough=0.5)
        P.append(cyl(0.012, 2.2, (0, -0.16, 2.3), (0, R(90), 0), RD, 8))
        for s in (1, -1):
            P.append(cyl(0.008, 0.1, (s * 1.0, -0.105, 2.3), (R(90), 0, 0), RD, 6))
            P.append(ball(0.022, (s * 1.11, -0.16, 2.3), RD, 8, 6))
            inner = 0.6 - open_frac * 0.5
            P.append(pleat(s * inner if s > 0 else -1.05, 1.05 if s > 0 else -inner, 0.6, 2.27, -0.135, 6, 0.028))
    o = join(P, name, origin=None); set_origin(o, point=(0, 0, 0))
    return register(name, o, 'window', 'white window (fits 1.2x1.2 hole, sill 0.9 m) + see-through glass' + (' + cream pleated curtains on a rod' if curtains else '') + '. Origin at floor level: place at the same spot as the wall.')
window('Window_Curtains'); window('Window_Plain', curtains=False)

# ---- bed ----
WD = tmat('WoodDark', 'wood_dark', 0.8); SH = tmat('SheetsBeige', 'sheets_beige', 1.2); PW = tmat('Pillow', 'pillow_white', 0.6)
TG = tmat('TigerBlanket', 'tiger_print', 0.7)
def bed(name, tiger):
    P = []
    P.append(cube((1.64, 2.08, 0.2), (0, 0, 0.2), m=WD, bevel=0.01))                       # frame box z 0.1..0.3
    for sx in (1, -1):
        for sy in (1, -1): P.append(cube((0.07, 0.07, 0.1), (sx * 0.78, sy * 1.0, 0.05), m=WD))
    P.append(cube((1.74, 0.08, 1.15), (0, 1.09, 0.575), m=WD, bevel=0.01))                   # headboard
    for sx in (-0.42, 0.42): P.append(cube((0.7, 0.015, 0.42), (sx, 1.0425, 0.86), m=WD, bevel=0.005))
    P.append(cube((1.74, 0.11, 0.06), (0, 1.09, 1.18), m=WD, bevel=0.01))
    P.append(cube((1.54, 2.0, 0.25), (0, -0.01, 0.425), m=SH, bevel=0.03, bseg=2))            # mattress + fitted sheet 0.3..0.55
    for sx in (-0.38, 0.38): P.append(cube((0.62, 0.38, 0.13), (sx, 0.76, 0.615), m=PW, bevel=0.05, bseg=2, taper=(0.92, 0.85)))
    if tiger:
        # blanket shell: top just above mattress, sides hang 1.5 cm outside it; open at the head end
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
        bmesh.ops.scale(bm, vec=Vector((1.58, 1.42, 0.22)), verts=bm.verts)
        bmesh.ops.translate(bm, vec=Vector((0, -0.31, 0.565 - 0.11)), verts=bm.verts)
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.z < -0.5 or f.normal.y > 0.5], context='FACES')
        P.append(_obj(bm, TG))
        P.append(cube((1.6, 0.1, 0.05), (0, 0.42, 0.585), m=SH, bevel=0.02, bseg=2))            # folded sheet edge
    else:
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
        bmesh.ops.scale(bm, vec=Vector((1.58, 1.5, 0.2)), verts=bm.verts)
        bmesh.ops.translate(bm, vec=Vector((0, -0.27, 0.565 - 0.1)), verts=bm.verts)
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.z < -0.5 or f.normal.y > 0.5], context='FACES')
        P.append(_obj(bm, tmat('Duvet', 'sheets_beige', 0.9, tint=(0.95, 0.92, 0.86))))
        P.append(cube((1.6, 0.1, 0.05), (0, 0.5, 0.585), m=PW, bevel=0.02, bseg=2))
    o = join(P, name)
    return register(name, o, 'furniture', 'queen bed 1.74x2.17 m, brown wooden headboard at +Y, mattress top z=0.55, ' + ('tiger-print blanket (ref e)' if tiger else 'beige sheets/duvet (ref d)'))
bed('Bed_Queen_Beige', False); bed('Bed_Queen_Tiger', True)

# ---- couch ----
CG = tmat('CouchGrey', 'couch_grey', 0.6)
def couch():
    P = [cube((2.1, 0.9, 0.3), (0, 0, 0.25), m=CG, bevel=0.03, bseg=2)]                      # base 0.1..0.4
    for sx in (-0.67, 0, 0.67): P.append(cube((0.66, 0.68, 0.12), (sx, -0.08, 0.455), m=CG, bevel=0.04, bseg=2))
    P.append(cube((2.1, 0.22, 0.48), (0, 0.34, 0.64), m=CG, bevel=0.04, bseg=2))             # back frame 0.4..0.88
    for sx in (-0.5, 0.5): P.append(cube((0.96, 0.18, 0.4), (sx, 0.15, 0.715), m=CG, bevel=0.06, bseg=2, taper=(1, 0.8)))
    for sx in (1, -1): P.append(cube((0.2, 0.9, 0.62), (sx * 1.15, 0, 0.41), m=CG, bevel=0.05, bseg=2))
    for sx in (1, -1):
        for sy in (1, -1): P.append(cyl(0.02, 0.1, (sx * 1.15, sy * 0.38, 0.05), m=WD, seg=6, r2=0.015))
    return register('Couch_Grey', join(P, 'Couch_Grey'), 'furniture', '3-seat grey fabric couch, 2.5 m wide, seat top z=0.515 (ref b)')
couch()

WT = tmat('WoodTable', 'wood_table', 0.8)
def table(name, w, d, h, note):
    P = [cube((w, d, 0.04), (0, 0, h - 0.02), m=WT, bevel=0.005)]
    for sx in (1, -1):
        for sy in (1, -1): P.append(cube((0.05, 0.05, h - 0.04), (sx * (w / 2 - 0.06), sy * (d / 2 - 0.06), (h - 0.04) / 2), m=WT))
    if h < 0.5: P.append(cube((w - 0.16, d - 0.16, 0.02), (0, 0, 0.12), m=WT))
    return register(name, join(P, name), 'furniture', note)
table('Table_Coffee', 1.1, 0.6, 0.42, 'wooden coffee table, top z=0.42')
table('Table_Dining', 1.4, 0.8, 0.75, 'wooden dining table, top z=0.75')
def nightstand():
    P = [cube((0.5, 0.4, 0.55), (0, 0, 0.275), m=WD, bevel=0.008), cube((0.44, 0.012, 0.18), (0, -0.206, 0.42), m=WD, bevel=0.004),
         ball(0.016, (0, -0.222, 0.42), BR, 8, 6)]
    return register('Nightstand', join(P, 'Nightstand'), 'furniture', 'dark wood nightstand, top z=0.55')
nightstand()

# ---- kitchen counter with brick backsplash ----
CB = tmat('Cabinet', 'wood_cabinet', 0.8); GR = tmat('Granite', 'granite', 0.6, rough=0.6); BK = tmat('BrickWall', 'brick', 1.4)
ST = tmat('Steel', 'plastic_grey', 0.3, rough=0.4)
def counter():
    P = []; L = 2.4
    P.append(cube((L, 0.58, 0.8), (0, 0.02, 0.5), m=CB))                                    # carcass 0.1..0.9
    P.append(cube((L - 0.02, 0.5, 0.1), (0, 0.06, 0.05), m=tmat('Toekick', 'phone_body', 0.5)))
    n = 4
    for i in range(n):
        cx = -L / 2 + L / n * (i + 0.5)
        P.append(cube((L / n - 0.02, 0.018, 0.56), (cx, -0.278, 0.4), m=CB, bevel=0.004))      # doors
        P.append(cube((L / n - 0.02, 0.018, 0.17), (cx, -0.278, 0.8), m=CB, bevel=0.004))      # drawers
        P.append(cube((0.12, 0.02, 0.014), (cx, -0.296, 0.83), m=ST))
        P.append(cube((0.014, 0.02, 0.12), (cx + (0.2 if i % 2 else -0.2), -0.296, 0.56), m=ST))
    P.append(cube((L + 0.04, 0.64, 0.04), (0, -0.01, 0.92), m=GR))                            # worktop 0.9..0.94
    P.append(cube((L + 0.3, 0.1, 1.6), (0, 0.36, 0.8), m=BK))                                  # brick backsplash wall 0..1.6
    P.append(cube((0.6, 0.4, 0.004), (0.5, -0.02, 0.942), m=ST))                               # sink plate
    P.append(cube((0.5, 0.32, 0.002), (0.5, -0.02, 0.945), m=tmat('SinkDark', 'phone_body', 0.3)))
    P.append(seg((0.5, 0.2, 0.944), (0.5, 0.2, 1.2), 0.015, 0.013, ST, 8)); P.append(seg((0.5, 0.2, 1.2), (0.5, 0.06, 1.17), 0.013, 0.011, ST, 8))
    return register('Kitchen_Counter', join(P, 'Kitchen_Counter'), 'furniture', '2.4 m base cabinets, granite top z=0.94, sink, brick backsplash wall behind (ref a)')
counter()

def rug():
    o = cube((2.0, 1.4, 0.008), (0, 0, 0.004), m=tmat('RugGrey', 'rug_grey', 0.5))
    o.name = 'Rug_Grey'; return register('Rug_Grey', o, 'floor', '2x1.4 m grey rug, 8 mm thick')
rug()

organize(PACK)
save_export(PACK)
render_tiles(PACK, default_items(), res=360)
