import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from envkit import *
from v2lib import _obj, _xf
reset(); PACK = 'real_bathroom'
ft = T('B_FloorTile', 'v2_tile_slate', 0.9); wt = T('B_WallTile', 'v2_tile_white', 0.6); paint = T('B_Paint', 'v2_paint_sage', 2)
cer = T('B_Ceramic', 'v2_ceramic', 0.3); chrome = T('B_Chrome', 'v2_chrome', 0.2); wood = T('B_Vanity', 'v2_wood_walnut', 0.6); trim = T('B_Trim', 'v2_paint_white', 1)
top = T('B_Counter', 'v2_counter_granite', 0.8); towel = T('B_Towel', 'v2_towel_teal', 0.3); towelw = T('B_TowelW', 'v2_towel_white', 0.3)
mirror = mat('B_Mirror', (0.55, 0.6, 0.62), 0.8); wht = T('B_White', 'v2_plastic_white', 0.3); blk = T('B_Black', 'v2_plastic_black', 0.3)
simple('Bath_Floor', [floor_slab(2.4, 2.4, ft)], 'structure', '2.4 x 2.4 m slate tile floor; top at z=0', origin=(0, 0, 0))
simple('Bath_Wall', wall(2.4, 2.5, paint, band=(1.2, wt), base_m=None), 'structure', '2.4 m wall, white tile to 1.2 m')
simple('Bath_Wall_Door', wall(2.4, 2.5, paint, hole=(-0.45, 0.4, 0, 2.05), band=(1.2, wt)) +
       [cube((0.05, 0.12, 2.1), (x, 0, 1.05), m=trim) for x in (-0.47, 0.42)] + [cube((0.94, 0.12, 0.05), (-0.025, 0, 2.075), m=trim)], 'structure', 'wall with 0.85 m door opening')
# toilet
P = [lathe([(0, 0), (0.13, 0), (0.12, 0.12), (0.17, 0.3), (0.19, 0.38), (0.0, 0.38)], cer, 16, scale=(1, 1.25, 1), loc=(0, -0.05, 0))]
P += [lathe([(0.0, 0.38), (0.19, 0.38), (0.19, 0.4), (0.0, 0.4)], wht, 16, scale=(1, 1.25, 1), loc=(0, -0.05, 0.002))]
P += [cube((0.4, 0.18, 0.36), (0, 0.24, 0.58), m=cer, bevel=0.02, bseg=2), cube((0.42, 0.2, 0.03), (0, 0.24, 0.775), m=cer, bevel=0.008), cube((0.05, 0.02, 0.015), (-0.14, 0.14, 0.72), m=chrome)]
P += [cube((0.3, 0.12, 0.1), (0, 0.12, 0.36), m=cer)]
simple('Toilet', P, 'fixture', 'toilet, seat 0.4 m')
P = cabinet(0.8, 0.5, 0.82, wood, wood, chrome, None, doors=2)
P += [cube((0.82, 0.52, 0.03), (0, -0.01, 0.835), m=top, bevel=0.004), cube((0.42, 0.32, 0.004), (0, -0.02, 0.8515), m=cer), cube((0.36, 0.26, 0.002), (0, -0.02, 0.8535), m=mat('BasinShade', (0.55, 0.56, 0.56)))]
fz = Vector((0, 0.17, 0.85)); P += [cyl(0.02, 0.03, fz + Vector((0, 0, 0.015)), m=chrome, seg=8), seg(fz + Vector((0, 0, 0.03)), fz + Vector((0, 0, 0.14)), 0.01, m=chrome), seg(fz + Vector((0, 0, 0.14)), fz + Vector((0, -0.1, 0.13)), 0.01, m=chrome)]
simple('Vanity_Sink', P, 'fixture', '0.8 m vanity with basin + faucet')
P = [cube((0.6, 0.12, 0.75), (0, 0, 0.375), m=trim, bevel=0.01), cube((0.54, 0.004, 0.69), (0, -0.061, 0.375), m=mirror)]
simple('Mirror_Cabinet', P, 'fixture', 'mirror medicine cabinet (hang bottom ~1.1 m)')
P = [cube((1.6, 0.75, 0.55), (0, 0, 0.275), m=cer, bevel=0.03, bseg=2), cube((1.44, 0.6, 0.004), (0, 0, 0.552), m=mat('TubInside', (0.78, 0.8, 0.8))),
     cube((1.4, 0.56, 0.003), (0, 0, 0.555), m=T('B_Water', 'v2_water_blue', 0.4))]
P += [seg((-0.7, 0.3, 0.55), (-0.7, 0.3, 0.75), 0.012, m=chrome), seg((-0.7, 0.3, 0.75), (-0.62, 0.3, 0.75), 0.012, m=chrome)]
simple('Bathtub', P, 'fixture', '1.6 m tub with water surface')
P = [seg((-0.8, 0, 2.0), (0.8, 0, 2.0), 0.012, m=chrome)]
rr = random.Random(2); pts = []
for i in range(17):
    x = -0.75 + i * 0.07; y = 0.035 * math.sin(i * 1.6)
    pts.append((x, y))
bm = bmesh.new(); top_ = [bm.verts.new((x, y, 1.98)) for x, y in pts]; bot = [bm.verts.new((x, y, 0.62)) for x, y in pts]
for i in range(len(pts) - 1): bm.faces.new((bot[i], bot[i + 1], top_[i + 1], top_[i]))
bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=0.004)
P.append(_obj(bm, T('B_Curtain', 'v2_shower_curtain', 0.8), False, None, uv='front'))
for x, y in pts[::2]: P.append(torus(0.018, 0.003, (x, 0, 1.99), (R(90), 0, 0), chrome, 8, 4))
simple('Shower_Curtain', P, 'fixture', 'rod + wavy curtain, 1.6 m wide (pairs with Bathtub)')
P = [seg((-0.3, 0, 1.2), (0.3, 0, 1.2), 0.01, m=chrome)] + [seg((x, 0, 1.2), (x, 0.05, 1.2), 0.008, m=chrome) for x in (-0.3, 0.3)]
bm = bmesh.new(); ring = []
for i, (y, z) in enumerate(((-0.004, 1.21), (-0.015, 1.2), (-0.016, 0.85), (-0.012, 0.8), (0.012, 0.8), (0.016, 0.85), (0.015, 1.2), (0.004, 1.21))):
    pass
