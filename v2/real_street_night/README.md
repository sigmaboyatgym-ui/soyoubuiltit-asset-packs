# Realistic low-poly street at night (v2)

Road segment, sidewalk + curb, streetlight (emissive head), two-storey brick facade with lit windows, parked hatchback with dark matte tinted windows, hydrant, wheelie bins, stop + street sign, bench, litter bin and manhole.

Style: PS1/early-Sims realistic low-poly: faceted geometry, photo-like textures with Closest (pixel) filtering.

![preview](preview_real_street_night.png)

**12 assets.** Files: `real_street_night.blend` (one collection per asset, marked as assets), `real_street_night.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Road_Segment | structure | 8.00 x 7.00 x 0.10 | 8 x 7 m two-lane asphalt road, top z=0, dashed centre line; tile along X |
| Sidewalk_Curb | structure | 8.00 x 2.58 x 0.16 | 8 x 2.4 m sidewalk with curb (top z=0.15), curb edge at y=-1.38 (put at road edge y=+3.5+1.38) |
| Streetlight | lighting | 0.32 x 2.06 x 6.14 | 6.2 m streetlight; glowing head at local (0,-1.65,6.0) facing down (add a spot/point light ~2000 W there). Arm reaches -Y |
| House_Facade_Night | structure | 8.60 x 2.20 x 5.84 | 8 m brick house front, 2 floors: warm-lit + TV-blue windows (emissive), dark windows, door with porch lamp; front y=-0.1 |
| Parked_Car | vehicle | 1.98 x 4.10 x 1.41 | 4 m hatchback, nose -Y, dark matte tinted windows, dim lights; wheels r=0.32 |
| Fire_Hydrant | prop | 0.32 x 0.29 x 0.76 | 0.76 m red fire hydrant |
| Trash_Bin | prop | 0.66 x 0.80 x 1.02 | 1 m wheelie bin, lid hinge at +Y |
| Recycling_Bin | prop | 0.66 x 0.80 x 1.02 | 1 m wheelie bin, lid hinge at +Y |
| Stop_Sign | prop | 0.90 x 0.31 x 2.86 | stop sign + MAPLE ST street sign, 2.9 m |
| Park_Bench | furniture | 1.60 x 0.64 x 0.95 | 1.6 m bench, seat z=0.475, faces -Y |
| Street_Litter_Bin | prop | 0.30 x 0.32 x 0.89 | small street litter bin |
| Manhole_Cover | prop | 0.62 x 0.64 x 0.01 | 64 cm manhole cover |

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
