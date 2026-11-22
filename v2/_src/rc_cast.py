# Realistic cast builders shared by real_characters / real_characters2 / real_animals and the test harness.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from bodies import *
EYE = lambda n, t: tmat(n, t, 1, interp='Linear')
def mouth(): return tmat('Mouth', 'v2_mouth_dark', 0.05)

def catmats(key, eye='v2_eye_cat_green', nose='v2_nose_pink', tail=None, leg=None, face=None):
    k = key.lower()
    return dict(body=tmat(f'{key}_Fur', f'v2_fur_{k}', 0.25), leg=tmat(f'{key}_Leg', f'v2_fur_{(leg or k)}_leg', 0.2),
                tail=tmat(f'{key}_Tail', tail or f'v2_fur_{k}_tail', 0.15),
                face=tmat(f'{key}_Face', face or f'v2_face_{k}', 1), head_fur=tmat(f'{key}_HeadFur', f'v2_fur_{k}', 0.12),
                eye=EYE('Eye_' + eye, eye), nose=tmat('Nose_' + nose, nose, 0.05), inner_ear=mat('InnerEar', (0.62, 0.38, 0.36)),
                pad=tmat('PawPad', 'v2_paw_pad', 0.05))

CAT_NOTE = '; poses: stand sit loaf lie lie_side stretch jump groom swipe (+look_*, head_tilt), walk cycle'
def make_cat(key, name=None, **kw):
    eye = {'Tabby': 'v2_eye_cat_green', 'Calico': 'v2_eye_cat_green'}.get(key, 'v2_eye_cat_amber')
    Mx = catmats(key, eye=kw.pop('eye', eye), nose='v2_nose_black' if key in ('Black',) else kw.pop('nose', 'v2_nose_pink'),
                 tail={'Calico': 'v2_fur_calico', 'Black': 'v2_fur_black_leg'}.get(key))
    if key == 'Black': Mx['inner_ear'] = mat('InnerEarDark', (0.3, 0.2, 0.2))
    Q = dict(kind='cat', mats=Mx, s=1.0, body_w=1.0); Q.update(kw)
    return quadruped(name or f'Cat_{key}', Q)

def make_golden(name='Dog_Golden'):
    Md = dict(body=tmat('Golden_Fur', 'v2_fur_golden', 0.4), leg=tmat('Golden_Leg', 'v2_fur_golden_leg', 0.3), tail=tmat('Golden_Tail', 'v2_fur_golden_tail', 0.3),
              face=tmat('Golden_Face', 'v2_face_golden', 1), head_fur=tmat('Golden_HeadFur', 'v2_fur_golden', 0.2), ear=tmat('Golden_Ear', 'v2_fur_golden_ear', 0.12),
              eye=EYE('Eye_Dog', 'v2_eye_dog'), nose=tmat('Nose_Black', 'v2_nose_black', 0.05), inner_ear=mat('InnerEar', (0.62, 0.38, 0.36)),
              pad=tmat('PawPadDark', 'v2_nose_black', 0.05), collar=tmat('Collar_Red', 'v2_collar_red', 0.1), tag=tmat('Tag_Gold', 'v2_tag_gold', 0.05),
              lid_edge=mat('DogLidEdge', (0.08, 0.05, 0.04)))
    return quadruped(name, dict(kind='dog', mats=Md, s=2.35, leg_k=1.22, head_ax=(0.052, 0.05, 0.048), tail_len=0.3, tail_r=0.017, body_w=1.16, body_d=1.14,
                                eye_r=0.0064, limb_k=1.4, paw_z=0.017, paw_fwd=0.6, ear='flap', snout=dict(len=0.05, r0=(0.032, 0.03), r1=(0.026, 0.024), drop=0.36, jaw=True),
                                brow=0.07, skull_w=1.06, tail_style='feather'))

def human_mats(k, skin, face, top, pants, shoe, hair, brow, lip, eye, sock=None, **extra):
    M = dict(skin=tmat(f'{k}_Skin', skin, 0.3), face=tmat(f'{k}_Face', face, 1, interp='Linear'), top=tmat(f'{k}_Top', top[0], top[1]),
             top2=tmat(f'{k}_Top', top[0], top[1]), pants=tmat(f'{k}_Pants', pants[0], pants[1]), shoe=tmat(f'{k}_Shoe', shoe, 0.25),
             hair=tmat(f'{k}_Hair', hair, 0.18) if hair else None, brow=mat(f'{k}_Brow', brow), lip=tmat(f'{k}_Lip', lip, 0.05), eye=EYE(f'{k}_Eye', eye),
             mouth=mouth(), sock=tmat(f'{k}_Sock', sock or 'v2_sock_white', 0.2), lash=mat('Lash', (0.05, 0.04, 0.035)))
    M.update(extra); return M

