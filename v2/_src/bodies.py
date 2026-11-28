# Smooth-skinned character builders for v2 (humans + quadrupeds). One continuous skinned mesh per character:
# limbs are tubes that run into the torso, clothing hems are geometry steps on the same tube (no rigid seams),
# joints blend weights (smooth_weights) so bends don't tear. Eyes/lids are rigid on their own bones (gaze/blink).
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from v2lib import *
from v2lib import _obj, _xf

def lerpv(a, b, t): return Vector(a).lerp(Vector(b), t)
def sstep(e0, e1, x):
    t = min(1, max(0, (x - e0) / (e1 - e0))); return t * t * (3 - 2 * t)
def gauss(x, s): return math.exp(-(x / s) ** 2)

# ============================================================ HUMANS ============================================================
HUMAN_EXPR_KEYS = ['Smile', 'Frown', 'MouthOpen', 'BrowsUp', 'BrowsAngry', 'BrowsWorried', 'CheekRaise', 'MouthWide']
HUMAN_EXPR = {
    'neutral': {}, 'happy': {'Smile': 1, 'CheekRaise': 0.6, 'BrowsUp': 0.2}, 'laugh': {'Smile': 1, 'MouthOpen': 0.7, 'CheekRaise': 1, 'Blink': 0.45},
    'smirk': {'Smile': 0.45, 'BrowsAngry': 0.2, 'Blink': 0.2}, 'sad': {'Frown': 0.9, 'BrowsWorried': 1, 'Blink': 0.25},
    'worried': {'BrowsWorried': 1, 'Frown': 0.4, 'MouthWide': 0.3}, 'shock': {'MouthOpen': 1, 'BrowsUp': 1, 'Wide': 1},
    'angry': {'BrowsAngry': 1, 'Frown': 0.7, 'Blink': 0.3, 'MouthWide': 0.3}, 'suspicious': {'BrowsAngry': 0.45, 'Blink': 0.5, 'Frown': 0.15},
    'sleepy': {'Blink': 0.7, 'BrowsWorried': 0.2}, 'eyes_closed': {'Blink': 1}, 'disgust': {'Frown': 0.6, 'BrowsAngry': 0.6, 'CheekRaise': 0.5, 'Blink': 0.35},
    'scared': {'BrowsWorried': 1, 'MouthOpen': 0.45, 'Wide': 1, 'MouthWide': 0.6}, 'excited': {'Smile': 1, 'MouthOpen': 0.5, 'BrowsUp': 0.8, 'Wide': 0.6},
    'confused': {'BrowsWorried': 0.6, 'BrowsAngry': 0.3, 'Frown': 0.25}, 'determined': {'BrowsAngry': 0.6, 'Smile': 0.2, 'Blink': 0.15},
    'smug': {'Smile': 0.6, 'Blink': 0.45, 'BrowsUp': 0.3}, 'cry': {'Frown': 1, 'BrowsWorried': 1, 'MouthOpen': 0.35, 'Blink': 0.6, 'MouthWide': 0.6},
}

HUMAN_POSES = {
    'stand': {},
    'stand_relaxed': {'upperarm.L': (0, -4, 0), 'upperarm.R': (0, 4, 0), 'forearm.L': (-8, 0, 0), 'forearm.R': (-8, 0, 0), 'hips': (0, 2, 0), 'head': (2, -3, 0)},
    'sit': {'root': {'loc': (0, 0, None)}, 'hips': (6, 0, 0), 'thigh.L': (-90, 0, -4), 'thigh.R': (-90, 0, 4), 'shin.L': (88, 0, 0), 'shin.R': (88, 0, 0),
            'upperarm.L': (-14, -4, 0), 'upperarm.R': (-14, 4, 0), 'forearm.L': (-62, 0, 6), 'forearm.R': (-62, 0, -6), 'spine': (3, 0, 0)},
    'sit_floor': {'thigh.L': (-80, 0, -28), 'thigh.R': (-80, 0, 28), 'shin.L': (100, 0, 45), 'shin.R': (100, 0, -45),
                  'upperarm.L': (-20, -10, 0), 'upperarm.R': (-20, 10, 0), 'forearm.L': (-40, 0, 0), 'forearm.R': (-40, 0, 0), 'spine': (10, 0, 0)},
    'lie_back': {'root': {'rot': (-90, 0, 0)}, 'upperarm.L': (0, -14, 0), 'upperarm.R': (0, 14, 0), 'head': (-8, 0, 0)},
    'lie_sleep': {'root': {'rot': (-90, 0, 0)}, 'upperarm.L': (-4, -7, 0), 'forearm.L': (-12, 0, 0), 'upperarm.R': (-14, 4, 0), 'forearm.R': (-20, -70, 0),
                  'thigh.L': (0, 0, -2), 'thigh.R': (-2, 0, 3), 'shin.R': (4, 0, 0), 'foot.L': (18, 0, 0), 'foot.R': (18, 0, 0), 'head': (4, 0, 14), 'neck': (2, 0, 4)},
    'carry': {'upperarm.L': (-24, 0, 0), 'upperarm.R': (-24, 0, 0), 'forearm.L': (-56, 0, -16), 'forearm.R': (-56, 0, 16), 'hand.L': (0, 0, -20), 'hand.R': (0, 0, 20),
              'spine': (-3, 0, 0), 'head': (4, 0, 0)},
    'hold_phone': {'upperarm.R': (-30, 6, -8), 'forearm.R': (-95, 0, 18), 'hand.R': (0, 0, 0), 'head': (16, 0, 0), 'neck': (8, 0, 0)},
    'point': {'upperarm.R': (-85, 0, 4), 'forearm.R': (-6, 0, 0), 'head': (0, 0, -6)},
    'wave': {'upperarm.R': (0, 128, 0), 'forearm.R': (0, 32, 0), 'hand.R': (0, 8, 0), 'chest': (0, 4, 0), 'head': (0, 0, -4)},
    'arms_crossed': {'upperarm.L': (-30, -6, 16), 'upperarm.R': (-26, 6, -16), 'forearm.L': (-96, 0, -88), 'forearm.R': (-100, 0, 84)},
    'hands_on_hips': {'upperarm.L': (8, -42, 0), 'upperarm.R': (8, 42, 0), 'forearm.L': (8, 78, 0), 'forearm.R': (8, -78, 0)},
    'facepalm': {'upperarm.R': (-60, 0, -25), 'forearm.R': (-110, 0, 40), 'head': (22, 0, 0), 'neck': (10, 0, 0)},
    'shrug': {'upperarm.L': (-10, -18, 0), 'upperarm.R': (-10, 18, 0), 'forearm.L': (-80, 0, -40), 'forearm.R': (-80, 0, 40), 'head': (0, 8, 0)},
    'reach': {'upperarm.R': (-110, 0, 0), 'forearm.R': (-10, 0, 0), 'upperarm.L': (-20, 0, 0), 'spine': (6, 0, 0)},
    'typing': {'upperarm.L': (-28, -10, 10), 'upperarm.R': (-28, 10, -10), 'forearm.L': (-62, 0, -18), 'forearm.R': (-62, 0, 18), 'head': (14, 0, 0)},
    'walk': {'thigh.L': (-24, 0, 0), 'shin.L': (8, 0, 0), 'thigh.R': (18, 0, 0), 'shin.R': (26, 0, 0), 'upperarm.L': (16, -4, 0), 'upperarm.R': (-16, 4, 0),
             'forearm.L': (-10, 0, 0), 'forearm.R': (-24, 0, 0)},
    'look_left': {'neck': (0, 0, 14), 'head': (0, 0, 22)}, 'look_right': {'neck': (0, 0, -14), 'head': (0, 0, -22)},
    'look_up': {'neck': (-10, 0, 0), 'head': (-18, 0, 0)}, 'look_down': {'neck': (12, 0, 0), 'head': (20, 0, 0)},
    'talk': {'upperarm.R': (-36, 22, 0), 'forearm.R': (-72, 0, 18), 'hand.R': (0, 0, 12), 'upperarm.L': (-8, -8, 0),
             'head': (2, 0, -4), 'spine': (2, 0, 3)},
    'celebrate': {'upperarm.L': (0, -128, 0), 'forearm.L': (0, -24, 0), 'upperarm.R': (0, 128, 0), 'forearm.R': (0, 24, 0),
                  'head': (-10, 0, 0), 'spine': (-6, 0, 0), 'chest': (-4, 0, 0)},
    'fall': {'root': {'rot': (-55, 0, 18)}, 'spine': (-8, 0, 0), 'head': (-16, 0, 8),
             'upperarm.L': (0, -86, 0), 'forearm.L': (-20, 0, 0), 'upperarm.R': (0, 90, 0), 'forearm.R': (-16, 0, 0),
             'thigh.L': (-48, 0, -8), 'shin.L': (20, 0, 0), 'thigh.R': (16, 0, 8), 'shin.R': (36, 0, 0)},
    'run': {'spine': (12, 0, 0), 'neck': (-6, 0, 0), 'head': (-6, 0, 0), 'thigh.L': (-58, 0, 0), 'shin.L': (78, 0, 0), 'foot.L': (-10, 0, 0),
            'thigh.R': (30, 0, 0), 'shin.R': (62, 0, 0), 'foot.R': (10, 0, 0), 'upperarm.L': (40, -6, 0), 'forearm.L': (-80, 0, 0),
            'upperarm.R': (-52, 6, 0), 'forearm.R': (-74, 0, 0)},
    'scared': {'spine': (8, 0, 0), 'chest': (6, 0, 0), 'neck': (6, 0, 0), 'head': (8, 0, 0),
               'upperarm.L': (-20, -50, 0), 'forearm.L': (-70, 0, -20), 'upperarm.R': (-20, 50, 0), 'forearm.R': (-70, 0, 20),
               'thigh.L': (0, 0, -6), 'thigh.R': (0, 0, 6)},
}

