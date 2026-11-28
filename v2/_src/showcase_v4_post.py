import sys, json, os
sys.path.insert(0, '/workspace/assets_v2'); import v2_assets as V
for scene in sys.argv[1:]:
    J = json.load(open(f'/workspace/assets_v2/showcase/{scene}_post.json')); tmp = J['out'].replace('.png', '_tmp.png')
    V.ps1_upscale(J['raw'], tmp)
    V.caption(tmp, J['out'], J['caption'], y=0.72); os.remove(tmp); print('POST', J['out'])
