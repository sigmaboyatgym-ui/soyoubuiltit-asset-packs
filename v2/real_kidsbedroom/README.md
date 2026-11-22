# Realistic low-poly kid's bedroom (v2)

Kid bed, Kid_Bed_Sleeper + Blanket_Over (lay a character in pose lie_sleep under the blanket), nightstand + lamp, desk + chair, toy chest, blocks, ball, truck, teddy bear, posters, low bookshelf, round play rug, star wallpaper and a night window.

Style: PS1/early-Sims realistic low-poly: faceted geometry, photo-like textures with Closest (pixel) filtering.

![preview](preview_real_kidsbedroom.png)

**22 assets.** Files: `real_kidsbedroom.blend` (one collection per asset, marked as assets), `real_kidsbedroom.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| KB_Floor | structure | 4.00 x 4.00 x 0.05 | 4 x 4 m carpet floor, top z=0 |
| KB_Wall | structure | 4.00 x 0.14 x 2.50 | 4 m painted wall 2.5 m with baseboard |
| KB_Wall_Stars | structure | 4.00 x 0.14 x 2.50 | 4 m star-wallpaper wall |
| KB_Wall_Window_Night | structure | 4.00 x 0.23 x 2.50 | 4 m wall with night window (dark glass, moon glow), blue curtains |
| Kid_Bed | furniture | 1.12 x 2.10 x 1.00 | single bed 1 x 2 m: blanket top z~0.53, pillow at +Y (y~0.76). Lie a cat on it at z=0.53 |
| Kid_Bed_Sleeper | furniture | 1.04 x 2.10 x 1.00 | same bed, no blanket: mattress top z=0.50, flat pillow top z=0.57 at y=+0.78. Lay a character (pose lie_sleep, root at z=0.572) with the head on the pillow, then add Blanket_Over |
| Blanket_Over | decor | 1.06 x 1.40 x 0.32 | rounded blanket 1.06 x 1.36 m, 0.31 m high, sheet fold at +Y. Put it on Kid_Bed_Sleeper at bed (x, y-0.3, 0.47) to cover a sleeping kid from the feet to the shoulders |
| Nightstand | furniture | 0.45 x 0.42 x 0.50 | white nightstand, top z=0.5 |
| Night_Lamp | lighting | 0.23 x 0.24 x 0.34 | kid lamp 0.35 m; warm emissive bulb at z=0.23 (add a point light there) |
| Kid_Desk | furniture | 1.10 x 0.55 x 0.92 | 1.1 m kid desk with drawing paper + pencil cup, top z=0.715 |
| Kid_Chair | furniture | 0.38 x 0.38 x 0.78 | red kid chair, seat z=0.435 |
| Toy_Chest | furniture | 0.82 x 0.48 x 0.44 | blue toy chest 0.8 m, lid top z=0.44 |
| Toy_Blocks | toy | 0.26 x 0.13 x 0.16 | stack of 8 cm toy blocks |
| Toy_Ball | toy | 0.23 x 0.22 x 0.23 | 22 cm play ball |
| Toy_Truck | toy | 0.30 x 0.17 x 0.23 | 30 cm toy truck |
| Teddy_Bear | toy | 0.24 x 0.20 x 0.31 | 30 cm teddy bear (sitting) |
| Poster_Space | decor | 0.45 x 0.01 x 0.60 | 45 x 60 cm poster (hang flat on a wall, back at y=+0.003) |
| Poster_Dino | decor | 0.45 x 0.01 x 0.60 | 45 x 60 cm poster (hang flat on a wall, back at y=+0.003) |
| Poster_Ball | decor | 0.45 x 0.01 x 0.60 | 45 x 60 cm poster (hang flat on a wall, back at y=+0.003) |
| Kid_Bookshelf | furniture | 0.80 x 0.30 x 0.89 | 0.8 m low white bookshelf with picture books |
| Rug_Round | decor | 1.60 x 1.60 x 0.01 | 1.6 m round play rug |
| Night_Light_Globe | lighting | 0.26 x 0.28 x 0.24 | globe night-light, 25 cm |

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