def human(name, P):
    """P keys: h, head_k, style('real'|'toon'), widths, mats dict, top, bottom, hair, sex, eye_r_k ..."""
    toonish = P.get('style') == 'toon'
    h = P['h']; hk = P.get('head_k', 1.0)
    Hh = h / 7.5 * hk; Bh = h - Hh; w = Bh / 1.517 * P.get('width_k', 1.0)
    M = P['mats']; S = P.get('sex', 'm')
    sh_x = P.get('shoulder', 0.185 if S == 'm' else 0.165) * w
    hip_w = P.get('hip', 0.16 if S == 'm' else 0.172) * w; hip_d = 0.11 * w
    waist_w = P.get('waist', 0.142 if S == 'm' else 0.124) * w; waist_d = (0.1 if S == 'm' else 0.09) * w
    chest_w = P.get('chest', 0.165 if S == 'm' else 0.148) * w; chest_d = 0.112 * w
    bust = P.get('bust', 0.0 if S == 'm' else 0.018) * w; belly = P.get('belly', 0.0) * w
    neck_r = P.get('neck_r', 0.051 if S == 'm' else 0.043) * w
    limb = P.get('limb_k', 1.0) * w; legk = P.get('leg_k', 1.0) * w
    Z = lambda f: f * Bh
    parts = []; A = parts.append
    # ---------- materials ----------
    skin = M['skin']; top = M['top']; top2 = M.get('top2', top); pants = M['pants']; shoe = M['shoe']
    # ---------- skeleton ----------
    hipx = hip_w * 0.52; knee = Z(0.33); ankle = Z(0.058); hipz = Z(0.61)
    shz = Z(0.935); elb = Vector((sh_x + 0.03 * w, 0.0, shz - 0.19 * Bh)); wri = Vector((sh_x + 0.045 * w, -0.01 * w, shz - 0.355 * Bh))
    if toonish: elb = Vector((sh_x + 0.05 * w, 0, shz - 0.17 * Bh)); wri = Vector((sh_x + 0.08 * w, -0.01, shz - 0.33 * Bh))
    head_c = Vector((0, -0.008 * w, Bh + Hh * 0.52))
    ha = P.get('head_ax', (0.335, 0.43, 0.5) if not toonish else (0.47, 0.47, 0.5))
    axes = Vector((ha[0] * Hh, ha[1] * Hh, ha[2] * Hh))
    neck_top = Bh + 0.1 * Hh
    bones = [('root', (0, 0, 0), (0, 0, 0.25 * h), None),
             ('hips', (0, 0, hipz), (0, 0, Z(0.70)), 'root'), ('spine', (0, 0, Z(0.70)), (0, 0, Z(0.80)), 'hips'),
             ('chest', (0, 0, Z(0.80)), (0, 0, Z(0.955)), 'spine'), ('neck', (0, 0, Z(0.955)), (0, 0, neck_top), 'chest'),
             ('head', (0, 0, neck_top), (0, 0, h), 'neck')]
    for s, k in ((1, 'L'), (-1, 'R')):
        bones += [(f'thigh.{k}', (s * hipx, 0, hipz), (s * hipx * 0.95, -0.005, knee), 'hips'),
                  (f'shin.{k}', (s * hipx * 0.95, -0.005, knee), (s * hipx * 0.92, 0.01, ankle), f'thigh.{k}'),
                  (f'foot.{k}', (s * hipx * 0.92, 0.01, ankle), (s * hipx * 0.92, -0.13 * legk / 1.0, 0.012), f'shin.{k}'),
                  (f'upperarm.{k}', (s * sh_x, 0, shz), (s * elb.x, elb.y, elb.z), 'chest'),
                  (f'forearm.{k}', (s * elb.x, elb.y, elb.z), (s * wri.x, wri.y, wri.z), f'upperarm.{k}'),
                  (f'hand.{k}', (s * wri.x, wri.y, wri.z), (s * (wri.x + 0.012), wri.y, wri.z - 0.11 * Bh * (1.2 if toonish else 1)), f'forearm.{k}')]
    # ---------- torso ----------
    tor = [(0.555, hip_w * 0.78, hip_d * 0.86, 0), (0.60, hip_w * 0.97, hip_d, 0), (0.65, hip_w, hip_d * 1.02, 0.004 * w),
           (0.70, (hip_w + waist_w) / 2, (hip_d + waist_d) / 2 + belly * 0.5, -belly * 0.4), (0.75, waist_w, waist_d + belly, -belly * 0.8),
           (0.81, (waist_w + chest_w) / 2, (waist_d + chest_d) / 2 + belly * 0.6, -belly * 0.5),
           (0.87, chest_w, chest_d + bust, -bust * 0.7), (0.915, chest_w * 1.04, chest_d * 0.96, 0), (0.952, sh_x * 0.84, chest_d * 0.76, 0.006 * w),
           (0.982, neck_r * 1.6, neck_r * 1.3, 0.008 * w)]
    if toonish:
        tor = [(z, a * 1.05, b * 1.12, y) for z, a, b, y in tor]
    tp = [Vector((0, y, Z(z))) for z, a, b, y in tor]; tr = [(b, a) for z, a, b, y in tor]
    top_style = P.get('top', 'tee')
    tm = [top, top2, skin, pants]
    pants_top = 0.66 if P.get('bottom') != 'dress' else 0.0
    def torso_mat(i, j):
        z = tor[i][0]
        return 3 if z < pants_top else 0
    def vg_torso(co):
        return 'hips' if co.z < Z(0.70) else ('spine' if co.z < Z(0.80) else 'chest')
    # pants waistband: small flare ring at the pants top
    A(tube(tp, tr, tm, sides=14, up=(0, -1, 0), vg=vg_torso, mat_fn=torso_mat, cap=('dome', 'flat'), uv_tile=0.5, name='torso'))
    if P.get('bottom') not in ('dress',):
        wb = tube([Vector((0, 0.004 * w, Z(0.645))), Vector((0, 0.004 * w, Z(0.672)))], [(hip_d * 1.06 + 0.003, hip_w * 1.035 + 0.003)] * 2,
                  [M.get('belt', pants)], sides=14, up=(0, -1, 0), vg='hips', cap=('flat', 'flat'), uv_tile=0.5)
        A(wb)
    # ---------- neck ----------
    A(tube([Vector((0, 0.006 * w, Z(0.94))), Vector((0, 0.0, Bh - 0.02 * Hh)), Vector((0, -0.004 * w, Bh + 0.3 * Hh))], [neck_r * 1.05, neck_r, neck_r * 0.96],
           [skin], sides=10, up=(0, -1, 0), vg=lambda c: 'neck' if c.z < neck_top else 'head', cap=('flat', 'flat'), uv_tile=0.3))
    # ---------- legs ----------
    bottom = P.get('bottom', 'jeans')
    for s, k in ((1, 'L'), (-1, 'R')):
        x0 = s * hipx; x1 = s * hipx * 0.92
        lz = [0.665, 0.61, 0.54, 0.47, 0.40, 0.345, 0.325, 0.30, 0.24, 0.17, 0.11, 0.065]
        lr = [0.088, 0.086, 0.079, 0.072, 0.062, 0.054, 0.052, 0.052, 0.056, 0.048, 0.037, 0.034]
        if S == 'f': lr = [r * (1.04 if i < 4 else 0.95) for i, r in enumerate(lr)]
        if toonish: lr = [r * 1.12 for r in lr]
        pts = [Vector((x0 + (x1 - x0) * (0.61 - z) / 0.55 if z < 0.61 else x0, (-0.006 if 0.3 < z < 0.36 else (0.012 if 0.15 < z < 0.26 else 0)) * w, Z(z))) for z in lz]
        rad = [r * legk for r in lr]
        mats = [pants, skin]
        if bottom in ('shorts',):
            hem = 0.47
        elif bottom == 'capri':
            hem = 0.24
        else:
            hem = 0.0
        # insert hem step
        if hem:
            i = max(i for i, z in enumerate(lz) if z > hem)
            zz = lz[i + 1] if i + 1 < len(lz) else hem
            pts = pts[:i + 1] + [Vector((pts[i].x, pts[i].y, Z(hem + 0.004))), Vector((pts[i].x, pts[i].y, Z(hem - 0.002)))] + pts[i + 1:]
            rh = rad[i] * 0.9 + rad[i + 1] * 0.1
            rad = rad[:i + 1] + [rh * 1.16, rh * 0.93] + rad[i + 1:]
            mf = (lambda i0: (lambda a, b: 0 if a <= i0 + 1 else 1))(i)
        else:
            # flared pants hem
            pts = pts[:-1] + [Vector((pts[-1].x, pts[-1].y, Z(0.075))), Vector((pts[-1].x, pts[-1].y, Z(0.068)))]
            rad = rad[:-1] + [rad[-1] * (1.45 if bottom in ('jeans', 'pajama') else 1.12)] * 2
            mf = lambda a, b: 0
        A(tube(pts, rad, mats, sides=10, up=(0, -1, 0), vg=(lambda kk: (lambda c: f'thigh.{kk}' if c.z > knee else f'shin.{kk}'))(k), mat_fn=mf,
               cap=('flat', 'dome' if hem else 'flat'), uv_tile=0.4))
        # foot / shoe
        fx = s * hipx * 0.92
        sw = 0.047 * legk * (1.3 if toonish else 1); shh = 0.038 * legk * (1.35 if toonish else 1); fl = 0.135 * legk * (1.25 if toonish else 1)
        if P.get('feet', 'shoe') in ('shoe', 'boot'):
            ptsf = [Vector((fx, 0.05 * legk, shh)), Vector((fx, 0.02, shh * 1.12)), Vector((fx, -fl * 0.5, shh * 0.98)), Vector((fx, -fl, shh * 0.75)),
                    Vector((fx, -fl - 0.04 * legk, shh * 0.62))]
            rf = [(shh * 0.98, sw * 0.82), (shh * 1.1, sw), (shh * 0.95, sw * 1.04), (shh * 0.72, sw * 0.96), (shh * 0.5, sw * 0.7)]
            pf = [p + Vector((0, 0, 0.0015)) for p in ptsf]
            A(tube(pf, rf, [shoe], sides=10, up=(0, 0, 1), vg=f'foot.{k}', cap=('dome', 'dome'), uv_tile=0.3))
            if P.get('feet') == 'boot':   # mid-calf work boot: lower shaft on the foot bone, upper shaft + collar on the shin
                A(tube([Vector((fx, 0.03, shh * 1.3)), Vector((fx, 0.028, Z(0.10)))], [sw * 1.14, sw * 1.10], [shoe], sides=10,
                       up=(0, -1, 0), vg=f'foot.{k}', cap=('flat', 'flat'), uv_tile=0.3))
                A(tube([Vector((fx, 0.028, Z(0.098))), Vector((fx, 0.026, Z(0.16))), Vector((fx, 0.026, Z(0.175)))], [sw * 1.10, sw * 1.16, sw * 1.22], [shoe], sides=10,
                       up=(0, -1, 0), vg=f'shin.{k}', cap=('flat', 'flat'), uv_tile=0.3))
                # collar
                A(tube([Vector((fx, 0.026, Z(0.172))), Vector((fx, 0.026, Z(0.185)))], [sw * 1.24, sw * 1.18], [shoe], sides=10,
                       up=(0, -1, 0), vg=f'shin.{k}', cap=('flat', 'flat'), uv_tile=0.2))
            else:
                A(tube([Vector((fx, 0.03, shh * 1.4)), Vector((fx, 0.03, Z(0.085)))], [sw * 0.78, sw * 0.74], [M.get('sock', shoe)], sides=10,
                       up=(0, -1, 0), vg=f'foot.{k}', cap=('flat', 'flat'), uv_tile=0.2))
        else:   # bare / sock foot
            fm = M.get('sock', skin)
            ptsf = [Vector((fx, 0.035, 0.032)), Vector((fx, 0.0, 0.04)), Vector((fx, -0.07, 0.03)), Vector((fx, -0.12, 0.022)), Vector((fx, -0.15, 0.018))]
            rf = [(0.032, 0.03), (0.036, 0.034), (0.028, 0.038), (0.02, 0.04), (0.014, 0.035)]
            A(tube([p * Vector((1, legk / w if w else 1, 1)) + Vector((0, 0, 0.0015)) for p in ptsf], [(a * legk, b * legk) for a, b in rf], [fm],
                   sides=10, up=(0, 0, 1), vg=f'foot.{k}', cap=('dome', 'dome'), uv_tile=0.2))
            A(tube([Vector((fx, 0.012, 0.04)), Vector((fx, 0.01, Z(0.085)))], [0.033 * legk, 0.034 * legk], [fm], sides=10, up=(0, -1, 0),
                   vg=f'foot.{k}', cap=('flat', 'flat'), uv_tile=0.2))
    # ---------- arms ----------
    for s, k in ((1, 'L'), (-1, 'R')):
        S0 = Vector((s * (sh_x - 0.055 * w), 0.004, shz + 0.005)); S1 = Vector((s * sh_x, 0, shz)); E = Vector((s * elb.x, elb.y, elb.z)); W_ = Vector((s * wri.x, wri.y, wri.z))
        ua = [S0, S1, S1.lerp(E, 0.5), S1.lerp(E, 0.85), E, E.lerp(W_, 0.15), E.lerp(W_, 0.55), W_]
        ar = [0.05, 0.05, 0.043, 0.037, 0.035, 0.037, 0.034, 0.026]
        if S == 'f': ar = [r * 0.88 for r in ar]
        if toonish: ar = [r * 1.15 for r in ar]
        ar = [r * limb for r in ar]
        if top_style in ('tee', 'polo'):
            hem_t = 0.62   # along upper arm
            Hm = S1.lerp(E, hem_t)
            pts = ua[:3] + [Hm + (S1 - E).normalized() * 0.004, Hm - (S1 - E).normalized() * 0.003] + ua[3:]
            rr = ar[:3] + [ar[2] * 1.22, ar[2] * 0.92] + ar[3:]
            mf = lambda a, b: 0 if a <= 3 else 2
        elif top_style == 'tank':
            pts = ua; rr = ar; mf = lambda a, b: 2
        else:   # long sleeves with cuff
            pts = ua[:-1] + [W_ + (E - W_).normalized() * 0.035, W_ + (E - W_).normalized() * 0.028, W_]
            rr = ar[:-1] + [ar[-2] * 1.18, ar[-1] * 0.98, ar[-1] * 0.96]
            mf = lambda a, b: 0 if a < len(ua) - 1 else (1 if a == len(ua) - 1 else 2)
        arm_dir = (E - S1).normalized()
        A(tube(pts, rr, tm, sides=9, up=(0, -1, 0), mat_fn=mf, cap=('dome', 'flat'), uv_tile=0.4,
               vg=(lambda kk, s1, e: (lambda c: f'upperarm.{kk}' if (c - s1).dot((e - s1).normalized()) < (e - s1).length else f'forearm.{kk}'))(k, S1, E)))
        # hand: palm + fingers + thumb (low poly, tube based)
        hd = (Vector((s * 0.012, 0, -0.11 * Bh))).normalized(); HL = 0.105 * Bh * (1.25 if toonish else 1)
        hw = 0.042 * limb * (1.25 if toonish else 1); ht = 0.017 * limb * (1.35 if toonish else 1)
        side = Vector((0, -1, 0))  # palm faces inward(x), fingers down; width along y
        h0 = W_ + hd * 0.005
        A(tube([W_ - hd * 0.012, h0 + hd * HL * 0.25, h0 + hd * HL * 0.5, h0 + hd * HL * 0.8, h0 + hd * HL],
               [(ht * 0.95, hw * 0.62), (ht * 1.05, hw * 0.88), (ht, hw * 0.92), (ht * 0.82, hw * 0.86), (ht * 0.6, hw * 0.6)], [M.get('hand', skin)],
               sides=8, up=(s, 0, 0), vg=f'hand.{k}', cap=('flat', 'dome'), uv_tile=0.2))
        tb = h0 + hd * HL * 0.22 + Vector((0, -hw * 0.7, 0)); tt = tb + Vector((s * 0.008, -0.022 * limb, -0.035 * limb)) * (1.3 if toonish else 1)
        A(tube([h0 + hd * HL * 0.12 + Vector((0, -hw * 0.3, 0)), tb, tt], [ht * 0.7, ht * 0.62, ht * 0.5], [M.get('hand', skin)], sides=6, up=(s, 0, 0),
               vg=f'hand.{k}', cap=('flat', 'dome'), uv_tile=0.2))
    # ---------- head ----------
    def hshape(n):
        x, y, z = n.x, n.y, n.z
        if toonish:
            if z < 0: x *= 1 - 0.1 * (-z) ** 1.5
            return Vector((x, y, z))
        if z < 0:
            x *= 1 - 0.24 * (1 - 0.55 * P.get('child', 0)) * (-z) ** 1.25 * P.get('jaw_k', 1.0)
            if y < 0: y *= 1 - 0.12 * (-z) ** 1.5
        if y > 0: y *= 1.0 + 0.07 * max(0, z + 0.4)
        if z > 0.6: x *= 1 - 0.08 * (z - 0.6)
        f = sstep(-0.35, -0.85, y)   # front weight
        if f > 0:
            y *= 0.94
            nb = 0.0
            if -0.4 < z < 0.12:
                nb = 0.035 + (0.20 - 0.035) * sstep(0.12, -0.3, z) if z > -0.3 else 0.20 * sstep(-0.4, -0.3, z)
            y -= f * nb * gauss(x, 0.15 if z > -0.25 else 0.2)
            for sx in (-1, 1):
                y += f * 0.075 * gauss(x - sx * 0.38, 0.17) * gauss(z - 0.03, 0.12)
                y -= f * 0.03 * gauss(abs(x) - 0.52, 0.16) * gauss(z + 0.18, 0.16)
            y -= f * 0.03 * gauss(z - 0.2, 0.07) * gauss(x, 0.6)
            y -= f * 0.045 * gauss(x, 0.24) * gauss(z + 0.56, 0.1)
            y -= f * 0.05 * gauss(x, 0.22) * gauss(z + 0.86, 0.09)
        return Vector((x, y, z))
    nzs = [-0.97, -0.9, -0.8, -0.7, -0.62, -0.555, -0.5, -0.42, -0.34, -0.26, -0.17, -0.08, 0.0, 0.06, 0.13, 0.2, 0.3, 0.42, 0.56, 0.7, 0.84, 0.94]
    lats = [math.degrees(math.asin(z)) for z in nzs]
    face_m = M.get('face', skin)
    headm = latlong(head_c, axes, lats, 32 if not toonish else 28, hshape, [face_m, M.get('skin_head', skin)], vg='head',
                    mat_fn=lambda n: 0 if n.y < -0.3 else 1, name='headmesh')
    if M.get('face'):
        uv_front_faces(headm, 0, ((head_c.x - axes.x, head_c.z - axes.z), (head_c.x + axes.x, head_c.z + axes.z)))
    # tag head skin for shape keys
    G = headm.vertex_groups.new(name='F_head'); G.add(list(range(len(headm.data.vertices))), 1.0, 'REPLACE')
    surf = Surface(headm)
    A(headm)
    # ears
    for s in (1, -1):
        ec = head_c + Vector((s * axes.x * (0.96 if not toonish else 0.95), axes.y * 0.08, -axes.z * 0.06))
        if toonish:
            A(ball(1, ec, M.get('skin_head', skin), 10, 6, (axes.x * 0.16, axes.y * 0.2, axes.z * 0.24), vg='head'))
        else:
            A(ball(1, ec, M.get('skin_head', skin), 8, 6, (axes.x * 0.17, axes.y * 0.24, axes.z * 0.27), rot=(0, 0, s * R(-12)), vg='head'))
    # eyes (rigid on eye bones) + lids (rigid on lid bones)
    er = P.get('eye_r', 0.0126 if not toonish else 0.118 * Hh) * (1 if toonish else Hh / 0.233) * (1 + 0.12 * P.get('child', 0))
    ex = axes.x * (0.385 if not toonish else 0.38); ez = head_c.z + axes.z * (0.03 if not toonish else 0.06)
    eye_ctrs = {}
    for s, k in ((1, 'L'), (-1, 'R')):
        hp = surf.hit(s * ex, ez)
        ec = Vector((s * ex, hp.y + er * (0.3 if not toonish else 0.5), ez))
        eye_ctrs[k] = ec
        e = ball(er, (0, 0, 0), M['eye'], 14, 10, rot=(R(90), 0, 0), vg=f'eye.{k}', uv=None)
        # front projection UV on eyeball
        me = e.data; ul = me.uv_layers.new(name='UVMap').data
        for p in me.polygons:
            for li in p.loop_indices:
                c = me.vertices[me.loops[li].vertex_index].co
                ul[li].uv = (0.5 + c.x / (2 * er), 0.5 + c.z / (2 * er)) if c.y < 0 else (0.02, 0.5)
        e.data.transform(Matrix.Translation(ec)); A(e)
        # lids: upper shell lat 18..80 (front half), lower shell lat -80..-28
        lr = er * 1.1
        lidm = [M.get('lid', M.get('skin_head', skin)), M.get('lash', mat('Lash', (0.05, 0.04, 0.035)))]
        for kind, la0, la1, bone in (('up', P.get('lid_up', 25), 84, f'lid.{k}'), ('lo', -80, -38, 'head')):
            bm = bmesh.new(); rows = []
            las = [la0 + (la1 - la0) * i / 4 for i in range(5)]
            lons = [-110 + 220 * j / 10 for j in range(11)]
            for la in las:
                rows.append([bm.verts.new(ec + Vector((math.sin(R(lo)) * math.cos(R(la)), -math.cos(R(lo)) * math.cos(R(la)), math.sin(R(la)))) * lr) for lo in lons])
            for i in range(4):
                for j in range(10):
                    f = bm.faces.new((rows[i][j], rows[i][j + 1], rows[i + 1][j + 1], rows[i + 1][j]))
                    f.material_index = 1 if (kind == 'up' and i == 0) else 0
            bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=er * 0.08)
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            A(_obj(bm, lidm, False, bone, name='lid'))
    # brows, lips, mouth patch (surface strips)
    brow_m = M.get('brow', mat('Brow', (0.12, 0.08, 0.06)))
    def hx(x): return head_c.x + x * axes.x
    def hz(z): return head_c.z + z * axes.z
    bth = (0.035 if not toonish else 0.065)
    for s in (1, -1):
        xs = [s * t for t in ((0.12, 0.25, 0.4, 0.55, 0.66) if not toonish else (0.14, 0.28, 0.42, 0.56))]
        arch = lambda t: (0.21 + 0.05 * math.sin(math.pi * min(1, abs(t) / 0.66))) if not toonish else (0.33 + 0.04 * math.sin(math.pi * abs(t) / 0.56))
        zt = [hz(arch(t) + bth * (1.0 - 0.45 * abs(t))) for t in xs]; zb = [hz(arch(t) - bth * 0.4) for t in xs]
        b = strip_on(surf, [hx(t) for t in xs], zt, zb, 0.0016 * (Hh / 0.233) * (2 if toonish else 1), brow_m, vg='head', name='brow',
                     thick=0.002 * (2.5 if toonish else 1))
        G = b.vertex_groups.new(name='F_brow'); G.add(list(range(len(b.data.vertices))), 1.0, 'REPLACE'); A(b)
    mw_ = 0.29 if not toonish else 0.22
    xs = [mw_ * (i / 4 - 1) for i in range(9)]
    if not toonish:
        lip_m = M.get('lip', mat('Lip', (0.6, 0.3, 0.28)))
        u_top = [hz(-0.5 + 0.03 * (1 - abs(t) / mw_) ** 0.7 - (0.012 if abs(t) < 0.05 else 0)) for t in xs]
        u_bot = [hz(-0.548) for t in xs]
        ul_ = strip_on(surf, [hx(t) for t in xs], u_top, u_bot, 0.0018, lip_m, vg='head', name='lip_u', thick=0.0012)
        G = ul_.vertex_groups.new(name='F_ulip'); G.add(list(range(len(ul_.data.vertices))), 1.0, 'REPLACE'); A(ul_)
        l_top = [hz(-0.552) for t in xs]; l_bot = [hz(-0.552 - P.get('lip_l', 0.06) * (1 - (abs(t) / mw_) ** 2) ** 0.8) for t in xs]
        ll_ = strip_on(surf, [hx(t) for t in xs], l_top, l_bot, 0.0018, lip_m, vg='head', name='lip_l', thick=0.0012)
        G = ll_.vertex_groups.new(name='F_llip'); G.add(list(range(len(ll_.data.vertices))), 1.0, 'REPLACE'); A(ll_)
        mxs = [t * 0.9 for t in xs]
        mp = strip_on(surf, [hx(t) for t in mxs], [hz(-0.546)] * 9, [hz(-0.556)] * 9, 0.0011, M.get('mouth', mat('Mouth', (0.2, 0.06, 0.06))),
                      vg='head', name='mouth')
        txs = [t * 0.62 for t in xs]
        teeth = strip_on(surf, [hx(t) for t in txs], [hz(-0.548)] * 9, [hz(-0.6 + 0.03 * (t / (mw_ * 0.62)) ** 2) for t in txs], 0.00135,
                         M.get('teeth', mat('Teeth', (0.85, 0.83, 0.76))), vg='head', name='teeth')
        G = teeth.vertex_groups.new(name='F_teeth'); G.add(list(range(len(teeth.data.vertices))), 1.0, 'REPLACE'); A(teeth)
    else:
        mxs = xs
        mp = strip_on(surf, [hx(t) for t in mxs], [hz(-0.44 + 0.035 * (t / mw_) ** 2 + 0.03 * (1 - 0.6 * (t / mw_) ** 2)) for t in mxs], [hz(-0.44 + 0.035 * (t / mw_) ** 2 - 0.03 * (1 - 0.6 * (t / mw_) ** 2)) for t in mxs],
                      0.0035 * Hh / 0.233, M.get('mouth', mat('Mouth', (0.2, 0.06, 0.06))), vg='head', name='mouth', thick=0.002)
    # mouth patch rows: mark bottom row verts (z lower) for MouthOpen
    G = mp.vertex_groups.new(name='F_mouth'); G.add(list(range(len(mp.data.vertices))), 1.0, 'REPLACE'); A(mp)
    if toonish and M.get('nose_ball', True):
        np_ = surf.hit(0, hz(-0.18))
        A(ball(1, np_ + Vector((0, 0.012 * Hh / 0.233 * 2, 0)), M.get('skin_head', skin), 10, 7, (axes.x * 0.15, axes.y * 0.14, axes.z * 0.12), vg='head'))
    # ---------- hair ----------
    hair_style = P.get('hair', 'short'); hm = M.get('hair')
    if hm and hair_style != 'bald':
        A(_hair(head_c, axes, hshape, lats, hair_style, hm, toonish, P))
    # ---------- extras (pockets, hood, ...) ----------
    for fn in P.get('extras', []): parts.extend(fn(dict(Bh=Bh, Hh=Hh, w=w, Z=Z, tor=tor, head_c=head_c, axes=axes, M=M, sh_x=sh_x)))
    # ---------- armature / weights / shape keys ----------
    for s, k in ((1, 'L'), (-1, 'R')):
        ec = eye_ctrs[k]
        bones += [(f'eye.{k}', tuple(ec), tuple(ec + Vector((0, -er * 2.5, 0))), 'head'), (f'lid.{k}', tuple(ec), tuple(ec + Vector((0, -er * 2.5, 0))), 'head')]
    arm = make_armature(name, bones)
    body = join(parts, name + '_Body', origin=None)
    _human_shapes(body, head_c, axes, toonish)
    if toonish:
        for p_ in body.data.polygons: p_.use_smooth = True
    for g in list(body.vertex_groups):
        if g.name.startswith('F_'): body.vertex_groups.remove(g)
    widths = {'spine': 0.06 * w, 'chest': 0.07 * w, 'neck': 0.035 * w, 'head': 0.04 * w, 'thigh.L': P.get('thigh_w', 0.1) * w, 'thigh.R': P.get('thigh_w', 0.1) * w,
              'shin.L': 0.05 * w, 'shin.R': 0.05 * w, 'foot.L': 0.03 * w, 'foot.R': 0.03 * w, 'upperarm.L': 0.055 * w, 'upperarm.R': 0.055 * w,
              'forearm.L': 0.04 * w, 'forearm.R': 0.04 * w, 'hand.L': 0.022 * w, 'hand.R': 0.022 * w}
    smooth_weights(body, arm, widths, rigid=('root', 'eye.L', 'eye.R', 'lid.L', 'lid.R'))
    bind(body, arm)
    arm['rp_kind'] = 'human'; arm['face_mesh'] = body.name
    arm['head_c'] = list(head_c); arm['head_axes'] = list(axes); arm['eye_r'] = er
    poses = {k: dict(v) for k, v in HUMAN_POSES.items()}
    sitz = -(hipz - (Z(0.33) + 0.06 * w))   # hips drop so thighs are seat-high (~knee height)
    poses['sit']['root'] = {'loc': (0, 0, round(sitz + 0.02, 3))}
    poses['sit_floor']['root'] = {'loc': (0, 0, round(-hipz + 0.09 * w, 3))}
    poses['lie_back']['root'] = {'rot': (-90, 0, 0), 'loc': (0, 0, 0)}
    poses['lie_sleep']['root'] = {'rot': (-90, 0, 0), 'loc': (0, 0, 0)}
    arm['poses'] = json.dumps(poses); arm['expressions'] = json.dumps(HUMAN_EXPR)
    arm['walk'] = json.dumps({'frames': 30, 'stride_m': round(1.15 * h / 1.75, 3), 'amp': 22, 'phase': {'L': 0, 'R': 0.5}, 'bob': 0.015})
    arm['height_m'] = round(h, 3)
    return arm, body

