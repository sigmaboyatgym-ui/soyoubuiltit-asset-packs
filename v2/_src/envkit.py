# Shared builders for realistic environment packs (low-poly + crunchy matte textures).
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from v2lib import *
from v2lib import _obj, _xf

def T(name, tex, tile=1.0, **kw): return tmat(name, tex, tile, **kw)
def emit_mat(name, col, strength=2.0): return mat(name, col, 0.9, emit=strength)
def screen_mat(name, tex, strength=1.2):
    m = tmat(name, tex, 1, emit=strength, interp='Linear'); return m

def floor_slab(w, d, m, t=0.02):
    """Floor slab: top surface at z=0 (origin), thickness below."""
    return cube((w, d, t), (0, 0, -t / 2), m=m)

def wall(w, h, m, t=0.1, hole=None, base_m=None, band=None):
    """Wall along X, front face at y=-t/2 (faces -Y), base at z=0. hole=(x0, x1, z0, z1). band=(z_top, material) lower wainscot."""
    P = []
    def box(xa, xb, za, zb, mm):
        if xb - xa > 1e-4 and zb - za > 1e-4: P.append(cube((xb - xa, t, zb - za), ((xa + xb) / 2, 0, (za + zb) / 2), m=mm))
    def wallpart(za, zb, mm):
        if hole:
            x0, x1, z0, z1 = hole
            box(-w / 2, x0, za, zb, mm); box(x1, w / 2, za, zb, mm)
            box(x0, x1, za, max(za, min(zb, z0)), mm); box(x0, x1, min(zb, max(za, z1)), zb, mm)
        else: box(-w / 2, w / 2, za, zb, mm)
    if band:
        wallpart(0, band[0], band[1]); wallpart(band[0], h, m)
    else: wallpart(0, h, m)
    if base_m:
        x_ranges = [(-w / 2, w / 2)]
        if hole and hole[2] < 0.01: x_ranges = [(-w / 2, hole[0]), (hole[1], w / 2)]
        for xa, xb in x_ranges:
            if xb - xa > 0.01: P.append(cube((xb - xa, 0.015, 0.09), ((xa + xb) / 2, -t / 2 - 0.0075, 0.045), m=base_m))
    return P

def window_frame(x0, x1, z0, z1, t, frame_m, glass_m, sill_m=None, mullion=True):
    P = []; fw = 0.05
    for (a, b, c, d) in ((x0, x1, z0, z0 + fw), (x0, x1, z1 - fw, z1), (x0, x0 + fw, z0, z1), (x1 - fw, x1, z0, z1)):
        P.append(cube((b - a, t * 1.05, d - c), ((a + b) / 2, 0, (c + d) / 2), m=frame_m))
    if mullion:
        P.append(cube((0.03, t * 0.6, z1 - z0 - 2 * fw), ((x0 + x1) / 2, 0, (z0 + z1) / 2), m=frame_m))
    P.append(cube((x1 - x0 - 2 * fw, 0.006, z1 - z0 - 2 * fw), ((x0 + x1) / 2, 0, (z0 + z1) / 2), m=glass_m))
    if sill_m: P.append(cube((x1 - x0 + 0.1, 0.14, 0.03), ((x0 + x1) / 2, -t / 2 - 0.04, z0 - 0.015), m=sill_m))
    return P

def handle(loc, length=0.12, m=None, vertical=False):
    a = Vector(loc); d = Vector((0, 0, length / 2)) if vertical else Vector((length / 2, 0, 0))
    P = [seg(a - d, a + d, 0.006, m=m, sides=6)]
    for s in (-1, 1): P.append(seg(a + d * s * 0.85, a + d * s * 0.85 + Vector((0, 0.025, 0)), 0.005, m=m, sides=6))
    return P

def cabinet(w, d, h, body_m, door_m, handle_m, top_m=None, top_t=0.03, doors=2, drawer=False, toe=0.08, overhang=0.02):
    """Base cabinet: front faces -Y, origin base centre."""
    P = [cube((w, d - 0.05, toe), (0, 0.02, toe / 2), m=mat('ToeKick', (0.08, 0.08, 0.08)))]
    P.append(cube((w, d, h - toe - (top_t if top_m else 0)), (0, 0, toe + (h - toe - (top_t if top_m else 0)) / 2), m=body_m))
    fz0 = toe + 0.005; fz1 = h - (top_t if top_m else 0) - 0.005; fy = -d / 2 - 0.009
    if drawer:
        dz = fz1 - 0.16
        P.append(cube((w - 0.01, 0.018, fz1 - dz - 0.006), (0, fy, (dz + fz1) / 2 + 0.003), m=door_m, bevel=0.003))
        P += handle((0, fy - 0.01, (dz + fz1) / 2 + 0.003), 0.14, handle_m)
        fz1 = dz - 0.004
    dw = (w - 0.01) / doors
    for i in range(doors):
        cx = -w / 2 + 0.005 + dw * (i + 0.5)
        P.append(cube((dw - 0.006, 0.018, fz1 - fz0), (cx, fy, (fz0 + fz1) / 2), m=door_m, bevel=0.003))
        hx = cx + (dw / 2 - 0.05) * (1 if i % 2 == 0 and doors > 1 else -1) * (-1 if doors > 1 else 1)
        P += handle((hx, fy - 0.01, fz1 - 0.1), 0.1, handle_m, vertical=True)
    if top_m:
        P.append(cube((w + 0.0, d + overhang, top_t), (0, -overhang / 2, h - top_t / 2), m=top_m, bevel=0.004))
    return P

