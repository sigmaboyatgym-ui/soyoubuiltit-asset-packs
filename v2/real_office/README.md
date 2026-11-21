# Realistic low-poly office (v2)

Carpet floor, walls, desk, chair, computer gear, storage and desk props.

Style: PS1/early-Sims realistic low-poly: faceted geometry, photo-like textures with Closest (pixel) filtering.

![preview](preview_real_office.png)

**23 assets.** Files: `real_office.blend` (one collection per asset, marked as assets), `real_office.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Office_Floor | structure | 4.00 x 4.00 x 0.02 | 4 x 4 m carpet floor; top at z=0 |
| Office_Wall | structure | 4.00 x 0.12 x 2.70 | 4 m wall |
| Office_Wall_Window | structure | 4.00 x 0.21 x 2.70 | 4 m wall with 2.8 m ribbon window |
| Office_Desk | furniture | 1.40 x 0.70 x 0.75 | 1.4 x 0.7 m desk, 0.75 m top, drawer pedestal on right |
| Office_Chair | furniture | 0.64 x 0.67 x 1.13 | task chair, seat 0.5 m, 5-star base |
| Laptop | electronics | 0.33 x 0.29 x 0.23 | open laptop 33 cm, emissive desktop screen |
| Laptop_Closed | electronics | 0.33 x 0.23 x 0.03 | closed laptop |
| Monitor | electronics | 0.60 x 0.16 x 0.48 | 27" monitor on stand, video on screen |
| Keyboard | electronics | 0.44 x 0.14 x 0.02 | keyboard |
| Mouse | electronics | 0.06 x 0.11 x 0.02 | mouse |
| Desk_Lamp | electronics | 0.31 x 0.23 x 0.44 | articulated desk lamp (emissive bulb) |
| Coffee_Mug | tableware | 0.12 x 0.08 x 0.10 | white mug with coffee |
| Potted_Plant | decor | 0.75 x 0.77 x 0.75 | 0.9 m potted plant |
| Filing_Cabinet | furniture | 0.47 x 0.63 x 1.32 | 4-drawer filing cabinet 1.32 m |
| Bookshelf | furniture | 0.90 x 0.30 x 1.80 | 0.9 x 1.8 m bookshelf with books |
| Whiteboard | wall | 1.57 x 0.10 x 1.01 | 1.5 m whiteboard with notes + markers (hang base ~0.9 m) |
| Cubicle_Partition | furniture | 1.25 x 0.07 x 1.52 | 1.2 x 1.5 m fabric partition |
| Paper_Stack | prop | 0.23 x 0.31 x 0.02 | stack of A4 paper |
| Desk_Phone | electronics | 0.20 x 0.21 x 0.11 | office desk phone |
| Water_Cooler | appliance | 0.32 x 0.34 x 1.43 | water cooler with bottle 1.43 m |
| Office_Trash_Bin | prop | 0.30 x 0.30 x 0.32 | mesh trash bin |
| Sticky_Notes | prop | 0.08 x 0.08 x 0.01 | sticky note pad |
| Smartphone | electronics | 0.07 x 0.15 x 0.01 | smartphone lying flat |

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
