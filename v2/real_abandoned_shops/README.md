# Realistic low-poly: Abandoned Shops (v4)

Looted and abandoned shop kit: a dirty convenience store (broken window, mostly empty shelves, a tipped gondola, an empty cooler, QUICK MART sign), a pawn / jewelry shop (counter with a velvet tray, PAWN & GOLD sign, wall display), a bank lobby (marble floor, teller counter, FIRST CITY BANK sign, vault door closed and open), and a gas-station exterior (asphalt, canopy, pump, price sign, oil drum). Same PS1 realistic style as the other real_* packs.

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_abandoned_shops.png)

**22 assets.** Files: `real_abandoned_shops.blend` (one collection per asset, marked as assets), `real_abandoned_shops.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Shop_Floor_Dirty | structure | 6.00 x 6.00 x 0.05 | 6 x 6 m dirty vinyl tile, top z=0 |
| Shop_Wall | structure | 6.00 x 0.15 x 3.00 | 6 m dirty store wall, 3 m, front -Y |
| Shop_Wall_BrokenWindow | structure | 6.00 x 0.24 x 3.00 | 6 m wall with a 2 m broken window (jagged glass still in the frame, hanging shards, pieces on the sill), sill at 0.9 m, front -Y |
| Shelf_Looted | furniture | 1.20 x 0.45 x 1.75 | 1.2 m looted gondola, mostly empty shelves with a few leftover packages, front -Y, 1.8 m |
| Shelf_Looted_Tipped | furniture | 1.20 x 1.75 x 0.45 | knocked-over looted gondola, grounded at z=0 |
| Cooler_Empty | furniture | 1.60 x 1.41 x 2.00 | 1.6 m drinks cooler, mostly empty, right door hanging open, front -Y |
| Sign_QuickMart | decor | 2.50 x 0.12 x 0.60 | QUICK MART 24/7 fascia sign, 2.4 m, faces -Y. Place on a shop front at ~2.6 m |
| Pawn_Counter | furniture | 1.90 x 0.70 x 1.36 | 1.8 m pawn / jewelry counter, velvet tray with a few pieces, glass display case, front -Y. Counter top z=0.99 |
| Sign_Pawn | decor | 2.70 x 0.10 x 0.58 | PAWN & GOLD fascia sign, 2.6 m, faces -Y |
| Pawn_Wall_Display | decor | 1.80 x 0.14 x 1.10 | 1.8 m pawn-shop wall display with a readable WE BUY GOLD plate along the bottom. Hang so the bottom is at ~0.8 m, front -Y |
| Bank_Floor | structure | 8.00 x 8.00 x 0.06 | 8 x 8 m marble-tile bank floor, top z=0 |
| Bank_Wall | structure | 8.00 x 0.20 x 3.40 | 8 m bank wall, 3.4 m, marble wainscot, front -Y |
| Sign_Bank | decor | 3.30 x 0.10 x 0.55 | FIRST CITY BANK sign, 3.2 m, faces -Y |
| Bank_Teller | furniture | 3.30 x 0.80 x 1.68 | 3.2 m teller counter, marble top z=1.14, glass divider, customer side -Y |
| Vault_Door | structure | 3.20 x 0.49 x 3.05 | bank vault door (closed) in a 3.2 m concrete surround, opening ~1.7 x 2.2 m, spin wheel and rim bolts, front -Y |
| Vault_Door_Open | structure | 3.20 x 2.76 x 3.05 | same vault surround with the circular door swung 90 deg open to the right (hinged at x=1.05). The opening is a dark hole. Front of the surround still faces -Y |
| Gas_Asphalt | structure | 10.00 x 10.00 x 0.08 | 10 x 10 m asphalt pad, top z=0 |
| Gas_Sidewalk | structure | 4.00 x 1.20 x 0.08 | 4 x 1.2 m sidewalk slab, top z=0.08 |
| Gas_Canopy | structure | 6.40 x 4.40 x 3.54 | 6 x 4 m gas-station canopy, 3.2 m clearance, red GAS fascia on all sides, lit underside. Origin on the ground at the centre |
| Gas_Pump | prop | 0.49 x 0.50 x 1.46 | gas pump, 40 cm wide, hose and nozzle on the +X side, display faces -Y. 1.46 m tall |
| Gas_Price_Sign | decor | 0.74 x 0.21 x 3.20 | roadside gas price sign, 3.2 m pole, faces -Y |
| Oil_Drum | prop | 0.58 x 0.58 x 0.89 | 55-gallon drum, 85 cm tall |

## Usage

```python
V.append_asset('real_abandoned_shops', 'Bank_Floor', (0, 0, 0))
V.append_asset('real_abandoned_shops', 'Vault_Door', (0, 4, 0))
V.append_asset('real_abandoned_shops', 'Gas_Canopy', (0, -3, 0))
V.append_asset('real_abandoned_shops', 'Shelf_Looted_Tipped', (1, 0, 0))
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
