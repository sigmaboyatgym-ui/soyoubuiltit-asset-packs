# Realistic (PS1) concrete bunker: blast door, bunks, supplies, radio desk, CRTs, hatch, generator, caged lights.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
reset(); PACK = 'real_bunker'

conc = T('B_Conc', 'v4_bunker_concrete', 1.2); flr = T('B_Floor', 'v4_bunker_floor', 1.0)
od = T('B_OD', 'v4_od_green', 0.6); stl = T('B_Steel', 'v4_steel_grey', 0.6)
stlm = T('B_SteelM', 'v4_steel_matte', 0.5); haz = T('B_Haz', 'v4_hazard', 0.4)
matt = T('B_Matt', 'v4_mattress', 0.5); wool = T('B_Wool', 'v4_wool_grey', 0.4)
beans = T('B_Beans', 'v4_can_beans', 1); ration = T('B_Ration', 'v4_can_ration', 1)
jug = T('B_Jug', 'v4_jug_blue', 0.3); radio = T('B_Radio', 'v4_radio_face', 1)
crt_g = screen_mat('B_CRT', 'v4_crt_green', 1.6); crt_m = screen_mat('B_CRTMap', 'v4_crt_map', 1.4)
genm = T('B_Gen', 'v4_generator', 1); mapm = T('B_Map', 'v4_wall_map', 1)
crate = T('B_Crate', 'v4_supply_crate', 1); sand = T('B_Sand', 'v4_sandbag', 0.4)
jerry = T('B_Jerry', 'v4_jerrycan', 0.3); aid = T('B_Aid', 'v4_firstaid', 1)
signm = T('B_Sign', 'v4_blast_sign', 1); blk = T('B_Blk', 'v4_rail_black', 0.3) if False else mat('B_Blk', (0.08, 0.08, 0.09))
# reuse rail black texture
blk = T('B_Blk', 'v4_rail_black', 0.3)
cage_lit = emit_mat('B_CageLit', (1.0, 0.92, 0.7), 3.2)
tin = T('B_Tin', 'v4_steel_matte', 0.2)

simple('Bunker_Floor', [floor_slab(8, 8, flr, 0.1)], 'structure', '8 x 8 m stained concrete floor, top z=0', origin=(0, 0, 0))
simple('Bunker_Wall', wall(8, 3.0, conc, t=0.24, base_m=stl), 'structure', '8 m concrete wall, 3.0 m, 24 cm thick, front -Y')
simple('Bunker_Ceiling', [cube((8, 8, 0.2), (0, 0, -0.1), m=conc),
                           # caged conduit runs
                           cube((6, 0.05, 0.05), (0, 0, -0.24), m=stl)],
       'structure', '8 x 8 m concrete ceiling slab (bottom face at local z=0). Place at z=3.0')