def make_woman(name='Woman'):
    Mw = human_mats('Woman', 'v2_skin_woman', 'v2_face_woman', ('v2_sweater_sage', 0.35), ('v2_jeans', 0.35), 'v2_sneaker_white', 'v2_hair_brown',
                    (0.11, 0.07, 0.045), 'v2_lip_woman', 'v2_eye_brown')
    return human(name, dict(h=1.66, sex='f', mats=Mw, top='long', bottom='jeans', hair='layered', hair_len=1.02))
def make_man(name='Man'):
    Mm = human_mats('Man', 'v2_skin_man', 'v2_face_man', ('v2_tee_white', 0.35), ('v2_jeans_dark', 0.35), 'v2_shoe_black', 'v2_hair_dark',
                    (0.06, 0.042, 0.035), 'v2_lip_man', 'v2_eye_hazel')
    return human(name, dict(h=1.79, sex='m', mats=Mm, top='tee', bottom='jeans', hair='short'))
def make_kid(name='Kid'):
    Mk = human_mats('Kid', 'v2_skin_kid', 'v2_face_kid', ('v2_tee_stripe', 0.25), ('v2_shorts_khaki', 0.3), 'v2_sneaker_red', 'v2_hair_blonde',
                    (0.3, 0.21, 0.11), 'v2_lip_kid', 'v2_eye_blue')
    return human(name, dict(h=1.22, sex='m', mats=Mk, top='tee', bottom='shorts', hair='kid', head_k=1.32, width_k=0.9, limb_k=0.95, seed=5, child=0.6))

def set_face(arm, preset):
    body = [c for c in arm.children if c.type == 'MESH'][0]
    E = json.loads(arm.get('expressions', '{}')).get(preset, {})
    if body.data.shape_keys:
        for kb in body.data.shape_keys.key_blocks[1:]: kb.value = E.get(kb.name, 0.0)
    for k in ('L', 'R'):
        if f'lid.{k}' in arm.pose.bones:
            pb = arm.pose.bones[f'lid.{k}']; pb.rotation_mode = 'QUATERNION'
            pb.rotation_quaternion = bone_quat(arm, f'lid.{k}', (E.get('Blink', 0) * 62 - E.get('Wide', 0) * 14, 0, 0))
    bpy.context.view_layer.update()

def tile(label, arm, pose=None, view=(0.7, -1, 0.35), box=None, expr=None, extra_tops=()):
    def prep():
        if arm.get('poses'):
            P = json.loads(arm['poses']); apply_pose(arm, P.get(pose, {}) if pose else {})
        if expr: set_face(arm, expr)
    def post():
        if arm.get('poses'): apply_pose(arm, {})
        if expr: set_face(arm, 'neutral')
    return dict(label=label, tops=[arm, *extra_tops], prep=prep, post=post, view=view, box=box)

def face_tile(label, arm, expr='neutral'):
    hc = Vector(arm['head_c']); ax = Vector(arm['head_axes'])
    return tile(label, arm, view=(0.3, -1, 0.04), expr=expr, box=((-ax.x * 1.6, -0.2, hc.z - ax.z * 1.4), (ax.x * 1.6, 0.2, hc.z + ax.z * 1.3)))

def rig_qa(chars, path):
    qa = {}
    for name, arm, body in chars:
        P = json.loads(arm.get('poses', '{}')); worst = (0, 9)
        for pn, p in P.items():
            apply_pose(arm, p); hi, lo = edge_stretch(body); worst = (max(worst[0], hi), min(worst[1], lo))
        apply_pose(arm, {}); qa[name] = dict(max_edge_stretch=round(worst[0], 2), min_edge_stretch=round(worst[1], 2), poses=len(P))
    json.dump(qa, open(path, 'w'), indent=1); print('RIGQA', qa); return qa

# ---------------- extras (hats, glasses, uniform bits) for human(P['extras']) ----------------
def _fit(o, ia=0, ib=2):
    me = o.data; vs = [v.co for v in me.vertices]; a0 = min(v[ia] for v in vs); a1 = max(v[ia] for v in vs); b0 = min(v[ib] for v in vs); b1 = max(v[ib] for v in vs)
    ul = me.uv_layers.active.data
    for p in me.polygons:
        for li in p.loop_indices:
            c = me.vertices[me.loops[li].vertex_index].co; ul[li].uv = ((c[ia] - a0) / max(1e-6, a1 - a0), (c[ib] - b0) / max(1e-6, b1 - b0))
    return o

def x_cap(m, brim_m=None, logo=None):
    def f(E):
        hc, ax = E['head_c'], E['axes']; out = []
        out.append(ball(1, hc + Vector((0, ax.y * 0.04, ax.z * 0.3)), m, 14, 8, (ax.x * 1.13, ax.y * 1.13, ax.z * 0.86), half=True, vg='head'))
        out.append(lathe([(0, 0), (ax.x * 1.13, 0), (ax.x * 1.13, ax.z * 0.06), (0, ax.z * 0.06)], m, 14, loc=(hc.x, hc.y + ax.y * 0.04, hc.z + ax.z * 0.27), scale=(1, ax.y / ax.x, 1), vg='head'))
        b = cyl(1, 0.008, hc + Vector((0, -ax.y * 1.12, ax.z * 0.27)), m=brim_m or m, seg=14, scale=(ax.x * 0.88, ax.y * 0.62, 1), rot=(R(-12), 0, 0), vg='head')
        out.append(b); out.append(ball(ax.x * 0.1, hc + Vector((0, ax.y * 0.04, ax.z * 1.15)), m, 6, 4, vg='head'))
        if logo: out.append(_fit(cube((ax.x * 0.55, 0.004, ax.z * 0.26), hc + Vector((0, -ax.y * 1.07, ax.z * 0.55)), rot=(R(-14), 0, 0), m=logo, vg='head')))
        return out
    return f

