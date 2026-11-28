# Realistic (PS1) abandoned / looted shops: convenience store, pawn shop, bank lobby + vault, gas station exterior.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
from v2lib import set_origin
reset(); PACK = 'real_abandoned_shops'

lino = T('S_Lino', 'v4_lino_dirty', 1.2); wallm = T('S_Wall', 'v4_store_wall', 1.3)
steel = T('S_Steel', 'v4_metal_dark', 0.5); steeld = T('S_SteelD', 'v4_rail_black', 0.3)
looted = T('S_Loot', 'v4_shelf_looted', 1); gbr = T('S_GlassB', 'v4_glass_broken', 1)
pawnsg = T('S_PawnSg', 'v4_pawn_sign', 1); qms = T('S_QM', 'v4_quickmart_sign', 1)
banks = T('S_BankS', 'v4_bank_sign', 1); velvet = T('S_Velv', 'v4_velvet', 0.4)
marble = T('S_Marble', 'v4_marble', 0.8); bfloor = T('S_BFloor', 'v4_bank_floor', 1.0)
vaultm = T('S_Vault', 'v4_vault_steel', 0.5); woodd = T('S_Wood', 'v4_wood_dark', 0.5)
canopy_t = T('S_Canopy', 'v4_gas_canopy', 1); pumpm = T('S_Pump', 'v4_gas_pump', 1)
pricet = T('S_Price', 'v4_gas_price', 1); drum = T('S_Drum', 'v4_paint_drum', 0.5)
jewelg = T('S_Gold', 'v4_jewel_gold', 0.2); jewels = T('S_Silv', 'v4_jewel_silver', 0.2)
pwall = T('S_PWall', 'v4_pawn_wall', 1)
asph = T('S_Asph', 'v3_asphalt_night', 1.5); sidew = T('S_Side', 'v3_sidewalk', 1.2)
conc = T('S_Conc', 'v4_bunker_floor', 1.0); blk = mat('S_Blk', (0.08, 0.08, 0.09))
gdirty = glass_mat('S_Glass', (0.5, 0.55, 0.52), 0.3)
gshard = glass_mat('S_Shard', (0.8, 0.9, 0.92), 0.75)
red = T('S_Red', 'v4_paint_red', 0.4); stuc = T('S_Stuc', 'v4_mall_wall', 1.4)
bconc = T('S_VConc', 'v4_bunker_concrete', 1.0)

# ---------- convenience store ----------
simple('Shop_Floor_Dirty', [floor_slab(6, 6, lino, 0.05)], 'structure', '6 x 6 m dirty vinyl tile, top z=0', origin=(0, 0, 0))
simple('Shop_Wall', wall(6, 3.0, wallm, t=0.14, base_m=steeld), 'structure', '6 m dirty store wall, 3 m, front -Y')

P = wall(6, 3.0, wallm, t=0.14, hole=(-1.0, 1.0, 0.9, 2.2), base_m=steeld)
# frame only (no full pane)
fw = 0.05; x0, x1, z0, z1, t = -1.0, 1.0, 0.9, 2.2, 0.14
for (a, b, c, d) in ((x0, x1, z0, z0 + fw), (x0, x1, z1 - fw, z1), (x0, x0 + fw, z0, z1), (x1 - fw, x1, z0, z1)):
    P.append(cube((b - a, t * 1.05, d - c), ((a + b) / 2, 0, (c + d) / 2), m=steeld))
P.append(cube((x1 - x0 + 0.1, 0.12, 0.04), (0, -t / 2 - 0.04, z0 - 0.02), m=steeld))  # sill
rr = random.Random(2)
# jagged glass teeth still stuck to the frame
for (side, xs) in (('top', None), ('bot', None), ('L', None), ('R', None)):
    n = 5 if side in ('top', 'bot') else 4
    for i in range(n):
        if side == 'top':
            x0 = -0.92 + i * 0.38; pts = [Vector((x0, -0.09, 2.18)), Vector((x0 + 0.32, -0.09, 2.18)),
                                           Vector((x0 + 0.12 + rr.uniform(-0.05, 0.05), -0.09, 2.18 - rr.uniform(0.18, 0.38)))]
        elif side == 'bot':
            x0 = -0.92 + i * 0.38; pts = [Vector((x0, -0.09, 0.94)), Vector((x0 + 0.32, -0.09, 0.94)),
                                           Vector((x0 + 0.16 + rr.uniform(-0.05, 0.05), -0.09, 0.94 + rr.uniform(0.16, 0.32)))]
        elif side == 'L':
            z0 = 1.0 + i * 0.28; pts = [Vector((-0.98, -0.09, z0)), Vector((-0.98, -0.09, z0 + 0.24)),
                                         Vector((-0.98 + rr.uniform(0.16, 0.32), -0.09, z0 + 0.1))]
        else:
            z0 = 1.0 + i * 0.28; pts = [Vector((0.98, -0.09, z0)), Vector((0.98, -0.09, z0 + 0.24)),
                                         Vector((0.98 - rr.uniform(0.16, 0.32), -0.09, z0 + 0.1))]
        P.append(poly(pts, [(0, 1, 2)], gshard, solidify=0.008))
