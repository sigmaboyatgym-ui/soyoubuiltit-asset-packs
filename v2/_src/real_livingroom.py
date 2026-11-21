# Realistic low-poly living room v2: couch, armchair, TV + stand, coffee table, rugs, lamp, shelves.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from envkit import *
reset(); PACK = 'real_livingroom'
floor = T('LR_Floor', 'v2_floor_oak', 1.2); wallm = T('LR_Wall', 'v3_wall_living', 1.2); trim = T('LR_Trim', 'v3_paint_trim', 1)
fab = T('LR_Couch', 'v3_couch_fabric', 0.6); cush = T('LR_Cushion', 'v3_couch_cushion', 0.5); arm_f = T('LR_Armchair', 'v3_armchair_fabric', 0.6)
walnut = T('LR_Walnut', 'v2_wood_walnut', 0.8); oak = T('LR_Oak', 'v2_wood_oak', 0.8); blk = T('LR_Black', 'v2_plastic_black', 0.3); steel = T('LR_Steel', 'v2_steel_dark', 0.4)
glass = T('LR_WinGlass', 'v3_glass_store', 1); brass = T('LR_Brass', 'v2_brass', 0.3); shade = T('LR_Shade', 'v3_lamp_shade', 0.4); paper = T('LR_Paper', 'v2_paper', 0.3)
scr_on = screen_mat('LR_TV_On', 'v3_screen_cartoon', 1.0); scr_off = T('LR_TV_Off', 'v3_screen_off', 1); bulb = emit_mat('LR_Bulb', (1, 0.85, 0.6), 3.0)
pillow_r = T('LR_PillowRust', 'v2_leather_tan', 0.3); pillow_b = T('LR_PillowBlue', 'v2_fabric_blue', 0.3); ceramic = T('LR_Ceramic', 'v2_ceramic', 0.3)
leaf = T('LR_Leaf', 'v2_leaves', 0.3); soil = T('LR_Soil', 'v2_soil', 0.2); terra = T('LR_Terra', 'v2_terracotta', 0.3); curtain = T('LR_Curtain', 'v2_canvas_beige', 0.6)
simple('LR_Floor', [floor_slab(5, 5, floor, 0.05)], 'structure', '5 x 5 m oak plank floor, top at z=0', origin=(0, 0, 0))
simple('LR_Wall', wall(5, 2.7, wallm, t=0.12, base_m=trim), 'structure', '5 m wall 2.7 m with baseboard; front face y=-0.06')
P = wall(5, 2.7, wallm, t=0.12, hole=(-0.8, 0.8, 0.9, 2.2), base_m=trim) + window_frame(-0.8, 0.8, 0.9, 2.2, 0.12, trim, glass, sill_m=trim)
for s in (-1, 1): P.append(cube((0.42, 0.03, 2.2), (s * 1.08, -0.1, 1.3), m=curtain))
P.append(seg((-1.4, -0.1, 2.42), (1.4, -0.1, 2.42), 0.012, m=brass, sides=6))
simple('LR_Wall_Window', P, 'structure', '5 m wall with 1.6 x 1.3 m window, sill, curtains + rod')
# couch: 2.1 m three-seater, front -Y, seat top 0.46
def sofa(w, seats, m, cm, name, note):
    P = [cube((w, 0.9, 0.24), (0, 0, 0.22), m=m, bevel=0.03, bseg=2), cube((w, 0.2, 0.52), (0, 0.35, 0.6), m=m, bevel=0.04, bseg=2)]
    for s in (-1, 1): P.append(cube((0.2, 0.9, 0.62), (s * (w / 2 - 0.1), 0, 0.41), m=m, bevel=0.05, bseg=2))
    iw = w - 0.4; cw = iw / seats
    for i in range(seats):
        x = -iw / 2 + cw * (i + 0.5)
        P.append(cube((cw - 0.012, 0.66, 0.13), (x, -0.08, 0.405), m=cm, bevel=0.035, bseg=2))
        P.append(cube((cw - 0.012, 0.16, 0.42), (x, 0.2, 0.68), rot=(R(-10), 0, 0), m=cm, bevel=0.05, bseg=2))
    for sx in (-1, 1):
        for sy in (-1, 1): P.append(cyl(0.025, 0.1, (sx * (w / 2 - 0.08), sy * 0.36, 0.05), m=walnut, seg=6, r2=0.018))
    return simple(name, P, 'furniture', note)
sofa(2.1, 3, fab, cush, 'Couch', '2.1 m 3-seat fabric couch, seat top z=0.47 (put characters/pets at z=0.47, y between -0.38 and 0.1)')
P = [cube((0.9, 0.85, 0.24), (0, 0, 0.22), m=arm_f, bevel=0.03, bseg=2), cube((0.9, 0.2, 0.55), (0, 0.33, 0.6), m=arm_f, bevel=0.05, bseg=2)]
for s in (-1, 1): P.append(cube((0.16, 0.85, 0.6), (s * 0.37, 0, 0.4), m=arm_f, bevel=0.05, bseg=2))
P += [cube((0.56, 0.62, 0.12), (0, -0.07, 0.4), m=arm_f, bevel=0.035, bseg=2)] + [cyl(0.022, 0.1, (sx * 0.37, sy * 0.34, 0.05), m=walnut, seg=6, r2=0.016) for sx in (-1, 1) for sy in (-1, 1)]
simple('Armchair', P, 'furniture', 'tan armchair, seat top z=0.46')
P = cabinet(1.6, 0.42, 0.52, walnut, walnut, steel, doors=3, toe=0.06)
P += [cube((0.5, 0.36, 0.006), (0, -0.0, 0.523), m=blk)]
simple('TV_Stand', P, 'furniture', '1.6 m walnut media console, top z=0.52')
def tv(name, sm, note):
    P = [cube((1.24, 0.04, 0.72), (0, 0, 0.44), m=blk, bevel=0.004), fit_uv(cube((1.2, 0.004, 0.68), (0, -0.021, 0.44), m=sm)),
         cube((0.32, 0.2, 0.012), (0, 0.02, 0.006), m=blk), cube((0.06, 0.03, 0.1), (0, 0.03, 0.06), m=blk)]
    return simple(name, P, 'electronics', note)
