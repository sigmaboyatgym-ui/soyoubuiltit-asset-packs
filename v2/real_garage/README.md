# Realistic low-poly garage (v2)

Concrete floor, walls, roll-up door, car, workbench, shelving, boxes and tools.

Style: PS1/early-Sims realistic low-poly: faceted geometry, photo-like textures with Closest (pixel) filtering.

![preview](preview_real_garage.png)

**16 assets.** Files: `real_garage.blend` (one collection per asset, marked as assets), `real_garage.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Garage_Floor | structure | 6.00 x 6.00 x 0.10 | 6 x 6 m concrete slab; top at z=0 |
| Garage_Wall | structure | 6.00 x 0.12 x 2.80 | 6 m painted block wall, 2.8 m |
| Garage_Wall_Door | structure | 6.00 x 0.12 x 2.80 | 6 m wall with 2.5 x 2.2 m sectional garage door (closed) |
| Car_Sedan | vehicle | 2.00 x 4.74 x 1.44 | 4.6 m sedan, nose to -Y, tinted windows, wheels r=0.33 m |
| Car_Interior | vehicle | 1.62 x 1.90 x 1.51 | driver POV cabin: dash, wheel, gauges, screen, seats, pillars, clear windshield. Put the camera at (-0.37, 0.5, 1.15) looking -Y |
| Workbench | furniture | 1.80 x 0.70 x 1.02 | 1.8 m workbench with lower shelf + vise |
| Tool_Pegboard | wall | 1.60 x 0.05 x 0.90 | 1.6 m pegboard with tools (hang base at ~1.0 m) |
| Toolbox | tools | 0.60 x 0.35 x 0.59 | red rolling toolbox / chest |
| Metal_Shelf | furniture | 1.25 x 0.45 x 1.80 | 1.2 m steel shelf with boxes |
| Cardboard_Box | prop | 0.50 x 0.36 x 0.30 | 50 cm moving box |
| Tire_Stack | prop | 0.66 x 0.66 x 0.90 | stack of 4 tires |
| Oil_Jug | prop | 0.18 x 0.08 x 0.29 | motor oil jug |
| Gas_Can | prop | 0.34 x 0.20 x 0.36 | red gas can |
| Ladder | tools | 0.49 x 0.31 x 1.99 | 2 m aluminium ladder (lean against a wall) |
| Lawn_Mower | tools | 0.60 x 1.12 x 0.96 | push mower, handle toward +Y |
| Broom | tools | 0.32 x 0.06 x 1.40 | push broom |

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
