import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from toonkit import *
reset(); PACK = 'toon_vehicles'
tire = C('#2c2a2e'); hub = C('#d6dbe0'); glass = C('#2e3b50'); blk = C('#2c2a2e'); wht = C('#fbf8f1'); chrome = C('#c0c8d0'); hl = C('#fff4c0', 1.0); tl = C('#ff5a4a', 0.8)
def car_body(L, W, H, col, cabin=(0.42, 0.62), cab_h=0.42, nose_r=0.35, extra=None):
    """Rounded toon car: lower body + cabin; length along Y, nose at -Y."""
    P = [rbox((W, L, H * 0.5), (0, 0, 0.18 + H * 0.25), col, nose_r)]
    cy0 = -L / 2 + L * cabin[0] - L * 0.05; cy1 = -L / 2 + L * cabin[1] + L * 0.12
    P.append(rbox((W * 0.86, cy1 - cy0, cab_h), (0, (cy0 + cy1) / 2, 0.18 + H * 0.5 + cab_h / 2 - 0.02), col, 0.4))
    P.append(rbox((W * 0.875, (cy1 - cy0) * 1.03, cab_h * 0.62), (0, (cy0 + cy1) / 2, 0.18 + H * 0.5 + cab_h * 0.5), glass, 0.3))
    for s in (-1, 1):
        P.append(rbox((0.16, 0.04, 0.09), (s * W * 0.32, -L / 2 + 0.01, 0.18 + H * 0.33), hl, 0.4))
        P.append(rbox((0.14, 0.04, 0.08), (s * W * 0.34, L / 2 - 0.01, 0.18 + H * 0.35), tl, 0.4))
    P.append(rbox((W * 0.78, 0.08, 0.1), (0, -L / 2 + 0.03, 0.24), chrome, 0.4)); P.append(rbox((W * 0.78, 0.08, 0.1), (0, L / 2 - 0.03, 0.24), chrome, 0.4))
    return P
def wheels4(L, W, r, yoff=0.3, w=0.24):
    out = {}
    for s, side in ((1, 'L'), (-1, 'R')):
        for y, fb in ((-L / 2 + L * yoff * 0.6 + 0.2, 'F'), (L / 2 - L * yoff * 0.6 - 0.2, 'B')):
            c = (s * (W / 2 - w * 0.35), y, r); out[f'Wheel_{fb}{side}'] = (twheel(r, w, tire, hub, c), c)
    return out
L, W = 3.8, 1.75
rig_vehicle('Toon_Car', car_body(L, W, 0.8, C('#e0473f')), wheels4(L, W, 0.34), note='3.8 m red toon hatchback; wheels are child objects (spin local X); nose -Y')
P = car_body(4.2, 1.8, 0.8, C('#f6c443')) + [rbox((0.5, 0.25, 0.16), (0, 0.1, 1.42), wht, 0.3)] + [rbox((0.12, 0.26, 0.17), (x, 0.1, 1.42), blk, 0.1) for x in (-0.19, 0.19)]
P += [rbox((0.02, 1.6, 0.1), (s * 0.905, 0, 0.62), blk, 0.3) for s in (-1, 1)]
rig_vehicle('Toon_Taxi', P, wheels4(4.2, 1.8, 0.34), note='4.2 m yellow taxi with roof sign + checker stripe')
P = [rbox((1.9, 4.6, 1.6), (0, 0.1, 0.2 + 0.8), C('#4f8fe0'), 0.15), rbox((1.9, 0.6, 0.7), (0, -2.35, 0.55), C('#4f8fe0'), 0.35)]
P += [rbox((1.92, 0.5, 0.6), (0, -2.0, 1.25), glass, 0.3, rot=(R(-20), 0, 0))] + [rbox((0.04, 0.9, 0.5), (s * 0.95, y, 1.35), glass, 0.3) for s in (-1, 1) for y in (-1.2, 0.2, 1.4)]
for s in (-1, 1): P += [rbox((0.16, 0.04, 0.1), (s * 0.7, -2.66, 0.65), hl, 0.4), rbox((0.12, 0.04, 0.2), (s * 0.8, 2.41, 0.9), tl, 0.4)]
rig_vehicle('Toon_Van', P, wheels4(5.0, 1.9, 0.38), note='5 m blue van/minibus')
bus_side = TT('BusSide', 't_bus_side', 1, interp='Linear')
P = [rbox((2.4, 9.0, 2.4), (0, 0.3, 0.35 + 1.2), C('#f6c443'), 0.12), rbox((2.4, 1.2, 1.1), (0, -4.6, 0.9), C('#f6c443'), 0.3)]
for s in (-1, 1):
    for i in range(7): P.append(rbox((0.04, 0.95, 0.75), (s * 1.2, -3.0 + i * 1.15, 2.05), glass, 0.2))
    sp = uv_planar(rbox((0.03, 4.0, 0.6), (s * 1.215, 0.6, 1.15), bus_side, 0.1), 'yz')
    for d_ in sp.data.uv_layers.active.data: d_.uv = ((1 - d_.uv[0]) if s < 0 else d_.uv[0], d_.uv[1])
    P.append(sp)
    P.append(rbox((0.04, 8.8, 0.08), (s * 1.21, 0.3, 0.75), blk, 0.3))
    P += [rbox((0.22, 0.04, 0.14), (s * 0.8, -5.21, 0.95), hl, 0.4), rbox((0.18, 0.04, 0.25), (s * 0.95, 4.81, 1.0), tl, 0.4)]
