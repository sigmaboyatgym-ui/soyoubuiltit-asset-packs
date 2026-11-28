# Realistic (PS1 / poly-shorts) animals pack: cats, kitten, pug, husky, hamster, parrot, goldfish bowl, squirrel, raccoon.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from animals_kit import *
import os
reset()
ONLY = os.environ.get('RA_ONLY', '').split(',') if os.environ.get('RA_ONLY') else None
SP = json.loads(os.environ.get('RA_SITUP', 'null') or 'null')
if SP: SIT_UP.clear(); SIT_UP.update(SP)
PACK = 'real_animals'
chars = []
def add(arm, body, name, note, lift=None, extra=None):
    if extra: add_poses(arm, extra)
    ground_presets(arm, body, lift=lift)
    register(name, arm, 'animal', note); chars.append((name, arm, body))
def M4(key, fur, leg, tail, face, eye, nose='v2_nose_pink', ear=None, ear_inner=(0.62, 0.38, 0.36), pad='v2_paw_pad', collar=None):
    M = dict(body=tmat(f'{key}_Fur', fur, 0.25), leg=tmat(f'{key}_Leg', leg, 0.2), tail=tmat(f'{key}_Tail', tail, 0.15), face=tmat(f'{key}_Face', face, 1),
             head_fur=tmat(f'{key}_HeadFur', fur, 0.12), eye=EYE(f'Eye_{key}', eye), nose=tmat(f'Nose_{key}', nose, 0.05),
             inner_ear=mat(f'InnerEar_{key}', ear_inner), pad=tmat(f'Pad_{key}', pad, 0.05))
    if ear: M['ear'] = tmat(f'{key}_Ear', ear, 0.1)
    if collar: M['collar'] = tmat(f'{key}_Collar', collar, 0.1); M['tag'] = tmat('Tag_Gold', 'v2_tag_gold', 0.05)
    return M
CN = 'poses: stand sit loaf lie lie_side stretch jump groom swipe (+look_*, head_tilt), walk cycle'
a, b = quadruped('Black_Cat', dict(kind='cat', s=1.0, leg_k=1.06, body_w=0.92, mats=M4('BlackCat', 'v3_fur_blackcat', 'v3_fur_blackcat_leg', 'v3_fur_blackcat_leg',
                 'v3_face_blackcat', 'v3_eye_cat_yellow', 'v2_nose_black', ear_inner=(0.28, 0.2, 0.2), pad='v2_nose_black')))
add(a, b, 'Black_Cat', 'sleek long-legged black cat, yellow eyes; ' + CN, lift={'jump': 0.2})
a, b = quadruped('Grey_Cat', dict(kind='cat', s=1.04, body_w=1.14, body_d=1.05, head_ax=(0.05, 0.045, 0.041), mats=M4('GreyCat', 'v3_fur_grey', 'v3_fur_grey_leg', 'v3_fur_grey',
                 'v3_face_grey', 'v3_eye_cat_greenblue', 'v2_nose_pink', ear_inner=(0.55, 0.42, 0.42))))
add(a, b, 'Grey_Cat', 'plush blue-grey cat (Russian-blue look), green eyes; ' + CN, lift={'jump': 0.2})
a, b = quadruped('Kitten', dict(kind='cat', s=0.56, leg_k=0.92, head_ax=(0.058, 0.052, 0.05), eye_r=0.0128, ear_k=1.1, tail_len=0.22,
                 mats=M4('Kitten', 'v3_fur_kitten', 'v3_fur_kitten_leg', 'v3_fur_kitten_tail', 'v3_face_kitten', 'v3_eye_kitten_blue')))
add(a, b, 'Kitten', 'ginger-and-white kitten (~10 weeks): big head, big blue eyes; ' + CN, lift={'jump': 0.12})
a, b = quadruped('Pug', dict(kind='dog', s=1.12, leg_k=0.8, body_w=1.62, body_d=1.38, head_ax=(0.068, 0.056, 0.062), eye_r=0.013, limb_k=1.25, paw_z=0.014, paw_fwd=0.7,
                 ear='fold', ear_k=1.2, tail_style='curl', tail_len=0.2, tail_r=0.016, cheek=0.3, whiskers=False,
                 snout=dict(len=0.016, r0=(0.03, 0.036), r1=(0.026, 0.032), drop=0.42, nose=(0.016, 0.009, 0.01)),
                 mats=M4('Pug', 'v3_fur_pug', 'v3_fur_pug_leg', 'v3_fur_pug', 'v3_face_pug', 'v3_eye_pug', 'v2_nose_black', ear='v3_pug_ear', pad='v2_nose_black',
                         collar='v2_collar_red')))
