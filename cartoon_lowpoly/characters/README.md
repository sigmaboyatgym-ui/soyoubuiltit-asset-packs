# Characters pack (low-poly)

Files: `characters.blend` (source of truth), `characters.glb` (all assets), `glb/<Asset>.glb` (one asset each), `preview_characters.png`.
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

## Assets (6)

| Asset | Type | Notes |
|---|---|---|
| `Brother` | character | hero: red hoodie, messy hair (matches brother_bunker4_3d) |
| `Zombie_A` | character | generic zombie, torn office shirt |
| `Zombie_B` | character | generic zombie, bald, t-shirt |
| `Neighbor_Old` | character | older neighbor, cap, mustache, garden gloves |
| `Neighbor_Woman` | character | civilian, purple jacket, ponytail |
| `Robot` | character | yellow construction robot w/ hard hat; Robot_SteamPuff child mesh = optional steam (hide/show) |

## Conventions
- 1 Blender unit = 1 m. Z up, characters/fronts face **-Y** (Blender front view).
- Every asset is one collection named after the asset. Its top object has its origin at the **base center**
  (exceptions noted, e.g. doors/hatches pivot on the hinge). Rotation/scale are applied; only location differs
  (assets are laid out on a grid in the .blend; `lp_home` holds the grid spot).
- Materials are simple Principled BSDF colors (glTF-safe), flat-shaded low-poly geometry, emission for lights/screens.
- Rebuild from source: `blender -b --factory-startup -P /workspace/assets_lowpoly/_src/characters.py`.

## Append from a script
```python
import sys; sys.path.insert(0, '/workspace/assets_lowpoly')
import lp_assets as LP
obj = LP.append_asset('characters', 'Brother', location=(0, 0, 0), rot_z=0)   # returns the top object
print(LP.list_assets('characters'))
```
Raw bpy, no helper:
```python
with bpy.data.libraries.load('/workspace/assets_lowpoly/characters/characters.blend') as (src, dst):
    dst.collections = ['Brother']
col = dst.collections[0]; bpy.context.scene.collection.children.link(col)
top = [o for o in col.objects if o.parent is None][0]; top.location = (0, 0, 0)
```
Each call appends a fresh copy (names get .001, .002 …). For other engines, use `glb/<Asset>.glb` (asset at origin) or `characters.glb` (whole pack).
