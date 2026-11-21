# Realistic low-poly front porch (v2)

Deck, steps, house front with door opening + hinged red Front_Door, Doorbell_Camera, porch light, door mat, delivery packages, planter, railing, columns, roof, mailbox, lawn, walkway and hedge. `v2_assets.doorbell_cam()` + `doorbell_overlay()` make the fisheye doorbell look.

Style: PS1/early-Sims realistic low-poly: faceted geometry, photo-like textures with Closest (pixel) filtering.

![preview](preview_real_porch.png)

**18 assets.** Files: `real_porch.blend` (one collection per asset, marked as assets), `real_porch.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Porch_Deck | structure | 4.00 x 2.40 x 0.45 | 4 x 2.4 m deck, top z=0.45, front edge y=-1.2 |
| House_Front_Door | structure | 4.40 x 0.25 x 2.90 | 4.4 x 2.9 m house front (siding) with door opening 0.96 x 2.1 m centred at x=0, window right; base z=0 (stand on Porch_Deck top: z=0.45) |
| Front_Door | structure | 0.92 x 0.08 x 2.06 | red panel front door 0.92 x 2.06 m, origin = hinge at x=0 (rotate Z to open; negative opens inward) |
| Doorbell_Camera | electronics | 0.06 x 0.04 x 0.15 | video doorbell 15 cm (lens at z=0.105, faces -Y). Mount at ~1.2 m beside the door; use v2_assets.doorbell_cam() for the fisheye view |
| Porch_Steps | structure | 1.60 x 0.90 x 0.45 | 3 concrete steps 1.6 m wide; top step back edge at y=0 meets deck top z=0.45 (steps go toward -Y) |
| Porch_Light | lighting | 0.12 x 0.16 x 0.21 | wall lantern 22 cm (glowing bulb at local (0,-0.06,0.1); add a point light there). Mount at ~1.9 m |
| Door_Mat | decor | 0.75 x 0.45 x 0.01 | 75 x 45 cm HELLO door mat |
| Package_Large | prop | 0.50 x 0.36 x 0.30 | 50 cm delivery box with SHIP FAST label (label faces -Y) |
| Package_Small | prop | 0.32 x 0.24 x 0.18 | 32 cm delivery box |
| Package_Mailer | prop | 0.35 x 0.26 x 0.04 | padded mailer envelope |
| Porch_Planter | decor | 0.49 x 0.45 x 0.68 | terracotta planter with leafy plant |
| Porch_Railing | structure | 2.00 x 0.08 x 0.95 | 2 m white railing section (0.95 m), along X |
| Porch_Column | structure | 0.24 x 0.24 x 2.50 | 2.5 m square porch column |
| Porch_Roof | structure | 4.50 x 2.70 x 0.16 | porch roof slab 4.4 x 2.6 m (put at z=2.95 above deck top) |
| Mailbox | prop | 0.22 x 0.50 x 1.34 | curbside mailbox on post (1.3 m) |
| Front_Lawn | structure | 6.00 x 4.00 x 0.05 | 6 x 4 m lawn, top z=0 |
| Front_Walkway | structure | 1.20 x 4.00 x 0.03 | 1.2 x 4 m concrete walk, top z=0.005 |
| Hedge_Row | nature | 2.23 x 0.80 x 0.72 | 2 m hedge row (~0.8 m tall) |

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
