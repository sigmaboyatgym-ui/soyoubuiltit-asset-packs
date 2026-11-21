# Realistic low-poly bathroom (v2)

Tile floor and walls, fixtures, cabinet and bathroom props.

Style: PS1/early-Sims realistic low-poly: faceted geometry, photo-like textures with Closest (pixel) filtering.

![preview](preview_real_bathroom.png)

**18 assets.** Files: `real_bathroom.blend` (one collection per asset, marked as assets), `real_bathroom.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Bath_Floor | structure | 2.40 x 2.40 x 0.02 | 2.4 x 2.4 m slate tile floor; top at z=0 |
| Bath_Wall | structure | 2.40 x 0.10 x 2.50 | 2.4 m wall, white tile to 1.2 m |
| Bath_Wall_Door | structure | 2.40 x 0.12 x 2.50 | wall with 0.85 m door opening |
| Toilet | fixture | 0.42 x 0.63 x 0.79 | toilet, seat 0.4 m |
| Vanity_Sink | fixture | 0.82 x 0.53 x 1.00 | 0.8 m vanity with basin + faucet |
| Mirror_Cabinet | fixture | 0.60 x 0.12 x 0.75 | mirror medicine cabinet (hang bottom ~1.1 m) |
| Bathtub | fixture | 1.60 x 0.75 x 0.76 | 1.6 m tub with water surface |
| Shower_Curtain | fixture | 1.60 x 0.07 x 1.39 | rod + wavy curtain, 1.6 m wide (pairs with Bathtub) |
| Towel_Rack | fixture | 0.62 x 0.07 x 0.42 | towel bar with teal towel (bar at 1.2 m) |
| Toilet_Paper | fixture | 0.14 x 0.11 x 0.11 | toilet paper roll on holder (mount ~0.65 m) |
| Bath_Mat | decor | 0.80 x 0.50 x 0.01 | bath mat |
| Laundry_Basket | decor | 0.44 x 0.43 x 0.51 | laundry basket with clothes |
| Toothbrush_Cup | decor | 0.08 x 0.08 x 0.19 | cup with two toothbrushes |
| Soap_Bottle | decor | 0.08 x 0.08 x 0.19 | pump soap bottle |
| Rubber_Duck | decor | 0.09 x 0.14 x 0.12 | rubber duck |
| Plunger | decor | 0.14 x 0.14 x 0.52 | plunger |
| Bath_Scale | decor | 0.30 x 0.30 x 0.04 | bathroom scale |
| Towel_Shelf | furniture | 0.60 x 0.25 x 0.82 | open shelf with folded towels |

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
