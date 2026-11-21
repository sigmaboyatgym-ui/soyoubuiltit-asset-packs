# Realistic low-poly kitchen (v2)

Floors, walls, counters, appliances, cookware and countertop props.

Style: PS1/early-Sims realistic low-poly: faceted geometry, photo-like textures with Closest (pixel) filtering.

![preview](preview_real_kitchen.png)

**28 assets.** Files: `real_kitchen.blend` (one collection per asset, marked as assets), `real_kitchen.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Kitchen_Floor | structure | 3.00 x 3.00 x 0.02 | 3x3 m tiled floor; top at z=0 |
| Kitchen_Wall | structure | 3.00 x 0.12 x 2.60 | 3 m wall, subway tile to 1.45 m (backsplash), faces -Y |
| Kitchen_Wall_Window | structure | 3.00 x 0.21 x 2.60 | 3 m wall with 1.2 x 1.05 m window above the counter line |
| Counter_Base | furniture | 0.60 x 0.62 x 0.91 | 0.6 m base cabinet + granite top, 0.91 m high |
| Counter_Base_Wide | furniture | 1.20 x 0.62 x 0.91 | 1.2 m base cabinet + granite top |
| Counter_Sink | furniture | 1.20 x 0.62 x 1.22 | 1.2 m sink counter with basin + gooseneck faucet |
| Upper_Cabinet | furniture | 0.80 x 0.37 x 0.72 | 0.8 m wall cabinet (mount bottom at ~1.45 m) |
| Stove | appliance | 0.76 x 0.70 x 1.06 | 30" range: 4 burners, oven with window, back panel w/ knobs + clock |
| Fridge | appliance | 0.80 x 0.78 x 1.78 | stainless 2-door fridge 0.8 x 0.74 x 1.78 m |
| Microwave | appliance | 0.50 x 0.37 x 0.30 | countertop microwave 0.5 m |
| Kitchen_Table | furniture | 1.20 x 0.80 x 0.76 | 1.2 x 0.8 m table, 0.76 m high |
| Kitchen_Chair | furniture | 0.44 x 0.42 x 0.92 | wood chair, seat 0.47 m (fits Kitchen_Table) |
| Plate | tableware | 0.26 x 0.26 x 0.02 | 26 cm dinner plate |
| Bowl | tableware | 0.16 x 0.16 x 0.06 | 16 cm bowl |
| Mug | tableware | 0.12 x 0.08 x 0.10 | 9.5 cm mug |
| Glass_Cup | tableware | 0.07 x 0.07 x 0.12 | 12 cm drinking glass |
| Frying_Pan | cookware | 0.45 x 0.24 x 0.06 | 24 cm frying pan |
| Pot | cookware | 0.28 x 0.22 x 0.20 | stock pot with lid |
| Kettle | appliance | 0.24 x 0.17 x 0.27 | stovetop kettle |
| Toaster | appliance | 0.28 x 0.16 x 0.18 | 2-slot toaster |
| Cutting_Board | cookware | 0.40 x 0.26 x 0.02 | wood cutting board |
| Fruit_Bowl | food | 0.28 x 0.28 x 0.16 | wood bowl with apples + banana |
| Cereal_Box | food | 0.20 x 0.07 x 0.30 | cereal box with label |
| Milk_Jug | food | 0.15 x 0.15 x 0.31 | 1 gal milk jug |
| Cat_Food_Bowl | pet | 0.16 x 0.16 x 0.05 | steel pet bowl with kibble |
| Trash_Can | appliance | 0.33 x 0.35 x 0.65 | pedal trash can 0.65 m |
| Paper_Towel_Holder | kitchen | 0.14 x 0.14 x 0.31 | paper towel roll on stand |
| Knife_Block | kitchen | 0.12 x 0.21 x 0.31 | knife block |

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