def _hair(hc, axes, hshape, lats, style, hm, toonish, P):
    """Hair: thin cap following the skull above a hairline + style geometry. All weighted to 'head'."""
    th = P.get('hair_th', 0.07 if not toonish else 0.1)
    def hairline(n):
        lon_f = -n.y / max(1e-6, math.sqrt(n.x ** 2 + n.y ** 2))   # 1 front, -1 back
        if style in ('long', 'bob', 'ponytail', 'layered', 'bun', 'afro', 'curly', 'curls'):
            zmin = (0.1 + 0.37 * max(0, lon_f) ** 1.6) if lon_f > 0 else (0.1 - 0.8 * (-lon_f) ** 0.8)
            if lon_f < 0.55 and style in ('long', 'bob', 'layered'): zmin = min(zmin, -0.15 - 0.6 * max(0, -lon_f))
            if style == 'layered' and lon_f > 0: zmin = max(zmin, 0.1 + 0.5 * lon_f ** 1.3)
            if style in ('afro', 'curly'): zmin = (0.18 + 0.3 * max(0, lon_f) ** 1.5) if lon_f > 0 else (0.18 - 0.85 * (-lon_f) ** 0.9)
        elif style == 'bald_sides':
            if n.z > 0.5 or lon_f > 0.25: return False
            zmin = (0.05 - 0.7 * (-lon_f) ** 0.9) if lon_f < 0 else 0.05
        elif style == 'buzz':
            zmin = (0.3 + 0.28 * max(0, lon_f) ** 1.4) if lon_f > 0 else (0.3 - 0.85 * (-lon_f) ** 0.9)
        else:
            zmin = (0.27 + 0.3 * max(0, lon_f) ** 1.4) if lon_f > 0 else (0.27 - 0.85 * (-lon_f) ** 0.9)
        return n.z > zmin
    def capshape(n):
        q = hshape(n); L = Vector((q.x, q.y * axes.y / axes.x, q.z * axes.z / axes.x)).length
        k = 1 + th * ((0.35 if style == 'buzz' else (0.6 if style == 'bald_sides' else 1)) + (0.6 if style == 'quiff' and n.z > 0.5 and n.y < 0 else 0)
                      + (0.35 if style in ('long', 'bob', 'ponytail', 'layered', 'bun') and n.y > 0 else 0) + (0.25 if style == 'layered' and n.z > 0.3 else 0))
        if style in ('messy', 'quiff', 'short', 'kid'):
            k += 0.03 * math.sin(n.x * 23 + n.y * 17) * math.sin(n.z * 19) * (1 if n.z > 0.3 else 0)
        return q * k
    cap = latlong(hc, axes, lats, 32, capshape, [hm], vg='head', name='haircap')
    bm = bmesh.new(); bm.from_mesh(cap.data)
    inv = Matrix.Diagonal((1 / axes.x, 1 / axes.y, 1 / axes.z, 1))
    kill = [f for f in bm.faces if not hairline((f.calc_center_median() - hc) * 1.0 @ Matrix.Diagonal((1 / axes.x, 1 / axes.y, 1 / axes.z)) if False else
                                                     Vector(((f.calc_center_median().x - hc.x) / axes.x, (f.calc_center_median().y - hc.y) / axes.y, (f.calc_center_median().z - hc.z) / axes.z)).normalized())]
    bmesh.ops.delete(bm, geom=kill, context='FACES')
    bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=-axes.x * 0.06)
    bm.to_mesh(cap.data); bm.free()
    parts = [cap]
    if style == 'layered':
        parts += _layered(hc, axes, hm, P)
    if style == 'bun':
        bc = hc + Vector((0, axes.y * 0.62, axes.z * 0.78))
        parts.append(ico(1, bc, hm, 2, (axes.x * 0.42, axes.y * 0.4, axes.z * 0.34), vg='head'))
    if style in ('afro', 'curly'):
        rr = random.Random(P.get('seed', 9)); big = 1.32 if style == 'afro' else 1.1
        af = ico(1, hc + Vector((0, axes.y * (0.3 if style == 'afro' else 0.08), axes.z * (0.42 if style == 'afro' else 0.14))), hm, 2,
                 (axes.x * big, axes.y * big * (0.95 if style == 'afro' else 1.02), axes.z * (big * 0.8 if style == 'afro' else 0.98)), vg='head')
        if style == 'afro':   # open the face: drop the puff's front-lower faces
            bm = bmesh.new(); bm.from_mesh(af.data)
            kill = [f for f in bm.faces if (f.calc_center_median().y < hc.y - axes.y * 0.35 and f.calc_center_median().z < hc.z + axes.z * 0.62)]
            bmesh.ops.delete(bm, geom=kill, context='FACES'); bm.to_mesh(af.data); bm.free()
        parts.append(af)
        for i in range(30 if style == 'afro' else 40):
            a = rr.uniform(0, 2 * math.pi); el = rr.uniform(R(10), R(85))
            d = Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el)))
            if d.y < -0.45 and el < R(50): continue
            if style == 'afro' and d.y < -0.2 and el < R(60): continue
            ctr = hc + Vector((d.x * axes.x * big, d.y * axes.y * big * 0.95 + (axes.y * 0.3 if style == 'afro' else 0), d.z * axes.z * big * 0.8 + axes.z * (0.42 if style == 'afro' else 0.12)))
            parts.append(ico(axes.x * (0.2 if style == 'afro' else 0.13), ctr, hm, 1, vg='head'))
    if style == 'curls':
        # smooth puffy cap + a few large lobes (not the 40-ico 'curly' stipple)
        parts.append(ico(1, hc + Vector((0, axes.y * 0.06, axes.z * 0.16)), hm, 2,
                         (axes.x * 1.14, axes.y * 1.16, axes.z * 1.02), vg='head'))
        rr = random.Random(P.get('seed', 9))
        for i in range(8):
            a = rr.uniform(0, 2 * math.pi); el = rr.uniform(R(20), R(80))
            d = Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el)))
            if d.y < -0.45 and el < R(50): continue
            ctr = hc + Vector((d.x * axes.x * 1.06, d.y * axes.y * 1.08 + axes.y * 0.04, d.z * axes.z * 1.0 + axes.z * 0.14))
            parts.append(ico(axes.x * 0.24, ctr, hm, 1, vg='head'))
    if style in ('long', 'bob'):
        L = P.get('hair_len', 0.9 if style == 'long' else 0.55)   # in head-heights below centre
        bm = bmesh.new(); rows = []
        zs = [0.35 - (0.35 + L) * i / 6 for i in range(7)]
        lons = [62 + (298 - 62) * j / 14 for j in range(15)]
        for i, z in enumerate(zs):
            t = i / 6; row = []
            for j, lo in enumerate(lons):
                n = Vector((math.sin(R(lo)), -math.cos(R(lo)), 0))
                rx = axes.x * (1.12 + 0.2 * t); ry = axes.y * (1.06 + 0.12 * t)
                zz = hc.z + z * axes.z * 2 * 0.5 + (0.02 * math.sin(j * 1.7) * axes.z if i == 6 else 0)
                row.append(bm.verts.new(Vector((hc.x + n.x * rx, hc.y + n.y * ry, zz))))
            rows.append(row)
        for i in range(6):
            for j in range(14): bm.faces.new((rows[i][j], rows[i][j + 1], rows[i + 1][j + 1], rows[i + 1][j]))
        bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=axes.x * 0.12)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        parts.append(_obj(bm, hm, False, 'head', name='hairsheet', uv='side'))
    if style == 'ponytail':
        b0 = hc + Vector((0, axes.y * 0.95, axes.z * 0.25))
        pts = [b0 + Vector((0, -0.02, 0)), b0 + Vector((0, 0.03, -0.02)), b0 + Vector((0, 0.06, -0.09)), b0 + Vector((0, 0.07, -0.18)), b0 + Vector((0, 0.06, -0.27))]
        parts.append(tube(pts, [0.028, 0.03, 0.034, 0.028, 0.012], [hm], sides=8, up=(0, 1, 0), vg='head', uv_tile=0.15))
        parts.append(torus(0.026, 0.008, b0 + Vector((0, 0.012, -0.005)), (R(80), 0, 0), mat('HairTie', (0.5, 0.1, 0.12)), 10, 5, vg='head'))
    if style in ('messy', 'kid') or (toonish and style == 'toon_messy'):
        rr = random.Random(P.get('seed', 3)); n_ = 22 if toonish else 26
        for i in range(n_):
            a = rr.uniform(0, 2 * math.pi); el = rr.uniform(R(35), R(85))
            d = Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el)))
            if d.y < -0.3 and el < R(55): continue
            p = hc + Vector((d.x * axes.x, d.y * axes.y, d.z * axes.z)) * (1.02 + th)
            tip = p + (d * (1 if toonish else 0.5) + Vector((0, 0.5, 0.35))).normalized() * axes.z * (0.28 if toonish else 0.1) * rr.uniform(0.7, 1.2)
            parts.append(tube([p - d * axes.x * 0.15, p, tip], [axes.x * (0.2 if toonish else 0.09), axes.x * (0.17 if toonish else 0.075), axes.x * 0.02],
                              [hm], sides=5, up=(0, 0, 1), vg='head', cap=('flat', 'flat'), uv_tile=0.1))
    if style == 'quiff' or style == 'short':
        # soft fringe so the front hairline is not a hard helmet edge
        for i, x in enumerate((-0.45, -0.22, 0.0, 0.22, 0.45)):
            n = Vector((x, -0.62, 0.7)).normalized(); p = hc + Vector((n.x * axes.x, n.y * axes.y, n.z * axes.z)) * (1.0 + th * 0.7)
            tip = p + Vector((0.008 * (1 if x >= 0 else -1), -0.006, 0.012 if style == 'short' else 0.02))
            parts.append(tube([p + Vector((0, 0.012, 0.004)), p, tip], [axes.x * 0.11, axes.x * 0.09, axes.x * 0.015], [hm], sides=5, up=(0, 0, 1),
                              vg='head', cap=('flat', 'flat'), uv_tile=0.1))
    return join(parts, 'hair', origin=None)

