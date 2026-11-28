# Realistic (PS1) abandoned mall: 2-level corridor kit, broken escalator, dead fountain, shuttered stores, debris.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
reset(); PACK = 'real_abandoned_mall'

floor = T('M_Floor', 'v4_mall_floor', 1.2); wallm = T('M_Wall', 'v4_mall_wall', 1.4)
ceil = T('M_Ceil', 'v4_mall_ceiling', 1.2); ctile = T('M_CTile', 'v4_ceiling_tiles', 0.8)
shut = T('M_Shut', 'v4_shutter', 0.8); metal = T('M_Metal', 'v4_metal_dark', 0.5)
steeld = T('M_SteelD', 'v4_rail_black', 0.3); rail = T('M_Rail', 'v4_rail_black', 0.2)
esc_s = T('M_EscS', 'v4_esc_side', 0.8); esc_t = T('M_EscT', 'v4_esc_step', 0.4)
fnt = T('M_Fount', 'v4_fountain', 0.8); sludge = T('M_Sludge', 'v4_dry_soil', 0.5, tint=(0.55, 0.5, 0.4))
benchm = T('M_Bench', 'v4_bench_wood', 0.5); leaf = T('M_Leaf', 'v4_dead_leaves', 0.4)
stem = T('M_Stem', 'v4_dead_stem', 0.3); soil = T('M_Soil', 'v4_dry_soil', 0.4)
card = T('M_Card', 'v4_trash_card', 0.5); pap = T('M_Paper', 'v4_trash_paper', 0.4)
bagm = T('M_Bag', 'v4_trash_bag', 0.3); dirtg = T('M_Debris', 'v4_debris', 0.5)
gdirty = glass_mat('M_GlassDirty', (0.45, 0.5, 0.48), 0.35)
# slightly stronger dirt on glass via textured mat
gtex = T('M_GlassTex', 'v4_glass_dirty', 1)
baseb = T('M_Base', 'v4_metal_dark', 0.6)

simple('Mall_Floor', [floor_slab(8, 8, floor, 0.08)], 'structure', '8 x 8 m dirty mall tile floor, top z=0', origin=(0, 0, 0))

simple('Mall_Wall', wall(8, 4.4, wallm, t=0.16, base_m=baseb), 'structure', '8 m dirty stucco wall, 4.4 m (first floor), front -Y')

# upper walkway slab (place at z=4.4): 8 x 2.2 m, railing along -Y edge
P = [cube((8, 2.2, 0.16), (0, 0, -0.08), m=floor)]  # top of slab at z=0 when placed
# underside ceiling tiles
P.append(cube((8, 2.2, 0.04), (0, 0, -0.18), m=ctile))
simple('Mall_Upper_Floor', P, 'structure', '8 x 2.2 m upper walkway slab; place at z=4.4 so the walking surface is at 4.4 m. Top of slab at local z=0', origin=(0, 0, 0))

P = []
# posts + top rail along 8 m (front edge y=0, facing -Y)
for x in (-3.8, -2.3, -0.8, 0.8, 2.3, 3.8):
    P.append(cyl(0.025, 1.0, (x, 0, 0.5), m=rail, seg=8))
P.append(seg((-4, 0, 1.0), (4, 0, 1.0), 0.022, m=rail, sides=6))
P.append(seg((-4, 0, 0.55), (4, 0, 0.55), 0.016, m=rail, sides=6))
# glass-ish infill panels (dirty)
for i, x0 in enumerate((-4, -2.66, -1.33, 0, 1.33, 2.66)):
    P.append(cube((1.28, 0.01, 0.42), (x0 + 0.66, 0, 0.76), m=gtex))
simple('Mall_Railing', P, 'structure', '8 m walkway railing 1.0 m tall, front edge at y=0. Place on the -Y edge of Mall_Upper_Floor')

# atrium-height column
simple('Mall_Column', [cube((0.45, 0.45, 4.4), (0, 0, 2.2), m=wallm, bevel=0.02),
                       cube((0.55, 0.55, 0.12), (0, 0, 0.06), m=baseb),
                       cube((0.55, 0.55, 0.12), (0, 0, 4.34), m=baseb)],
       'structure', '4.4 m square column (first floor), base at z=0')
