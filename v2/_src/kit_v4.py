# Shared helpers for the v4 action packs (zombies, robbers, weapons, fx, abandoned sets, bunker). Reuses rc_cast / envkit.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from rc_cast import *
from rc_cast import _fit
import envkit as EK
from envkit import T, emit_mat, screen_mat, floor_slab, wall, window_frame, handle, cabinet, leg4, simple, fit_uv
import v2lib, bmesh
_orig_tile_setup = v2lib._tile_setup
def _tile_setup_2t(res, toon_style=False):   # keep renders at 2 threads (no concurrent Blender job; 3 threads ok)
    _orig_tile_setup(res, toon_style); bpy.context.scene.render.threads_mode = 'FIXED'; bpy.context.scene.render.threads = 3
v2lib._tile_setup = _tile_setup_2t


def pure_emit(name, col, strength=2.0, alpha=1.0):
    """Emission-only look: black base colour so fire/muzzle stay saturated under AgX (no clay look)."""
    from v2lib import _M, _matte, D
    key = 'RP_' + name
    if key in _M: return _M[key]
    m = D.materials.new(key); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0, 0, 0, 1)
    b.inputs['Emission Color'].default_value = (*col, 1)
    b.inputs['Emission Strength'].default_value = strength
    _matte(b, 1.0)
    if alpha < 0.999:
        b.inputs['Alpha'].default_value = alpha
        try: m.surface_render_method = 'DITHERED'
        except Exception: pass
    m.diffuse_color = (*col, alpha); _M[key] = m; return m

def cut(o, keep):
    """Delete faces of object o whose (world) centre fails keep(Vector)."""
    bm = bmesh.new(); bm.from_mesh(o.data); mw = o.matrix_world
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if not keep(mw @ f.calc_center_median())], context='FACES')
    bm.to_mesh(o.data); bm.free(); return o

# ---------------- clothing extras (human(P['extras'])) ----------------
def x_tatters(m, n=7, seed=1, z0=0.675, z1=0.625):
    """Ragged shirt-hem flaps hanging over the waistband (torn clothes)."""
    def f(E):
        Z, tor, w = E['Z'], E['tor'], E['w']; rr = random.Random(seed); out = []
        row = min(tor, key=lambda r: abs(r[0] - 0.65)); hw, hd, yo = row[1] * 1.13 + 0.006, row[2] * 1.14 + 0.006, row[3]
        for i in range(n):
            a = 2 * math.pi * (i + rr.uniform(-0.3, 0.3)) / n; da = 2 * math.pi / n * rr.uniform(0.2, 0.4)
            pts = []
            for aa in (a - da, a + da):
                pts.append(Vector((math.sin(aa) * hw, yo - math.cos(aa) * hd, Z(z0))))
            bot = Vector((math.sin(a) * hw * 1.03, yo - math.cos(a) * hd * 1.03, Z(z1 - rr.uniform(0, 0.03))))
            out.append(poly([pts[0], pts[1], bot], [(0, 1, 2)], m, vg='hips', solidify=0.003))
        return out
    return f

def x_tie(m):
    def f(E):
        Z, tor = E['Z'], E['tor']
        rows = [r for r in tor if 0.7 <= r[0] <= 0.93]; yf = min(r[3] - r[2] for r in rows) - 0.007
        top = Z(0.935); bot = Z(0.72)
        return [poly([Vector((-0.02, yf, top)), Vector((0.02, yf, top)), Vector((0.045, yf, bot + 0.04)), Vector((0.0, yf, bot)), Vector((-0.035, yf, bot + 0.05))],
                     [(0, 1, 2, 3, 4)], m, vg='chest', solidify=0.004),
                cube((0.05, 0.012, 0.035), (0.0, yf + 0.002, top - 0.01), m=m, vg='chest')]
    return f

