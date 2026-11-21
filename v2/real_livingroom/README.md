# Realistic low-poly living room (v2)

Living room v2: couch, armchair, TV (on/off) + media console, coffee table, Persian rug, floor and table lamps, bookshelf, plant, pillows, wall art, walls with window + curtains.

Style: PS1/early-Sims realistic low-poly: faceted geometry, photo-like textures with Closest (pixel) filtering.

![preview](preview_real_livingroom.png)

**18 assets.** Files: `real_livingroom.blend` (one collection per asset, marked as assets), `real_livingroom.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| LR_Floor | structure | 5.00 x 5.00 x 0.05 | 5 x 5 m oak plank floor, top at z=0 |
| LR_Wall | structure | 5.00 x 0.14 x 2.70 | 5 m wall 2.7 m with baseboard; front face y=-0.06 |
| LR_Wall_Window | structure | 5.00 x 0.23 x 2.70 | 5 m wall with 1.6 x 1.3 m window, sill, curtains + rod |
| Couch | furniture | 2.10 x 0.90 x 0.89 | 2.1 m 3-seat fabric couch, seat top z=0.47 (put characters/pets at z=0.47, y between -0.38 and 0.1) |
| Armchair | furniture | 0.90 x 0.85 x 0.88 | tan armchair, seat top z=0.46 |
| TV_Stand | furniture | 1.60 x 0.45 x 0.53 | 1.6 m walnut media console, top z=0.52 |
| TV | electronics | 1.24 x 0.20 x 0.80 | 55" flat TV on its foot (screen on, cartoon), place on TV_Stand top z=0.52 |
| TV_Off | electronics | 1.24 x 0.20 x 0.80 | 55" flat TV, screen off (dark matte) |
| Coffee_Table | furniture | 1.10 x 0.60 x 0.46 | 1.1 m oak coffee table with lower shelf, magazine + remote; top z=0.44 |
| Remote | prop | 0.05 x 0.17 x 0.02 | TV remote |
| Rug_Persian | decor | 2.40 x 1.70 x 0.01 | 2.4 x 1.7 m rug (1.2 cm thick) |
| Floor_Lamp | lighting | 0.40 x 0.40 x 1.65 | 1.65 m brass floor lamp, warm bulb (emissive) at z=1.42; add a point light there for real light |
| Side_Table_Lamp | furniture | 0.45 x 0.45 x 1.01 | side table 0.59 m with a table lamp |
| Bookshelf | furniture | 0.90 x 0.32 x 1.80 | 0.9 x 1.8 m walnut bookshelf filled with books |
| House_Plant | decor | 1.03 x 0.64 x 0.90 | floor plant in terracotta pot (~1 m) |
| Throw_Pillow_Rust | decor | 0.42 x 0.13 x 0.42 | 42 cm throw pillow (stand it on the seat against the back) |
| Throw_Pillow_Blue | decor | 0.42 x 0.13 x 0.42 | 42 cm throw pillow (stand it on the seat against the back) |
| Wall_Art | decor | 0.90 x 0.03 x 0.62 | framed print 90 x 62 cm (hang at ~1.4 m) |

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
