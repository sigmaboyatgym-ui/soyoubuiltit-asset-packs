# Realistic (PS1 / poly-shorts) characters, pack 2: more people with varied ages, body types, skin tones and hair.
# Same skinned rig, 20 pose presets and 18 expressions as real_characters (v2_assets.pose / set_expression / gaze / walk).
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from rc_cast import *
reset()
PACK = 'real_characters2'
chars = []
def T_(n, t, tile=0.35): return (t, tile)
def person(name, k, note, P, top, pants, shoe, hair, brow, eye, sock=None, **mx):
    M = human_mats(name, f'v3_skin_{k}', f'v3_face_{k}', top, pants, shoe, hair, brow, f'v3_lip_{k}', eye, sock=sock, **mx)
    P = dict(P); P['mats'] = M
    a, b = human(name, P); ground_presets(a, b)
    register(name, a, 'character', note); chars.append((name, a, b)); return a

brown = tmat('Uniform_Brown', 'v3_uniform_brown', 0.35); navy = tmat('Police_Navy', 'v3_police_navy', 0.35)
gold = tmat('Badge_Gold', 'v3_badge_gold', 0.05); black_l = tmat('Leather_Black', 'v3_leather_black', 0.1)
person('Teen_Boy', 'teen', '1.62 m (~14 yrs); navy hoodie, grey joggers, blue sneakers, messy dark hair',
       dict(h=1.62, sex='m', top='long', bottom='jeans', hair='messy', head_k=1.1, width_k=0.9, limb_k=0.92, seed=11, child=0.25),
       ('v3_hoodie_navy', 0.35), ('v3_joggers', 0.35), 'v3_sneaker_blue', 'v3_hair_teen', (0.05, 0.04, 0.03), 'v2_eye_brown')
person('Kid_Girl', 'girl', '1.12 m (~6 yrs, child proportions: big head, short limbs); pink tee, purple leggings, pink sneakers, auburn ponytail',
       dict(h=1.12, sex='f', top='tee', bottom='jeans', hair='ponytail', head_k=1.4, width_k=0.95, limb_k=0.95, seed=12, child=1.0, lip_l=0.05),
       ('v3_tee_pink', 0.25), ('v3_leggings_purple', 0.3), 'v3_sneaker_pink', 'v3_hair_girl', (0.25, 0.15, 0.08), 'v2_eye_green')
person('Toddler', 'toddler', '0.86 m (~2 yrs, ~4 heads tall); yellow tee, light denim shorts, red shoes, curly blond hair',
       dict(h=0.86, sex='m', top='tee', bottom='shorts', hair='curly', head_k=1.85, width_k=1.18, limb_k=1.1, leg_k=1.05, seed=13, child=1.0, lip_l=0.045),
       ('v3_tee_yellow', 0.2), ('v3_denim_light', 0.25), 'v3_shoe_toddler', 'v3_hair_toddler', (0.5, 0.4, 0.26), 'v2_eye_blue')
person('Grandma', 'grandma', '1.58 m (~75 yrs); lavender cardigan, beige slacks, brown shoes, grey bun, glasses; wrinkles',
       dict(h=1.58, sex='f', top='long', bottom='jeans', hair='bun', seed=14, belly=0.012, jaw_k=0.85,
            extras=[x_glasses(tmat('Frame_Dark', 'v3_frame_dark', 0.05))]),
       ('v3_cardigan_lav', 0.3), ('v3_slacks_beige', 0.35), 'v3_shoe_brown', 'v3_hair_grandma', (0.55, 0.53, 0.5), 'v2_eye_grey')
person('Delivery_Driver', 'driver', '1.78 m; brown uniform polo + shorts with SHIP FAST patch, brown cap, black boots',
       dict(h=1.78, sex='m', top='polo', bottom='shorts', hair='buzz', seed=15, width_k=1.07, limb_k=1.28, leg_k=1.08, neck_r=0.06, shoulder=0.195, feet='boot', thigh_w=0.115,
            extras=[x_cap(tmat('Cap_Brown', 'v3_cap_brown', 0.1), logo=tmat('Logo_Ship', 'v3_logo_ship', 1)),
                    x_chest_patch(tmat('Logo_Ship', 'v3_logo_ship', 1), side=1, size=(0.075, 0.055))]),
       ('v3_uniform_brown', 0.35), ('v3_shorts_brown', 0.35), 'v3_boot_black', 'v3_hair_black', (0.08, 0.055, 0.04), 'v2_eye_darkbrown', sock='v2_sock_white')
