import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from envkit import *
from v2lib import _obj, _xf
reset(); PACK = 'real_backyard'
grass = T('Y_Grass', 'v2_grass', 1.0); fence = T('Y_Fence', 'v2_fence', 1.0); cedar = T('Y_Cedar', 'v2_wood_cedar', 0.5); deck = T('Y_Deck', 'v2_deck', 1.2)
leaves = T('Y_Leaves', 'v2_leaves', 0.8); hedge = T('Y_Hedge', 'v2_hedge', 0.6); bark = T('Y_Bark', 'v2_bark', 0.5); conc = T('Y_Concrete', 'v2_concrete', 0.8)
blk = T('Y_Black', 'v2_plastic_black', 0.3); wht = T('Y_White', 'v2_plastic_white', 0.3); red = T('Y_Red', 'v2_plastic_red', 0.3); blue = T('Y_Blue', 'v2_plastic_blue', 0.3)
green = T('Y_Green', 'v2_plastic_green', 0.3); yellow = T('Y_Yellow', 'v2_plastic_yellow', 0.3); steel = T('Y_Steel', 'v2_steel_dark', 0.4); mulch = T('Y_Mulch', 'v2_mulch', 0.6)
shingle = T('Y_Shingle', 'v2_paint_grey', 0.6); canvas = T('Y_Canvas', 'v2_canvas_beige', 0.6); water = T('Y_Water', 'v2_water_blue', 0.5); siding = T('Y_Siding', 'v2_siding', 1.5)
simple('Lawn', [floor_slab(4, 4, grass, 0.05)], 'ground', '4 x 4 m lawn patch; top at z=0', origin=(0, 0, 0))
simple('Deck_Patio', [floor_slab(3, 2.4, deck, 0.06)] + [cube((3, 0.06, 0.12), (0, s * 1.2, -0.06), m=cedar) for s in (-1, 1)], 'ground', '3 x 2.4 m wood deck; top at z=0', origin=(0, 0, 0))
def fence_panel(w=2.0, h=1.8):
    P = [cube((w - 0.02, 0.02, h - 0.08), (0, 0, 0.04 + (h - 0.08) / 2), m=fence)]
    P += [cube((w, 0.04, 0.08), (0, 0.03, z), m=cedar) for z in (0.3, h - 0.3)]
    return P
simple('Fence_Panel', fence_panel(), 'fence', '2.0 m privacy fence panel, 1.8 m tall (snap panels every 2.1 m with Fence_Post between)')
simple('Fence_Post', [cube((0.1, 0.1, 1.95), (0, 0.02, 0.975), m=cedar), cube((0.12, 0.12, 0.04), (0, 0.02, 1.97), m=cedar, taper=(0.6, 0.6))], 'fence', '10 cm post, 1.99 m')
P = fence_panel(1.0, 1.8) + [cube((0.05, 0.03, 1.5), (0, 0.05, 0.9), rot=(0, R(-58), 0), m=cedar)] + [cyl(0.03, 0.02, (0.38, -0.02, 1.0), (R(90), 0, 0), steel, 8)]
simple('Fence_Gate', P, 'fence', '1.0 m gate with brace + latch')
P = [cube((0.9, 1.1, 0.06), (0, 0, 0.03), m=cedar)]
P += [cube((0.9, 0.04, 0.7), (0, s * 0.53, 0.41), m=cedar) for s in (-1, 1)]
P += [cube((0.04, 1.1, 0.7), (0.43, 0, 0.41), m=cedar)]
for s in (-1, 1):
    P.append(cube((0.04, 0.3, 0.7), (-0.43, s * 0.4, 0.41), m=cedar))
P.append(cube((0.04, 0.5, 0.2), (-0.43, 0, 0.66), m=cedar))
P += [poly([(-0.47, -0.58, 0.76), (0.47, -0.58, 0.76), (0.47, 0, 1.1), (-0.47, 0, 1.1)], [(0, 1, 2, 3)], shingle, solidify=0.03),
      poly([(-0.47, 0.58, 0.76), (-0.47, 0, 1.1), (0.47, 0, 1.1), (0.47, 0.58, 0.76)], [(0, 1, 2, 3)], shingle, solidify=0.03)]
