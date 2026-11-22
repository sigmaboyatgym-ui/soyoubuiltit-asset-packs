import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from toonkit import *
reset(); PACK = 'toon_grocery'
tile = TT('StoreTile', 't_floor_tile', 0.6); wallc = C('#eef3f0'); shelf_c = C('#e8ecef'); shelf_d = C('#9aa6b2'); grn = C('#5fb36a'); red = C('#e0473f'); yel = C('#f6c443'); wht = C('#fbf8f1'); blk = C('#2c2a2e')
wood = C('#c98d55'); metal = C('#b7c0ca'); blu = C('#4f8fe0'); org = C('#f59a3c')
def lbl(name, tex): return TT(name, tex, 1, interp='Linear')
L = {k: lbl(k, 't_label_' + k) for k in ('cereal', 'milk', 'soup', 'beans', 'chips', 'soda', 'juice')}
tsimple('Store_Floor', [floor_slab(6, 6, tile, 0.04)], 'structure', '6 x 6 m tiled floor; top at z=0', origin=(0, 0, 0))
tsimple('Store_Wall', wall(6, 3.2, wallc, 0.14, base_m=C('#5fb36a'), band=(1.0, C('#cfe6d3'))), 'structure', '6 m store wall')
def cereal(loc=(0, 0, 0)):
    o = uv_planar(rbox((0.19, 0.07, 0.28), Vector(loc) + Vector((0, 0, 0.14)), L['cereal'], 0.06), 'xz'); return [o]
def can(loc=(0, 0, 0), k='soup'):
    c = Vector(loc); o = cyl(0.037, 0.105, c + Vector((0, 0, 0.0525)), m=L[k], seg=14)
    me = o.data; ul = me.uv_layers.active.data
    for p in me.polygons:
        for li in p.loop_indices:
            v = me.vertices[me.loops[li].vertex_index].co; ul[li].uv = ((math.atan2(v.x - c.x, -(v.y - c.y)) / 6.283 * 2 + 0.5) % 1 * 0.999, (v.z - c.z) / 0.105)
    return [o, cyl(0.035, 0.004, c + Vector((0, 0, 0.107)), m=metal, seg=14)]
def carton(loc=(0, 0, 0), k='milk', s=1.0):
    c = Vector(loc); w = 0.095 * s; h = 0.2 * s
    o = uv_planar(rbox((w, w, h), c + Vector((0, 0, h / 2)), L[k], 0.05), 'xz')
    roof = poly([(-w / 2, -w / 2, h), (w / 2, -w / 2, h), (w / 2, w / 2, h), (-w / 2, w / 2, h), (-w / 2, 0, h + w * 0.45), (w / 2, 0, h + w * 0.45)],
                [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5)], wht, loc=c)
    return [o, roof, rbox((w * 1.02, 0.012, 0.03 * s), c + Vector((0, 0, h + w * 0.47)), wht, 0.3)]
def chips(loc=(0, 0, 0)):
    c = Vector(loc); o = ball(1, c + Vector((0, 0, 0.13)), L['chips'], 12, 8, (0.1, 0.035, 0.13))
    uv_planar(o, 'xz'); return [o, rbox((0.2, 0.03, 0.02), c + Vector((0, 0, 0.255)), L['chips'], 0.3), rbox((0.2, 0.03, 0.02), c + Vector((0, 0, 0.01)), L['chips'], 0.3)]
def soda(loc=(0, 0, 0)):
    c = Vector(loc)
    o = lathe([(0, 0), (0.04, 0), (0.042, 0.02), (0.04, 0.17), (0.03, 0.22), (0.014, 0.26), (0.014, 0.28), (0, 0.28)], C('#7fc6f0'), 14, loc=c)
    lab = cyl(0.0425, 0.08, c + Vector((0, 0, 0.1)), m=L['soda'], seg=14)
    me = lab.data; ul = me.uv_layers.active.data
    for p in me.polygons:
        for li in p.loop_indices:
            v = me.vertices[me.loops[li].vertex_index].co; ul[li].uv = ((math.atan2(v.x - c.x, -(v.y - c.y)) / 6.283 + 0.5) % 1 * 0.999, 0.3 + (v.z - c.z - 0.06) / 0.08 * 0.5)
    return [o, lab, cyl(0.016, 0.02, c + Vector((0, 0, 0.285)), m=red, seg=10)]