simple('Mall_Column_Tall', [cube((0.45, 0.45, 8.6), (0, 0, 4.3), m=wallm, bevel=0.02),
                            cube((0.55, 0.55, 0.12), (0, 0, 0.06), m=baseb),
                            cube((0.55, 0.55, 0.12), (0, 0, 8.54), m=baseb)],
       'structure', '8.6 m atrium column from ground to skylight')

def storefront(name, sign_tex, label, w=6.0, h=4.4):
    hole = (-1.85, 1.85, 0.0, 3.05)
    P = wall(w, h, wallm, t=0.16, hole=hole, base_m=baseb)
    # shutter recessed in the opening (front flush with wall front-ish)
    P.append(cube((3.68, 0.05, 3.02), (0, 0.01, 1.51), m=shut))
    # shutter slat highlights already in texture; add a bottom bar and lock
    P.append(cube((3.72, 0.07, 0.06), (0, -0.02, 0.04), m=metal))
    P.append(cube((0.16, 0.08, 0.12), (0, -0.06, 1.2), m=metal))
    # sign band above the shutter
    P.append(cube((4.2, 0.1, 0.7), (0, -0.04, 3.5), m=metal))
    P.append(fit_uv(cube((4.0, 0.02, 0.55), (0, -0.10, 3.5), m=T('MSign_' + name, sign_tex, 1))))
    return simple(name, P, 'structure', f'6 m shuttered storefront, {label} sign, 4.4 m wall, front -Y')

storefront('Storefront_Shoes', 'v4_msign_shoes', 'SHOE PALACE')
storefront('Storefront_Games', 'v4_msign_games', 'GAME ZONE')
storefront('Storefront_Candy', 'v4_msign_candy', 'CANDY CO.')
storefront('Storefront_Tech', 'v4_msign_tech', 'TECH HUB')

# food-court hanging sign + cinema (standalone signs to hang from upper floor)
P = [fit_uv(cube((2.4, 0.06, 0.5), (0, 0, 0.25), m=T('M_Food', 'v4_msign_food', 1))),
     seg((-1.0, 0, 0.5), (-1.0, 0, 0.95), 0.01, m=metal, sides=6),
     seg((1.0, 0, 0.5), (1.0, 0, 0.95), 0.01, m=metal, sides=6)]
simple('Sign_FoodCourt', P, 'decor', 'hanging FOOD COURT sign; wires top out at z=0.95')
P = [fit_uv(cube((2.0, 0.06, 0.5), (0, 0, 0.25), m=T('M_Cin', 'v4_msign_cinema', 1))),
     seg((-0.8, 0, 0.5), (-0.8, 0, 0.95), 0.01, m=metal, sides=6),
     seg((0.8, 0, 0.5), (0.8, 0, 0.95), 0.01, m=metal, sides=6)]
simple('Sign_Cinema', P, 'decor', 'hanging CINEMA 6 sign; wires top out at z=0.95')

# directory
simple('Mall_Directory', [cube((0.12, 0.08, 1.15), (0, 0, 0.575), m=metal),
                          fit_uv(cube((0.9, 0.04, 0.7), (0, -0.06, 1.35), m=T('M_Dir', 'v4_mall_directory', 1))),
                          cube((0.95, 0.06, 0.05), (0, -0.06, 1.72), m=metal),
                          cube((0.95, 0.06, 0.05), (0, -0.06, 0.98), m=metal)],
       'decor', 'standing mall map / directory, 1.75 m')

