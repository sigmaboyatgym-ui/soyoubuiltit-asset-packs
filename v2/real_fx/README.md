# Realistic low-poly: FX (v4)

Faceted PS1 VFX: Explosion (28-frame fireball + smoke, then hides), looping Smoke_Plume and Fire, a 3-frame Muzzle_Flash, Sparks, Dust_Cloud, baked Debris_Chunks (or V.debris_physics for a rigid-body burst), a Glass_Shards scatter, Bullet_Hole and Scorch_Mark decals, and a rotating red Alarm_Light. All effects are low-poly emissive meshes with baked keyframes starting at frame 1. Shift them with V.fx_play(top, start=N). The .glb files include the animations. Fictional, cartoon/video-game style — no gore.

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_fx.png)

**11 assets.** Files: `real_fx.blend` (one collection per asset, marked as assets), `real_fx.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Explosion | fx | 0.09 x 0.09 x 0.07 | one-shot explosion, frames 1-28: growing faceted fireball + rising smoke. Place the empty at the blast centre (or on the floor). V.fx_play(fx, start=N) shifts the keys. After frame 28 the meshes hide |
| Smoke_Plume | fx | 2.66 x 2.53 x 4.87 | looping 48-frame smoke plume, ~2 m tall, rises along +Z. Place the empty on the floor or on a source |
| Fire | fx | 0.41 x 0.37 x 0.67 | looping 24-frame campfire / burn (faceted emissive flames). Place the empty on the floor. Add a point light if you want the scene to be lit by it |
| Muzzle_Flash | fx | 0.00 x 0.00 x 0.00 | 3-frame muzzle flash, one-shot (hidden after frame 5). Place the empty at the barrel tip, -Y along the barrel. V.fx_play(fx, start=shot_frame). V.attach can also parent it to a gun |
| Sparks | fx | 0.09 x 0.09 x 0.06 | one-shot spark burst, frames 1-15, sprays upward from the empty |
| Debris_Chunks | fx | 0.38 x 0.45 x 0.35 | 10 faceted concrete chunks with a baked 20-frame burst (they land on z~0). For a real rigid-body burst call V.debris_physics(fx, start=N) which clears the keys and simulates from that frame |
| Dust_Cloud | fx | 0.21 x 0.20 x 0.07 | one-shot low dust / debris cloud, frames 1-30, spreads along the floor from the empty |
| Glass_Shards | prop | 0.74 x 0.83 x 0.50 | static scatter of 12 broken glass shards on the floor, ~1 m across. Origin at the base centre. Also usable as physics pieces (separate shard meshes are joined — use Debris_Chunks + this as dressing) |
| Bullet_Hole | decor | 0.18 x 0.00 x 0.18 | bullet-hole decal, 18 cm. Default lies on the floor (faces +Z). For a wall: rotate 90° around X so it faces -Y, and sit it 2 mm off the surface |
| Scorch_Mark | decor | 0.80 x 0.00 x 0.80 | scorch / blast-mark decal, 80 cm. Default lies on the floor (faces +Z). For a wall: rotate 90° around X |
| Alarm_Light | fx | 0.26 x 0.18 x 0.24 | rotating red alarm light, looping 48-frame spin + pulse. Origin at the base, 16 cm tall. Sit it on a wall bracket or a ceiling (rotate 180). Add a red point light if you want the room to strobe |

## Usage

```python
ex = V.append_asset('real_fx', 'Explosion', (0, 0, 0)); V.fx_play(ex, start=40)
V.append_asset('real_fx', 'Fire', (1, 0, 0))          # already loops
flash = V.append_asset('real_fx', 'Muzzle_Flash', (0, 0, 0)); V.fx_play(flash, start=12)
deb = V.append_asset('real_fx', 'Debris_Chunks', (0, 0, 0)); V.debris_physics(deb, start=40)
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
