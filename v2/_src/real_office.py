import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from envkit import *
from v2lib import _obj, _xf
reset(); PACK = 'real_office'
carpet = T('O_Carpet', 'v2_carpet_grey', 1.0); paint = T('O_Paint', 'v2_paint_white', 2); oak = T('O_Oak', 'v2_wood_oak', 0.8); walnut = T('O_Walnut', 'v2_wood_walnut', 0.8)
blk = T('O_Black', 'v2_plastic_black', 0.3); grey = T('O_Grey', 'v2_plastic_grey', 0.3); alu = T('O_Alu', 'v2_steel', 0.4); steeld = T('O_SteelDark', 'v2_steel_dark', 0.4)
fabric = T('O_Fabric', 'v2_fabric_blue', 0.4); fgrey = T('O_FabricGrey', 'v2_fabric_grey', 0.4); paper = T('O_Paper', 'v2_paper', 0.3); wht = T('O_White', 'v2_plastic_white', 0.3)
trim = T('O_Trim', 'v2_paint_grey', 1); glass = glass_mat('O_Glass'); terr = T('O_Terracotta', 'v2_terracotta', 0.3); leaves = T('O_Leaves', 'v2_plastic_green', 0.3)
soil = T('O_Soil', 'v2_soil', 0.2); scr = screen_mat('O_ScreenDesk', 'v2_screen_desktop', 1.1); scrv = screen_mat('O_ScreenVideo', 'v2_screen_video', 1.1)
simple('Office_Floor', [floor_slab(4, 4, carpet)], 'structure', '4 x 4 m carpet floor; top at z=0', origin=(0, 0, 0))
simple('Office_Wall', wall(4, 2.7, paint, base_m=trim), 'structure', '4 m wall')
P = wall(4, 2.7, paint, hole=(-1.4, 1.4, 0.8, 2.3), base_m=trim) + window_frame(-1.4, 1.4, 0.8, 2.3, 0.1, steeld, glass, steeld)
P += [cube((0.03, 0.06, 1.4), (x, 0, 1.55), m=steeld) for x in (-0.45, 0.45)]
simple('Office_Wall_Window', P, 'structure', '4 m wall with 2.8 m ribbon window')
P = [cube((1.4, 0.7, 0.03), (0, 0, 0.735), m=oak, bevel=0.004)]
for s in (-1, 1): P += [cube((0.04, 0.66, 0.02), (s * 0.66, 0, 0.01), m=steeld), cube((0.04, 0.04, 0.71), (s * 0.66, 0, 0.365), m=steeld), cube((0.04, 0.66, 0.03), (s * 0.66, 0, 0.705), m=steeld)]
P += [cube((1.3, 0.02, 0.3), (0, 0.3, 0.55), m=steeld)]
P += [cube((0.4, 0.55, 0.55), (0.45, 0.0, 0.43), m=walnut)] + [cube((0.38, 0.01, 0.16), (0.45, -0.28, z), m=walnut, bevel=0.003) for z in (0.25, 0.43, 0.61)]
for z in (0.25, 0.43, 0.61): P += handle((0.45, -0.295, z + 0.04), 0.1, alu)
simple('Office_Desk', P, 'furniture', '1.4 x 0.7 m desk, 0.75 m top, drawer pedestal on right')
P = [cube((0.5, 0.48, 0.07), (0, 0, 0.47), m=fabric, bevel=0.025, bseg=2), cube((0.46, 0.08, 0.58), (0, 0.24, 0.84), rot=(R(-8), 0, 0), m=fabric, bevel=0.03, bseg=2)]
P += [cyl(0.025, 0.3, (0, 0, 0.29), m=steeld, seg=8), cube((0.06, 0.04, 0.3), (0, 0.24, 0.5), m=blk)]
for i in range(5):
    a = i * 2 * math.pi / 5; d = Vector((math.cos(a), math.sin(a), 0))
    P += [seg((0, 0, 0.1), d * 0.32 + Vector((0, 0, 0.07)), 0.015, m=blk, sides=4), ball(0.03, d * 0.32 + Vector((0, 0, 0.03)), blk, 8, 5)]