def _layered(hc, axes, hm, P):
    """Shoulder-length layered cut: a back/side sheet whose ends are stepped and tapered (no blunt edge), face-framing
    front pieces that are shorter, and a soft side-swept fringe (eyes stay clear)."""
    out = []; L = P.get('hair_len', 0.72); rr = random.Random(P.get('seed', 4))
    nrow = 8; ncol = 18
    bm = bmesh.new(); rows = []
    lons = [58 + (302 - 58) * j / ncol for j in range(ncol + 1)]
    for i in range(nrow + 1):
        t = i / nrow; row = []
        for j, lo in enumerate(lons):
            fr = abs(lo - 180) / 122                      # 0 back centre .. 1 at the face sides
            ln = L * (1.0 - 0.32 * fr ** 1.5) * (1 - 0.1 * (0.5 + 0.5 * math.sin(j * 2.1)))
            z = 0.32 - (0.32 + ln) * t
            n = Vector((math.sin(R(lo)), -math.cos(R(lo)), 0))
            flare = 1.12 + 0.22 * math.sin(math.pi * min(1, t * 1.15)) * (1 - 0.35 * fr)
            tuck = 1 - 0.1 * max(0, t - 0.8) / 0.2          # ends turn in a little
            rx = axes.x * flare * tuck; ry = axes.y * (1.06 + 0.14 * math.sin(math.pi * min(1, t * 1.1))) * tuck
            row.append(bm.verts.new(Vector((hc.x + n.x * rx, hc.y + n.y * ry, hc.z + z * axes.z))))
        rows.append(row)
    for i in range(nrow):
        for j in range(ncol): bm.faces.new((rows[i][j], rows[i][j + 1], rows[i + 1][j + 1], rows[i + 1][j]))
    # point the ends: every other bottom vertex pulled up -> tapered, layered tips
    for j, v in enumerate(rows[-1]):
        if j % 2: v.co.z += axes.z * 0.16 * (0.7 + 0.6 * rr.random())
    bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=axes.x * 0.1)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    out.append(_obj(bm, hm, False, 'head', name='hairsheet', uv='side'))
    # loose layered chunks over the sheet at different lengths (break up the silhouette)
    for k in range(9):
        lo = R(80 + 200 * k / 8 + rr.uniform(-8, 8)); fr = abs(math.degrees(lo) - 180) / 122
        n = Vector((math.sin(lo), -math.cos(lo), 0)); ln = L * (0.7 + 0.25 * rr.random()) * (1 - 0.3 * fr)
        p0 = hc + Vector((n.x * axes.x * 1.2, n.y * axes.y * 1.12, axes.z * 0.1))
        p1 = hc + Vector((n.x * axes.x * 1.36, n.y * axes.y * 1.22, -axes.z * ln * 0.55))
        p2 = hc + Vector((n.x * axes.x * 1.3, n.y * axes.y * 1.16, -axes.z * ln))
        out.append(tube([p0, p1, p2], [(axes.x * 0.05, axes.x * 0.2), (axes.x * 0.06, axes.x * 0.18), (axes.x * 0.02, axes.x * 0.03)], [hm], sides=6,
                        up=(n.x, n.y, 0), vg='head', cap=('flat', 'flat'), uv_tile=0.1))
    # face-framing front pieces (shorter, angled forward)
    for sx in (1, -1):
        p0 = hc + Vector((sx * axes.x * 1.1, -axes.y * 0.22, axes.z * 0.4)); p1 = hc + Vector((sx * axes.x * 1.2, -axes.y * 0.24, -axes.z * 0.35))
        p2 = hc + Vector((sx * axes.x * 1.14, -axes.y * 0.2, -axes.z * (0.85 if sx > 0 else 0.78)))
        out.append(tube([p0, p1, p2], [(axes.x * 0.06, axes.x * 0.16), (axes.x * 0.06, axes.x * 0.15), (axes.x * 0.02, axes.x * 0.04)], [hm], sides=6,
                        up=(sx, 0, 0), vg='head', cap=('flat', 'flat'), uv_tile=0.1))
    return out