P += [poly([(-0.45, -0.55, 0.76), (-0.45, 0.55, 0.76), (-0.45, 0, 1.08)], [(0, 1, 2)], cedar, solidify=0.03), poly([(0.45, -0.55, 0.76), (0.45, 0, 1.08), (0.45, 0.55, 0.76)], [(0, 1, 2)], cedar, solidify=0.03)]
dh = join(P, 'Dog_House'); dh.rotation_euler = (0, 0, R(90)); bpy.context.view_layer.update()
dh.data.transform(dh.rotation_euler.to_matrix().to_4x4()); dh.rotation_euler = (0, 0, 0); register('Dog_House', dh, 'pet', 'wooden dog house, door faces -Y (fits Dog_Golden)')
P = [lathe([(0, 0.55), (0.24, 0.6), (0.29, 0.72), (0.29, 0.75), (0, 0.75)], blk, 16), lathe([(0, 0.75), (0.29, 0.75), (0.27, 0.86), (0.15, 0.94), (0, 0.96)], blk, 16)]
for a in range(3):
    ang = a * 2 * math.pi / 3; P.append(seg((math.cos(ang) * 0.2, math.sin(ang) * 0.2, 0.62), (math.cos(ang) * 0.3, math.sin(ang) * 0.3, 0.0), 0.012, m=steel, sides=6))
P += [cyl(0.02, 0.03, (0, 0, 0.975), m=steel, seg=8), seg((-0.3, 0, 0.74), (-0.36, 0, 0.74), 0.012, m=blk, sides=6)] + wheel(0.07, 0.03, blk, steel, (0.25, 0.15, 0.07), axis='x')
simple('BBQ_Grill', P, 'outdoor', 'kettle charcoal grill, 0.98 m')
P = [cyl(0.5, 0.025, (0, 0, 0.72), m=T('Y_Glass', 'v2_plastic_grey', 0.3), seg=16), cyl(0.012, 2.3, (0, 0, 1.15), m=steel, seg=6), cyl(0.06, 0.02, (0, 0, 0.01), m=steel, seg=10)]
P += [lathe([(0, 2.3), (1.3, 1.95), (1.3, 1.93), (0, 2.25)], canvas, 8), cone_ := cyl(0.03, 0.06, (0, 0, 2.32), m=steel, seg=6)]
for a in range(4):
    ang = a * math.pi / 2 + 0.4; P.append(seg((math.cos(ang) * 0.45, math.sin(ang) * 0.45, 0.71), (math.cos(ang) * 0.42, math.sin(ang) * 0.42, 0.0), 0.012, m=steel, sides=6))
simple('Patio_Table_Umbrella', P, 'outdoor', 'round patio table (1 m) + 2.6 m umbrella')
P = [cube((0.5, 0.48, 0.04), (0, 0, 0.42), m=canvas, bevel=0.01), cube((0.5, 0.04, 0.5), (0, 0.23, 0.7), rot=(R(-12), 0, 0), m=canvas, bevel=0.01)]
for sx in (-1, 1):
    P += [seg((sx * 0.24, -0.22, 0), (sx * 0.24, -0.2, 0.62), 0.012, m=steel, sides=6), seg((sx * 0.24, 0.22, 0), (sx * 0.24, 0.26, 0.95), 0.012, m=steel, sides=6),
          seg((sx * 0.24, -0.22, 0.6), (sx * 0.24, 0.24, 0.6), 0.012, m=steel, sides=6)]
simple('Patio_Chair', P, 'outdoor', 'patio armchair, seat 0.44 m')
simple('Tree', tree(4.5, bark, leaves, 3), 'nature', '4.5 m deciduous tree')
simple('Bush', bush(0.6, hedge, 5), 'nature', '~1.1 m bush')
P = [cube((1.6, 0.6, 0.12), (0, 0, 0.06), m=mulch)] + [cube((1.64, 0.04, 0.16), (0, s * 0.31, 0.08), m=cedar) for s in (-1, 1)] + [cube((0.04, 0.66, 0.16), (s * 0.8, 0, 0.08), m=cedar) for s in (-1, 1)]
rr = random.Random(9)
for i in range(9):
    x = -0.65 + i * 0.16 + rr.uniform(-0.03, 0.03); y = rr.uniform(-0.15, 0.15); hgt = rr.uniform(0.25, 0.4)
    P.append(seg((x, y, 0.12), (x, y, 0.12 + hgt), 0.006, m=green, sides=4))
    P.append(ico(0.045, (x, y, 0.12 + hgt), mat('Flower%d' % (i % 3), [(0.85, 0.2, 0.3), (0.95, 0.75, 0.15), (0.65, 0.4, 0.85)][i % 3]), 1, scale=(1, 1, 0.6)))
    P.append(ico(0.06, (x, y, 0.16), leaves, 1, scale=(1, 1, 0.6)))