# a few hanging shards from the top rail
for i in range(4):
    x = -0.6 + i * 0.4 + rr.uniform(-0.05, 0.05)
    h = rr.uniform(0.28, 0.5); w = rr.uniform(0.08, 0.16)
    P.append(poly([Vector((x, -0.10, 2.16)), Vector((x + w, -0.10, 2.16)),
                   Vector((x + w * 0.3, -0.14, 2.16 - h))], [(0, 1, 2)], gshard, solidify=0.008))
# shards on the sill
for i in range(3):
    x = -0.5 + i * 0.45
    P.append(poly([Vector((x, -0.14, 0.92)), Vector((x + 0.14, -0.10, 0.92)),
                   Vector((x + 0.05, -0.12, 0.92 + rr.uniform(0.08, 0.14)))], [(0, 1, 2)], gshard, solidify=0.008))
simple('Shop_Wall_BrokenWindow', P, 'structure', '6 m wall with a 2 m broken window (jagged glass still in the frame, hanging shards, pieces on the sill), sill at 0.9 m, front -Y')

def make_shelf(tipped=False):
    P = [cube((1.2, 0.08, 1.7), (0, 0.1, 0.9), m=steeld), cube((1.2, 0.45, 0.1), (0, 0, 0.05), m=steeld)]
    for i in range(4):
        z = 0.15 + i * 0.4
        P.append(cube((1.16, 0.38, 0.02), (0, -0.02, z), m=steel))
        if i in (0, 2):
            P.append(fit_uv(cube((0.4, 0.12, 0.18), (-0.3, -0.05, z + 0.11), m=looted)))
        if i == 1:
            P.append(fit_uv(cube((0.25, 0.1, 0.16), (0.25, -0.04, z + 0.1), m=looted)))
    name = 'Shelf_Looted_Tipped' if tipped else 'Shelf_Looted'
    note = ('knocked-over looted gondola, grounded at z=0' if tipped else
            '1.2 m looted gondola, mostly empty shelves with a few leftover packages, front -Y, 1.8 m')
    o = simple(name, P, 'furniture', note)
    if tipped:
        Rmat = Matrix.Rotation(R(90), 4, 'X')
        for c in [o] + list(o.children_recursive):
            if c.type == 'MESH':
                c.data.transform(Rmat); c.data.update()
        set_origin(o, 'base')
    return o
make_shelf(False); make_shelf(True)

P = [cube((1.6, 0.7, 2.0), (0, 0.35, 1.0), m=steel)]
# left door closed, right door swung open
P += [cube((0.72, 0.04, 1.8), (-0.4, 0.0, 1.0), m=steel),
      fit_uv(cube((0.6, 0.01, 1.6), (-0.4, -0.03, 1.0), m=gbr))]
P += [cube((0.04, 0.72, 1.8), (0.76, -0.35, 1.0), m=steel),
      fit_uv(cube((0.01, 0.6, 1.6), (0.73, -0.35, 1.0), m=gbr))]
P.append(cube((1.5, 0.02, 1.7), (0, 0.68, 1.0), m=blk))
for x in (-0.5, -0.35):
    P.append(cyl(0.03, 0.22, (x, 0.3, 0.35), m=T('S_Bot', 'v4_jug_blue', 0.2), seg=6))
simple('Cooler_Empty', P, 'furniture', '1.6 m drinks cooler, mostly empty, right door hanging open, front -Y')

