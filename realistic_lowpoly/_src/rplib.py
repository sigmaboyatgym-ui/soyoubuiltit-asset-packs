# Shared helpers for the "realpoly" packs: low-poly geometry + crunchy photo-ish textures (Blender 4.2, headless).
import bpy, bmesh, math, random, os, json
from mathutils import Vector, Matrix, Euler
from mathutils.bvhtree import BVHTree
R = math.radians
D = bpy.data
ROOT = '/workspace/assets_realpoly'
TEX = ROOT + '/textures'
ASSETS = []
_M = {}

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _M.clear(); ASSETS.clear()
    s = bpy.context.scene; s.unit_settings.system = 'METRIC'
    return s

# ---------------- materials ----------------
def tmat(name, tex, tile=1.0, rough=0.92, tint=None, emit=0.0, alpha=False):
    """Matte image-textured material. tile = metres covered by one texture repeat (used by box UVs).
    Interpolation is Closest (crunchy pixels). Image is packed into the .blend."""
    key = 'RP_' + name
    if key in _M: return _M[key]
    p = f'{TEX}/{tex}.png'
    img = D.images.get(tex + '.png') or D.images.load(p)
    img.pack()
    m = D.materials.new(key); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = img; t.interpolation = 'Closest'; t.location = (-400, 200)
    out = t.outputs['Color']
    if tint:
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1
        nt.links.new(out, mx.inputs[6]); mx.inputs[7].default_value = (*tint, 1); out = mx.outputs[2]
    nt.links.new(out, b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = 0.15
    if emit:
        nt.links.new(out, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    if alpha:
        nt.links.new(t.outputs['Alpha'], b.inputs['Alpha'])
        try: m.surface_render_method = 'DITHERED'
        except Exception: pass
    m['tile'] = tile
    import numpy as _np
    px = _np.array(img.pixels[:]).reshape(-1, 4)[:, :3].mean(0)
    m.diffuse_color = (*px, 1); m.roughness = rough
    _M[key] = m; return m

def mat(name, col, rough=0.9, emit=0.0):
    key = 'RP_' + name
    if key in _M: return _M[key]
    m = D.materials.new(key); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = 0.15
    if emit: b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
    m.diffuse_color = (*col, 1); _M[key] = m; return m

def box_uv(bm, tile=1.0, mode='box', bounds=None):
    """Write UVs. mode 'box': tri-planar by dominant normal, scaled so one repeat = `tile` metres.
    mode 'front': project X/Z onto 0..1 of the bounds (faces, labels). mode 'top': X/Y 0..1."""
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

# ---------------- mesh primitives (all return objects with identity transforms) ----------------
def _xf(bm, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):
    M = Matrix.Translation(Vector(loc)) @ Euler(rot).to_matrix().to_4x4() @ Matrix.Diagonal((*scale, 1))
    bmesh.ops.transform(bm, matrix=M, verts=bm.verts)

def _obj(bm, m=None, smooth=False, vg=None, name='part', uv='box', bounds=None):
    bm.normal_update()
    if uv: box_uv(bm, (m.get('tile', 1.0) if m else 1.0), uv, bounds)
    me = D.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = smooth
    o = D.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if m: me.materials.append(m)
    if vg:
        for g in ([vg] if isinstance(vg, str) else vg):
            G = o.vertex_groups.new(name=g); G.add(list(range(len(me.vertices))), 1.0, 'REPLACE')
    return o

def cube(size, loc=(0, 0, 0), rot=(0, 0, 0), m=None, bevel=0.0, bseg=1, vg=None, smooth=False, taper=None, uv='box'):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    if taper:  # scale top face (x,y) factors
        for v in bm.verts:
            if v.co.z > 0: v.co.x *= taper[0]; v.co.y *= taper[1]
    bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
    if bevel:
        bmesh.ops.bevel(bm, geom=list(bm.edges) + list(bm.verts), offset=bevel, segments=bseg, affect='EDGES', profile=0.5, clamp_overlap=True)
    _xf(bm, loc, rot)
    return _obj(bm, m, smooth, vg, uv=uv)

def cyl(r, h, loc=(0, 0, 0), rot=(0, 0, 0), m=None, seg=8, r2=None, vg=None, smooth=False, scale=(1, 1, 1), uv='box'):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r, radius2=(r if r2 is None else r2), depth=h)
    _xf(bm, loc, rot, scale)
    return _obj(bm, m, smooth, vg, uv=uv)

def ball(r, loc=(0, 0, 0), m=None, seg=10, rings=7, scale=(1, 1, 1), rot=(0, 0, 0), vg=None, smooth=False, half=False, uv='box'):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=r)
    if half:
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -1e-4], context='VERTS')
    _xf(bm, loc, rot, scale)
    return _obj(bm, m, smooth, vg, uv=uv)

