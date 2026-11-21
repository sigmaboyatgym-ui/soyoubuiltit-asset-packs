import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from envkit import *
from v2lib import _obj, _xf
reset(); PACK = 'real_garage'
conc = T('G_Concrete', 'v2_concrete_garage', 1.5); paint = T('G_Paint', 'v2_paint_grey', 2); car_b = T('G_CarBlue', 'v2_car_blue', 1); tire = T('G_Tire', 'v2_tire', 0.3)
chrome = T('G_Chrome', 'v2_chrome', 0.3); blk = T('G_Black', 'v2_plastic_black', 0.3); dash = T('G_Dash', 'v2_dash', 0.4); seat = T('G_Seat', 'v2_seat_cloth', 0.3)
win = T('G_Window', 'v3_glass_tint', 1); wclear = glass_mat('G_Windshield', (0.7, 0.8, 0.85), 0.12); red = T('G_Red', 'v2_plastic_red', 0.3)
steel = T('G_Steel', 'v2_steel', 0.5); steeld = T('G_SteelDark', 'v2_steel_dark', 0.5); oak = T('G_Oak', 'v2_wood_oak', 0.6); card = T('G_Cardboard', 'v2_cardboard', 0.5)
peg = T('G_Peg', 'v2_cardboard', 0.6); yellow = T('G_Yellow', 'v2_plastic_yellow', 0.3); green = T('G_Green', 'v2_plastic_green', 0.3); wht = T('G_White', 'v2_paint_white', 1)
hl = emit_mat('G_Headlight', (1, 0.95, 0.85), 1.5); tl = emit_mat('G_Taillight', (0.8, 0.05, 0.03), 1.2)
simple('Garage_Floor', [floor_slab(6, 6, conc, 0.1)], 'structure', '6 x 6 m concrete slab; top at z=0', origin=(0, 0, 0))
simple('Garage_Wall', wall(6, 2.8, paint, t=0.12), 'structure', '6 m painted block wall, 2.8 m')
P = wall(6, 2.8, paint, t=0.12, hole=(-1.25, 1.25, 0, 2.2))
for i in range(8): P.append(cube((2.5, 0.05, 0.27), (0, 0.0, 0.14 + i * 0.275), m=wht, bevel=0.01))
P.append(cube((0.3, 0.03, 0.03), (0, -0.04, 0.15), m=steeld))
simple('Garage_Wall_Door', P, 'structure', '6 m wall with 2.5 x 2.2 m sectional garage door (closed)')
# --- sedan ---
prof = [(-2.25, 0.33), (-2.32, 0.6), (-2.28, 0.86), (-1.95, 0.95), (-1.2, 0.98), (-0.85, 1.42), (0.35, 1.45), (1.0, 1.0), (2.1, 0.86), (2.3, 0.66), (2.26, 0.33)]
body = extrude_profile(prof, 1.74, car_b, rot=(0, 0, R(-90)))
# body built along X (length) -> rotate so car points -Y
bm = bmesh.new(); bm.from_mesh(body.data); bmesh.ops.bevel(bm, geom=[e for e in bm.edges], offset=0.03, segments=1, affect='EDGES', clamp_overlap=True); bm.to_mesh(body.data); bm.free()
P = [body]
def glass_quad(pts): return fit_uv(poly(pts, [(0, 1, 2, 3)], win, solidify=0.006), 'yz')
for s in (-1, 1):
    x = s * 0.875
    P.append(glass_quad([(x * 1.003, 0.92, 1.0), (x * 1.003, -1.1, 1.0), (x * 1.003, -0.8, 1.39), (x * 1.003, 0.33, 1.39)]))
    P.append(cube((0.012, 0.04, 0.38), (x * 1.002, -0.05, 1.21), m=blk))
P.append(fit_uv(poly([(-0.78, -1.196, 1.002), (0.78, -1.196, 1.002), (0.78, -0.866, 1.42), (-0.78, -0.866, 1.42)], [(0, 1, 2, 3)], win, solidify=0.006), 'xz'))
P.append(fit_uv(poly([(-0.78, 0.985, 1.016), (-0.78, 0.375, 1.437), (0.78, 0.375, 1.437), (0.78, 0.985, 1.016)], [(0, 1, 2, 3)], win, solidify=0.006), 'xz'))
for s in (-1, 1):
    P += [cube((0.32, 0.02, 0.1), (s * 0.6, -2.3, 0.72), m=hl), cube((0.36, 0.02, 0.1), (s * 0.6, 2.33, 0.75), m=tl), cube((0.1, 0.12, 0.06), (s * 0.95, -0.95, 1.05), m=blk)]
    for y in (-1.35, 1.4):
        P += wheel(0.33, 0.22, tire, chrome, (s * 0.78, y, 0.33), axis='x')
