# Realistic (PS1) robbers, security guard, cop and store clerk. v2 human rig + heist poses.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
reset(); PACK = 'real_robbers'; chars = []

RUNWALK = {'cycle': ['run', 'run_b'], 'frames': 20, 'stride_m': 1.4}

def person(name, k, note, P, top, pants, shoe, hair, face, brow, eye, extras=(), sock=None, walk=None, **mx):
    M = human_mats(name, f'v4_skin_{k}', face, top, pants, shoe, hair, brow, f'v4_lip_{k}', eye, sock=sock, **mx)
    P = dict(P); P['mats'] = M; P['extras'] = list(extras)
    a, b = human(name, P)
    add_poses(a, ROBBER_POSES, walk or None)
    ground_presets(a, b); register(name, a, 'character', note); chars.append((name, a, b)); return a

black_l = tmat('LeatherBlk', 'v3_leather_black', 0.1)
navy = tmat('Navy', 'v3_police_navy', 0.35)
gold = tmat('Badge', 'v3_badge_gold', 0.05)
# ski-mask robber: bald + beanie, mask is the face texture, black gloves, dark jacket
person('Robber_SkiMask', 'r1',
       '1.80 m; black ski mask and beanie, black jacket, dark jeans, gloves, black boots. Poses include run, crouch_sneak, hands_up, aiming, carry_duffel',
       dict(h=1.80, sex='m', top='long', bottom='jeans', hair='bald', seed=41, width_k=1.06, feet='boot'),
       ('v4_jacket_black', 0.35), ('v4_jeans_black', 0.35), 'v4_boot_black', None,
       'v4_face_skimask', (0.04, 0.03, 0.03), 'v2_eye_darkbrown',
       extras=[x_beanie(tmat('RBeanie', 'v4_knit_black', 0.15)), x_neck_cover(tmat('RMaskN', 'v4_knit_black', 0.15))],
       sock='v3_sock_black', hand=tmat('RGlove1', 'v4_glove_black', 0.15), walk=RUNWALK)

# hoodie + bandana
person('Robber_Hoodie', 'r2',
       '1.76 m; grey hoodie (hood down), black bandana over the lower face, black jeans, leather gloves, grey sneakers',
       dict(h=1.76, sex='m', top='long', bottom='jeans', hair='buzz', seed=42, width_k=1.0),
       ('v4_hoodie_grey', 0.35), ('v4_jeans_black', 0.35), 'v4_sneaker_grey', 'v3_hair_black',
       'v4_face_bandana', (0.05, 0.04, 0.03), 'v2_eye_darkbrown',
       extras=[x_hood_down(tmat('RHood', 'v4_hoodie_grey', 0.3))],
       sock='v3_sock_black', hand=tmat('RGlove2', 'v4_glove_leather', 0.15), walk=RUNWALK)

# striped shirt + domino mask
person('Robber_Stripes', 'r3',
       '1.74 m; black-and-white striped shirt, olive cargos, domino eye mask, short brown hair, black sneakers',
       dict(h=1.74, sex='m', top='long', bottom='jeans', hair='short', seed=43, width_k=0.98),
       ('v4_stripes_bw', 0.25), ('v4_cargo_olive', 0.35), 'v4_sneaker_grey', 'v4_hair_r3',
       'v4_face_domino', (0.08, 0.05, 0.04), 'v2_eye_brown',
       sock='v3_sock_black', walk=RUNWALK)

# security guard
person('Security_Guard', 'guard',
       '1.82 m; light grey SECURITY shirt, black trousers, black cap with SECURITY logo, duty belt, black boots',
       dict(h=1.82, sex='m', top='tee', bottom='jeans', hair='buzz', seed=44, width_k=1.08, belly=0.02, feet='boot',
            extras=[]),
       ('v4_guard_shirt', 0.35), ('v4_guard_pants', 0.35), 'v4_boot_black', 'v3_hair_black',
       'v4_face_guard', (0.06, 0.04, 0.03), 'v2_eye_darkbrown',
       extras=[x_cap(tmat('GCap', 'v4_cap_black', 0.1), logo=tmat('GLogo', 'v4_logo_security', 1)),
               x_chest_patch(tmat('GPatch', 'v4_patch_security', 1), side=1, size=(0.08, 0.04)),
               x_belt(black_l, black_l, holster=True)],
       sock='v3_sock_black')