for s in (-1, 1): P += [seg((s * 0.26, 0.05, 0.5), (s * 0.27, 0.05, 0.68), 0.012, m=blk, sides=5), cube((0.05, 0.26, 0.03), (s * 0.27, 0.0, 0.69), m=blk, bevel=0.01)]
simple('Office_Chair', P, 'furniture', 'task chair, seat 0.5 m, 5-star base')
def laptop(open_=True):
    P = [cube((0.33, 0.23, 0.016), (0, 0, 0.008), m=alu, bevel=0.004), cube((0.29, 0.1, 0.002), (0, -0.03, 0.017), m=T('O_Keys', 'v2_keyboard', 0.29, interp='Linear')),
         cube((0.1, 0.06, 0.001), (0, -0.165 + 0.08, 0.0165), m=steeld)]
    me = P[1].data; ul = me.uv_layers.active.data
    for p in me.polygons:
        for li in p.loop_indices:
            c = me.vertices[me.loops[li].vertex_index].co; ul[li].uv = ((c.x + 0.145) / 0.29, (c.y + 0.08) / 0.1)
    if open_:
        lid = [cube((0.33, 0.012, 0.22), (0, 0.006, 0.11), m=alu, bevel=0.004), cube((0.3, 0.002, 0.185), (0, -0.0015, 0.112), m=scr)]
        me = lid[1].data; ul = me.uv_layers.active.data
        for p in me.polygons:
            for li in p.loop_indices:
                c = me.vertices[me.loops[li].vertex_index].co; ul[li].uv = ((c.x + 0.15) / 0.3, (c.z - 0.0195) / 0.185)
        for o in lid: o.data.transform(Matrix.Translation((0, 0.115, 0.016)) @ Matrix.Rotation(R(-12), 4, 'X'))
        P += lid
    else:
        P.append(cube((0.33, 0.23, 0.01), (0, 0, 0.021), m=alu, bevel=0.003))
    return P
simple('Laptop', laptop(True), 'electronics', 'open laptop 33 cm, emissive desktop screen')
simple('Laptop_Closed', laptop(False), 'electronics', 'closed laptop')
P = [cube((0.6, 0.03, 0.36), (0, 0, 0.3), m=blk, bevel=0.006), cube((0.57, 0.004, 0.33), (0, -0.0155, 0.305), m=scrv), cyl(0.012, 0.12, (0, 0.03, 0.11), m=steeld, seg=6),
     cube((0.22, 0.16, 0.012), (0, 0.02, 0.006), m=steeld, bevel=0.004)]
me = P[1].data; ul = me.uv_layers.active.data
for p in me.polygons:
    for li in p.loop_indices:
        c = me.vertices[me.loops[li].vertex_index].co; ul[li].uv = ((c.x + 0.285) / 0.57, (c.z - 0.14) / 0.33)
simple('Monitor', P, 'electronics', '27" monitor on stand, video on screen')
kb = cube((0.44, 0.14, 0.02), (0, 0, 0.01), m=blk, bevel=0.004); top_ = cube((0.42, 0.12, 0.002), (0, 0, 0.021), m=T('O_Keys', 'v2_keyboard', 0.29, interp='Linear'))
me = top_.data; ul = me.uv_layers.active.data
for p in me.polygons:
    for li in p.loop_indices:
        c = me.vertices[me.loops[li].vertex_index].co; ul[li].uv = ((c.x + 0.21) / 0.42, (c.y + 0.06) / 0.12)
