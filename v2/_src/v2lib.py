# v2 asset-pack core (Blender 4.2 headless). Shared by realistic ("real_*") and cartoon ("toon_*") packs.
# Units: 1 BU = 1 m, Z up, characters/fronts face -Y. All materials matte (roughness >= 0.8, low specular).
import bpy, bmesh, math, random, os, json
from mathutils import Vector, Matrix, Euler, Quaternion
from mathutils.bvhtree import BVHTree
R = math.radians
D = bpy.data
ROOT = '/workspace/assets_v2'
TEX = ROOT + '/textures'
ASSETS = []
_M = {}

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _M.clear(); ASSETS.clear()
    s = bpy.context.scene; s.unit_settings.system = 'METRIC'; s.unit_settings.scale_length = 1.0
    return s

# ---------------- materials (all matte) ----------------
def _matte(b, rough):
    b.inputs['Roughness'].default_value = max(0.8, rough)
    b.inputs['Specular IOR Level'].default_value = 0.08
    for k in ('Coat Weight', 'Sheen Weight', 'Metallic'):
        if k in b.inputs: b.inputs[k].default_value = 0.0

def tmat(name, tex, tile=1.0, rough=0.92, tint=None, emit=0.0, alpha=False, interp='Closest'):
    """Image-textured matte material. tile = metres per texture repeat for box UVs. Texture packed into the .blend."""
    key = 'RP_' + name
    if key in _M: return _M[key]
    img = D.images.get(tex + '.png') or D.images.load(f'{TEX}/{tex}.png'); img.pack()
    m = D.materials.new(key); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = img; t.interpolation = interp; t.location = (-400, 200)
    out = t.outputs['Color']
    if tint:
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1
        nt.links.new(out, mx.inputs[6]); mx.inputs[7].default_value = (*tint, 1); out = mx.outputs[2]
    nt.links.new(out, b.inputs['Base Color']); _matte(b, rough)
    if emit:
        nt.links.new(out, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    if alpha:
        nt.links.new(t.outputs['Alpha'], b.inputs['Alpha'])
        try: m.surface_render_method = 'DITHERED'
        except Exception: pass
    m['tile'] = tile
    import numpy as _np
    px = _np.array(img.pixels[:]).reshape(-1, 4)[:, :3].mean(0)
    m.diffuse_color = (*px, 1); m.roughness = 0.9
    _M[key] = m; return m

def mat(name, col, rough=0.88, emit=0.0, prefix='RP_'):
    key = prefix + name
    if key in _M: return _M[key]
    m = D.materials.new(key); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); _matte(b, rough)
    if emit: b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
    m.diffuse_color = (*col, 1); m.roughness = 0.9; _M[key] = m; return m

def toon(name, hexcol, emit=0.0):
    """Cartoon matte colour from '#rrggbb' (sRGB) -> linear."""
    h = hexcol.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return mat(name, lin, 0.86, emit, prefix='TN_')

def glass_mat(name='Glass', col=(0.75, 0.82, 0.88), alpha=0.25):
    key = 'RP_' + name
    if key in _M: return _M[key]
    m = D.materials.new(key); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Alpha'].default_value = alpha
    b.inputs['Roughness'].default_value = 0.5; b.inputs['Specular IOR Level'].default_value = 0.1
    try: m.surface_render_method = 'DITHERED'
    except Exception: pass
    m.use_backface_culling = False; m.diffuse_color = (*col, alpha); _M[key] = m; return m

def box_uv(bm, tile=1.0, mode='box', bounds=None):
    ul = bm.loops.layers.uv.get('UVMap') or bm.loops.layers.uv.new('UVMap')
    if mode in ('front', 'top', 'side'):
        vs = [v.co for v in bm.verts]
        mn = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
        mx = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
        if bounds: mn, mx = Vector(bounds[0]), Vector(bounds[1])
        sz = mx - mn; sz = Vector((max(sz.x, 1e-6), max(sz.y, 1e-6), max(sz.z, 1e-6)))
    for f in bm.faces:
        n = f.normal; ax = max(range(3), key=lambda i: abs(n[i]))
        for l in f.loops:
            c = l.vert.co
            if mode == 'front': l[ul].uv = ((c.x - mn.x) / sz.x, (c.z - mn.z) / sz.z)
            elif mode == 'top': l[ul].uv = ((c.x - mn.x) / sz.x, (c.y - mn.y) / sz.y)
            elif mode == 'side': l[ul].uv = ((c.y - mn.y) / sz.y, (c.z - mn.z) / sz.z)
            else:
                if ax == 0: u, v = (c.y * (1 if n.x > 0 else -1), c.z)
                elif ax == 1: u, v = (c.x * (-1 if n.y > 0 else 1), c.z)
                else: u, v = (c.x, c.y)
                l[ul].uv = (u / tile, v / tile)

# ---------------- primitives (identity transforms, geometry baked) ----------------
def _xf(bm, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):
    M = Matrix.Translation(Vector(loc)) @ Euler(rot).to_matrix().to_4x4() @ Matrix.Diagonal((*scale, 1))
    bmesh.ops.transform(bm, matrix=M, verts=bm.verts)