# cop (female officer, distinct from real_characters2 Police_Officer)
person('Police_Officer_F', 'cop2',
       '1.70 m; navy uniform, peaked cap with gold badge, duty belt, auburn hair in a low bun, black boots',
       dict(h=1.70, sex='f', top='long', bottom='jeans', hair='bun', seed=45, width_k=0.98, feet='boot'),
       ('v3_police_navy', 0.35), ('v3_police_pants', 0.35), 'v3_boot_black', 'v4_hair_cop2',
       'v4_face_cop2', (0.12, 0.07, 0.05), 'v2_eye_hazel',
       extras=[x_police_cap(navy, tmat('PBand', 'v3_police_band', 0.1), black_l, gold),
               x_chest_patch(gold, side=1, size=(0.04, 0.05)),
               x_chest_patch(tmat('PPatch', 'v3_patch_police', 1), side=-1, size=(0.07, 0.035), zf=0.88),
               x_belt(black_l, black_l, holster=True)],
       sock='v3_sock_black')

# store clerk
person('Store_Clerk', 'clerk',
       '1.72 m; red polo, green apron, HI I\'M SAM nametag, short curly dark hair, black sneakers',
       dict(h=1.72, sex='m', top='polo', bottom='jeans', hair='curls', seed=46, width_k=0.96),
       ('v4_polo_red', 0.35), ('v2_jeans', 0.35), 'v3_sneaker_black', 'v4_hair_clerk',
       'v4_face_clerk', (0.08, 0.05, 0.04), 'v2_eye_brown',
       extras=[x_apron(tmat('Apron', 'v4_apron_green', 0.3)),
               x_chest_patch(tmat('NameTag', 'v4_nametag', 1), side=1, size=(0.06, 0.04), zf=0.84)])

os.makedirs(f'{ROOT}/{PACK}', exist_ok=True)
RIG = rig_info(chars)
rig_qa(chars, f'{ROOT}/{PACK}/rig_qa.json')
A = {n: a for n, a, b in chars}
items = [tile(n, A[n], view=(0.45, -1, 0.12)) for n in A]
items += [
    tile('Robber_SkiMask (aiming)', A['Robber_SkiMask'], 'aiming', view=(0.5, -1, 0.1), expr='determined'),
    tile('Robber_Hoodie (run)', A['Robber_Hoodie'], 'run', view=(0.6, -1, 0.1), expr='angry'),
    tile('Robber_Stripes (crouch_sneak)', A['Robber_Stripes'], 'crouch_sneak', view=(0.7, -0.8, 0.15), expr='suspicious'),
    tile('Robber_SkiMask (carry_duffel)', A['Robber_SkiMask'], 'carry_duffel', view=(0.5, -1, 0.1)),
    tile('Security_Guard (hands_on_hips)', A['Security_Guard'], 'hands_on_hips', view=(0.4, -1, 0.1), expr='suspicious'),
    tile('Police_Officer_F (aiming)', A['Police_Officer_F'], 'aiming', view=(0.5, -1, 0.1), expr='determined'),
    tile('Store_Clerk (hands_up)', A['Store_Clerk'], 'hands_up', view=(0.5, -1, 0.1), expr='scared'),
    tile('Robber_Hoodie (cuffed)', A['Robber_Hoodie'], 'cuffed', view=(0.45, -1, 0.1), expr='angry'),
]
for n, ex in (('Robber_SkiMask', 'determined'), ('Robber_Hoodie', 'angry'), ('Robber_Stripes', 'suspicious'),
              ('Security_Guard', 'suspicious'), ('Police_Officer_F', 'determined'), ('Store_Clerk', 'scared')):
    items.append(face_tile(f'{n} face ({ex})', A[n], ex))