# blast door (closed) — heavy slab in a thick frame, wheel lock, hazard stripe, sign
def blast(closed=True, name='Blast_Door'):
    P = []
    # frame (opening 1.6 x 2.3)
    fw, fh, t = 2.2, 2.6, 0.32
    # walls of the frame around the opening
    P += wall(fw + 0.4, fh + 0.2, conc, t=t, hole=(-0.8, 0.8, 0.0, 2.3), base_m=stl)
    # steel jamb
    for (sx, sy, sz, loc) in (
        (0.08, t + 0.04, 2.3, (-0.84, 0, 1.15)), (0.08, t + 0.04, 2.3, (0.84, 0, 1.15)),
        (1.76, t + 0.04, 0.08, (0, 0, 2.34)), (1.76, t + 0.04, 0.08, (0, 0, 0.04))
    ):
        P.append(cube((sx, sy, sz), loc, m=stl))
    # hazard stripe on the sill
    P.append(fit_uv(cube((1.76, t + 0.06, 0.06), (0, 0, 0.08), m=haz), 'xy'))
    # door leaf
    if closed:
        P.append(cube((1.56, 0.14, 2.22), (0, -t / 2 + 0.02, 1.15), m=od, bevel=0.01))
        # ribs
        for z in (0.4, 1.15, 1.9):
            P.append(cube((1.5, 0.04, 0.08), (0, -t / 2 - 0.08, z), m=stlm))
        for x in (-0.5, 0.5):
            P.append(cube((0.08, 0.04, 2.1), (x, -t / 2 - 0.08, 1.15), m=stlm))
        # wheel lock
        P.append(cyl(0.16, 0.05, (0.35, -t / 2 - 0.14, 1.2), (R(90), 0, 0), stlm, 12))
        for a in range(0, 360, 45):
            r = R(a); P.append(cube((0.04, 0.04, 0.14), (0.35 + math.cos(r) * 0.11, -t / 2 - 0.16, 1.2 + math.sin(r) * 0.11), rot=(0, r, 0), m=stlm))
        P.append(cyl(0.03, 0.08, (0.35, -t / 2 - 0.18, 1.2), (R(90), 0, 0), blk, 8))
    else:
        # door slid to the left, still in the frame pocket
        P.append(cube((1.56, 0.14, 2.22), (-1.45, -t / 2 + 0.02, 1.15), m=od, bevel=0.01))
        for z in (0.4, 1.15, 1.9):
            P.append(cube((1.5, 0.04, 0.08), (-1.45, -t / 2 - 0.08, z), m=stlm))
        P.append(cyl(0.16, 0.05, (-1.1, -t / 2 - 0.14, 1.2), (R(90), 0, 0), stlm, 12))
    # sign above
    P.append(fit_uv(cube((1.7, 0.03, 0.22), (0, -t / 2 - 0.04, 2.48), m=signm)))
    note = 'thick blast-door frame 2.6 m, opening 1.6 x 2.3 m, front -Y. ' + ('Door closed with a wheel lock.' if closed else 'Door slid open to the left (standing in the opening).')
    return simple(name, P, 'structure', note)
blast(True, 'Blast_Door')
blast(False, 'Blast_Door_Open')

# bunk beds — 2.05 x 0.9, two levels
P = []
# posts
for sx in (-1, 1):
    for sy in (-1, 1):
        P.append(cyl(0.03, 1.85, (sx * 0.95, sy * 0.4, 0.925), m=stl, seg=8))
# frames + mattresses + blankets
for z0, z1 in ((0.35, 0.42), (1.25, 1.32)):
    P.append(cube((2.0, 0.88, 0.06), (0, 0, z0), m=stl))  # slats frame
    for x in (-0.6, 0, 0.6):
        P.append(cube((0.06, 0.84, 0.03), (x, 0, z0 - 0.03), m=stl))
    P.append(cube((1.96, 0.84, 0.12), (0, 0, z1), m=matt, bevel=0.02))
    # blanket folded at the foot (+Y)
    P.append(cube((1.6, 0.5, 0.05), (0, 0.12, z1 + 0.085), m=wool, bevel=0.015))
    P.append(cube((0.4, 0.35, 0.1), (0, 0.32, z1 + 0.15), m=wool, bevel=0.02))  # pillow-ish fold
# ladder on the -X side
for z in (0.35, 0.75, 1.15, 1.55):
    P.append(seg((-1.05, -0.15, z), (-1.05, 0.15, z), 0.012, m=stl, sides=6))
P.append(seg((-1.05, -0.15, 0.2), (-1.05, -0.15, 1.85), 0.014, m=stl, sides=6))
P.append(seg((-1.05, 0.15, 0.2), (-1.05, 0.15, 1.85), 0.014, m=stl, sides=6))
# upper safety rail
P.append(seg((-0.95, -0.4, 1.75), (0.95, -0.4, 1.75), 0.014, m=stl, sides=6))
simple('Bunk_Beds', P, 'furniture', '2.05 x 0.9 m metal bunk beds, ladder on -X, pillows toward +Y. Upper mattress top z=1.44')

