# Realistic low-poly: Abandoned Mall (v4)

Two-level abandoned shopping mall kit: dirty tile floors, 4.4 m walls, shuttered storefronts (Shoes, Games, Candy, Tech), a broken escalator that climbs 4.4 m, a dry fountain, overturned bench, dead plant, trash and rubble, a broken skylight, hanging ceiling tile, flickering fluorescent (looping 40-frame emit), and graffiti decals (DEAD MALL, RUN, NO EXIT). Assemble a corridor by tiling Mall_Floor, lining Storefront_* on both sides, standing Mall_Column_Tall in the atrium, placing Mall_Upper_Floor at z=4.4 with Mall_Railing on the atrium edge, and dropping Skylight_Broken in the ceiling. Escalator_Broken top landing meets the upper floor at y=7.8, z=4.4.

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_abandoned_mall.png)

**30 assets.** Files: `real_abandoned_mall.blend` (one collection per asset, marked as assets), `real_abandoned_mall.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Mall_Floor | structure | 8.00 x 8.00 x 0.08 | 8 x 8 m dirty mall tile floor, top z=0 |
| Mall_Wall | structure | 8.00 x 0.17 x 4.40 | 8 m dirty stucco wall, 4.4 m (first floor), front -Y |
| Mall_Upper_Floor | structure | 8.00 x 2.20 x 0.20 | 8 x 2.2 m upper walkway slab; place at z=4.4 so the walking surface is at 4.4 m. Top of slab at local z=0 |
| Mall_Railing | structure | 8.00 x 0.05 x 1.02 | 8 m walkway railing 1.0 m tall, front edge at y=0. Place on the -Y edge of Mall_Upper_Floor |
| Mall_Column | structure | 0.55 x 0.55 x 4.40 | 4.4 m square column (first floor), base at z=0 |
| Mall_Column_Tall | structure | 0.55 x 0.55 x 8.60 | 8.6 m atrium column from ground to skylight |
| Storefront_Shoes | structure | 6.00 x 0.19 x 4.40 | 6 m shuttered storefront, SHOE PALACE sign, 4.4 m wall, front -Y |
| Storefront_Games | structure | 6.00 x 0.19 x 4.40 | 6 m shuttered storefront, GAME ZONE sign, 4.4 m wall, front -Y |
| Storefront_Candy | structure | 6.00 x 0.19 x 4.40 | 6 m shuttered storefront, CANDY CO. sign, 4.4 m wall, front -Y |
| Storefront_Tech | structure | 6.00 x 0.19 x 4.40 | 6 m shuttered storefront, TECH HUB sign, 4.4 m wall, front -Y |
| Sign_FoodCourt | decor | 2.40 x 0.06 x 0.95 | hanging FOOD COURT sign; wires top out at z=0.95 |
| Sign_Cinema | decor | 2.00 x 0.06 x 0.95 | hanging CINEMA 6 sign; wires top out at z=0.95 |
| Mall_Directory | decor | 0.95 x 0.13 x 1.75 | standing mall map / directory, 1.75 m |
| Escalator_Broken | structure | 1.44 x 8.80 x 5.56 | broken escalator, 1.25 m wide, rises 4.4 m over 7.8 m toward +Y (top landing at y=7.8, z=4.4). Mid-flight steps missing, one handrail hanging |
| Fountain_Dead | decor | 2.80 x 2.80 x 1.47 | dry courtyard fountain, 2.8 m across, dark scum in the basin, no water |
| Mall_Bench | furniture | 1.60 x 0.42 x 0.91 | 1.6 m wood-slat mall bench, seat z=0.47, front -Y |
| Mall_Bench_Overturned | furniture | 1.60 x 0.91 x 0.42 | same bench lying on its back (grounded at z=0) |
| Dead_Plant | decor | 0.44 x 0.41 x 0.36 | dead potted plant, drooping brown leaves, 18 cm pot |
| Trash_Bag | prop | 0.34 x 0.34 x 0.51 | tied black trash bag, ~50 cm |
| Cardboard_Scatter | prop | 0.53 x 0.59 x 0.28 | open cardboard box on its side |
| Paper_Scatter | prop | 0.59 x 0.50 x 0.01 | loose paper sheets on the floor (~50 cm spread) |
| Debris_Pile | prop | 0.71 x 0.64 x 0.32 | concrete / tile rubble pile, ~60 cm across |
| Ceiling_Tile_Panel | structure | 1.24 x 1.24 x 0.05 | 1.2 m ceiling tile in a metal grid (grid face +Z). Place at ceiling height |
| Ceiling_Tile_Hanging | structure | 1.34 x 1.28 x 0.64 | dislodged ceiling tile hanging on two wires; anchor the wire tops at z=0 |
| Skylight_Broken | structure | 3.32 x 3.20 x 0.94 | 3.2 m square skylight, one pane missing, one hanging. Frame sits in the ceiling (frame centre at z=0, glass below) |
| Flicker_Light | lighting | 1.28 x 0.18 x 0.10 | 1.2 m fluorescent with a baked irregular flicker (loops every 40 frames). Housing sits against the ceiling (tube faces -Z). Add a point/area light and key it if you want the scene to pulse too |
| Graffiti_DeadMall | decor | 2.40 x 0.01 x 1.20 | DEAD MALL spray decal, 2.4 x 1.2 m, faces -Y, origin at the bottom centre. Place 2 mm off a wall |
| Graffiti_Run | decor | 1.40 x 0.01 x 0.70 | RUN spray decal, 1.4 x 0.7 m, faces -Y, origin at the bottom centre |
| Graffiti_NoExit | decor | 1.80 x 0.01 x 0.90 | NO EXIT spray decal, 1.8 x 0.9 m, faces -Y, origin at the bottom centre |
| Mall_Directory_Fallen | decor | 1.00 x 0.41 x 1.03 | knocked-over mall directory, grounded |

## Usage

```python
fl = V.append_asset('real_abandoned_mall', 'Mall_Floor', (0, 0, 0))
V.append_asset('real_abandoned_mall', 'Storefront_Shoes', (0, 4, 0))
V.append_asset('real_abandoned_mall', 'Escalator_Broken', (1.5, -2, 0))
V.append_asset('real_abandoned_mall', 'Mall_Upper_Floor', (0, 3, 4.4))
V.append_asset('real_abandoned_mall', 'Flicker_Light', (0, 0, 4.3))  # emission flicker is already keyed
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
