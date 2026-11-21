import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from envkit import *
from v2lib import _obj, _xf
reset(); PACK = 'real_kitchen'
tile = T('K_FloorTile', 'v2_tile_checker_floor', 1.2); sub = T('K_Subway', 'v2_subway', 0.6); paint = T('K_Paint', 'v2_paint_cream', 2)
cab = T('K_CabWhite', 'v2_paint_white', 0.8); top = T('K_Granite', 'v2_counter_granite', 0.8); steel = T('K_Steel', 'v2_steel', 0.4)
steeld = T('K_SteelDark', 'v2_steel_dark', 0.4); blk = T('K_Black', 'v2_plastic_black', 0.3); wht = T('K_White', 'v2_plastic_white', 0.3)
cer = T('K_Ceramic', 'v2_ceramic', 0.2); oak = T('K_Oak', 'v2_wood_oak', 0.6); walnut = T('K_Walnut', 'v2_wood_walnut', 0.6); trim = T('K_Trim', 'v2_paint_white', 1)
glass = glass_mat('K_Glass'); red = T('K_Red', 'v2_plastic_red', 0.3); chrome = T('K_Chrome', 'v2_chrome', 0.2)
simple('Kitchen_Floor', [floor_slab(3, 3, tile)], 'structure', '3x3 m tiled floor; top at z=0', origin=(0, 0, 0))
simple('Kitchen_Wall', wall(3, 2.6, paint, band=(1.45, sub), base_m=trim), 'structure', '3 m wall, subway tile to 1.45 m (backsplash), faces -Y')
P = wall(3, 2.6, paint, hole=(-0.6, 0.6, 1.05, 2.1), band=(1.45, sub), base_m=trim) + window_frame(-0.6, 0.6, 1.05, 2.1, 0.1, trim, glass, trim)
simple('Kitchen_Wall_Window', P, 'structure', '3 m wall with 1.2 x 1.05 m window above the counter line')
simple('Counter_Base', cabinet(0.6, 0.6, 0.91, cab, cab, steel, top, drawer=True, doors=1), 'furniture', '0.6 m base cabinet + granite top, 0.91 m high')
simple('Counter_Base_Wide', cabinet(1.2, 0.6, 0.91, cab, cab, steel, top, drawer=True, doors=2), 'furniture', '1.2 m base cabinet + granite top')
# sink counter: granite with basin hole approximated by inset steel basin + faucet
P = cabinet(1.2, 0.6, 0.91, cab, cab, steel, None, doors=2)
P += [cube((1.2, 0.62, 0.03), (0, -0.01, 0.895), m=top, bevel=0.004)]
P += [cube((0.62, 0.42, 0.004), (0, -0.02, 0.9115), m=steeld)]                               # basin rim/opening (dark steel reads as a recess)
P += [cube((0.56, 0.36, 0.002), (0, -0.02, 0.9135), m=mat('SinkShadow', (0.06, 0.06, 0.065)))]
fau = Vector((0, 0.22, 0.91))
P += [cyl(0.025, 0.04, fau + Vector((0, 0, 0.02)), m=chrome, seg=10), seg(fau + Vector((0, 0, 0.04)), fau + Vector((0, 0, 0.3)), 0.012, m=chrome, sides=8),
      seg(fau + Vector((0, 0, 0.3)), fau + Vector((0, -0.2, 0.3)), 0.012, m=chrome, sides=8), seg(fau + Vector((0, -0.2, 0.3)), fau + Vector((0, -0.2, 0.25)), 0.011, m=chrome, sides=8),
      seg(fau + Vector((0.06, 0, 0.06)), fau + Vector((0.06, -0.06, 0.08)), 0.006, m=chrome, sides=6)]
simple('Counter_Sink', P, 'furniture', '1.2 m sink counter with basin + gooseneck faucet')
P = [cube((0.8, 0.34, 0.72), (0, 0, 0.36), m=cab)]
for i in (-1, 1):
    P.append(cube((0.392, 0.018, 0.71), (i * 0.2, -0.179, 0.36), m=cab, bevel=0.003)); P += handle((i * 0.05, -0.198, 0.08), 0.1, steel, vertical=True)