def x_hardhat(m):
    def f(E):
        hc, ax = E['head_c'], E['axes']
        return [ball(1, hc + Vector((0, ax.y * 0.02, ax.z * 0.32)), m, 12, 7, (ax.x * 1.2, ax.y * 1.16, ax.z * 0.95), half=True, vg='head'),
                cyl(1, 0.008, hc + Vector((0, -ax.y * 0.1, ax.z * 0.32)), m=m, seg=14, scale=(ax.x * 1.42, ax.y * 1.5, 1), vg='head'),
                cube((ax.x * 0.16, ax.y * 2.2, 0.012), hc + Vector((0, ax.y * 0.02, ax.z * 1.26)), m=m, vg='head')]
    return f

def x_beanie(m):
    def f(E):
        hc, ax = E['head_c'], E['axes']
        return [ball(1, hc + Vector((0, ax.y * 0.04, ax.z * 0.3)), m, 14, 8, (ax.x * 1.12, ax.y * 1.12, ax.z * 0.95), half=True, vg='head'),
                lathe([(ax.x * 1.13, 0), (ax.x * 1.16, ax.z * 0.18), (ax.x * 1.12, ax.z * 0.2), (ax.x * 1.1, 0)], m, 14,
                      loc=(hc.x, hc.y + ax.y * 0.04, hc.z + ax.z * 0.22), scale=(1, ax.y / ax.x, 1), vg='head', close_top=False)]
    return f

def x_hood_up(m):
    def f(E):
        hc, ax = E['head_c'], E['axes']
        o = ball(1, hc + Vector((0, ax.y * 0.12, ax.z * 0.12)), m, 14, 10, (ax.x * 1.3, ax.y * 1.34, ax.z * 1.32), vg='head')
        cut(o, lambda c: not (c.y < hc.y - ax.y * 0.45 and c.z > hc.z - ax.z * 1.0))
        cut(o, lambda c: c.z > hc.z - ax.z * 1.05)
        o.modifiers.new('S', 'SOLIDIFY').thickness = 0.012
        bpy.context.view_layer.objects.active = o
        for mm in o.modifiers: bpy.ops.object.modifier_apply(modifier=mm.name)
        return [o]
    return f

def x_hood_down(m):
    def f(E):
        Z, w = E['Z'], E['w']; neck_r = E['tor'][-1][1] / 1.6
        return [ball(1, (0, neck_r * 1.9, Z(0.955)), m, 10, 6, (neck_r * 2.6, neck_r * 1.3, neck_r * 1.2), vg='chest')]
    return f

def x_neck_cover(m):
    def f(E):
        Z, Bh, Hh = E['Z'], E['Bh'], E['Hh']; neck_r = E['tor'][-1][1] / 1.6
        return [tube([Vector((0, 0.004, Z(0.95))), Vector((0, 0.0, Bh - 0.02 * Hh)), Vector((0, -0.004, Bh + 0.22 * Hh))], [neck_r * 1.18, neck_r * 1.1, neck_r * 1.06],
                     [m], sides=10, up=(0, -1, 0), vg=lambda c: 'neck' if c.z < Bh + 0.1 * Hh else 'head', cap=('flat', 'flat'), uv_tile=0.3)]
    return f