simple('Sign_QuickMart', [fit_uv(cube((2.4, 0.08, 0.5), (0, 0, 0.25), m=qms)),
                          cube((2.5, 0.12, 0.06), (0, 0, 0.52), m=red),
                          cube((2.5, 0.12, 0.06), (0, 0, -0.02), m=red)],
       'decor', 'QUICK MART 24/7 fascia sign, 2.4 m, faces -Y. Place on a shop front at ~2.6 m')

# ---------- pawn shop ----------
P = [cube((1.8, 0.6, 0.95), (0, 0, 0.475), m=woodd),
     cube((1.9, 0.7, 0.04), (0, 0, 0.97), m=woodd),
     cube((1.7, 0.5, 0.35), (0, 0, 1.16), m=gdirty),
     cube((1.74, 0.54, 0.03), (0, 0, 1.35), m=woodd),
     cube((0.5, 0.3, 0.02), (-0.4, 0, 1.00), m=velvet),
     cyl(0.02, 0.01, (-0.45, 0.05, 1.03), m=jewelg, seg=8),
     cyl(0.016, 0.01, (-0.35, -0.04, 1.03), m=jewels, seg=8),
     torus(0.018, 0.004, (-0.3, 0.06, 1.03), (R(90), 0, 0), jewelg, 8, 4),
     cube((0.4, 0.25, 0.08), (0.45, 0, 1.05), m=blk, bevel=0.01)]
simple('Pawn_Counter', P, 'furniture', '1.8 m pawn / jewelry counter, velvet tray with a few pieces, glass display case, front -Y. Counter top z=0.99')

simple('Sign_Pawn', [fit_uv(cube((2.6, 0.08, 0.55), (0, 0, 0.275), m=pawnsg)),
                     cube((2.7, 0.1, 0.05), (0, 0, 0.56), m=jewelg)],
       'decor', 'PAWN & GOLD fascia sign, 2.6 m, faces -Y')

# board + a dedicated 'WE BUY GOLD' plate along the bottom (full width, nothing covering it)
P = [cube((1.8, 0.04, 1.1), (0, 0.02, 0.55), m=woodd),
     fit_uv(cube((1.5, 0.012, 0.22), (0, -0.02, 0.18), m=T('S_WeBuy', 'v4_we_buy', 1)), 'xz'),  # text plate at the bottom
     # hanging items above the text
     cube((0.22, 0.03, 0.28), (-0.5, -0.04, 0.7), m=blk),                 # case
     cube((0.2, 0.03, 0.22), (0.05, -0.04, 0.72), m=jewelg),              # gold plaque
     cube((0.2, 0.03, 0.22), (0.5, -0.04, 0.7), m=jewels),                # silver plaque
     cube((0.07, 0.04, 0.5), (-0.15, -0.06, 0.62), rot=(0, 0, R(-6)), m=woodd),  # guitar neck, off to the side
     ball(0.08, (-0.15, -0.06, 0.34), woodd, 8, 5, scale=(1, 0.5, 1.15))]
simple('Pawn_Wall_Display', P, 'decor', '1.8 m pawn-shop wall display with a readable WE BUY GOLD plate along the bottom. Hang so the bottom is at ~0.8 m, front -Y')

# ---------- bank ----------
simple('Bank_Floor', [floor_slab(8, 8, bfloor, 0.06)], 'structure', '8 x 8 m marble-tile bank floor, top z=0', origin=(0, 0, 0))
simple('Bank_Wall', wall(8, 3.4, stuc, t=0.18, base_m=marble, band=(1.0, marble)),
       'structure', '8 m bank wall, 3.4 m, marble wainscot, front -Y')
simple('Sign_Bank', [fit_uv(cube((3.2, 0.08, 0.5), (0, 0, 0.25), m=banks)),
                     cube((3.3, 0.1, 0.05), (0, 0, 0.52), m=jewelg)],
       'decor', 'FIRST CITY BANK sign, 3.2 m, faces -Y')

P = [cube((3.2, 0.7, 1.1), (0, 0, 0.55), m=woodd),
     cube((3.3, 0.8, 0.04), (0, 0, 1.12), m=marble),
     cube((3.0, 0.02, 0.5), (0, -0.3, 1.4), m=gdirty),
     cube((3.05, 0.04, 0.04), (0, -0.3, 1.66), m=woodd)]
for x in (-1.0, 0, 1.0):
    P.append(cube((0.2, 0.08, 0.04), (x, -0.36, 1.14), m=steeld))