# attach weapons so the aiming / carry / cuffed tiles show the props (removed before .blend export)
sys.path.insert(0, '/workspace/assets_v2')
import v2_assets as V
EXTRAS = []
def _try_prop(name, loc=(0, 0, -8)):
    try:
        o = V.append_asset('real_weapons_props', name, loc); EXTRAS.append(o); return o
    except Exception as e:
        print('PROP SKIP', name, e); return None
pistol = _try_prop('Pistol')
duffel = _try_prop('Duffel_Cash')
cuffs = _try_prop('Handcuffs')

def prop_tile(label, char, pose_name, prop, view, expr=None, how='hold', **kw):
    def prep():
        V.pose(char, pose_name)
        if expr: V.set_expression(char, expr)
        if not prop: return
        prop.parent = None
        if how == 'hold':
            V.hold(char, prop, **kw)
        else:
            V.attach(char, prop, **kw)
    def post():
        if prop:
            prop.parent = None; prop.location = (0, 0, -8)
        V.pose(char, 'stand')
    tops = [char] + ([prop] if prop else [])
    return dict(label=label, tops=tops, prep=prep, post=post, view=view)

items += [
    prop_tile('SkiMask aiming + pistol', A['Robber_SkiMask'], 'aiming', pistol, (0.9, -1.0, 0.15), 'determined', how='hold'),
    prop_tile('Stripes carry_duffel', A['Robber_Stripes'], 'carry_duffel', duffel, (0.7, -1.0, 0.1), 'smug',
              how='hold', bones=('hand.R',), align='upright'),
    prop_tile('Hoodie cuffed', A['Robber_Hoodie'], 'cuffed', cuffs, (0.7, -1.0, 0.15), 'angry',
              how='hold', parent_bone='hips', align='upright'),
]
_old_save = v2lib.save_export
def _save(pack, per_asset=True):
    for o in list(EXTRAS):
        try:
            for x in list(v2lib.hier(o)):
                bpy.data.objects.remove(x, do_unlink=True)
        except Exception as e:
            print('EXTRA RM', e)
    EXTRAS.clear()
    return _old_save(pack, per_asset)
v2lib.save_export = _save

finish_pack(PACK, items, 'Realistic low-poly: Robbers',
            'Six rigged people on the v2 human rig: Robber_SkiMask (black ski mask, beanie, gloves), Robber_Hoodie (grey hoodie, bandana, leather gloves), Robber_Stripes (striped shirt, domino mask), Security_Guard (SECURITY cap and patch, duty belt), Police_Officer_F (navy uniform, peaked cap — a second cop, distinct from real_characters2 Police_Officer), and Store_Clerk (red polo, green apron, nametag). '
            'Extra poses: run / run_b (V.walk on the three robbers uses this cycle), crouch_sneak, hands_up, aiming, aim_one_hand, carry_duffel, carry_duffel_run, peek, cuffed. Combine with real_weapons_props and V.hold() (two-handed aim, duffel in one hand, cuffs behind the back) or V.attach() to put a prop in a hand.',
            rig=RIG,
            usage=["r = V.append_asset('real_robbers', 'Robber_SkiMask', (0, 0, 0)); V.pose(r, 'aiming'); V.set_expression(r, 'determined')",
                   "g = V.append_asset('real_weapons_props', 'Pistol'); V.hold(r, g)   # two-handed aim",
                   "V.walk(r, start=1, cycles=4)   # run cycle",
                   "c = V.append_asset('real_robbers', 'Store_Clerk', (1.2, 0, 0)); V.pose(c, 'hands_up'); V.set_expression(c, 'scared')"],
            cols=6)
