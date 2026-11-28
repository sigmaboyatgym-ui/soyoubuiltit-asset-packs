# Realistic low-poly: School (v4)

Classroom set: floor, wall, student desk and chair, chalkboard, backpack, notebook, pencil, globe, locker, lunch tray, textbook, bulletin board and a teacher desk. Same faceted crunchy PS1 look. Pair with real_characters kids, Teen_Boy, Kid_Girl and a teacher-like adult (Mei or Grandma).

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_school.png)

**14 assets.** Files: `real_school.blend` (one collection per asset, marked as assets), `real_school.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Class_Floor | set | 2.00 x 2.00 x 0.02 | 2 x 2 m classroom floor, top at z=0. |
| Class_Wall | set | 2.40 x 0.08 x 2.60 | 2.4 m wide, 2.6 m classroom wall, faces -Y. |
| School_Desk | furniture | 0.70 x 0.50 x 0.73 | student desk, 70 x 50 cm, top at 0.72 m, faces -Y. Origin at the base. |
| School_Chair | furniture | 0.38 x 0.38 x 0.81 | student chair, seat at 0.44 m, faces -Y. Origin at the base. |
| Chalkboard | set | 1.89 x 0.12 x 1.19 | chalkboard, 1.80 x 1.10 m, tray at 0.62 m, board centre at 1.20 m. Origin at the floor under the board, faces -Y. Put it against Class_Wall. |
| Backpack | prop | 0.28 x 0.25 x 0.41 | school backpack, 38 cm tall, front pocket faces -Y, straps toward +Y (the back). Origin at the base. Hang it on a chair or set it on the floor. |
| Notebook | prop | 0.16 x 0.22 x 0.01 | spiral-less notebook, 16 x 22 cm, cover blue, faces up. Origin at the base. Sit it on School_Desk. |
| Pencil | prop | 0.21 x 0.01 x 0.01 | pencil, 19 cm along X, tip toward -X. Origin at the base. |
| Globe | prop | 0.27 x 0.24 x 0.33 | desktop globe, 22 cm tall, 24 cm diameter. Origin at the base. |
| Locker | furniture | 0.36 x 0.43 x 1.73 | school locker, 0.36 x 0.40 x 1.72 m, door faces -Y. Origin at the base. Duplicate in a row along X. |
| Lunch_Tray | prop | 0.36 x 0.26 x 0.06 | cafeteria lunch tray with a sandwich and an apple, 36 x 26 cm. Origin at the base. |
| Textbook | prop | 0.20 x 0.26 x 0.03 | hardcover textbook, 20 x 26 cm, red cover. Origin at the base. |
| Bulletin_Board | set | 1.06 x 0.04 x 0.76 | cork bulletin board, 1.00 x 0.70 m, centre at 1.20 m. Origin at the floor under the board, faces -Y. |
| Teacher_Desk | furniture | 1.40 x 0.70 x 0.76 | teacher's desk, 1.40 x 0.70 m, top at 0.74 m, front faces -Y. Origin at the base. |

## Usage

```python
desk = V.append_asset('real_school', 'School_Desk')
chair = V.append_asset('real_school', 'School_Chair'); chair.location = desk.location + Vector((0, 0.55, 0))
V.pose(kid, 'sit'); kid.location = chair.location + Vector((0, 0, 0.44))
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
