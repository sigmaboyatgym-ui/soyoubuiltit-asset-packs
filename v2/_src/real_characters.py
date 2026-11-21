# Realistic (PS1 / poly-shorts) characters v2: smooth-skinned cats, dog, woman, man, kid, POV legs.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from bodies import *
reset()
PACK = 'real_characters'
EYE = lambda n, t: tmat(n, t, 1, interp='Linear')
mouth = tmat('Mouth', 'v2_mouth_dark', 0.05)
def catmats(key, leg=None, tail=None, eye='v2_eye_cat_green', nose='v2_nose_pink'):
    return dict(body=tmat(f'{key}_Fur', f'v2_fur_{key.lower()}', 0.25), leg=tmat(f'{key}_Leg', f'v2_fur_{(leg or key).lower()}_leg', 0.2),
                tail=tmat(f'{key}_Tail', f'v2_fur_{(tail or key).lower()}' + ('_tail' if tail is None and key in ('Tabby', 'Orange') else ''), 0.15),
                face=tmat(f'{key}_Face', f'v2_face_{key.lower()}', 1), head_fur=tmat(f'{key}_HeadFur', f'v2_fur_{key.lower()}', 0.12),
                eye=EYE('Eye_' + eye, eye), nose=tmat('Nose_' + nose, nose, 0.05), inner_ear=mat('InnerEar', (0.62, 0.38, 0.36)),
                pad=tmat('PawPad', 'v2_paw_pad', 0.05))
chars = []
def add(arm, body, name, note, lift=None):
    ground_presets(arm, body, lift=lift)
    register(name, arm, 'character', note); chars.append((name, arm, body))

for key, eye, note in (('Tabby', 'v2_eye_cat_green', 'brown mackerel tabby, green eyes'), ('Orange', 'v2_eye_cat_amber', 'orange tabby, amber eyes'),
                       ('Black', 'v2_eye_cat_amber', 'black cat, amber eyes'), ('Calico', 'v2_eye_cat_green', 'calico (white/orange/black patches)')):
    Mx = catmats(key, eye=eye, nose='v2_nose_black' if key == 'Black' else 'v2_nose_pink')
    if key == 'Calico': Mx['tail'] = tmat('Calico_Tail', 'v2_fur_calico', 0.15)
    if key == 'Black': Mx['tail'] = tmat('Black_Tail', 'v2_fur_black_leg', 0.15); Mx['inner_ear'] = mat('InnerEarDark', (0.3, 0.2, 0.2))
    a, b = quadruped(f'Cat_{key}', dict(kind='cat', mats=Mx, s=1.0 if key != 'Orange' else 1.06, body_w=1.0 if key != 'Orange' else 1.1))
    add(a, b, f'Cat_{key}', note + '; poses: stand sit loaf lie lie_side stretch jump groom swipe (+look_*, head_tilt), walk cycle', lift={'jump': 0.2})

Md = dict(body=tmat('Golden_Fur', 'v2_fur_golden', 0.4), leg=tmat('Golden_Leg', 'v2_fur_golden_leg', 0.3), tail=tmat('Golden_Tail', 'v2_fur_golden_leg', 0.3),
          face=tmat('Golden_Face', 'v2_face_golden', 1), head_fur=tmat('Golden_HeadFur', 'v2_fur_golden', 0.2), ear=tmat('Golden_Ear', 'v2_fur_golden', 0.15),
          eye=EYE('Eye_Dog', 'v2_eye_dog'), nose=tmat('Nose_Black', 'v2_nose_black', 0.05), inner_ear=mat('InnerEar', (0.62, 0.38, 0.36)),
          pad=tmat('PawPadDark', 'v2_nose_black', 0.05), collar=tmat('Collar_Red', 'v2_collar_red', 0.1), tag=tmat('Tag_Gold', 'v2_tag_gold', 0.05),
          lid_edge=mat('DogLidEdge', (0.08, 0.05, 0.04)))
a, b = quadruped('Dog_Golden', dict(kind='dog', mats=Md, s=2.35, leg_k=1.22, head_ax=(0.05, 0.052, 0.046), tail_len=0.3, tail_r=0.016, body_w=1.08, body_d=1.05,
                                    eye_r=0.0064, limb_k=1.28))
add(a, b, 'Dog_Golden', 'golden retriever with red collar + tag; same rig/poses as cats (+happy)', lift={'jump': 0.35})

def human_mats(k, skin, face, top, pants, shoe, hair, brow, lip, eye, sock=None):
    return dict(skin=tmat(f'{k}_Skin', skin, 0.3), face=tmat(f'{k}_Face', face, 1, interp='Linear'), top=tmat(f'{k}_Top', top[0], top[1]),
                top2=tmat(f'{k}_Top', top[0], top[1]), pants=tmat(f'{k}_Pants', pants[0], pants[1]), shoe=tmat(f'{k}_Shoe', shoe, 0.25),
                hair=tmat(f'{k}_Hair', hair, 0.18), brow=mat(f'{k}_Brow', brow), lip=tmat(f'{k}_Lip', lip, 0.05), eye=EYE(f'{k}_Eye', eye),
                mouth=mouth, sock=tmat(f'{k}_Sock', sock or 'v2_sock_white', 0.2), lash=mat('Lash', (0.05, 0.04, 0.035)))
Mw = human_mats('Woman', 'v2_skin_woman', 'v2_face_woman', ('v2_sweater_sage', 0.35), ('v2_jeans', 0.35), 'v2_sneaker_white', 'v2_hair_brown',
                (0.09, 0.055, 0.035), 'v2_lip_woman', 'v2_eye_brown')