tsimple('Cereal_Box', cereal(), 'product', 'cereal box 28 cm')
tsimple('Milk_Carton', carton(), 'product', 'milk carton 25 cm')
tsimple('Juice_Carton', carton(k='juice', s=0.85), 'product', 'orange juice carton')
tsimple('Soup_Can', can(), 'product', 'soup can 10.5 cm')
tsimple('Bean_Can', can(k='beans'), 'product', 'bean can')
tsimple('Chips_Bag', chips(), 'product', 'chips bag 26 cm')
tsimple('Soda_Bottle', soda(), 'product', 'soda bottle 30 cm')
mel = ball(1, (0, 0, 0.1), TT('Melon', 't_melon', 1, interp='Linear'), 18, 12, (0.13, 0.13, 0.1))
me = mel.data; ul = me.uv_layers.active.data
for p in me.polygons:
    cx = sum(me.vertices[i].co.x for i in p.vertices) / len(p.vertices); cy = sum(me.vertices[i].co.y for i in p.vertices) / len(p.vertices)
    ua = (math.atan2(cy, cx) / 6.283) % 1
    for li in p.loop_indices:
        v = me.vertices[me.loops[li].vertex_index].co; u = (math.atan2(v.y, v.x) / 6.283) % 1
        if abs(u - ua) > 0.5: u += 1 if ua > u else -1
        ul[li].uv = (u, (v.z - 0.0) / 0.2)
P = [mel]
tsimple('Watermelon', P, 'product', 'watermelon 26 cm')
def banana_bunch():
    # 5 crescent bananas fanned from one crown: stalks meet at the crown, bodies arc up, dark tips (5-sided = banana ridges)
    stalk = C('#8f9e36'); tipc = C('#4a3522'); yel2 = C('#f5c518'); crown = Vector((0, -0.085, 0.032)); P = []
    for i, ang in enumerate((-30, -15, 0, 15, 30)):
        a = R(ang); zl = 0.004 * (2 - abs(i - 2))
        loc = [(0.0, 0.0, 0.0), (0.0, 0.02, 0.003), (0.0, 0.034, 0.006), (0.0, 0.07, 0.008), (0.0, 0.108, 0.016), (0.0, 0.14, 0.032), (0.0, 0.16, 0.05), (0.0, 0.168, 0.06)]
        pts = [crown + Matrix.Rotation(a, 3, 'Z') @ Vector((x, y, z + zl * (k > 0))) for k, (x, y, z) in enumerate(loc)]
        P.append(tube(pts, [0.0065, 0.0075, 0.016, 0.021, 0.021, 0.018, 0.011, 0.006], [yel2, stalk, tipc], sides=5, cap=('flat', 'flat'),
                      mat_fn=lambda ii, j: 1 if ii == 0 else (2 if ii >= 6 else 0)))
    P.append(ball(1, crown + Vector((0, -0.006, 0.0)), stalk, 6, 4, (0.016, 0.014, 0.013)))
    P.append(cyl(0.006, 0.026, crown + Vector((0, -0.014, 0.01)), (R(60), 0, 0), C('#6b4a2a'), 6)); return P
tsimple('Banana_Bunch', banana_bunch(), 'product', 'bunch of 5 bananas, 18 cm')
def apple(c, col): return [ball(0.042, Vector(c) + Vector((0, 0, 0.04)), col, 12, 8, (1, 1, 0.92))]
tsimple('Orange', [ball(0.04, (0, 0, 0.04), org, 12, 8)], 'product', 'orange 8 cm')
# shelf unit (empty) + stocked
def shelf(stock=False):
    P = [rbox((1.2, 0.45, 0.08), (0, 0, 0.04), shelf_d, 0.3), rbox((1.2, 0.04, 1.8), (0, 0.205, 0.9), shelf_c, 0.2)]
    P += [rbox((0.04, 0.45, 1.8), (s * 0.6, 0, 0.9), shelf_c, 0.2) for s in (-1, 1)]
    zs = (0.08, 0.5, 0.92, 1.34)
    for z in zs:
        P += [rbox((1.16, 0.42, 0.025), (0, -0.01, z), shelf_c, 0.3), rbox((1.16, 0.012, 0.05), (0, -0.225, z + 0.005), C('#f6c443'), 0.3)]
    P.append(rbox((1.24, 0.06, 0.2), (0, 0.2, 1.9), C('#5fb36a'), 0.3))
    if stock:
        rows = [('cereal', 0.2), ('can', 0.085), ('milk', 0.105), ('chips', 0.21)]
        for (k, dx), z in zip(rows, zs):
            x = -0.52 + dx / 2
            while x < 0.53 - dx / 2:
                for dy in ((-0.1, 0.06) if k in ('can', 'milk') else (-0.06,)):
                    loc = (x, dy, z + 0.0125)
                    P += cereal(loc) if k == 'cereal' else can(loc, 'soup' if int(x * 10) % 2 else 'beans') if k == 'can' else carton(loc) if k == 'milk' else chips(loc)
                x += dx
    return P
tsimple('Shelf_Unit', shelf(False), 'furniture', '1.2 x 0.45 x 2 m gondola shelf (empty, 4 levels at z 0.09/0.51/0.93/1.35)')
tsimple('Shelf_Stocked', shelf(True), 'furniture', 'same shelf fully stocked (cereal, cans, milk, chips)')
P = [rbox((1.4, 0.8, 0.7), (0, 0, 0.35), wood, 0.08), rbox((1.36, 0.76, 0.1), (0, 0, 0.75), C('#a8703f'), 0.1, rot=(R(-12), 0, 0))]
rr = random.Random(3)
for i in range(6):
    for j in range(4):
        x = -0.55 + i * 0.22; y = -0.28 + j * 0.18; z = 0.83 - y * math.tan(R(12)) + 0.0
        P += apple((x + rr.uniform(-0.02, 0.02), y, z - 0.045), red if i < 3 else C('#8fcf5a'))
