# So You Built It: Blender asset packs

Low-poly 3D asset packs for the So You Built It explainer and story videos (Blender 4.2).

- `cartoon_lowpoly/`: matte flat-shaded cartoon style. 5 packs, 124 assets: characters (robot and brother, rigged), bunker, apartment, city, fx_props. Helper: `lp_assets.py`, which includes the `gaze()` eye helper.
- `realistic_lowpoly/`: PS1/early-Sims style, low-poly geometry with crunchy realistic textures. 4 packs, 58 assets: characters (cats, woman, man, POV legs), interior, props, exterior. Helper: `realpoly_assets.py`.

- `v2/`: more polished packs in the same two styles (the realistic packs match `realistic_lowpoly`, the cartoon packs match `cartoon_lowpoly`). 11 packs, 190 assets: real_characters (cats, golden retriever, woman, man, kid, POV legs), real_kitchen, real_bathroom, real_backyard, real_garage, real_office, toon_characters (Brother and Robot from v1, plus Teacher, Kid_Student and Shopkeeper), toon_classroom, toon_grocery, toon_desert, toon_vehicles. Helper: `v2/v2_assets.py`. It also has 4 vertical showcase scenes in `v2/showcase/` and an `overview.png`.

Each pack has a `.blend`, a combined `.glb`, one `.glb` per asset, a preview PNG and a README. The `_src/` folders hold the scripts that rebuild the packs.
