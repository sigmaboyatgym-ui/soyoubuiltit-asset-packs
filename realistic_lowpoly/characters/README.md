# Characters pack (realpoly)

Files: `characters.blend` (source of truth), `characters.glb`, `glb/<Asset>.glb`, `preview_characters.png`.

Each character is an **armature** (top object) with one skinned body mesh (rigid one-bone weights), so poses export to glTF.

**Cat bones:** `root spine chest neck head leg.FL/FR/BL/BR paw.FL/FR/BL/BR tail1-4`  
**Cat presets:** `stand sit lie lie_side look_left look_right look_up look_down` + `RP.walk(cat, start, cycles)` (24-frame cycle, 0.36 m/cycle) and `RP.walk_pose(cat, phase)` for stills.  
**Human bones:** `root hips spine neck head upperarm/forearm/hand.L/R thigh/shin/foot.L/R`  
**Human presets:** `stand stand_relaxed sit (seat ~0.43 m) lie_back lie_sleep hold_phone point look_*` (lying presets: put the armature at mattress-top height, head toward +Y).  
`RP.pose(top, 'sit')`, `RP.pose(top, 'look_left', add=True)`, `RP.look(top, yaw, pitch)`; raw: `RP.pose(top, {'head': (10, 0, -20)})` (degrees about world axes at rest).
Faces are a front-projected low-res photo-ish texture (no shape keys).

## Assets (5)

| Asset | Type | Notes |
|---|---|---|
| `Cat_Tabby` | character | brown tabby, rig + poses + walk cycle, ~0.42 m tall at ears |
| `Cat_Orange` | character | orange tabby, same rig as Cat_Tabby |
| `Woman` | character | black tank top, beige leggings, black socks, dark ponytail; 1.65 m |
| `Man` | character | red-brown messy hair, dark tank top, navy shorts, barefoot; 1.8 m |
| `POV_Legs` | character | first-person viewer's legs (dark pants, grey socks) lying flat, feet toward -Y, hips at y=+0.53; origin = base centre. Camera ~0.5 m behind the hip end, ~0.5 m up |

## Conventions
- 1 Blender unit = 1 m, Z up, fronts face **-Y**. Every asset is one collection named after the asset; its top object
  has its origin at the base centre (exceptions are noted: walls/windows/doors share the floor-level wall origin, the door
  leaf pivots on its hinge, the Street origin is curb-top level). Assets are laid out on a grid in the .blend.
- Look: low-poly, flat-shaded facets + realistic 128-512 px procedural textures with **Closest** filtering (crunchy texels),
  matte Principled BSDF (roughness ~0.9, low specular). Textures are packed into the .blend and embedded in the .glb.
- Rebuild: `bash /workspace/assets_realpoly/_src/build_all.sh` (or `blender -b --factory-startup -t 2 -P _src/characters.py`).

## Append from a script
```python
import sys; sys.path.insert(0, '/workspace/assets_realpoly')
import realpoly_assets as RP
obj = RP.append_asset('characters', 'Cat_Tabby', location=(0, 0, 0), rot_z=0)
print(RP.list_assets('characters'))
```
Other engines: `glb/<Asset>.glb` (asset at origin) or `characters.glb` (whole pack).
