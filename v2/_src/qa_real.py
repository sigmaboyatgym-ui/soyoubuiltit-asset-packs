# Automated QA over every real_* pack blend (no renders).
# Flags floating / below-ground origins, missing images, non-Closest filters,
# missing core poses, and absurd scale.
import sys, json, os, math
sys.path.insert(0, '/workspace/assets_v2/_src')
import bpy
from mathutils import Vector

ROOT = '/workspace/assets_v2'
SKIP_MINZ = {
    # hanging, sky cards, wall decals, wall-mounted, origin at top, etc.
    'Icicle', 'Stars', 'Sun', 'Moon', 'Cloud', 'Storm_Cloud', 'Rain_Curtain', 'Lightning',
    'Bullet_Hole', 'Scorch_Mark', 'Graffiti_DeadMall', 'Graffiti_Run', 'Graffiti_NoExit',
    'Poster_Space', 'Poster_Dino', 'Poster_Ball', 'Wall_Art', 'Porch_Light', 'Flicker_Light',
    'Ceiling_Tile_Hanging', 'Ceiling_Tile_Panel', 'Caged_Light', 'Mall_Upper_Floor', 'Mall_Railing',
}
# walls / floors can have thickness below z=0 by design (floor_slab)
FLOORISH = ('Floor', 'Lawn', 'Road', 'Sidewalk', 'Asphalt', 'Walkway', 'Patch', 'Plane', 'Deck', 'Wall')

def packs():
    return sorted(p for p in os.listdir(ROOT) if p.startswith('real_') and os.path.isdir(os.path.join(ROOT, p))
                  and os.path.exists(os.path.join(ROOT, p, p + '.blend')))

def hier(top):
    return [top] + list(top.children_recursive)

def bounds(top):
    pts = []; dg = bpy.context.evaluated_depsgraph_get()
    for o in hier(top):
        if o.type != 'MESH': continue
        try:
            oe = o.evaluated_get(dg)
            for c in oe.bound_box:
                pts.append(oe.matrix_world @ Vector(c))
        except Exception:
            continue
    if not pts: return None
    xs, ys, zs = [p.x for p in pts], [p.y for p in pts], [p.z for p in pts]
    return (min(xs), min(ys), min(zs)), (max(xs), max(ys), max(zs))

issues = []
ok_n = 0
asset_n = 0

for pack in packs():
    path = os.path.join(ROOT, pack, pack + '.blend')
    bpy.ops.wm.open_mainfile(filepath=path)
    # textures
    for img in bpy.data.images:
        fp = bpy.path.abspath(img.filepath) if img.filepath else ''
        if img.source == 'GENERATED': continue
        if img.size[0] == 0 or (fp and not os.path.exists(fp) and not img.packed_file):
            issues.append((pack, img.name, 'missing_texture', fp or '(empty)'))
    # materials: Closest check
    for mat in bpy.data.materials:
        if not mat.use_nodes: continue
        for n in mat.node_tree.nodes:
            if n.type == 'TEX_IMAGE' and n.interpolation != 'Closest':
                # allow Linear on screens / labels / faces (known exceptions)
                name = (n.image.name if n.image else mat.name).lower()
                if any(s in name for s in ('screen', 'lcd', 'face', 'label', 'logo', 'sign', 'earth', 'eye', 'poster', 'map', 'crt', 'led')):
                    continue
                issues.append((pack, mat.name, 'non_closest', n.interpolation))
    # assets
    meta_path = os.path.join(ROOT, pack, 'assets.json')
    meta = {a['name']: a for a in json.load(open(meta_path))} if os.path.exists(meta_path) else {}
    # tops: objects with lp_asset
    tops = [o for o in bpy.data.objects if o.get('lp_asset') and o.parent is None]
    if not tops:
        # collection-per-asset convention: collection name == asset
        for a in meta:
            if a in bpy.data.objects:
                tops.append(bpy.data.objects[a])
    seen = set()
    for top in tops:
        name = top.get('lp_asset') or top.name
        if name in seen: continue
        seen.add(name); asset_n += 1
        b = bounds(top)
        if not b:
            issues.append((pack, name, 'no_mesh', '')); continue
        (mn, mx) = b
        size = (mx[0]-mn[0], mx[1]-mn[1], mx[2]-mn[2])
        mz = mn[2]
        # floating / buried
        skip = name in SKIP_MINZ or any(k.lower() in name.lower() for k in FLOORISH)
        if (not skip) and mz > 0.06:
            issues.append((pack, name, 'floating', f'minz={mz:.3f} size={[round(s,3) for s in size]}'))
        if (not skip) and mz < -0.08:
            issues.append((pack, name, 'below_ground', f'minz={mz:.3f}'))
        if max(size) > 40 or (max(size) < 0.004 and name not in ('Coin',)):
            issues.append((pack, name, 'absurd_scale', f'size={[round(s,3) for s in size]}'))
        # flipped normals: a lot of inward-facing is suspicious
        inward = 0; total = 0
        for o in hier(top):
            if o.type != 'MESH' or not o.data: continue
            mw = o.matrix_world
            for p in o.data.polygons:
                c = mw @ p.center
                nrm = mw.to_3x3() @ p.normal
                # from origin-ish of object
                mid = Vector(((mn[0]+mx[0])/2, (mn[1]+mx[1])/2, (mn[2]+mx[2])/2))
                if nrm.length > 1e-8 and (c - mid).length > 1e-8:
                    total += 1
                    if nrm.dot(c - mid) < 0: inward += 1
        if total > 20 and inward / total > 0.72:
            issues.append((pack, name, 'flipped_normals', f'{inward}/{total} inward'))
        # poses
        arms = [o for o in hier(top) if o.type == 'ARMATURE']
        if top.type == 'ARMATURE': arms = [top] + arms
        for arm in arms:
            if 'poses' not in arm: 
                issues.append((pack, name, 'missing_poses', arm.name)); continue
            try:
                P = json.loads(arm['poses'])
            except Exception:
                issues.append((pack, name, 'bad_poses', arm.name)); continue
            kind = arm.get('rp_kind') or ''
            need = ['stand', 'sit', 'lie_side'] if kind in ('cat', 'dog') or any('leg.FL' in (p or {}) for p in P.values() if isinstance(p, dict)) else ['stand', 'walk', 'sit']
            miss = [k for k in need if k not in P]
            if miss:
                issues.append((pack, name, 'missing_pose_keys', ','.join(miss)))
            ok_n += 1

# write report
out = '/workspace/assets_v2/_src/QA_REPORT.md'
lines = [f'# Real pack QA report', f'Assets inspected: {asset_n}. Armatures with poses ok-ish: {ok_n}. Issues: {len(issues)}.', '']
by = {}
for pack, name, kind, detail in issues:
    by.setdefault(kind, []).append((pack, name, detail))
for kind, rows in sorted(by.items()):
    lines.append(f'## {kind} ({len(rows)})')
    for pack, name, detail in rows:
        lines.append(f'- `{pack}` / `{name}`: {detail}')
    lines.append('')
open(out, 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines[:80]))
print('...' if len(lines)>80 else '')
print('QA_DONE', len(issues), 'issues, report', out)
