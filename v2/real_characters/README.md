# Realistic low-poly characters (v2)

Rigged cats (tabby, orange, black, calico), a golden retriever, woman, man, kid and two POV-leg rigs. Eye and lid bones drive gaze and blinks; humans have face shape keys. v3 polish: layered shoulder-length hair on the woman, retriever head with real muzzle/stop/flap ears, cat sit + lie_side fixed, sweeping mackerel stripes, new face textures (sockets, creases, painted lips/brows), fewer joint seams.

Style: PS1/early-Sims realistic low-poly: faceted geometry, photo-like textures with Closest (pixel) filtering.

![preview](preview_real_characters.png)

**10 assets.** Files: `real_characters.blend` (one collection per asset, marked as assets), `real_characters.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Cat_Tabby | character | 0.17 x 0.61 x 0.36 | brown mackerel tabby, green eyes; poses: stand sit loaf lie lie_side stretch jump groom swipe (+look_*, head_tilt), walk cycle |
| Cat_Orange | character | 0.18 x 0.65 x 0.39 | orange tabby, amber eyes; poses: stand sit loaf lie lie_side stretch jump groom swipe (+look_*, head_tilt), walk cycle |
| Cat_Black | character | 0.17 x 0.61 x 0.36 | black cat, amber eyes; poses: stand sit loaf lie lie_side stretch jump groom swipe (+look_*, head_tilt), walk cycle |
| Cat_Calico | character | 0.17 x 0.61 x 0.36 | calico (white/orange/black patches); poses: stand sit loaf lie lie_side stretch jump groom swipe (+look_*, head_tilt), walk cycle |
| Dog_Golden | character | 0.49 x 1.66 x 0.95 | golden retriever (broad skull, stop, hanging flap ears, feathered tail) with red collar + tag; cat rig/poses (+happy) |
| Woman | character | 0.46 x 0.30 x 1.68 | 1.66 m; sage sweater, jeans, white sneakers, shoulder-length layered brown hair |
| Man | character | 0.53 x 0.32 x 1.81 | 1.79 m; white tee, dark jeans, black shoes, short dark hair, light stubble |
| Kid | character | 0.31 x 0.22 x 1.24 | 1.22 m (~7 yrs); striped tee, khaki shorts, red sneakers, messy blonde hair, freckles |
| POV_Legs | character | 0.34 x 1.11 x 0.22 | first-person legs in bed: plaid pajama pants + grey socks; legs point -Y; poses flat knees_up crossed one_knee_up feet_wiggle |
| POV_Legs_Bare | character | 0.34 x 1.11 x 0.23 | first-person legs: black sleep shorts, bare legs + feet; same rig as POV_Legs |

## Rigs

| Character | Bones | Pose presets | Expressions |
|---|---|---|---|
| Cat_Tabby | 30 | crouch_swipe, groom, head_tilt, jump, lie, lie_side, loaf, look_down, look_left, look_right, look_up, sit, stand, stretch, swipe | alert, eyes_closed, happy, judging, neutral, sleepy, slow_blink |
| Cat_Orange | 30 | crouch_swipe, groom, head_tilt, jump, lie, lie_side, loaf, look_down, look_left, look_right, look_up, sit, stand, stretch, swipe | alert, eyes_closed, happy, judging, neutral, sleepy, slow_blink |
| Cat_Black | 30 | crouch_swipe, groom, head_tilt, jump, lie, lie_side, loaf, look_down, look_left, look_right, look_up, sit, stand, stretch, swipe | alert, eyes_closed, happy, judging, neutral, sleepy, slow_blink |
| Cat_Calico | 30 | crouch_swipe, groom, head_tilt, jump, lie, lie_side, loaf, look_down, look_left, look_right, look_up, sit, stand, stretch, swipe | alert, eyes_closed, happy, judging, neutral, sleepy, slow_blink |
| Dog_Golden | 30 | crouch_swipe, groom, happy, head_tilt, jump, lie, lie_side, loaf, look_down, look_left, look_right, look_up, sit, stand, stretch, swipe | alert, eyes_closed, happy, judging, neutral, sleepy, slow_blink |
| Woman | 22 | arms_crossed, carry, facepalm, hands_on_hips, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, point, reach, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |
| Man | 22 | arms_crossed, carry, facepalm, hands_on_hips, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, point, reach, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |
| Kid | 22 | arms_crossed, carry, facepalm, hands_on_hips, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, point, reach, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |
| POV_Legs | 8 | crossed, feet_wiggle, flat, knees_up, one_knee_up | - |
| POV_Legs_Bare | 8 | crossed, feet_wiggle, flat, knees_up, one_knee_up | - |

Use `v2_assets.pose(top, name)`, `set_expression(top, name)`, `gaze(top, target)` and `walk(top)`. Pose presets rotate bones about world axes.

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