P += [rbox((0.5, 0.03, 0.25), (0, -0.42, 0.3), wht, 0.2)]
tsimple('Produce_Stand', P, 'furniture', '1.4 m produce crate stand with red + green apples')
P = [rbox((1.8, 0.6, 0.9), (0, 0, 0.45), C('#4f8fe0'), 0.08), rbox((1.84, 0.64, 0.04), (0, 0, 0.92), wht, 0.3), rbox((1.1, 0.42, 0.02), (-0.3, 0, 0.945), blk, 0.3)]
P += [cyl(0.03, 0.42, (x, 0, 0.945), (R(90), 0, 0), metal, 10) for x in (-0.86, 0.26)]
P += [rbox((0.36, 0.3, 0.12), (0.6, 0.05, 1.0), C('#d6dbe0'), 0.2), rbox((0.3, 0.06, 0.22), (0.6, 0.12, 1.17), C('#d6dbe0'), 0.2, rot=(R(-15), 0, 0)),
      rbox((0.26, 0.01, 0.16), (0.6, 0.087, 1.18), C('#7fe0a0', 0.6), 0.1, rot=(R(-15), 0, 0))]
tsimple('Checkout_Counter', P, 'furniture', '1.8 m checkout counter with conveyor + register')
def cart():
    P = []
    for x in (-0.25, 0.25):
        P.append(seg((x, -0.42, 0.42), (x, 0.42, 0.42), 0.012, m=metal, sides=6)); P.append(seg((x, -0.38, 0.95), (x, 0.45, 0.95), 0.012, m=metal, sides=6))
    for y in (-0.4, -0.1, 0.2, 0.42):
        P.append(seg((-0.25, y, 0.42), (-0.25, y + 0.02, 0.95), 0.008, m=metal, sides=5)); P.append(seg((0.25, y, 0.42), (0.25, y + 0.02, 0.95), 0.008, m=metal, sides=5))
    for x in (-0.25, 0, 0.25): P.append(seg((x, -0.42, 0.42), (x, -0.38, 0.95), 0.008, m=metal, sides=5))
    P += [rbox((0.5, 0.84, 0.02), (0, 0, 0.42), metal, 0.3), seg((-0.28, 0.5, 1.02), (0.28, 0.5, 1.02), 0.02, m=red, sides=8), seg((-0.25, 0.42, 0.95), (-0.27, 0.5, 1.02), 0.01, m=metal, sides=5), seg((0.25, 0.42, 0.95), (0.27, 0.5, 1.02), 0.01, m=metal, sides=5)]
    for x in (-0.22, 0.22):
        for y in (-0.36, 0.36): P += [seg((x, y, 0.42), (x, y, 0.1), 0.012, m=metal, sides=6), cyl(0.05, 0.035, (x, y, 0.05), (0, R(90), 0), blk, 12, bevel=0.01)]
    return P
tsimple('Shopping_Cart', cart(), 'prop', 'shopping cart 1.05 m, handle at +Y')
P = [rbox((0.42, 0.3, 0.02), (0, 0, 0.01), red, 0.3)]
for s in (-1, 1): P += [rbox((0.42, 0.012, 0.22), (0, s * 0.15, 0.12), red, 0.3), rbox((0.012, 0.3, 0.22), (s * 0.21, 0, 0.12), red, 0.3)]
P += [torus(0.12, 0.01, (0, 0, 0.23), (R(90), 0, R(90)), blk, 16, 5, arc=math.pi)]
tsimple('Shopping_Basket', P, 'prop', 'hand basket 42 cm')
P = [rbox((1.6, 0.8, 0.85), (0, 0, 0.425), wht, 0.08), rbox((1.5, 0.7, 0.02), (0, 0, 0.86), glass_mat('ToonGlass', (0.7, 0.88, 1.0), 0.3), 0.3), rbox((1.6, 0.05, 0.12), (0, -0.39, 0.75), blu, 0.3)]
for i in range(5): P.append(rbox((0.24, 0.16, 0.08), (-0.6 + i * 0.3, 0.05 * (i % 2), 0.78), C(['#f2a1a8', '#a7d8f0', '#fbe39b', '#c3e8b0', '#f2a1a8'][i]), 0.3))
tsimple('Freezer_Chest', P, 'furniture', '1.6 m ice-cream freezer with glass lid')
P = [uv_planar(rbox((0.5, 0.02, 0.25), (0, 0, 0.125), lbl('sale', 't_sign_sale'), 0.15), 'xz')]
tsimple('Sale_Sign', P, 'sign', '50 cm SALE sign')
P = [uv_planar(rbox((2.4, 0.06, 0.6), (0, 0, 0.3), lbl('market', 't_sign_market'), 0.15), 'xz')]
tsimple('Market_Sign', P, 'sign', '2.4 m MARKET sign')
finish(PACK)
