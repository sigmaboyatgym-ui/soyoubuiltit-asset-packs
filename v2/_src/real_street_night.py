# Realistic low-poly street at night: road, sidewalk + curb, streetlights, lit house facade, parked car (tinted), hydrant, bins, signs.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from envkit import *
reset(); PACK = 'real_street_night'
asph = T('SN_Asphalt', 'v3_asphalt_night', 1.0); walk = T('SN_Sidewalk', 'v3_sidewalk', 1.0); curb = T('SN_Curb', 'v3_curb', 0.5); line_y = T('SN_LineY', 'v2_paint_yellow', 0.5); line_w = T('SN_LineW', 'v2_paint_white', 0.5)
pole = T('SN_Pole', 'v3_metal_pole', 0.4); lampg = emit_mat('SN_StreetGlow', (1.0, 0.78, 0.45), 6.0); brick = T('SN_Brick', 'v3_brick_dark', 1.0); trim = T('SN_Trim', 'v3_paint_trim', 1)
win_lit = T('SN_WinLit', 'v3_window_lit', 1, emit=1.4); win_blue = T('SN_WinBlue', 'v3_window_lit_blue', 1, emit=1.0); win_dark = T('SN_WinDark', 'v3_glass_tint', 1)
door_m = T('SN_Door', 'v3_paint_green_dark', 0.6); roof = T('SN_Roof', 'v3_shingles', 1.0); hyd = T('SN_Hydrant', 'v3_paint_hydrant', 0.3); binm = T('SN_Bin', 'v3_bin_green', 0.4)
binb = T('SN_BinBlue', 'v3_bin_blue', 0.4); blk = T('SN_Black', 'v2_plastic_black', 0.3); steel = T('SN_Steel', 'v2_steel', 0.3); stop = T('SN_Stop', 'v3_sign_stop', 1); street = T('SN_StreetSign', 'v3_sign_street', 1)
car_m = T('SN_CarPaint', 'v2_car_silver', 1); tint = T('SN_Tint', 'v3_glass_tint', 1); tire = T('SN_Tire', 'v2_tire', 0.3); chrome = T('SN_Chrome', 'v2_chrome', 0.3)
hl = emit_mat('SN_Headlight', (1, 0.95, 0.85), 0.6); tl = emit_mat('SN_Taillight', (0.8, 0.05, 0.03), 0.8); porch = emit_mat('SN_PorchGlow', (1, 0.8, 0.5), 3)
# road 8 m along X, 7 m wide (y -3.5..3.5), top z=0
P = [cube((8, 7, 0.1), (0, 0, -0.05), m=asph)] + [cube((1.5, 0.12, 0.004), (-3 + i * 3, 0, 0.002), m=line_y) for i in range(3)]
P += [cube((8, 0.1, 0.004), (0, s * 3.2, 0.002), m=line_w) for s in (-1, 1)]
simple('Road_Segment', P, 'structure', '8 x 7 m two-lane asphalt road, top z=0, dashed centre line; tile along X')
P = [cube((8, 2.4, 0.15), (0, 0, 0.075), m=walk), cube((8, 0.18, 0.16), (0, -1.29, 0.08), m=curb)]
simple('Sidewalk_Curb', P, 'structure', '8 x 2.4 m sidewalk with curb (top z=0.15), curb edge at y=-1.38 (put at road edge y=+3.5+1.38)')
P = [cyl(0.11, 0.3, (0, 0, 0.15), m=pole, seg=8), cyl(0.07, 5.6, (0, 0, 3.0), m=pole, seg=8, r2=0.05)]
P += [seg((0, 0, 5.75), (0, -0.6, 6.05), 0.045, m=pole, sides=6), seg((0, -0.6, 6.05), (0, -1.5, 6.1), 0.04, m=pole, sides=6)]
P += [cube((0.32, 0.6, 0.12), (0, -1.65, 6.08), m=pole, bevel=0.02), cube((0.26, 0.5, 0.02), (0, -1.65, 6.012), m=lampg)]
simple('Streetlight', P, 'lighting', '6.2 m streetlight; glowing head at local (0,-1.65,6.0) facing down (add a spot/point light ~2000 W there). Arm reaches -Y')
# lit house facade 8 x 6
P = wall(8, 5.6, brick, t=0.2, hole=None)
P = [p for p in P]
def win(x, z, w, h, m):
    return window_frame(x - w / 2, x + w / 2, z, z + h, 0.22, trim, m, sill_m=trim)
