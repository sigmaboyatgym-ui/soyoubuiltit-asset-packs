# Apartment pack (low-poly)

Files: `apartment.blend` (source of truth), `apartment.glb` (all assets), `glb/<Asset>.glb` (one asset each), `preview_apartment.png`.
Walls are 2.0 × 0.15 × 2.7 m with baseboards. The door opening is 0.9 × 2.1 m and the window opening is 1.2 × 1.2 m at a 0.9 m sill.
`Apt_Door` has its origin on the hinge: rotate Z to open. `Apt_Window_Blinds` drops into the window opening with its base at z = 0.9.
Barricade pieces face -Y; place them flush against a door or window. Candles and the lamp shade are emissive; add small warm point lights for the realistic blackout look.

## Assets (23)

| Asset | Type | Notes |
|---|---|---|
| `Apt_Wall` | modular | 2.0 x 0.15 x 2.7 m wall, centered on X |
| `Apt_Wall_Teal` | modular | 2.0 x 0.15 x 2.7 m wall, centered on X |
| `Apt_Wall_Door` | modular | 2 m wall with 0.9 x 2.1 m door opening (use Apt_Door) |
| `Apt_Wall_Window` | modular | 2 m wall with 1.2 x 1.2 m window opening at 0.9 m (use Apt_Window_Blinds) |
| `Apt_Wall_Corner` | modular | 0.2 m corner post |
| `Apt_Floor_2x2` | modular | 2x2 m wood plank tile 0.1 thick |
| `Apt_Ceiling_2x2` | modular |  |
| `Apt_Door` | modular | origin on hinge edge, rotate Z to open |
| `Apt_Window_Blinds` | modular | 1.2 x 1.2 m window w/ half-drawn blinds; place in wall opening (base at 0.9 m) |
| `Couch` | prop | 3-seat couch 2.0 m |
| `Fridge` | prop | fridge 0.75 x 0.7 x 1.8 m, front -Y |
| `Table` | prop | kitchen table 1.2 x 0.8 x 0.75 m |
| `Chair` | prop |  |
| `TV` | prop | 42in flat TV on stand |
| `Barricade_Boards` | prop | nailed-board barricade 1.3 m wide; place against door/window (faces -Y) |
| `Barricade_X` | prop | X-boards for windows |
| `Board_Single` | prop | single plywood board 1.3 m |
| `Flashlight` | prop | upright flashlight, lens emissive at top (+Z); pair with a spot light |
| `Candle` | prop | lit candle (emissive flame; add warm point light ~10 W) |
| `Candle_Cluster` | prop |  |
| `Box_Cardboard` | prop |  |
| `Floor_Lamp` | prop | floor lamp with glowing shade |
| `Mattress` | prop | floor mattress (can stand on edge as barricade) |

## Conventions
- 1 Blender unit = 1 m. Z up, characters/fronts face **-Y** (Blender front view).
- Every asset is one collection named after the asset. Its top object has its origin at the **base center**
  (exceptions noted, e.g. doors/hatches pivot on the hinge). Rotation/scale are applied; only location differs
  (assets are laid out on a grid in the .blend; `lp_home` holds the grid spot).
- Materials are simple Principled BSDF colors (glTF-safe), flat-shaded low-poly geometry, emission for lights/screens.
- Rebuild from source: `blender -b --factory-startup -P /workspace/assets_lowpoly/_src/apartment.py`.

## Append from a script
```python
import sys; sys.path.insert(0, '/workspace/assets_lowpoly')
import lp_assets as LP
obj = LP.append_asset('apartment', 'Apt_Wall', location=(0, 0, 0), rot_z=0)   # returns the top object
print(LP.list_assets('apartment'))
```
Raw bpy, no helper:
```python
with bpy.data.libraries.load('/workspace/assets_lowpoly/apartment/apartment.blend') as (src, dst):
    dst.collections = ['Apt_Wall']
col = dst.collections[0]; bpy.context.scene.collection.children.link(col)
top = [o for o in col.objects if o.parent is None][0]; top.location = (0, 0, 0)
```
Each call appends a fresh copy (names get .001, .002 …). For other engines, use `glb/<Asset>.glb` (asset at origin) or `apartment.glb` (whole pack).