# supply shelf stocked
def can(label_m, loc, h=0.11, r=0.035):
    o = cyl(r, h, (loc[0], loc[1], loc[2] + h / 2), m=label_m, seg=10)
    # cylindrical UV
    me = o.data; ul = me.uv_layers.active.data
    for p in me.polygons:
        for li in p.loop_indices:
            c = me.vertices[me.loops[li].vertex_index].co
            ul[li].uv = ((math.atan2(c.y - loc[1], c.x - loc[0]) / (2 * math.pi) + 0.5) % 1.0, (c.z - loc[2]) / h)
    for p in me.polygons:
        us = [ul[li].uv[0] for li in p.loop_indices]
        if max(us) - min(us) > 0.5:
            for li in p.loop_indices:
                if ul[li].uv[0] < 0.5: ul[li].uv = (ul[li].uv[0] + 1, ul[li].uv[1])
    return [o, cyl(r + 0.001, 0.006, (loc[0], loc[1], loc[2] + 0.003), m=tin, seg=10),
            cyl(r + 0.001, 0.006, (loc[0], loc[1], loc[2] + h - 0.003), m=tin, seg=10)]

P = []
# uprights + 4 shelves
W, D, H = 1.6, 0.4, 1.85
for s in (-1, 1):
    P += [cyl(0.015, H, (s * (W / 2 - 0.03), sy * (D / 2 - 0.03), H / 2), m=stl, seg=6) for sy in (-1, 1)]
for i, z in enumerate((0.12, 0.58, 1.04, 1.5)):
    P.append(cube((W, D, 0.03), (0, 0, z), m=stl))
# bottom two shelves: cans
rr = random.Random(8)
for i, z in enumerate((0.15, 0.61)):
    x = -0.68
    while x < 0.68:
        m = beans if (rr.random() < 0.55) else ration
        P += can(m, (x, rr.uniform(-0.08, 0.08), z + 0.002))
        x += 0.09
# upper shelves: water jugs
for z, n in ((1.07, 4), (1.53, 3)):
    for i in range(n):
        x = -0.55 + i * 0.38
        P.append(cyl(0.09, 0.28, (x, 0, z + 0.14), m=jug, seg=10, r2=0.08))
        P.append(cyl(0.03, 0.05, (x, 0, z + 0.305), m=jug, seg=8))  # cap
        P.append(cube((0.04, 0.06, 0.08), (x + 0.08, 0, z + 0.24), m=jug, bevel=0.008))  # handle
simple('Supply_Shelf', P, 'furniture', '1.6 m metal shelf: canned beans/rations on the lower shelves, water jugs on the upper. 1.85 m tall')

# loose props
simple('Can_Beans', can(beans, (0, 0, 0)), 'prop', '11 cm baked-beans can, readable label')
simple('Can_Ration', can(ration, (0, 0, 0)), 'prop', '11 cm ration can, readable label')
P = [cyl(0.09, 0.32, (0, 0, 0.16), m=jug, seg=10, r2=0.08), cyl(0.03, 0.05, (0, 0, 0.345), m=jug, seg=8),
     cube((0.04, 0.06, 0.08), (0.08, 0, 0.26), m=jug, bevel=0.008)]
simple('Water_Jug', P, 'prop', 'blue 8-litre water jug')
# slimmer 20 L can: recessed panel, pour spout, open handle
P = [cube((0.18, 0.12, 0.34), (0, 0, 0.17), m=jerry, bevel=0.012),
     cube((0.14, 0.01, 0.22), (0, -0.062, 0.17), m=jerry),   # recessed front
     cube((0.05, 0.05, 0.07), (0.0, 0.0, 0.37), m=jerry, bevel=0.006),  # neck
     cyl(0.02, 0.04, (0.0, 0.03, 0.395), (R(80), 0, 0), jerry, 8),       # spout toward -Y? slightly up/forward
     # handle loop
     cube((0.09, 0.03, 0.012), (0, 0, 0.40), m=blk),
     cube((0.012, 0.03, 0.05), (-0.04, 0, 0.375), m=blk),
     cube((0.012, 0.03, 0.05), (0.04, 0, 0.375), m=blk)]
simple('Jerrycan', P, 'prop', 'red 20 L jerrycan, 18 x 12 x 40 cm, handle and pour spout')