# ---- broken escalator: rises 4.4 m over 7.6 m along +Y (bottom at origin, facing +Y up) ----
def escalator():
    L, rise, w = 7.8, 4.4, 1.25
    ang = math.atan2(rise, L); cl, sl = math.cos(ang), math.sin(ang)
    # along the slope: length of the incline
    slen = math.hypot(L, rise)
    P = []
    # side trusses (left/right)
    for s in (-1, 1):
        # parallelogram side panel
        y0, z0 = -0.15, 0.05
        pts = [(s * w / 2, y0, z0), (s * w / 2, y0 + 0.55, z0 + 1.05),
               (s * w / 2, y0 + L + 0.2, z0 + rise + 0.15), (s * w / 2, y0 + L - 0.35, z0 + rise - 0.95)]
        P.append(poly(pts, [(0, 1, 2, 3)], esc_s, solidify=0.06))
        # handrail (tube along slope), broken near the middle — a hanging segment
        def pt(t, zoff=1.02):
            return Vector((s * (w / 2 + 0.04), t * L, 0.12 + t * rise + zoff))
        # lower rail 0..0.48, upper rail 0.62..1.0, middle missing with a dangling piece
        P.append(seg(pt(0.0), pt(0.46), 0.028, m=rail, sides=6))
        P.append(seg(pt(0.64), pt(1.0), 0.028, m=rail, sides=6))
        if s < 0:
            # dangling broken rail
            a, b = pt(0.48), pt(0.48) + Vector((-0.05, 0.15, -0.85))
            P.append(seg(a, b, 0.024, m=rail, sides=6))
        # side skirt low
        P.append(cube((0.06, slen * 0.98, 0.42), (s * w / 2, L / 2, rise / 2 + 0.25), rot=(ang, 0, 0), m=esc_s))
    # treads along the slope; a gap in the middle (broken)
    nstep = 22; gap = {10, 11, 12}
    for i in range(nstep):
        if i in gap: continue
        t = (i + 0.5) / nstep
        # slight askew on a couple of steps near the gap
        tilt = R(8) if i in (9, 13) else 0
        P.append(cube((w - 0.16, 0.28, 0.07), (0.02 if i == 9 else 0, t * L, 0.10 + t * rise),
                      rot=(ang + tilt, 0, R(6) if i == 13 else 0), m=esc_t))
    # landings
    P.append(cube((w + 0.15, 0.7, 0.12), (0, -0.2, 0.06), m=metal))
    P.append(cube((w + 0.15, 0.7, 0.12), (0, L + 0.1, rise + 0.06), m=metal))
    # bottom and top newels
    for loc in ((0, -0.35, 0.55), (0, L + 0.25, rise + 0.55)):
        for s in (-1, 1):
            P.append(cube((0.16, 0.28, 1.05), (s * w / 2, loc[1], loc[2]), m=esc_s, bevel=0.02))
    return simple('Escalator_Broken', P, 'structure',
                  'broken escalator, 1.25 m wide, rises 4.4 m over 7.8 m toward +Y (top landing at y=7.8, z=4.4). Mid-flight steps missing, one handrail hanging')
escalator()

# dead fountain
P = [lathe([(0, 0), (1.35, 0), (1.4, 0.12), (1.35, 0.42), (1.22, 0.42), (1.22, 0.18), (0.2, 0.18)], fnt, 16, close_top=False, close_bottom=True)]
P.append(cyl(1.18, 0.04, (0, 0, 0.16), m=sludge, seg=16))  # dried scum, not a pool
P.append(lathe([(0, 0.16), (0.22, 0.16), (0.2, 1.15), (0.32, 1.22), (0.0, 1.28)], fnt, 12, close_top=True))
# dry spout arms
for a in (0, 120, 240):
    r = R(a); d = Vector((math.sin(r), -math.cos(r), 0))
    P.append(seg(Vector((0, 0, 1.18)), Vector((0, 0, 1.18)) + d * 0.45 + Vector((0, 0, 0.08)), 0.035, 0.02, m=fnt, sides=6))
P.append(cube((0.08, 0.08, 0.18), (0, 0, 1.38), m=fnt, bevel=0.01))
# a couple of dead leaves on the scum
rr = random.Random(7)
for i in range(5):
    P.append(poly([Vector((rr.uniform(-0.7, 0.7), rr.uniform(-0.7, 0.7), 0.19)),
                   Vector((rr.uniform(-0.7, 0.7), rr.uniform(-0.7, 0.7), 0.19)),
                   Vector((rr.uniform(-0.7, 0.7), rr.uniform(-0.7, 0.7), 0.19))], [(0, 1, 2)], leaf, solidify=0.004))
simple('Fountain_Dead', P, 'decor', 'dry courtyard fountain, 2.8 m across, dark scum in the basin, no water')