def _obj(bm, m=None, smooth=False, vg=None, name='part', uv='box', bounds=None):
    bm.normal_update()
    mm = m[0] if isinstance(m, (list, tuple)) else m
    if uv: box_uv(bm, (mm.get('tile', 1.0) if mm else 1.0), uv, bounds)
    me = D.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = smooth
    o = D.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if m:
        for x in (m if isinstance(m, (list, tuple)) else [m]): me.materials.append(x)
    if vg: assign_vg(o, vg)
    return o

def assign_vg(o, vg):
    """vg: bone name for all verts, or callable(world_co)->bone name."""
    me = o.data
    if callable(vg):
        groups = {}
        for v in me.vertices: groups.setdefault(vg(o.matrix_world @ v.co), []).append(v.index)
        for g, idx in groups.items():
            G = o.vertex_groups.get(g) or o.vertex_groups.new(name=g); G.add(idx, 1.0, 'REPLACE')
    else:
        for g in ([vg] if isinstance(vg, str) else vg):
            G = o.vertex_groups.new(name=g); G.add(list(range(len(me.vertices))), 1.0, 'REPLACE')

def cube(size, loc=(0, 0, 0), rot=(0, 0, 0), m=None, bevel=0.0, bseg=1, vg=None, smooth=False, taper=None, uv='box'):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    if taper:
        for v in bm.verts:
            if v.co.z > 0: v.co.x *= taper[0]; v.co.y *= taper[1]
    bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
    if bevel:
        bmesh.ops.bevel(bm, geom=list(bm.edges) + list(bm.verts), offset=bevel, segments=bseg, affect='EDGES', profile=0.5, clamp_overlap=True)
    _xf(bm, loc, rot)
    return _obj(bm, m, smooth, vg, uv=uv)

def cyl(r, h, loc=(0, 0, 0), rot=(0, 0, 0), m=None, seg=8, r2=None, vg=None, smooth=False, scale=(1, 1, 1), uv='box', bevel=0.0):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r, radius2=(r if r2 is None else r2), depth=h)
    if bevel:
        es = [e for e in bm.edges if len(e.link_faces) == 2 and abs(e.link_faces[0].normal.dot(e.link_faces[1].normal)) < 0.5]
        bmesh.ops.bevel(bm, geom=es, offset=bevel, segments=2, affect='EDGES', profile=0.5, clamp_overlap=True)
    _xf(bm, loc, rot, scale)
    return _obj(bm, m, smooth, vg, uv=uv)

def ball(r, loc=(0, 0, 0), m=None, seg=10, rings=7, scale=(1, 1, 1), rot=(0, 0, 0), vg=None, smooth=False, half=False, uv='box'):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=r)
    if half: bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -1e-4], context='VERTS')
    _xf(bm, loc, rot, scale)
    return _obj(bm, m, smooth, vg, uv=uv)

def ico(r, loc=(0, 0, 0), m=None, sub=1, scale=(1, 1, 1), rot=(0, 0, 0), vg=None, smooth=False, uv='box'):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    _xf(bm, loc, rot, scale)
    return _obj(bm, m, smooth, vg, uv=uv)

def torus(Rr, r, loc=(0, 0, 0), rot=(0, 0, 0), m=None, seg=12, rseg=6, vg=None, smooth=False, arc=2 * math.pi, uv='box', scale=(1, 1, 1)):
    bm = bmesh.new(); rows = []
    closed = arc >= 2 * math.pi - 1e-6; n = seg if closed else seg + 1
    for i in range(n):
        a = arc * i / seg; row = []
        for j in range(rseg):
            b = 2 * math.pi * j / rseg
            row.append(bm.verts.new(((Rr + r * math.cos(b)) * math.cos(a), (Rr + r * math.cos(b)) * math.sin(a), r * math.sin(b))))
        rows.append(row)
    for i in range(seg):
        r0 = rows[i]; r1 = rows[(i + 1) % n]
        for j in range(rseg): bm.faces.new((r0[j], r1[j], r1[(j + 1) % rseg], r0[(j + 1) % rseg]))
    _xf(bm, loc, rot, scale)
    return _obj(bm, m, smooth, vg, uv=uv)

def poly(verts, faces, m=None, loc=(0, 0, 0), rot=(0, 0, 0), vg=None, smooth=False, solidify=0.0, uv='box'):
    bm = bmesh.new(); vs = [bm.verts.new(v) for v in verts]
    for f in faces: bm.faces.new([vs[i] for i in f])
    if solidify: bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=solidify)
    bm.normal_update(); _xf(bm, loc, rot)
    return _obj(bm, m, smooth, vg, uv=uv)

def plane(w, h, loc=(0, 0, 0), rot=(0, 0, 0), m=None, vg=None, uv=True):
    """Upright card (XZ, facing -Y), base at loc z, UV 0..1."""
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in ((-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, h), (-w / 2, 0, h))]
    f = bm.faces.new(vs)
    if uv:
        ul = bm.loops.layers.uv.new('UVMap')
        for l, c in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[ul].uv = c
    _xf(bm, loc, rot)
    return _obj(bm, m, False, vg, uv=None if uv is True else uv)