def ico(r, loc=(0, 0, 0), m=None, sub=1, scale=(1, 1, 1), rot=(0, 0, 0), vg=None, smooth=False, uv='box'):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    _xf(bm, loc, rot, scale)
    return _obj(bm, m, smooth, vg, uv=uv)

def torus(Rr, r, loc=(0, 0, 0), rot=(0, 0, 0), m=None, seg=12, rseg=6, vg=None, smooth=False, arc=2 * math.pi, uv='box'):
    bm = bmesh.new(); rows = []
    closed = arc >= 2 * math.pi - 1e-6
    n = seg if closed else seg + 1
    for i in range(n):
        a = arc * i / seg; row = []
        for j in range(rseg):
            b = 2 * math.pi * j / rseg
            row.append(bm.verts.new(((Rr + r * math.cos(b)) * math.cos(a), (Rr + r * math.cos(b)) * math.sin(a), r * math.sin(b))))
        rows.append(row)
    for i in range(seg if closed else seg):
        r0 = rows[i]; r1 = rows[(i + 1) % n]
        for j in range(rseg):
            bm.faces.new((r0[j], r1[j], r1[(j + 1) % rseg], r0[(j + 1) % rseg]))
    _xf(bm, loc, rot)
    return _obj(bm, m, smooth, vg, uv=uv)

def poly(verts, faces, m=None, loc=(0, 0, 0), rot=(0, 0, 0), vg=None, smooth=False, solidify=0.0, uv='box'):
    bm = bmesh.new(); vs = [bm.verts.new(v) for v in verts]
    for f in faces: bm.faces.new([vs[i] for i in f])
    if solidify:
        bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=solidify)
    bm.normal_update(); _xf(bm, loc, rot)
    return _obj(bm, m, smooth, vg, uv=uv)

def plane(w, h, loc=(0, 0, 0), rot=(0, 0, 0), m=None, vg=None, uv=True):
    """Upright card (XZ plane, facing -Y) with UVs, base at loc z."""
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in ((-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, h), (-w / 2, 0, h))]
    f = bm.faces.new(vs)
    if uv:
        ul = bm.loops.layers.uv.new('UVMap')
        for l, c in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[ul].uv = c
    _xf(bm, loc, rot)
    return _obj(bm, m, False, vg, uv=None if uv is True else uv)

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
    if origin == 'base':
        set_origin(o, 'base')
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
    ASSETS.append((name, top, cat, note))
    return top

def hier(top):
    return [top] + list(top.children_recursive)

def local_bounds(top):
    pts = []
    dg = bpy.context.evaluated_depsgraph_get()
    for o in hier(top):
        if o.type != 'MESH' or o.get('lp_nobounds'): continue
        oe = o.evaluated_get(dg)
        pts += [oe.matrix_world @ Vector(c) for c in oe.bound_box]
    if not pts: pts = [top.matrix_world.translation.copy()]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return mn, mx

def organize(pack, gap=0.6, row_w=None):
    """Put each asset in its own collection under the pack collection and lay out in rows (x), rows along +y."""
    s = bpy.context.scene
    pc = D.collections.new(pack.upper() if False else pack); s.collection.children.link(pc)
    for name, top, cat, note in ASSETS:
        c = D.collections.new(name); pc.children.link(c)
        for o in hier(top):
            for uc in list(o.users_collection): uc.objects.unlink(o)
            c.objects.link(o)
    bpy.context.view_layer.update()
    sizes = []
    for name, top, cat, note in ASSETS:
        top.location = (0, 0, 0); bpy.context.view_layer.update()
        mn, mx = local_bounds(top); sizes.append((mn, mx))
    total = sum((mx.x - mn.x) + gap for mn, mx in sizes)
    row_w = row_w or max(6.0, math.sqrt(total * max(mx.y - mn.y + gap for mn, mx in sizes)) * 1.3)
    x = 0; y = 0; rowd = 0
    for (name, top, cat, note), (mn, mx) in zip(ASSETS, sizes):
        w = mx.x - mn.x; d = mx.y - mn.y
        if x > 0 and x + w > row_w: x = 0; y += rowd + gap; rowd = 0
        top.location = (x - mn.x, y - mn.y, 0); top['lp_home'] = tuple(top.location)
        x += w + gap; rowd = max(rowd, d)
    bpy.context.view_layer.update()
    return pc