P += [cube((1.7, 0.08, 0.14), (0, -2.33, 0.4), m=blk), cube((1.7, 0.08, 0.14), (0, 2.33, 0.42), m=blk), cube((0.5, 0.02, 0.12), (0, -2.35, 0.55), m=steeld)]
for s in (-1, 1): P.append(cube((0.02, 0.14, 0.02), (s * 0.88, -0.3, 0.86), m=chrome))
simple('Car_Sedan', P, 'vehicle', '4.6 m sedan, nose to -Y, tinted windows, wheels r=0.33 m')
# --- car interior (POV driving) ---
P = []
dprof = [(-0.75, 0.62), (-0.75, 0.86), (-0.6, 1.0), (-0.42, 1.02), (-0.3, 0.92), (-0.3, 0.62)]
dsh = extrude_profile([(y, z) for y, z in dprof], 1.5, dash)
dsh.data.transform(Matrix.Rotation(R(90), 4, 'Z')); P.append(dsh)
P += [cube((1.5, 0.3, 0.06), (0, -0.48, 0.6), m=dash)]
P += [cube((0.3, 0.12, 0.004), (-0.37, -0.36, 0.955), rot=(R(60), 0, 0), m=emit_mat('Gauges', (0.3, 0.7, 1.0), 0.9))]
P += [cube((0.2, 0.004, 0.12), (0, -0.305, 0.84), m=screen_mat('CarScreen', 'v2_screen_phone', 1.0)) ]
col_a = Vector((-0.37, -0.42, 0.88)); col_b = Vector((-0.37, -0.22, 0.98))
P += [seg(col_a, col_b, 0.035, m=blk, sides=8), torus(0.18, 0.016, col_b + Vector((0, 0.02, 0.01)), (R(-62), 0, 0), blk, 18, 6)]
for a in (0, 2.3, -2.3):
    d = Matrix.Rotation(R(-62), 3, 'X') @ Vector((math.sin(a) * 0.17, math.cos(a) * 0.0, -math.cos(a) * 0.17))
    P.append(seg(col_b + Vector((0, 0.02, 0.01)), col_b + Vector((0, 0.02, 0.01)) + Matrix.Rotation(R(-62), 3, 'X') @ Vector((math.sin(a) * 0.17, -math.cos(a) * 0.17, 0)), 0.012, m=blk, sides=5))
P += [cyl(0.05, 0.02, col_b + Vector((0, 0.03, 0.012)), (R(28), 0, 0), blk, 10)]
P += [cube((0.24, 0.6, 0.22), (0, 0.15, 0.48), m=dash, bevel=0.02), cube((0.05, 0.05, 0.12), (0, 0.05, 0.64), m=blk), ball(0.025, (0, 0.05, 0.72), m=chrome)]
for s in (-1, 1):
    x = s * 0.37
    P += [cube((0.5, 0.52, 0.14), (x, 0.45, 0.42), m=seat, bevel=0.04, bseg=2), cube((0.5, 0.14, 0.62), (x, 0.74, 0.78), rot=(R(-12), 0, 0), m=seat, bevel=0.04, bseg=2),
          cube((0.26, 0.1, 0.18), (x, 0.82, 1.2), rot=(R(-12), 0, 0), m=seat, bevel=0.03), cube((0.44, 0.48, 0.32), (x, 0.45, 0.2), m=blk)]
    P += [cube((0.06, 1.8, 0.5), (s * 0.78, 0.15, 0.62), m=dash, bevel=0.02), cube((0.03, 1.4, 0.04), (s * 0.77, 0.25, 0.88), m=blk)]
    P.append(seg((s * 0.76, -0.75, 0.98), (s * 0.6, -0.25, 1.5), 0.035, m=dash, sides=6))     # A-pillar
    P.append(seg((s * 0.76, 1.0, 0.95), (s * 0.66, 0.9, 1.5), 0.05, m=dash, sides=6))          # B/C pillar
    P.append(poly([(s * 0.79, -0.7, 0.9), (s * 0.79, 0.9, 0.9), (s * 0.69, 0.85, 1.45), (s * 0.69, -0.25, 1.45)], [(0, 1, 2, 3)], wclear, solidify=0.004))