def slab(w, d, h, loc=(0, 0, 0), m=None, top_m=None, bevel=0.0, bseg=1, rot=(0, 0, 0), vg=None, uv='box'):
    """Box with base at loc z (not centred). Optional separate top material."""
    o = cube((w, d, h), (loc[0], loc[1], loc[2] + h / 2), rot, m=m, bevel=bevel, bseg=bseg, vg=vg, uv=uv)
    if top_m:
        o.data.materials.append(top_m)
        for p in o.data.polygons:
            if p.normal.z > 0.9: p.material_index = 1
    return o

def seg(a, b, r1, r2=None, m=None, sides=8, vg=None, uv='box', scale_xy=(1, 1)):
    a = Vector(a); b = Vector(b); d = b - a; L = d.length
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=sides, radius1=r1, radius2=(r1 if r2 is None else r2), depth=L)
    bmesh.ops.scale(bm, vec=Vector((scale_xy[0], scale_xy[1], 1)), verts=bm.verts)
    q = Vector((0, 0, 1)).rotation_difference(d.normalized())
    bmesh.ops.transform(bm, matrix=Matrix.Translation((a + b) / 2) @ q.to_matrix().to_4x4(), verts=bm.verts)
    return _obj(bm, m, False, vg, uv=uv)

def lathe(profile, m=None, seg=16, loc=(0, 0, 0), vg=None, uv='box', close_top=False, close_bottom=False, rot=(0, 0, 0), scale=(1, 1, 1)):
    """Revolve [(r, z), ...] about Z. r=0 points collapse."""
    bm = bmesh.new(); rings = []
    for (r, z) in profile:
        rings.append([bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)])
    for a, b in zip(rings, rings[1:]):
        for i in range(seg):
            try: bm.faces.new((a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i]))
            except ValueError: pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    for flag, zz in ((close_top, profile[-1][1]), (close_bottom, profile[0][1])):
        if flag:
            es = [e for e in bm.edges if e.is_boundary and all(abs(v.co.z - zz) < 1e-6 for v in e.verts)]
            if es: bmesh.ops.contextual_create(bm, geom=es)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    _xf(bm, loc, rot, scale)
    return _obj(bm, m, False, vg, uv=uv)

