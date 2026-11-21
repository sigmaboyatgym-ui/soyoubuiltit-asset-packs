import sys; sys.path.insert(0, '/workspace/assets_lowpoly/_src')
from lplib import *
reset()
wallm = mat('Wall_Paint', (0.82, 0.74, 0.6), 0.9); wall2 = mat('Wall_Paint_Teal', (0.35, 0.6, 0.6), 0.9)
trim = mat('Trim_White', (0.92, 0.9, 0.85), 0.6); plank1 = mat('Floor_Wood', (0.55, 0.34, 0.17), 0.7); plank2 = mat('Floor_Wood2', (0.47, 0.28, 0.13), 0.7)
ceil = mat('Ceiling', (0.88, 0.87, 0.84), 0.95); doorm = mat('Door_Wood', (0.6, 0.38, 0.2), 0.7); metal = mat('Metal', (0.7, 0.7, 0.72), 0.3, 0.9)
glass = mat('Glass', (0.6, 0.8, 0.95), 0.05, alpha=0.3); blinds = mat('Blinds', (0.95, 0.93, 0.88), 0.6)
fabric = mat('Couch_Fabric', (0.85, 0.42, 0.15), 0.9); fabric2 = mat('Couch_Cushion', (0.92, 0.55, 0.22), 0.9); dark = mat('Dark', (0.05, 0.05, 0.06), 0.5)
fridge = mat('Fridge_White', (0.9, 0.92, 0.93), 0.35); board = mat('Board_Plywood', (0.72, 0.55, 0.33), 0.8); board2 = mat('Board_Old', (0.5, 0.38, 0.24), 0.85)
nail = mat('Nail', (0.4, 0.4, 0.42), 0.3, 0.9); wax = mat('Candle_Wax', (0.97, 0.94, 0.85), 0.6); flame = mat('Candle_Flame', (1.0, 0.65, 0.2), 0.3, emit=12.0)
yellow = mat('Flashlight_Yellow', (1.0, 0.75, 0.05), 0.4); beam = mat('Flashlight_Lens', (1.0, 0.95, 0.8), 0.1, emit=8.0)
tabletop = mat('Table_Wood', (0.68, 0.45, 0.25), 0.6); tvscreen = mat('TV_Screen', (0.05, 0.07, 0.1), 0.15)
H, T = 2.7, 0.15
def J(parts, n, cat='prop', note=''):
    return register(n, join(parts, n), cat, note)
def wallpiece(n, m, hole=None, note=''):
    """hole: (x_center, z_bottom, w, h)"""
    P = []
    if hole is None:
        P.append(cube((2.0, T, H), (0, 0, H / 2), m=m))
    else:
        hx, hz, hw, hh = hole
        x0, x1 = hx - hw / 2, hx + hw / 2
        P.append(cube((x0 + 1.0, T, H), ((x0 - 1.0) / 2, 0, H / 2), m=m))
        P.append(cube((1.0 - x1, T, H), ((x1 + 1.0) / 2, 0, H / 2), m=m))
        P.append(cube((hw, T, H - hz - hh), (hx, 0, (hz + hh + H) / 2), m=m))
        if hz > 0: P.append(cube((hw, T, hz), (hx, 0, hz / 2), m=m))
        for s in (-1, 1):  # casing
            P.append(cube((0.07, T + 0.04, hh + 0.07), (hx + s * (hw / 2 + 0.035), 0, hz + hh / 2), m=trim))
        P.append(cube((hw + 0.14, T + 0.04, 0.07), (hx, 0, hz + hh + 0.035), m=trim))
        if hz > 0: P.append(cube((hw + 0.2, T + 0.1, 0.05), (hx, -0.02, hz - 0.025), m=trim))
    # baseboards both sides (skip door gap)
    segs = [(-1.0, 1.0)] if not hole or hole[1] > 0 else [(-1.0, hole[0] - hole[2] / 2 - 0.07), (hole[0] + hole[2] / 2 + 0.07, 1.0)]
    for a, b in segs:
        if b - a > 0.01:
            for y in (-1, 1): P.append(cube((b - a, 0.02, 0.1), ((a + b) / 2, y * (T / 2 + 0.01), 0.05), m=trim))
    return J(P, n, 'modular', note or '2.0 x 0.15 x 2.7 m wall, centered on X')
