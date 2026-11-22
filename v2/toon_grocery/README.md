# Cartoon low-poly grocery store (v2)

Floor, wall, shelving, products (SOUP can label, 5-banana bunch), produce, checkout, carts and signs.

Style: Matte flat-shaded cartoon low-poly, same palette and facet style as the v1 `cartoon_lowpoly` packs.

![preview](preview_toon_grocery.png)

**21 assets.** Files: `toon_grocery.blend` (one collection per asset, marked as assets), `toon_grocery.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Store_Floor | structure | 6.00 x 6.00 x 0.04 | 6 x 6 m tiled floor; top at z=0 |
| Store_Wall | structure | 6.00 x 0.15 x 3.20 | 6 m store wall |
| Cereal_Box | product | 0.19 x 0.07 x 0.28 | cereal box 28 cm |
| Milk_Carton | product | 0.10 x 0.10 x 0.26 | milk carton 25 cm |
| Juice_Carton | product | 0.08 x 0.08 x 0.22 | orange juice carton |
| Soup_Can | product | 0.07 x 0.07 x 0.11 | soup can 10.5 cm |
| Bean_Can | product | 0.07 x 0.07 x 0.11 | bean can |
| Chips_Bag | product | 0.20 x 0.07 x 0.27 | chips bag 26 cm |
| Soda_Bottle | product | 0.08 x 0.09 x 0.29 | soda bottle 30 cm |
| Watermelon | product | 0.26 x 0.26 x 0.20 | watermelon 26 cm |
| Banana_Bunch | product | 0.18 x 0.20 x 0.09 | bunch of 5 bananas, 18 cm |
| Orange | product | 0.08 x 0.08 x 0.08 | orange 8 cm |
| Shelf_Unit | furniture | 1.24 x 0.46 x 2.00 | 1.2 x 0.45 x 2 m gondola shelf (empty, 4 levels at z 0.09/0.51/0.93/1.35) |
| Shelf_Stocked | furniture | 1.24 x 0.46 x 2.00 | same shelf fully stocked (cereal, cans, milk, chips) |
| Produce_Stand | furniture | 1.40 x 0.83 x 0.92 | 1.4 m produce crate stand with red + green apples |
| Checkout_Counter | furniture | 1.84 x 0.64 x 1.28 | 1.8 m checkout counter with conveyor + register |
| Shopping_Cart | prop | 0.56 x 0.95 x 1.04 | shopping cart 1.05 m, handle at +Y |
| Shopping_Basket | prop | 0.43 x 0.31 x 0.36 | hand basket 42 cm |
| Freezer_Chest | furniture | 1.60 x 0.81 x 0.87 | 1.6 m ice-cream freezer with glass lid |
| Sale_Sign | sign | 0.50 x 0.02 x 0.25 | 50 cm SALE sign |
| Market_Sign | sign | 2.40 x 0.06 x 0.60 | 2.4 m MARKET sign |

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