# benches
def bench_parts(overturned=False):
    P = [cube((1.6, 0.42, 0.07), (0, 0, 0.44), m=benchm, bevel=0.008),
         cube((1.6, 0.06, 0.38), (0, 0.18, 0.72), m=benchm, bevel=0.006)]
    for s in (-1, 1):
        P.append(cube((0.08, 0.38, 0.42), (s * 0.7, 0, 0.21), m=metal))
        P.append(cube((0.08, 0.08, 0.36), (s * 0.7, 0.16, 0.58), m=metal))
    if not overturned: return P
    # rotate 95 deg onto the back, then shift so it sits on z=0
    Rmat = Matrix.Rotation(R(90), 4, 'X')
    out = []
    for o in P:
        o.data.transform(Rmat); o.data.update()
        out.append(o)
    # ground after join by shifting in join origin=base
    return out
simple('Mall_Bench', bench_parts(False), 'furniture', '1.6 m wood-slat mall bench, seat z=0.47, front -Y')
simple('Mall_Bench_Overturned', bench_parts(True), 'furniture', 'same bench lying on its back (grounded at z=0)')

# dead potted plant — drooping brown foliage
def dead_plant():
    P = [lathe([(0, 0), (0.14, 0), (0.18, 0.22), (0.19, 0.24), (0.16, 0.24)], T('M_Pot', 'v4_debris', 0.3), 10, close_top=False)]
    P.append(cyl(0.16, 0.01, (0, 0, 0.22), m=soil, seg=10))
    rr = random.Random(11)
    # a few drooping stems with flat, hanging leaves (not a clump of icos)
    for i in range(5):
        a = 2 * math.pi * (i + 0.15) / 5; el = R(-25 - i * 8)
        L = 0.16 + i * 0.02
        base = Vector((0, 0, 0.23)); d = Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el)))
        tip = base + d * L
        P.append(seg(base, tip, 0.006, 0.003, m=stem, sides=4))
        # flat leaf at the tip, hanging further down
        mid = tip + d * 0.04 + Vector((0, 0, -0.03))
        end = tip + d * 0.10 + Vector((0, 0, -0.07))
        side = Vector((-d.y, d.x, 0)).normalized() * 0.035
        P.append(poly([tip, mid + side, end, mid - side], [(0, 1, 2, 3)], leaf, solidify=0.004))
    # a couple of shrivelled leftover leaves in the soil
    for i in range(2):
        a = rr.uniform(0, 6.28)
        P.append(cube((0.05, 0.02, 0.01), (math.cos(a) * 0.06, math.sin(a) * 0.06, 0.235),
                      rot=(0, 0, a), m=leaf, bevel=0.004))
    return P
simple('Dead_Plant', dead_plant(), 'decor', 'dead potted plant, drooping brown leaves, 18 cm pot')

# trash / debris
P = [lathe([(0, 0), (0.11, 0), (0.16, 0.08), (0.17, 0.2), (0.13, 0.32), (0.05, 0.38), (0.025, 0.42), (0, 0.42)], bagm, 8, close_top=True),
     cyl(0.03, 0.05, (0, 0, 0.45), m=bagm, seg=6),
     cube((0.05, 0.03, 0.04), (0, 0, 0.49), m=bagm, bevel=0.008)]
simple('Trash_Bag', P, 'prop', 'tied black trash bag, ~50 cm')
P = [cube((0.46, 0.32, 0.28), (0, 0, 0.16), rot=(0, 0, R(18)), m=card, bevel=0.004),
     cube((0.46, 0.04, 0.28), (0, -0.16, 0.16), rot=(R(-80), 0, R(18)), m=card)]  # open flap
simple('Cardboard_Scatter', P, 'prop', 'open cardboard box on its side')
# paper scatter (a few sheets)
P = []
rr = random.Random(4)
for i in range(6):
    P.append(cube((0.18, 0.12, 0.002), (rr.uniform(-0.25, 0.25), rr.uniform(-0.2, 0.2), 0.002 + i * 0.002),
                  rot=(0, 0, R(rr.uniform(-80, 80))), m=pap))
simple('Paper_Scatter', P, 'prop', 'loose paper sheets on the floor (~50 cm spread)')
# rubble pile
P = []
rr = random.Random(5)
for i in range(9):
    P.append(ico(rr.uniform(0.07, 0.16), (rr.uniform(-0.28, 0.28), rr.uniform(-0.22, 0.22), rr.uniform(0.05, 0.18)),
                 dirtg, 0, scale=(1, 1, rr.uniform(0.5, 0.9)), rot=(rr.uniform(0, 3), 0, rr.uniform(0, 3))))
