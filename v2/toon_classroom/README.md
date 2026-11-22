# Cartoon low-poly classroom (v2)

Floor, walls, chalkboard, desks, chairs, bookshelf and school props (blue/red Paper_Airplane).

Style: Matte flat-shaded cartoon low-poly, same palette and facet style as the v1 `cartoon_lowpoly` packs.

![preview](preview_toon_classroom.png)

**21 assets.** Files: `toon_classroom.blend` (one collection per asset, marked as assets), `toon_classroom.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Class_Floor | structure | 6.00 x 6.00 x 0.04 | 6 x 6 m wood floor; top at z=0 |
| Class_Wall | structure | 6.00 x 0.15 x 3.00 | 6 m wall with green wainscot |
| Class_Wall_Window | structure | 6.00 x 0.25 x 3.00 | 6 m wall with big window |
| Chalkboard | wall | 2.55 x 0.16 x 1.28 | 2.4 x 1.2 m chalkboard with tray, chalk + eraser (hang base ~0.85 m) |
| Teacher_Desk | furniture | 1.40 x 0.70 x 0.78 | 1.4 m teacher desk, top 0.775 m |
| Student_Desk | furniture | 0.65 x 0.48 x 0.72 | 0.65 m student desk with book box, top 0.72 m |
| Student_Chair | furniture | 0.40 x 0.39 x 0.82 | student chair, seat 0.46 m |
| Bookshelf_Low | furniture | 1.24 x 0.35 x 0.92 | 1.2 x 0.92 m low bookshelf with books |
| Globe | prop | 0.36 x 0.31 x 0.44 | 0.43 m desk globe |
| Apple | prop | 0.08 x 0.08 x 0.10 | red apple 8 cm |
| Book_Stack | prop | 0.26 x 0.19 x 0.14 | stack of 4 books |
| Pencil | prop | 0.20 x 0.01 x 0.01 | 19 cm pencil lying along X |
| Pencil_Cup | prop | 0.08 x 0.08 x 0.17 | pencil cup with 4 pencils |
| Wall_Clock | wall | 0.44 x 0.07 x 0.44 | 40 cm wall clock (base at z=0; hang ~2.2 m) |
| Bunting_Banner | wall | 2.40 x 0.01 x 0.28 | 2.4 m triangle bunting |
| Trash_Can | prop | 0.36 x 0.35 x 0.40 | 0.4 m classroom bin |
| Crayon_Box | prop | 0.12 x 0.03 x 0.14 | box of 8 crayons |
| Paper_Airplane | prop | 0.17 x 0.22 x 0.05 | blue paper airplane with red stripes, nose -Y |
| Ruler | prop | 0.30 x 0.03 x 0.01 | 30 cm ruler |
| Backpack | prop | 0.30 x 0.26 x 0.40 | red school backpack 0.4 m |
| Art_Poster | wall | 0.64 x 0.03 x 0.84 | 0.6 x 0.8 m kids drawing poster |

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