def _human_shapes(body, hc, axes, toonish):
    me = body.data
    G = {g: verts_in_group(body, g) for g in ('F_head', 'F_brow', 'F_ulip', 'F_llip', 'F_mouth', 'F_teeth')}
    face_all = G['F_head'] | G['F_brow'] | G['F_ulip'] | G['F_llip'] | G['F_mouth'] | G['F_teeth']
    mouth_z = -0.552 if not toonish else -0.44
    def N(c): return ((c.x - hc.x) / axes.x, (c.y - hc.y) / axes.y, (c.z - hc.z) / axes.z)
    mw_ = 0.29 if not toonish else 0.22
    def corner(nx): return min(1, (abs(nx) / mw_)) ** 2
    lipset = G['F_ulip'] | G['F_llip'] | G['F_mouth'] | G['F_teeth']
    def smile(c, i, sgn=1):
        nx, ny, nz = N(c)
        if ny > -0.2: return None
        if i in lipset:
            mz = mouth_z
            t = min(1, abs(nx) / mw_)
            k = (t ** 1.6) * (0.085 if not toonish else 0.16) + (0.012 if (sgn > 0 and not toonish) else 0)
            if sgn > 0 and i in G['F_llip']: k -= 0.02 * (1 - t)    # lower lip stretches slightly down in the middle
            return c + Vector((math.copysign(0.09 * t, nx) * axes.x * (1 if sgn > 0 else 0.2), 0.035 * t * axes.y * sgn, sgn * k * axes.z))
        if i in G['F_head']:
            wgt = gauss(abs(nx) - 0.3, 0.13) * gauss(nz - (mouth_z + 0.12), 0.16)
            return c + Vector((0, -0.01 * axes.y * wgt, sgn * 0.05 * axes.z * wgt))
        return None
    add_shape(body, 'Smile', lambda c, i: smile(c, i, 1), face_all)
    add_shape(body, 'Frown', lambda c, i: smile(c, i, -1), face_all)
    def mwide(c, i):
        nx, ny, nz = N(c)
        if i in lipset: return c + Vector((nx * 0.25 * axes.x, 0, 0))
        return None
    add_shape(body, 'MouthWide', mwide, face_all)
    def mopen(c, i):
        nx, ny, nz = N(c)
        drop = (0.13 if not toonish else 0.2) * axes.z
        if i in G['F_llip']: return c + Vector((0, 0.03 * axes.y, -drop))
        if i in G['F_mouth']:
            if nz < mouth_z - (0.0 if not toonish else 0.0) - 1e-4 or (toonish and nz < mouth_z + 0.035 * (nx / mw_) ** 2):
                return c + Vector((0, 0, -drop * (1.0 if not toonish else 1.0)))
            if toonish: return c + Vector((0, 0, drop * 0.12))
            return None
        if i in G['F_head'] and ny < -0.1 and nz < mouth_z - 0.02:
            wgt = sstep(mouth_z - 0.02, mouth_z - 0.12, nz) * sstep(-0.1, -0.6, ny) * gauss(nx, 0.8)
            return c + Vector((0, 0.02 * axes.y * wgt, -drop * 0.85 * wgt))
        return None
    add_shape(body, 'MouthOpen', mopen, face_all)
    def brow(c, i, mode):
        if i not in G['F_brow']:
            if mode == 'up' and i in G['F_head']:
                nx, ny, nz = N(c)
                if ny < -0.3 and nz > 0.15: return c + Vector((0, 0, 0.025 * axes.z * gauss(nz - 0.35, 0.2)))
            return None
        nx, ny, nz = N(c); t = min(1, abs(nx) / 0.66)
        if mode == 'up': dz = 0.07
        elif mode == 'angry': dz = -0.075 * (1 - t) + 0.03 * t
        else: dz = 0.075 * (1 - t) - 0.02 * t
        dx = (-0.03 * math.copysign(1, nx) * (1 - t)) if mode == 'angry' else 0
        return c + Vector((dx * axes.x, 0, dz * axes.z * (1.4 if toonish else 1)))
    add_shape(body, 'BrowsUp', lambda c, i: brow(c, i, 'up'), face_all)
    add_shape(body, 'BrowsAngry', lambda c, i: brow(c, i, 'angry'), face_all)
    add_shape(body, 'BrowsWorried', lambda c, i: brow(c, i, 'worried'), face_all)
    def cheek(c, i):
        if i not in G['F_head']: return None
        nx, ny, nz = N(c)
        wgt = gauss(abs(nx) - 0.42, 0.14) * gauss(nz + 0.18, 0.12) * (1 if ny < -0.2 else 0)
        return c + Vector((0, -0.03 * axes.y * wgt, 0.05 * axes.z * wgt))
    add_shape(body, 'CheekRaise', cheek, face_all)

# ============================================================ QUADRUPEDS ============================================================
_SIT = {'hips': (-45, 0, 0), 'spine': (-6, 0, 0), 'neck': (26, 0, 0), 'head': (25, 0, 0),
        'leg.FL': (35, 0, 0), 'leg.FR': (35, 0, 0), 'lower.FL': (26, 0, 0), 'lower.FR': (26, 0, 0), 'paw.FL': (-50, 0, 0), 'paw.FR': (-50, 0, 0),
        'leg.BL': (-25, 0, -8), 'leg.BR': (-25, 0, 8), 'lower.BL': (125, 0, 0), 'lower.BR': (125, 0, 0), 'paw.BL': (-130, 0, 0), 'paw.BR': (-130, 0, 0),
        'tail1': (58, 0, 0), 'tail2': (14, 0, -26), 'tail3': (4, 0, -32), 'tail4': (0, 0, -32), 'tail5': (0, 0, -26), 'tail6': (0, 0, -20)}
def _with(base, **kw):
    d = dict(base); d.update({k.replace('_', '.', 1) if k.startswith(('leg', 'lower', 'paw')) else k: v for k, v in kw.items()}); return d
