# Lighting + vertical camera rig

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