wallpiece('Apt_Wall', wallm); wallpiece('Apt_Wall_Teal', wall2)
wallpiece('Apt_Wall_Door', wallm, (0, 0, 0.9, 2.1), '2 m wall with 0.9 x 2.1 m door opening (use Apt_Door)')
wallpiece('Apt_Wall_Window', wallm, (0, 0.9, 1.2, 1.2), '2 m wall with 1.2 x 1.2 m window opening at 0.9 m (use Apt_Window_Blinds)')
J([cube((0.2, 0.2, H), (0, 0, H / 2), m=wallm)], 'Apt_Wall_Corner', 'modular', '0.2 m corner post')
P = [cube((2.0, 0.2, 0.1), (0, -0.9 + i * 0.2, 0.05), m=(plank1 if i % 2 else plank2)) for i in range(10)]
J(P, 'Apt_Floor_2x2', 'modular', '2x2 m wood plank tile 0.1 thick')
J([cube((2.0, 2.0, 0.1), (0, 0, 0.05), m=ceil)], 'Apt_Ceiling_2x2', 'modular')
# door: origin at hinge (x=-0.45)
P = [cube((0.88, 0.045, 2.08), (0.44, 0, 1.04), m=doorm, bevel=0.005)]
for z in (0.55, 1.5): P.append(cube((0.6, 0.06, 0.7), (0.44, 0, z), m=mat('Door_Panel', (0.52, 0.32, 0.16), 0.7), bevel=0.01))
P += [ico(0.035, (0.8, -0.05, 1.0), metal, 1), ico(0.035, (0.8, 0.05, 1.0), metal, 1), cyl(0.01, 0.03, (0.62, -0.03, 1.55), (R(90), 0, 0), dark, 6)]
o = join(P, 'Apt_Door', origin=None); set_origin(o, point=(0, 0, 0)); register('Apt_Door', o, 'modular', 'origin on hinge edge, rotate Z to open')
P = [cube((1.2, 0.04, 1.2), (0, 0.03, 0.6), m=glass)]
for s in (-1, 1): P.append(cube((0.05, 0.08, 1.2), (s * 0.575, 0, 0.6), m=trim))
P += [cube((1.2, 0.08, 0.05), (0, 0, z), m=trim) for z in (0.025, 1.175, 0.6)]
P += [cube((1.16, 0.03, 0.035), (0, -0.07, 1.12 - i * 0.055), rot=(R(25), 0, 0), m=blinds) for i in range(12)]
P += [cube((1.2, 0.06, 0.06), (0, -0.07, 1.17), m=blinds), cube((1.18, 0.05, 0.03), (0, -0.07, 0.45), m=blinds)]
P += [cyl(0.004, 0.75, (x, -0.09, 0.82), m=blinds, seg=4) for x in (-0.5, 0.5)]
J(P, 'Apt_Window_Blinds', 'modular', '1.2 x 1.2 m window w/ half-drawn blinds; place in wall opening (base at 0.9 m)')
# furniture
P = [cube((2.0, 0.85, 0.42), (0, 0, 0.21 + 0.06), m=fabric, bevel=0.06, bseg=2), cube((2.0, 0.25, 0.55), (0, 0.32, 0.62), m=fabric, bevel=0.08, bseg=2)]
for s in (-1, 1): P.append(cube((0.22, 0.85, 0.62), (s * 0.95, 0, 0.37), m=fabric, bevel=0.08, bseg=2))
for x in (-0.42, 0.42): P.append(cube((0.82, 0.62, 0.16), (x, -0.08, 0.53), m=fabric2, bevel=0.06, bseg=2))
P += [cyl(0.03, 0.06, (x, y, 0.03), m=dark, seg=6) for x in (-0.9, 0.9) for y in (-0.35, 0.35)]
P += [cube((0.4, 0.15, 0.35), (0.6, 0.15, 0.75), rot=(R(-15), 0, R(10)), m=mat('Pillow_Teal', (0.2, 0.6, 0.6), 0.9), bevel=0.06, bseg=2)]
J(P, 'Couch', 'prop', '3-seat couch 2.0 m')
P = [cube((0.75, 0.7, 1.8), (0, 0, 0.9), m=fridge, bevel=0.05, bseg=2), cube((0.76, 0.02, 0.01), (0, -0.355, 1.2), m=dark)]
P += [cube((0.03, 0.04, 0.35), (0.3, -0.38, 1.45), m=metal), cube((0.03, 0.04, 0.5), (0.3, -0.38, 0.85), m=metal)]
P += [cube((0.08, 0.01, 0.08), (x, -0.355, z), m=mat('Magnet_' + str(i), c, 0.4)) for i, (x, z, c) in enumerate(((-0.15, 1.5, (1, 0.2, 0.2)), (0.0, 1.6, (0.2, 0.6, 1)), (-0.2, 0.9, (1, 0.8, 0.1))))]
P += [cube((0.18, 0.005, 0.24), (0.05, -0.355, 1.35), rot=(0, R(6), 0), m=mat('Paper', (0.97, 0.97, 0.95), 0.9))]
J(P, 'Fridge', 'prop', 'fridge 0.75 x 0.7 x 1.8 m, front -Y')
P = [cube((1.2, 0.8, 0.05), (0, 0, 0.75), m=tabletop, bevel=0.01)] + [cube((0.06, 0.06, 0.73), (x, y, 0.365), m=tabletop) for x in (-0.54, 0.54) for y in (-0.34, 0.34)]
J(P, 'Table', 'prop', 'kitchen table 1.2 x 0.8 x 0.75 m')
P = [cube((0.45, 0.45, 0.05), (0, 0, 0.45), m=tabletop, bevel=0.01), cube((0.45, 0.05, 0.5), (0, 0.2, 0.72), m=tabletop, bevel=0.01)] + [cube((0.04, 0.04, 0.45), (x, y, 0.225), m=tabletop) for x in (-0.2, 0.2) for y in (-0.2, 0.2)]
J(P, 'Chair', 'prop')
P = [cube((1.0, 0.06, 0.6), (0, 0, 0.32), m=dark, bevel=0.01), cube((0.94, 0.01, 0.54), (0, -0.032, 0.32), m=tvscreen), cube((0.3, 0.2, 0.02), (0, 0, 0.01), m=dark), cube((0.05, 0.05, 0.05), (0, 0, 0.03), m=dark)]
J(P, 'TV', 'prop', '42in flat TV on stand')
def boards(n, specs, note):
    P = []
    for (x, z, ang, L, m) in specs:
        P.append(cube((L, 0.025, 0.14), (x, 0, z), rot=(0, R(ang), 0), m=m))
        for dx in (-L / 2 + 0.08, L / 2 - 0.08):
            c, s_ = math.cos(R(ang)), math.sin(R(ang))
            P.append(cyl(0.01, 0.01, (x + dx * c, -0.017, z - dx * s_), (R(90), 0, 0), nail, 6))
    return J(P, n, 'prop', note)