def save_export(pack, per_asset=True):
    d = f'{ROOT}/{pack}'; os.makedirs(d + '/glb', exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=f'{d}/{pack}.blend', compress=True)
    kw = dict(export_format='GLB', export_apply=False, export_yup=True, export_skins=True, export_morph=True,
              export_lights=False, export_cameras=False, export_animations=True, export_extras=True)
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
    json.dump([dict(name=n, category=c, note=nt) for n, t, c, nt in ASSETS], open(f'{d}/assets.json', 'w'), indent=1)

# ---------------- rigging ----------------
def make_armature(name, bones):
    """bones: list of (bone, head, tail, parent_or_None)."""
    ad = D.armatures.new(name + '_Armature'); arm = D.objects.new(name, ad)
    bpy.context.scene.collection.objects.link(arm)
    ad.display_type = 'STICK'; arm.show_in_front = True
    for o in bpy.context.selected_objects: o.select_set(False)
    arm.select_set(True); bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='EDIT')
    for b, h, t, p in bones:
        eb = ad.edit_bones.new(b); eb.head = h; eb.tail = t
        if p: eb.parent = ad.edit_bones[p]
    bpy.ops.object.mode_set(mode='OBJECT')
    return arm

def bind(mesh, arm):
    mesh.parent = arm; mesh.location = (0, 0, 0)
    md = mesh.modifiers.new('Armature', 'ARMATURE'); md.object = arm
    return mesh

def group_verts(me, obj, gname):
    gi = obj.vertex_groups[gname].index
    return [v.index for v in me.vertices if any(g.group == gi for g in v.groups)]

def add_shape(obj, kname, edits):
    """edits: list of (group_name, fn(co, center)->Vector)."""
    me = obj.data
    if not me.shape_keys: obj.shape_key_add(name='Basis', from_mix=False)
    k = obj.shape_key_add(name=kname, from_mix=False)
    for g, fn in edits:
        if g not in obj.vertex_groups: continue
        idx = group_verts(me, obj, g)
        if not idx: continue
        c = sum((me.vertices[i].co for i in idx), Vector()) / len(idx)
        for i in idx:
            k.data[i].co = fn(k.data[i].co.copy(), c)
    return k

def strip_groups(obj, prefix='F_'):
    for g in list(obj.vertex_groups):
        if g.name.startswith(prefix): obj.vertex_groups.remove(g)

def set_shapes(obj, values):
    ks = obj.data.shape_keys
    if not ks: return
    for kb in ks.key_blocks[1:]: kb.value = values.get(kb.name, 0.0)

def pose(arm, rots):
    """rots: {bone: (x,y,z) degrees} euler in bone space."""
    for pb in arm.pose.bones:
        pb.rotation_mode = 'XYZ'; pb.rotation_euler = [R(a) for a in rots.get(pb.name, (0, 0, 0))]

# ---------------- preview tiles ----------------
def _tile_setup(engine, res):
    s = bpy.context.scene
    s.render.resolution_x = res; s.render.resolution_y = res; s.render.resolution_percentage = 100
    s.render.film_transparent = True; s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'
    s.render.threads_mode = 'FIXED'; s.render.threads = 2
    s.render.engine = 'BLENDER_EEVEE_NEXT'; s.eevee.taa_render_samples = 12
    s.render.filter_size = 0.8
    s.view_settings.view_transform = 'AgX'
    try: s.view_settings.look = 'AgX - Medium High Contrast'
    except Exception: pass
    if not s.world:
        w = D.worlds.new('TileWorld'); s.world = w; w.use_nodes = True
        w.node_tree.nodes['Background'].inputs[0].default_value = (0.75, 0.78, 0.82, 1)
        w.node_tree.nodes['Background'].inputs[1].default_value = 0.9
    if not D.objects.get('TILE_Sun'):
        L = D.lights.new('TILE_Sun', 'SUN'); L.energy = 2.2; L.angle = R(25); L.color = (1, 0.96, 0.9)
        o = D.objects.new('TILE_Sun', L); o.rotation_euler = (R(50), R(10), R(-35)); s.collection.objects.link(o)