simple('Keyboard', [kb, top_], 'electronics', 'keyboard')
simple('Mouse', [ball(1, (0, 0, 0.012), blk, 10, 6, (0.032, 0.055, 0.02), half=True), cube((0.004, 0.02, 0.002), (0, -0.025, 0.031), m=grey)], 'electronics', 'mouse')
P = [cyl(0.08, 0.02, (0, 0, 0.01), m=blk, seg=12), seg((0, 0, 0.02), (0.05, 0.05, 0.3), 0.01, m=blk, sides=6), seg((0.05, 0.05, 0.3), (-0.12, -0.05, 0.42), 0.01, m=blk, sides=6)]
P += [lathe([(0.0, 0.06), (0.03, 0.06), (0.08, 0.0), (0.075, -0.005), (0.0, 0.05)], blk, 12, loc=(-0.15, -0.07, 0.38)), cyl(0.025, 0.004, (-0.15, -0.07, 0.376), m=emit_mat('LampBulb', (1, 0.92, 0.75), 3), seg=10)]
simple('Desk_Lamp', P, 'electronics', 'articulated desk lamp (emissive bulb)')
mug = [lathe([(0, 0), (0.04, 0), (0.042, 0.095), (0.038, 0.095), (0.036, 0.008), (0, 0.008)], wht, 14), cyl(0.036, 0.002, (0, 0, 0.08), m=mat('Coffee', (0.18, 0.1, 0.05)), seg=14)]
h_ = torus(0.026, 0.006, (0, 0, 0), (R(90), 0, 0), wht, 10, 5, arc=math.pi); h_.data.transform(Matrix.Translation((0.042, 0, 0.05)) @ Matrix.Rotation(R(90), 4, 'Y')); mug.append(h_)
simple('Coffee_Mug', mug, 'tableware', 'white mug with coffee')
simple('Potted_Plant', potted_plant(0.7, terr, leaves, soil, 4, 0.12), 'decor', '0.9 m potted plant')
P = [cube((0.47, 0.6, 1.32), (0, 0, 0.66), m=grey, bevel=0.006)]
for i in range(4):
    z = 0.17 + i * 0.32; P += [cube((0.44, 0.012, 0.3), (0, -0.305, z), m=grey, bevel=0.003)] + handle((0, -0.32, z + 0.08), 0.14, alu) + [cube((0.08, 0.004, 0.03), (0, -0.312, z + 0.03), m=wht)]
simple('Filing_Cabinet', P, 'furniture', '4-drawer filing cabinet 1.32 m')
P = [cube((0.9, 0.3, 0.02), (0, 0, z), m=walnut) for z in (0.01, 0.45, 0.9, 1.35, 1.78)] + [cube((0.02, 0.3, 1.8), (s * 0.44, 0, 0.9), m=walnut) for s in (-1, 1)] + [cube((0.9, 0.01, 1.8), (0, 0.145, 0.9), m=walnut)]
rr = random.Random(8); bcols = ['v2_plastic_red', 'v2_paint_navy', 'v2_plastic_green', 'v2_paint_cream', 'v2_plastic_black', 'v2_paint_yellow']
for z in (0.02, 0.46, 0.91, 1.36):
    x = -0.42
    while x < 0.36:
        w = rr.uniform(0.025, 0.05); h = rr.uniform(0.22, 0.34)
        if rr.random() < 0.12: x += 0.06; continue
        P += book(w - 0.003, 0.22, h, T('O_Book%d' % (int(x * 100) % 6), bcols[int(rr.random() * 6)], 0.3), paper, (x + w / 2, -0.02, z + 0.001)); x += w