def x_police_cap(m, band_m, visor_m, badge_m):
    def f(E):
        hc, ax = E['head_c'], E['axes']; z0 = hc.z + ax.z * 0.38
        out = [lathe([(0, ax.z * 0.62), (ax.x * 1.22, ax.z * 0.6), (ax.x * 1.3, ax.z * 0.52), (ax.x * 1.12, ax.z * 0.2), (ax.x * 1.1, 0.0), (0, 0)], m, 14,
                     loc=(hc.x, hc.y + ax.y * 0.04, z0), scale=(1, ax.y / ax.x, 1), vg='head', close_top=True, close_bottom=True),
               lathe([(ax.x * 1.115, ax.z * 0.2), (ax.x * 1.115, 0.0)], band_m, 14, loc=(hc.x, hc.y + ax.y * 0.04, z0), scale=(1.01, ax.y / ax.x * 1.01, 1), vg='head'),
               cyl(1, 0.006, hc + Vector((0, -ax.y * 1.0, ax.z * 0.36)), m=visor_m, seg=14, scale=(ax.x * 0.85, ax.y * 0.55, 1), rot=(R(-8), 0, 0), vg='head'),
               cube((ax.x * 0.24, 0.006, ax.z * 0.24), hc + Vector((0, -ax.y * 1.17, ax.z * 0.62)), m=badge_m, vg='head')]
        return out
    return f

def x_glasses(m, lens_m=None):
    def f(E):
        hc, ax = E['head_c'], E['axes']; out = []; y = hc.y - ax.y * 1.04; z = hc.z + ax.z * 0.03
        for s in (1, -1):
            out.append(torus(ax.x * 0.2, ax.x * 0.025, (s * ax.x * 0.385, y, z), (R(90), 0, 0), m, 12, 4, vg='head', scale=(1, 0.85, 1)))
            out.append(seg((s * ax.x * 0.585, y, z + ax.z * 0.02), (s * ax.x * 1.02, hc.y + ax.y * 0.2, z + ax.z * 0.06), ax.x * 0.022, m=m, sides=4, vg='head'))
        out.append(seg((-ax.x * 0.19, y, z + ax.z * 0.03), (ax.x * 0.19, y, z + ax.z * 0.03), ax.x * 0.022, m=m, sides=4, vg='head'))
        return out
    return f

def x_belt(m, pouch_m=None, holster=False):
    def f(E):
        Z, w, tor = E['Z'], E['w'], E['tor']; out = []
        hip_d = tor[2][2]; hip_w = tor[2][1]
        out.append(tube([Vector((0, 0.004 * w, Z(0.638))), Vector((0, 0.004 * w, Z(0.672)))], [(hip_d * 1.09 + 0.006, hip_w * 1.06 + 0.006)] * 2, [m], sides=14,
                        up=(0, -1, 0), vg='hips', cap=('flat', 'flat'), uv_tile=0.5))
        pm = pouch_m or m
        for ang in (-130, -50, 50, 130) if pouch_m else ():
            a = R(ang); x = math.sin(a) * (hip_w * 1.06 + 0.02); y = -math.cos(a) * (hip_d * 1.09 + 0.02)
            out.append(cube((0.045, 0.03, 0.06), (x, y, Z(0.645)), (0, 0, -a), m=pm, bevel=0.004, vg='hips'))
        if holster:
            out.append(cube((0.045, 0.06, 0.16), (-(hip_w * 1.06 + 0.03), 0.01, Z(0.6)), m=pm, bevel=0.006, vg='hips'))
        return out
    return f

def x_chest_patch(m, side=1, size=(0.06, 0.07), zf=0.865, depth_k=1.0):
    def f(E):
        Z, tor, w = E['Z'], E['tor'], E['w']
        row = min(tor, key=lambda r: abs(r[0] - zf)); d = row[2] * depth_k
        return [_fit(cube((size[0], 0.006, size[1]), (side * row[1] * 0.42, row[3] - d * 0.93 - 0.004, Z(zf)), m=m, vg='chest'))]
    return f

def x_apron(m):
    def f(E):
        Z, tor = E['Z'], E['tor']; r = min(tor, key=lambda r: abs(r[0] - 0.75))
        return [cube((r[1] * 1.5, 0.008, Z(0.9) - Z(0.45)), (0, r[3] - r[2] - 0.012, (Z(0.9) + Z(0.45)) / 2), m=m, vg='spine')]
    return f