simple('Bank_Teller', P, 'furniture', '3.2 m teller counter, marble top z=1.14, glass divider, customer side -Y')

def vault_frame():
    P = wall(3.2, 3.0, bconc, t=0.3, hole=(-0.85, 0.85, 0.0, 2.2), base_m=steeld)
    P.append(cyl(1.15, 0.08, (0, -0.10, 1.1), (R(90), 0, 0), vaultm, 16))
    return P

def vault_wheel(loc, axis='y'):
    P = []
    rot = (R(90), 0, 0) if axis == 'y' else (0, R(90), 0)
    P.append(cyl(0.22, 0.06, loc, rot, steeld, 12))
    for a in range(0, 360, 45):
        r = R(a)
        if axis == 'y':
            P.append(cube((0.05, 0.05, 0.2), (loc[0] + math.cos(r) * 0.16, loc[1] - 0.02, loc[2] + math.sin(r) * 0.16), rot=(0, r, 0), m=steeld))
        else:
            P.append(cube((0.05, 0.2, 0.05), (loc[0] - 0.02, loc[1] + math.cos(r) * 0.16, loc[2] + math.sin(r) * 0.16), rot=(r, 0, 0), m=steeld))
    return P

P = vault_frame()
P.append(cyl(1.05, 0.16, (0, -0.18, 1.1), (R(90), 0, 0), vaultm, 16))
P += vault_wheel((0, -0.30, 1.1), 'y')
for a in range(0, 360, 30):
    r = R(a)
    P.append(cyl(0.04, 0.04, (math.cos(r) * 0.9, -0.28, 1.1 + math.sin(r) * 0.9), (R(90), 0, 0), steeld, 6))
simple('Vault_Door', P, 'structure', 'bank vault door (closed) in a 3.2 m concrete surround, opening ~1.7 x 2.2 m, spin wheel and rim bolts, front -Y')

P = vault_frame()
# dark interior so the opening reads as a hole
P.append(cube((1.6, 0.4, 2.1), (0, 0.28, 1.1), m=blk))
# door hinged at the right of the circular slab (x=1.05, y=-0.18), swung 90 deg out toward -Y
# disc now lives in the YZ plane (axis along +X), center at (1.05, -1.23, 1.1)
P.append(cyl(1.05, 0.16, (1.05, -1.23, 1.1), (0, R(90), 0), vaultm, 16))
P += vault_wheel((1.15, -1.23, 1.1), 'x')
# rim bolts on the open door
for a in range(0, 360, 30):
    r = R(a)
    P.append(cyl(0.04, 0.04, (1.15, -1.23 + math.cos(r) * 0.9, 1.1 + math.sin(r) * 0.9), (0, R(90), 0), steeld, 6))
# hinge tube
P.append(cyl(0.04, 0.3, (1.05, -0.18, 1.1), m=steeld, seg=8))
simple('Vault_Door_Open', P, 'structure', 'same vault surround with the circular door swung 90 deg open to the right (hinged at x=1.05). The opening is a dark hole. Front of the surround still faces -Y')

# ---------- gas station ----------
simple('Gas_Asphalt', [floor_slab(10, 10, asph, 0.08)], 'structure', '10 x 10 m asphalt pad, top z=0', origin=(0, 0, 0))
simple('Gas_Sidewalk', [cube((4, 1.2, 0.08), (0, 0, 0.04), m=sidew)], 'structure', '4 x 1.2 m sidewalk slab, top z=0.08')

# canopy 6 x 4 m, 3.2 m clearance, branded fascia, lit underside, origin at ground under the centre
fascia = T('S_Fascia', 'v4_gas_fascia', 1)
light = emit_mat('S_CanopyLit', (1.0, 0.92, 0.7), 2.0)
P = [cube((6.4, 4.4, 0.18), (0, 0, 3.45), m=steeld),                      # roof slab
     fit_uv(cube((6.0, 4.0, 0.04), (0, 0, 3.30), m=canopy_t), 'xy')]      # underside GAS
# hanging fascia on all four sides (visible at eye level)
P.append(fit_uv(cube((6.4, 0.06, 0.5), (0, -2.17, 3.28), m=fascia), 'xz'))   # front -Y
P.append(fit_uv(cube((6.4, 0.06, 0.5), (0,  2.17, 3.28), m=fascia), 'xz'))
P.append(fit_uv(cube((0.06, 4.4, 0.5), (-3.17, 0, 3.28), m=fascia), 'yz'))
P.append(fit_uv(cube((0.06, 4.4, 0.5), ( 3.17, 0, 3.28), m=fascia), 'yz'))
# underside lights
for x in (-1.8, 0, 1.8):
    for y in (-1.1, 1.1):
        P.append(cube((0.7, 0.18, 0.04), (x, y, 3.26), m=light))
