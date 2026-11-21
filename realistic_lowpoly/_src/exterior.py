# Realpoly exterior: single-story suburban house, lawn, sidewalk, street, driveway, trees, bushes, porch step, mailbox, fence, sky.
import sys; sys.path.insert(0, '/workspace/assets_realpoly/_src')
from rplib import *
from rplib import _obj
reset()
PACK = 'exterior'
SID = tmat('Siding', 'siding_grey', 2.0); SHG = tmat('Shingles', 'shingles_dark', 2.0); TRIM = tmat('TrimWhite', 'trim_white', 0.5)
CON = tmat('Concrete', 'concrete_step', 1.0); GLS = tmat('HouseGlass', 'glass_dark', 1.4, rough=0.3); DOOR = tmat('FrontDoor', 'door_red', 0.6)
GAR = tmat('GarageDoor', 'garage_white', 0.8); SHT = tmat('Shutter', 'mailbox_black', 0.5, tint=(1.6, 1.7, 1.8))

def house():
    W, Dp, base, wall_h = 12.0, 8.0, 0.3, 2.6
    eave = base + wall_h; pitch = R(24); ridge = eave + Dp / 2 * math.tan(pitch); ov = 0.45
    fy = -Dp / 2
    P = [cube((W + 0.1, Dp + 0.1, base), (0, 0, base / 2), m=CON), cube((W, Dp, wall_h), (0, 0, base + wall_h / 2), m=SID)]
    for sx in (1, -1):   # gable triangles
        P.append(poly([(sx * W / 2, -Dp / 2, eave), (sx * W / 2, Dp / 2, eave), (sx * W / 2, 0, ridge)], [(0, 1, 2) if sx > 0 else (2, 1, 0)], SID))
    zr = lambda y: eave + (Dp / 2 - abs(y)) * math.tan(pitch)
    for sy in (1, -1):   # roof slabs (with overhang)
        y0 = sy * (Dp / 2 + ov); z0 = eave - ov * math.tan(pitch)
        vs = [(-W / 2 - ov, y0, z0), (W / 2 + ov, y0, z0), (W / 2 + ov, 0, ridge), (-W / 2 - ov, 0, ridge)]
        o = poly(vs, [(0, 1, 2, 3) if sy < 0 else (3, 2, 1, 0)], SHG, solidify=0.0)
        bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=-0.12)
        bm.normal_update(); box_uv(bm, 2.0); bm.to_mesh(o.data); bm.free()
        P.append(o)
        P.append(cube((W + 2 * ov + 0.02, 0.14, 0.18), (0, sy * (Dp / 2 + ov + 0.04), z0 - 0.06), m=TRIM))   # fascia/gutter
    P.append(cube((0.25, W + 2 * ov, 0.12), (0, 0, ridge + 0.02), (0, 0, R(90)), SHG))                    # ridge cap
    def window(cx, cz, w=1.4, h=1.3, face='front'):
        Q = []
        Q.append(cube((w, 0.03, h), (cx, fy - 0.015, cz), m=GLS))
        for s in (1, -1):
            Q.append(cube((0.09, 0.07, h + 0.18), (cx + s * (w / 2 + 0.045), fy - 0.035, cz), m=TRIM))
            Q.append(cube((0.42, 0.04, h + 0.1), (cx + s * (w / 2 + 0.3), fy - 0.02, cz), m=SHT))
        Q.append(cube((w + 0.18, 0.07, 0.09), (cx, fy - 0.035, cz + h / 2 + 0.045), m=TRIM))
        Q.append(cube((w + 0.3, 0.12, 0.06), (cx, fy - 0.06, cz - h / 2 - 0.03), m=TRIM))
        Q.append(cube((0.04, 0.045, h), (cx, fy - 0.03, cz), m=TRIM)); Q.append(cube((w, 0.045, 0.04), (cx, fy - 0.03, cz + 0.1), m=TRIM))
        if face == 'side':
            for q in Q:
                q.data.transform(Matrix.Translation((-cx, -fy, 0))); q.data.transform(Matrix.Rotation(R(-90), 4, 'Z'))
                q.data.transform(Matrix.Translation((-W / 2, cx, 0)))
        return Q
    for cx in (-4.4, -2.0): P += window(cx, base + 1.55)
    for cy in (-1.8, 1.8): P += window(cy, base + 1.55, face='side')
    # front door + trim + light
    P.append(cube((1.0, 0.05, 2.1), (0.2, fy - 0.025, base + 1.05), m=DOOR))
    for (x, z, w, h) in ((0.2 - 0.24, base + 1.6, 0.36, 0.6), (0.2 + 0.24, base + 1.6, 0.36, 0.6), (0.2 - 0.24, base + 0.6, 0.36, 0.8), (0.2 + 0.24, base + 0.6, 0.36, 0.8)):
        P.append(cube((w, 0.015, h), (x, fy - 0.055, z), m=DOOR, bevel=0.005))
    for s in (1, -1): P.append(cube((0.1, 0.08, 2.2), (0.2 + s * 0.55, fy - 0.04, base + 1.1), m=TRIM))
    P.append(cube((1.2, 0.08, 0.1), (0.2, fy - 0.04, base + 2.15), m=TRIM))
    P.append(ball(0.035, (0.55, fy - 0.08, base + 1.0), tmat('Knob', 'metal_brass', 0.2, rough=0.45), 8, 6))
    P.append(cube((0.12, 0.12, 0.22), (-0.55, fy - 0.08, base + 1.85), m=tmat('PorchLight', 'lamp_shade', 0.3, emit=0.8)))
    # garage door
    P.append(cube((4.6, 0.05, 2.2), (3.4, fy - 0.025, base - 0.3 + 1.1 + 0.0), m=GAR))
    for i in range(1, 4): P.append(cube((4.6, 0.012, 0.025), (3.4, fy - 0.056, (base - 0.3) + i * 0.55), m=tmat('Groove', 'mailbox_black', 0.5, tint=(4, 4, 4))))
    for s in (1, -1): P.append(cube((0.1, 0.08, 2.3), (3.4 + s * 2.35, fy - 0.04, 1.15), m=TRIM))
    P.append(cube((4.8, 0.08, 0.1), (3.4, fy - 0.04, 2.3), m=TRIM))
    o = join(P, 'House_Suburban')
    return register('House_Suburban', o, 'building', 'single-story grey-siding ranch house 12x8 m, gable roof (ridge 4.7 m), front (-Y): 2 shuttered windows, red door at x=0.2, garage x=3.4 (ref c)')
