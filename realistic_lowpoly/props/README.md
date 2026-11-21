# Props pack (realpoly)

Files: `props.blend` (source of truth), `props.glb`, `glb/<Asset>.glb`, `preview_props.png`.
Small props, real-world sizes. Money is a generic made-up banknote (no real currency artwork).

## Assets (15)

| Asset | Type | Notes |
|---|---|---|
| `Cardboard_Box_Open` | prop | 0.55x0.42x0.36 m open box, flaps out; a cat fits inside (floor at z=0.008) (ref a) |
| `Food_Bowl` | prop | blue cat food bowl with kibble, 20 cm |
| `Water_Bowl` | prop | white ceramic water bowl, 20 cm |
| `Notebook_Paper` | prop | red-brown notebook (A4) with a loose lined white sheet on it (ref b) |
| `Money_Pile` | prop | pile of generic banknotes: 3 banded stacks + loose bills, no clipping (ref b) |
| `Money_Stack` | prop | one banded stack of generic banknotes |
| `Phone` | prop | smartphone lying flat, lock screen glows |
| `Table_Lamp` | prop | brass table lamp with glowing fabric shade, 0.53 m |
| `Floor_Lamp` | prop | brass floor lamp with glowing shade, 1.65 m |
| `Cat_Toy_Mouse` | prop | grey felt toy mouse |
| `Cat_Toy_Wand` | prop | feather wand toy lying on the floor |
| `Yarn_Ball` | prop | red yarn ball |
| `Litter_Box` | prop | teal litter tray with litter + scoop |
| `Mug` | prop | white coffee mug |
| `Throw_Pillow` | prop | throw pillow (standing) |

## Conventions
- 1 Blender unit = 1 m, Z up, fronts face **-Y**. Every asset is one collection named after the asset; its top object
  has its origin at the base centre (exceptions are noted: walls/windows/doors share the floor-level wall origin, the door
  leaf pivots on its hinge, the Street origin is curb-top level). Assets are laid out on a grid in the .blend.
- Look: low-poly, flat-shaded facets + realistic 128-512 px procedural textures with **Closest** filtering (crunchy texels),
  matte Principled BSDF (roughness ~0.9, low specular). Textures are packed into the .blend and embedded in the .glb.
- Rebuild: `bash /workspace/assets_realpoly/_src/build_all.sh` (or `blender -b --factory-startup -t 2 -P _src/props.py`).

## Append from a script
```python
import sys; sys.path.insert(0, '/workspace/assets_realpoly')
import realpoly_assets as RP
obj = RP.append_asset('props', 'Cardboard_Box_Open', location=(0, 0, 0), rot_z=0)
print(RP.list_assets('props'))
```
Other engines: `glb/<Asset>.glb` (asset at origin) or `props.glb` (whole pack).
