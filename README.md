# So You Built It: Blender asset packs

Low-poly 3D asset packs for the So You Built It explainer and story videos (Blender 4.2).

- `cartoon_lowpoly/`: matte flat-shaded cartoon style. 5 packs, 124 assets: characters (robot and brother, rigged), bunker, apartment, city, fx_props. Helper: `lp_assets.py`, which includes the `gaze()` eye helper.
- `realistic_lowpoly/`: PS1/early-Sims style, low-poly geometry with crunchy realistic textures. 4 packs, 58 assets: characters (cats, woman, man, POV legs), interior, props, exterior. Helper: `realpoly_assets.py`.

- `v2/`: more polished packs in the same two styles (the realistic packs match `realistic_lowpoly`, the cartoon packs match `cartoon_lowpoly`). 18 packs, 292 assets: real_characters (cats, golden retriever, woman, man, kid, POV legs), real_characters2 (teen, kid girl, toddler, grandma, delivery driver, police officer, 3 adults), real_animals (black/grey cat, kitten, pug, husky, hamster, parrot, goldfish bowl, squirrel, raccoon), real_kitchen, real_bathroom, real_backyard, real_garage, real_office, real_livingroom, real_kidsbedroom, real_porch (with doorbell camera), real_store, real_street_night, toon_characters (Brother and Robot from v1, plus Teacher, Kid_Student and Shopkeeper), toon_classroom, toon_grocery, toon_desert, toon_vehicles. Helper: `v2/v2_assets.py`. `v2/showcase/` has 8 vertical showcase scenes (4 new captioned v3 ones) and there is an `overview.png`.

Each pack has a `.blend`, a combined `.glb`, one `.glb` per asset, a preview PNG and a README. The `_src/` folders hold the scripts that rebuild the packs.