simple('Upper_Cabinet', P, 'furniture', '0.8 m wall cabinet (mount bottom at ~1.45 m)')
P = [cube((0.76, 0.64, 0.9), (0, 0, 0.45), m=wht, bevel=0.006), cube((0.76, 0.66, 0.02), (0, -0.01, 0.91), m=blk, bevel=0.004)]
for x, y, r in ((-0.19, -0.15, 0.09), (0.19, -0.15, 0.07), (-0.19, 0.15, 0.07), (0.19, 0.15, 0.09)):
    P += [cyl(r, 0.012, (x, y, 0.926), m=steeld, seg=12), torus(r * 0.75, 0.006, (x, y, 0.934), m=blk, seg=12, rseg=4)]
P += [cube((0.66, 0.02, 0.5), (0, -0.33, 0.42), m=blk, bevel=0.004), cube((0.5, 0.004, 0.3), (0, -0.341, 0.44), m=glass_mat('OvenGlass', (0.1, 0.1, 0.12), 0.8))]
P += handle((0, -0.36, 0.71), 0.56, steel)
P += [cube((0.76, 0.08, 0.14), (0, 0.29, 0.99), m=wht, bevel=0.005)]
for i in range(4): P.append(cyl(0.02, 0.02, (-0.25 + i * 0.167, 0.24, 1.0), (R(90), 0, 0), blk, 10))
P += [cube((0.12, 0.004, 0.04), (0, 0.249, 1.0), m=emit_mat('StoveClock', (0.2, 0.8, 1.0), 1.5))]
simple('Stove', P, 'appliance', '30" range: 4 burners, oven with window, back panel w/ knobs + clock')
P = [cube((0.8, 0.74, 1.78), (0, 0, 0.89), m=steel, bevel=0.012), cube((0.79, 0.004, 0.006), (0, -0.372, 1.12), m=steeld)]
P += handle((0.33, -0.4, 1.45), 0.5, steeld, vertical=True) + handle((0.33, -0.4, 0.75), 0.5, steeld, vertical=True)
P += [cube((0.14, 0.006, 0.24), (-0.22, -0.373, 1.35), m=steeld, bevel=0.004), cube((0.8, 0.7, 0.06), (0, 0.02, 0.03), m=blk)]
simple('Fridge', P, 'appliance', 'stainless 2-door fridge 0.8 x 0.74 x 1.78 m')
P = [cube((0.5, 0.36, 0.3), (0, 0, 0.15), m=steel, bevel=0.01), cube((0.34, 0.004, 0.22), (-0.06, -0.181, 0.15), m=glass_mat('MicroGlass', (0.08, 0.08, 0.09), 0.85)),
     cube((0.1, 0.004, 0.24), (0.18, -0.181, 0.15), m=blk), cube((0.06, 0.004, 0.02), (0.18, -0.184, 0.24), m=emit_mat('MicroClock', (0.3, 1, 0.5), 1.2))]
simple('Microwave', P, 'appliance', 'countertop microwave 0.5 m')
P = [cube((1.2, 0.8, 0.04), (0, 0, 0.74), m=oak, bevel=0.008), cube((1.06, 0.66, 0.08), (0, 0, 0.68), m=oak)] + leg4(1.2, 0.8, 0.64, 0.028, oak, 0.07, sides=8, taper=0.8)
simple('Kitchen_Table', P, 'furniture', '1.2 x 0.8 m table, 0.76 m high')
def chair():
    P = [cube((0.44, 0.42, 0.04), (0, 0, 0.45), m=oak, bevel=0.006)] + leg4(0.44, 0.42, 0.43, 0.018, oak, 0.035, sides=6)
    for x in (-0.185, 0.185): P.append(cube((0.03, 0.03, 0.46), (x, 0.185, 0.69), m=oak, bevel=0.004))
    P += [cube((0.4, 0.025, 0.1), (0, 0.185, 0.86), m=oak, bevel=0.006), cube((0.4, 0.02, 0.05), (0, 0.185, 0.66), m=oak, bevel=0.004)]
    return P