simple('Debris_Pile', P, 'prop', 'concrete / tile rubble pile, ~60 cm across')

# ceiling: intact tile panel + broken skylight
simple('Ceiling_Tile_Panel', [cube((1.2, 1.2, 0.03), (0, 0, -0.015), m=ctile),
                               cube((1.24, 1.24, 0.02), (0, 0, 0.01), m=metal)],
       'structure', '1.2 m ceiling tile in a metal grid (grid face +Z). Place at ceiling height')
# hanging broken tile
P = [cube((1.2, 1.2, 0.03), (0, 0, -0.4), rot=(R(22), 0, R(8)), m=ctile),
     seg((0.5, 0.5, 0.0), (0.45, 0.4, -0.28), 0.006, m=metal, sides=4),
     seg((-0.4, 0.5, 0.0), (-0.35, 0.35, -0.22), 0.006, m=metal, sides=4)]
simple('Ceiling_Tile_Hanging', P, 'structure', 'dislodged ceiling tile hanging on two wires; anchor the wire tops at z=0')

# broken skylight: 3.2 x 3.2 frame, some panes missing, one hanging, shards on a crossbar
def skylight():
    P = []; W = 3.2; fw = 0.08
    # outer frame + mullions (2x2 panes)
    for (a, b, c, d) in ((-W/2, W/2, -W/2, -W/2 + fw), (-W/2, W/2, W/2 - fw, W/2),
                         (-W/2, -W/2 + fw, -W/2, W/2), (W/2 - fw, W/2, -W/2, W/2),
                         (-fw/2, fw/2, -W/2, W/2), (-W/2, W/2, -fw/2, fw/2)):
        P.append(cube((b - a, d - c, 0.1), ((a + b) / 2, (c + d) / 2, 0.0), m=metal))
    # three remaining dirty panes (one missing, one hanging)
    panes = [(-0.8, -0.8, True), (0.8, -0.8, True), (-0.8, 0.8, False), (0.8, 0.8, 'hang')]
    for x, y, st in panes:
        if st is False: continue
        if st is True:
            P.append(cube((1.44, 1.44, 0.012), (x, y, -0.02), m=gtex))
        else:
            P.append(cube((1.44, 1.44, 0.012), (x + 0.1, y, -0.55), rot=(R(28), 0, R(-10)), m=gtex))
            P.append(seg((x + 0.6, y + 0.6, 0.0), (x + 0.55, y + 0.5, -0.4), 0.008, m=metal, sides=4))
    # a few shards clinging to the empty opening
    rr = random.Random(9)
    for i in range(5):
        P.append(poly([Vector((-0.5 + rr.uniform(-0.3, 0.3), 0.5 + rr.uniform(-0.3, 0.3), -0.03)),
                       Vector((-0.5 + rr.uniform(-0.3, 0.3), 0.5 + rr.uniform(-0.3, 0.3), -0.03)),
                       Vector((-0.5 + rr.uniform(-0.3, 0.3), 0.5 + rr.uniform(-0.3, 0.3), -0.03))],
                      [(0, 1, 2)], gdirty, solidify=0.004))
    return simple('Skylight_Broken', P, 'structure', '3.2 m square skylight, one pane missing, one hanging. Frame sits in the ceiling (frame centre at z=0, glass below)')
skylight()

# flicker fluorescent — 1.2 m tube in a cage/housing, emission keyed
def flicker_light():
    lit = emit_mat('M_FlickerTube', (0.95, 0.92, 0.75), 3.5)
    P = [cube((1.28, 0.18, 0.06), (0, 0, 0.04), m=metal),
         cyl(0.03, 1.16, (0, 0, 0.0), (0, R(90), 0), lit, 8),
         cube((1.2, 0.16, 0.01), (0, 0, 0.07), m=metal)]
    o = simple('Flicker_Light', P, 'lighting',
               '1.2 m fluorescent with a baked irregular flicker (loops every 40 frames). Housing sits against the ceiling (tube faces -Z). Add a point/area light and key it if you want the scene to pulse too')
    # keyframe the emit mat
    b = lit.node_tree.nodes['Principled BSDF']; inp = b.inputs['Emission Strength']
    r = random.Random(21); f = 1; on = True; period = 40
    while f <= period:
        inp.default_value = 5.5 if on else 0.2
        inp.keyframe_insert('default_value', frame=f)
        step = r.choice([1, 1, 2, 3, 10, 14] if on else [1, 1, 2, 3, 5])
        f += step
        if r.random() < (0.3 if on else 0.55): on = not on
    inp.default_value = 5.5; inp.keyframe_insert('default_value', frame=period)
    if lit.animation_data and lit.animation_data.action:
        for fc in lit.animation_data.action.fcurves:
            m = fc.modifiers.new(type='CYCLES'); m.mode_after = 'REPEAT'; m.mode_before = 'REPEAT'
            for k in fc.keyframe_points: k.interpolation = 'CONSTANT'
    return o