P.append(cube((0.42, 0.03, 0.42), (0, -0.0, 1.0), m=towel, bevel=0.008))
simple('Towel_Rack', P, 'fixture', 'towel bar with teal towel (bar at 1.2 m)')
P = [seg((0, 0.05, 0), (0, 0.0, 0), 0.01, m=chrome), seg((-0.07, 0, 0), (0.07, 0, 0), 0.006, m=chrome), cyl(0.055, 0.1, (0, -0.0, 0), (0, R(90), 0), towelw, 14), cyl(0.02, 0.102, (0, 0, 0), (0, R(90), 0), mat('Tube', (0.6, 0.45, 0.3)), 8)]
for p in P: p.data.transform(Matrix.Translation((0, 0, 0.06)))
simple('Toilet_Paper', P, 'fixture', 'toilet paper roll on holder (mount ~0.65 m)')
simple('Bath_Mat', [cube((0.8, 0.5, 0.012), (0, 0, 0.006), m=T('B_Mat', 'v2_bathmat', 0.4), bevel=0.005)], 'decor', 'bath mat')
P = [lathe([(0, 0), (0.18, 0), (0.22, 0.45), (0.215, 0.45), (0.175, 0.008), (0, 0.008)], T('B_Wicker', 'v2_canvas_beige', 0.2), 14)]
for i in range(4): P.append(ico(0.08, (0.05 * math.cos(i * 1.7), 0.05 * math.sin(i * 1.7), 0.42 + i * 0.015), [towelw, towel, T('B_Shirt', 'v2_fabric_blue', 0.3)][i % 3], 1, scale=(1.2, 1, 0.5)))
simple('Laundry_Basket', P, 'decor', 'laundry basket with clothes')
P = [lathe([(0, 0), (0.035, 0), (0.038, 0.1), (0.034, 0.1), (0.032, 0.005), (0, 0.005)], T('B_CupBlue', 'v2_plastic_blue', 0.2), 12)]
for i, (dx, c) in enumerate(((-0.01, 'v2_plastic_green'), (0.012, 'v2_plastic_red'))):
    P += [seg((dx, 0, 0.02), (dx * 2.5, 0.01, 0.17), 0.004, m=T('B_TB' + str(i), c, 0.1), sides=5), cube((0.008, 0.01, 0.025), (dx * 2.5, 0.006, 0.175), m=towelw)]
simple('Toothbrush_Cup', P, 'decor', 'cup with two toothbrushes')
sb = lathe([(0, 0), (0.04, 0), (0.04, 0.14), (0.02, 0.16), (0, 0.16)], T('B_Soap', 'v2_label_soap', 1), 12, close_top=True)
me = sb.data; ul = me.uv_layers.active.data
for p in me.polygons:
    for li in p.loop_indices:
        c = me.vertices[me.loops[li].vertex_index].co; ul[li].uv = ((math.atan2(c.y, c.x) / (2 * math.pi)) % 1, c.z / 0.16)
simple('Soap_Bottle', [sb, cyl(0.012, 0.03, (0, 0, 0.175), m=wht, seg=8), seg((0, 0, 0.185), (0, -0.04, 0.185), 0.005, m=wht, sides=5)], 'decor', 'pump soap bottle')
duck = [ball(0.045, (0, 0, 0.04), mat('Duck', (0.95, 0.78, 0.1)), 12, 8, (1, 1.25, 0.85)), ball(0.03, (0, -0.04, 0.09), mat('Duck', (0.95, 0.78, 0.1)), 10, 7),
        cube((0.03, 0.025, 0.01), (0, -0.072, 0.085), m=mat('Beak', (0.95, 0.45, 0.1)), taper=(0.6, 0.6))]
for s in (1, -1): duck.append(ball(0.005, (s * 0.016, -0.064, 0.1), blk, 6, 4))
simple('Rubber_Duck', duck, 'decor', 'rubber duck')
simple('Plunger', [lathe([(0, 0), (0.07, 0), (0.06, 0.05), (0.02, 0.07), (0, 0.07)], T('B_Rubber', 'v2_plastic_red', 0.2), 12), cyl(0.012, 0.45, (0, 0, 0.29), m=T('B_Handle', 'v2_wood_oak', 0.3), seg=6)], 'decor', 'plunger')
simple('Bath_Scale', [cube((0.3, 0.3, 0.04), (0, 0, 0.02), m=wht, bevel=0.01), cube((0.08, 0.004, 0.03), (0, -0.152, 0.02), m=emit_mat('ScaleLCD', (0.4, 0.9, 1), 0.8))], 'decor', 'bathroom scale')
P = [cube((0.6, 0.25, 0.02), (0, 0, z), m=wood, bevel=0.003) for z in (0.01, 0.4, 0.8)] + [cube((0.02, 0.25, 0.82), (x, 0, 0.41), m=wood) for x in (-0.29, 0.29)]
for i in range(3): P.append(cube((0.16, 0.2, 0.09), (-0.18 + i * 0.18, 0, 0.065), m=[towelw, towel, towelw][i], bevel=0.02))
simple('Towel_Shelf', P, 'furniture', 'open shelf with folded towels')
finish(PACK)