for (x, z, m) in ((-2.6, 0.9, win_lit), (2.6, 0.9, win_dark), (-2.6, 3.4, win_blue), (0, 3.4, win_dark), (2.6, 3.4, win_lit)):
    P += win(x, z, 1.1, 1.5, m)
P += [cube((1.0, 0.1, 2.2), (0, -0.12, 1.1), m=door_m), cube((1.2, 0.16, 0.12), (0, -0.12, 2.26), m=trim), cyl(0.03, 0.03, (0.35, -0.18, 1.05), (R(90), 0, 0), steel, 8)]
P += [cube((0.12, 0.1, 0.22), (0.75, -0.15, 2.0), m=blk), cube((0.08, 0.06, 0.12), (0.75, -0.2, 1.96), m=porch)]
P += [cube((8.4, 0.4, 0.15), (0, -0.2, 5.65), m=trim)]
rf = extrude_profile([(-4.3, 0), (4.3, 0), (0, 2.2)], 0.25, roof); rf.data.transform(Matrix.Rotation(R(90), 4, 'X')); rf.data.transform(Matrix.Translation((0, 0.12, 5.72))); P.append(rf)
simple('House_Facade_Night', P, 'structure', '8 m brick house front, 2 floors: warm-lit + TV-blue windows (emissive), dark windows, door with porch lamp; front y=-0.1')
# parked car (hatchback), tinted matte windows
prof = [(-1.95, 0.32), (-2.0, 0.6), (-1.95, 0.84), (-1.55, 0.92), (-0.9, 0.96), (-0.55, 1.38), (0.75, 1.42), (1.15, 1.25), (1.9, 0.95), (2.0, 0.6), (1.96, 0.32)]
body = extrude_profile(prof, 1.72, car_m, rot=(0, 0, R(-90)))
bm = bmesh.new(); bm.from_mesh(body.data); bmesh.ops.bevel(bm, geom=[e for e in bm.edges], offset=0.03, segments=1, affect='EDGES', clamp_overlap=True); bm.to_mesh(body.data); bm.free()
P = [body]
def gq(pts): return fit_uv(poly(pts, [(0, 1, 2, 3)], tint, solidify=0.006), 'yz')
for s in (-1, 1):
    x = s * 0.866
    P.append(gq([(x, 1.1, 1.0), (x, -0.85, 1.0), (x, -0.5, 1.36), (x, 0.73, 1.38)]))
    P.append(cube((0.012, 0.05, 0.38), (x * 1.004, 0.1, 1.18), m=blk))
P.append(fit_uv(poly([(-0.78, -0.9, 0.98), (0.78, -0.9, 0.98), (0.78, -0.52, 1.36), (-0.78, -0.52, 1.36)], [(0, 1, 2, 3)], tint, solidify=0.006), 'xz'))
P.append(fit_uv(poly([(-0.76, 1.85, 0.97), (-0.76, 1.16, 1.24), (0.76, 1.16, 1.24), (0.76, 1.85, 0.97)], [(0, 1, 2, 3)], tint, solidify=0.006), 'xz'))
for s in (-1, 1):
    P += [cube((0.3, 0.02, 0.1), (s * 0.6, -2.0, 0.72), m=hl), cube((0.3, 0.02, 0.12), (s * 0.62, 1.99, 0.78), m=tl), cube((0.1, 0.12, 0.06), (s * 0.94, -0.85, 1.02), m=blk)]
    for y in (-1.3, 1.3): P += wheel(0.32, 0.21, tire, chrome, (s * 0.76, y, 0.32), axis='x')
