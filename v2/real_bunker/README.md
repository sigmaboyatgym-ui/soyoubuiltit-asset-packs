# Realistic low-poly: Bunker (v4)

Concrete bunker room kit: stained floor, 3 m walls, ceiling, a heavy blast door (closed and open), bunk beds, a stocked supply shelf (cans + water jugs), loose cans/jugs/jerrycan, a radio desk, two CRT monitors (status and map), a floor hatch with a ladder down, a diesel generator, a caged light, sandbags, a supply crate, a first-aid box, an evacuation map and a metal chair. All matte, faceted, PS1-textured.

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_bunker.png)

**22 assets.** Files: `real_bunker.blend` (one collection per asset, marked as assets), `real_bunker.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Bunker_Floor | structure | 8.00 x 8.00 x 0.10 | 8 x 8 m stained concrete floor, top z=0 |
| Bunker_Wall | structure | 8.00 x 0.26 x 3.00 | 8 m concrete wall, 3.0 m, 24 cm thick, front -Y |
| Bunker_Ceiling | structure | 8.00 x 8.00 x 0.27 | 8 x 8 m concrete ceiling slab (bottom face at local z=0). Place at z=3.0 |
| Blast_Door | structure | 2.60 x 0.57 x 2.80 | thick blast-door frame 2.6 m, opening 1.6 x 2.3 m, front -Y. Door closed with a wheel lock. |
| Blast_Door_Open | structure | 3.53 x 0.52 x 2.80 | thick blast-door frame 2.6 m, opening 1.6 x 2.3 m, front -Y. Door slid open to the left (standing in the opening). |
| Bunk_Beds | furniture | 2.06 x 0.94 x 1.85 | 2.05 x 0.9 m metal bunk beds, ladder on -X, pillows toward +Y. Upper mattress top z=1.44 |
| Supply_Shelf | furniture | 1.60 x 0.40 x 1.86 | 1.6 m metal shelf: canned beans/rations on the lower shelves, water jugs on the upper. 1.85 m tall |
| Can_Beans | prop | 0.07 x 0.07 x 0.11 | 11 cm baked-beans can, readable label |
| Can_Ration | prop | 0.07 x 0.07 x 0.11 | 11 cm ration can, readable label |
| Water_Jug | prop | 0.19 x 0.18 x 0.37 | blue 8-litre water jug |
| Jerrycan | prop | 0.18 x 0.13 x 0.42 | red 20 L jerrycan, 18 x 12 x 40 cm, handle and pour spout |
| Radio_Desk | furniture | 1.40 x 0.65 x 1.24 | 1.4 m steel desk with a radio set (front -Y), antenna, headset. Desk top z=0.77 |
| CRT_Monitor | prop | 0.42 x 0.36 x 0.49 | green-phosphor CRT (SYS ONLINE), screen faces -Y, 42 cm wide |
| CRT_Map | prop | 0.42 x 0.36 x 0.49 | map CRT (SECTOR 7), screen faces -Y, 42 cm wide |
| Hatch_Ladder | structure | 0.90 x 1.46 x 3.40 | floor hatch 0.9 x 1.15 m (frame top at z=0) with the lid open toward +Y and a 2.4 m ladder going down. Sit the frame in a hole in Bunker_Floor (or leave it on top) |
| Generator | prop | 1.50 x 0.80 x 1.11 | diesel generator 1.1 x 0.7 x 0.9 m, exhaust up, cables on the right, front -Y |
| Caged_Light | lighting | 0.18 x 0.18 x 0.23 | caged bulb, mount plate at the top (z=0.21). Place the plate against the ceiling. Emissive bulb already set; add a point light at the bulb |
| Sandbag_Stack | prop | 1.30 x 0.34 x 0.52 | stack of 8 sandbags, ~1.2 m wide, 0.54 m tall |
| Supply_Crate | prop | 0.72 x 0.54 x 0.40 | 0.7 m wooden supply crate, SUPPLIES stencil, front -Y |
| First_Aid_Box | prop | 0.32 x 0.12 x 0.24 | wall-mounted first-aid box, 32 cm. Hang so the top is at ~1.5 m, front -Y |
| Wall_Map | decor | 0.94 x 0.03 x 0.70 | EVACUATION ROUTES wall map, 0.9 x 0.65 m, origin at the bottom centre, faces -Y |
| Metal_Chair | furniture | 0.40 x 0.43 x 0.87 | simple metal chair, seat z=0.48, faces -Y |

## Usage

```python
V.append_asset('real_bunker', 'Bunker_Floor', (0, 0, 0))
V.append_asset('real_bunker', 'Bunker_Wall', (0, 4, 0))
V.append_asset('real_bunker', 'Blast_Door', (0, 3.88, 0))
V.append_asset('real_bunker', 'Bunker_Ceiling', (0, 0, 3.0))
V.append_asset('real_bunker', 'Caged_Light', (0, 0, 2.79))
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