boards('Barricade_Boards', [(0, 0.35, 8, 1.3, board), (0, 0.75, -12, 1.35, board2), (0, 1.1, 4, 1.3, board), (0.05, 1.45, -6, 1.25, board2)], 'nailed-board barricade 1.3 m wide; place against door/window (faces -Y)')
boards('Barricade_X', [(0, 0.7, 45, 1.6, board), (0, 0.7, -45, 1.6, board2)], 'X-boards for windows')
boards('Board_Single', [(0, 0.07, 0, 1.3, board)], 'single plywood board 1.3 m')
P = [cyl(0.022, 0.16, (0, 0, 0.08), m=yellow, seg=8), cyl(0.032, 0.05, (0, 0, 0.185), m=yellow, seg=8, r2=0.035), cyl(0.031, 0.005, (0, 0, 0.212), m=beam, seg=8),
     cube((0.012, 0.025, 0.03), (0, -0.022, 0.12), m=dark), cyl(0.024, 0.02, (0, 0, 0.0), m=dark, seg=8)]
o = join(P, 'Flashlight'); register('Flashlight', o, 'prop', 'upright flashlight, lens emissive at top (+Z); pair with a spot light')
def candle(h, x=0, y=0):
    return [cyl(0.025, h, (x, y, h / 2), m=wax, seg=8), cyl(0.002, 0.015, (x, y, h + 0.007), m=dark, seg=4), ico(1, (x, y, h + 0.03), flame, 1, (0.012, 0.012, 0.028))]
J(candle(0.15) + [cyl(0.045, 0.012, (0, 0, -0.006 + 0.006), m=metal, seg=10)], 'Candle', 'prop', 'lit candle (emissive flame; add warm point light ~10 W)')
P = candle(0.18, 0, 0) + candle(0.12, 0.06, 0.03) + candle(0.09, -0.05, 0.05) + candle(0.14, 0.02, -0.06)
J(P + [cyl(0.12, 0.015, (0, 0, 0.0075), m=mat('Plate', (0.6, 0.15, 0.1), 0.5), seg=12)], 'Candle_Cluster', 'prop')
J([cube((0.35, 0.25, 0.4), (0, 0, 0.2), m=mat('Cardboard', (0.72, 0.55, 0.35), 0.9), bevel=0.005), cube((0.36, 0.05, 0.005), (0, 0, 0.4), m=mat('Tape', (0.8, 0.7, 0.5), 0.4))], 'Box_Cardboard', 'prop')
P = [cyl(0.15, 0.03, (0, 0, 0.015), m=dark, seg=10), cyl(0.015, 1.4, (0, 0, 0.72), m=metal, seg=6), cyl(0.15, 0.25, (0, 0, 1.5), m=mat('Lampshade', (0.95, 0.88, 0.7), 0.8, emit=1.5), seg=10, r2=0.1)]
J(P, 'Floor_Lamp', 'prop', 'floor lamp with glowing shade')
J([cube((1.5, 2.0, 0.25), (0, 0, 0.125), m=mat('Mattress', (0.85, 0.85, 0.9), 0.9), bevel=0.05, bseg=2), cube((1.4, 1.2, 0.06), (0, -0.35, 0.27), m=mat('Duvet', (0.55, 0.3, 0.55), 0.9), bevel=0.03, bseg=2)], 'Mattress', 'prop', 'floor mattress (can stand on edge as barricade)')
organize('apartment', gap=0.4)
save_export('apartment')
render_tiles('apartment', default_items(), 'WORKBENCH', 400)
print('APARTMENT DONE', len(ASSETS))
