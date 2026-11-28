# Realistic low-poly: FX (v4)

Faceted PS1 VFX built to read as fire under AgX: Explosion (28-frame layered fireball — hot core, orange mid, dark-red shell, then smoke), looping Smoke_Plume and Fire (core + tongues + fire cards), a 5-frame Muzzle_Flash (core, disc, cone, star spikes), Sparks, Dust_Cloud, baked Debris_Chunks (or V.debris_physics for a rigid-body burst), a Glass_Shards scatter, Bullet_Hole and Scorch_Mark decals, and a rotating red Alarm_Light with a cone beam. Effects use emission-only materials (black base) so they stay orange/yellow instead of blowing out to pastel. One-shot scale starts near 0; assets.json sizes are measured at the peak frame (see measure_frame). Shift a copy with V.fx_play(top, start=N) — this also shifts material emission keys. The .glb files include the animations. Fictional, cartoon/video-game style — no gore.

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_fx.png)

**11 assets.** Files: `real_fx.blend` (one collection per asset, marked as assets), `real_fx.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Explosion | fx | 1.23 x 1.02 x 0.77 | one-shot explosion, frames 1-28: layered fireball (hot yellow core, orange mid, dark-red shell, then rising dark smoke). Place the empty at the blast centre. V.fx_play(fx, start=N) shifts object and emission keys. After frame 28 the meshes hide. assets.json size is measured at frame 8 (peak). |
| Smoke_Plume | fx | 2.79 x 2.66 x 5.04 | looping 48-frame smoke plume, ~2 m tall, rises along +Z. Place the empty on the floor or on a source |
| Fire | fx | 0.54 x 0.56 x 1.05 | looping 24-frame fire: hot core, orange tongues, dark-red outer licks, crunchy fire cards, a little smoke. Place the empty on the floor. Add a point light if you want the scene lit by it. assets.json size is measured at frame 6. |
| Muzzle_Flash | fx | 0.23 x 0.21 x 0.26 | 5-frame muzzle flash, one-shot (hidden after frame 5): hot core, orange disc, cone along -Y, star spikes. Place the empty at the barrel tip, -Y along the barrel. V.fx_play(fx, start=shot_frame). assets.json size is measured at frame 3. |
| Sparks | fx | 1.08 x 0.63 x 0.48 | one-shot spark burst, frames 1-15, sprays upward from the empty |
| Debris_Chunks | fx | 2.27 x 2.87 x 0.48 | 10 faceted concrete chunks with a baked 20-frame burst (they land on z~0). For a real rigid-body burst call V.debris_physics(fx, start=N) which clears the keys and simulates from that frame |
| Dust_Cloud | fx | 3.09 x 2.81 x 0.41 | one-shot low dust / debris cloud, frames 1-30, spreads along the floor from the empty |
| Glass_Shards | prop | 0.74 x 0.83 x 0.50 | static scatter of 12 broken glass shards on the floor, ~1 m across. Origin at the base centre. |
| Bullet_Hole | decor | 0.18 x 0.00 x 0.18 | bullet-hole decal, 18 cm. Default lies on the floor (faces +Z). For a wall: rotate 90° around X so it faces -Y, and sit it 2 mm off the surface |
| Scorch_Mark | decor | 0.80 x 0.00 x 0.80 | scorch / blast-mark decal, 80 cm. Default lies on the floor (faces +Z). For a wall: rotate 90° around X |
| Alarm_Light | fx | 0.22 x 0.34 x 0.17 | rotating red beacon, looping 48-frame spin + pulse, with a short conical beam (~22 cm). Origin at the base, ~17 cm tall. Sit it on a wall bracket or a ceiling (rotate 180). Add a red point light if you want the room to strobe. |

## Usage

```python
ex = V.append_asset('real_fx', 'Explosion', (0, 0, 0)); V.fx_play(ex, start=40)
V.append_asset('real_fx', 'Fire', (1, 0, 0))          # already loops
flash = V.append_asset('real_fx', 'Muzzle_Flash', (0, 0, 0)); V.fx_play(flash, start=12)
deb = V.append_asset('real_fx', 'Debris_Chunks', (0, 0, 0)); V.debris_physics(deb, start=40)
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
