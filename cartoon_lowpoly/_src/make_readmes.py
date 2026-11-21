import json, os
ROOT = '/workspace/assets_lowpoly'
COMMON = '''
## Conventions
- 1 Blender unit = 1 m. Z up, characters/fronts face **-Y** (Blender front view).
- Every asset is one collection named after the asset. Its top object has its origin at the **base center**
  (exceptions noted, e.g. doors/hatches pivot on the hinge). Rotation/scale are applied; only location differs
  (assets are laid out on a grid in the .blend; `lp_home` holds the grid spot).
- Materials are simple Principled BSDF colors (glTF-safe), flat-shaded low-poly geometry, emission for lights/screens.
- Rebuild from source: `blender -b --factory-startup -P /workspace/assets_lowpoly/_src/{script}.py`.

## Append from a script
```python
import sys; sys.path.insert(0, '/workspace/assets_lowpoly')
import lp_assets as LP
obj = LP.append_asset('{pack}', '{example}', location=(0, 0, 0), rot_z=0)   # returns the top object
print(LP.list_assets('{pack}'))
```
Raw bpy, no helper:
```python
with bpy.data.libraries.load('/workspace/assets_lowpoly/{pack}/{pack}.blend') as (src, dst):
    dst.collections = ['{example}']
col = dst.collections[0]; bpy.context.scene.collection.children.link(col)
top = [o for o in col.objects if o.parent is None][0]; top.location = (0, 0, 0)
```
Each call appends a fresh copy (names get .001, .002 …). For other engines, use `glb/<Asset>.glb` (asset at origin) or `{pack}.glb` (whole pack).
'''
INFO = {
 'characters': ('Characters', 'characters', 'Brother', '''
Matches the look of `/workspace/brother_bunker4_3d` (red hoodie and messy-haired brother, yellow hard-hat robot), rebuilt low-poly.
Each character is an **armature** (the top object). The body is a single mesh parented to it with rigid one-bone weights, so it is easy to pose and exports as a skinned glTF.

**Human bones:** `root hips spine head upperarm.L/R forearm.L/R thigh.L/R shin.L/R`  
**Human shape keys:** `Smile Frown MouthOpen BrowsUp BrowsAngry BrowsWorried Blink Squint LookLeft LookRight`  
**Human presets** (`LP.set_expression(top, name)`): neutral, happy, worried, shock, angry, determined, scared, sleepy, suspicious

**Robot bones:** `root body head hat upperarm.L/R forearm.L/R leg.L/R`  
**Robot shape keys:** `LidsHalf LidsAngry LidsSad Blink PupilsSmall LookLeft LookRight LookUp GrillOpen`  
**Robot presets:** calm, unimpressed, annoyed, angry, surprised, sad, sleepy, thinking  
**Steam puff:** the `Robot_SteamPuff` child mesh follows the head. Use `LP.steam(robot, True/False, frame=…)` to show or hide it.
Story note: Ryan wants the robot calm and not overpowered, with anger building slowly. Save steam for the one earned tantrum.

```python
bro = LP.append_asset('characters', 'Brother', (0, 0, 0))
LP.set_expression(bro, 'worried', frame=1); LP.set_expression(bro, 'shock', frame=12)
LP.set_expression(bro, None, Smile=0.6, LookLeft=1)              # raw keys
LP.pose(bro, {'upperarm.L': (-70, 0, 0), 'head': (10, 0, -15)}, frame=12)
```
Heights: Brother ~1.95 m to the top of the hair; robot ~1.7 m to the top of the hat.
'''),
 'bunker': ('Bunker', 'bunker', 'Bunker_Wall', '''
Modular grid is 2 m. Walls are 2.0 × 0.2 × 2.5 m. Floor tiles are 0.1 m thick, so the walkable top is z = 0.1. Ceiling tiles go at z = 2.5.
`Bunker_Hatch` has its origin on the hinge axis: rotate X by -110° to open it. Emissive props: `Lantern`, `Radio` dial, `Phone` screen, `Hanging_Bulb`, generator panel.
Pair emissive props with a real light (for example a warm point light of about 60 W in the lantern).
'''),
 'apartment': ('Apartment', 'apartment', 'Apt_Wall', '''
Walls are 2.0 × 0.15 × 2.7 m with baseboards. The door opening is 0.9 × 2.1 m and the window opening is 1.2 × 1.2 m at a 0.9 m sill.
`Apt_Door` has its origin on the hinge: rotate Z to open. `Apt_Window_Blinds` drops into the window opening with its base at z = 0.9.
Barricade pieces face -Y; place them flush against a door or window. Candles and the lamp shade are emissive; add small warm point lights for the realistic blackout look.
'''),
 'city': ('City', 'city', 'Street_Straight', '''
Street tiles are 8 × 8 m: a 5 m road plus 1.5 m sidewalks at 0.15 m high, with the road running along Y. Buildings have 8 m footprints (the store is 8 × 6) to fit the street grid, and their fronts face -Y.
Building windows are randomly lit (emissive) for night shots. Cars face -Y, with emissive head and tail lights.
`Hard_Hat` is the brother's hard hat (apartment Part 2 road shot). Crane: stack `Crane_Mast_6m` segments, then put `Crane_Jib` on top and hang `Crane_Hook` from the jib.
'''),
 'fx_props': ('FX Props', 'fx', 'Smoke_Card_Light', '''
- **Cards** (`Smoke_Card_*`, `Dust_Card`, `Fire_Card`, `Rain_Sheet`) are alpha-textured planes facing -Y. The PNGs are in `textures/` and packed in the .blend and glb. Billboard them toward the camera and animate scale and alpha.
- **Low-poly meshes** (`SmokePuff_LowPoly`, `SmokeColumn_LowPoly`, `Dust_Motes`, `Fire_LowPoly`, `Sparks_Burst`, `Rain_Splash_Rings`) work everywhere.
- **Blender-only:** `Sparks_Emitter` and `Rain_Emitter` are particle systems that instance `Spark_Streak` and `Rain_Streak` (these come along automatically when appended). `Fire_LowPoly`'s `Fire_Light`, `Light_Flicker_Bulb`'s `Flicker_Light` and bulb emission, and `Light_Flicker_Fluoro`'s `Fluoro_Light` are animated with F-curve noise or stepped keys over frames 1-240 (cyclic). Lights, particles and animation are not in the glb.
- Particles simulate from frame 1. Render frames in order (or bake) so they show up.
'''),
}
for pack, (title, script, ex, body) in INFO.items():
    assets = json.load(open(f'{ROOT}/{pack}/assets.json'))
    lines = [f'# {title} pack (low-poly)', '', f'Files: `{pack}.blend` (source of truth), `{pack}.glb` (all assets), `glb/<Asset>.glb` (one asset each), `preview_{pack}.png`.', body.strip(), '',
             f'## Assets ({len(assets)})', '', '| Asset | Type | Notes |', '|---|---|---|']
    lines += [f"| `{a['name']}` | {a['category']} | {a['note']} |" for a in assets]
    lines.append(COMMON.replace('{pack}', pack).replace('{example}', ex).replace('{script}', script))
    open(f'{ROOT}/{pack}/README.md', 'w').write('\n'.join(lines))
    print(pack, len(assets))
