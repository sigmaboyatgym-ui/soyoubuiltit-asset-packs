# City pack (low-poly)

Files: `city.blend` (source of truth), `city.glb` (all assets), `glb/<Asset>.glb` (one asset each), `preview_city.png`.
Street tiles are 8 × 8 m: a 5 m road plus 1.5 m sidewalks at 0.15 m high, with the road running along Y. Buildings have 8 m footprints (the store is 8 × 6) to fit the street grid, and their fronts face -Y.
Building windows are randomly lit (emissive) for night shots. Cars face -Y, with emissive head and tail lights.
`Hard_Hat` is the brother's hard hat (apartment Part 2 road shot). Crane: stack `Crane_Mast_6m` segments, then put `Crane_Jib` on top and hang `Crane_Hook` from the jib.

## Assets (28)

| Asset | Type | Notes |
|---|---|---|
| `Building_Brick` | building | 8x8x10 m 3-story brick walkup, front -Y |
| `Building_Office` | building | 8x8x22 m glass office tower |
| `Building_Store` | building | 8x6x4.6 m corner store w/ awning + lit window |
| `Building_Apartments` | building | 8x8x13 m apartment block w/ fire escape |
| `Street_Straight` | modular | 8x8 m street tile (road 5 m + 1.5 m sidewalks), road runs along Y |
| `Street_Crossing` | modular | 8x8 m street tile (road 5 m + 1.5 m sidewalks), road runs along Y |
| `Sidewalk_4x4` | modular |  |
| `Grass_8x8` | modular |  |
| `Streetlight` | prop | 5.7 m streetlight, lamp head +X (add spot light at (1.3,0,5.4) pointing down) |
| `Car_Sedan` | vehicle | sedan, front faces -Y, 4.3 m long |
| `Car_Hatch` | vehicle | hatch, front faces -Y, 3.6 m long |
| `Car_Pickup` | vehicle | pickup, front faces -Y, 5.0 m long |
| `Traffic_Cone` | prop | 0.64 m cone |
| `Trash_Bin_Wheelie` | prop |  |
| `Trash_Can_Metal` | prop |  |
| `Tree_Round` | nature |  |
| `Tree_Pine` | nature |  |
| `Bush` | nature |  |
| `Fence_Chainlink` | modular | 2 m chain-link panel (translucent mesh) |
| `Fence_Wood` | modular | 2 m picket fence panel |
| `Hard_Hat` | construction | brother's hard hat (apartment Part 2 road shot) |
| `Crane_Mast_6m` | construction | tower crane mast segment 1.5x1.5x6 m (stackable) |
| `Crane_Jib` | construction | crane jib + cab + counterweight; sits on top of a mast |
| `Crane_Hook` | construction | hook block on cable |
| `Barrier_Jersey` | construction | 2 m concrete jersey barrier |
| `Barricade_Sawhorse` | construction |  |
| `Scaffold_2m` | construction | 2 m scaffold bay with plank deck (stackable) |
| `Traffic_Delineator` | construction |  |

## Conventions
- 1 Blender unit = 1 m. Z up, characters/fronts face **-Y** (Blender front view).
- Every asset is one collection named after the asset. Its top object has its origin at the **base center**
  (exceptions noted, e.g. doors/hatches pivot on the hinge). Rotation/scale are applied; only location differs
  (assets are laid out on a grid in the .blend; `lp_home` holds the grid spot).
- Materials are simple Principled BSDF colors (glTF-safe), flat-shaded low-poly geometry, emission for lights/screens.
- Rebuild from source: `blender -b --factory-startup -P /workspace/assets_lowpoly/_src/city.py`.

## Append from a script
```python
import sys; sys.path.insert(0, '/workspace/assets_lowpoly')
import lp_assets as LP
obj = LP.append_asset('city', 'Street_Straight', location=(0, 0, 0), rot_z=0)   # returns the top object
print(LP.list_assets('city'))
```
Raw bpy, no helper:
```python
with bpy.data.libraries.load('/workspace/assets_lowpoly/city/city.blend') as (src, dst):
    dst.collections = ['Street_Straight']
col = dst.collections[0]; bpy.context.scene.collection.children.link(col)
top = [o for o in col.objects if o.parent is None][0]; top.location = (0, 0, 0)
```
Each call appends a fresh copy (names get .001, .002 …). For other engines, use `glb/<Asset>.glb` (asset at origin) or `city.glb` (whole pack).