P.append(rbox((2.3, 0.04, 0.9), (0, -4.2, 2.3), glass, 0.2)); P.append(rbox((2.5, 0.12, 0.14), (0, -5.2, 0.5), blk, 0.4))
P.append(rbox((0.5, 0.06, 0.4), (-1.3, -3.6, 1.8), C('#e0473f'), 0.2))
rig_vehicle('School_Bus', P, {f'Wheel_{fb}{sd}': (twheel(0.5, 0.34, tire, hub, (s * 1.05, y, 0.5)), (s * 1.05, y, 0.5)) for s, sd in ((1, 'L'), (-1, 'R')) for y, fb in ((-3.2, 'F'), (3.0, 'B'))},
            note='10 m yellow school bus (front at -Y); SCHOOL BUS side panels; stop sign on left')
def bike():
    fr = C('#5fb36a'); P = []
    pts = {'bb': (0, 0, 0.32), 'seat': (0, 0.22, 0.78), 'head': (0, -0.42, 0.78), 'rear': (0, 0.52, 0.34), 'front': (0, -0.55, 0.34)}
    for a, b in (('bb', 'seat'), ('bb', 'head'), ('seat', 'head'), ('bb', 'rear'), ('seat', 'rear'), ('head', 'front')): P.append(seg(pts[a], pts[b], 0.022, m=fr, sides=8))
    P += [rbox((0.12, 0.26, 0.06), (0, 0.25, 0.86), blk, 0.4), seg((0, 0.22, 0.78), (0, 0.24, 0.84), 0.014, m=chrome, sides=6),
          seg((0, -0.42, 0.78), (0, -0.45, 0.98), 0.016, m=chrome, sides=6), seg((-0.3, -0.45, 0.98), (0.3, -0.45, 0.98), 0.016, m=chrome, sides=6)]
    P += [cyl(0.035, 0.1, (s * 0.31, -0.45, 0.98), (0, R(90), 0), blk, 8) for s in (-1, 1)] + [cyl(0.09, 0.02, (0.04, 0, 0.32), (0, R(90), 0), chrome, 12)]
    W = {}
    for n, y in (('Wheel_F', -0.55), ('Wheel_B', 0.52)):
        c = (0, y, 0.34); ps = [torus(0.31, 0.03, c, (0, R(90), 0), tire, 24, 6), cyl(0.04, 0.08, c, (0, R(90), 0), chrome, 10)]
        ps += [seg(c, Vector(c) + Vector((0, math.cos(k * 0.785) * 0.29, math.sin(k * 0.785) * 0.29)), 0.005, m=chrome, sides=4) for k in range(8)]
        W[n] = (ps, c)
    return P, W
