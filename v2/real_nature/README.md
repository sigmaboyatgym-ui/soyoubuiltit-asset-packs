# Realistic low-poly: Nature (v4)

Trees (deciduous, pine, sapling), bush, grass tuft, rocks, pebbles, fallen log, stump, dirt mound, 1 m ground tiles (grass, dirt, sand), water plane, wave foam, beach umbrella and driftwood. Same faceted crunchy PS1 look. Tile the patches for forests, parks and beaches.

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_nature.png)

**17 assets.** Files: `real_nature.blend` (one collection per asset, marked as assets), `real_nature.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Tree | nature | 0.94 x 0.69 x 1.86 | deciduous tree, ~2.0 m canopy, trunk 20 cm. Origin at the base. Scale 1.4 for a large tree. |
| Pine_Tree | nature | 1.10 x 1.10 x 2.39 | pine tree, 2.4 m, needle textures. Origin at the base. |
| Sapling | nature | 0.32 x 0.27 x 0.63 | young tree, 0.65 m. Origin at the base. |
| Bush | nature | 0.52 x 0.45 x 0.37 | leafy bush, 45 cm tall, 50 cm across. Origin at the base. |
| Grass_Tuft | nature | 0.09 x 0.10 x 0.16 | clump of grass, 13 cm. Scatter and rotate for a lawn or field. |
| Rock | nature | 0.38 x 0.28 x 0.23 | mid-size boulder, ~30 cm. Origin at the base. Scale and rotate for variety. |
| Pebbles | nature | 0.16 x 0.12 x 0.05 | cluster of four pebbles, ~12 cm spread. Origin at the base. |
| Fallen_Log | nature | 0.92 x 0.36 x 0.20 | fallen log, 90 cm along X, 18 cm thick, moss patches. Origin at the base. |
| Tree_Stump | nature | 0.35 x 0.28 x 0.30 | tree stump, 30 cm tall, 28 cm across, cut face on top. Origin at the base. |
| Dirt_Mound | nature | 0.55 x 0.45 x 0.24 | dirt mound, 16 cm tall, 60 cm across. Origin at the base. |
| Grass_Patch | set | 1.00 x 1.00 x 0.04 | 1 x 1 m grass ground tile, top at z=0. Tile and rotate for a lawn or park. |
| Dirt_Patch | set | 1.00 x 1.00 x 0.04 | 1 x 1 m dirt ground tile, top at z=0. |
| Sand_Patch | set | 1.00 x 1.00 x 0.04 | 1 x 1 m sand ground tile, top at z=0. Tile for a beach. |
| Water_Plane | set | 1.20 x 1.20 x 0.02 | 1.2 x 1.2 m water surface, slightly transparent-looking blue, top at z=0. Tile for a pond, pool or ocean. |
| Wave_Foam | fx | 1.00 x 0.18 x 0.02 | 1 m strip of sea foam, use on a Water_Plane edge. Origin at the base, length along X. |
| Beach_Umbrella | prop | 1.10 x 1.10 x 1.45 | beach umbrella, 1.45 m, red canopy. Origin at the base of the pole. |
| Driftwood | nature | 0.50 x 0.23 x 0.17 | bleached branch, 50 cm along X. Origin at the base. |

## Usage

```python
tree = V.append_asset('real_nature', 'Tree')
for i in range(4):
    p = V.append_asset('real_nature', 'Grass_Patch'); p.location = (i, 0, 0)
water = V.append_asset('real_nature', 'Water_Plane'); foam = V.append_asset('real_nature', 'Wave_Foam')
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
