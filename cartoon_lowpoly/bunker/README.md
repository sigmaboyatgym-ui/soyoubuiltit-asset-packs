# Bunker pack (low-poly)

Files: `bunker.blend` (source of truth), `bunker.glb` (all assets), `glb/<Asset>.glb` (one asset each), `preview_bunker.png`.
Modular grid is 2 m. Walls are 2.0 × 0.2 × 2.5 m. Floor tiles are 0.1 m thick, so the walkable top is z = 0.1. Ceiling tiles go at z = 2.5.
`Bunker_Hatch` has its origin on the hinge axis: rotate X by -110° to open it. Emissive props: `Lantern`, `Radio` dial, `Phone` screen, `Hanging_Bulb`, generator panel.
Pair emissive props with a real light (for example a warm point light of about 60 W in the lantern).

## Assets (27)

| Asset | Type | Notes |
|---|---|---|
| `Bunker_Wall` | modular | 2.0 x 0.2 x 2.5 m wall, centered on X, inner face -Y |
| `Bunker_Wall_Pipes` | modular | 2.0 x 0.2 x 2.5 m wall, centered on X, inner face -Y |
| `Bunker_Wall_Corner` | modular | 0.3 m corner pillar |
| `Bunker_Floor_2x2` | modular | 2x2 m tile, 0.1 thick (top at z=0.1) |
| `Bunker_Ceiling_2x2` | modular | 2x2 m ceiling tile 0.12 thick, place at z=2.5 |
| `Bunker_Ceiling_Hatch` | modular | 2x2 m ceiling tile with 0.8 m hatch opening + collar |
| `Bunker_Hatch` | modular | origin on hinge axis: rotate X to open (-110 deg = open) |
| `Bunker_Ladder` | modular | 2.8 m steel ladder |
| `Bunker_BlastDoor` | modular | 1.2 x 2.1 m blast door, set into wall |
| `Bunker_Bunk` | prop | two-tier bunk bed 0.95 x 2.0 x 1.6 m |
| `Bunker_Cot` | prop | folding cot |
| `Bunker_Shelf` | prop | steel shelving 1.2 x 0.45 x 1.8 m, shelf tops z=0.12/0.62/1.12/1.62 |
| `Can_Red` | prop | food can 10 cm |
| `Can_Blue` | prop |  |
| `Can_Green` | prop |  |
| `Can_Stack` | prop | pyramid of 6 cans |
| `WaterJug` | prop | 5 gal water jug (translucent blue) |
| `WaterJug_Empty` | prop |  |
| `Radio` | prop | emergency radio w/ antenna, glowing dial |
| `Lantern` | prop | camping lantern, emissive glass (add a warm point light ~60 W at z=0.15) |
| `Generator` | prop | portable gas generator |
| `Phone` | prop | smartphone 7.5 x 15.5 cm, upright, emissive screen faces -Y |
| `Crate` | prop | wood supply crate |
| `Shovel` | prop |  |
| `Air_Filter` | prop | wall air filter + crank + pipe |
| `Hanging_Bulb` | prop | bare bulb on cord (hang from ceiling; origin at bulb bottom) |
| `First_Aid_Kit` | prop |  |

## Conventions
- 1 Blender unit = 1 m. Z up, characters/fronts face **-Y** (Blender front view).
- Every asset is one collection named after the asset. Its top object has its origin at the **base center**
  (exceptions noted, e.g. doors/hatches pivot on the hinge). Rotation/scale are applied; only location differs
  (assets are laid out on a grid in the .blend; `lp_home` holds the grid spot).
- Materials are simple Principled BSDF colors (glTF-safe), flat-shaded low-poly geometry, emission for lights/screens.
- Rebuild from source: `blender -b --factory-startup -P /workspace/assets_lowpoly/_src/bunker.py`.

## Append from a script
```python
import sys; sys.path.insert(0, '/workspace/assets_lowpoly')
import lp_assets as LP
obj = LP.append_asset('bunker', 'Bunker_Wall', location=(0, 0, 0), rot_z=0)   # returns the top object
print(LP.list_assets('bunker'))
```
Raw bpy, no helper:
```python
with bpy.data.libraries.load('/workspace/assets_lowpoly/bunker/bunker.blend') as (src, dst):
    dst.collections = ['Bunker_Wall']
col = dst.collections[0]; bpy.context.scene.collection.children.link(col)
top = [o for o in col.objects if o.parent is None][0]; top.location = (0, 0, 0)
```
Each call appends a fresh copy (names get .001, .002 …). For other engines, use `glb/<Asset>.glb` (asset at origin) or `bunker.glb` (whole pack).
