# So You Built It: Blender asset packs

Low-poly 3D asset packs for the So You Built It explainer and story videos (Blender 4.2).

- `cartoon_lowpoly/`: matte flat-shaded cartoon style. 5 packs, 124 assets: characters (robot and brother, rigged), bunker, apartment, city, fx_props. Helper: `lp_assets.py`, which includes the `gaze()` eye helper.
- `realistic_lowpoly/`: PS1/early-Sims style, low-poly geometry with crunchy realistic textures. 4 packs, 58 assets: characters (cats, woman, man, POV legs), interior, props, exterior. Helper: `realpoly_assets.py`.

Each pack has a `.blend`, a combined `.glb`, one `.glb` per asset, a preview PNG and a README. The `_src/` folders hold the scripts that rebuild the packs.