tv('TV', scr_on, '55" flat TV on its foot (screen on, cartoon), place on TV_Stand top z=0.52')
tv('TV_Off', scr_off, '55" flat TV, screen off (dark matte)')
P = [cube((1.1, 0.6, 0.04), (0, 0, 0.42), m=oak, bevel=0.006), cube((1.0, 0.5, 0.02), (0, 0, 0.12), m=oak)] + leg4(1.1, 0.6, 0.4, 0.022, oak, 0.06, sides=6, taper=0.7)
P += [fit_uv(cube((0.24, 0.32, 0.012), (-0.3, 0.05, 0.446), m=T('LR_Mag', 'v3_poster_ball', 1)), 'xy'), cube((0.16, 0.05, 0.02), (0.25, -0.1, 0.45), rot=(0, 0, R(-20)), m=blk)]
simple('Coffee_Table', P, 'furniture', '1.1 m oak coffee table with lower shelf, magazine + remote; top z=0.44')
simple('Remote', [cube((0.05, 0.17, 0.02), (0, 0, 0.01), m=blk, bevel=0.005)] + [cube((0.008, 0.008, 0.003), (dx, dy, 0.021), m=T('LR_Btn', 'v2_plastic_red' if (dx, dy) == (0, 0.06) else 'v2_plastic_grey', 0.1)) for dx in (-0.012, 0, 0.012) for dy in (0.06, 0.03, 0.0, -0.03)],
       'prop', 'TV remote')
simple('Rug_Persian', [cube((2.4, 1.7, 0.012), (0, 0, 0.006), m=T('LR_Rug', 'v3_rug_persian', 1))], 'decor', '2.4 x 1.7 m rug (1.2 cm thick)')
r = D.objects['Rug_Persian']; me = r.data; ul = me.uv_layers.active.data
for p in me.polygons:
    for li in p.loop_indices:
        c = me.vertices[me.loops[li].vertex_index].co; ul[li].uv = ((c.x + 1.2) / 2.4, (c.y + 0.85) / 1.7)
P = [cyl(0.16, 0.025, (0, 0, 0.0125), m=brass, seg=12), cyl(0.012, 1.45, (0, 0, 0.75), m=brass, seg=6), cyl(0.2, 0.3, (0, 0, 1.5), m=shade, seg=12, r2=0.14), ball(0.04, (0, 0, 1.42), m=bulb, seg=8, rings=5)]
simple('Floor_Lamp', P, 'lighting', '1.65 m brass floor lamp, warm bulb (emissive) at z=1.42; add a point light there for real light')
P = [cube((0.45, 0.45, 0.03), (0, 0, 0.575), m=walnut, bevel=0.004)] + leg4(0.45, 0.45, 0.56, 0.018, walnut, 0.04, sides=4)
P += [cyl(0.07, 0.04, (0.08, 0.05, 0.61), m=ceramic, seg=10), cyl(0.012, 0.25, (0.08, 0.05, 0.75), m=brass, seg=6), cyl(0.13, 0.18, (0.08, 0.05, 0.92), m=shade, seg=10, r2=0.09)]
simple('Side_Table_Lamp', P, 'furniture', 'side table 0.59 m with a table lamp')
P = [cube((0.9, 0.32, 0.03), (0, 0, z), m=walnut) for z in (0.015, 0.42, 0.82, 1.22, 1.62, 1.785)] + [cube((0.03, 0.32, 1.8), (s * 0.435, 0, 0.9), m=walnut) for s in (-1, 1)] + [cube((0.9, 0.02, 1.8), (0, 0.15, 0.9), m=walnut)]
rr = random.Random(5); cols = ['v2_paint_red', 'v2_paint_navy', 'v2_paint_sage', 'v2_paint_cream', 'v2_paint_yellow', 'v2_paint_black', 'v3_paint_teal']
for z in (0.03, 0.435, 0.835, 1.235):
    x = -0.4
    while x < 0.3:
        w = rr.uniform(0.025, 0.05); h = rr.uniform(0.22, 0.33)
        if rr.random() < 0.12: x += 0.08; continue
        P += book(w, 0.22, h, T(f'LR_Book{rr.randint(0, 6)}', rr.choice(cols), 0.3), paper, (x + w / 2, -0.02, z)); x += w + 0.003
simple('Bookshelf', P, 'furniture', '0.9 x 1.8 m walnut bookshelf filled with books')
simple('House_Plant', potted_plant(0.9, terra, leaf, soil, seed=7, pot_r=0.14), 'decor', 'floor plant in terracotta pot (~1 m)')
for nm, m in (('Throw_Pillow_Rust', pillow_r), ('Throw_Pillow_Blue', pillow_b)):
    simple(nm, [cube((0.42, 0.13, 0.42), (0, 0, 0.21), m=m, bevel=0.05, bseg=2, taper=None)], 'decor', '42 cm throw pillow (stand it on the seat against the back)')
P = [cube((0.9, 0.03, 0.62), (0, 0, 0.31), m=walnut), fit_uv(cube((0.82, 0.006, 0.54), (0, -0.016, 0.31), m=T('LR_Art', 'v3_poster_space', 1)))]
simple('Wall_Art', P, 'decor', 'framed print 90 x 62 cm (hang at ~1.4 m)')
finish(PACK)
