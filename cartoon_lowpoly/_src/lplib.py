# Shared low-poly asset library helpers (Blender 4.2, headless).
import bpy, bmesh, math, random, os, json
from mathutils import Vector, Matrix, Euler
R = math.radians
D = bpy.data
ROOT = '/workspace/assets_lowpoly'
ASSETS = []   # (name, top_object, category)
_M = {}

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _M.clear(); ASSETS.clear()
    s = bpy.context.scene; s.unit_settings.system = 'METRIC'; s.unit_settings.scale_length = 1.0
    return s

# ---------------- materials ----------------
def mat(name, col, rough=0.6, metal=0.0, emit=0.0, ecol=None, alpha=1.0):
    name = 'LP_' + name
    if name in _M: return _M[name]
    m = D.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = (*(ecol or col), 1)
        b.inputs['Emission Strength'].default_value = emit
    if alpha < 1:
        b.inputs['Alpha'].default_value = alpha
        try: m.surface_render_method = 'BLENDED'
        except Exception: pass
        m.blend_method = 'BLEND'
    m.diffuse_color = (*col, alpha); m.roughness = rough; m.metallic = metal
    _M[name] = m; return m

def tex_mat(name, img_path, emit=0.0, tint=(1, 1, 1)):
    """Alpha-textured card material (image packed into .blend, exported to glb)."""
    name = 'LP_' + name
    if name in _M: return _M[name]
    img = D.images.load(img_path); img.pack()
    m = D.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = img
    nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    nt.links.new(t.outputs['Alpha'], b.inputs['Alpha'])
    b.inputs['Roughness'].default_value = 1.0
    if emit:
        nt.links.new(t.outputs['Color'], b.inputs['Emission Color'])
        b.inputs['Emission Strength'].default_value = emit
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    m.blend_method = 'BLEND'; m.use_backface_culling = False
    m.diffuse_color = (*tint, 1)
    _M[name] = m; return m

# ---------------- mesh primitives (all return objects with identity transforms) ----------------
def _xf(bm, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):
    M = Matrix.Translation(Vector(loc)) @ Euler(rot).to_matrix().to_4x4() @ Matrix.Diagonal((*scale, 1))
    bmesh.ops.transform(bm, matrix=M, verts=bm.verts)

def _obj(bm, m=None, smooth=False, vg=None, name='part'):
    me = D.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = smooth
    o = D.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if m: me.materials.append(m)
    if vg:
        for g in ([vg] if isinstance(vg, str) else vg):
            G = o.vertex_groups.new(name=g); G.add(list(range(len(me.vertices))), 1.0, 'REPLACE')
    return o

def cube(size, loc=(0, 0, 0), rot=(0, 0, 0), m=None, bevel=0.0, bseg=1, vg=None, smooth=False, taper=None):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    if taper:  # scale top face (x,y) factors
        for v in bm.verts:
            if v.co.z > 0: v.co.x *= taper[0]; v.co.y *= taper[1]
    bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
    if bevel:
        bmesh.ops.bevel(bm, geom=list(bm.edges) + list(bm.verts), offset=bevel, segments=bseg, affect='EDGES', profile=0.5, clamp_overlap=True)
    _xf(bm, loc, rot)
    return _obj(bm, m, smooth, vg)

def cyl(r, h, loc=(0, 0, 0), rot=(0, 0, 0), m=None, seg=8, r2=None, vg=None, smooth=False, scale=(1, 1, 1)):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r, radius2=(r if r2 is None else r2), depth=h)
    _xf(bm, loc, rot, scale)
    return _obj(bm, m, smooth, vg)

def ball(r, loc=(0, 0, 0), m=None, seg=10, rings=7, scale=(1, 1, 1), rot=(0, 0, 0), vg=None, smooth=False, half=False):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=r)
    if half:
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -1e-4], context='VERTS')
    _xf(bm, loc, rot, scale)
    return _obj(bm, m, smooth, vg)

def ico(r, loc=(0, 0, 0), m=None, sub=1, scale=(1, 1, 1), rot=(0, 0, 0), vg=None, smooth=False):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    _xf(bm, loc, rot, scale)
    return _obj(bm, m, smooth, vg)

def torus(Rr, r, loc=(0, 0, 0), rot=(0, 0, 0), m=None, seg=12, rseg=6, vg=None, smooth=False, arc=2 * math.pi):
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
    return _obj(bm, m, smooth, vg)

def poly(verts, faces, m=None, loc=(0, 0, 0), rot=(0, 0, 0), vg=None, smooth=False, solidify=0.0):
    bm = bmesh.new(); vs = [bm.verts.new(v) for v in verts]
    for f in faces: bm.faces.new([vs[i] for i in f])
    if solidify:
        bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=solidify)
    bm.normal_update(); _xf(bm, loc, rot)
    return _obj(bm, m, smooth, vg)

def plane(w, h, loc=(0, 0, 0), rot=(0, 0, 0), m=None, vg=None, uv=True):
    """Upright card (XZ plane, facing -Y) with UVs, base at loc z."""
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in ((-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, h), (-w / 2, 0, h))]
    f = bm.faces.new(vs)
    if uv:
        ul = bm.loops.layers.uv.new('UVMap')
        for l, c in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[ul].uv = c
    _xf(bm, loc, rot)
    return _obj(bm, m, False, vg)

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
    if engine == 'WORKBENCH':
        s.render.engine = 'BLENDER_WORKBENCH'
        sh = s.display.shading
        sh.light = 'STUDIO'; sh.color_type = 'TEXTURE'; sh.show_shadows = True; sh.shadow_intensity = 0.35
        sh.show_cavity = True; sh.cavity_type = 'WORLD'; sh.show_object_outline = True; sh.object_outline_color = (0.04, 0.04, 0.06)
        sh.show_specular_highlight = True
        s.display.render_aa = '8'; s.view_settings.view_transform = 'Standard'
    else:
        s.render.engine = 'BLENDER_EEVEE_NEXT'; s.eevee.taa_render_samples = 24
        s.view_settings.view_transform = 'AgX'
        try: s.view_settings.look = 'AgX - Punchy'
        except Exception: pass
        if not s.world:
            w = D.worlds.new('TileWorld'); s.world = w; w.use_nodes = True
            w.node_tree.nodes['Background'].inputs[0].default_value = (0.05, 0.06, 0.09, 1)
            w.node_tree.nodes['Background'].inputs[1].default_value = 0.6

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
