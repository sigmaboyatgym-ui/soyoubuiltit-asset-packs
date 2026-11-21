import json, os
ROOT = '/workspace/assets_realpoly'
COMMON = '''
## Conventions
- 1 Blender unit = 1 m, Z up, fronts face **-Y**. Every asset is one collection named after the asset; its top object
  has its origin at the base centre (exceptions are noted: walls/windows/doors share the floor-level wall origin, the door
  leaf pivots on its hinge, the Street origin is curb-top level). Assets are laid out on a grid in the .blend.
- Look: low-poly, flat-shaded facets + realistic 128-512 px procedural textures with **Closest** filtering (crunchy texels),
  matte Principled BSDF (roughness ~0.9, low specular). Textures are packed into the .blend and embedded in the .glb.
- Rebuild: `bash /workspace/assets_realpoly/_src/build_all.sh` (or `blender -b --factory-startup -t 2 -P _src/{pack}.py`).

## Append from a script
```python
import sys; sys.path.insert(0, '/workspace/assets_realpoly')
import realpoly_assets as RP
obj = RP.append_asset('{pack}', '{example}', location=(0, 0, 0), rot_z=0)
print(RP.list_assets('{pack}'))
```
Other engines: `glb/<Asset>.glb` (asset at origin) or `{pack}.glb` (whole pack).
'''
INFO = {
 'characters': ('Characters', 'Cat_Tabby', '''
Each character is an **armature** (top object) with one skinned body mesh (rigid one-bone weights), so poses export to glTF.

**Cat bones:** `root spine chest neck head leg.FL/FR/BL/BR paw.FL/FR/BL/BR tail1-4`  
**Cat presets:** `stand sit lie lie_side look_left look_right look_up look_down` + `RP.walk(cat, start, cycles)` (24-frame cycle, 0.36 m/cycle) and `RP.walk_pose(cat, phase)` for stills.  
**Human bones:** `root hips spine neck head upperarm/forearm/hand.L/R thigh/shin/foot.L/R`  
**Human presets:** `stand stand_relaxed sit (seat ~0.43 m) lie_back lie_sleep hold_phone point look_*` (lying presets: put the armature at mattress-top height, head toward +Y).  
`RP.pose(top, 'sit')`, `RP.pose(top, 'look_left', add=True)`, `RP.look(top, yaw, pitch)`; raw: `RP.pose(top, {'head': (10, 0, -20)})` (degrees about world axes at rest).
Faces are a front-projected low-res photo-ish texture (no shape keys).
'''),
 'interior': ('Interior', 'Couch_Grey', '''
Floors are 4x4 m planes at z=0. Walls are 4 x 2.7 x 0.1 m with a white baseboard on the front (-Y) face; the window walls have a
1.2x1.2 m hole (sill 0.9 m) that `Window_Curtains`/`Window_Plain` fill, and `Wall_Purple_Door` has a 0.9x2.05 m hole for
`Door_Wood`/`Door_Wood_Open` - append the wall and its window/door at the same location and rotation.
Open the door: `door.children[0].rotation_euler.z = math.radians(70)`. Window glass is see-through (alpha-blended).
'''),
 'props': ('Props', 'Cardboard_Box_Open', 'Small props, real-world sizes. Money is a generic made-up banknote (no real currency artwork).\n'),
 'exterior': ('Exterior', 'House_Suburban', '''
Ground pieces tile on 8 m: Lawn_Tile 8x8 at z=0, Sidewalk 8x1.5 (top 0.02), Street 8 long x 7 wide sunk 0.15 m with curbs.
`Sky_Backdrop` is an emissive curved card: put it at the camera position (it wraps 120 deg around +Y at 40 m).
'''),
}
for pack, (title, ex, body) in INFO.items():
    a = json.load(open(f'{ROOT}/{pack}/assets.json'))
    rows = '\n'.join(f"| `{x['name']}` | {x['category']} | {x['note']} |" for x in a)
    txt = f"# {title} pack (realpoly)\n\nFiles: `{pack}.blend` (source of truth), `{pack}.glb`, `glb/<Asset>.glb`, `preview_{pack}.png`.\n{body}\n## Assets ({len(a)})\n\n| Asset | Type | Notes |\n|---|---|---|\n{rows}\n" + COMMON.replace('{pack}', pack).replace('{example}', ex)
    open(f'{ROOT}/{pack}/README.md', 'w').write(txt)
tot = sum(len(json.load(open(f'{ROOT}/{p}/assets.json'))) for p in INFO)
top = f'''# Realpoly asset packs ("low poly AI" / PS1 cat-video look)

Low-poly geometry with visible facets + realistic, slightly low-res photo-like textures with crunchy (Closest) pixels,
soft flat lighting, matte materials, believable real-world proportions. Built for the PolyShorts / Pixel Reels style cat
videos. **Not** the cartoon flat-colour packs in `/workspace/assets_lowpoly`.

| Pack | Assets | Contents |
|---|---|---|
''' + '\n'.join(f"| `{p}/` | {len(json.load(open(f'{ROOT}/{p}/assets.json')))} | " + ', '.join(x['name'] for x in json.load(open(f'{ROOT}/{p}/assets.json'))) + ' |' for p in INFO) + f'''

**{tot} assets total.** `overview.png` shows everything; each pack has `preview_<pack>.png` and its own README.

## Helper: `realpoly_assets.py`
```python
import sys; sys.path.insert(0, '/workspace/assets_realpoly')
import realpoly_assets as RP
cat = RP.append_asset('characters', 'Cat_Tabby', (0, 0, 0), rot_z=180)
RP.pose(cat, 'sit'); RP.look(cat, yaw=20, pitch=10)       # presets + head turn
RP.walk(cat, start=1, cycles=3)                           # keyframed walk cycle that moves the cat forward
RP.set_pixel_filter('Closest')                            # or 'Linear' to smooth all textures
RP.render_setup(scale=50)                                 # EEVEE, AgX, half-res render ...
RP.ps1_upscale('raw.png', 'frame.png')                    # ... nearest-neighbour upscale to 1080x1920 = PS1 crunch
RP.caption('frame.png', 'frame_cap.png', 'he found the rent money')   # bold yellow, black outline, lower-middle
```
`list_assets(pack)`, `append_asset`, `pose`, `look`, `walk`, `walk_pose`, `set_pixel_filter`, `render_setup`, `ps1_upscale`, `caption`.

## Test scenes (`test_scenes/`, 1080x1920)
- `scene_b_cat_money.png` - tabby on a dark floor by a grey couch with a notebook + paper and a pile of bills (ref b)
- `scene_c_window_house.png` - back of a tabby's head looking out a window at a grey house across the street (ref c)
- `scene_e_pov_bed.png` - POV from bed: legs on a tiger-print blanket, cat walking to an open wooden door, purple walls (ref e)
Each has a `_nocap.png` version and a `.blend`. Rendered at 540x960 and nearest-upscaled (the intended crunchy look).
Rebuild: `blender -b --factory-startup -t 2 -P _src/scenes.py -- b` (or c, e; add `full` for native 1080x1920).

## Textures
`textures/` holds the 76 procedural PNGs (numpy/PIL, `_src/make_tex.py`), all 128-512 px, no third-party images.

## Captions for video
Bold yellow (#FFDD00) Archivo Black, thick black outline, lower-middle (~70% height), 3-4 words per line.
'''
open(f'{ROOT}/README.md', 'w').write(top); print('readmes ok', tot)
