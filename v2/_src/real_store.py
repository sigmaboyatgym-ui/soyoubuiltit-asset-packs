# Realistic low-poly convenience store aisle: gondola shelves stocked, cooler doors, checkout, produce, signage.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from envkit import *
reset(); PACK = 'real_store'
floor = T('ST_Floor', 'v3_store_floor', 1.0); wallm = T('ST_Wall', 'v2_paint_white', 1.2); steel = T('ST_Steel', 'v2_steel', 0.4); steeld = T('ST_SteelDark', 'v2_steel_dark', 0.4)
frame = T('ST_Cooler', 'v3_cooler_frame', 0.4); cglass = T('ST_CoolerGlass', 'v3_glass_store', 1); price = T('ST_Price', 'v3_price_strip', 1); blk = T('ST_Black', 'v2_plastic_black', 0.3)
cool_lit = emit_mat('ST_CoolerLight', (0.85, 0.95, 1.0), 1.2); ceil_lit = emit_mat('ST_Panel', (1, 1, 0.97), 2.0); counter = T('ST_Counter', 'v2_counter_granite', 0.6); red = T('ST_Red', 'v2_paint_red', 0.6)
strips = {k: T(f'ST_{k}', f'v3_shelf_{k}', 1) for k in ('snacks', 'cereal', 'cans', 'drinks')}
banana_m = T('ST_Banana', 'v3_banana', 1); soup_m = T('ST_Soup', 'v3_label_soup', 1); tin = T('ST_Tin', 'v2_chrome', 0.2); card = T('ST_Crate', 'v2_wood_cedar', 0.4)
simple('Store_Floor_Tile', [floor_slab(4, 4, floor, 0.05)], 'structure', '4 x 4 m vinyl tile floor, top z=0', origin=(0, 0, 0))
simple('Store_Wall', wall(4, 3.0, wallm, t=0.12, base_m=steeld), 'structure', '4 m white store wall 3 m')
def stocked_face(w, z0, z1, y, kind):
    """Products as a row of blocky packages with a facing texture (front at -Y)."""
    o = cube((w, 0.28, z1 - z0), (0, y, (z0 + z1) / 2), m=strips[kind]); me = o.data; ul = me.uv_layers.active.data
    for p in me.polygons:
        for li in p.loop_indices:
            c = me.vertices[me.loops[li].vertex_index].co; ul[li].uv = ((c.x + w / 2) / w * (w / 1.0), (c.z - z0) / (z1 - z0))
    return o
def gondola(name, kinds, w=1.2, double=False, note=''):
    P = [cube((w, 0.06, 1.8), (0, 0.0 if double else 0.17, 0.9), m=steeld), cube((w, 0.5 if not double else 1.0, 0.12), (0, 0 if double else -0.05, 0.06), m=steeld)]
    sides = (-1, 1) if double else (-1,)
    for sd in sides:
        y = sd * 0.25 if double else -0.08
        for i, kind in enumerate(kinds):
            z = 0.12 + i * 0.4
            P.append(cube((w, 0.4, 0.02), (0, y + sd * 0.0, z + 0.01), m=steel))
            P.append(fit_uv(cube((w, 0.004, 0.035), (0, y - sd * 0.2 - sd * 0.002, z + 0.017), m=price)))
            o = stocked_face(w - 0.02, z + 0.02, z + 0.02 + (0.32 if kind != 'cans' else 0.2), y + sd * 0.03, kind)
            if sd > 0: o.rotation_euler = (0, 0, math.pi); o.location = (0, 0, 0); o.data.transform(Matrix.Rotation(math.pi, 4, 'Z')); o.rotation_euler = (0, 0, 0)
            P.append(o)
        P.append(cube((w, 0.4, 0.02), (0, y, 0.12 + len(kinds) * 0.4 + 0.01), m=steel))
    return simple(name, P, 'furniture', note)
