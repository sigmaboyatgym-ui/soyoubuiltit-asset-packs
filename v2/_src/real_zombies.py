# Realistic (PS1 / poly-shorts) zombies: v2 human rig + torn clothes, grey-green skin, dark sunken eyes. TikTok-safe (no gore).
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
reset(); PACK = 'real_zombies'; chars = []
WALK = {'frames': 44, 'stride_m': 0.48, 'amp': 12, 'phase': {'L': 0, 'R': 0.5}, 'bob': 0.01, 'base': 'shamble'}
def zombie(name, k, note, P, top, pants, shoe, hair, extras=(), crawler=False, **mx):
    M = human_mats(name, f'v4_zskin_{k}', f'v4_zface_{k}', top, pants, shoe, hair, (0.1, 0.1, 0.09), f'v4_zlip_{k}', 'v4_eye_zombie', sock='v4_zsock', **mx)
    P = dict(P); P['mats'] = M; P['extras'] = list(extras) + [x_tatters(M['top'], seed=hash(name) % 99)]
    a, b = human(name, P)
    add_poses(a, ZOMBIE_POSES, WALK, EXTRA_EXPR)
    if crawler: add_poses(a, CRAWL_POSES, {'cycle': ['crawl_a', 'crawl_b'], 'frames': 28, 'stride_m': 0.35})
    ground_presets(a, b); register(name, a, 'character', note); chars.append((name, a, b)); return a
zombie('Zombie_Office', 'office', '1.78 m office worker: torn white shirt + loose red tie, grey slacks, black shoes, messy hair',
       dict(h=1.78, sex='m', top='long', bottom='jeans', hair='messy', seed=31, width_k=0.98),
       ('v4_zshirt_white', 0.35), ('v4_zslacks_grey', 0.35), 'v4_zshoe_black', 'v4_zhair_brown', extras=[x_tie(tmat('ZTie', 'v4_ztie_red', 0.2))])
zombie('Zombie_MallCop', 'cop', '1.82 m mall security guard: torn blue-grey uniform, MALL SECURITY patch, duty belt, cap',
       dict(h=1.82, sex='m', top='tee', bottom='jeans', hair='buzz', seed=32, width_k=1.12, belly=0.04),
       ('v4_zsec_shirt', 0.35), ('v4_zsec_pants', 0.35), 'v4_zshoe_black', 'v4_zhair_black',
       extras=[x_cap(tmat('ZCap', 'v4_zsec_pants', 0.1)), x_chest_patch(tmat('ZPatch', 'v4_patch_mallsec', 1), side=1, size=(0.075, 0.05)),
               x_belt(tmat('ZBelt', 'v3_leather_black', 0.1), tmat('ZBelt', 'v3_leather_black', 0.1))])
zombie('Zombie_Teen', 'teen', '1.66 m teen: torn red hoodie (hood down), ripped jeans, dirty sneakers',
       dict(h=1.66, sex='m', top='long', bottom='jeans', hair='messy', seed=33, head_k=1.08, width_k=0.9, limb_k=0.92, child=0.2),
       ('v4_zhoodie_red', 0.35), ('v4_zjeans', 0.35), 'v4_zsneaker', 'v4_zhair_blond', extras=[x_hood_down(tmat('ZHood', 'v4_zhoodie_red', 0.3))])
zombie('Zombie_Construction', 'builder', '1.85 m construction worker: yellow hard hat, torn hi-vis orange vest, work jeans, boots',
       dict(h=1.85, sex='m', top='tee', bottom='jeans', hair='buzz', seed=34, width_k=1.1, limb_k=1.12, feet='boot', thigh_w=0.11),
       ('v4_zvest_orange', 0.35), ('v4_zjeans_work', 0.35), 'v4_zboot', 'v4_zhair_grey', extras=[x_hardhat(tmat('ZHat', 'v4_hardhat', 0.1))])