# ---------------- extra poses ----------------
ZOMBIE_POSES = {
    'shamble': {'spine': (10, 0, 0), 'chest': (5, 0, 4), 'neck': (8, 0, 0), 'head': (4, 14, 0), 'upperarm.L': (-58, 0, 6), 'forearm.L': (-14, 0, 0),
                'upperarm.R': (-24, 0, -4), 'forearm.R': (-12, 0, 0), 'hand.L': (-10, 0, 0), 'hips': (0, 3, 0), 'thigh.R': (0, 0, 4), 'foot.R': (0, 0, 10)},
    'arms_out': {'spine': (8, 0, 0), 'chest': (4, 0, 0), 'neck': (6, 0, 0), 'head': (-4, 8, 0), 'upperarm.L': (-84, 0, 6), 'upperarm.R': (-80, 0, -6),
                 'forearm.L': (-6, 0, 0), 'forearm.R': (-10, 0, 0), 'hand.L': (-12, 0, 0), 'hand.R': (-12, 0, 0)},
    'lunge': {'spine': (22, 0, 0), 'chest': (8, 0, 0), 'neck': (-6, 0, 0), 'head': (-14, 0, 0), 'upperarm.L': (-104, 0, 12), 'upperarm.R': (-100, 0, -12),
              'forearm.L': (-8, 0, 0), 'forearm.R': (-8, 0, 0), 'thigh.L': (-52, 0, 0), 'shin.L': (46, 0, 0), 'foot.L': (6, 0, 0),
              'thigh.R': (28, 0, 0), 'shin.R': (22, 0, 0), 'foot.R': (-24, 0, 0)},
    'idle_sway': {'spine': (5, 4, 0), 'chest': (3, 0, -3), 'neck': (8, 0, 0), 'head': (10, -16, 6), 'upperarm.L': (-8, 0, 0), 'upperarm.R': (-4, 6, 0),
                  'forearm.L': (-14, 0, 0), 'hips': (0, 3, 0)},
    'idle_sway_b': {'spine': (5, -4, 0), 'chest': (3, 0, 3), 'neck': (8, 0, 0), 'head': (10, 16, -6), 'upperarm.L': (-4, -6, 0), 'upperarm.R': (-8, 0, 0),
                    'forearm.R': (-14, 0, 0), 'hips': (0, -3, 0)},
    'fallen': {'root': {'rot': (-90, 0, 0)}, 'upperarm.L': (0, -62, 0), 'upperarm.R': (0, 70, 0), 'forearm.L': (0, -24, 0), 'forearm.R': (0, 30, 0),
               'thigh.L': (0, -10, 0), 'thigh.R': (-12, 8, 0), 'shin.R': (24, 0, 0), 'head': (-6, 0, 24), 'neck': (0, 0, 8), 'foot.L': (30, 0, 0), 'foot.R': (30, 0, 0)},
    'grab': {'spine': (14, 0, 0), 'neck': (4, 0, 0), 'head': (-6, 0, 0), 'upperarm.L': (-70, 0, 22), 'upperarm.R': (-70, 0, -22),
             'forearm.L': (-30, 0, -20), 'forearm.R': (-30, 0, 20)},
}
CRAWL_POSES = {
    'crawl_a': {'root': {'rot': (90, 0, 0)}, 'neck': (-26, 0, 0), 'head': (-34, 0, 0), 'upperarm.L': (-172, 0, -8), 'forearm.L': (-4, 0, 0), 'hand.L': (10, 0, 0),
                'upperarm.R': (-138, 0, 22), 'forearm.R': (-34, 0, -10), 'thigh.L': (0, -5, 0), 'thigh.R': (0, 12, 0), 'shin.R': (24, 0, 0), 'foot.L': (50, 0, 0), 'foot.R': (40, 0, 0)},
    'crawl_b': {'root': {'rot': (90, 0, 0)}, 'neck': (-26, 0, 0), 'head': (-34, 0, 4), 'upperarm.R': (-172, 0, 8), 'forearm.R': (-4, 0, 0), 'hand.R': (10, 0, 0),
                'upperarm.L': (-138, 0, -22), 'forearm.L': (-34, 0, 10), 'thigh.R': (0, 5, 0), 'thigh.L': (0, -12, 0), 'shin.L': (24, 0, 0), 'foot.L': (40, 0, 0), 'foot.R': (50, 0, 0)},
    'crawl_reach': {'root': {'rot': (90, 0, 0)}, 'spine': (-8, 0, 0), 'neck': (-28, 0, 0), 'head': (-36, 0, 0), 'upperarm.R': (-196, 0, 6), 'forearm.R': (-6, 0, 0),
                    'upperarm.L': (-110, 0, -26), 'forearm.L': (-70, 0, 10), 'foot.L': (50, 0, 0), 'foot.R': (50, 0, 0)},
}
ROBBER_POSES = {
    'run': {'spine': (12, 0, 0), 'neck': (-6, 0, 0), 'head': (-6, 0, 0), 'thigh.L': (-58, 0, 0), 'shin.L': (78, 0, 0), 'foot.L': (-10, 0, 0),
            'thigh.R': (30, 0, 0), 'shin.R': (62, 0, 0), 'foot.R': (10, 0, 0), 'upperarm.L': (40, -6, 0), 'forearm.L': (-80, 0, 0),
            'upperarm.R': (-52, 6, 0), 'forearm.R': (-74, 0, 0)},
    'run_b': {'spine': (12, 0, 0), 'neck': (-6, 0, 0), 'head': (-6, 0, 0), 'thigh.R': (-58, 0, 0), 'shin.R': (78, 0, 0), 'foot.R': (-10, 0, 0),
              'thigh.L': (30, 0, 0), 'shin.L': (62, 0, 0), 'foot.L': (10, 0, 0), 'upperarm.R': (40, 6, 0), 'forearm.R': (-80, 0, 0),
              'upperarm.L': (-52, -6, 0), 'forearm.L': (-74, 0, 0)},
    'crouch_sneak': {'spine': (26, 0, 0), 'chest': (6, 0, 0), 'neck': (-14, 0, 0), 'head': (-18, 0, 0), 'thigh.L': (-84, 0, -8), 'shin.L': (112, 0, 0), 'foot.L': (-28, 0, 0),
                     'thigh.R': (-40, 0, 6), 'shin.R': (118, 0, 0), 'foot.R': (-40, 0, 0), 'upperarm.L': (-34, 0, 8), 'forearm.L': (-64, 0, 0),
                     'upperarm.R': (-20, 0, -8), 'forearm.R': (-70, 0, 0)},
    'hands_up': {'upperarm.L': (0, -104, 0), 'forearm.L': (0, -70, 0), 'upperarm.R': (0, 104, 0), 'forearm.R': (0, 70, 0), 'head': (-4, 0, 0), 'chest': (-3, 0, 0)},
    'aiming': {'spine': (6, 0, 0), 'chest': (8, 0, 0), 'neck': (10, 0, 0), 'head': (12, 0, 0),
               'upperarm.R': (-96, 0, 12), 'forearm.R': (-6, 0, 6), 'hand.R': (0, 0, 4),
               'upperarm.L': (-94, 0, -16), 'forearm.L': (-10, 0, 8), 'hand.L': (0, 0, -8),
               'thigh.L': (-16, 0, -6), 'shin.L': (18, 0, 0), 'thigh.R': (4, 0, 6), 'shin.R': (8, 0, 0)},
    'aim_one_hand': {'spine': (4, 0, 6), 'chest': (6, 0, 4), 'neck': (8, 0, 4), 'head': (8, 0, 6),
                     'upperarm.R': (-96, 0, 4), 'forearm.R': (-4, 0, 0), 'hand.R': (0, 0, 0),
                     'upperarm.L': (8, -18, 0), 'forearm.L': (-16, 0, 0),
                     'thigh.L': (-10, 0, -4), 'thigh.R': (4, 0, 4)},
    'carry_duffel': {'spine': (4, 0, 10), 'chest': (0, 0, 6), 'head': (4, 0, -10),
                     'upperarm.R': (12, 52, 0), 'forearm.R': (-48, 0, 8), 'hand.R': (8, 0, 6),
                     'upperarm.L': (0, -10, 0), 'thigh.R': (0, 0, 8)},
    'carry_duffel_run': {'spine': (12, 0, 6), 'thigh.L': (-58, 0, 0), 'shin.L': (78, 0, 0), 'foot.L': (-10, 0, 0),
                         'thigh.R': (30, 0, 0), 'shin.R': (62, 0, 0), 'foot.R': (10, 0, 0),
                         'upperarm.R': (10, 24, 0), 'forearm.R': (-22, 0, 0),
                         'upperarm.L': (-52, -6, 0), 'forearm.L': (-74, 0, 0), 'head': (-6, 0, -6)},
    'peek': {'spine': (6, 0, 14), 'chest': (0, 0, 10), 'neck': (0, -6, 10), 'head': (0, -8, 12), 'upperarm.R': (-30, 0, 0), 'forearm.R': (-80, 0, 0), 'upperarm.L': (-10, 0, 0)},
    'cuffed': {'spine': (6, 0, 0), 'chest': (10, 0, 0), 'neck': (10, 0, 0), 'head': (16, 0, 0),
               'upperarm.L': (28, 24, -40), 'upperarm.R': (28, -24, 40),
               'forearm.L': (18, 0, -88), 'forearm.R': (18, 0, 88),
               'hand.L': (0, 0, -24), 'hand.R': (0, 0, 24),
               'thigh.L': (0, 0, -4), 'thigh.R': (0, 0, 4)},
}
EXTRA_EXPR = {'zombie_groan': {'MouthOpen': 0.6, 'BrowsAngry': 0.45, 'Frown': 0.4, 'Blink': 0.2}, 'zombie_snarl': {'MouthOpen': 0.35, 'MouthWide': 0.7, 'BrowsAngry': 0.9, 'Frown': 0.35},
              'zombie_blank': {'Blink': 0.35, 'MouthOpen': 0.2, 'Frown': 0.2}}