# radio desk
P = [cube((1.4, 0.65, 0.06), (0, 0, 0.74), m=stl), cube((1.36, 0.61, 0.04), (0, 0, 0.14), m=stl)]
P += leg4(1.4, 0.65, 0.71, 0.025, stl, 0.05, sides=4)
# radio set
P.append(cube((0.42, 0.22, 0.18), (-0.35, 0.05, 0.86), m=od, bevel=0.006))
P.append(fit_uv(cube((0.38, 0.01, 0.14), (-0.35, -0.06, 0.86), m=radio)))
P.append(cyl(0.012, 0.28, (-0.5, 0.05, 1.1), m=stl, seg=6))  # antenna
# headset / mic
P.append(torus(0.06, 0.008, (0.05, -0.15, 0.79), (R(90), 0, 0), blk, 10, 5))
P.append(seg((0.15, 0.0, 0.79), (0.22, 0.1, 0.9), 0.006, m=blk, sides=5))
# notepad
P.append(cube((0.16, 0.2, 0.01), (0.4, 0.05, 0.78), rot=(0, 0, R(-15)), m=T('B_Paper', 'v4_trash_paper', 0.5)))
simple('Radio_Desk', P, 'furniture', '1.4 m steel desk with a radio set (front -Y), antenna, headset. Desk top z=0.77')

# CRT monitors
def crt(name, scr, note, bezel=(0.12, 0.12, 0.1)):
    P = [cube((0.42, 0.36, 0.4), (0, 0.02, 0.26), m=blk, bevel=0.02),
         fit_uv(cube((0.32, 0.01, 0.24), (0, -0.16, 0.28), m=scr)),
         cube((0.3, 0.3, 0.04), (0, 0.0, 0.04), m=blk),  # foot
         cyl(0.015, 0.06, (0, 0.1, 0.48), m=blk, seg=6)]  # knob / switch
    return simple(name, P, 'prop', note)
crt('CRT_Monitor', crt_g, 'green-phosphor CRT (SYS ONLINE), screen faces -Y, 42 cm wide')
crt('CRT_Map', crt_m, 'map CRT (SECTOR 7), screen faces -Y, 42 cm wide')

# hatch with ladder — floor hatch, lid open toward +Y, ladder going down (negative Z)
P = []
# frame in the floor (top of frame at z=0)
P.append(cube((0.9, 1.15, 0.08), (0, 0, -0.04), m=stl))
# cut is implied: inner lip
P.append(cube((0.78, 1.03, 0.04), (0, 0, -0.10), m=conc))
# we can't easily cut, so make a ring of frame pieces instead and an open hole look:
# rebuild as 4 sides of a frame
P = []
t, W, D = 0.08, 0.9, 1.15
P.append(cube((W, 0.08, 0.08), (0, D / 2 - 0.04, -0.04), m=stl))
P.append(cube((W, 0.08, 0.08), (0, -D / 2 + 0.04, -0.04), m=stl))
P.append(cube((0.08, D - 0.16, 0.08), (W / 2 - 0.04, 0, -0.04), m=stl))
P.append(cube((0.08, D - 0.16, 0.08), (-W / 2 + 0.04, 0, -0.04), m=stl))
# lid open (~100 deg)
lid = cube((0.82, 1.05, 0.04), (0, 0.55, 0.42), rot=(R(-100), 0, 0), m=od)
# the above rotation is around object origin at cube center... cube() loc is center. Let's place more carefully.
# redo lid: hinge at y=+0.52, z=0
P.append(cyl(0.02, 0.82, (0, 0.52, 0), (0, R(90), 0), stl, 8))
# lid as a cube rotated around the hinge: center of lid is 0.52 along the lid
# lid local: 0.82 x 1.05 x 0.04, hinge at one short edge. Open 80 deg past vertical? 100 deg from closed (closed is in XY).
# closed lid center at (0,0,-0.02). Rotate around X at (0, 0.52, 0) by -100 deg.
# I'll just place it visually: nearly vertical, leaning back.
P.append(cube((0.82, 0.04, 1.05), (0, 0.70, 0.50), rot=(R(-18), 0, 0), m=od))
P.append(cube((0.12, 0.03, 0.04), (0, 0.74, 0.15), m=stl))  # handle
# ladder going down 2.4 m
for s in (-1, 1):
    P.append(seg((s * 0.18, 0, -0.05), (s * 0.18, 0, -2.4), 0.016, m=stl, sides=6))
