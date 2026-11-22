# Cartoon low-poly characters (v2)

Built with the v1 character builder (same Brother and Robot designs), plus Teacher (visible bun), Kid_Student (child proportions: bigger head, shorter limbs, full back hair) and Shopkeeper. Rigid faceted parts on bones, face shape keys.

Style: Matte flat-shaded cartoon low-poly, same palette and facet style as the v1 `cartoon_lowpoly` packs.

![preview](preview_toon_characters.png)

**5 assets.** Files: `toon_characters.blend` (one collection per asset, marked as assets), `toon_characters.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Brother | character | 0.84 x 0.61 x 1.95 | hero: red hoodie, messy hair (same design as v1 / the balloon + coffee videos) |
| Teacher | character | 0.84 x 0.74 x 2.05 | teacher: teal cardigan, glasses, hair bun |
| Kid_Student | character | 0.59 x 0.58 x 1.40 | kid (~1.34 m): yellow tee, green backpack |
| Shopkeeper | character | 0.84 x 0.61 x 1.91 | shopkeeper: white shirt, blue apron, mustache |
| Robot | character | 1.30 x 0.71 x 1.80 | yellow construction robot with hard hat (v1 design, calm by default); Robot_SteamPuff child = optional steam (hide/show) |

## Rigs

| Character | Bones | Pose presets | Expressions |
|---|---|---|---|
| Brother | 12 | arms_crossed, cheer, facepalm, hands_on_hips, hold_phone, look_down, look_left, look_right, look_up, point, reach, run, scared, shrug, sit, stand, stand_relaxed, walk, wave | angry, bored, confused, determined, disgust, excited, eyes_closed, grin, happy, laugh, neutral, proud, sad, scared, shock, sleepy, smug, suspicious, worried, yell |
| Teacher | 12 | arms_crossed, cheer, facepalm, hands_on_hips, hold_phone, look_down, look_left, look_right, look_up, point, reach, run, scared, shrug, sit, stand, stand_relaxed, walk, wave | angry, bored, confused, determined, disgust, excited, eyes_closed, grin, happy, laugh, neutral, proud, sad, scared, shock, sleepy, smug, suspicious, worried, yell |
| Kid_Student | 12 | arms_crossed, cheer, facepalm, hands_on_hips, hold_phone, look_down, look_left, look_right, look_up, point, reach, run, scared, shrug, sit, stand, stand_relaxed, walk, wave | angry, bored, confused, determined, disgust, excited, eyes_closed, grin, happy, laugh, neutral, proud, sad, scared, shock, sleepy, smug, suspicious, worried, yell |
| Shopkeeper | 12 | arms_crossed, cheer, facepalm, hands_on_hips, hold_phone, look_down, look_left, look_right, look_up, point, reach, run, scared, shrug, sit, stand, stand_relaxed, walk, wave | angry, bored, confused, determined, disgust, excited, eyes_closed, grin, happy, laugh, neutral, proud, sad, scared, shock, sleepy, smug, suspicious, worried, yell |
| Robot | 10 | arms_crossed, hands_on_hips, look_down, look_left, look_right, look_up, point, shrug, stand, tantrum, think, walk, wave | angry, annoyed, calm, curious, eyes_closed, happy, proud, sad, shock, sleepy, surprised, thinking, unimpressed, worried |

Use `v2_assets.pose(top, name)`, `set_expression(top, name)`, `gaze(top, target)` and `walk(top)`. Pose presets rotate bones about world axes.

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).
