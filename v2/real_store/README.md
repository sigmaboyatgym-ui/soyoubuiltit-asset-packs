# Realistic low-poly convenience store (v2)

Stocked gondola shelves (wall + double island), 3-door drinks cooler, checkout counter, produce crate, polished Banana_Bunch and Soup_Can with a readable label, aisle sign, ceiling panel, cart and basket.

Style: PS1/early-Sims realistic low-poly: faceted geometry, photo-like textures with Closest (pixel) filtering.

![preview](preview_real_store.png)

**14 assets.** Files: `real_store.blend` (one collection per asset, marked as assets), `real_store.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Store_Floor_Tile | structure | 4.00 x 4.00 x 0.05 | 4 x 4 m vinyl tile floor, top z=0 |
| Store_Wall | structure | 4.00 x 0.14 x 3.00 | 4 m white store wall 3 m |
| Aisle_Shelf_Snacks | furniture | 1.20 x 0.50 x 1.80 | 1.2 m wall gondola stocked with chips + cereal, 4 shelves (1.8 m back), front -Y |
| Aisle_Shelf_Cans | furniture | 1.20 x 0.50 x 1.80 | 1.2 m wall gondola stocked with canned goods |
| Aisle_Gondola_Double | furniture | 1.20 x 1.00 x 1.80 | 1.2 m double-sided island gondola (1.0 m deep), both faces stocked |
| Cooler_Doors | furniture | 2.40 x 0.82 x 2.28 | 3-door drinks cooler 2.4 m wide, tinted glass doors, glowing header (front -Y) |
| Checkout_Counter | furniture | 1.70 x 0.70 x 1.37 | 1.6 m checkout counter with register + screen, counter top z=0.99, cashier side +Y |
| Banana_Bunch | food | 0.32 x 0.22 x 0.10 | bunch of 5 bananas (~20 cm), faceted 5-sided fingers, speckled peel |
| Soup_Can | food | 0.07 x 0.07 x 0.10 | 10 cm tomato soup can with readable wrap-around label |
| Produce_Crate | furniture | 0.60 x 0.40 x 0.25 | open wooden produce crate 60 cm (inside floor z=0.04) |
| Aisle_Sign | decor | 1.00 x 0.02 x 0.90 | hanging aisle sign (top of wires at z=0.9; hang from ceiling) |
| Ceiling_Light_Panel | lighting | 0.64 x 1.24 x 0.06 | 60 x 120 cm fluorescent panel (glow face -Z); add an area light |
| Shopping_Cart_Small | prop | 0.52 x 0.57 x 0.96 | small hand cart (basket top z=0.58) |
| Shopping_Basket | prop | 0.40 x 0.28 x 0.37 | red hand basket |

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
