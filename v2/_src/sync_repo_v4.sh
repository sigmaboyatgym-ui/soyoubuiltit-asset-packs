#!/bin/bash
# Copy selected real_* packs and sources into the public repo clone.
set -euo pipefail
python3 - "$@" << 'PY'
import os, sys, shutil
SRC='/workspace/assets_v2'
DST='/workspace/repo_assets/v2'
os.makedirs(f'{DST}/_src', exist_ok=True)
os.makedirs(f'{DST}/textures', exist_ok=True)
skip_src = {'test_chars.py','test_face.py','test_pose.py'}
n=0
for fn in os.listdir(f'{SRC}/_src'):
    if (fn.endswith('.py') or fn.endswith('.sh')) and fn not in skip_src:
        shutil.copy2(f'{SRC}/_src/{fn}', f'{DST}/_src/{fn}'); n+=1
print('copied src', n)
nt=0
for fn in os.listdir(f'{SRC}/textures'):
    if fn.startswith('v4_') and fn.endswith('.png'):
        shutil.copy2(f'{SRC}/textures/{fn}', f'{DST}/textures/{fn}'); nt+=1
print('copied textures', nt)
shutil.copy2(f'{SRC}/v2_assets.py', f'{DST}/v2_assets.py')
if os.path.exists(f'{SRC}/INDEX.md'):
    shutil.copy2(f'{SRC}/INDEX.md', f'{DST}/INDEX.md')
EXCL_DIRS={'_tiles','_test','_face','_pose','__pycache__'}
MAX=95*1024*1024
def sync_pack(p):
    s=f'{SRC}/{p}'; d=f'{DST}/{p}'
    if not os.path.isdir(s):
        print('missing', p); return
    os.makedirs(d, exist_ok=True)
    for dirpath, dirs, files in os.walk(s):
        dirs[:] = [x for x in dirs if x not in EXCL_DIRS]
        rel=os.path.relpath(dirpath, s)
        dest=d if rel=='.' else os.path.join(d, rel)
        os.makedirs(dest, exist_ok=True)
        for f in files:
            if f.endswith('.blend1') or f.endswith('.pyc'): continue
            sp=os.path.join(dirpath,f)
            if os.path.getsize(sp)>MAX:
                print('skip large', sp); continue
            shutil.copy2(sp, os.path.join(dest,f))
    print('synced', p)
for p in sys.argv[1:]:
    sync_pack(p)
print('DONE')
PY