PS = json.loads(a['poses'])['sit']; PS.update({'hips': (-24, 0, 0), 'spine': (-10, 0, 0), 'neck': (20, 0, 0), 'head': (20, 0, 0), 'leg.BL': (-55, 0, -35), 'leg.BR': (-55, 0, 35),
    'lower.BL': (40, 0, 0), 'lower.BR': (40, 0, 0), 'paw.BL': (-50, 0, 0), 'paw.BR': (-50, 0, 0), 'leg.FL': (22, 0, 0), 'leg.FR': (22, 0, 0)})
add(a, b, 'Pug', 'fawn pug: flat black muzzle, folded ears, curly tail, red collar; dog rig/poses (+happy)', lift={'jump': 0.15}, extra={'sit': PS})
a, b = quadruped('Husky', dict(kind='dog', s=2.2, leg_k=1.18, body_w=1.2, body_d=1.04, chest_d=1.22, tuck=0.86, neck_k=1.22, head_ax=(0.068, 0.058, 0.058), eye_r=0.0068,
                 limb_k=1.08, paw_z=0.017, paw_fwd=0.6, leg_top=1, ear='prick', ear_k=1.3, ear_h=1.15, ear_x=0.46, tail_style='curl', tail_len=0.36, tail_r=0.03, brow=0.06, skull_w=1.22, cheek=0.30,
                 snout=dict(len=0.030, r0=(0.040, 0.038), r1=(0.032, 0.030), drop=0.28, jaw=True),
                 mats=M4('Husky', 'v3_fur_husky', 'v3_fur_husky_leg', 'v3_fur_husky_tail', 'v3_face_husky', 'v3_eye_husky', 'v2_nose_black',
                         ear_inner=(0.75, 0.68, 0.66), pad='v2_nose_black')))
add(a, b, 'Husky', 'Siberian husky: grey/white coat + face mask, ice-blue eyes, prick ears, curled tail; dog rig/poses (+happy)', lift={'jump': 0.35})
a, b = hamster(); add(a, b, 'Hamster', 'golden Syrian hamster (~11 cm); poses stand sit_up eat sleep look_*; tiny walk')
a, b = parrot(); add(a, b, 'Parrot', 'scarlet macaw, perched (feet at z~0.04: put on Parrot_Perch bar at 1.24 m); poses perch wings_open flap_up flap_down head_tilt bob look_*')
top, farm = goldfish_bowl(); register('Goldfish_Bowl', top, 'animal', 'glass bowl (26 cm) with water, gravel, plant and a rigged goldfish child ("Goldfish": poses swim tail_left/right turn_left/right up)')
register('Parrot_Perch', parrot_perch(), 'prop', 'brass parrot stand, perch bar top at 1.258 m')
a, b = quadruped('Squirrel', dict(kind='cat', s=0.95, leg_k=0.86, body_w=0.82, body_d=0.92, head_ax=(0.038, 0.04, 0.036), eye_r=0.0085, ear_k=0.62, ear_x=0.5,
                 tail_style='bushy', tail_len=0.3, tail_r=0.011, tail_uv=0.4, whiskers=True, cheek=0.06,
                 snout=dict(len=0.02, r0=(0.02, 0.02), r1=(0.014, 0.014), drop=0.38, nose=(0.008, 0.006, 0.006)),
                 mats=M4('Squirrel', 'v3_fur_squirrel', 'v3_fur_squirrel', 'v3_fur_squirrel_tail', 'v3_face_squirrel', 'v3_eye_beady', 'v2_nose_black', pad='v2_nose_black')))