P += [cube((1.4, 1.3, 0.04), (0, 0.4, 1.53), m=T('G_Headliner', 'v2_fabric_grey', 0.5)), poly([(-0.74, -0.74, 1.0), (0.74, -0.74, 1.0), (0.6, -0.26, 1.5), (-0.6, -0.26, 1.5)], [(0, 1, 2, 3)], wclear, solidify=0.004)]
P += [cube((0.22, 0.03, 0.06), (0, -0.2, 1.43), m=mat('RearMirror', (0.5, 0.55, 0.58)), bevel=0.01), seg((0, -0.2, 1.46), (0, -0.2, 1.52), 0.008, m=blk)]
P += [cube((1.5, 1.9, 0.05), (0, 0.15, 0.06), m=T('G_CarMat', 'v2_carpet_grey', 0.5))]
simple('Car_Interior', P, 'vehicle', 'driver POV cabin: dash, wheel, gauges, screen, seats, pillars, clear windshield. Put the camera at (-0.37, 0.5, 1.15) looking -Y')
P = [cube((1.8, 0.7, 0.05), (0, 0, 0.9), m=oak, bevel=0.005), cube((1.76, 0.66, 0.03), (0, 0, 0.25), m=oak)] + leg4(1.8, 0.7, 0.875, 0.03, steeld, 0.05, sides=4)
P += [cube((0.12, 0.08, 0.1), (0.75, 0.0, 0.975), m=T('G_Vise', 'v2_paint_navy', 0.3))]
simple('Workbench', P, 'furniture', '1.8 m workbench with lower shelf + vise')
P = [cube((1.6, 0.02, 0.9), (0, 0, 0.45), m=peg)]
tools = [('hammer', -0.6), ('wrench', -0.35), ('saw', -0.05), ('screwdriver', 0.25), ('pliers', 0.45), ('wrench', 0.62)]
for nm, x in tools:
    P.append(cube((0.03, 0.02, 0.006 if nm != 'saw' else 0.2), (x, -0.02, 0.55), m=steeld))
    if nm == 'hammer': P += [cube((0.03, 0.02, 0.28), (x, -0.025, 0.5), m=oak), cube((0.12, 0.03, 0.035), (x, -0.025, 0.65), m=steeld)]
    elif nm == 'saw': P += [poly([(x - 0.12, -0.02, 0.35), (x + 0.15, -0.02, 0.45), (x + 0.15, -0.02, 0.58), (x - 0.12, -0.02, 0.58)], [(0, 1, 2, 3)], steel, solidify=0.003), cube((0.06, 0.03, 0.12), (x - 0.14, -0.025, 0.52), m=red)]
    elif nm == 'screwdriver': P += [cube((0.025, 0.025, 0.1), (x, -0.025, 0.62), m=yellow), cube((0.006, 0.006, 0.14), (x, -0.025, 0.5), m=steel)]
    else: P += [cube((0.025, 0.012, 0.22), (x, -0.02, 0.52), m=steel, bevel=0.003)]
simple('Tool_Pegboard', P, 'wall', '1.6 m pegboard with tools (hang base at ~1.0 m)')
P = [cube((0.6, 0.35, 0.45), (0, 0, 0.225), m=red, bevel=0.008)] + [cube((0.58, 0.004, 0.006), (0, -0.177, z), m=steeld) for z in (0.12, 0.24, 0.33, 0.4)]
P += [cube((0.6, 0.35, 0.12), (0, 0, 0.51), m=red, bevel=0.008), cube((0.2, 0.03, 0.02), (0, 0, 0.58), m=steeld)]
simple('Toolbox', P, 'tools', 'red rolling toolbox / chest')
P = [cube((1.2, 0.45, 0.02), (0, 0, z), m=steel) for z in (0.15, 0.6, 1.05, 1.5)] + leg4(1.2, 0.45, 1.8, 0.015, steeld, 0.02, sides=4)
for p_ in P[-4:]: p_.data.transform(Matrix.Diagonal((1, 1, 1, 1)))
rr = random.Random(3)
for z in (0.16, 0.61, 1.06):
    x = -0.5
    while x < 0.45:
        w = rr.uniform(0.25, 0.38); h = rr.uniform(0.18, 0.32)
        P.append(cube((w - 0.02, 0.38, h), (x + w / 2, 0, z + h / 2 + 0.001), m=card, bevel=0.005)); x += w