house()

def ground(name, tex, tile, w, d, note, z=0.0, thick=0.0, rough=0.95):
    m = tmat(name, tex, tile, rough=rough)
    if thick:
        o = cube((w, d, thick), (0, 0, z - thick / 2), m=m)
        o.name = name; set_origin(o, point=(0, 0, 0))
    else:
        o = poly([(-w / 2, -d / 2, z), (w / 2, -d / 2, z), (w / 2, d / 2, z), (-w / 2, d / 2, z)], [(0, 1, 2, 3)], m); o.name = name
    return register(name, o, 'ground', note)
ground('Lawn_Tile', 'grass', 1.5, 8, 8, '8x8 m grass at z=0')
ground('Sidewalk', 'sidewalk', 1.5, 8, 1.5, '8x1.5 m concrete sidewalk, top z=0.02', 0.02, 0.1)
ground('Driveway', 'concrete_step', 2.5, 3.6, 6, '3.6x6 m concrete driveway, top z=0.02', 0.02, 0.1)
ground('Mulch_Bed', 'mulch', 0.8, 3, 1.2, '3x1.2 m mulch flower bed, top z=0.03', 0.03, 0.06)

def street():
    A_ = tmat('Asphalt', 'asphalt', 2.0); P = [poly([(-4, -3.5, -0.15), (4, -3.5, -0.15), (4, 3.5, -0.15), (-4, 3.5, -0.15)], [(0, 1, 2, 3)], A_)]
    for s in (1, -1): P.append(cube((8, 0.15, 0.17), (0, s * 3.575, -0.065), m=CON))
    o = join(P, 'Street', origin=None); set_origin(o, point=(0, 0, 0))
    return register('Street', o, 'ground', '8 m long x 7 m wide asphalt street sunk 0.15 m, with curbs both sides (curb tops z=0.02)')
street()

BK = tmat('Bark', 'bark', 0.8); LV = tmat('LeavesTree', 'leaves_tree', 1.2); LB = tmat('LeavesBush', 'leaves_bush', 0.6)
def jitter(o, amt, seed):
    rr = random.Random(seed)
    for v in o.data.vertices: v.co += Vector((rr.uniform(-amt, amt), rr.uniform(-amt, amt), rr.uniform(-amt, amt)))
    return o
def tree(name, h, crown, seed, note):
    rr = random.Random(seed)
    P = [seg((0, 0, 0), (0, 0, h * 0.55), 0.17 * h / 6, 0.1 * h / 6, BK, 7)]
    for i in range(3):
        a = i * 2.1 + rr.uniform(-0.3, 0.3)
        P.append(seg((0, 0, h * 0.42), (math.cos(a) * crown * 0.45, math.sin(a) * crown * 0.45, h * 0.62), 0.06 * h / 6, 0.035 * h / 6, BK, 5))
    P.append(jitter(ico(crown * 0.62, (0, 0, h * 0.68), LV, 1, (1, 1, 0.85)), crown * 0.08, seed))
    for i in range(5):
        a = i * 1.26 + rr.uniform(-0.3, 0.3); r = crown * rr.uniform(0.35, 0.5)
        P.append(jitter(ico(crown * rr.uniform(0.36, 0.46), (math.cos(a) * r, math.sin(a) * r, h * rr.uniform(0.6, 0.78)), LV, 1, (1, 1, 0.85)), crown * 0.06, seed + i))
    return register(name, join(P, name), 'plant', note)
