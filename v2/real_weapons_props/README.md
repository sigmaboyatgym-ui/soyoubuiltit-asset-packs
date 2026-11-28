# Realistic low-poly: Weapons and Props (v4)

Game-style heist props (fictional, cartoonish, not real-weapon references): Pistol, Revolver, Shotgun, Rifle, Baseball_Bat, Crowbar, Flashlight, Duffel_Cash, Cash_Stack, Cash_Register, Safe_Closed, Safe_Open, Dynamite_Bundle, Timer_Bomb (LED 00:10), Grenade, Walkie_Talkie and Handcuffs. Guns have the barrel along -Y and a <Name>_Grip empty plus a `grip` custom property so `V.attach(char, prop, bone="hand.R")` drops them in a hand after posing (`aiming`, `carry_duffel`, etc.). Origins are at the base so props also sit on tables or the floor.

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_weapons_props.png)

**17 assets.** Files: `real_weapons_props.blend` (one collection per asset, marked as assets), `real_weapons_props.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Pistol | prop | 0.03 x 0.22 x 0.11 | game-prop pistol, 22 cm, barrel -Y, lighter steel slide so it reads against dark clothes. Origin at the grip butt. Grip empty on the handle. V.hold(char, pistol) or V.attach(char, pistol, bone="hand.R") |
| Revolver | prop | 0.04 x 0.22 x 0.11 | game-prop revolver, 20 cm, barrel -Y, wood grip. Origin at the base. Grip empty on the handle |
| Shotgun | prop | 0.03 x 0.79 x 0.11 | game-prop pump shotgun, 70 cm, barrel -Y, wood stock. Origin at the base. Grip empty at the wrist of the stock |
| Rifle | prop | 0.04 x 1.02 x 0.15 | game-prop rifle, 85 cm, barrel -Y, wood furniture. Origin at the base. Grip empty at the pistol grip |
| Baseball_Bat | prop | 0.07 x 0.07 x 0.84 | wood baseball bat, 84 cm, stands on the knob. Grip empty low on the handle. Swing with the barrel up +Z, or rotate to hold along the arm |
| Crowbar | prop | 0.02 x 0.11 x 0.63 | red crowbar, 62 cm, hook at the top opening -Y. Origin at the chisel. Grip empty mid-shaft |
| Flashlight | prop | 0.05 x 0.06 x 0.21 | flashlight, 22 cm, beam +Z (stand it up). For a handheld beam along -Y, rotate 90° around X. Grip empty mid-body. Lens is slightly emissive |
| Duffel_Cash | prop | 0.64 x 0.34 x 0.45 | duffel bag stuffed with cash, 55 cm, strap on top. Origin at the base. Grip empty on the strap (use align="upright" in V.attach, or pose carry_duffel) |
| Cash_Stack | prop | 0.15 x 0.09 x 0.04 | stack of stylized (not real-currency) bills with paper edges and a green band, 14 cm |
| Cash_Register | prop | 0.40 x 0.36 x 0.37 | cash register, 40 cm, screen and keys face -Y, drawer toward -Y. Counter-top z=0 |
| Safe_Closed | prop | 0.52 x 0.54 x 0.60 | closed green safe, 50 cm, dial and handle face -Y |
| Safe_Open | prop | 0.55 x 0.90 x 0.60 | open green safe, door swung to -X, cash on the shelves, 50 cm |
| Dynamite_Bundle | prop | 0.08 x 0.08 x 0.31 | bundle of 5 TNT sticks, 22 cm, tape around the middle, fuse up. Game-prop, fictional |
| Timer_Bomb | prop | 0.29 x 0.15 x 0.18 | game-prop timer bomb, 22 cm, red LED reads 00:10, face -Y. Fictional movie prop |
| Grenade | prop | 0.07 x 0.09 x 0.16 | game-prop grenade, 14 cm, pin up, sits on the base. Fictional |
| Walkie_Talkie | prop | 0.06 x 0.04 x 0.22 | walkie-talkie, 19 cm with antenna, face -Y. Origin at the base. Grip empty mid-body |
| Handcuffs | prop | 0.19 x 0.04 x 0.09 | open handcuffs, ~14 cm, lie on the floor (rings standing). Origin at the base |

## Usage

```python
rob = V.append_asset('real_robbers', 'Robber_SkiMask', (0, 0, 0)); V.pose(rob, 'aiming')
gun = V.append_asset('real_weapons_props', 'Pistol', (0, 0, 0)); V.attach(rob, gun, bone='hand.R')
bag = V.append_asset('real_weapons_props', 'Duffel_Cash', (0, 0, 0)); V.pose(rob, 'carry_duffel'); V.attach(rob, bag, bone='hand.R', align='upright')
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