simple('Flower_Bed', P, 'nature', '1.6 m raised flower bed')
P = [cube((0.4, 0.3, 0.03), (0, 0, 0.015), m=green), cyl(0.2, 0.2, (0, 0, 0.3), (0, R(90), 0), green, 14)]
for s in (-1, 1): P.append(cube((0.02, 0.3, 0.3), (s * 0.12, 0, 0.18), m=green, taper=(1, 0.3)))
P += [torus(0.235, 0.022, (x, 0, 0.3), (0, R(90), 0), T('Y_Hose', 'v2_plastic_yellow', 0.2), 16, 5) for x in (-0.075, -0.03, 0.015, 0.06)]
simple('Hose_Reel', P, 'outdoor', 'garden hose reel')
P = [lathe([(0, 0), (0.8, 0), (0.8, 0.25), (0.72, 0.25), (0.72, 0.01), (0, 0.01)], blue, 20), torus(0.76, 0.06, (0, 0, 0.25), m=blue, seg=20, rseg=6), cyl(0.72, 0.004, (0, 0, 0.18), m=water, seg=20)]
simple('Kiddie_Pool', P, 'outdoor', '1.6 m inflatable kiddie pool with water')
simple('Ball', [ico(0.11, (0, 0, 0.11), red, 2)], 'toy', '22 cm play ball')
simple('Tennis_Ball', [ico(0.033, (0, 0, 0.033), mat('TennisBall', (0.8, 0.9, 0.2)), 2)], 'toy', 'tennis ball (dog fetch)')
simple('Frisbee', [lathe([(0, 0.015), (0.12, 0.012), (0.135, 0.0), (0.13, 0.0), (0.115, 0.01), (0.0, 0.012)], yellow, 16)], 'toy', 'frisbee')
P = []
rr = random.Random(5)
for i in range(5):
    P.append(cyl(rr.uniform(0.2, 0.24), 0.04, (rr.uniform(-0.06, 0.06), i * 0.55, 0.02), m=conc, seg=9))
simple('Stepping_Stones', P, 'ground', '5 stepping stones along +Y (2.2 m)')
P = [cube((2.0, 1.6, 2.0), (0, 0, 1.0), m=siding), cube((0.9, 0.02, 1.8), (0, -0.81, 0.9), m=cedar)]
P += [poly([(-1.1, -0.9, 2.0), (1.1, -0.9, 2.0), (1.1, 0, 2.5), (-1.1, 0, 2.5)], [(0, 1, 2, 3)], shingle, solidify=0.05), poly([(-1.1, 0.9, 2.0), (-1.1, 0, 2.5), (1.1, 0, 2.5), (1.1, 0.9, 2.0)], [(0, 1, 2, 3)], shingle, solidify=0.05)]
P += [poly([(-1.0, -0.8, 2.0), (-1.0, 0.8, 2.0), (-1.0, 0, 2.45)], [(0, 1, 2)], siding, solidify=0.02), poly([(1.0, -0.8, 2.0), (1.0, 0, 2.45), (1.0, 0.8, 2.0)], [(0, 1, 2)], siding, solidify=0.02)]
P += [cyl(0.02, 0.03, (0.35, -0.83, 0.95), (R(90), 0, 0), steel, 8)]
simple('Garden_Shed', P, 'outdoor', '2 x 1.6 m shed, door faces -Y')
P = [lathe([(0, 0), (0.1, 0), (0.12, 0.07), (0.115, 0.072), (0.09, 0.012), (0, 0.012)], steel, 14), cyl(0.09, 0.004, (0, 0, 0.05), m=water, seg=14)]
simple('Dog_Water_Bowl', P, 'pet', 'steel water bowl')
P = [cube((0.3, 0.2, 0.42), (0, 0, 0.21), m=T('DogFood', 'v2_label_dogfood', 1))]
me = P[0].data; ul = me.uv_layers.active.data
for p in me.polygons:
    for li in p.loop_indices:
        c = me.vertices[me.loops[li].vertex_index].co; ul[li].uv = ((c.x + 0.15) / 0.3, c.z / 0.42) if abs(p.normal.y) > 0.5 else ((c.y + 0.1) / 0.2 * 0.3, c.z / 0.42)
simple('Dog_Food_Bag', P, 'pet', 'dog food bag')
P = [cube((0.6, 0.02, 0.05), (0, 0, 0.42), m=cedar)]
for sx in (-1, 1): P += [seg((sx * 0.28, -0.2, 0), (sx * 0.28, 0.2, 0.45), 0.012, m=steel, sides=6), seg((sx * 0.28, 0.2, 0), (sx * 0.28, -0.2, 0.45), 0.012, m=steel, sides=6)]
P += [poly([(-0.27, -0.2, 0.43), (0.27, -0.2, 0.43), (0.27, 0.15, 0.3), (-0.27, 0.15, 0.3)], [(0, 1, 2, 3)], T('Y_Stripe', 'v2_tee_stripe', 0.4), solidify=0.005),
      poly([(-0.27, 0.15, 0.3), (0.27, 0.15, 0.3), (0.27, 0.3, 0.85), (-0.27, 0.3, 0.85)], [(0, 1, 2, 3)], T('Y_Stripe', 'v2_tee_stripe', 0.4), solidify=0.005)]
simple('Lawn_Chair', P, 'outdoor', 'folding striped lawn chair')
finish(PACK)
