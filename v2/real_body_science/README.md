# Realistic low-poly: Body and Science (v4)

Lungs, stomach, eye and eye cutaway, a schematic cell, virus, bacterium, DNA helix, red blood cell, thermometer and microscope. Same faceted crunchy PS1 look. Pair with real_anatomy (Skull, Brain, Heart, Body_Xray) for body explainers. Organs are roughly life-size; cells and DNA are schematic (scale them to the shot).

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_body_science.png)

**11 assets.** Files: `real_body_science.blend` (one collection per asset, marked as assets), `real_body_science.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Lungs | anatomy | 0.39 x 0.15 x 0.44 | pair of lungs with trachea, ~32 cm tall, ~28 cm across. Origin at the base of the lower lobes, trachea up +Z. Faces -Y. |
| Stomach | anatomy | 0.23 x 0.12 x 0.23 | stomach, ~22 cm, J-shape, cardia up and slightly -X, pylorus toward +X. Origin at the base. |
| Eye | anatomy | 0.05 x 0.05 x 0.05 | eyeball, 24 mm, looks toward -Y. Origin at the base. Scale 8-12 for a hero close-up. |
| Eye_Cutaway | anatomy | 0.05 x 0.05 x 0.05 | eyeball with a cut face toward +X showing iris, pupil and inner humor, 24 mm. Looks toward -Y. Scale 8-12 for a close-up. Origin at the base. |
| Cell | science | 0.11 x 0.10 x 0.09 | animal cell with nucleus and mitochondria, 10 cm (schematic, not to scale). Origin at the base. Scale down for a microscopic field of many cells. |
| Virus | science | 0.08 x 0.08 x 0.10 | spiky virus particle, 10 cm schematic. Origin at the base. Duplicate and tint for a outbreak field. |
| Bacterium | science | 0.17 x 0.06 x 0.04 | rod-shaped bacterium with a flagellum, 12 cm schematic, long axis along X. Origin at the base. |
| DNA | science | 0.07 x 0.07 x 0.25 | DNA double helix, 26 cm tall schematic. Origin at the base, helix up +Z. Scale 2-4 for a hero shot. |
| Blood_Cell | science | 0.08 x 0.08 x 0.02 | red blood cell (biconcave disc), 7 cm schematic. Origin at the base. Scatter many for a bloodstream shot. |
| Thermometer | prop | 0.02 x 0.02 x 0.16 | oral/medical thermometer, 16 cm, bulb at the base, standing up +Z. Rotate 90 for a held shot. Origin at the base. |
| Microscope | prop | 0.16 x 0.20 x 0.36 | student microscope, 36 cm, eyepiece up, stage toward -Y. Origin at the base. Pair with Cell / Virus on the stage (scaled down). |

## Usage

```python
lungs = V.append_asset('real_body_science', 'Lungs')
eye = V.append_asset('real_body_science', 'Eye'); eye.scale = (10, 10, 10)
cell = V.append_asset('real_body_science', 'Cell')  # schematic, not to scale
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