tree('Tree_Maple', 6.5, 4.2, 1, 'broadleaf tree 6.5 m, faceted leaf crown')
tree('Tree_Small', 3.6, 2.4, 2, 'young street tree 3.6 m')
def pine():
    P = [seg((0, 0, 0), (0, 0, 1.2), 0.15, 0.12, BK, 6)]
    for i, (r, z) in enumerate(((1.5, 0.8), (1.2, 2.0), (0.85, 3.1), (0.5, 4.0))):
        P.append(jitter(cyl(r, 1.5, (0, 0, z + 0.75), m=LV, seg=7, r2=0.05), 0.08, 10 + i))
    return register('Tree_Pine', join(P, 'Tree_Pine'), 'plant', 'conifer 5.5 m')
pine()
def bush(name, parts, seed, note):
    rr = random.Random(seed); P = []
    for (x, y, r) in parts:
        P.append(jitter(ico(r, (x, y, r * 0.75), LB, 1, (1, 1, 0.8)), r * 0.12, seed + int(x * 10)))
    return register(name, join(P, name), 'plant', note)
bush('Bush_Round', [(0, 0, 0.55)], 3, 'round shrub ~0.9 m')
bush('Bush_Row', [(-0.8, 0, 0.5), (0, 0.05, 0.58), (0.8, -0.03, 0.5)], 4, 'row of 3 shrubs, 2.4 m wide (foundation planting)')
def hedge():
    o = jitter(cube((2.4, 0.6, 1.0), (0, 0, 0.5), m=LB, bevel=0.12, bseg=1), 0.04, 9); o.name = 'Hedge'
    return register('Hedge', o, 'plant', 'boxy hedge 2.4x0.6x1 m')
hedge()

def porch_step():
    P = [cube((1.6, 0.9, 0.17), (0, 0, 0.085), m=CON), cube((1.6, 0.5, 0.17), (0, 0.2, 0.255), m=CON)]
    return register('Porch_Step', join(P, 'Porch_Step'), 'building', '2-step concrete stoop 1.6 m wide, top z=0.34; back edge (+Y) goes against the house at the door')
porch_step()
def mailbox():
    MB = tmat('Mailbox', 'mailbox_black', 0.3, rough=0.6)
    P = [cube((0.09, 0.09, 1.05), (0, 0, 0.525), m=tmat('Post', 'fence_wood', 0.6)),
         cube((0.2, 0.5, 0.17), (0, 0, 1.135), m=MB, bevel=0.02),
         cube((0.02, 0.05, 0.15), (0.11, 0.15, 1.2), m=tmat('Flag', 'plastic_red', 0.1))]
    return register('Mailbox', join(P, 'Mailbox'), 'prop', 'curbside mailbox on a wooden post')
mailbox()
def fence():
    FW = tmat('FenceWood', 'fence_wood', 0.8); P = []
    for i in range(16): P.append(cube((0.14, 0.02, 1.8), (-1.2 + 0.075 + i * 0.15, 0, 0.9), m=FW))
    for z in (0.35, 1.45): P.append(cube((2.4, 0.04, 0.09), (0, 0.03, z), m=FW))
    for s in (1, -1): P.append(cube((0.09, 0.09, 1.9), (s * 1.2, 0.045, 0.95), m=FW))
    return register('Fence_Wood', join(P, 'Fence_Wood'), 'building', '2.4 m privacy fence panel, 1.8 m tall')
fence()
def sky():
    m = tmat('SkyCard', 'sky', 1, rough=1, emit=1.0)
    bm = bmesh.new(); rows = []
    for i in range(13):
        a = R(-60 + i * 10); rows.append((bm.verts.new((math.sin(a) * 40, math.cos(a) * 40, -2)), bm.verts.new((math.sin(a) * 40, math.cos(a) * 40, 26))))
    ul = bm.loops.layers.uv.new('UVMap')
    for i in range(12):
        f = bm.faces.new((rows[i][0], rows[i + 1][0], rows[i + 1][1], rows[i][1]))
        for l, uv in zip(f.loops, ((i / 12, 0), ((i + 1) / 12, 0), ((i + 1) / 12, 1), (i / 12, 1))): l[ul].uv = uv
    o = _obj(bm, m, uv=None); o.name = 'Sky_Backdrop'; o['rp_nobounds_hint'] = 1
    set_origin(o, point=(0, 0, 0))
    return register('Sky_Backdrop', o, 'sky', 'curved emissive sky card (radius 40 m, 28 m tall) - the camera sits at its centre (origin), looking +Y')
sky()

organize(PACK, gap=1.0)
save_export(PACK)
render_tiles(PACK, default_items(), res=320, view=(0.6, -1.0, 0.45))