simple('Kitchen_Chair', chair(), 'furniture', 'wood chair, seat 0.47 m (fits Kitchen_Table)')
simple('Plate', [lathe([(0, 0), (0.07, 0), (0.09, 0.008), (0.13, 0.02), (0.128, 0.022), (0.088, 0.011), (0.0, 0.009)], cer, 20)], 'tableware', '26 cm dinner plate')
simple('Bowl', [lathe([(0, 0), (0.04, 0), (0.07, 0.03), (0.08, 0.06), (0.075, 0.062), (0.066, 0.032), (0.035, 0.008), (0, 0.008)], cer, 16)], 'tableware', '16 cm bowl')
mug = [lathe([(0, 0), (0.04, 0), (0.042, 0.095), (0.038, 0.095), (0.036, 0.008), (0, 0.008)], red, 14), torus(0.026, 0.006, (0.05, 0, 0.05), (R(90), 0, 0), red, 10, 5, arc=math.pi, scale=(1, 1, 1.2))]
mug[1].data.transform(Matrix.Rotation(R(-90), 4, 'Y')); mug[1].data.transform(Matrix.Translation((0.05, 0, 0.05)) @ Matrix.Translation((-0.05, 0, -0.05)))
simple('Mug', mug, 'tableware', '9.5 cm mug')
simple('Glass_Cup', [lathe([(0, 0), (0.032, 0), (0.037, 0.12), (0.034, 0.12), (0.03, 0.006), (0, 0.006)], glass_mat('CupGlass', (0.8, 0.88, 0.9), 0.35), 14)], 'tableware', '12 cm drinking glass')
P = [lathe([(0, 0), (0.1, 0), (0.12, 0.045), (0.115, 0.045), (0.095, 0.006), (0, 0.006)], blk, 16), seg((0.115, 0, 0.035), (0.33, 0, 0.05), 0.012, m=blk, sides=6)]
simple('Frying_Pan', P, 'cookware', '24 cm frying pan')
P = [lathe([(0, 0), (0.1, 0), (0.105, 0.16), (0.1, 0.16), (0.095, 0.006), (0, 0.006)], steel, 16), lathe([(0, 0.16), (0.108, 0.16), (0.1, 0.175), (0.02, 0.18), (0.0, 0.2)], steel, 16)]
for s in (-1, 1): P.append(cube((0.04, 0.02, 0.012), (s * 0.12, 0, 0.13), m=blk))
simple('Pot', P, 'cookware', 'stock pot with lid')
P = [lathe([(0, 0), (0.08, 0), (0.09, 0.08), (0.07, 0.17), (0.04, 0.19), (0.0, 0.2)], steel, 14), seg((0.06, 0, 0.13), (0.15, 0, 0.17), 0.012, 0.007, m=steel, sides=6)]
P.append(torus(0.06, 0.009, (-0.02, 0, 0.2), (R(90), 0, 0), blk, 12, 4, arc=math.pi))
simple('Kettle', P, 'appliance', 'stovetop kettle')
P = [cube((0.27, 0.16, 0.18), (0, 0, 0.09), m=steel, bevel=0.03, bseg=2)]
for x in (-0.045, 0.045): P.append(cube((0.03, 0.12, 0.004), (x, 0, 0.181), m=mat('ToasterSlot', (0.04, 0.04, 0.04))))
P.append(cube((0.02, 0.03, 0.02), (0.14, 0, 0.12), m=blk))
simple('Toaster', P, 'appliance', '2-slot toaster')
simple('Cutting_Board', [cube((0.4, 0.26, 0.02), (0, 0, 0.01), m=oak, bevel=0.006), cyl(0.015, 0.022, (0.17, 0, 0.011), m=mat('Hole', (0.05, 0.04, 0.03)), seg=8)], 'cookware', 'wood cutting board')
fb = [lathe([(0, 0), (0.07, 0), (0.13, 0.06), (0.14, 0.09), (0.135, 0.092), (0.12, 0.062), (0.06, 0.01), (0, 0.01)], walnut, 16)]
for i, (x, y, z) in enumerate(((-0.04, 0.02, 0.06), (0.05, -0.03, 0.06), (0.0, 0.05, 0.06), (0.02, -0.0, 0.12))):
    fb.append(ball(0.038, (x, y, z), mat('Apple' + str(i % 2), (0.6, 0.08, 0.06) if i % 2 == 0 else (0.45, 0.6, 0.12)), 10, 7, scale=(1, 1, 0.92)))