for i in range(8):
    z = -0.25 - i * 0.28
    P.append(seg((-0.18, 0, z), (0.18, 0, z), 0.012, m=stl, sides=6))
simple('Hatch_Ladder', P, 'structure',
       'floor hatch 0.9 x 1.15 m (frame top at z=0) with the lid open toward +Y and a 2.4 m ladder going down. Sit the frame in a hole in Bunker_Floor (or leave it on top)')

# generator
P = [cube((1.1, 0.7, 0.75), (0, 0, 0.47), m=od, bevel=0.015)]
P.append(fit_uv(cube((0.5, 0.01, 0.28), (0.15, -0.36, 0.62), m=genm)))
# vent slits
for z in (0.35, 0.45, 0.55, 0.65):
    P.append(cube((0.35, 0.02, 0.03), (-0.3, -0.36, z), m=blk))
# frame / skid
P.append(cube((1.2, 0.8, 0.06), (0, 0, 0.05), m=stl))
for sx in (-1, 1):
    for sy in (-1, 1):
        P.append(cyl(0.04, 0.08, (sx * 0.48, sy * 0.3, 0.10), m=stl, seg=8))
# hazard stripe
P.append(fit_uv(cube((1.12, 0.02, 0.08), (0, -0.36, 0.85), m=haz)))
# exhaust + cables
P.append(cyl(0.04, 0.35, (0.4, 0.2, 0.95), (R(20), 0, R(15)), stl, 8))
P.append(seg((0.55, 0, 0.2), (0.85, -0.15, 0.05), 0.012, m=blk, sides=5))
P.append(seg((0.55, 0.05, 0.2), (0.9, 0.1, 0.05), 0.012, m=blk, sides=5))
simple('Generator', P, 'prop', 'diesel generator 1.1 x 0.7 x 0.9 m, exhaust up, cables on the right, front -Y')

# caged light: flat ceiling plate at the top, stem, bulb, wire cage around it
P = [cyl(0.07, 0.02, (0, 0, 0.20), m=stl, seg=10),            # mount plate, top ~0.21
     cyl(0.022, 0.05, (0, 0, 0.165), m=stl, seg=8),            # stem
     cyl(0.04, 0.03, (0, 0, 0.135), m=stl, seg=8),             # socket
     ball(0.055, (0, 0, 0.07), cage_lit, 8, 6)]                # bulb
# meridians (full-ish hoops) + two latitude rings
for a in range(0, 180, 45):
    P.append(torus(0.085, 0.005, (0, 0, 0.07), (R(90), 0, R(a)), stl, 12, 4))
P.append(torus(0.085, 0.005, (0, 0, 0.07), (0, 0, 0), stl, 12, 4))          # equator
P.append(torus(0.07, 0.005, (0, 0, 0.02), (0, 0, 0), stl, 10, 4))           # lower ring
P.append(torus(0.07, 0.005, (0, 0, 0.12), (0, 0, 0), stl, 10, 4))           # upper ring
simple('Caged_Light', P, 'lighting', 'caged bulb, mount plate at the top (z=0.21). Place the plate against the ceiling. Emissive bulb already set; add a point light at the bulb')

# sandbag stack
P = []
rr = random.Random(3)
rows = [(3, 0.0), (3, 0.18), (2, 0.36)]
for row, (n, z) in enumerate(rows):
    for i in range(n):
        x = (i - (n - 1) / 2) * 0.42 + (0.06 if row % 2 else 0)
        P.append(cube((0.4, 0.28, 0.16), (x, rr.uniform(-0.02, 0.02), z + 0.08),
                      rot=(0, 0, R(rr.uniform(-8, 8))), m=sand, bevel=0.03))
simple('Sandbag_Stack', P, 'prop', 'stack of 8 sandbags, ~1.2 m wide, 0.54 m tall')

