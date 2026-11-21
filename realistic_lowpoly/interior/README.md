# Interior pack (realpoly)

Files: `interior.blend` (source of truth), `interior.glb`, `glb/<Asset>.glb`, `preview_interior.png`.

Floors are 4x4 m planes at z=0. Walls are 4 x 2.7 x 0.1 m with a white baseboard on the front (-Y) face; the window walls have a
1.2x1.2 m hole (sill 0.9 m) that `Window_Curtains`/`Window_Plain` fill, and `Wall_Purple_Door` has a 0.9x2.05 m hole for
`Door_Wood`/`Door_Wood_Open` - append the wall and its window/door at the same location and rotation.
Open the door: `door.children[0].rotation_euler.z = math.radians(70)`. Window glass is see-through (alpha-blended).

## Assets (22)

| Asset | Type | Notes |
|---|---|---|
| `Floor_Wood_Light` | floor | 4x4 m light oak planks (ref e) |
| `Floor_Wood_Dark` | floor | 4x4 m dark wood planks (ref b dark floor) |
| `Floor_Grey` | floor | 4x4 m grey concrete/vinyl (ref a) |
| `Floor_Carpet` | floor | 4x4 m beige carpet |
| `Wall_Purple` | wall | purple stucco (refs d, e). 4 m x 2.7 m x 0.1 m, front face at y=-0.05 |
| `Wall_Purple_Window` | wall | purple stucco, 1.2x1.2 window hole (sill 0.9 m) for Window_Curtains. 4 m x 2.7 m x 0.1 m, front face at y=-0.05 |
| `Wall_Purple_Door` | wall | purple stucco, 0.9x2.05 door hole for Door_Wood. 4 m x 2.7 m x 0.1 m, front face at y=-0.05 |
| `Wall_Beige` | wall | beige painted wall. 4 m x 2.7 m x 0.1 m, front face at y=-0.05 |
| `Wall_Beige_Window` | wall | beige, 1.2x1.2 window hole for Window_Curtains. 4 m x 2.7 m x 0.1 m, front face at y=-0.05 |
| `Wall_Brick` | wall | red brick wall. 4 m x 2.7 m x 0.1 m, front face at y=-0.05 |
| `Door_Wood` | door | wooden 6-panel door in casing; child Door_Wood_Leaf pivots on hinge (rotation_euler.z, + opens into -Y room). Fits Wall_Purple_Door hole. |
| `Door_Wood_Open` | door | wooden 6-panel door in casing; child Door_Wood_Open_Leaf pivots on hinge (rotation_euler.z, + opens into -Y room). Fits Wall_Purple_Door hole. Opened 70 deg. |
| `Window_Curtains` | window | white window (fits 1.2x1.2 hole, sill 0.9 m) + see-through glass + cream pleated curtains on a rod. Origin at floor level: place at the same spot as the wall. |
| `Window_Plain` | window | white window (fits 1.2x1.2 hole, sill 0.9 m) + see-through glass. Origin at floor level: place at the same spot as the wall. |
| `Bed_Queen_Beige` | furniture | queen bed 1.74x2.17 m, brown wooden headboard at +Y, mattress top z=0.55, beige sheets/duvet (ref d) |
| `Bed_Queen_Tiger` | furniture | queen bed 1.74x2.17 m, brown wooden headboard at +Y, mattress top z=0.55, tiger-print blanket (ref e) |
| `Couch_Grey` | furniture | 3-seat grey fabric couch, 2.5 m wide, seat top z=0.515 (ref b) |
| `Table_Coffee` | furniture | wooden coffee table, top z=0.42 |
| `Table_Dining` | furniture | wooden dining table, top z=0.75 |
| `Nightstand` | furniture | dark wood nightstand, top z=0.55 |
| `Kitchen_Counter` | furniture | 2.4 m base cabinets, granite top z=0.94, sink, brick backsplash wall behind (ref a) |
| `Rug_Grey` | floor | 2x1.4 m grey rug, 8 mm thick |

## Conventions
- 1 Blender unit = 1 m, Z up, fronts face **-Y**. Every asset is one collection named after the asset; its top object
  has its origin at the base centre (exceptions are noted: walls/windows/doors share the floor-level wall origin, the door
  leaf pivots on its hinge, the Street origin is curb-top level). Assets are laid out on a grid in the .blend.
- Look: low-poly, flat-shaded facets + realistic 128-512 px procedural textures with **Closest** filtering (crunchy texels),
  matte Principled BSDF (roughness ~0.9, low specular). Textures are packed into the .blend and embedded in the .glb.
- Rebuild: `bash /workspace/assets_realpoly/_src/build_all.sh` (or `blender -b --factory-startup -t 2 -P _src/interior.py`).

## Append from a script
```python
import sys; sys.path.insert(0, '/workspace/assets_realpoly')
import realpoly_assets as RP
obj = RP.append_asset('interior', 'Couch_Grey', location=(0, 0, 0), rot_z=0)
print(RP.list_assets('interior'))
```
Other engines: `glb/<Asset>.glb` (asset at origin) or `interior.glb` (whole pack).
