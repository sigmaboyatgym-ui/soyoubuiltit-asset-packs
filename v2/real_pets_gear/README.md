# Realistic low-poly: Pet Gear (v4)

Litter box, scratching post, cat tree, beds, toys (laser, yarn, mouse, box), carrier, leash, dog bowl, cone collar, treats and a vet scale. Same faceted crunchy PS1 look. Built for “why your cat does X” and everyday pet stories, next to real_characters cats and real_animals.

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_pets_gear.png)

**16 assets.** Files: `real_pets_gear.blend` (one collection per asset, marked as assets), `real_pets_gear.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Litter_Box | pet | 0.42 x 0.32 x 0.16 | open litter box, 42 x 32 cm, litter surface at ~5 cm. Origin at the base. |
| Litter_Scoop | pet | 0.08 x 0.30 x 0.02 | litter scoop, 22 cm, scoop faces -Y. Origin at the base. |
| Scratching_Post | pet | 0.28 x 0.28 x 0.69 | sisal scratching post, 70 cm, 28 cm base. Origin at the base. |
| Cat_Tree | pet | 0.55 x 0.45 x 1.02 | two-level cat tree with a hidey-cube and dangly toy, 1.04 m. Origin at the base, front -Y. |
| Cat_Bed | pet | 0.44 x 0.44 x 0.12 | plush round cat bed, 44 cm across, cushion at 3.5 cm. Origin at the base. |
| Laser_Pointer | pet | 0.02 x 0.13 x 0.02 | hand-held laser pointer, 13 cm, beam end toward -Y (yellow lens). Origin at the base. V.attach to hand.R. |
| Yarn_Ball | pet | 0.10 x 0.11 x 0.11 | ball of yarn, 11 cm, with loose strands. Origin at the base. |
| Cat_Box | pet | 0.36 x 0.55 x 0.26 | open cardboard box a cat can sit in, 36 x 30 cm, 22 cm walls, flaps up. Origin at the base, opening up. |
| Toy_Mouse | pet | 0.05 x 0.15 x 0.05 | plush toy mouse, 8 cm, faces -Y, yarn tail. Origin at the base. |
| Cat_Carrier | pet | 0.48 x 0.38 x 0.35 | hard-sided cat carrier, 48 x 32 x 34 cm, door grate faces -Y. Origin at the base. |
| Leash | pet | 0.23 x 0.16 x 0.07 | coiled dog leash with a metal clip, 18 cm coil. Origin at the base. |
| Dog_Bed | pet | 0.70 x 0.50 x 0.13 | bolster dog bed, 70 x 50 cm, mattress at 5 cm. Origin at the base, opening along the long sides. |
| Dog_Bowl | pet | 0.18 x 0.18 x 0.05 | steel dog food bowl with kibble, 18 cm. Origin at the base. Pair with backyard Dog_Water_Bowl. |
| Cone_Collar | pet | 0.34 x 0.36 x 0.24 | vet Elizabethan collar (cone of shame), 22 cm, sits around a pet neck (slide onto the neck, origin at the small end / base). |
| Treat_Bag | pet | 0.10 x 0.04 x 0.14 | standup treat bag, 14 cm, label faces -Y. Origin at the base. |
| Vet_Scale | pet | 0.50 x 0.30 x 0.08 | vet platform scale, 50 x 30 cm, display at the +X,-Y corner. Top at 4 cm. Origin at the base. |

## Usage

```python
box = V.append_asset('real_pets_gear', 'Cat_Box')
V.pose(cat, 'sit'); cat.location = box.location + Vector((0, 0, 0.05))
tree = V.append_asset('real_pets_gear', 'Cat_Tree')  # platforms at 0.61 m and 1.01 m
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