def extrude_profile(pts2d, depth, m=None, loc=(0, 0, 0), rot=(0, 0, 0), vg=None, bevel=0.0, axis='y'):
    """Extrude a 2D outline (x, z) along Y by depth (centred). Good for signs, fences, cacti pads."""
    bm = bmesh.new()
    f = [bm.verts.new((x, -depth / 2, z)) for x, z in pts2d]; b = [bm.verts.new((x, depth / 2, z)) for x, z in pts2d]
    n = len(pts2d)
    bm.faces.new(f[::-1] if True else f); bm.faces.new(b)
    for i in range(n): bm.faces.new((f[i], f[(i + 1) % n], b[(i + 1) % n], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bevel: bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bevel, segments=1, affect='EDGES', clamp_overlap=True)
    _xf(bm, loc, rot)
    return _obj(bm, m, False, vg)

def tube(pts, radii, m=None, sides=8, up=(0, 0, 1), vg=None, mat_fn=None, cap=('dome', 'dome'), uv_tile=0.25, name='tube',
         smooth=False, uv_mode='tube'):
    """Generalised cylinder through pts. radii: r or (ra, rb) per point (ra along `up`, rb sideways).
    UV: u = around (0 at the `up` side, 0.5 opposite), v = arc length / uv_tile  -> stripes follow the body.
    mat_fn(i_ring, j_side) -> material slot index. cap: None | 'flat' | 'dome' per end. vg: bone or callable(co)."""
    P = [Vector(p) for p in pts]; n = len(P); up = Vector(up)
    rr = [(r, r) if not isinstance(r, (tuple, list)) else tuple(r) for r in radii]
    bm = bmesh.new(); rings = []; frames = []; arc = [0.0]
    for i in range(1, n): arc.append(arc[-1] + (P[i] - P[i - 1]).length)
    for i in range(n):
        T = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized()
        A = up - T * up.dot(T)
        if A.length < 1e-4: A = Vector((1, 0, 0)) - T * T.x
        A.normalize(); B = T.cross(A)
        frames.append((T, A, B))
        ring = []
        for j in range(sides):
            th = 2 * math.pi * j / sides
            ring.append(bm.verts.new(P[i] + A * rr[i][0] * math.cos(th) + B * rr[i][1] * math.sin(th)))
        rings.append(ring)
    ul = bm.loops.layers.uv.new('UVMap')
    faces = []
    for i in range(n - 1):
        for j in range(sides):
            jn = (j + 1) % sides
            f = bm.faces.new((rings[i][j], rings[i][jn], rings[i + 1][jn], rings[i + 1][j]))
            uvs = ((j / sides, arc[i]), ((j + 1) / sides, arc[i]), ((j + 1) / sides, arc[i + 1]), (j / sides, arc[i + 1]))
            for l, (u, v) in zip(f.loops, uvs): l[ul].uv = (u, v / uv_tile)
            if mat_fn: f.material_index = mat_fn(i, j)
    for end, (idx, sgn) in enumerate(((0, -1), (n - 1, 1))):
        kind = cap[end] if cap else None
        if not kind: continue
        T, A, B = frames[idx]; ring = rings[idx]; c = P[idx]
        if kind == 'dome':
            k = 0.55
            mid = [bm.verts.new(c + (v.co - c) * 0.72 + T * sgn * min(rr[idx]) * k) for v in ring]
            tip = bm.verts.new(c + T * sgn * min(rr[idx]) * 0.95)
            for j in range(sides):
                jn = (j + 1) % sides
                a = (ring[j], ring[jn], mid[jn], mid[j]); b = (mid[j], mid[jn], tip)
                for q in (a, b):
                    f = bm.faces.new(q if sgn > 0 else q[::-1])
                    for l in f.loops: l[ul].uv = (j / sides, (arc[idx] + sgn * 0.01) / uv_tile)
                    if mat_fn: f.material_index = mat_fn(idx if idx == 0 else idx - 1, j)
        else:
            f = bm.faces.new(ring[::-1] if sgn < 0 else ring)
            for l in f.loops: l[ul].uv = (0.5, arc[idx] / uv_tile)
            if mat_fn: f.material_index = mat_fn(idx if idx == 0 else idx - 1, 0)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _obj(bm, m, smooth, vg, uv=None if uv_mode == 'tube' else uv_mode)

def latlong(center, axes, lats_deg, nseg, shape_fn=None, m=None, vg=None, mat_fn=None, uv=None, name='head'):
    """Closed lat-long surface. Normalized point n=(sin(lon)cos(lat), -cos(lon)cos(lat), sin(lat)) (lon 0 = front -Y);
    shape_fn(n: Vector) -> Vector (normalized space) applies sculpt; result scaled by axes and offset by center.
    mat_fn(face_center_normalized) -> slot."""
    C = Vector(center); ax = Vector(axes)
    def P(n):
        q = shape_fn(n) if shape_fn else n
        return C + Vector((q.x * ax.x, q.y * ax.y, q.z * ax.z))
    bm = bmesh.new(); rows = []
    lats = sorted(lats_deg); nl = bm.verts.layers.float_vector.new('n')
    bot = bm.verts.new(P(Vector((0, 0, -1)))); top = bm.verts.new(P(Vector((0, 0, 1))))
    for la in lats:
        if abs(la) >= 89.99: continue
        row = []
        for j in range(nseg):
            lo = 2 * math.pi * j / nseg; cl = math.cos(R(la))
            n = Vector((math.sin(lo) * cl, -math.cos(lo) * cl, math.sin(R(la))))
            v = bm.verts.new(P(n)); v[nl] = n
            row.append(v)
        rows.append(row)
    bot[nl] = Vector((0, 0, -1)); top[nl] = Vector((0, 0, 1))
    def add(vs):
        f = bm.faces.new(vs)
        if mat_fn:
            c = sum((v[nl] for v in vs), Vector()) / len(vs); f.material_index = mat_fn(c)
        return f
    for j in range(nseg):
        jn = (j + 1) % nseg
        add((bot, rows[0][jn], rows[0][j]))
        for i in range(len(rows) - 1): add((rows[i][j], rows[i][jn], rows[i + 1][jn], rows[i + 1][j]))
        add((rows[-1][j], rows[-1][jn], top))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = _obj(bm, m, False, vg, uv=uv or 'box', name=name)
    return o

# ---------------- surface helpers ----------------
class Surface:
    """Raycast helper to put decals/strips on a mesh (e.g. lips/brows on a head)."""
    def __init__(self, obj):
        me = obj.data; mw = obj.matrix_world
        self.t = BVHTree.FromPolygons([mw @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    def hit(self, x, z, off=0.0, ystart=-5.0):
        loc, nor, i, d = self.t.ray_cast(Vector((x, ystart, z)), Vector((0, 1, 0)))
        if loc is None: return None
        if nor.y > 0: nor = -nor
        return loc + nor * off

def strip_on(surf, xs, zs_top, zs_bot, off, m, vg=None, name='strip', thick=0.0):
    """Quad strip following a surface: columns at xs, rows top/bottom z per column. Returns object."""
    bm = bmesh.new(); top = []; bot = []
    for x, zt, zb in zip(xs, zs_top, zs_bot):
        top.append(bm.verts.new(surf.hit(x, zt, off))); bot.append(bm.verts.new(surf.hit(x, zb, off)))
    for i in range(len(xs) - 1): bm.faces.new((bot[i], bot[i + 1], top[i + 1], top[i]))
    if thick:
        bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=thick)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _obj(bm, m, False, vg, name=name)

# ---------------- assembling ----------------
def join(parts, name, origin='base'):
    parts = [p for p in parts if p is not None]
    if len(parts) > 1:
        for o in bpy.context.selected_objects: o.select_set(False)
        for p in parts: p.select_set(True)
        bpy.context.view_layer.objects.active = parts[0]
        with bpy.context.temp_override(active_object=parts[0], object=parts[0], selected_objects=parts, selected_editable_objects=parts):
            bpy.ops.object.join()
    o = parts[0]; o.name = name; o.data.name = name
    # merge duplicate material slots
    if origin == 'base': set_origin(o, 'base')
    elif origin is not None and origin != 'keep': set_origin(o, point=origin)
    return o

def set_origin(o, mode='base', point=None):
    vs = [v.co for v in o.data.vertices]
    if point is None:
        mn = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
        mx = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
        point = Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z if mode == 'base' else (mn.z + mx.z) / 2))
    point = Vector(point)
    o.data.transform(Matrix.Translation(-point)); o.location = o.location + point
    return o

