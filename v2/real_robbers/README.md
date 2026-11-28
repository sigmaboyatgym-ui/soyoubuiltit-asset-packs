# Realistic low-poly: Robbers (v4)

Six rigged people on the v2 human rig: Robber_SkiMask (black ski mask, beanie, gloves), Robber_Hoodie (grey hoodie, bandana, leather gloves), Robber_Stripes (striped shirt, domino mask), Security_Guard (SECURITY cap and patch, duty belt), Police_Officer_F (navy uniform, peaked cap — a second cop, distinct from real_characters2 Police_Officer), and Store_Clerk (red polo, green apron, nametag). Extra poses: run / run_b (V.walk on the three robbers uses this cycle), crouch_sneak, hands_up, aiming, aim_one_hand, carry_duffel, carry_duffel_run, peek, cuffed. Combine with real_weapons_props and V.hold() (two-handed aim, duffel in one hand, cuffs behind the back) or V.attach() to put a prop in a hand.

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_robbers.png)

**6 assets.** Files: `real_robbers.blend` (one collection per asset, marked as assets), `real_robbers.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Robber_SkiMask | character | 0.58 x 0.34 x 1.83 | 1.80 m; black ski mask and beanie, black jacket, dark jeans, gloves, black boots. Poses include run, crouch_sneak, hands_up, aiming, carry_duffel |
| Robber_Hoodie | character | 0.54 x 0.36 x 1.77 | 1.76 m; grey hoodie (hood down), black bandana over the lower face, black jeans, leather gloves, grey sneakers |
| Robber_Stripes | character | 0.52 x 0.31 x 1.76 | 1.74 m; black-and-white striped shirt, olive cargos, domino eye mask, short brown hair, black sneakers |
| Security_Guard | character | 0.58 x 0.36 x 1.85 | 1.82 m; light grey SECURITY shirt, black trousers, black cap with SECURITY logo, duty belt, black boots |
| Police_Officer_F | character | 0.46 x 0.31 x 1.72 | 1.70 m; navy uniform, peaked cap with gold badge, duty belt, auburn hair in a low bun, black boots |
| Store_Clerk | character | 0.48 x 0.30 x 1.75 | 1.72 m; red polo, green apron, HI I'M SAM nametag, short curly dark hair, black sneakers |

## Rigs

| Character | Bones | Pose presets | Expressions |
|---|---|---|---|
| Robber_SkiMask | 22 | aim_one_hand, aiming, arms_crossed, carry, carry_duffel, carry_duffel_run, crouch_sneak, cuffed, facepalm, hands_on_hips, hands_up, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, peek, point, reach, run, run_b, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |
| Robber_Hoodie | 22 | aim_one_hand, aiming, arms_crossed, carry, carry_duffel, carry_duffel_run, crouch_sneak, cuffed, facepalm, hands_on_hips, hands_up, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, peek, point, reach, run, run_b, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |
| Robber_Stripes | 22 | aim_one_hand, aiming, arms_crossed, carry, carry_duffel, carry_duffel_run, crouch_sneak, cuffed, facepalm, hands_on_hips, hands_up, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, peek, point, reach, run, run_b, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |
| Security_Guard | 22 | aim_one_hand, aiming, arms_crossed, carry, carry_duffel, carry_duffel_run, crouch_sneak, cuffed, facepalm, hands_on_hips, hands_up, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, peek, point, reach, run, run_b, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |
| Police_Officer_F | 22 | aim_one_hand, aiming, arms_crossed, carry, carry_duffel, carry_duffel_run, crouch_sneak, cuffed, facepalm, hands_on_hips, hands_up, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, peek, point, reach, run, run_b, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |
| Store_Clerk | 22 | aim_one_hand, aiming, arms_crossed, carry, carry_duffel, carry_duffel_run, crouch_sneak, cuffed, facepalm, hands_on_hips, hands_up, hold_phone, lie_back, lie_sleep, look_down, look_left, look_right, look_up, peek, point, reach, run, run_b, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried |

## Usage

```python
r = V.append_asset('real_robbers', 'Robber_SkiMask', (0, 0, 0)); V.pose(r, 'aiming'); V.set_expression(r, 'determined')
g = V.append_asset('real_weapons_props', 'Pistol'); V.hold(r, g)   # two-handed aim
V.walk(r, start=1, cycles=4)   # run cycle
c = V.append_asset('real_robbers', 'Store_Clerk', (1.2, 0, 0)); V.pose(c, 'hands_up'); V.set_expression(c, 'scared')
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