def render_tiles(pack, items, engine='WORKBENCH', res=400, sub='_tiles', view=(0.65, -1.0, 0.55)):
    """items: list of dict(label, tops, prep=None, view=None, pad=1.12)."""
    s = bpy.context.scene
    outdir = f'{ROOT}/{pack}/{sub}'; os.makedirs(outdir, exist_ok=True)
    _tile_setup(engine, res)
    cd = D.cameras.new('TileCam'); cd.type = 'ORTHO'; cd.clip_start = 0.01; cd.clip_end = 2000
    cam = D.objects.new('TileCam', cd); s.collection.objects.link(cam); s.camera = cam
    keep = {cam} | {o for o in s.objects if o.name.startswith('TILE_')}
    meta = []
    for i, it in enumerate(items):
        show = set()
        for t in it['tops']: show |= set(hier(t))
        for o in s.objects:
            if o in keep: continue
            o.hide_render = o not in show or bool(o.get('lp_hidden'))
        if it.get('prep'): it['prep']()
        bpy.context.view_layer.update()
        pts = []
        dg = bpy.context.evaluated_depsgraph_get()
        for o in show:
            if o.type not in ('MESH',) or o.hide_render or o.get('lp_nobounds'): continue
            oe = o.evaluated_get(dg)
            pts += [oe.matrix_world @ Vector(c) for c in oe.bound_box]
        if not pts: pts = [t.matrix_world.translation for t in it['tops']]
        if it.get('box'):
            base = it['tops'][0].matrix_world.translation; b0, b1 = Vector(it['box'][0]), Vector(it['box'][1])
            pts = [base + Vector((x, y, z)) for x in (b0.x, b1.x) for y in (b0.y, b1.y) for z in (b0.z, b1.z)]
        d = Vector(it.get('view') or view).normalized()
        q = d.to_track_quat('Z', 'Y'); cam.rotation_euler = q.to_euler()
        Rm = q.to_matrix(); right = Rm.col[0]; up = Rm.col[1]
        xs = [p.dot(right) for p in pts]; ys = [p.dot(up) for p in pts]; zs = [p.dot(d) for p in pts]
        cx = (min(xs) + max(xs)) / 2; cy = (min(ys) + max(ys)) / 2
        cd.ortho_scale = max(max(xs) - min(xs), max(ys) - min(ys), 0.05) * it.get('pad', 1.12)
        cam.location = right * cx + up * cy + d * (max(zs) + 20)
        f = f'{outdir}/{i:02d}.png'; s.render.filepath = f
        bpy.ops.render.render(write_still=True)
        meta.append(dict(file=f, label=it['label']))
    json.dump(meta, open(f'{outdir}/tiles.json', 'w'), indent=1)
    return meta

def default_items():
    return [dict(label=n, tops=[t]) for n, t, c, nt in ASSETS]


# ---------------- world-axis posing ----------------
def bone_quat(arm, bone, rot_deg):
    """Rotation given as (x, y, z) degrees about WORLD axes (relative to the bone's rest orientation, armature
    unrotated) -> pose-bone local quaternion. Makes presets readable: -X pitches 'forward/up', +Z turns left."""
    b = arm.data.bones[bone]
    Rb = b.matrix_local.to_3x3()
    if b.parent:  # local relative to parent rest
        pass
    Rw = Euler([R(a) for a in rot_deg], 'XYZ').to_matrix()
    return (Rb.inverted() @ Rw @ Rb).to_quaternion()