def register(name, top, cat='prop', note=''):
    top['lp_asset'] = name; top['lp_category'] = cat
    if note: top['lp_note'] = note
    ASSETS.append((name, top, cat, note)); return top

def hier(top): return [top] + list(top.children_recursive)

def local_bounds(top):
    pts = []; dg = bpy.context.evaluated_depsgraph_get()
    for o in hier(top):
        if o.type != 'MESH' or o.get('lp_nobounds'): continue
        oe = o.evaluated_get(dg); pts += [oe.matrix_world @ Vector(c) for c in oe.bound_box]
    if not pts: pts = [top.matrix_world.translation.copy()]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return mn, mx

def organize(pack, gap=0.6, row_w=None):
    s = bpy.context.scene
    pc = D.collections.new(pack); s.collection.children.link(pc)
    for name, top, cat, note in ASSETS:
        c = D.collections.new(name); pc.children.link(c)
        for o in hier(top):
            for uc in list(o.users_collection): uc.objects.unlink(o)
            c.objects.link(o)
    bpy.context.view_layer.update(); sizes = []; _fr0 = s.frame_current
    for name, top, cat, note in ASSETS:
        top.location = (0, 0, 0)
        fr = int(top.get('lp_measure_frame', 0) or 0)
        if fr: s.frame_set(fr)
        bpy.context.view_layer.update(); sizes.append(local_bounds(top))
        if fr: s.frame_set(_fr0)
    total = sum((mx.x - mn.x) + gap for mn, mx in sizes)
    row_w = row_w or max(6.0, math.sqrt(total * max(mx.y - mn.y + gap for mn, mx in sizes)) * 1.3)
    x = y = rowd = 0
    for (name, top, cat, note), (mn, mx) in zip(ASSETS, sizes):
        w = mx.x - mn.x; d = mx.y - mn.y
        if x > 0 and x + w > row_w: x = 0; y += rowd + gap; rowd = 0
        top.location = (x - mn.x, y - mn.y, 0); top['lp_home'] = tuple(top.location)
        x += w + gap; rowd = max(rowd, d)
    bpy.context.view_layer.update(); return pc

def dims_table():
    out = []; s = bpy.context.scene; _fr0 = s.frame_current
    for name, top, cat, note in ASSETS:
        home = top.location.copy(); top.location = (0, 0, 0)
        fr = int(top.get('lp_measure_frame', 0) or 0)
        if fr: s.frame_set(fr)
        bpy.context.view_layer.update()
        mn, mx = local_bounds(top); top.location = home
        if fr: s.frame_set(_fr0)
        out.append(dict(name=name, category=cat, note=note, size_m=[round(mx.x - mn.x, 3), round(mx.y - mn.y, 3), round(mx.z - mn.z, 3)],
                        **({'measure_frame': fr} if fr else {})))
    bpy.context.view_layer.update(); return out

def save_export(pack, per_asset=True):
    d = f'{ROOT}/{pack}'; os.makedirs(d + '/glb', exist_ok=True)
    meta = dims_table()
    for o in list(D.objects):
        if o.name.startswith('TILE') or o.name.startswith('TileCam'): D.objects.remove(o)
    bpy.ops.wm.save_as_mainfile(filepath=f'{d}/{pack}.blend', compress=True)
    kw = dict(export_format='GLB', export_apply=False, export_yup=True, export_skins=True, export_morph=True,
              export_lights=False, export_cameras=False, export_animations=False, export_extras=True)
    bpy.ops.export_scene.gltf(filepath=f'{d}/{pack}.glb', use_selection=False, **kw)
    if per_asset:
        for name, top, cat, note in ASSETS:
            for o in bpy.context.scene.objects: o.select_set(False)
            home = top.location.copy(); top.location = (0, 0, 0)
            for o in hier(top): o.select_set(True)
            bpy.context.view_layer.objects.active = top
            try: bpy.ops.export_scene.gltf(filepath=f'{d}/glb/{name}.glb', use_selection=True, **kw)
            except Exception as e: print('GLB FAIL', name, e)
            top.location = home
    json.dump(meta, open(f'{d}/assets.json', 'w'), indent=1)

# ---------------- QA ----------------
def _tris_world(o, dg):
    oe = o.evaluated_get(dg); me = oe.to_mesh()
    vs = [oe.matrix_world @ v.co for v in me.vertices]; ps = [tuple(p.vertices) for p in me.polygons]
    oe.to_mesh_clear(); return vs, ps

