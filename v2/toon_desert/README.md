# Cartoon low-poly desert (v2)

Ground, dunes, mesa, arch, canyon wall, rocks, cacti, road, signs and camp props.

Style: Matte flat-shaded cartoon low-poly, same palette and facet style as the v1 `cartoon_lowpoly` packs.

![preview](preview_toon_desert.png)

**18 assets.** Files: `toon_desert.blend` (one collection per asset, marked as assets), `toon_desert.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Desert_Ground | structure | 10.00 x 10.00 x 0.00 | 10 x 10 m flat sand; top at z=0 |
| Sand_Dunes | terrain | 8.00 x 8.00 x 1.08 | 8 x 8 m soft dunes, edges at z=0 (blend with Desert_Ground) |
| Mesa | terrain | 5.82 x 3.94 x 4.50 | 6 x 4 x 4.5 m stepped mesa with red strata |
| Rock_Arch | terrain | 5.00 x 1.44 x 5.58 | 4.9 m wide natural rock arch (~4.7 m tall) |
| Canyon_Wall | terrain | 8.20 x 1.60 x 6.00 | 8 m long, 6 m tall canyon wall section (faces -Y) |
| Boulder_Large | terrain | 2.05 x 1.72 x 1.49 | rounded boulder ~2.2 m wide |
| Boulder_Small | terrain | 0.80 x 0.89 x 0.66 | rounded boulder ~1.0 m wide |
| Cactus_Saguaro | plant | 1.39 x 0.43 x 2.66 | 2.6 m saguaro with 2 arms + flower |
| Cactus_Barrel | plant | 0.60 x 0.60 x 0.61 | 0.55 m barrel cactus with yellow flowers |
| Cactus_Prickly_Pear | plant | 0.58 x 0.10 x 0.99 | 0.9 m prickly pear with pads |
| Tumbleweed | plant | 0.64 x 0.65 x 0.60 | 0.7 m tumbleweed |
| Cow_Skull | prop | 0.77 x 0.43 x 0.34 | cartoon cow skull with horns (0.8 m wide) |
| Desert_Road | structure | 4.00 x 8.00 x 0.04 | 4 m x 8 m two-lane road tile; top at z=0, tiles along Y |
| Road_Sign | sign | 1.06 x 0.12 x 2.53 | 2.5 m diamond warning sign |
| Wooden_Sign | sign | 1.32 x 0.12 x 1.40 | 1.4 m blank wooden sign (add text/decal) |
| Campfire | prop | 0.71 x 0.65 x 0.48 | campfire with emissive flames |
| Tent | prop | 2.00 x 2.01 x 1.30 | 2 m A-frame tent, door at -Y |
| Water_Jug | prop | 0.30 x 0.30 x 0.61 | canteen water jug 0.6 m |

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
