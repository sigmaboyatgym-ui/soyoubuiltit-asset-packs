# So You Built It: Blender asset packs

Low-poly 3D asset packs for the So You Built It explainer and story videos (Blender 4.2).

- `cartoon_lowpoly/`: matte flat-shaded cartoon style. 5 packs, 124 assets: characters (robot and brother, rigged), bunker, apartment, city, fx_props. Helper: `lp_assets.py`, which includes the `gaze()` eye helper.
- `realistic_lowpoly/`: PS1/early-Sims style, low-poly geometry with crunchy realistic textures. 4 packs, 58 assets: characters (cats, woman, man, POV legs), interior, props, exterior. Helper: `realpoly_assets.py`.

- `v2/`: more polished packs in the same two styles (the realistic packs match `realistic_lowpoly`, the cartoon packs match `cartoon_lowpoly`). 34 packs, 516 assets (29 realistic / 443 assets, 5 cartoon / 73 assets). Realistic packs cover characters and animals, home sets, office, store, street, school, hospital, nature, weather, body/science, anatomy, space, zombies, robbers, weapons, FX, abandoned malls and shops, a bunker, and apocalypse extras (survivors, soldier, barricade, burning car). Cartoon packs are unchanged. Helper: `v2/v2_assets.py`. Start from `v2/INDEX.md` for which pack to use. `v2/showcase/` has a 1080×1920 genre montage (`variety_genres.png`) plus earlier vertical scenes, and there is an `overview.png` / `overview_real.png`.

Each pack has a `.blend`, a combined `.glb`, one `.glb` per asset, a preview PNG and a README. The `_src/` folders hold the scripts that rebuild the packs.