# supply crate
P = [cube((0.7, 0.5, 0.4), (0, 0, 0.2), m=T('B_Wood', 'v4_wood_dark', 0.5), bevel=0.004)]
# slat straps
for z in (0.06, 0.34):
    P.append(cube((0.72, 0.04, 0.04), (0, 0.25, z), m=stl))
    P.append(cube((0.72, 0.04, 0.04), (0, -0.25, z), m=stl))
P.append(fit_uv(cube((0.5, 0.005, 0.12), (0, -0.252, 0.22), m=crate)))
simple('Supply_Crate', P, 'prop', '0.7 m wooden supply crate, SUPPLIES stencil, front -Y')

# first aid box (wall-mount)
P = [cube((0.32, 0.1, 0.24), (0, 0, 0.12), m=T('B_White', 'v4_firstaid', 0.5) if False else mat('B_White', (0.86, 0.86, 0.84)), bevel=0.006)]
# just use the firstaid texture on the front
P = [cube((0.32, 0.1, 0.24), (0, 0.04, 0.12), m=mat('B_White', (0.86, 0.86, 0.84)), bevel=0.006),
     fit_uv(cube((0.30, 0.005, 0.20), (0, -0.012, 0.12), m=aid)),
     cube((0.04, 0.02, 0.02), (0.1, -0.02, 0.12), m=blk)]
simple('First_Aid_Box', P, 'prop', 'wall-mounted first-aid box, 32 cm. Hang so the top is at ~1.5 m, front -Y')

# wall map
simple('Wall_Map', [fit_uv(cube((0.9, 0.01, 0.65), (0, 0, 0.325), m=mapm)),
                    cube((0.94, 0.02, 0.04), (0, 0.01, 0.66), m=stl),
                    cube((0.94, 0.02, 0.04), (0, 0.01, 0.0), m=stl)],
       'decor', 'EVACUATION ROUTES wall map, 0.9 x 0.65 m, origin at the bottom centre, faces -Y')

# metal chair (for the radio desk)
P = [cube((0.4, 0.4, 0.04), (0, 0, 0.46), m=stl, bevel=0.006),
     cube((0.4, 0.04, 0.38), (0, 0.18, 0.68), rot=(R(-8), 0, 0), m=stl)]
P += [cyl(0.014, 0.46, (sx * 0.16, sy * 0.16, 0.23), m=stl, seg=6) for sx in (-1, 1) for sy in (-1, 1)]
simple('Metal_Chair', P, 'furniture', 'simple metal chair, seat z=0.48, faces -Y')

items = default_items()
for it in items:
    if it['label'] in ('Bunker_Floor', 'Bunker_Ceiling', 'Bunker_Wall', 'Blast_Door', 'Blast_Door_Open', 'Hatch_Ladder', 'Supply_Shelf', 'Bunk_Beds'):
        it['view'] = (0.8, -1.0, 0.4); it['pad'] = 1.15
    if it['label'] in ('Wall_Map', 'First_Aid_Box'): it['view'] = (0.3, -1, 0.1)

finish_pack(PACK, items, 'Realistic low-poly: Bunker',
            'Concrete bunker room kit: stained floor, 3 m walls, ceiling, a heavy blast door (closed and open), bunk beds, a stocked supply shelf (cans + water jugs), loose cans/jugs/jerrycan, a radio desk, two CRT monitors (status and map), a floor hatch with a ladder down, a diesel generator, a caged light, sandbags, a supply crate, a first-aid box, an evacuation map and a metal chair. All matte, faceted, PS1-textured.',
            usage=["V.append_asset('real_bunker', 'Bunker_Floor', (0, 0, 0))",
                   "V.append_asset('real_bunker', 'Bunker_Wall', (0, 4, 0))",
                   "V.append_asset('real_bunker', 'Blast_Door', (0, 3.88, 0))",
                   "V.append_asset('real_bunker', 'Bunker_Ceiling', (0, 0, 3.0))",
                   "V.append_asset('real_bunker', 'Caged_Light', (0, 0, 2.79))"],
            cols=6)