simple('Bookshelf', P, 'furniture', '0.9 x 1.8 m bookshelf with books')
P = [cube((1.5, 0.03, 0.95), (0, 0, 0.475), m=T('O_Whiteboard', 'v2_whiteboard', 2)), cube((1.54, 0.04, 0.03), (0, 0, -0.015), m=alu), cube((1.54, 0.04, 0.03), (0, 0, 0.965), m=alu)]
P += [cube((0.03, 0.04, 0.95), (s * 0.77, 0, 0.475), m=alu) for s in (-1, 1)] + [cube((1.4, 0.07, 0.015), (0, -0.04, -0.02), m=alu)]
rr = random.Random(2)
for i in range(6): P.append(cube((rr.uniform(0.15, 0.5), 0.002, 0.012), (-0.4 + rr.uniform(0, 0.5), -0.0165, 0.75 - i * 0.09), m=mat('Marker', (0.1, 0.25, 0.6))))
P += [cyl(0.008, 0.11, (0.4 + i * 0.03, -0.045, -0.005), (0, R(90), 0), T('O_Mk%d' % i, ['v2_plastic_red', 'v2_plastic_blue', 'v2_plastic_black'][i], 0.1), 6) for i in range(3)]
for p_ in P: p_.data.transform(Matrix.Translation((0, 0, 0.03)))
simple('Whiteboard', P, 'wall', '1.5 m whiteboard with notes + markers (hang base ~0.9 m)')
P = [cube((1.2, 0.06, 1.5), (0, 0, 0.75), m=fgrey, bevel=0.01), cube((1.22, 0.07, 0.03), (0, 0, 1.51), m=alu)] + [cube((0.03, 0.07, 1.52), (s * 0.61, 0, 0.76), m=alu) for s in (-1, 1)]
simple('Cubicle_Partition', P, 'furniture', '1.2 x 1.5 m fabric partition')
P = []
for i in range(14): P.append(cube((0.21, 0.297, 0.0012), (0.003 * math.sin(i), 0.003 * math.cos(i * 1.3), 0.0006 + i * 0.0013), rot=(0, 0, R(2 * math.sin(i * 2.1))), m=paper))
simple('Paper_Stack', P, 'prop', 'stack of A4 paper')
P = [cube((0.2, 0.2, 0.06), (0, 0, 0.03), rot=(R(-8), 0, 0), m=blk, bevel=0.01), cube((0.05, 0.2, 0.04), (-0.07, 0, 0.075), m=blk, bevel=0.015), cube((0.08, 0.004, 0.04), (0.04, -0.09, 0.065), rot=(R(-60), 0, 0), m=emit_mat('PhoneLCD', (0.5, 0.8, 0.6), 0.6))]
simple('Desk_Phone', P, 'electronics', 'office desk phone')
P = [cube((0.32, 0.32, 1.0), (0, 0, 0.5), m=wht, bevel=0.01), lathe([(0.0, 1.0), (0.13, 1.0), (0.14, 1.06), (0.14, 1.36), (0.08, 1.42), (0.0, 1.43)], T('O_Bottle', 'v2_water_blue', 0.3), 12)]
P += [cube((0.03, 0.03, 0.04), (s * 0.05, -0.17, 0.8), m=[T('O_TapB', 'v2_plastic_blue', 0.1), T('O_TapR', 'v2_plastic_red', 0.1)][s > 0]) for s in (-1, 1)]
simple('Water_Cooler', P, 'appliance', 'water cooler with bottle 1.43 m')
simple('Office_Trash_Bin', [lathe([(0, 0), (0.12, 0), (0.15, 0.32), (0.145, 0.32), (0.115, 0.006), (0, 0.006)], blk, 12)], 'prop', 'mesh trash bin')
P = [cube((0.076, 0.076, 0.012), (0, 0, 0.006), m=mat('Sticky', (0.98, 0.9, 0.35)))]
simple('Sticky_Notes', P, 'prop', 'sticky note pad')
ph = cube((0.068, 0.145, 0.001), (0, 0, 0.0085), m=screen_mat('O_PhoneScr', 'v2_screen_phone', 1.0))
me = ph.data; ul = me.uv_layers.active.data
for p in me.polygons:
    for li in p.loop_indices:
        c = me.vertices[me.loops[li].vertex_index].co; ul[li].uv = ((c.x + 0.034) / 0.068, (c.y + 0.0725) / 0.145)
simple('Smartphone', [cube((0.075, 0.155, 0.008), (0, 0, 0.004), m=blk, bevel=0.004), ph], 'electronics', 'smartphone lying flat')
finish(PACK)