CAT_POSES = {
    'stand': {},
    'sit': dict(_SIT),
    'loaf': {'neck': (-10, 0, 0), 'head': (10, 0, 0),
             'leg.FL': (54, 0, 0), 'leg.FR': (54, 0, 0), 'lower.FL': (-132, 0, 0), 'lower.FR': (-132, 0, 0), 'paw.FL': (38, 0, 0), 'paw.FR': (38, 0, 0),
             'leg.BL': (-59, 0, -6), 'leg.BR': (-59, 0, 6), 'lower.BL': (94, 0, 0), 'lower.BR': (94, 0, 0), 'paw.BL': (-101, 0, 0), 'paw.BR': (-101, 0, 0),
             'tail1': (50, 0, 30), 'tail2': (0, 0, 40), 'tail3': (0, 0, 40), 'tail4': (0, 0, 36), 'tail5': (0, 0, 30), 'tail6': (0, 0, 20)},
    'lie': {'neck': (-10, 0, 0), 'head': (10, 0, 0),
            'leg.FL': (-84, 0, 0), 'leg.FR': (-84, 0, 0), 'lower.FL': (6, 0, 0), 'lower.FR': (6, 0, 0), 'paw.FL': (38, 0, 0), 'paw.FR': (38, 0, 0),
            'leg.BL': (-59, 0, -10), 'leg.BR': (-59, 0, 10), 'lower.BL': (94, 0, 0), 'lower.BR': (94, 0, 0), 'paw.BL': (-101, 0, 0), 'paw.BR': (-101, 0, 0),
            'tail1': (50, 0, 30), 'tail2': (0, 0, 35), 'tail3': (0, 0, 30), 'tail4': (0, 0, 25)},
    'lie_side': {'root': {'rot': (0, -85, 0)}, 'hips': (-10, 0, 0), 'spine': (8, 0, 0), 'chest': (14, 0, 0), 'neck': (-8, 22, 0), 'head': (-6, 16, 0),
                 'leg.FL': (-75, 0, 16), 'lower.FL': (105, 0, 0), 'paw.FL': (32, 0, 0),
                 'leg.FR': (-18, 0, -10), 'lower.FR': (28, 0, 0), 'paw.FR': (16, 0, 0),
                 'leg.BL': (-88, 0, 14), 'lower.BL': (118, 0, 0), 'paw.BL': (-55, 0, 0),
                 'leg.BR': (-22, 0, -8), 'lower.BR': (48, 0, 0), 'paw.BR': (-22, 0, 0),
                 'tail1': (-24, 0, -18), 'tail2': (-10, 0, -12), 'tail3': (-8, 0, -10), 'tail4': (-6, 0, -8)},
    'pounce': {'root': {'loc': (0, 0.04, 0.02)}, 'hips': (22, 0, 0), 'spine': (-8, 0, 0), 'chest': (-16, 0, 0), 'neck': (-12, 0, 0), 'head': (8, 0, 0),
               'leg.FL': (-70, 0, 0), 'leg.FR': (-66, 0, 0), 'lower.FL': (-8, 0, 0), 'lower.FR': (-8, 0, 0), 'paw.FL': (16, 0, 0), 'paw.FR': (16, 0, 0),
               'leg.BL': (28, 0, -6), 'leg.BR': (28, 0, 6), 'lower.BL': (70, 0, 0), 'lower.BR': (70, 0, 0), 'paw.BL': (-40, 0, 0), 'paw.BR': (-40, 0, 0),
               'tail1': (-20, 0, 0), 'tail2': (-8, 0, 0)},
    'knead': {'neck': (-8, 0, 0), 'head': (6, 0, 0),
              'leg.FL': (40, 0, -8), 'leg.FR': (48, 0, 8), 'lower.FL': (-100, 0, 0), 'lower.FR': (-80, 0, 0), 'paw.FL': (30, 0, 0), 'paw.FR': (20, 0, 0),
              'leg.BL': (-50, 0, -6), 'leg.BR': (-50, 0, 6), 'lower.BL': (90, 0, 0), 'lower.BR': (90, 0, 0), 'paw.BL': (-90, 0, 0), 'paw.BR': (-90, 0, 0),
              'tail1': (20, 0, 16), 'tail2': (8, 0, 12)},
    'run': {'hips': (-8, 0, 0), 'spine': (4, 0, 0), 'chest': (6, 0, 0), 'neck': (-8, 0, 0),
            'leg.FL': (-48, 0, 0), 'lower.FL': (10, 0, 0), 'leg.FR': (30, 0, 0), 'lower.FR': (40, 0, 0),
            'leg.BL': (24, 0, 0), 'lower.BL': (30, 0, 0), 'leg.BR': (-40, 0, 0), 'lower.BR': (20, 0, 0),
            'tail1': (-16, 0, 0), 'tail2': (-8, 0, 0)},
    'stretch': {'root': {'loc': (0, 0.02, 0)}, 'hips': (12, 0, 0), 'spine': (6, 0, 0), 'chest': (6, 0, 0), 'neck': (-16, 0, 0), 'head': (-12, 0, 0),
                'leg.FL': (-62, 0, 0), 'leg.FR': (-58, 0, 0), 'lower.FL': (-6, 0, 0), 'lower.FR': (-6, 0, 0), 'paw.FL': (20, 0, 0), 'paw.FR': (20, 0, 0),
                'leg.BL': (-10, 0, 0), 'leg.BR': (-10, 0, 0), 'lower.BL': (4, 0, 0), 'tail1': (-40, 0, 0), 'tail2': (-12, 0, 0), 'tail3': (8, 0, 0)},
    'jump': {'hips': (-22, 0, 0), 'neck': (-8, 0, 0), 'head': (16, 0, 0),
             'leg.FL': (-55, 0, 0), 'leg.FR': (-48, 0, 0), 'lower.FL': (-10, 0, 0), 'lower.FR': (-14, 0, 0), 'paw.FL': (30, 0, 0), 'paw.FR': (30, 0, 0),
             'leg.BL': (62, 0, 0), 'leg.BR': (58, 0, 0), 'lower.BL': (-20, 0, 0), 'lower.BR': (-20, 0, 0), 'paw.BL': (40, 0, 0), 'paw.BR': (40, 0, 0),
             'tail1': (-10, 0, 0), 'tail2': (10, 0, 0), 'tail3': (10, 0, 0)},
    'groom': _with(_SIT, neck=(34, 0, -14), head=(30, 0, -16), leg_FR=(-40, 0, 14), lower_FR=(-70, 0, 0), paw_FR=(-30, 0, 0)),
    'swipe': _with(_SIT, neck=(18, 0, 18), head=(20, 0, 14), leg_FR=(-38, 0, -34), lower_FR=(-8, 0, 0), paw_FR=(-30, 0, 0), spine=(-2, 0, 6)),
    'crouch_swipe': {'neck': (-2, 0, -10), 'head': (16, 0, -8),
             'leg.FL': (54, 0, 0), 'lower.FL': (-132, 0, 0), 'paw.FL': (38, 0, 0), 'leg.FR': (-62, 0, -8), 'lower.FR': (-8, 0, 0), 'paw.FR': (30, 0, 0),
             'leg.BL': (-59, 0, -6), 'leg.BR': (-59, 0, 6), 'lower.BL': (94, 0, 0), 'lower.BR': (94, 0, 0), 'paw.BL': (-101, 0, 0), 'paw.BR': (-101, 0, 0),
             'tail1': (50, 0, 30), 'tail2': (0, 0, 40), 'tail3': (0, 0, 40), 'tail4': (0, 0, 36), 'tail5': (0, 0, 30), 'tail6': (0, 0, 20)},
    'look_left': {'neck': (0, 0, 22), 'head': (0, 0, 30)}, 'look_right': {'neck': (0, 0, -22), 'head': (0, 0, -30)},
    'look_up': {'neck': (-18, 0, 0), 'head': (-24, 0, 0)}, 'look_down': {'neck': (18, 0, 0), 'head': (24, 0, 0)},
    'head_tilt': {'head': (0, 18, 0)},
}
CAT_EXPR = {'neutral': {}, 'slow_blink': {'Blink': 0.75}, 'eyes_closed': {'Blink': 1}, 'sleepy': {'Blink': 0.55}, 'alert': {'Wide': 1},
            'judging': {'Blink': 0.4}, 'happy': {'Blink': 0.6}}