def add_poses(arm, poses, walk=None, expr=None):
    P = json.loads(arm['poses']); P.update(json.loads(json.dumps(poses))); arm['poses'] = json.dumps(P)
    if walk: arm['walk'] = json.dumps(walk)
    if expr: E = json.loads(arm['expressions']); E.update(expr); arm['expressions'] = json.dumps(E)

def rig_info(chars):
    out = {}
    for name, arm, body in chars:
        out[name] = dict(bones=len(arm.data.bones), poses=sorted(json.loads(arm['poses'])), expressions=sorted(json.loads(arm.get('expressions', '{}'))))
    return out

def write_readme(pack, title, desc, rig=None, usage=None):
    A = json.load(open(f'{ROOT}/{pack}/assets.json'))
    L = [f'# {title} (v4)', '', desc, '', 'Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).', '',
         f'![preview](preview_{pack}.png)', '',
         f'**{len(A)} assets.** Files: `{pack}.blend` (one collection per asset, marked as assets), `{pack}.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).', '',
         '| Asset | Category | Size W x D x H (m) | Notes |', '|---|---|---|---|']
    for a in A:
        s = a['size_m']; L.append(f"| {a['name']} | {a['category']} | {s[0]:.2f} x {s[1]:.2f} x {s[2]:.2f} | {a.get('note', '')} |")
    if rig:
        L += ['', '## Rigs', '', '| Character | Bones | Pose presets | Expressions |', '|---|---|---|---|']
        for n, r in rig.items(): L.append(f"| {n} | {r['bones']} | {', '.join(r['poses'])} | {', '.join(r['expressions'])} |")
    if usage: L += ['', '## Usage', '', '```python', *usage, '```']
    L += ['', '## Conventions', '', '1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.', '']
    open(f'{ROOT}/{pack}/README.md', 'w').write('\n'.join(L)); print('README', pack, len(A))

def sheet(pack, title, cols=6):
    import subprocess
    subprocess.run(['python3', '-c', f"""
import sys, json
sys.argv=['x']
exec(open('/workspace/assets_lowpoly/_src/compose.py').read().split('if __name__')[0])
ROOT='/workspace/assets_v2'
sheet({pack!r}, {title!r}, {cols})
"""], check=False)

def finish_pack(pack, items, title, desc, rig=None, usage=None, cols=6, res=300):
    finish(pack, items, res=res)
    sheet(pack, title, cols)
    write_readme(pack, title, desc, rig, usage)