def apply_pose(arm, preset, frame=None, reset=True):
    """preset: {bone: (rx, ry, rz)} or {bone: {'rot': (..), 'loc': (..), 'scale': (..)}} (world-axis degrees / metres)."""
    if reset:
        for pb in arm.pose.bones:
            pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
    for bn, v in preset.items():
        if bn not in arm.pose.bones: continue
        pb = arm.pose.bones[bn]; pb.rotation_mode = 'QUATERNION'
        if not isinstance(v, dict): v = {'rot': v}
        if 'rot' in v: pb.rotation_quaternion = bone_quat(arm, bn, v['rot'])
        if 'loc' in v:
            Rb = arm.data.bones[bn].matrix_local.to_3x3()
            pb.location = Rb.inverted() @ Vector(v['loc'])
        if 'scale' in v: pb.scale = v['scale']
        if frame is not None:
            pb.keyframe_insert('rotation_quaternion', frame=frame); pb.keyframe_insert('location', frame=frame); pb.keyframe_insert('scale', frame=frame)

def overlaps(objs, eps=0.0):
    """Return list of (a, b, n_tris) for mesh objects whose evaluated surfaces intersect."""
    dg = bpy.context.evaluated_depsgraph_get(); trees = []
    for o in objs:
        if o.type != 'MESH': continue
        oe = o.evaluated_get(dg); me = oe.to_mesh()
        vs = [oe.matrix_world @ v.co for v in me.vertices]; ps = [tuple(p.vertices) for p in me.polygons]
        trees.append((o, BVHTree.FromPolygons(vs, ps, epsilon=eps))); oe.to_mesh_clear()
    out = []
    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):
            n = len(trees[i][1].overlap(trees[j][1]))
            if n: out.append((trees[i][0].name, trees[j][0].name, n))
    return out

def seg(a, b, r1, r2=None, m=None, sides=8, vg=None, uv='box', scale_xy=(1, 1)):
    """Cylinder from point a to point b."""
    a = Vector(a); b = Vector(b); d = b - a; L = d.length
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=sides, radius1=r1, radius2=(r1 if r2 is None else r2), depth=L)
    bmesh.ops.scale(bm, vec=Vector((scale_xy[0], scale_xy[1], 1)), verts=bm.verts)
    q = Vector((0, 0, 1)).rotation_difference(d.normalized())
    M = Matrix.Translation((a + b) / 2) @ q.to_matrix().to_4x4()
    bmesh.ops.transform(bm, matrix=M, verts=bm.verts)
    return _obj(bm, m, False, vg, uv=uv)

def lathe(profile, m=None, seg=16, loc=(0, 0, 0), vg=None, uv='box', close_top=False):
    """Revolve a list of (r, z) points around Z (r=0 points collapse). Open polyline -> surface."""
    bm = bmesh.new(); rings = []
    for (r, z) in profile:
        rings.append([bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)])
    for a, b in zip(rings, rings[1:]):
        for i in range(seg):
            try: bm.faces.new((a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i]))
            except ValueError: pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    if close_top:
        bmesh.ops.contextual_create(bm, geom=[e for e in bm.edges if e.is_boundary and all(abs(v.co.z - profile[-1][1]) < 1e-6 for v in e.verts)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    _xf(bm, loc)
    return _obj(bm, m, False, vg, uv=uv)

def glass_mat(name='Glass', col=(0.8, 0.86, 0.9), alpha=0.05):
    key = 'RP_' + name
    if key in _M: return _M[key]
    m = D.materials.new(key); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Alpha'].default_value = alpha; b.inputs['Roughness'].default_value = 0.1
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    m.blend_method = 'BLEND'; m.use_backface_culling = False; m.diffuse_color = (*col, alpha)
    _M[key] = m; return m

def wall_with_hole(w, h, t, hole, m, base_m=None, vg=None):
    """hole = (x0, x1, z0, z1) in wall-local coords (x centred). Wall front face at y=-t/2. Returns parts list."""
    x0, x1, z0, z1 = hole; P = []
    def box(xa, xb, za, zb):
        if xb - xa > 1e-4 and zb - za > 1e-4:
            P.append(cube((xb - xa, t, zb - za), ((xa + xb) / 2, 0, (za + zb) / 2), m=m))
    box(-w / 2, x0, 0, h); box(x1, w / 2, 0, h); box(x0, x1, 0, z0); box(x0, x1, z1, h)
    return P