flicker_light()

# graffiti decals (thin planes, origin at the bottom centre, facing -Y)
def decal(name, tex, w, h, note):
    m = tmat(name, tex, 1, alpha=True, interp='Linear')
    o = fit_uv(cube((w, 0.012, h), (0, 0, h / 2), m=m), 'xz')
    return simple(name, [o], 'decor', note)

decal('Graffiti_DeadMall', 'v4_graffiti_dead', 2.4, 1.2, 'DEAD MALL spray decal, 2.4 x 1.2 m, faces -Y, origin at the bottom centre. Place 2 mm off a wall')
decal('Graffiti_Run', 'v4_graffiti_run', 1.4, 0.7, 'RUN spray decal, 1.4 x 0.7 m, faces -Y, origin at the bottom centre')
decal('Graffiti_NoExit', 'v4_graffiti_noexit', 1.8, 0.9, 'NO EXIT spray decal, 1.8 x 0.9 m, faces -Y, origin at the bottom centre')

# a fallen directory / tipped sign for dressing
P = [cube((0.12, 0.08, 0.9), (0, 0, 0.08), rot=(0, R(78), R(20)), m=metal),
     fit_uv(cube((0.9, 0.04, 0.7), (0.15, -0.05, 0.22), rot=(0, R(78), R(20)), m=T('M_Dir2', 'v4_mall_directory', 1)))]
simple('Mall_Directory_Fallen', P, 'decor', 'knocked-over mall directory, grounded')

items = default_items()
# slightly more distant views for the big pieces
BIG = {'Mall_Floor', 'Mall_Wall', 'Mall_Upper_Floor', 'Mall_Column_Tall', 'Escalator_Broken', 'Fountain_Dead',
       'Skylight_Broken', 'Storefront_Shoes', 'Storefront_Games', 'Storefront_Candy', 'Storefront_Tech'}
for it in items:
    if it['label'] in BIG: it['view'] = (0.8, -1.0, 0.45); it['pad'] = 1.15
    if it['label'].startswith('Graffiti') or it['label'].startswith('Sign_'): it['view'] = (0.2, -1, 0.1)
    if it['label'] == 'Flicker_Light': it['view'] = (0.4, -1, -0.6)

finish_pack(PACK, items, 'Realistic low-poly: Abandoned Mall',
            'Two-level abandoned shopping mall kit: dirty tile floors, 4.4 m walls, shuttered storefronts (Shoes, Games, Candy, Tech), a broken escalator that climbs 4.4 m, a dry fountain, overturned bench, dead plant, trash and rubble, a broken skylight, hanging ceiling tile, flickering fluorescent (looping 40-frame emit), and graffiti decals (DEAD MALL, RUN, NO EXIT). '
            'Assemble a corridor by tiling Mall_Floor, lining Storefront_* on both sides, standing Mall_Column_Tall in the atrium, placing Mall_Upper_Floor at z=4.4 with Mall_Railing on the atrium edge, and dropping Skylight_Broken in the ceiling. Escalator_Broken top landing meets the upper floor at y=7.8, z=4.4.',
            usage=["fl = V.append_asset('real_abandoned_mall', 'Mall_Floor', (0, 0, 0))",
                   "V.append_asset('real_abandoned_mall', 'Storefront_Shoes', (0, 4, 0))",
                   "V.append_asset('real_abandoned_mall', 'Escalator_Broken', (1.5, -2, 0))",
                   "V.append_asset('real_abandoned_mall', 'Mall_Upper_Floor', (0, 3, 4.4))",
                   "V.append_asset('real_abandoned_mall', 'Flicker_Light', (0, 0, 4.3))  # emission flicker is already keyed"],
            cols=6)
