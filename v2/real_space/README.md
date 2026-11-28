# Realistic low-poly: Space (v4)

Earth and Moon globes, a display rocket, a static astronaut figure, a satellite and a backyard telescope. Same faceted crunchy PS1 look. The astronaut is a posed prop, not a rigged character. Scale the planets and rocket up for sky / launch shots.

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_space.png)

**6 assets.** Files: `real_space.blend` (one collection per asset, marked as assets), `real_space.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Planet_Earth | sky | 0.95 x 1.00 x 1.00 | Earth globe, 1 m diameter. Origin at the base. Scale 8-20 and hang it in the sky, or keep at 1 m on a desk for a classroom shot. |
| Planet_Moon | sky | 0.51 x 0.54 x 0.54 | Moon globe, 54 cm diameter (about 0.27x Earth if you use both at these sizes). Origin at the base. Scale to match the shot. |
| Rocket | vehicle | 0.35 x 0.40 x 1.36 | display rocket, 1.4 m tall, nose +Z, fins at the base, a little exhaust at z=0. Origin at the base. Scale 4-10 for a launch; parent to a moving empty. |
| Astronaut | character | 0.87 x 0.42 x 1.26 | static spacesuit figure, 1.8 m, visor faces -Y, not a rigged character (no V.pose). Origin at the base. For a floating shot, rotate and hide the sense of gravity; for a walk-on, stand it on a surface. |
| Satellite | prop | 1.80 x 0.30 x 0.49 | box satellite with two solar panels along X, 1.6 m wide, dish up +Z. Origin at the base of the bus. Hang it in the sky next to Planet_Earth. |
| Telescope | prop | 0.36 x 0.46 x 0.76 | backyard telescope on a mount, 0.75 m, tube pointed up and toward -Y. Origin at the base. Pair with Moon or Planet_Earth in the sky. |

## Usage

```python
earth = V.append_asset('real_space', 'Planet_Earth'); earth.location = (0, 8, 6); earth.scale = (12, 12, 12)
rocket = V.append_asset('real_space', 'Rocket')  # scale 6-10 for a launch, origin at the base
astro = V.append_asset('real_space', 'Astronaut')  # static prop, visor faces -Y
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