zombie('Zombie_Crawler', 'crawler', '1.74 m crawler: torn green tee, ripped jeans. Extra poses crawl_a / crawl_b (V.walk alternates them), crawl_reach',
       dict(h=1.74, sex='m', top='tee', bottom='jeans', hair='short', seed=35),
       ('v4_ztee_green', 0.35), ('v4_zjeans', 0.35), 'v4_zsneaker', 'v4_zhair_black', crawler=True)
zombie('Zombie_Shopper', 'shopper', '1.64 m shopper: torn mustard cardigan, plum slacks, messy grey-blond ponytail',
       dict(h=1.64, sex='f', top='long', bottom='jeans', hair='ponytail', seed=36, width_k=0.96),
       ('v4_zcardigan', 0.3), ('v4_zskirt', 0.35), 'v4_zshoe_black', 'v4_zhair_grey')
RIG = rig_info(chars)
A = {n: a for n, a, b in chars}
items = [tile(n, A[n], 'shamble', view=(0.45, -1, 0.12), expr='zombie_blank') for n in A if n != 'Zombie_Crawler']
items += [tile('Zombie_Crawler (crawl_a)', A['Zombie_Crawler'], 'crawl_a', view=(0.9, -0.6, 0.35), expr='zombie_groan')]
items += [tile('Zombie_Office (arms_out)', A['Zombie_Office'], 'arms_out', view=(1, -0.6, 0.12), expr='zombie_groan'),
          tile('Zombie_MallCop (lunge)', A['Zombie_MallCop'], 'lunge', view=(1, -0.5, 0.12), expr='zombie_snarl'),
          tile('Zombie_Teen (idle_sway)', A['Zombie_Teen'], 'idle_sway', view=(0.4, -1, 0.1)),
          tile('Zombie_Construction (grab)', A['Zombie_Construction'], 'grab', view=(0.8, -0.8, 0.12), expr='zombie_snarl'),
          tile('Zombie_Shopper (fallen)', A['Zombie_Shopper'], 'fallen', view=(0.5, -0.7, 0.9)),
          tile('Zombie_Crawler (crawl_reach)', A['Zombie_Crawler'], 'crawl_reach', view=(1, -0.4, 0.3), expr='zombie_snarl')]
for n, ex in (('Zombie_Office', 'zombie_groan'), ('Zombie_MallCop', 'zombie_snarl'), ('Zombie_Teen', 'zombie_blank'), ('Zombie_Construction', 'zombie_groan'), ('Zombie_Shopper', 'zombie_snarl')):
    items.append(face_tile(f'{n.split("_")[1]} face ({ex})', A[n], ex))
os.makedirs(f'{ROOT}/{PACK}', exist_ok=True); rig_qa(chars, f'{ROOT}/{PACK}/rig_qa.json')
finish_pack(PACK, items, 'Realistic low-poly: Zombies (v4)',
  'Six rigged zombies on the v2 human rig: Zombie_Office (torn shirt + tie), Zombie_MallCop (MALL SECURITY uniform), Zombie_Teen (red hoodie), Zombie_Construction (hard hat + hi-vis vest), '
  'Zombie_Crawler (crawl poses) and Zombie_Shopper. Grey-green mottled skin, dark sunken eyes with pale irises, torn and dirty clothes with ragged hem flaps. TikTok-safe: no wounds, no gore. '
  'Extra poses: shamble (walk base), arms_out, lunge, idle_sway / idle_sway_b, grab, fallen; crawler adds crawl_a / crawl_b / crawl_reach. `V.walk(z)` plays the slow shamble (crawler: alternating crawl). '
  'Extra expressions: zombie_groan, zombie_snarl, zombie_blank.',
  rig=RIG, usage=["z = V.append_asset('real_zombies', 'Zombie_Office', (0, 0, 0))", "V.set_expression(z, 'zombie_groan'); V.walk(z, start=1, cycles=4)   # slow shamble (base pose 'shamble')",
                  "V.pose(z, 'arms_out', frame=180); V.pose(z, 'lunge', frame=196)", "c = V.append_asset('real_zombies', 'Zombie_Crawler', (1, 0, 0)); V.walk(c, cycles=3)   # crawl_a/crawl_b cycle"])