P, Wb = bike(); rig_vehicle('Bicycle', P, Wb, note='1.8 m green bicycle; wheels separate')
def moto():
    col = C('#e0473f'); P = [rbox((0.34, 1.0, 0.36), (0, 0.0, 0.62), col, 0.4), rbox((0.3, 0.6, 0.1), (0, 0.35, 0.84), blk, 0.4), rbox((0.3, 0.42, 0.3), (0, 0.05, 0.4), C('#8a96a8'), 0.3)]
    P += [seg((0, -0.48, 0.75), (0, -0.7, 0.34), 0.03, m=chrome, sides=8), seg((-0.35, -0.5, 1.0), (0.35, -0.5, 1.0), 0.02, m=chrome, sides=6), seg((0, -0.48, 0.75), (0, -0.5, 1.0), 0.025, m=chrome, sides=6)]
    P += [rbox((0.16, 0.06, 0.14), (0, -0.56, 0.9), hl, 0.4), seg((0.12, 0.2, 0.3), (0.16, 0.85, 0.4), 0.04, m=chrome, sides=8), rbox((0.12, 0.04, 0.06), (0, 0.72, 0.78), tl, 0.4)]
    W = {n: (twheel(0.32, 0.16, tire, hub, (0, y, 0.32)), (0, y, 0.32)) for n, y in (('Wheel_F', -0.72), ('Wheel_B', 0.68))}
    return P, W
P, Wm = moto(); rig_vehicle('Motorcycle', P, Wm, note='2.1 m red motorcycle; wheels separate')
def rocket():
    wt = C('#f4f1ea'); rd = C('#e0473f'); bl = C('#4f8fe0'); P = []
    P.append(lathe([(0, 0.6), (0.55, 0.6), (0.62, 1.5), (0.62, 4.5), (0.5, 5.6), (0.25, 6.3), (0, 6.6)], wt, 20))
    P.append(lathe([(0, 5.75), (0.45, 5.75), (0.25, 6.3), (0, 6.62)], rd, 20))
    P.append(cyl(0.64, 0.25, (0, 0, 2.2), m=rd, seg=20)); P.append(lathe([(0, 0.2), (0.35, 0.2), (0.48, 0.62), (0, 0.62)], C('#6a7480'), 16))
    P.append(cyl(0.28, 0.06, (0, -0.6, 3.9), (R(90), 0, 0), C('#b7c0ca'), 16)); P.append(cyl(0.22, 0.07, (0, -0.605, 3.9), (R(90), 0, 0), C('#9fd4f0'), 16))
    for i in range(3):
        a = i * 2.094; fin = poly([(0.55, 0, 0.6), (1.25, 0, 0.0), (1.2, 0, 0.4), (0.6, 0, 1.9)], [(0, 1, 2, 3)], rd, solidify=0.08)
        fin.data.transform(Matrix.Rotation(a - R(90), 4, 'Z')); P.append(fin)
    P += [lathe([(0, 0.2), (0.3, 0.2), (0.12, -0.0), (0, -0.05)], C('#ffd34a', 2.0), 12), lathe([(0, 0.2), (0.18, 0.2), (0.06, 0.05), (0, 0.02)], C('#fff4c0', 3.0), 10)]
    for p_ in P: p_.data.transform(Matrix.Translation((0, 0, 0.05)))
    return P
tsimple('Rocket', rocket(), 'vehicle', '6.7 m toon rocket with porthole + 3 fins + flame (flame base ~z 0)')
P = [cyl(3, 0.4, (0, 0, 0.2), m=C('#8a96a8'), seg=24, bevel=0.06), cyl(1.0, 0.06, (0, 0, 0.43), m=C('#2c2a2e'), seg=20)]
P += [rbox((0.4, 0.4, 8), (2.2, 0, 4.4), C('#e0473f'), 0.1)] + [seg((2.2, -0.2 + 0.4 * (k % 2), 0.6 + k * 0.9), (2.2, 0.2 - 0.4 * (k % 2), 1.5 + k * 0.9), 0.04, m=C('#f4f1ea'), sides=4) for k in range(8)]
P += [rbox((1.6, 0.15, 0.15), (1.45, 0, 4.0), C('#e0473f'), 0.2), rbox((1.6, 0.15, 0.15), (1.45, 0, 6.0), C('#e0473f'), 0.2)]
for i in range(8):
    a = i * 0.785; P.append(rbox((0.5, 0.3, 0.06), (math.cos(a) * 2.6, math.sin(a) * 2.6, 0.43), C('#f6c443') if i % 2 else blk, 0.2, rot=(0, 0, a)))
tsimple('Launch_Pad', P, 'structure', '6 m launch pad + 8.4 m gantry tower (rocket sits at origin, z=0.46)')
finish(PACK)