def leg4(w, d, h, r, m, inset=0.04, z0=0.0, sides=6, taper=1.0):
    return [cyl(r, h, (sx * (w / 2 - inset), sy * (d / 2 - inset), z0 + h / 2), m=m, seg=sides, r2=r * taper) for sx in (-1, 1) for sy in (-1, 1)]

def book(w, d, h, m, page_m, loc=(0, 0, 0), rot=0):
    P = [cube((w, d, h), Vector(loc) + Vector((0, 0, h / 2)), (0, 0, rot), m=m),
         cube((w * 0.92, d * 1.0, h * 0.94), Vector(loc) + Vector((-0.02 * d * math.sin(rot), 0.02 * d * math.cos(rot), h / 2)), (0, 0, rot), m=page_m)]
    return P

def potted_plant(h=0.6, pot_m=None, leaf_m=None, soil_m=None, seed=1, pot_r=0.11):
    rr = random.Random(seed)
    P = [lathe([(0.0, 0), (pot_r * 0.75, 0), (pot_r, pot_r * 1.6), (pot_r * 1.05, pot_r * 1.6), (pot_r * 1.05, pot_r * 1.75), (pot_r * 0.96, pot_r * 1.75)], pot_m, 12, close_top=False)]
    P.append(cyl(pot_r * 0.95, 0.004, (0, 0, pot_r * 1.62), m=soil_m, seg=12))
    for i in range(9):
        a = rr.uniform(0, 2 * math.pi); el = rr.uniform(R(35), R(75)); L = h * rr.uniform(0.55, 0.95)
        base = Vector((0, 0, pot_r * 1.6)); d = Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el)))
        tip = base + d * L; mid = base + d * L * 0.55 + Vector((0, 0, 0.04))
        P.append(seg(base, mid, 0.006, 0.005, m=leaf_m, sides=4))
        # leaf blade: flattened diamond
        side = d.cross(Vector((0, 0, 1))).normalized() * 0.05 * rr.uniform(0.8, 1.3)
        P.append(poly([mid, mid + (tip - mid) * 0.5 + side, tip, mid + (tip - mid) * 0.5 - side], [(0, 1, 2, 3)], leaf_m, solidify=0.003))
    return P

def bush(r, m, seed=1, n=7):
    rr = random.Random(seed); P = []
    for i in range(n):
        a = rr.uniform(0, 2 * math.pi); d = rr.uniform(0, r * 0.5)
        rad = r * rr.uniform(0.5, 0.8)
        P.append(ico(rad, (math.cos(a) * d, math.sin(a) * d, rad * 0.85 + rr.uniform(0, r * 0.3)), m, 1, scale=(1, 1, 0.85), rot=(rr.uniform(0, 3), 0, rr.uniform(0, 3))))
    return P

def tree(h, trunk_m, leaf_m, seed=1):
    rr = random.Random(seed)
    P = [lathe([(0.0, 0), (0.16, 0), (0.12, 0.3), (0.1, h * 0.5), (0.07, h * 0.65), (0.0, h * 0.66)], trunk_m, 8)]
    for i in range(3):
        a = rr.uniform(0, 6.28); b0 = Vector((0, 0, h * rr.uniform(0.42, 0.55)))
        P.append(seg(b0, b0 + Vector((math.cos(a) * 0.6, math.sin(a) * 0.6, 0.7)), 0.05, 0.025, m=trunk_m, sides=5))
    for i in range(8):
        a = rr.uniform(0, 6.28); d = rr.uniform(0.2, 0.9); z = h * rr.uniform(0.62, 0.85)
        P.append(ico(rr.uniform(0.7, 1.05) * h / 4.5, (math.cos(a) * d, math.sin(a) * d, z), leaf_m, 1, scale=(1, 1, 0.8), rot=(rr.uniform(0, 3), 0, rr.uniform(0, 3))))
    return P

def wheel(r, w, tire_m, hub_m, loc=(0, 0, 0), axis='x', seg_=14):
    rot = (0, R(90), 0) if axis == 'x' else (R(90), 0, 0)
    P = [cyl(r, w, loc, rot, tire_m, seg_, bevel=r * 0.12)]
    off = Vector((w / 2 + 0.002, 0, 0)) if axis == 'x' else Vector((0, w / 2 + 0.002, 0))
    for s in (-1, 1):
        P.append(cyl(r * 0.58, 0.01, Vector(loc) + off * s * 0.98, rot, hub_m, 10))
    return P

def simple(name, parts, cat='prop', note='', origin='base'):
    o = join(parts, name, origin=origin); register(name, o, cat, note); return o

def fit_uv(o, axes='xz', flip_u=False):
    """Planar 0..1 UV over the part's bounds (posters, labels, screens, signs)."""
    me = o.data; ia, ib = 'xyz'.index(axes[0]), 'xyz'.index(axes[1])
    vs = [v.co for v in me.vertices]; a0 = min(v[ia] for v in vs); a1 = max(v[ia] for v in vs); b0 = min(v[ib] for v in vs); b1 = max(v[ib] for v in vs)
    ul = me.uv_layers.active.data
    for p in me.polygons:
        for li in p.loop_indices:
            c = me.vertices[me.loops[li].vertex_index].co; u = (c[ia] - a0) / max(1e-6, a1 - a0)
            ul[li].uv = (1 - u if flip_u else u, (c[ib] - b0) / max(1e-6, b1 - b0))
    return o
