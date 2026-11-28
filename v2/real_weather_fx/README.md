# Realistic low-poly: Weather and Sky (v4)

Rain curtain, snow flakes, snow drift, lightning, sun, moon, stars, cloud, storm cloud, puddle and icicle. Same faceted crunchy PS1 look. Cards are meant to face the camera; put rain between the camera and the set, and hang lightning under a Storm_Cloud.

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_weather_fx.png)

**11 assets.** Files: `real_weather_fx.blend` (one collection per asset, marked as assets), `real_weather_fx.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Rain_Curtain | fx | 1.00 x 0.02 x 1.60 | 1 x 1.6 m rain streak card (alpha). Place between camera and subject, stack 2-3 at different Y and scale X for a downpour. Origin at the base. |
| Snow_Flakes | fx | 0.90 x 0.51 x 1.20 | cluster of 18 snowflakes in a 0.9 x 0.6 x 1.3 m volume. Duplicate, rotate and offset in Y for a snowfall. Origin at the base of the volume. |
| Snow_Drift | fx | 1.13 x 0.66 x 0.32 | snow bank, 20 cm tall, 1.2 m across. Line these along a curb or porch. Origin at the base. |
| Lightning | fx | 0.35 x 0.02 x 1.40 | 1.4 m lightning bolt card (emissive, alpha). Place in the sky behind a window or over a street, flashlight the scene for one frame. Origin at the base of the bolt. |
| Sun | sky | 0.61 x 0.58 x 0.44 | emissive sun disc, 44 cm (scale up to 3-8 in the sky). Origin at the centre-bottom of the disc. Parent to an empty far from the camera. |
| Moon | sky | 0.36 x 0.34 x 0.40 | moon disc, 40 cm (scale up in the sky). Origin at the base. Darken the sky behind it. |
| Stars | sky | 2.00 x 0.02 x 1.40 | 2.0 x 1.4 m starfield card. Place far behind a night scene, facing the camera. Origin at the base. |
| Cloud | sky | 0.99 x 0.48 x 0.39 | fluffy cloud, ~1 m across. Duplicate and scale, place high in the sky. Origin at the base. |
| Storm_Cloud | sky | 1.09 x 0.60 x 0.38 | dark storm cloud, ~1.2 m across. Hang Lightning underneath. Origin at the base. |
| Puddle | fx | 0.71 x 0.45 x 0.05 | ground puddle, 80 x 50 cm, 1 cm thick. Place on a sidewalk or floor after rain. Origin at the base. |
| Icicle | fx | 0.03 x 0.04 x 0.22 | 22 cm icicle hanging downward from z=0 (origin at the top). Array along a gutter or window frame. |

## Usage

```python
rain = V.append_asset('real_weather_fx', 'Rain_Curtain'); rain.location = (0, -0.4, 0)
bolt = V.append_asset('real_weather_fx', 'Lightning'); bolt.location = (2, 4, 3)
sun = V.append_asset('real_weather_fx', 'Sun'); sun.location = (4, 6, 8); sun.scale = (6, 6, 6)
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