def overlaps(objs, eps=0.0):
    """(a, b, n_tris) for mesh objects (evaluated, posed) whose surfaces intersect."""
    dg = bpy.context.evaluated_depsgraph_get(); trees = []
    for o in objs:
        if o.type != 'MESH' or o.hide_render: continue
        vs, ps = _tris_world(o, dg)
        if ps: trees.append((o, BVHTree.FromPolygons(vs, ps, epsilon=eps)))
    out = []
    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):
            n = len(trees[i][1].overlap(trees[j][1]))
            if n: out.append((trees[i][0].name, trees[j][0].name, n))
    return out

def asset_overlaps(tops):
    """Intersection test between whole assets (each asset = all its meshes)."""
    dg = bpy.context.evaluated_depsgraph_get(); trees = []
    for t in tops:
        vs = []; ps = []
        for o in hier(t):
            if o.type != 'MESH' or o.hide_render: continue
            v, p = _tris_world(o, dg); k = len(vs); vs += v; ps += [tuple(i + k for i in q) for q in p]
        if ps: trees.append((t, BVHTree.FromPolygons(vs, ps)))
    out = []
    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):
            n = len(trees[i][1].overlap(trees[j][1]))
            if n: out.append((trees[i][0].get('lp_asset', trees[i][0].name), trees[j][0].get('lp_asset', trees[j][0].name), n))
    return out

def edge_stretch(obj):
    """max / min edge-length ratio of the evaluated (posed) mesh vs rest; >~2.2 or <0.3 means tearing/collapse."""
    dg = bpy.context.evaluated_depsgraph_get(); oe = obj.evaluated_get(dg); me = oe.to_mesh()
    ev = [v.co.copy() for v in me.vertices]; oe.to_mesh_clear()
    rest = [v.co for v in obj.data.vertices]; hi = 0; lo = 9
    for e in obj.data.edges:
        a, b = e.vertices; r0 = (rest[a] - rest[b]).length
        if r0 < 1e-5: continue
        r1 = (ev[a] - ev[b]).length / r0; hi = max(hi, r1); lo = min(lo, r1)
    return hi, lo

# ---------------- rigging ----------------
def make_armature(name, bones):
    """bones: list of (bone, head, tail, parent_or_None[, roll])."""
    ad = D.armatures.new(name + '_Armature'); arm = D.objects.new(name, ad)
    bpy.context.scene.collection.objects.link(arm)
    ad.display_type = 'STICK'; arm.show_in_front = True
    for o in bpy.context.selected_objects: o.select_set(False)
    arm.select_set(True); bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='EDIT')
    for bd in bones:
        b, h, t, p = bd[:4]
        eb = ad.edit_bones.new(b); eb.head = h; eb.tail = t
        if p: eb.parent = ad.edit_bones[p]
    bpy.ops.object.mode_set(mode='OBJECT')
    return arm

def bind(mesh, arm):
    mesh.parent = arm; mesh.location = (0, 0, 0)
    md = mesh.modifiers.new('Armature', 'ARMATURE'); md.object = arm
    return mesh

def smooth_weights(obj, arm, widths, rigid=(), reach=2.2):
    """Turn one-bone part weights into smooth joint blends (no tearing, no seams at bends).
    widths: {bone: blend half-width in m at that bone's head joint}. Vertices of a bone get blended with its parent
    near the bone's head joint, and parents get blended with a child when within reach*width of that child's joint."""
    me = obj.data; bones = arm.data.bones
    gidx = {g.name: g.index for g in obj.vertex_groups}; gname = {i: n for n, i in gidx.items()}
    joints = {}
    for b in bones:
        if b.parent is None or b.name in rigid or b.parent.name in rigid: continue
        J = arm.matrix_world @ b.head_local; dvec = (arm.matrix_world.to_3x3() @ (b.tail_local - b.head_local)).normalized()
        joints[b.name] = (b.parent.name, J, dvec, widths.get(b.name, 0.04))
    children = {}
    for c, (p, J, dv, W) in joints.items(): children.setdefault(p, []).append(c)
    def sstep(e0, e1, x):
        t = min(1, max(0, (x - e0) / (e1 - e0))); return t * t * (3 - 2 * t)
    newv = []
    for v in me.vertices:
        if not v.groups: newv.append({}); continue
        prim = gname[max(v.groups, key=lambda g: g.weight).group]
        co = obj.matrix_world @ v.co; w = {prim: 1.0}
        if prim in rigid: newv.append(w); continue
        if prim in joints:
            p, J, dv, W = joints[prim]; Rr = reach * 1.6 * W; dist = (co - J).length
            if dist < Rr:
                s = (co - J).dot(dv); f = (1 - sstep(-W, W, s)) * (1 - sstep(0.55 * Rr, Rr, dist))
                w[p] = w.get(p, 0) + w[prim] * f; w[prim] *= (1 - f)
        for c in children.get(prim, []):
            p, J, dv, W = joints[c]; Rr = reach * W; dist = (co - J).length
            if dist < Rr:
                s = (co - J).dot(dv); f = sstep(-W, W, s) * (1 - sstep(0.45 * Rr, Rr, dist))
                w[c] = w.get(c, 0) + w[prim] * f; w[prim] *= (1 - f)
        newv.append(w)
    for v, w in zip(me.vertices, newv):
        for g in list(v.groups): obj.vertex_groups[g.group].remove([v.index])
        for b, x in w.items():
            if x < 0.01: continue
            G = obj.vertex_groups.get(b) or obj.vertex_groups.new(name=b); G.add([v.index], x, 'REPLACE')

