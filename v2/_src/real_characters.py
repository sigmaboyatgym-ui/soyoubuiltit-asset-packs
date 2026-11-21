# Realistic (PS1 / poly-shorts) characters v2 (polished): smooth-skinned cats, dog, woman, man, kid, POV legs.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from rc_cast import *
reset()
PACK = 'real_characters'
chars = []
def add(arm, body, name, note, lift=None):
    ground_presets(arm, body, lift=lift)
    register(name, arm, 'character', note); chars.append((name, arm, body))

for key, note in (('Tabby', 'brown mackerel tabby, green eyes'), ('Orange', 'orange tabby, amber eyes'), ('Black', 'black cat, amber eyes'),
                  ('Calico', 'calico (white/orange/black patches)')):
    kw = dict(s=1.06, body_w=1.1) if key == 'Orange' else {}
    a, b = make_cat(key, **kw)
    add(a, b, f'Cat_{key}', note + CAT_NOTE, lift={'jump': 0.2})
a, b = make_golden(); add(a, b, 'Dog_Golden', 'golden retriever (broad skull, stop, hanging flap ears, feathered tail) with red collar + tag; cat rig/poses (+happy)', lift={'jump': 0.35})
a, b = make_woman(); add(a, b, 'Woman', '1.66 m; sage sweater, jeans, white sneakers, shoulder-length layered brown hair')
a, b = make_man(); add(a, b, 'Man', '1.79 m; white tee, dark jeans, black shoes, short dark hair, light stubble')
a, b = make_kid(); add(a, b, 'Kid', '1.22 m (~7 yrs); striped tee, khaki shorts, red sneakers, messy blonde hair, freckles')
Mp = dict(skin=tmat('POV_Skin', 'v2_skin_pov', 0.3), pants=tmat('POV_Pajama', 'v2_pajama_plaid', 0.3), sock=tmat('POV_Sock', 'v2_sock_grey', 0.2))
a, b = pov_legs('POV_Legs', Mp, pants=True, feet='sock')
register('POV_Legs', a, 'character', 'first-person legs in bed: plaid pajama pants + grey socks; legs point -Y; poses flat knees_up crossed one_knee_up feet_wiggle')
chars.append(('POV_Legs', a, b))
Mp2 = dict(skin=tmat('POV_Skin', 'v2_skin_pov', 0.3), pants=tmat('POV_Shorts', 'v2_leggings_black', 0.3))
a, b = pov_legs('POV_Legs_Bare', Mp2, pants=False, feet='bare')
register('POV_Legs_Bare', a, 'character', 'first-person legs: black sleep shorts, bare legs + feet; same rig as POV_Legs')
chars.append(('POV_Legs_Bare', a, b))
rig_qa(chars, f'{ROOT}/{PACK}/rig_qa.json')

A = {n: a for n, a, b in chars}
items = [tile(c, A[c]) for c in ('Cat_Tabby', 'Cat_Orange', 'Cat_Black', 'Cat_Calico')]
for p in ('sit', 'loaf', 'lie_side', 'stretch', 'jump', 'groom', 'swipe'):
    items.append(tile(f'Cat_Tabby ({p})', A['Cat_Tabby'], p, view=(0.9, -1, 0.45) if p != 'lie_side' else (0.05, -0.25, 1)))
items.append(tile('Cat_Orange (sit, slow_blink)', A['Cat_Orange'], 'sit', view=(0.3, -1, 0.15), expr='slow_blink'))
items += [tile('Dog_Golden', A['Dog_Golden']), tile('Dog_Golden (sit)', A['Dog_Golden'], 'sit', view=(0.8, -1, 0.3)), tile('Dog_Golden (lie)', A['Dog_Golden'], 'lie')]
items.append(tile('Dog_Golden (front)', A['Dog_Golden'], view=(0.25, -1, 0.12)))
for n in ('Woman', 'Man', 'Kid'): items.append(tile(n, A[n], view=(0.45, -1, 0.12)))
items += [tile('Woman (sit)', A['Woman'], 'sit', view=(1, -0.7, 0.15)), tile('Man (arms_crossed)', A['Man'], 'arms_crossed', view=(0.4, -1, 0.1)),
          tile('Kid (wave)', A['Kid'], 'wave', view=(0.4, -1, 0.1)), tile('Woman (back)', A['Woman'], view=(-0.4, 1, 0.15))]
for n, ex in (('Woman', 'happy'), ('Man', 'suspicious'), ('Kid', 'excited')): items.append(face_tile(f'{n} face ({ex})', A[n], ex))
items += [tile('POV_Legs', A['POV_Legs'], view=(0.25, 1, 0.8)), tile('POV_Legs_Bare (knees_up)', A['POV_Legs_Bare'], 'knees_up', view=(0.6, 1, 0.6))]
finish(PACK, items, res=360)