a, b = human('Woman', dict(h=1.66, sex='f', mats=Mw, top='long', bottom='jeans', hair='long', hair_len=0.75))
add(a, b, 'Woman', '1.66 m; sage sweater, jeans, white sneakers, shoulder-length brown hair')
Mm = human_mats('Man', 'v2_skin_man', 'v2_face_man', ('v2_tee_white', 0.35), ('v2_jeans_dark', 0.35), 'v2_shoe_black', 'v2_hair_dark',
                (0.05, 0.035, 0.03), 'v2_lip_man', 'v2_eye_hazel')
a, b = human('Man', dict(h=1.79, sex='m', mats=Mm, top='tee', bottom='jeans', hair='short'))
add(a, b, 'Man', '1.79 m; white tee, dark jeans, black shoes, short dark hair, light stubble')
Mk = human_mats('Kid', 'v2_skin_kid', 'v2_face_kid', ('v2_tee_stripe', 0.25), ('v2_shorts_khaki', 0.3), 'v2_sneaker_red', 'v2_hair_blonde',
                (0.24, 0.16, 0.08), 'v2_lip_kid', 'v2_eye_blue')
a, b = human('Kid', dict(h=1.22, sex='m', mats=Mk, top='tee', bottom='shorts', hair='kid', head_k=1.32, width_k=0.9, limb_k=0.95, seed=5))
add(a, b, 'Kid', '1.22 m (~7 yrs); striped tee, khaki shorts, red sneakers, messy blonde hair, freckles')
Mp = dict(skin=tmat('POV_Skin', 'v2_skin_pov', 0.3), pants=tmat('POV_Pajama', 'v2_pajama_plaid', 0.3), sock=tmat('POV_Sock', 'v2_sock_grey', 0.2))
a, b = pov_legs('POV_Legs', Mp, pants=True, feet='sock')
register('POV_Legs', a, 'character', 'first-person legs in bed: plaid pajama pants + grey socks; legs point -Y; poses flat knees_up crossed one_knee_up feet_wiggle')
chars.append(('POV_Legs', a, b))
Mp2 = dict(skin=tmat('POV_Skin', 'v2_skin_pov', 0.3), pants=tmat('POV_Shorts', 'v2_leggings_black', 0.3))
a, b = pov_legs('POV_Legs_Bare', Mp2, pants=False, feet='bare')
register('POV_Legs_Bare', a, 'character', 'first-person legs: black sleep shorts, bare legs + feet; same rig as POV_Legs')
chars.append(('POV_Legs_Bare', a, b))

# ---- QA: every pose deforms without tearing ----
qa = {}
for name, arm, body in chars:
    P = json.loads(arm['poses']); worst = (0, 9)
    for pn, p in P.items():
        apply_pose(arm, p); hi, lo = edge_stretch(body); worst = (max(worst[0], hi), min(worst[1], lo))
    apply_pose(arm, {}); qa[name] = dict(max_edge_stretch=round(worst[0], 2), min_edge_stretch=round(worst[1], 2), poses=len(P))
json.dump(qa, open(f'{ROOT}/{PACK}/rig_qa.json', 'w'), indent=1)
print('RIGQA', qa)

def T(label, arm, pose=None, view=(0.7, -1, 0.35), box=None, expr=None):
    def prep():
        P = json.loads(arm['poses']); apply_pose(arm, P.get(pose, {}) if pose else {})
        if expr: set_face(arm, expr)
    def post():
        apply_pose(arm, {}); set_face(arm, 'neutral')
    return dict(label=label, tops=[arm], prep=prep, post=post, view=view, box=box)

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

A = {n: a for n, a, b in chars}
items = []
for c in ('Cat_Tabby', 'Cat_Orange', 'Cat_Black', 'Cat_Calico'):
    items.append(T(c, A[c]))
for p in ('sit', 'loaf', 'lie_side', 'stretch', 'jump', 'groom', 'swipe'):
    items.append(T(f'Cat_Tabby ({p})', A['Cat_Tabby'], p, view=(0.9, -1, 0.45) if p != 'lie_side' else (0.4, -0.6, 1)))
items.append(T('Cat_Orange (sit, slow_blink)', A['Cat_Orange'], 'sit', view=(0.3, -1, 0.15), expr='slow_blink'))
items.append(T('Dog_Golden', A['Dog_Golden'])); items.append(T('Dog_Golden (sit)', A['Dog_Golden'], 'sit', view=(0.8, -1, 0.3)))
items.append(T('Dog_Golden (lie)', A['Dog_Golden'], 'lie'))
for n in ('Woman', 'Man', 'Kid'):
    items.append(T(n, A[n], view=(0.45, -1, 0.12)))
items.append(T('Woman (sit)', A['Woman'], 'sit', view=(1, -0.7, 0.15))); items.append(T('Man (arms_crossed)', A['Man'], 'arms_crossed', view=(0.4, -1, 0.1)))
items.append(T('Kid (wave)', A['Kid'], 'wave', view=(0.4, -1, 0.1)))
for n, hgt, ex in (('Woman', 1.66, 'happy'), ('Man', 1.79, 'suspicious'), ('Kid', 1.22, 'excited')):
    hc = Vector(A[n]['head_c']); ax = Vector(A[n]['head_axes'])
    items.append(T(f'{n} face ({ex})', A[n], view=(0.3, -1, 0.04), expr=ex, box=((-ax.x * 1.5, -0.2, hc.z - ax.z * 1.35), (ax.x * 1.5, 0.2, hc.z + ax.z * 1.25))))
items.append(T('POV_Legs', A['POV_Legs'], view=(0.25, 1, 0.8))); items.append(T('POV_Legs_Bare (knees_up)', A['POV_Legs_Bare'], 'knees_up', view=(0.6, 1, 0.6)))
finish(PACK, items, res=360)