open(f'{ROOT}/rig/README.md', 'w').write('''# Lighting + vertical camera rig

`lighting_camera_rig.blend` has one collection, `RIG_Lighting_Camera`, plus the world `RIG_World`:

| Object | What it does |
|---|---|
| `RIG_Root` | Move the whole rig |
| `CAM_Target` | Camera and lights aim here (Track To); it is also the DOF focus object |
| `CAM_Dolly` → `CAM_Shake` → `CAM_Vertical` | 30 mm, f/2.8 DOF. The dolly has a slow eased push-in over frames 1-120 (clear its animation for a static shot). The shake empty adds subtle handheld noise (mute its F-curve modifiers to turn it off) |
| `KEY_Warm` | Warm 1.5 m area key from front-left |
| `RIM_Cold` | Strong cold blue spot rim from back-right (the warm/cold contrast) |
| `RIM_Warm_Kicker` | Warm orange back-left kicker |
| `FILL_Cold` | Weak, large cold fill |
| `PRACTICAL_Warm` | Small warm point light, standing in for a lantern or candle; move it onto your practical prop |
| `FOG_Volume` | 14 × 14 × 7 m volume, density 0.035, slightly blue, anisotropy 0.5 (god rays and atmosphere) |
| `RIG_World` | Dark gradient world: deep blue top, warm-black bottom |

Render settings (applied by `lp_assets.vertical_render()`): EEVEE Next, 1080 × 1920, 24 fps, 32 samples, volumetric shadows, AgX Punchy, fog-glow glare and vignette.

```python
import sys; sys.path.insert(0, '/workspace/assets_lowpoly')
import lp_assets as LP
rig = LP.apply_rig(target=(0, 0, 1.2))       # appends rig + world, sets scene camera and render settings
rig['CAM_Dolly'].location = (0.3, -3.5, 1.4)   # reframe
rig['RIM_Cold'].data.energy = 2000
```
`demo_scene.blend` and `preview_rig_demo.png` show the rig with the brother, the robot and bunker pieces, all built only through `lp_assets` (see `_src/rig.py`).
''')
