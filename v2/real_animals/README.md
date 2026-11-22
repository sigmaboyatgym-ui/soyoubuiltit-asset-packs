# Realistic low-poly animals (v2)

Rigged Black_Cat, Grey_Cat, Kitten, Pug, Husky (deep chest, curled tail, prick ears, grey/white mask), Squirrel and Raccoon (quadruped rig: cat/dog pose set + walk cycle; squirrel and raccoon add sit_up), a Hamster, a perched scarlet-macaw Parrot (wings, head, tail bones) with a Parrot_Perch, and a Goldfish_Bowl whose goldfish is a separate rigged child ("Goldfish": swim / tail / turn poses).

Style: PS1/early-Sims realistic low-poly: faceted geometry, photo-like textures with Closest (pixel) filtering.

![preview](preview_real_animals.png)

**11 assets.** Files: `real_animals.blend` (one collection per asset, marked as assets), `real_animals.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Black_Cat | animal | 0.16 x 0.61 x 0.38 | sleek long-legged black cat, yellow eyes; poses: stand sit loaf lie lie_side stretch jump groom swipe (+look_*, head_tilt), walk cycle |
| Grey_Cat | animal | 0.18 x 0.64 x 0.38 | plush blue-grey cat (Russian-blue look), green eyes; poses: stand sit loaf lie lie_side stretch jump groom swipe (+look_*, head_tilt), walk cycle |
| Kitten | animal | 0.09 x 0.34 x 0.20 | ginger-and-white kitten (~10 weeks): big head, big blue eyes; poses: stand sit loaf lie lie_side stretch jump groom swipe (+look_*, head_tilt), walk cycle |
| Pug | animal | 0.26 x 0.65 x 0.37 | fawn pug: flat black muzzle, folded ears, curly tail, red collar; dog rig/poses (+happy) |
| Husky | animal | 0.42 x 1.31 x 0.97 | Siberian husky: grey/white coat + face mask, ice-blue eyes, prick ears, curled tail; dog rig/poses (+happy) |
| Hamster | animal | 0.09 x 0.17 x 0.09 | golden Syrian hamster (~11 cm); poses stand sit_up eat sleep look_*; tiny walk |
| Parrot | animal | 0.16 x 0.25 x 0.62 | scarlet macaw, perched (feet at z~0.04: put on Parrot_Perch bar at 1.24 m); poses perch wings_open flap_up flap_down head_tilt bob look_* |
| Goldfish_Bowl | animal | 0.27 x 0.27 x 0.21 | glass bowl (26 cm) with water, gravel, plant and a rigged goldfish child ("Goldfish": poses swim tail_left/right turn_left/right up) |
| Parrot_Perch | prop | 0.48 x 0.40 x 1.26 | brass parrot stand, perch bar top at 1.258 m |
| Squirrel | animal | 0.14 x 0.54 x 0.48 | eastern grey squirrel, big bushy tail; poses stand sit sit_up lie jump look_* (+cat set), walk |
| Raccoon | animal | 0.29 x 1.01 x 0.50 | raccoon: black eye mask, ringed tail, grizzled coat, dark hands; poses stand sit sit_up lie walk look_* (+cat set) |

## Rigs

| Character | Bones | Pose presets | Expressions |
|---|---|---|---|
| Black_Cat | 30 | crouch_swipe, groom, head_tilt, jump, lie, lie_side, loaf, look_down, look_left, look_right, look_up, sit, stand, stretch, swipe | alert, eyes_closed, happy, judging, neutral, sleepy, slow_blink |
| Grey_Cat | 30 | crouch_swipe, groom, head_tilt, jump, lie, lie_side, loaf, look_down, look_left, look_right, look_up, sit, stand, stretch, swipe | alert, eyes_closed, happy, judging, neutral, sleepy, slow_blink |
| Kitten | 30 | crouch_swipe, groom, head_tilt, jump, lie, lie_side, loaf, look_down, look_left, look_right, look_up, sit, stand, stretch, swipe | alert, eyes_closed, happy, judging, neutral, sleepy, slow_blink |
| Pug | 30 | crouch_swipe, groom, happy, head_tilt, jump, lie, lie_side, loaf, look_down, look_left, look_right, look_up, sit, stand, stretch, swipe | alert, eyes_closed, happy, judging, neutral, sleepy, slow_blink |
| Husky | 30 | crouch_swipe, groom, happy, head_tilt, jump, lie, lie_side, loaf, look_down, look_left, look_right, look_up, sit, stand, stretch, swipe | alert, eyes_closed, happy, judging, neutral, sleepy, slow_blink |
| Hamster | 11 | eat, look_left, look_right, look_up, sit_up, sleep, stand | neutral |
| Parrot | 11 | bob, flap_down, flap_up, head_tilt, look_down, look_left, look_right, look_up, perch, wings_open | neutral |
| Squirrel | 30 | crouch_swipe, groom, head_tilt, jump, lie, lie_side, loaf, look_down, look_left, look_right, look_up, sit, sit_up, stand, stretch, swipe | alert, eyes_closed, happy, judging, neutral, sleepy, slow_blink |
| Raccoon | 30 | crouch_swipe, groom, head_tilt, jump, lie, lie_side, loaf, look_down, look_left, look_right, look_up, sit, sit_up, stand, stretch, swipe | alert, eyes_closed, happy, judging, neutral, sleepy, slow_blink |

Use `v2_assets.pose(top, name)`, `set_expression(top, name)`, `gaze(top, target)` and `walk(top)`. Pose presets rotate bones about world axes.

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