def bone_quat(arm, bone, rot_deg):
    Rb = arm.data.bones[bone].matrix_local.to_3x3()
    Rw = Euler([R(a) for a in rot_deg], 'XYZ').to_matrix()
    return (Rb.inverted() @ Rw @ Rb).to_quaternion()

def apply_pose(arm, preset, frame=None, reset=True):
    """{bone: (rx, ry, rz)} world-axis degrees at rest, or {bone: {'rot','loc','scale'}}."""
    if reset:
        for pb in arm.pose.bones:
            pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
    for bn, v in preset.items():
        if bn not in arm.pose.bones: continue
        pb = arm.pose.bones[bn]; pb.rotation_mode = 'QUATERNION'
        if not isinstance(v, dict): v = {'rot': v}
        if 'rot' in v:
            q = bone_quat(arm, bn, v['rot'])
            pb.rotation_quaternion = q if reset else pb.rotation_quaternion @ q
        if 'loc' in v: pb.location = arm.data.bones[bn].matrix_local.to_3x3().inverted() @ Vector(v['loc'])
        if 'scale' in v: pb.scale = v['scale']
    bpy.context.view_layer.update()

def add_shape(obj, kname, fn, sel=None):
    """fn(world_co, vertex_index) -> new world_co or None. sel: set of vertex indices to consider."""
    me = obj.data
    if not me.shape_keys: obj.shape_key_add(name='Basis', from_mix=False)
    k = obj.shape_key_add(name=kname, from_mix=False); mw = obj.matrix_world; inv = mw.inverted()
    for i in (sel if sel is not None else range(len(me.vertices))):
        r = fn(mw @ me.vertices[i].co, i)
        if r is not None: k.data[i].co = inv @ r
    return k

def verts_in_group(obj, g):
    if g not in obj.vertex_groups: return set()
    gi = obj.vertex_groups[g].index
    return {v.index for v in obj.data.vertices if any(x.group == gi and x.weight > 0 for x in v.groups)}

# ---------------- preview tiles ----------------
def _tile_setup(res, toon_style=False):
    s = bpy.context.scene
    s.render.resolution_x = res; s.render.resolution_y = res; s.render.resolution_percentage = 100
    s.render.film_transparent = True; s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'
    s.render.threads_mode = 'FIXED'; s.render.threads = 3
    s.render.engine = 'BLENDER_EEVEE_NEXT'; s.eevee.taa_render_samples = 16; s.render.filter_size = 0.9
    try: s.eevee.use_gtao = True
    except Exception: pass
    s.view_settings.view_transform = 'AgX'
    try: s.view_settings.look = 'AgX - Medium High Contrast'
    except Exception: pass
    if not s.world or s.world.name != 'TileWorld':
        w = D.worlds.get('TileWorld') or D.worlds.new('TileWorld'); s.world = w; w.use_nodes = True
        w.node_tree.nodes['Background'].inputs[0].default_value = (0.78, 0.8, 0.84, 1)
        w.node_tree.nodes['Background'].inputs[1].default_value = 0.85
    if not D.objects.get('TILE_Sun'):
        L = D.lights.new('TILE_Sun', 'SUN'); L.energy = 2.6; L.angle = R(30); L.color = (1, 0.96, 0.9)
        o = D.objects.new('TILE_Sun', L); o.rotation_euler = (R(48), R(8), R(-35)); s.collection.objects.link(o)
        L2 = D.lights.new('TILE_Fill', 'SUN'); L2.energy = 0.7; L2.angle = R(60); L2.color = (0.85, 0.9, 1)
        o2 = D.objects.new('TILE_Fill', L2); o2.rotation_euler = (R(60), R(0), R(140)); s.collection.objects.link(o2)