ban = tube([Vector((-0.08, -0.06, 0.1)), Vector((-0.02, -0.08, 0.13)), Vector((0.05, -0.06, 0.14)), Vector((0.1, -0.02, 0.15))], [0.016, 0.02, 0.019, 0.008],
           [mat('Banana', (0.85, 0.72, 0.2))], sides=6, cap=('dome', 'dome'))
fb.append(ban)
simple('Fruit_Bowl', fb, 'food', 'wood bowl with apples + banana')
P = [cube((0.2, 0.07, 0.3), (0, 0, 0.15), m=T('Cereal', 'v2_label_cereal', 1))]; P[0].data.uv_layers.active  # front label via box uv
for p in P[0].data.polygons: pass
cb = P[0]; 
me = cb.data; ul = me.uv_layers.active.data
for p in me.polygons:
    for li in p.loop_indices:
        c = me.vertices[me.loops[li].vertex_index].co
        ul[li].uv = ((c.x + 0.1) / 0.2, c.z / 0.3) if abs(p.normal.y) > 0.5 else ((c.y + 0.035) / 0.07 * 0.2, c.z / 0.3)
simple('Cereal_Box', P, 'food', 'cereal box with label')
mj = lathe([(0, 0), (0.07, 0), (0.075, 0.02), (0.075, 0.2), (0.05, 0.25), (0.022, 0.26), (0.022, 0.29), (0, 0.29)], T('Milk', 'v2_label_milk', 1), 12, close_top=True)
me = mj.data; ul = me.uv_layers.active.data
for p in me.polygons:
    for li in p.loop_indices:
        c = me.vertices[me.loops[li].vertex_index].co; ul[li].uv = ((math.atan2(c.y, c.x) / (2 * math.pi)) % 1, c.z / 0.29)
simple('Milk_Jug', [mj, cyl(0.024, 0.02, (0, 0, 0.3), m=T('Cap', 'v2_plastic_blue', 0.1), seg=10)], 'food', '1 gal milk jug')
P = [lathe([(0, 0), (0.07, 0), (0.08, 0.045), (0.074, 0.048), (0.06, 0.012), (0, 0.012)], steel, 16)]
rr = random.Random(4)
for i in range(18):
    a = rr.uniform(0, 6.28); d = rr.uniform(0, 0.045)
    P.append(ico(0.008, (math.cos(a) * d, math.sin(a) * d, 0.02 + rr.uniform(0, 0.01)), mat('Kibble', (0.42, 0.26, 0.14)), 1))
simple('Cat_Food_Bowl', P, 'pet', 'steel pet bowl with kibble')
P = [lathe([(0, 0), (0.15, 0), (0.16, 0.6), (0, 0.6)], steel, 14, close_top=False), lathe([(0.0, 0.6), (0.165, 0.6), (0.165, 0.62), (0.1, 0.64), (0, 0.645)], steel, 14)]
P.append(cube((0.12, 0.05, 0.02), (0, -0.16, 0.02), m=blk))
simple('Trash_Can', P, 'appliance', 'pedal trash can 0.65 m')
P = [cyl(0.07, 0.012, (0, 0, 0.006), m=walnut, seg=12), cyl(0.008, 0.3, (0, 0, 0.16), m=walnut, seg=6), cyl(0.055, 0.26, (0, 0, 0.15), m=T('Towel', 'v2_paper', 0.3), seg=12)]
simple('Paper_Towel_Holder', P, 'kitchen', 'paper towel roll on stand')
P = [cube((0.12, 0.16, 0.22), (0, 0, 0.11), rot=(R(-15), 0, 0), m=walnut, bevel=0.01)]
for i, x in enumerate((-0.03, 0, 0.03)): P.append(cube((0.016, 0.03, 0.08), (x, 0.03, 0.25), rot=(R(-15), 0, 0), m=blk))
simple('Knife_Block', P, 'kitchen', 'knife block')
items = default_items()
finish(PACK, items)
