# Realistic low-poly characters 2 (v2)

Nine more rigged people on the same rig/pose set as real_characters: Teen_Boy, Kid_Girl and Toddler (child proportions), Grandma (bun, glasses, age lines), Delivery_Driver (brown polo + shorts uniform, ball cap, boots, stubble face; pose carry + Parcel_Box prop, attach with v2_assets.hold()), Police_Officer (peaked cap, badge, duty belt), and three varied adults (Marcus, Mei, Tasha).

Style: PS1/early-Sims realistic low-poly: faceted geometry, photo-like textures with Closest (pixel) filtering.

![preview](preview_real_characters2.png)

**10 assets.** Files: `real_characters2.blend` (one collection per asset, marked as assets), `real_characters2.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Teen_Boy | character | 0.43 x 0.27 x 1.65 | 1.62 m (~14 yrs); navy hoodie, grey joggers, blue sneakers, messy dark hair |
| Kid_Girl | character | 0.28 x 0.29 x 1.13 | 1.12 m (~6 yrs, child proportions: big head, short limbs); pink tee, purple leggings, pink sneakers, auburn ponytail |
| Toddler | character | 0.27 x 0.21 x 0.88 | 0.86 m (~2 yrs, ~4 heads tall); yellow tee, light denim shorts, red shoes, curly blond hair |
| Grandma | character | 0.44 x 0.29 x 1.59 | 1.58 m (~75 yrs); lavender cardigan, beige slacks, brown shoes, grey bun, glasses; wrinkles |
| Delivery_Driver | character | 0.61 x 0.36 x 1.81 | 1.78 m; brown uniform polo + shorts with SHIP FAST patch, brown cap, black boots |
| Police_Officer | character | 0.58 x 0.35 x 1.81 | 1.80 m; navy uniform shirt + trousers, peaked cap with gold badge, chest badge, duty belt with pouches + holster |
| Marcus | character | 0.66 x 0.38 x 1.84 | 1.83 m, heavyset; red flannel shirt, jeans, brown shoes, shaved head, full short beard |
| Mei | character | 0.43 x 0.35 x 1.63 | 1.62 m; navy blazer, black trousers, black flats, long black hair in a low ponytail |
| Tasha | character | 0.47 x 0.35 x 1.82 | 1.75 m, athletic; orange tank top, black leggings, black sneakers, natural afro |
| Parcel_Box | prop | 0.30 x 0.24 x 0.22 | 30 cm parcel for the Delivery_Driver: V.pose(drv, "carry"); V.hold(drv, box) puts it between the hands |

## Rigs

| Character | Bones | Pose presets | Expressions |
|---|---|---|---|
| Teen_Boy | 22 | arms_crossed, carry, facepalm, hands_on_hips, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, point, reach, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |
| Kid_Girl | 22 | arms_crossed, carry, facepalm, hands_on_hips, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, point, reach, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |
| Toddler | 22 | arms_crossed, carry, facepalm, hands_on_hips, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, point, reach, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |
| Grandma | 22 | arms_crossed, carry, facepalm, hands_on_hips, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, point, reach, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |
| Delivery_Driver | 22 | arms_crossed, carry, facepalm, hands_on_hips, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, point, reach, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |
| Police_Officer | 22 | arms_crossed, carry, facepalm, hands_on_hips, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, point, reach, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |
| Marcus | 22 | arms_crossed, carry, facepalm, hands_on_hips, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, point, reach, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |
| Mei | 22 | arms_crossed, carry, facepalm, hands_on_hips, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, point, reach, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |
| Tasha | 22 | arms_crossed, carry, facepalm, hands_on_hips, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, point, reach, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |

Use `v2_assets.pose(top, name)`, `set_expression(top, name)`, `gaze(top, target)` and `walk(top)`. Pose presets rotate bones about world axes.

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