gondola('Aisle_Shelf_Snacks', ['snacks', 'snacks', 'cereal', 'cereal'], note='1.2 m wall gondola stocked with chips + cereal, 4 shelves (1.8 m back), front -Y')
gondola('Aisle_Shelf_Cans', ['cans', 'cans', 'cans', 'snacks'], note='1.2 m wall gondola stocked with canned goods')
gondola('Aisle_Gondola_Double', ['snacks', 'cereal', 'cans', 'snacks'], double=True, note='1.2 m double-sided island gondola (1.0 m deep), both faces stocked')
P = [cube((2.4, 0.75, 2.2), (0, 0.375, 1.1), m=frame)]
for i in range(3):
    x = -0.8 + i * 0.8
    P += [cube((0.78, 0.02, 2.0), (x, -0.01, 1.08), m=frame), fit_uv(cube((0.66, 0.012, 1.84), (x, -0.024, 1.08), m=cglass)), cube((0.03, 0.04, 0.5), (x + 0.3, -0.05, 1.1), m=steel)]
P += [cube((2.36, 0.004, 1.9), (0, 0.02, 1.1), m=strips['drinks'])]
P += [cube((2.4, 0.05, 0.16), (0, -0.04, 2.2), m=cool_lit)]
o = P[-2]; me = o.data; ul = me.uv_layers.active.data
for p in me.polygons:
    for li in p.loop_indices:
        c = me.vertices[me.loops[li].vertex_index].co; ul[li].uv = ((c.x + 1.18) / 2.36 * 2.0, ((c.z - 0.15) / 1.9 * 4.0) % 4.0)
simple('Cooler_Doors', P, 'furniture', '3-door drinks cooler 2.4 m wide, tinted glass doors, glowing header (front -Y)')
P = [cube((1.6, 0.6, 0.95), (0, 0, 0.475), m=red), cube((1.7, 0.7, 0.04), (0, 0, 0.97), m=counter), cube((0.36, 0.3, 0.16), (-0.4, 0.05, 1.07), m=blk, bevel=0.01),
     cube((0.3, 0.02, 0.2), (-0.4, 0.1, 1.27), rot=(R(-20), 0, 0), m=screen_mat('ST_Screen', 'v2_screen_desktop', 0.8)), cube((0.22, 0.2, 0.06), (0.35, 0, 1.02), m=blk)]
P += [fit_uv(cube((1.0, 0.004, 0.35), (0.1, -0.302, 0.6), m=T('ST_Open', 'v3_sign_open', 1)))]
simple('Checkout_Counter', P, 'furniture', '1.6 m checkout counter with register + screen, counter top z=0.99, cashier side +Y')
# Banana bunch (polished): 5 curved, faceted fingers from a crown
P = []
crown = Vector((0, 0, 0.06))
for i in range(5):
    a = R((i - 2) * 9); L = 0.17; root = crown + Vector(((i - 2) * 0.05, 0, 0.004 * abs(i - 2)))
    pts = []
    for k in range(8):
        t = k / 7; ang = a; bend = 0.9 * t
        d = Vector((math.sin(ang) * (0.25 + 0.75 * t), -math.cos(ang) * (0.25 + 0.75 * t), 0)) * L * t
        pts.append(root + d + Vector((0, 0, 0.075 * t * t)))
    rad = [(0.009, 0.01), (0.017, 0.017), (0.02, 0.019), (0.021, 0.02), (0.02, 0.019), (0.018, 0.017), (0.013, 0.013), (0.006, 0.006)]
    o = tube(pts, rad, [banana_m], sides=5, up=(0, 0, 1), cap=('flat', 'dome'), uv_tile=0.2)
    me = o.data; ul = me.uv_layers.active.data
    for p in me.polygons:
        for li in p.loop_indices:
            u, v = ul[li].uv; ul[li].uv = (u, min(0.999, max(0.0, v)))
    P.append(o)
