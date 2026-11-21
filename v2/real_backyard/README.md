# Realistic low-poly backyard (v2)

Lawn, fence, gate, tree, bush, dog house, grill, patio furniture and yard toys.

Style: PS1/early-Sims realistic low-poly: faceted geometry, photo-like textures with Closest (pixel) filtering.

![preview](preview_real_backyard.png)

**22 assets.** Files: `real_backyard.blend` (one collection per asset, marked as assets), `real_backyard.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Lawn | ground | 4.00 x 4.00 x 0.05 | 4 x 4 m lawn patch; top at z=0 |
| Deck_Patio | ground | 3.00 x 2.46 x 0.12 | 3 x 2.4 m wood deck; top at z=0 |
| Fence_Panel | fence | 2.00 x 0.06 x 1.72 | 2.0 m privacy fence panel, 1.8 m tall (snap panels every 2.1 m with Fence_Post between) |
| Fence_Post | fence | 0.12 x 0.12 x 1.99 | 10 cm post, 1.99 m |
| Fence_Gate | fence | 1.30 x 0.10 x 1.72 | 1.0 m gate with brace + latch |
| Dog_House | pet | 1.16 x 0.94 x 1.10 | wooden dog house, door faces -Y (fits Dog_Golden) |
| BBQ_Grill | outdoor | 0.67 x 0.58 x 0.99 | kettle charcoal grill, 0.98 m |
| Patio_Table_Umbrella | outdoor | 2.60 x 2.60 x 2.35 | round patio table (1 m) + 2.6 m umbrella |
| Patio_Chair | outdoor | 0.50 x 0.54 x 0.95 | patio armchair, seat 0.44 m |
| Tree | nature | 3.10 x 2.45 x 4.47 | 4.5 m deciduous tree |
| Bush | nature | 1.12 x 1.22 x 0.92 | ~1.1 m bush |
| Flower_Bed | nature | 1.64 x 0.66 x 0.51 | 1.6 m raised flower bed |
| Hose_Reel | outdoor | 0.40 x 0.51 x 0.56 | garden hose reel |
| Kiddie_Pool | outdoor | 1.64 x 1.64 x 0.30 | 1.6 m inflatable kiddie pool with water |
| Ball | toy | 0.21 x 0.22 x 0.22 | 22 cm play ball |
| Tennis_Ball | toy | 0.06 x 0.07 x 0.07 | tennis ball (dog fetch) |
| Frisbee | toy | 0.27 x 0.27 x 0.01 | frisbee |
| Stepping_Stones | ground | 0.50 x 2.65 x 0.04 | 5 stepping stones along +Y (2.2 m) |
| Garden_Shed | outdoor | 2.20 x 1.80 x 2.50 | 2 x 1.6 m shed, door faces -Y |
| Dog_Water_Bowl | pet | 0.24 x 0.23 x 0.07 | steel water bowl |
| Dog_Food_Bag | pet | 0.30 x 0.20 x 0.42 | dog food bag |
| Lawn_Chair | outdoor | 0.60 x 0.51 x 0.86 | folding striped lawn chair |

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
