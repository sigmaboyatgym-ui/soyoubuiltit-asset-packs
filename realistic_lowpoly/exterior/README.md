# Exterior pack (realpoly)

Files: `exterior.blend` (source of truth), `exterior.glb`, `glb/<Asset>.glb`, `preview_exterior.png`.

Ground pieces tile on 8 m: Lawn_Tile 8x8 at z=0, Sidewalk 8x1.5 (top 0.02), Street 8 long x 7 wide sunk 0.15 m with curbs.
`Sky_Backdrop` is an emissive curved card: put it at the camera position (it wraps 120 deg around +Y at 40 m).

## Assets (16)

| Asset | Type | Notes |
|---|---|---|
| `House_Suburban` | building | single-story grey-siding ranch house 12x8 m, gable roof (ridge 4.7 m), front (-Y): 2 shuttered windows, red door at x=0.2, garage x=3.4 (ref c) |
| `Lawn_Tile` | ground | 8x8 m grass at z=0 |
| `Sidewalk` | ground | 8x1.5 m concrete sidewalk, top z=0.02 |
| `Driveway` | ground | 3.6x6 m concrete driveway, top z=0.02 |
| `Mulch_Bed` | ground | 3x1.2 m mulch flower bed, top z=0.03 |
| `Street` | ground | 8 m long x 7 m wide asphalt street sunk 0.15 m, with curbs both sides (curb tops z=0.02) |
| `Tree_Maple` | plant | broadleaf tree 6.5 m, faceted leaf crown |
| `Tree_Small` | plant | young street tree 3.6 m |
| `Tree_Pine` | plant | conifer 5.5 m |
| `Bush_Round` | plant | round shrub ~0.9 m |
| `Bush_Row` | plant | row of 3 shrubs, 2.4 m wide (foundation planting) |
| `Hedge` | plant | boxy hedge 2.4x0.6x1 m |
| `Porch_Step` | building | 2-step concrete stoop 1.6 m wide, top z=0.34; back edge (+Y) goes against the house at the door |
| `Mailbox` | prop | curbside mailbox on a wooden post |
| `Fence_Wood` | building | 2.4 m privacy fence panel, 1.8 m tall |
| `Sky_Backdrop` | sky | curved emissive sky card (radius 40 m, 28 m tall) - the camera sits at its centre (origin), looking +Y |

## Conventions
- 1 Blender unit = 1 m, Z up, fronts face **-Y**. Every asset is one collection named after the asset; its top object
  has its origin at the base centre (exceptions are noted: walls/windows/doors share the floor-level wall origin, the door
  leaf pivots on its hinge, the Street origin is curb-top level). Assets are laid out on a grid in the .blend.
- Look: low-poly, flat-shaded facets + realistic 128-512 px procedural textures with **Closest** filtering (crunchy texels),
  matte Principled BSDF (roughness ~0.9, low specular). Textures are packed into the .blend and embedded in the .glb.
- Rebuild: `bash /workspace/assets_realpoly/_src/build_all.sh` (or `blender -b --factory-startup -t 2 -P _src/exterior.py`).

## Append from a script
```python
import sys; sys.path.insert(0, '/workspace/assets_realpoly')
import realpoly_assets as RP
obj = RP.append_asset('exterior', 'House_Suburban', location=(0, 0, 0), rot_z=0)
print(RP.list_assets('exterior'))
```
Other engines: `glb/<Asset>.glb` (asset at origin) or `exterior.glb` (whole pack).
