# FX Props pack (low-poly)

Files: `fx_props.blend` (source of truth), `fx_props.glb` (all assets), `glb/<Asset>.glb` (one asset each), `preview_fx_props.png`.
- **Cards** (`Smoke_Card_*`, `Dust_Card`, `Fire_Card`, `Rain_Sheet`) are alpha-textured planes facing -Y. The PNGs are in `textures/` and packed in the .blend and glb. Billboard them toward the camera and animate scale and alpha.
- **Low-poly meshes** (`SmokePuff_LowPoly`, `SmokeColumn_LowPoly`, `Dust_Motes`, `Fire_LowPoly`, `Sparks_Burst`, `Rain_Splash_Rings`) work everywhere.
- **Blender-only:** `Sparks_Emitter` and `Rain_Emitter` are particle systems that instance `Spark_Streak` and `Rain_Streak` (these come along automatically when appended). `Fire_LowPoly`'s `Fire_Light`, `Light_Flicker_Bulb`'s `Flicker_Light` and bulb emission, and `Light_Flicker_Fluoro`'s `Fluoro_Light` are animated with F-curve noise or stepped keys over frames 1-240 (cyclic). Lights, particles and animation are not in the glb.
- Particles simulate from frame 1. Render frames in order (or bake) so they show up.

## Assets (15)

| Asset | Type | Notes |
|---|---|---|
| `Smoke_Card_Light` | fx_card | 2x2 m alpha card (faces -Y). Scatter/billboard several, animate scale+alpha |
| `Smoke_Card_Dark` | fx_card | dark smoke card for fires/explosions |
| `Dust_Card` | fx_card | floating dust specks card (glows faintly in light shafts) |
| `Fire_Card` | fx_card | crossed flame cards, emissive |
| `Rain_Sheet` | fx_card | 3x6 m rain streak card; put 2-3 layers in front of camera and scroll down |
| `SmokePuff_LowPoly` | fx | stylized low-poly smoke cluster ~1.2 m |
| `SmokeColumn_LowPoly` | fx | rising smoke column ~3 m |
| `Dust_Motes` | fx | 120 glowing motes in a 2x2x2 m volume |
| `Fire_LowPoly` | fx | campfire: logs + stylized emissive flame cones + flickering point light child |
| `Sparks_Burst` | fx | static spark burst (radial emissive streaks), ~1.2 m wide |
| `Sparks_Emitter` | fx_particles | Blender-only particle spark shower (400 sparks over 240 f). Move/rotate emitter; edit settings.frame_start/end |
| `Rain_Emitter` | fx_particles | Blender-only rain: 12x12 m emitter at 8 m height, prerolled from frame -40 |
| `Rain_Splash_Rings` | fx |  |
| `Light_Flicker_Bulb` | fx_light | hanging bulb + point light w/ noisy energy (frames 1-240) + emissive bulb flicker |
| `Light_Flicker_Fluoro` | fx_light | cold fluorescent fixture + area light with stuttering on/off flicker |

## Conventions
- 1 Blender unit = 1 m. Z up, characters/fronts face **-Y** (Blender front view).
- Every asset is one collection named after the asset. Its top object has its origin at the **base center**
  (exceptions noted, e.g. doors/hatches pivot on the hinge). Rotation/scale are applied; only location differs
  (assets are laid out on a grid in the .blend; `lp_home` holds the grid spot).
- Materials are simple Principled BSDF colors (glTF-safe), flat-shaded low-poly geometry, emission for lights/screens.
- Rebuild from source: `blender -b --factory-startup -P /workspace/assets_lowpoly/_src/fx.py`.

## Append from a script
```python
import sys; sys.path.insert(0, '/workspace/assets_lowpoly')
import lp_assets as LP
obj = LP.append_asset('fx_props', 'Smoke_Card_Light', location=(0, 0, 0), rot_z=0)   # returns the top object
print(LP.list_assets('fx_props'))
```
Raw bpy, no helper:
```python
with bpy.data.libraries.load('/workspace/assets_lowpoly/fx_props/fx_props.blend') as (src, dst):
    dst.collections = ['Smoke_Card_Light']
col = dst.collections[0]; bpy.context.scene.collection.children.link(col)
top = [o for o in col.objects if o.parent is None][0]; top.location = (0, 0, 0)
```
Each call appends a fresh copy (names get .001, .002 …). For other engines, use `glb/<Asset>.glb` (asset at origin) or `fx_props.glb` (whole pack).
