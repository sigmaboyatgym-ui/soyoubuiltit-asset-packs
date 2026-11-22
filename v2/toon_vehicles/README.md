# Cartoon low-poly vehicles (v2)

Car, taxi, van, school bus, bicycle, motorcycle, rocket and launch pad, with dark tinted windows. Wheels are separate child objects (`<Vehicle>_Wheel_FL` etc.) for `spin_wheels()`.

Style: Matte flat-shaded cartoon low-poly, same palette and facet style as the v1 `cartoon_lowpoly` packs.

![preview](preview_toon_vehicles.png)

**8 assets.** Files: `toon_vehicles.blend` (one collection per asset, marked as assets), `toon_vehicles.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Toon_Car | vehicle | 1.84 x 3.82 x 0.97 | 3.8 m red toon hatchback; wheels are child objects (spin local X); nose -Y |
| Toon_Taxi | vehicle | 1.89 x 4.22 x 1.50 | 4.2 m yellow taxi with roof sign + checker stripe |
| Toon_Van | vehicle | 1.99 x 5.11 x 1.79 | 5 m blue van/minibus |
| School_Bus | vehicle | 2.80 x 10.09 x 2.74 | 10 m yellow school bus (front at -Y); SCHOOL BUS side panels; stop sign on left |
| Bicycle | vehicle | 0.72 x 1.75 x 1.01 | 1.8 m green bicycle; wheels separate |
| Motorcycle | vehicle | 0.70 x 2.04 x 1.01 | 2.1 m red motorcycle; wheels separate |
| Rocket | vehicle | 2.17 x 1.89 x 6.67 | 6.7 m toon rocket with porthole + 3 fins + flame (flame base ~z 0) |
| Launch_Pad | structure | 5.85 x 6.00 x 8.40 | 6 m launch pad + 8.4 m gantry tower (rocket sits at origin, z=0.46) |

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