person('Police_Officer', 'officer', '1.80 m; navy uniform shirt + trousers, peaked cap with gold badge, chest badge, duty belt with pouches + holster',
       dict(h=1.8, sex='m', top='long', bottom='jeans', hair='buzz', seed=16, width_k=1.05,
            extras=[x_police_cap(navy, tmat('Police_Band', 'v3_police_band', 0.1), black_l, gold), x_chest_patch(gold, side=1, size=(0.04, 0.05)),
                    x_chest_patch(tmat('Patch_Police', 'v3_patch_police', 1), side=-1, size=(0.07, 0.035), zf=0.88),
                    x_belt(black_l, black_l, holster=True)]),
       ('v3_police_navy', 0.35), ('v3_police_pants', 0.35), 'v3_boot_black', 'v3_hair_officer', (0.04, 0.03, 0.025), 'v2_eye_brown')
person('Marcus', 'marcus', '1.83 m, heavyset; red flannel shirt, jeans, brown shoes, shaved head, full short beard',
       dict(h=1.83, sex='m', top='long', bottom='jeans', hair='buzz', seed=17, width_k=1.16, belly=0.045, neck_r=0.058, limb_k=1.12),
       ('v3_flannel_red', 0.3), ('v2_jeans', 0.35), 'v3_shoe_brown', 'v3_hair_black', (0.03, 0.02, 0.018), 'v2_eye_darkbrown')
person('Mei', 'mei', '1.62 m; navy blazer, black trousers, black flats, long black hair in a low ponytail',
       dict(h=1.62, sex='f', top='long', bottom='jeans', hair='ponytail', seed=18, width_k=0.95),
       ('v3_blazer_navy', 0.35), ('v3_trousers_black', 0.35), 'v2_shoe_black', 'v3_hair_black', (0.03, 0.025, 0.022), 'v2_eye_darkbrown')
person('Tasha', 'tasha', '1.75 m, athletic; orange tank top, black leggings, black sneakers, natural afro',
       dict(h=1.75, sex='f', top='tank', bottom='jeans', hair='afro', seed=19, limb_k=1.02),
       ('v3_tank_orange', 0.3), ('v2_leggings_black', 0.35), 'v3_sneaker_black', 'v3_hair_afro', (0.03, 0.02, 0.018), 'v2_eye_darkbrown')
card_ = tmat('Parcel_Card', 'v2_cardboard', 0.4); tape_ = tmat('Parcel_Tape', 'v2_plastic_yellow', 0.2); lbl_ = tmat('Parcel_Label', 'v3_label_package', 1)
from rc_cast import _fit
pb_ = join([cube((0.3, 0.24, 0.22), (0, 0, 0.11), m=card_, bevel=0.004), cube((0.302, 0.05, 0.002), (0, 0, 0.221), m=tape_),
            _fit(cube((0.18, 0.002, 0.1), (0, -0.121, 0.11), m=lbl_))], 'Parcel_Box')
register('Parcel_Box', pb_, 'prop', '30 cm parcel for the Delivery_Driver: V.pose(drv, "carry"); V.hold(drv, box) puts it between the hands')
rig_qa(chars, f'{ROOT}/{PACK}/rig_qa.json')
A = {n: a for n, a, b in chars}
items = [tile(n, A[n], view=(0.45, -1, 0.12)) for n in A]
items += [dict(label='Parcel_Box', tops=[D.objects['Parcel_Box']], view=(0.6, -1, 0.5))]
items += [tile('Teen_Boy (hold_phone)', A['Teen_Boy'], 'hold_phone', view=(0.5, -1, 0.1)), tile('Kid_Girl (wave)', A['Kid_Girl'], 'wave', view=(0.4, -1, 0.1)),
          tile('Toddler (sit_floor)', A['Toddler'], 'sit_floor', view=(0.6, -1, 0.3)), tile('Grandma (sit)', A['Grandma'], 'sit', view=(1, -0.7, 0.15)),
          tile('Delivery_Driver (carry)', A['Delivery_Driver'], 'carry', view=(0.5, -1, 0.1)), tile('Police_Officer (hands_on_hips)', A['Police_Officer'], 'hands_on_hips', view=(0.4, -1, 0.1)),
          tile('Marcus (arms_crossed)', A['Marcus'], 'arms_crossed', view=(0.4, -1, 0.1)), tile('Mei (point)', A['Mei'], 'point', view=(0.6, -1, 0.1)),
          tile('Tasha (cheer-ish reach)', A['Tasha'], 'reach', view=(0.6, -1, 0.1))]
items[-1]['label'] = 'Tasha (reach)'
for n, ex in (('Teen_Boy', 'smirk'), ('Kid_Girl', 'excited'), ('Toddler', 'laugh'), ('Grandma', 'happy'), ('Delivery_Driver', 'neutral'), ('Police_Officer', 'suspicious'),
              ('Marcus', 'laugh'), ('Mei', 'smug'), ('Tasha', 'happy')):
    items.append(face_tile(f'{n} face ({ex})', A[n], ex))
finish(PACK, items, res=360)
