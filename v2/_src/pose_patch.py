# Patch pose JSON on existing real character/animal blends (no re-render).
# Adds talk/celebrate/fall/run/scared to humans, pounce/knead/run + improved lie_side to animals,
# and a stronger carry_duffel on robbers.
import sys, json, os
sys.path.insert(0, '/workspace/assets_v2/_src')
import bpy
from bodies import HUMAN_POSES, CAT_POSES

CARRY = {'spine': (4, 0, 10), 'chest': (0, 0, 6), 'head': (4, 0, -10),
         'upperarm.R': (12, 52, 0), 'forearm.R': (-48, 0, 8), 'hand.R': (8, 0, 6),
         'upperarm.L': (0, -10, 0), 'thigh.R': (0, 0, 8)}
HUMAN_NEW = {k: HUMAN_POSES[k] for k in ('talk', 'celebrate', 'fall', 'run', 'scared') if k in HUMAN_POSES}
ROOT = '/workspace/assets_v2'
PACKS = ['real_characters', 'real_characters2', 'real_animals', 'real_robbers', 'real_zombies']

def is_quad(poses):
    for p in poses.values():
        if isinstance(p, dict) and any(b.startswith('leg.F') or b.startswith('leg.B') for b in p):
            return True
    return False

report = []
for pack in PACKS:
    path = f'{ROOT}/{pack}/{pack}.blend'
    if not os.path.exists(path):
        report.append(f'MISSING {path}'); continue
    bpy.ops.wm.open_mainfile(filepath=path)
    n_arm = 0
    for arm in bpy.data.objects:
        if arm.type != 'ARMATURE' or 'poses' not in arm: continue
        try:
            P = json.loads(arm['poses'])
        except Exception as e:
            report.append(f'{pack}/{arm.name}: bad poses ({e})'); continue
        if is_quad(P) or arm.get('rp_kind') in ('cat', 'dog'):
            # refresh cat/dog dictionary (lie_side + new action poses)
            fresh = json.loads(json.dumps(CAT_POSES))
            # keep any extra keys the dog added (happy, sit root loc already baked)
            for k, v in list(P.items()):
                if k not in fresh:
                    fresh[k] = v
            if arm.get('rp_kind') == 'dog' and 'sit' in fresh:
                # preserve existing sit root loc if present
                if isinstance(P.get('sit'), dict) and isinstance(P['sit'].get('root'), dict):
                    fresh['sit'] = dict(fresh['sit']); fresh['sit']['root'] = P['sit']['root']
            P = fresh
            kind = 'quad'
        else:
            for k, v in HUMAN_NEW.items():
                P[k] = v
            if 'run' not in P and 'run' in HUMAN_POSES:
                P['run'] = HUMAN_POSES['run']
            if 'carry_duffel' in P:
                P['carry_duffel'] = CARRY
            kind = 'human'
        arm['poses'] = json.dumps(P)
        n_arm += 1
        report.append(f'{pack}/{arm.name} ({kind}) poses={len(P)}')
    bpy.ops.wm.save_mainfile(filepath=path)
    # also update combined? glb won't have custom props used by V.pose the same way — pose() reads from the appended blend armature.
    report.append(f'SAVED {pack} ({n_arm} armatures)')

out = '/tmp/variety_logs/pose_patch.txt'
os.makedirs('/tmp/variety_logs', exist_ok=True)
open(out, 'w').write('\n'.join(report) + '\n')
print('\n'.join(report))
print('POSE_PATCH_DONE')