P.append(cube((0.22, 0.03, 0.03), crown + Vector((0, 0.01, 0.0)), m=T('ST_Stem', 'v3_paint_green_dark', 0.2), bevel=0.008)); P.append(seg(crown + Vector((0, 0.01, 0.0)), crown + Vector((0, 0.04, 0.035)), 0.011, 0.008, m=T('ST_Stem', 'v3_paint_green_dark', 0.2), sides=5))
simple('Banana_Bunch', P, 'food', 'bunch of 5 bananas (~20 cm), faceted 5-sided fingers, speckled peel')
P = [cyl(0.037, 0.1, (0, 0, 0.05), m=soup_m, seg=12), cyl(0.0375, 0.006, (0, 0, 0.003), m=tin, seg=12), cyl(0.0375, 0.006, (0, 0, 0.097), m=tin, seg=12)]
o = P[0]; me = o.data; ul = me.uv_layers.active.data
for p in me.polygons:
    for li in p.loop_indices:
        c = me.vertices[me.loops[li].vertex_index].co; ul[li].uv = ((math.atan2(c.y, c.x) / (2 * math.pi) + 0.5) % 1.0, (c.z) / 0.1)
for p in me.polygons:
    us = [ul[li].uv[0] for li in p.loop_indices]
    if max(us) - min(us) > 0.5:
        for li in p.loop_indices:
            if ul[li].uv[0] < 0.5: ul[li].uv = (ul[li].uv[0] + 1, ul[li].uv[1])
simple('Soup_Can', P, 'food', '10 cm tomato soup can with readable wrap-around label')
P = [cube((0.6, 0.4, 0.02), (0, 0, 0.03), m=card)] + [cube((0.6, 0.02, 0.07), (0, s * 0.19, z), m=card) for s in (-1, 1) for z in (0.06, 0.2)] + [cube((0.02, 0.36, 0.25), (s * 0.29, 0, 0.125), m=card) for s in (-1, 1)] + [cube((0.03, 0.03, 0.25), (sx * 0.285, sy * 0.185, 0.125), m=card) for sx in (-1, 1) for sy in (-1, 1)]
simple('Produce_Crate', P, 'furniture', 'open wooden produce crate 60 cm (inside floor z=0.04)')
P = [fit_uv(cube((1.0, 0.02, 0.36), (0, 0, 0.18), m=T('ST_Aisle', 'v3_sign_aisle', 1))), seg((-0.4, 0, 0.36), (-0.4, 0, 0.9), 0.006, m=steel), seg((0.4, 0, 0.36), (0.4, 0, 0.9), 0.006, m=steel)]
simple('Aisle_Sign', P, 'decor', 'hanging aisle sign (top of wires at z=0.9; hang from ceiling)')
P = [cube((0.6, 1.2, 0.04), (0, 0, 0.02), m=ceil_lit), cube((0.64, 1.24, 0.02), (0, 0, 0.05), m=steel)]
simple('Ceiling_Light_Panel', P, 'lighting', '60 x 120 cm fluorescent panel (glow face -Z); add an area light')
P = [cube((0.5, 0.36, 0.25), (0, 0, 0.45), m=steel)] + leg4(0.5, 0.36, 0.34, 0.012, steeld, 0.03, sides=4) + [seg((-0.25, 0.18, 0.58), (-0.25, 0.38, 0.95), 0.012, m=red), seg((0.25, 0.18, 0.58), (0.25, 0.38, 0.95), 0.012, m=red),
     seg((-0.25, 0.38, 0.95), (0.25, 0.38, 0.95), 0.014, m=red)] + [cyl(0.04, 0.03, (sx * 0.2, sy * 0.14, 0.04), (0, R(90), 0), blk, 8) for sx in (-1, 1) for sy in (-1, 1)]
simple('Shopping_Cart_Small', P, 'prop', 'small hand cart (basket top z=0.58)')
P = [cube((0.4, 0.28, 0.2), (0, 0, 0.1), m=T('ST_Basket', 'v2_plastic_red', 0.2), bevel=0.008), seg((-0.18, 0, 0.2), (-0.05, 0, 0.36), 0.008, m=blk), seg((0.18, 0, 0.2), (0.05, 0, 0.36), 0.008, m=blk), seg((-0.05, 0, 0.36), (0.05, 0, 0.36), 0.01, m=blk)]
simple('Shopping_Basket', P, 'prop', 'red hand basket')
finish(PACK)