def render_tiles(pack, items, res=360, sub='_tiles', view=(0.65, -1.0, 0.5)):
    """items: dict(label, tops, prep=None, view=None, pad=1.12, box=None, persp=False)."""
    s = bpy.context.scene; outdir = f'{ROOT}/{pack}/{sub}'; os.makedirs(outdir, exist_ok=True)
    _tile_setup(res)
    cd = D.cameras.new('TileCam'); cd.type = 'ORTHO'; cd.clip_start = 0.01; cd.clip_end = 2000
    cam = D.objects.new('TileCam', cd); s.collection.objects.link(cam); s.camera = cam
    keep = {cam} | {o for o in s.objects if o.name.startswith('TILE_')}
    meta = []; homes = {}
    for i, it in enumerate(items):
        show = set()
        for t in it['tops']: show |= set(hier(t))
        for o in s.objects:
            if o in keep: continue
            o.hide_render = o not in show or bool(o.get('lp_hidden'))
        if it.get('prep'): it['prep']()
        bpy.context.view_layer.update(); pts = []; dg = bpy.context.evaluated_depsgraph_get()
        for o in show:
            if o.type != 'MESH' or o.hide_render or o.get('lp_nobounds'): continue
            oe = o.evaluated_get(dg); me = oe.to_mesh()
            st = max(1, len(me.vertices) // 600); mwx = oe.matrix_world; vv = me.vertices
            pts += [mwx @ vv[i].co for i in range(0, len(vv), st)]; oe.to_mesh_clear()
        if not pts: pts = [t.matrix_world.translation for t in it['tops']]
        if it.get('box'):
            base = it['tops'][0].matrix_world.translation; b0, b1 = Vector(it['box'][0]), Vector(it['box'][1])
            pts = [base + Vector((x, y, z)) for x in (b0.x, b1.x) for y in (b0.y, b1.y) for z in (b0.z, b1.z)]
        d = Vector(it.get('view') or view).normalized()
        q = d.to_track_quat('Z', 'Y'); cam.rotation_euler = q.to_euler()
        Rm = q.to_matrix(); right = Rm.col[0]; upv = Rm.col[1]
        xs = [p.dot(right) for p in pts]; ys = [p.dot(upv) for p in pts]; zs = [p.dot(d) for p in pts]
        cx = (min(xs) + max(xs)) / 2; cy = (min(ys) + max(ys)) / 2
        cd.ortho_scale = max(max(xs) - min(xs), max(ys) - min(ys), 0.05) * it.get('pad', 1.12)
        cam.location = right * cx + upv * cy + d * (max(zs) + 30)
        f = f'{outdir}/{i:02d}.png'; s.render.filepath = f
        bpy.ops.render.render(write_still=True)
        meta.append(dict(file=f, label=it['label']))
        if it.get('post'): it['post']()
    json.dump(meta, open(f'{outdir}/tiles.json', 'w'), indent=1)
    for o in s.objects: o.hide_render = bool(o.get('lp_hidden')) if o not in keep else o.hide_render
    D.objects.remove(cam)
    return meta

def default_items(view=None):
    return [dict(label=n, tops=[t], view=view) for n, t, c, nt in ASSETS]

def finish(pack, items=None, res=360):
    """organize -> tiles -> save .blend/.glb/assets.json. Checkpoint-friendly: call at the end of a pack script."""
    organize(pack)
    if items is None: items = default_items()
    render_tiles(pack, items, res=res)
    for o in bpy.context.scene.objects:
        if not o.name.startswith('TILE'): o.hide_render = bool(o.get('lp_hidden'))
    save_export(pack)
    print('PACK_DONE', pack, len(ASSETS))

def uv_front_faces(obj, slot, bounds=None, flip_back=True):
    """Re-UV faces using material `slot` with a front (X/Z) projection over `bounds` ((mnx,mnz),(mxx,mxz)) in local coords."""
    me = obj.data; ul = me.uv_layers.active.data
    vs = [v.co for v in me.vertices]
    if bounds is None:
        sel = {i for p in me.polygons if p.material_index == slot for i in p.vertices}
        xs = [vs[i].x for i in sel]; zs = [vs[i].z for i in sel]; bounds = ((min(xs), min(zs)), (max(xs), max(zs)))
    (x0, z0), (x1, z1) = bounds
    for p in me.polygons:
        if p.material_index != slot: continue
        for li in p.loop_indices:
            c = vs[me.loops[li].vertex_index]; ul[li].uv = ((c.x - x0) / (x1 - x0), (c.z - z0) / (z1 - z0))

def mesh_min_z(objs):
    dg = bpy.context.evaluated_depsgraph_get(); mz = 1e9
    for o in objs:
        if o.type != 'MESH': continue
        oe = o.evaluated_get(dg); me = oe.to_mesh(); mw = oe.matrix_world
        for v in me.vertices: mz = min(mz, (mw @ v.co).z)
        oe.to_mesh_clear()
    return mz

def ground_presets(arm, body, lift=None, clearance=0.0015):
    """For every pose preset: apply it, measure the lowest vertex, and bake a root z offset so the pose rests on z=0.
    lift: {preset: extra height} (e.g. jump)."""
    P = json.loads(arm['poses']); lift = lift or {}
    for name, p in P.items():
        if name.startswith('look') or name in ('head_tilt', 'happy'): continue
        root = dict(p.get('root', {})) if isinstance(p.get('root', {}), dict) else {'rot': p['root']}
        loc = list(root.get('loc', (0, 0, 0)))
        if loc[2] is None: loc[2] = 0
        root['loc'] = loc; p['root'] = root
        apply_pose(arm, p)
        mz = mesh_min_z([body])
        loc[2] = round(loc[2] - mz + clearance + lift.get(name, 0.0), 4); root['loc'] = loc
    arm['poses'] = json.dumps(P)
    apply_pose(arm, {})