P += [cube((1.7, 0.08, 0.14), (0, -2.02, 0.4), m=blk), cube((1.7, 0.08, 0.14), (0, 2.0, 0.42), m=blk)]
simple('Parked_Car', P, 'vehicle', '4 m hatchback, nose -Y, dark matte tinted windows, dim lights; wheels r=0.32')
P = [cyl(0.13, 0.08, (0, 0, 0.04), m=hyd, seg=8), cyl(0.1, 0.5, (0, 0, 0.33), m=hyd, seg=8), cyl(0.12, 0.05, (0, 0, 0.6), m=hyd, seg=8), ball(0.1, (0, 0, 0.62), m=hyd, seg=8, rings=5, half=True),
     cyl(0.02, 0.04, (0, 0, 0.74), m=hyd, seg=5)]
for a in (0, 90, 180):
    d = Vector((math.cos(R(a)), math.sin(R(a)) * 0 - (1 if a == 90 else 0) * 0, 0)) if a != 90 else Vector((0, -1, 0))
    P.append(cyl(0.045, 0.08, Vector((0, 0, 0.42)) + d * 0.12, (0, R(90), 0) if a != 90 else (R(90), 0, 0), hyd, 6))
simple('Fire_Hydrant', P, 'prop', '0.76 m red fire hydrant')
def bin_(m, name):
    P = [cube((0.6, 0.7, 0.95), (0, 0, 0.5), m=m, taper=(0.92, 0.92)), cube((0.66, 0.78, 0.06), (0, 0.02, 1.0), m=m, bevel=0.01), cube((0.6, 0.06, 0.04), (0, 0.4, 0.98), m=blk)]
    P += [cyl(0.1, 0.06, (s * 0.25, 0.32, 0.1), (0, R(90), 0), blk, 10) for s in (-1, 1)]
    return simple(name, P, 'prop', '1 m wheelie bin, lid hinge at +Y')
bin_(binm, 'Trash_Bin'); bin_(binb, 'Recycling_Bin')
P = [cyl(0.03, 2.6, (0, 0, 1.3), m=steel, seg=6), fit_uv(cyl(0.38, 0.02, (0, -0.04, 2.25), (R(90), 0, R(22.5)), stop, 8), 'xz'), fit_uv(cube((0.9, 0.02, 0.22), (0, 0, 2.75), m=street)), cube((0.06, 0.06, 0.06), (0, 0, 2.63), m=steel)]
simple('Stop_Sign', P, 'prop', 'stop sign + MAPLE ST street sign, 2.9 m')
P = [cube((1.6, 0.6, 0.05), (0, 0, 0.45), m=T('SN_Wood', 'v2_wood_cedar', 0.5))] + [cube((0.06, 0.55, 0.45), (s * 0.7, 0, 0.225), m=pole) for s in (-1, 1)] + [cube((1.6, 0.05, 0.4), (0, 0.28, 0.75), rot=(R(-10), 0, 0), m=T('SN_Wood', 'v2_wood_cedar', 0.5))]
simple('Park_Bench', P, 'furniture', '1.6 m bench, seat z=0.475, faces -Y')
P = [cyl(0.15, 0.85, (0, 0, 0.425), m=binm, seg=10), cyl(0.16, 0.04, (0, 0, 0.87), m=blk, seg=10)]
simple('Street_Litter_Bin', P, 'prop', 'small street litter bin')
P = [cube((0.6, 0.6, 0.003), (0, 0, 0.0015), m=T('SN_Manhole', 'v2_steel_dark', 0.3))]
P = [cyl(0.32, 0.01, (0, 0, 0.005), m=T('SN_Manhole', 'v2_steel_dark', 0.3), seg=14)]
simple('Manhole_Cover', P, 'prop', '64 cm manhole cover')
finish(PACK)