def quadruped(name, Q):
    """Q: kind('cat'|'dog'), s (scale), mats: body, leg, tail, face, head_fur, eye, nose, inner_ear, pad, collar(optional)."""
    s = Q.get('s', 1.0); M = Q['mats']; dog = Q.get('kind') == 'dog'
    V = lambda x, y, z: Vector((x * s, y * s, z * s))
    parts = []; A = parts.append
    lk = Q.get('leg_k', 1.0)   # leg length factor (dog legs relatively longer)
    def LZ(z): return z * lk if z < 0.21 else z + 0.21 * (lk - 1)
    # body
    by = [-0.19, -0.165, -0.11, -0.04, 0.03, 0.09, 0.145, 0.185]
    bz = [0.205, 0.19, 0.18, 0.188, 0.19, 0.195, 0.2, 0.205]
    ra = [0.05, 0.068, 0.072, 0.066, 0.062, 0.066, 0.06, 0.045]
    rb = [0.042, 0.055, 0.06, 0.058, 0.055, 0.062, 0.058, 0.042]
    bw = Q.get('body_w', 1.0); bd = Q.get('body_d', 1.0)
    cd_ = Q.get('chest_d', 1.0); tk = Q.get('tuck', 1.0)
    dk = [1, cd_, cd_, (cd_ + tk) / 2, tk, 1, 1, 1]
    bz = [z - (0.5 * (k - 1) * a) for z, k, a in zip(bz, dk, ra)]          # deeper chest drops the underline, keeps the topline
    bp = [V(0, y, LZ(z)) for y, z in zip(by, bz)]; br = [(a * s * bd * k, b * s * bw * (1 + 0.35 * (k - 1))) for a, b, k in zip(ra, rb, dk)]
    vg_body = lambda c: 'hips' if c.y > 0.085 * s else ('spine' if c.y > -0.03 * s else 'chest')
    A(tube(bp, br, [M['body']], sides=12, up=(0, 0, 1), vg=vg_body, cap=('dome', 'dome'), uv_tile=0.25 * s))
    # neck
    nk0 = V(0, -0.14, LZ(0.205)); nk1 = V(0, -0.2, LZ(0.27)); hc = V(0, -0.228, LZ(0.3)) + Vector((0, 0, 0)) if not dog else V(0, -0.235, LZ(0.31))
    nkk = Q.get('neck_k', 1.0)
    A(tube([nk0, nk0.lerp(nk1, 0.5), nk1, hc + V(0, 0.01, -0.01)], [0.05 * s * bw * nkk, 0.044 * s * bw * nkk, 0.04 * s * bw * nkk, 0.034 * s * min(nkk, 1.15)], [M['body']], sides=10,
           up=(0, 0, 1), vg=lambda c: 'neck' if c.y > -0.215 * s or c.z < LZ(0.275) * s else 'head', cap=('flat', 'flat'), uv_tile=0.25 * s))
    # head
    ha = Q.get('head_ax', (0.046, 0.043, 0.04)); axes = Vector(ha) * s
    SN = Q.get('snout'); brow_k = Q.get('brow', 0.0); skw = Q.get('skull_w', 1.0); cheek_k = Q.get('cheek', 0.12)
    def cshape(n):
        x, y, z = n.x, n.y, n.z
        if z < 0.25: x *= 1 + cheek_k * sstep(0.25, -0.3, z) * (1 if not dog else 0.3)
        if z > 0.3: x *= 1 - 0.1 * (z - 0.3)
        if z > -0.1: x *= 1 + (skw - 1) * sstep(-0.1, 0.3, z)
        if y < 0:
            f = sstep(-0.2, -0.9, y)
            y -= f * brow_k * gauss(abs(x) - 0.36, 0.2) * gauss(z - 0.3, 0.13)  # brow ridge / stop
            y -= f * 0.24 * (0.45 if SN else 1) * gauss(x, 0.38) * gauss(z + 0.42, 0.28)             # muzzle
            for sx in (-1, 1): y -= f * 0.12 * gauss(x - sx * 0.2, 0.18) * gauss(z + 0.5, 0.18)   # whisker pads
            for sx in (-1, 1): y += f * 0.06 * gauss(x - sx * 0.42, 0.18) * gauss(z - 0.12, 0.16) # eye sockets
            y += f * 0.06 * gauss(z - 0.05, 0.1) * gauss(x, 0.15)                 # stop between eyes
        return Vector((x, y, z))
    nz = [-0.95, -0.82, -0.68, -0.55, -0.42, -0.3, -0.18, -0.06, 0.06, 0.16, 0.26, 0.4, 0.55, 0.7, 0.85, 0.95]
    lats = [math.degrees(math.asin(z)) for z in nz]
    headm = latlong(hc, axes, lats, 28, cshape, [M['face'], M.get('head_fur', M['body'])], vg='head', mat_fn=lambda n: 0 if n.y < -0.35 else 1, name='head')
    uv_front_faces(headm, 0, ((hc.x - axes.x, hc.z - axes.z), (hc.x + axes.x, hc.z + axes.z)))
    surf = Surface(headm); A(headm)
    if dog or SN:   # snout
        SN = SN or dict(len=0.085, r0=(0.03, 0.03), r1=(0.016, 0.017), drop=0.35)
        mz = hc.z - axes.z * SN.get('drop', 0.35); my = surf.hit(0, mz).y; Ls = SN['len']
        r0 = SN['r0']; r1 = SN['r1']; rm = ((r0[0] + r1[0]) / 2, (r0[1] + r1[1]) / 2)
        sn = [Vector((0, my + 0.02 * s, mz)), Vector((0, my - 0.35 * Ls * s, mz - 0.004 * s)), Vector((0, my - 0.82 * Ls * s, mz - 0.008 * s)), Vector((0, my - Ls * s, mz - 0.01 * s))]
        A(tube(sn, [(r0[0] * s, r0[1] * s), (r0[0] * 0.97 * s, r0[1] * 0.96 * s), (rm[0] * s, rm[1] * s), (r1[0] * s, r1[1] * s)], [M['face']], sides=10, up=(0, 0, 1), vg='head',
               cap=('flat', 'dome'), uv_tile=0.1 * s, uv_mode='front'))
        if SN.get('jaw'):   # lower jaw / flews: deepens the muzzle
            jz = mz - r0[0] * s * 0.55
            A(tube([Vector((0, my + 0.03 * s, jz + 0.004 * s)), Vector((0, my - 0.45 * Ls * s, jz)), Vector((0, my - 0.85 * Ls * s, jz + 0.003 * s))],
                   [(r0[0] * 0.55 * s, r0[1] * 0.9 * s), (r0[0] * 0.5 * s, r0[1] * 0.85 * s), (r1[0] * 0.45 * s, r1[1] * 0.75 * s)], [M['face']], sides=8,
                   up=(0, 0, 1), vg='head', cap=('flat', 'dome'), uv_tile=0.1 * s, uv_mode='front'))
        nk = SN.get('nose', (0.013, 0.009, 0.009))
        A(ball(1, sn[-1] + Vector((0, -r1[1] * 0.55 * s, r1[0] * 0.45 * s)), M['nose'], 8, 6, (nk[0] * s, nk[1] * s, nk[2] * s), vg='head'))
        nose_p = sn[-1]
    else:
        np_ = surf.hit(0, hc.z - axes.z * 0.3)
        A(cube((0.011 * s, 0.006 * s, 0.008 * s), np_ + Vector((0, 0.0005 * s, 0)), m=M['nose'], taper=(1.6, 0.8), rot=(R(10), 0, 0), vg='head'))
        nose_p = np_
    # ears
    ear_style = Q.get('ear', 'drop' if dog else 'cat'); ek = Q.get('ear_k', 1.0)
    for sx in (1, -1):
        eb = f'ear.{"L" if sx > 0 else "R"}'
        if ear_style in ('flap', 'fold'):
            # flat hanging flap (retriever) / small folded-forward flap (pug): strip that follows the head side
            fold = ear_style == 'fold'
            e0 = hc + Vector((sx * axes.x * (0.8 if not fold else 0.72), axes.y * (0.05 if not fold else -0.05), axes.z * (0.62 if not fold else 0.7)))
            Le = (0.075 if not fold else 0.034) * s * ek; We = (0.05 if not fold else 0.036) * s * ek
            bm = bmesh.new(); rows = []
            for i in range(6):
                t = i / 5
                if not fold:
                    c = e0 + Vector((sx * (0.008 * math.sin(math.pi * min(1, t * 1.6)) * s * ek + 0.014 * s * t ** 0.5 + 0.004 * s), -0.016 * t * s, -Le * t))
                else:
                    c = e0 + Vector((sx * 0.016 * t * s * ek, -0.022 * t * s * ek, 0.006 * s * math.sin(math.pi * t) - Le * 0.55 * t))
                w = We * (0.62 + 0.38 * math.sin(math.pi * min(1, 0.25 + t * 0.85))) * (1 - 0.55 * t ** 3)
                wd = Vector((sx * (0.0 if fold else 0.28), 1, 0)).normalized()
                rows.append([bm.verts.new(c - wd * w / 2), bm.verts.new(c + wd * w / 2)])
            for i in range(5): bm.faces.new((rows[i][0], rows[i][1], rows[i + 1][1], rows[i + 1][0]))
            bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=0.011 * s * (0.7 if fold else 1)); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            A(_obj(bm, M.get('ear', M['body']), False, eb, name='ear', uv='side'))
            continue
        if ear_style == 'round':
            ec_ = hc + Vector((sx * axes.x * 0.6, axes.y * 0.1, axes.z * 0.78))
            A(ball(1, ec_, M.get('ear', M.get('head_fur', M['body'])), 8, 5, (0.02 * s * ek, 0.007 * s * ek, 0.019 * s * ek), rot=(0, sx * R(-25), 0), vg=eb))
            A(ball(1, ec_ + Vector((0, -0.004 * s * ek, 0)), M['inner_ear'], 8, 5, (0.013 * s * ek, 0.004 * s * ek, 0.012 * s * ek), rot=(0, sx * R(-25), 0), vg=eb))
            continue
        if dog and ear_style == 'drop':
            e0 = hc + Vector((sx * axes.x * 0.78, axes.y * 0.1, axes.z * 0.55))
            pts = [e0, e0 + Vector((sx * 0.018, 0.004, -0.02)) * s, e0 + Vector((sx * 0.026, 0.004, -0.055)) * s, e0 + Vector((sx * 0.024, 0.0, -0.085)) * s]
            A(tube(pts, [(0.02 * s, 0.006 * s), (0.028 * s, 0.008 * s), (0.026 * s, 0.007 * s), (0.014 * s, 0.005 * s)], [M.get('ear', M['body'])], sides=8,
                   up=(0, -1, 0), vg=f'ear.{"L" if sx > 0 else "R"}', cap=('flat', 'dome'), uv_tile=0.1 * s))
        else:
            base = hc + Vector((sx * axes.x * Q.get('ear_x', 0.55), axes.y * 0.05, axes.z * 0.72))
            tip = base + Vector((sx * 0.012, -0.004, 0.036 * Q.get('ear_h', 1.0))) * s * ek
            bm = bmesh.new()
            ring = []
            for k in range(6):
                a = 2 * math.pi * k / 6
                ring.append(bm.verts.new(base + Vector((math.cos(a) * 0.02 * s * ek, math.sin(a) * 0.009 * s * ek, 0))))
            t = bm.verts.new(tip)
            for k in range(6): bm.faces.new((ring[k], ring[(k + 1) % 6], t))
            bm.faces.new(ring[::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            A(_obj(bm, M.get('head_fur', M['body']), False, f'ear.{"L" if sx > 0 else "R"}', name='ear'))
            # inner ear (pink) slightly in front of the ear's front faces
            ib = base + Vector((sx * 0.001, -0.0075 * s * ek, 0.003 * s)); it = tip + Vector((0, -0.0028 * s * ek, -0.007 * s * ek))
            A(poly([ib + Vector((sx * -0.011 * s * ek, 0, 0)), ib + Vector((sx * 0.012 * s * ek, 0, 0)), it], [(0, 1, 2)], M['inner_ear'], solidify=0.0012 * s,
                   vg=f'ear.{"L" if sx > 0 else "R"}'))
    # eyes + lids
    er = Q.get('eye_r', 0.0098) * s; eye_ctrs = {}
    ex = axes.x * (0.42 if not dog else 0.45); ez = hc.z + axes.z * (0.14 if not dog else 0.18)
    for sx, k in ((1, 'L'), (-1, 'R')):
        hp = surf.hit(sx * ex, ez); ec = Vector((sx * ex, hp.y + er * (0.5 if not dog else 0.62), ez)); eye_ctrs[k] = ec
        e = ball(er, (0, 0, 0), M['eye'], 14, 10, rot=(R(90), 0, 0), vg=f'eye.{k}', uv=None)
        me = e.data; ul = me.uv_layers.new(name='UVMap').data
        for p in me.polygons:
            for li in p.loop_indices:
                c = me.vertices[me.loops[li].vertex_index].co
                ul[li].uv = (0.5 + c.x / (2 * er), 0.5 + c.z / (2 * er)) if c.y < 0 else (0.02, 0.5)
        e.data.transform(Matrix.Rotation(R(sx * 10), 4, 'Z')); e.data.transform(Matrix.Translation(ec)); A(e)
        lr = er * 1.1
        for kind, la0, la1, bone in (('up', 36, 84, f'lid.{k}'), ('lo', -80, -50, 'head')):
            bm = bmesh.new(); rows = []
            las = [la0 + (la1 - la0) * i / 4 for i in range(5)]; lons = [-110 + 220 * j / 10 for j in range(11)]
            for la in las:
                rows.append([bm.verts.new(ec + Matrix.Rotation(R(sx * 10), 3, 'Z') @ (Vector((math.sin(R(lo)) * math.cos(R(la)), -math.cos(R(lo)) * math.cos(R(la)), math.sin(R(la)))) * lr)) for lo in lons])
            for i in range(4):
                for j in range(10):
                    f = bm.faces.new((rows[i][j], rows[i][j + 1], rows[i + 1][j + 1], rows[i + 1][j])); f.material_index = 1 if (i == 0) else 0
            bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=er * 0.1); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            A(_obj(bm, [M.get('head_fur', M['body']), M.get('lid_edge', mat('CatLidEdge', (0.04, 0.035, 0.03)))], False, bone, name='lid'))
    # whiskers (cats)
    if Q.get('whiskers', not dog):
        wm = mat('Whisker', (0.92, 0.9, 0.86))
        for sx in (1, -1):
            o = surf.hit(sx * axes.x * 0.2, hc.z - axes.z * 0.45, -0.003 * s)
            for k, (dz, dy) in enumerate(((0.01, 0), (0.0, 0.002), (-0.01, 0.004))):
                A(seg(o, o + Vector((sx * 0.06, 0.01 + dy, dz)) * s, 0.0005 * s, 0.0002 * s, wm, 3, vg='head'))
    # collar
    if M.get('collar'):
        A(tube([nk0.lerp(nk1, 0.55) + V(0, 0.004, -0.004), nk0.lerp(nk1, 0.62) + V(0, 0.004, -0.004)], [0.047 * s * bw] * 2, [M['collar']], sides=12,
               up=(0, 0, 1), vg='neck', cap=('flat', 'flat'), uv_tile=0.2 * s))
        A(cyl(0.008 * s, 0.002 * s, nk0.lerp(nk1, 0.58) + V(0, -0.03, -0.045 * bw), (R(80), 0, 0), M.get('tag', mat('Tag', (0.7, 0.55, 0.2))), 8, vg='neck'))
    # legs
    legs = {}
    for sx, k in ((1, 'L'), (-1, 'R')):
        x = sx * 0.042 * bw
        F = [V(x * 0.6, -0.106, LZ(0.192)), V(x, -0.118, LZ(0.17)), V(x, -0.102, LZ(0.115)), V(x, -0.11, 0.075 * lk), V(x, -0.118, 0.04 * lk), V(x, -0.12, 0.028), V(x, -0.128, Q.get('paw_z', 0.0125) * 1.1)]
        F = [V(x, p.y / s, p.z / s) for p in F]
        fr = [0.024, 0.03, 0.021, 0.018, 0.0155, 0.0145, 0.0125]
        legs['F' + k] = F
        A(tube(F, [(r * s * Q.get('limb_k', 1), r * s * Q.get('limb_k', 1) * 0.9) for r in fr], [M['leg'], M['body']], sides=8, up=(0, -1, 0), cap=('dome', 'dome'), mat_fn=(lambda i, j, n_=Q.get('leg_top', 0): 1 if i < n_ else 0),
               uv_tile=0.2 * s, vg=(lambda kk, p1, p2: (lambda c: f'leg.F{kk}' if c.z > p1 else (f'lower.F{kk}' if c.z > p2 else f'paw.F{kk}')))(k, LZ(0.115) * s, 0.034 * lk * s)))
        xb = sx * 0.046 * bw
        B = [V(xb * 0.6, 0.1, LZ(0.19)), V(xb, 0.1, LZ(0.165)), V(xb, 0.072, LZ(0.118)), V(xb, 0.11, 0.085 * lk), V(xb, 0.148, 0.052 * lk), V(xb, 0.138, 0.03), V(xb, 0.128, Q.get('paw_z', 0.0125) * 1.1)]
        brr = [0.03, 0.042, 0.024, 0.019, 0.015, 0.0145, 0.0125]
        legs['B' + k] = B
        A(tube(B, [(r * s * Q.get('limb_k', 1), r * s * Q.get('limb_k', 1) * 0.9) for r in brr], [M['leg'], M['body']], sides=8, up=(0, -1, 0), cap=('dome', 'dome'), mat_fn=(lambda i, j, n_=Q.get('leg_top', 0): 1 if i < n_ else 0),
               uv_tile=0.2 * s, vg=(lambda kk, kn, hk: (lambda c: f'leg.B{kk}' if c.z > kn else (f'lower.B{kk}' if c.z > hk else f'paw.B{kk}')))(k, LZ(0.118) * s, 0.052 * lk * s)))
        # paws
        for key, P_, fy in (('F', F, -0.022), ('B', B, -0.02)):
            pz = Q.get('paw_z', 0.0125); pc = Vector((P_[-2].x, P_[-2].y + fy * s * Q.get('paw_fwd', 1.0), pz * s + 0.0015))
            A(ball(1, pc, M['leg'], 10, 6, (0.018 * s * Q.get('limb_k', 1), 0.024 * s * Q.get('limb_k', 1), pz * s * 0.96), vg=f'paw.{key}{k}'))
            for tx in (-0.009, 0.0, 0.009):
                A(ball(1, pc + Vector((tx * s, -0.018 * s, -0.002 * s)), M['leg'], 6, 4, (0.0065 * s, 0.008 * s, 0.0075 * s), vg=f'paw.{key}{k}'))
            A(ball(1, pc + Vector((0, 0.002 * s, -0.0108 * s)), M['pad'], 8, 4, (0.01 * s, 0.012 * s, 0.0016 * s), vg=f'paw.{key}{k}'))
    # tail
    tl = Q.get('tail_len', 0.27); tr0 = Q.get('tail_r', 0.017)
    t0 = V(0, 0.16, LZ(0.215)); tpts = [t0]
    for i in range(1, 13):
        t = i / 12
        tpts.append(t0 + V(0, 0.03 + tl * 0.42 * t * 2.0 if False else tl * (0.35 * t + 0.25 * t * t), 0.0) + V(0, 0, tl * (0.25 * math.sin(t * 2.2) - 0.75 * t * t) * (0.8 if dog else 1)))
    tstyle = Q.get('tail_style', 'dog' if dog else 'cat')
    if tstyle == 'curl':      # husky / pug: spiral that lies over the rump, tipped to one side
        Rr = tl * 0.2 * s; cc = t0 + Vector((0, -Rr * 0.15, Rr))
        tpts = []
        for i in range(13):
            t = i / 12; a = R(-90 + 300 * t); rad = Rr * (1 - 0.5 * t)
            tpts.append(cc + Vector((0.5 * Rr * t, math.cos(a) * rad, math.sin(a) * rad * 0.8)))
    elif tstyle == 'bushy':   # squirrel: back, then up along the back, tip curls back
        prof = [(0, 0), (0.04, 0.02), (0.07, 0.07), (0.075, 0.13), (0.06, 0.19), (0.04, 0.24), (0.015, 0.28), (-0.005, 0.31), (-0.015, 0.33),
                (-0.01, 0.35), (0.005, 0.36), (0.02, 0.355), (0.03, 0.345)]
        tpts = [t0 + Vector((0, y * tl / 0.36 * s, z * tl / 0.36 * s)) for y, z in prof]
    elif tstyle == 'stub':
        tpts = [t0 + Vector((0, 0.03 * s * i / 12, 0.012 * s * i / 12)) for i in range(13)]
    tpts[0] = tpts[0] + V(0, -0.03, -0.005)
    rr_ = [tr0 * (1.25 if i == 0 else 1.0 - 0.38 * (i / 12)) * (1.2 if dog else 1) for i in range(13)]
    if tstyle in ('dog', 'feather'): rr_ = [r * (1 + (0.6 if tstyle == 'dog' else 0.95) * math.sin(math.pi * min(1, i / 12 + 0.1))) for i, r in enumerate(rr_)]
    if tstyle == 'feather': rr_ = [(r * 1.15, r * 0.8) for r in rr_]
    if tstyle == 'curl': rr_ = [tr0 * (1.3 + 0.5 * math.sin(math.pi * i / 12)) * (1 - 0.45 * (i / 12) ** 2) for i in range(13)]
    if tstyle == 'bushy': rr_ = [tr0 * (1.0 + 2.6 * math.sin(math.pi * min(1, 0.08 + i / 12 * 0.95))) for i in range(13)]
    if tstyle == 'ringed': rr_ = [tr0 * (1.35 - 0.45 * (i / 12) ** 1.5) for i in range(13)]
    arc = [0]
    for i in range(1, 13): arc.append(arc[-1] + (tpts[i] - tpts[i - 1]).length)
    def vg_tail(c):
        d = [(c - p).length for p in tpts]; i = d.index(min(d)); a = arc[i] / arc[-1]
        return f'tail{min(6, 1 + int(a * 6))}'
    A(tube(tpts, rr_, [M['tail']], sides=8, up=(1, 0, 0) if tstyle in ('curl', 'bushy') else (0, 0, 1), vg=vg_tail, cap=('flat', 'dome'), uv_tile=Q.get('tail_uv', 0.15) * s))
    # ---------- armature ----------
    bones = [('root', (0, 0, 0), (0, 0, 0.08 * s), None),
             ('hips', tuple(V(0, 0.16, LZ(0.205))), tuple(V(0, 0.085, LZ(0.205))), 'root'), ('spine', tuple(V(0, 0.085, LZ(0.205))), tuple(V(0, -0.03, LZ(0.205))), 'hips'),
             ('chest', tuple(V(0, -0.03, LZ(0.205))), tuple(V(0, -0.14, LZ(0.215))), 'spine'), ('neck', tuple(V(0, -0.14, LZ(0.215))), tuple(V(0, -0.205, LZ(0.278))), 'chest'),
             ('head', tuple(V(0, -0.205, LZ(0.278))), tuple(hc + V(0, -0.06, 0.0)), 'neck')]
    for sx, k in ((1, 'L'), (-1, 'R')):
        F = legs['F' + k]; B = legs['B' + k]
        bones += [(f'leg.F{k}', tuple(F[1]), tuple(F[2]), 'chest'), (f'lower.F{k}', tuple(F[2]), tuple(F[4]), f'leg.F{k}'),
                  (f'paw.F{k}', tuple(F[4]), tuple(Vector((F[4].x, F[4].y - 0.04 * s, 0.006 * s))), f'lower.F{k}'),
                  (f'leg.B{k}', tuple(B[1]), tuple(B[2]), 'hips'), (f'lower.B{k}', tuple(B[2]), tuple(B[4]), f'leg.B{k}'),
                  (f'paw.B{k}', tuple(B[4]), tuple(Vector((B[4].x, B[4].y - 0.045 * s, 0.006 * s))), f'lower.B{k}'),
                  (f'ear.{k}', tuple(hc + Vector((sx * axes.x * 0.6, 0, axes.z * 0.6))), tuple(hc + Vector((sx * axes.x * 0.7, 0, axes.z * 1.3 if not dog else axes.z * 0.0))), 'head'),
                  (f'eye.{k}', tuple(eye_ctrs[k]), tuple(eye_ctrs[k] + Vector((0, -er * 2.5, 0))), 'head'),
                  (f'lid.{k}', tuple(eye_ctrs[k]), tuple(eye_ctrs[k] + Vector((0, -er * 2.5, 0))), 'head')]
    tb = [t0 + V(0, -0.0, 0)] + [tpts[min(12, 2 * i)] for i in range(1, 7)]
    for i in range(6): bones.append((f'tail{i + 1}', tuple(tb[i]), tuple(tb[i + 1]), 'hips' if i == 0 else f'tail{i}'))
    arm = make_armature(name, bones)
    body = join(parts, name + '_Body', origin=None)
    widths = {'spine': 0.035 * s, 'chest': 0.035 * s, 'neck': 0.025 * s, 'head': 0.022 * s}
    for k in ('L', 'R'):
        widths.update({f'leg.F{k}': 0.022 * s, f'lower.F{k}': 0.016 * s, f'paw.F{k}': 0.01 * s, f'leg.B{k}': 0.03 * s, f'lower.B{k}': 0.017 * s,
                       f'paw.B{k}': 0.01 * s, f'ear.{k}': 0.006 * s})
    for i in range(1, 7): widths[f'tail{i}'] = 0.018 * s
    smooth_weights(body, arm, widths, rigid=('root', 'eye.L', 'eye.R', 'lid.L', 'lid.R'))
    bind(body, arm)
    arm['rp_kind'] = 'dog' if dog else 'cat'; arm['eye_r'] = er; arm['head_c'] = list(hc); arm['head_axes'] = list(axes)
    poses = json.loads(json.dumps(CAT_POSES))
    if dog:
        for p in poses.values():
            for b, v in list(p.items()):
                if b == 'root' and isinstance(v, dict) and 'loc' in v: v['loc'] = [c * s for c in v['loc']]
        poses['sit']['root'] = {'loc': (0, -0.02 * s, -0.06 * s * lk)}
        poses['happy'] = {'tail1': (-30, 0, 0), 'tail2': (-10, 0, 20), 'tail3': (0, 0, 20), 'ear.L': (0, 20, 0), 'ear.R': (0, -20, 0), 'head': (-6, 8, 0)}
    arm['poses'] = json.dumps(poses); arm['expressions'] = json.dumps(CAT_EXPR)
    arm['walk'] = json.dumps({'frames': 24, 'stride_m': round(0.36 * s * lk, 3), 'amp': 24, 'phase': {'FL': 0.0, 'BR': 0.06, 'FR': 0.5, 'BL': 0.56},
                              'bob': 0.008 * s, 'tail_sway': 12})
    return arm, body


def pov_legs(name, M, pants=True, feet='sock'):
    """First-person legs lying on a bed: hips at origin, legs extend along -Y (away from a camera behind/above at +Y)."""
    parts = []; A = parts.append
    skin = M['skin']; pm = M['pants']; fm = M.get('sock', skin) if feet == 'sock' else skin
    # pelvis block (lap) along y
    A(tube([Vector((0, 0.16, 0.1)), Vector((0, 0.06, 0.105)), Vector((0, -0.04, 0.1)), Vector((0, -0.09, 0.09))],
           [(0.09, 0.165), (0.095, 0.172), (0.09, 0.17), (0.075, 0.15)], [pm], sides=14, up=(0, 0, 1), vg='hips', cap=('flat', 'dome'), uv_tile=0.4))
    bones = [('root', (0, 0.2, 0), (0, 0.2, 0.15), None), ('hips', (0, 0.12, 0.1), (0, -0.0, 0.1), 'root')]
    for s, k in ((1, 'L'), (-1, 'R')):
        x = s * 0.088
        L = [(x, -0.02, 0.095), (x, -0.1, 0.092), (x, -0.22, 0.088), (x * 0.97, -0.34, 0.08), (x * 0.95, -0.44, 0.075), (x * 0.95, -0.47, 0.074),
             (x * 0.94, -0.52, 0.07), (x * 0.93, -0.62, 0.064), (x * 0.92, -0.74, 0.052), (x * 0.92, -0.84, 0.046), (x * 0.92, -0.88, 0.045)]
        r = [0.078, 0.076, 0.07, 0.06, 0.05, 0.047, 0.048, 0.05, 0.04, 0.032, 0.031]
        pts = [Vector(p) for p in L]; rad = [(a * 0.92, a) for a in r]
        if pants:
            pts = pts[:-1] + [Vector((L[-2][0], -0.86, 0.046)), Vector((L[-2][0], -0.862, 0.046))]
            rad = rad[:-1] + [(0.04, 0.043), (0.04, 0.043)]
            mf = lambda a, b: 0
        else:
            i = 2
            pts = pts[:i + 1] + [Vector((x, -0.23, 0.088)), Vector((x, -0.236, 0.087))] + pts[i + 1:]
            rad = rad[:i + 1] + [(0.076, 0.08), (0.06, 0.064)] + rad[i + 1:]
            mf = lambda a, b: 0 if a <= 3 else 1
        A(tube(pts, rad, [pm, skin], sides=10, up=(0, 0, 1), mat_fn=mf, cap=('flat', 'flat'), uv_tile=0.4,
               vg=(lambda kk: (lambda c: f'thigh.{kk}' if c.y > -0.46 else f'shin.{kk}'))(k)))
        # foot pointing up (toes to +Z), heel resting on the bed
        F = [Vector((x * 0.92, -0.87, 0.045)), Vector((x * 0.92, -0.9, 0.06)), Vector((x * 0.93, -0.915, 0.13)), Vector((x * 0.94, -0.905, 0.19)), Vector((x * 0.94, -0.895, 0.215))]
        A(tube(F, [(0.034, 0.03), (0.04, 0.034), (0.03, 0.04), (0.022, 0.042), (0.016, 0.036)], [fm], sides=10, up=(0, 1, 0), vg=f'foot.{k}', cap=('dome', 'dome'), uv_tile=0.2))
        if feet == 'bare':
            for t in range(5):
                tx = x * 0.94 + s * (-0.026 + 0.0125 * t) * (1 if s > 0 else 1)
                A(ball(1, Vector((tx, -0.91 + 0.003 * t, 0.225 - 0.006 * abs(t - 1))), skin, 6, 4, (0.0075 if t else 0.01, 0.009, 0.011), vg=f'foot.{k}'))
        bones += [(f'thigh.{k}', (x, 0.0, 0.095), (x * 0.95, -0.46, 0.074), 'hips'), (f'shin.{k}', (x * 0.95, -0.46, 0.074), (x * 0.92, -0.87, 0.045), f'thigh.{k}'),
                  (f'foot.{k}', (x * 0.92, -0.87, 0.045), (x * 0.94, -0.9, 0.21), f'shin.{k}')]
    arm = make_armature(name, bones)
    body = join(parts, name + '_Body', origin=None)
    smooth_weights(body, arm, {'thigh.L': 0.07, 'thigh.R': 0.07, 'shin.L': 0.05, 'shin.R': 0.05, 'foot.L': 0.03, 'foot.R': 0.03}, rigid=('root',))
    bind(body, arm)
    arm['rp_kind'] = 'pov_legs'
    arm['poses'] = json.dumps({'flat': {}, 'knees_up': {'thigh.L': (-40, 0, 0), 'thigh.R': (-40, 0, 0), 'shin.L': (70, 0, 0), 'shin.R': (70, 0, 0), 'foot.L': (-30, 0, 0), 'foot.R': (-30, 0, 0)},
                               'crossed': {'thigh.L': (0, 0, -6), 'shin.L': (0, 0, -6), 'thigh.R': (-8, 0, 7), 'shin.R': (6, 0, 0)},
                               'one_knee_up': {'thigh.R': (-45, 0, 0), 'shin.R': (80, 0, 0), 'foot.R': (-35, 0, 0)}, 'feet_wiggle': {'foot.L': (20, 0, 8), 'foot.R': (20, 0, -8)}})
    return arm, body
