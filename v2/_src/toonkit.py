# Shared builders for the cartoon packs, matching the v1 lowpoly look: flat-shaded facets, chamfered (1-2 segment) bevels, matte flat colours.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from envkit import *
from v2lib import _obj, _xf
_TC = {}
def C(hexcol, emit=0.0):
    k = (hexcol, emit)
    if k not in _TC: _TC[k] = toon(hexcol.lstrip('#') + ('_E' if emit else ''), hexcol, emit)
    return _TC[k]
def TT(name, tex, tile=1.0, **kw): return tmat('T_' + name, tex, tile, rough=0.9, **kw)
def smooth_by_angle(o, ang=35):
    """Kept for API compatibility: v1 lowpoly look = FLAT shading, so this only forces flat faces."""
    for p in o.data.polygons: p.use_smooth = False
def tsimple(name, parts, cat='prop', note='', origin='base', ang=35):
    o = join(parts, name, origin=origin); smooth_by_angle(o, ang); register(name, o, cat, note); return o
def rbox(size, loc=(0, 0, 0), m=None, r=0.25, rot=(0, 0, 0), vg=None):
    """rounded box: bevel radius = r * smallest side."""
    return cube(size, loc, rot, m=m, bevel=min(size) * min(r, 0.3), bseg=1 if r < 0.2 else 2, vg=vg)
def rig_vehicle(name, body_parts, wheels, cat='vehicle', note='', ang=35):
    """Body = one mesh; each wheel = separate child object (origin at hub, spins about local X)."""
    body = join(body_parts, name, origin='keep'); smooth_by_angle(body, ang)
    kids = []
    for wn, (parts, ctr) in wheels.items():
        w = join(parts, f'{name}_{wn}', origin=None); smooth_by_angle(w, ang)
        me = w.data; me.transform(Matrix.Translation(-Vector(ctr))); w.location = Vector(ctr)
        w.parent = body; w.matrix_parent_inverse = body.matrix_world.inverted(); kids.append(w)
    register(name, body, cat, note); body['wheels'] = json.dumps([k.name for k in kids]); return body
def twheel(r, w, tire_m, hub_m, ctr, seg_=16):
    c = Vector(ctr)
    P = [cyl(r, w, c, (0, R(90), 0), tire_m, seg_, bevel=r * 0.3)]
    for s in (-1, 1): P.append(cyl(r * 0.55, 0.012, c + Vector((s * (w / 2 + 0.004), 0, 0)), (0, R(90), 0), hub_m, 12, bevel=0.004))
    return P
def uv_planar(o, axes='xz', b0=None, b1=None):
    """Planar UV over the object's local bbox (or given bounds) on the two axes named."""
    me = o.data; ul = me.uv_layers.active.data if me.uv_layers else me.uv_layers.new(name='UVMap').data
    ia, ib = 'xyz'.index(axes[0]), 'xyz'.index(axes[1])
    cs = [v.co for v in me.vertices]
    lo = b0 or (min(c[ia] for c in cs), min(c[ib] for c in cs)); hi = b1 or (max(c[ia] for c in cs), max(c[ib] for c in cs))
    for p in me.polygons:
        for li in p.loop_indices:
            c = me.vertices[me.loops[li].vertex_index].co
            ul[li].uv = ((c[ia] - lo[0]) / max(1e-6, hi[0] - lo[0]), (c[ib] - lo[1]) / max(1e-6, hi[1] - lo[1]))
    return o

# ---- v1 lowpoly facet budget: clamp segment counts so curved parts stay visibly faceted ----
import v2lib as _V
def _clamp(v, hi): return min(int(v), hi)
def cyl(r, h, loc=(0, 0, 0), rot=(0, 0, 0), m=None, seg=8, **kw): return _V.cyl(r, h, loc, rot, m, _clamp(seg, 14), **kw)
def ball(r, loc=(0, 0, 0), m=None, seg=10, rings=7, *a, **kw): return _V.ball(r, loc, m, _clamp(seg, 12), _clamp(rings, 8), *a, **kw)
def lathe(profile, m=None, seg=16, *a, **kw): return _V.lathe(profile, m, _clamp(seg, 14), *a, **kw)
def torus(Rr, r, loc=(0, 0, 0), rot=(0, 0, 0), m=None, seg=12, rseg=6, *a, **kw): return _V.torus(Rr, r, loc, rot, m, _clamp(seg, 16), _clamp(rseg, 6), *a, **kw)