add(a, b, 'Squirrel', 'eastern grey squirrel, big bushy tail; poses stand sit sit_up lie jump look_* (+cat set), walk', lift={'jump': 0.15}, extra={'sit_up': SIT_UP})
a, b = quadruped('Raccoon', dict(kind='cat', s=1.55, leg_k=0.84, body_w=1.3, body_d=1.22, head_ax=(0.05, 0.046, 0.042), eye_r=0.0072, ear_k=0.72, ear_x=0.56, cheek=0.28,
                 tail_style='ringed', tail_len=0.26, tail_r=0.022, tail_uv=0.25, whiskers=True,
                 snout=dict(len=0.036, r0=(0.022, 0.024), r1=(0.011, 0.012), drop=0.36, nose=(0.009, 0.007, 0.007)),
                 mats=M4('Raccoon', 'v3_fur_raccoon', 'v3_fur_raccoon_leg', 'v3_fur_raccoon_tail', 'v3_face_raccoon', 'v3_eye_beady', 'v2_nose_black',
                         ear_inner=(0.85, 0.82, 0.78), pad='v2_nose_black')))
add(a, b, 'Raccoon', 'raccoon: black eye mask, ringed tail, grizzled coat, dark hands; poses stand sit sit_up lie walk look_* (+cat set)', lift={'jump': 0.2}, extra={'sit_up': SIT_UP})
A = {n: a for n, a, b in chars}
if ONLY:
    its = []
    for n in ONLY:
        its += [tile(n, A[n], view=(1, -0.5, 0.25)), tile(n + ' sit', A[n], 'sit', view=(1, -0.5, 0.2)), tile(n + ' sit_up', A[n], 'sit_up', view=(1, -0.4, 0.1)) if 'sit_up' in A[n]['poses'] else tile(n + ' lie', A[n], 'lie', view=(0.8, -1, 0.3))]
        hc = Vector(A[n]['head_c']); ax = Vector(A[n]['head_axes'])
        its.append(tile(n + ' face', A[n], view=(0.2, -1, 0.08), box=((-ax.x * 2.4, hc.y - ax.y * 3.5, hc.z - ax.z * 2.2), (ax.x * 2.4, hc.y + ax.y * 1.5, hc.z + ax.z * 2.4))))
    rig_qa([c for c in chars if c[0] in ONLY], '/tmp/rq_anim.json')
    organize('_test'); render_tiles('_test', its, res=360, sub=os.environ.get('RA_TAG', 'anim')); raise SystemExit
rig_qa(chars, f'{ROOT}/{PACK}/rig_qa.json')
items = [tile(n, A[n]) for n in A]
items.insert(7, dict(label='Goldfish_Bowl', tops=[top], view=(0.5, -1, 0.35)))
items.insert(8, dict(label='Parrot_Perch', tops=[D.objects['Parrot_Perch']], view=(0.6, -1, 0.3)))
items += [tile('Kitten (sit)', A['Kitten'], 'sit', view=(0.6, -1, 0.3)), tile('Pug (sit)', A['Pug'], 'sit', view=(1, -0.5, 0.2)), tile('Husky (sit)', A['Husky'], 'sit', view=(0.8, -1, 0.3)),
          tile('Pug (lie)', A['Pug'], 'lie', view=(0.6, -1, 0.4)), tile('Black_Cat (loaf)', A['Black_Cat'], 'loaf', view=(0.6, -1, 0.4)),
          tile('Grey_Cat (lie_side)', A['Grey_Cat'], 'lie_side', view=(0.05, -0.25, 1)), tile('Hamster (eat)', A['Hamster'], 'eat', view=(0.7, -1, 0.3)),
          tile('Parrot (wings_open)', A['Parrot'], 'wings_open', view=(0.2, -1, 0.15)), tile('Squirrel (sit_up)', A['Squirrel'], 'sit_up', view=(1, -0.4, 0.1)),
          tile('Raccoon (sit_up)', A['Raccoon'], 'sit_up', view=(1, -0.5, 0.1))]
for n in ('Kitten', 'Pug', 'Husky', 'Raccoon'):
    hc = Vector(A[n]['head_c']); ax = Vector(A[n]['head_axes'])
    items.append(tile(f'{n} face', A[n], view=(0.25, -1, 0.08), box=((-ax.x * 2.4, hc.y - ax.y * 3.5, hc.z - ax.z * 2.2), (ax.x * 2.4, hc.y + ax.y * 1.5, hc.z + ax.z * 2.4))))
finish(PACK, items, res=360)
