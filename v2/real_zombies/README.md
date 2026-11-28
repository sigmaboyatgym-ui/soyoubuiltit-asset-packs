# Realistic low-poly: Zombies (v4)

Six rigged zombies on the v2 human rig: Zombie_Office (torn shirt + tie), Zombie_MallCop (MALL SECURITY uniform), Zombie_Teen (red hoodie), Zombie_Construction (hard hat + hi-vis vest), Zombie_Crawler (crawl poses) and Zombie_Shopper. Grey-green mottled skin, dark sunken eyes with pale irises, torn and dirty clothes with ragged hem flaps. TikTok-safe: no wounds, no gore. Extra poses: shamble (walk base), arms_out, lunge, idle_sway / idle_sway_b, grab, fallen; crawler adds crawl_a / crawl_b / crawl_reach. `V.walk(z)` plays the slow shamble (crawler: alternating crawl). Extra expressions: zombie_groan, zombie_snarl, zombie_blank.

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_zombies.png)

**6 assets.** Files: `real_zombies.blend` (one collection per asset, marked as assets), `real_zombies.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Zombie_Office | character | 0.53 x 0.32 x 1.81 | 1.78 m office worker: torn white shirt + loose red tie, grey slacks, black shoes, messy hair |
| Zombie_MallCop | character | 0.60 x 0.38 x 1.85 | 1.82 m mall security guard: torn blue-grey uniform, MALL SECURITY patch, duty belt, cap |
| Zombie_Teen | character | 0.45 x 0.30 x 1.68 | 1.66 m teen: torn red hoodie (hood down), ripped jeans, dirty sneakers |
| Zombie_Construction | character | 0.61 x 0.38 x 1.89 | 1.85 m construction worker: yellow hard hat, torn hi-vis orange vest, work jeans, boots |
| Zombie_Crawler | character | 0.51 x 0.32 x 1.76 | 1.74 m crawler: torn green tee, ripped jeans. Extra poses crawl_a / crawl_b (V.walk alternates them), crawl_reach |
| Zombie_Shopper | character | 0.44 x 0.35 x 1.65 | 1.64 m shopper: torn mustard cardigan, plum slacks, messy grey-blond ponytail |

## Rigs

| Character | Bones | Pose presets | Expressions |
|---|---|---|---|
| Zombie_Office | 22 | arms_crossed, arms_out, carry, facepalm, fallen, grab, hands_on_hips, hold_phone, idle_sway, idle_sway_b, lie_back, lie_sleep, look_down, look_left, look_right, look_up, lunge, point, reach, shamble, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried, zombie_blank, zombie_groan, zombie_snarl |
| Zombie_MallCop | 22 | arms_crossed, arms_out, carry, facepalm, fallen, grab, hands_on_hips, hold_phone, idle_sway, idle_sway_b, lie_back, lie_sleep, look_down, look_left, look_right, look_up, lunge, point, reach, shamble, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried, zombie_blank, zombie_groan, zombie_snarl |
| Zombie_Teen | 22 | arms_crossed, arms_out, carry, facepalm, fallen, grab, hands_on_hips, hold_phone, idle_sway, idle_sway_b, lie_back, lie_sleep, look_down, look_left, look_right, look_up, lunge, point, reach, shamble, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried, zombie_blank, zombie_groan, zombie_snarl |
| Zombie_Construction | 22 | arms_crossed, arms_out, carry, facepalm, fallen, grab, hands_on_hips, hold_phone, idle_sway, idle_sway_b, lie_back, lie_sleep, look_down, look_left, look_right, look_up, lunge, point, reach, shamble, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried, zombie_blank, zombie_groan, zombie_snarl |
| Zombie_Crawler | 22 | arms_crossed, arms_out, carry, crawl_a, crawl_b, crawl_reach, facepalm, fallen, grab, hands_on_hips, hold_phone, idle_sway, idle_sway_b, lie_back, lie_sleep, look_down, look_left, look_right, look_up, lunge, point, reach, shamble, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried, zombie_blank, zombie_groan, zombie_snarl |
| Zombie_Shopper | 22 | arms_crossed, arms_out, carry, facepalm, fallen, grab, hands_on_hips, hold_phone, idle_sway, idle_sway_b, lie_back, lie_sleep, look_down, look_left, look_right, look_up, lunge, point, reach, shamble, shrug, sit, sit_floor, stand, stand_relaxed, typing, walk, wave | angry, confused, cry, determined, disgust, excited, eyes_closed, happy, laugh, neutral, sad, scared, shock, sleepy, smirk, smug, suspicious, worried, zombie_blank, zombie_groan, zombie_snarl |

## Usage

```python
z = V.append_asset('real_zombies', 'Zombie_Office', (0, 0, 0))
V.set_expression(z, 'zombie_groan'); V.walk(z, start=1, cycles=4)   # slow shamble (base pose 'shamble')
V.pose(z, 'arms_out', frame=180); V.pose(z, 'lunge', frame=196)
c = V.append_asset('real_zombies', 'Zombie_Crawler', (1, 0, 0)); V.walk(c, cycles=3)   # crawl_a/crawl_b cycle
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