# pillars
for sx in (-1, 1):
    for sy in (-1, 1):
        P.append(cyl(0.1, 3.28, (sx * 2.7, sy * 1.7, 1.64), m=steeld, seg=8))
simple('Gas_Canopy', P, 'structure', '6 x 4 m gas-station canopy, 3.2 m clearance, red GAS fascia on all sides, lit underside. Origin on the ground at the centre')

# pump
P = [cube((0.4, 0.5, 0.2), (0, 0, 0.1), m=steeld),  # base
     cube((0.32, 0.4, 1.2), (0, 0, 0.8), m=T('S_PumpBody', 'v4_metal_dark', 0.3), bevel=0.01),
     fit_uv(cube((0.28, 0.01, 0.7), (0, -0.21, 0.95), m=pumpm)),
     # hose
     seg(Vector((0.16, 0.1, 1.1)), Vector((0.28, 0.15, 0.7)), 0.016, m=blk, sides=6),
     seg(Vector((0.28, 0.15, 0.7)), Vector((0.2, 0.05, 0.45)), 0.016, m=blk, sides=6),
     cube((0.05, 0.08, 0.18), (0.2, -0.02, 0.4), m=steeld, bevel=0.005),  # nozzle in a holster
     cube((0.36, 0.44, 0.06), (0, 0, 1.43), m=red)]
simple('Gas_Pump', P, 'prop', 'gas pump, 40 cm wide, hose and nozzle on the +X side, display faces -Y. 1.46 m tall')

simple('Gas_Price_Sign', [cube((0.12, 0.12, 3.2), (0, 0, 1.6), m=steeld),
                          fit_uv(cube((0.7, 0.08, 1.2), (0, -0.1, 2.5), m=pricet)),
                          cube((0.74, 0.1, 0.05), (0, -0.1, 3.12), m=red)],
       'decor', 'roadside gas price sign, 3.2 m pole, faces -Y')

# oil drum
P = [cyl(0.28, 0.85, (0, 0, 0.425), m=drum, seg=12),
     cyl(0.29, 0.04, (0, 0, 0.02), m=steeld, seg=12),
     cyl(0.29, 0.04, (0, 0, 0.83), m=steeld, seg=12),
     cyl(0.05, 0.04, (0.1, 0, 0.87), m=steeld, seg=8)]
simple('Oil_Drum', P, 'prop', '55-gallon drum, 85 cm tall')

items = default_items()
for it in items:
    if it['label'] in ('Shop_Floor_Dirty', 'Shop_Wall', 'Shop_Wall_BrokenWindow', 'Bank_Floor', 'Bank_Wall',
                       'Vault_Door', 'Vault_Door_Open', 'Gas_Asphalt', 'Gas_Canopy', 'Bank_Teller', 'Sign_Bank'):
        it['view'] = (0.8, -1.0, 0.4); it['pad'] = 1.15
    if it['label'].startswith('Sign_'): it['view'] = (0.3, -1, 0.1)

finish_pack(PACK, items, 'Realistic low-poly: Abandoned Shops',
            'Looted and abandoned shop kit: a dirty convenience store (broken window, mostly empty shelves, a tipped gondola, an empty cooler, QUICK MART sign), a pawn / jewelry shop (counter with a velvet tray, PAWN & GOLD sign, wall display), a bank lobby (marble floor, teller counter, FIRST CITY BANK sign, vault door closed and open), and a gas-station exterior (asphalt, canopy, pump, price sign, oil drum). Same PS1 realistic style as the other real_* packs.',
            usage=["V.append_asset('real_abandoned_shops', 'Bank_Floor', (0, 0, 0))",
                   "V.append_asset('real_abandoned_shops', 'Vault_Door', (0, 4, 0))",
                   "V.append_asset('real_abandoned_shops', 'Gas_Canopy', (0, -3, 0))",
                   "V.append_asset('real_abandoned_shops', 'Shelf_Looted_Tipped', (1, 0, 0))"],
            cols=6)
