# Realistic low-poly: Apocalypse Extras (v4)

Two survivors and a soldier (rigged, all human poses plus run / crouch / aiming), plus a wood barricade, burning car, tent, gas mask, ammo crate, campfire, sleeping bag and a road barrier. Same faceted crunchy PS1 look. Pair with real_zombies, real_weapons_props, real_abandoned_mall, real_abandoned_shops, real_bunker and real_fx. Survivor faces are the same actors as Marcus, Tasha and Police_Officer in collapse outfits.

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_apocalypse_extras.png)

**11 assets.** Files: `real_apocalypse_extras.blend` (one collection per asset, marked as assets), `real_apocalypse_extras.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Survivor_Man | character | 0.63 x 0.39 x 1.85 | 1.82 m, heavyset survivor; dirty grey hoodie, dark jeans, work boots, beanie, short beard. Same face as Marcus in a collapse outfit. All human poses plus run, crouch_sneak, aiming, carry_duffel. |
| Survivor_Woman | character | 0.48 x 0.34 x 1.81 | 1.74 m, athletic survivor; worn olive jacket, black jeans, boots, hood up. Same face as Tasha in a collapse outfit. All human poses plus run and crouch_sneak. |
| Soldier | character | 0.58 x 0.35 x 1.84 | 1.80 m; olive fatigues, cargo pants, combat boots, helmet. Same face as Police_Officer in military gear. All human poses plus run, crouch_sneak and aiming. |
| Barricade | set | 1.60 x 0.99 x 1.20 | wood plank barricade, 1.6 m wide, 1.2 m tall, a pallet leaning on the +Y side. Origin at the base, faces -Y. Line these across a mall corridor or a street. |
| Burning_Car | vehicle | 2.02 x 3.30 x 1.83 | burned sedan on fire, ~4.2 m, nose toward -Y, flames on the hood and cabin. Origin at the base (wheel contact). Drop extra real_fx Fire or Smoke_Plume on the hood for a bigger blaze. |
| Tent | set | 2.19 x 1.40 x 1.03 | two-person ridge tent, 2.0 x 1.4 m, 1.0 m tall, door flap at the -X end. Origin at the base. |
| Gas_Mask | prop | 0.16 x 0.21 x 0.15 | gas mask, 16 cm, visor and filter face -Y. Origin at the base. Place it on a table, or parent it to a character head and hide the face. |
| Ammo_Crate | prop | 0.84 x 0.50 x 0.46 | olive military crate, 80 x 50 x 40 cm, stencil faces -Y. Origin at the base. Stack or use as a cover prop. |
| Campfire | fx | 0.41 x 0.39 x 0.30 | rock-ring campfire, 40 cm across, flames to ~25 cm. Origin at the base. Add real_fx Fire or Smoke_Plume on top for a bigger fire. |
| Sleeping_Bag | prop | 0.33 x 0.78 x 0.14 | sleeping bag, ~80 cm long along Y, hood at -Y, 12 cm thick. Origin at the base. Park it in the Tent. |
| Road_Barrier | set | 1.40 x 0.45 x 0.89 | striped road barrier, 1.4 m wide, 0.9 m tall. Origin at the base, faces -Y. Line these across a street. |

## Usage

```python
man = V.append_asset('real_apocalypse_extras', 'Survivor_Man'); V.pose(man, 'run')
car = V.append_asset('real_apocalypse_extras', 'Burning_Car')
bar = V.append_asset('real_apocalypse_extras', 'Barricade')
V.append_asset('real_fx', 'Smoke_Plume').location = car.location + Vector((0, -0.6, 1.0))
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