simple('Metal_Shelf', P, 'furniture', '1.2 m steel shelf with boxes')
P = [cube((0.5, 0.36, 0.3), (0, 0, 0.15), m=card, bevel=0.004), cube((0.5, 0.06, 0.002), (0, 0, 0.301), m=T('G_Tape', 'v2_plastic_yellow', 0.2))]
simple('Cardboard_Box', P, 'prop', '50 cm moving box')
P = []
for i in range(4): P += [cyl(0.33, 0.22, (0, 0, 0.11 + i * 0.225), m=tire, seg=16, bevel=0.03), cyl(0.2, 0.226, (0, 0, 0.11 + i * 0.225), m=mat('TireHole', (0.03, 0.03, 0.03)), seg=12)]
simple('Tire_Stack', P, 'prop', 'stack of 4 tires')
oc = cube((0.18, 0.08, 0.26), (0, 0, 0.13), m=T('G_Oil', 'v2_label_oil', 1), bevel=0.01)
me = oc.data; ul = me.uv_layers.active.data
for p in me.polygons:
    for li in p.loop_indices:
        c = me.vertices[me.loops[li].vertex_index].co; ul[li].uv = ((c.x + 0.09) / 0.18, c.z / 0.26)
simple('Oil_Jug', [oc, cyl(0.02, 0.03, (0.05, 0, 0.275), m=yellow, seg=8)], 'prop', 'motor oil jug')
P = [cube((0.3, 0.2, 0.3), (0, 0, 0.15), m=red, bevel=0.02), seg((-0.1, 0, 0.3), (0.1, 0, 0.34), 0.012, m=red, sides=6), seg((0.12, 0, 0.28), (0.18, 0, 0.36), 0.015, 0.01, m=yellow, sides=6)]
simple('Gas_Can', P, 'prop', 'red gas can')
P = []
for s in (-1, 1): P.append(cube((0.05, 0.03, 2.0), (s * 0.22, 0, 1.0), rot=(R(-8), 0, 0), m=T('G_Alu', 'v2_steel', 0.4)))
for i in range(6): P.append(cube((0.44, 0.04, 0.025), (0, -0.02 + i * 0.045 * 0.14, 0.25 + i * 0.3), rot=(R(-8), 0, 0), m=T('G_Alu', 'v2_steel', 0.4)))
simple('Ladder', P, 'tools', '2 m aluminium ladder (lean against a wall)')
P = [cube((0.5, 0.55, 0.2), (0, 0, 0.22), m=green, bevel=0.03), cyl(0.12, 0.2, (0, 0.05, 0.42), m=blk, seg=10)] + wheel(0.1, 0.05, tire, steel, (0.27, -0.2, 0.1)) + wheel(0.1, 0.05, tire, steel, (-0.27, -0.2, 0.1)) + wheel(0.1, 0.05, tire, steel, (0.27, 0.2, 0.1)) + wheel(0.1, 0.05, tire, steel, (-0.27, 0.2, 0.1))
for s in (-1, 1): P.append(seg((s * 0.2, 0.25, 0.3), (s * 0.22, 0.8, 0.95), 0.014, m=steeld, sides=6))
P += [seg((-0.22, 0.8, 0.95), (0.22, 0.8, 0.95), 0.016, m=blk, sides=6), cube((0.4, 0.3, 0.3), (0, 0.45, 0.35), m=T('G_Bag', 'v2_fabric_grey', 0.3))]
simple('Lawn_Mower', P, 'tools', 'push mower, handle toward +Y')
P = [cyl(0.012, 1.3, (0, 0, 0.75), m=oak, seg=6), cube((0.3, 0.06, 0.12), (0, 0, 0.06), m=red, taper=(1, 0.5)), cube((0.32, 0.04, 0.03), (0, 0, 0.125), m=blk)]
simple('Broom', P, 'tools', 'push broom')
finish(PACK)
