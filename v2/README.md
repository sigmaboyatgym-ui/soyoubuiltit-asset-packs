# So You Built It: asset packs v2

![overview](overview.png)

34 polished low-poly packs (516 assets: 29 realistic / 443 assets, plus 5 cartoon / 73 assets), Blender 4.2. v3 added 7 realistic packs and polished the existing `real_*` models. v4 added 7 action / abandoned-set packs. v5 adds 8 realistic packs (101 new assets) so the library can cover everyday pet stories through zombie apocalypses: pet gear, nature, weather, hospital, school, body/science, space, and apocalypse extras, plus the anatomy pack and a pass of polish on existing characters, animals and FX. The style is the same as v1:

- `real_*` packs match v1 `realistic_lowpoly`: PS1/early-Sims look, visible faceted geometry and crunchy photo-like textures with Closest (pixel) filtering.
- `toon_*` packs match v1 `cartoon_lowpoly`: matte, flat-shaded and faceted, with the same palette. `toon_characters` is built with the v1 character builder, so Brother and Robot are the same designs.

Polish here means cleaner details, fixes, more poses and expressions, and more assets. It is not a new art direction. Every material is matte (no gloss), and every showcase scene is checked for clipping between assets.

A genre catalog lives in [INDEX.md](INDEX.md) — which packs to load for pet, home, body, nature, weather, city, school, office, hospital, apocalypse and space videos, plus the character pose list. A 1080×1920 genre montage is at `showcase/variety_genres.png`. `overview_real.png` is a contact sheet of every realistic pack preview.

| Pack | Assets | Contents |
|---|---|---|
| `real_characters` | 10 | 4 cats, golden retriever, woman, man, kid, 2 POV-leg rigs (eye and lid bones, face shape keys). Human poses include walk, run, talk, celebrate, fall, scared, hold_phone, sit, sleep. Cats also have pounce, knead, run (zoomies) and an improved lie_side |
| `real_characters2` | 10 | teen, kid girl, toddler, grandma, delivery driver, police officer, 3 varied adults, plus a carry-box prop (same rig + poses, including run / talk / celebrate) |
| `real_animals` | 11 | black cat, grey cat, kitten, pug, husky (shorter muzzle), squirrel, raccoon (poses + walk, including pounce / knead / run), hamster, parrot + perch, goldfish bowl |
| `real_livingroom` | 18 | couch, armchair, TV + console, coffee table, rug, lamps, bookshelf, plant, walls with window |
| `real_kidsbedroom` | 22 | kid bed, nightstand + lamp, desk, toys, teddy, posters, star wallpaper, night window |
| `real_porch` | 18 | deck, steps, house front + hinged door, doorbell camera, porch light, packages, railing, roof, lawn |
| `real_store` | 14 | stocked shelves, drinks cooler, checkout, banana bunch, soup can (readable label), signs, cart |
| `real_street_night` | 12 | road, sidewalk + curb, streetlight, lit brick facade, tinted parked car, hydrant, bins, signs |
| `real_kitchen` | 28 | floors, walls, counters, appliances, cookware, props |
| `real_bathroom` | 18 | tile room, fixtures, cabinet, props |
| `real_backyard` | 22 | lawn, fence and gate, tree, dog house, grill, patio, toys |
| `real_garage` | 16 | concrete room, roll-up door, car, workbench, shelving, tools |
| `real_office` | 23 | carpet room, desk and chair, computer gear, storage, props |
| `toon_characters` | 5 | Brother, Robot (v1 designs), Teacher, Kid_Student, Shopkeeper |
| `toon_classroom` | 21 | room, chalkboard, desks, chairs, school props |
| `toon_grocery` | 21 | store, shelving, products, produce, checkout, carts, signs |
| `toon_desert` | 18 | ground, dunes, mesa, arch, canyon, rocks, cacti, road, camp |
| `toon_vehicles` | 8 | car, taxi, van, school bus, bicycle, motorcycle, rocket, launch pad (spinnable wheels) |
| `real_zombies` | 6 | office worker, mall cop, teen, construction worker, crawler, shopper (grey-green skin, torn clothes, no gore). Shamble walk, arms_out, lunge, idle_sway, grab, fallen, crawl |
| `real_abandoned_mall` | 30 | 2-level corridor kit: dirty floors, shuttered storefronts, broken escalator, dead fountain, benches, debris, broken skylight, flicker light, graffiti decals |
| `real_bunker` | 22 | concrete room, blast door (open/closed), bunk beds, stocked supply shelf, radio desk, CRTs, hatch+ladder, generator, caged light, sandbags, crate |
| `real_fx` | 11 | explosion, fire, smoke plume, muzzle flash, sparks, debris chunks, dust cloud, glass shards, bullet hole, scorch mark, alarm light (baked GLB animations; `V.fx_play`) |
| `real_robbers` | 6 | ski-mask robber, hoodie robber, striped-shirt robber, security guard, police officer (female), store clerk (run, crouch, aim, carry_duffel, hands_up, cuffed) |
| `real_weapons_props` | 17 | game-style pistol, revolver, shotgun, rifle, bat, crowbar, flashlight, duffel of cash, cash stack, register, safe (open/closed), dynamite, timer bomb, grenade, walkie, handcuffs (each gun has a grip empty for `V.attach`) |
| `real_abandoned_shops` | 22 | looted shop / pawn / bank / gas-station kit: dirty floors, broken window, looted shelves, empty cooler, pawn counter, vault door (open/closed), teller, gas pump and canopy, oil drum |
| `real_anatomy` | 6 | skull, skull cutaway, brain (amygdala), anatomical heart, semi-transparent x-ray body, coin |
| `real_pets_gear` | 16 | litter box and scoop, scratching post, cat tree, cat bed, laser, yarn, sit-in box, toy mouse, carrier, leash, dog bed and bowl, cone of shame, treats, vet scale |
| `real_nature` | 17 | deciduous and pine trees, sapling, bush, grass tuft, rock, pebbles, fallen log, stump, dirt mound, 1 m grass/dirt/sand tiles, water plane, foam, beach umbrella, driftwood |
| `real_weather_fx` | 11 | rain curtain, snow flakes, snow drift, lightning, sun, moon, stars, cloud, storm cloud, puddle, icicle |
| `real_hospital` | 15 | clinic floor and wall, hospital bed, IV stand, gurney, exam table, heart monitor, waiting chair, privacy curtain, stethoscope, syringe, pill bottle, clipboard, wheelchair, crash cart |
| `real_school` | 14 | classroom floor and wall, student desk and chair, chalkboard, backpack, notebook, pencil, globe, locker, lunch tray, textbook, bulletin board, teacher desk |
| `real_body_science` | 11 | lungs, stomach, eye and cutaway, cell, virus, bacterium, DNA helix, red blood cell, thermometer, microscope |
| `real_space` | 6 | Earth, Moon, rocket, static astronaut figure, satellite, backyard telescope |
| `real_apocalypse_extras` | 11 | survivor man/woman and soldier (rigged; run, crouch, aiming), wood barricade, burning car, tent, gas mask, ammo crate, campfire, sleeping bag, road barrier |

Each pack folder has a `.blend` (one collection per asset, marked as assets), a combined `.glb`, `glb/<Asset>.glb` per asset, `assets.json`, `preview_<pack>.png` and a README with sizes, rigs, poses and expressions.

`showcase/variety_genres.png` is a 1080×1920 still montage of 12 genres. `showcase/` also has vertical 1080x1920 scenes built only from these packs. v4 (captioned): `v4_zombies_mall` ("they never left the food court"), `v4_robbers_vault` ("the alarm is probably fine"), `v4_bunker_blast` ("that was the blast door"), `v4_fx_mall` ("everything must go" — explosion + muzzle flash). Rebuild with `_src/showcase_v4.py` + `_src/showcase_v4_post.py`. v3 (captioned, poly-shorts style): `v3_cat_cup`, `v3_doorbell` (doorbell-cam look), `v3_husky_kitten`, `v3_bedroom_night`. Earlier: `real_kitchen_cat`, `real_backyard_dog`, `toon_classroom`, `toon_desert`. The `.blend` files are included; `_src/showcase_v3.py` + `_src/showcase_v3_post.py` rebuild them, and every scene writes an `_overlaps.json` clipping report.

## Units and conventions

1 Blender unit = 1 m, Z up, characters and vehicles face -Y, origins at the base centre (floors have their top surface at z=0).

## Helper: `v2_assets.py`

```python
import sys; sys.path.insert(0, '/path/to/v2')
import v2_assets as V
cat = V.append_asset('real_characters', 'Cat_Tabby', (0, 0, 0), rot_z=180)
V.pose(cat, 'loaf'); V.pose(cat, 'look_left', add=True)
V.set_expression(cat, 'slow_blink'); V.gaze(cat, (0.5, -1, 0.3))
bro = V.append_asset('toon_characters', 'Brother', (1, 0, 0)); V.pose(bro, 'wave'); V.set_expression(bro, 'grin')
V.walk(cat, start=1, cycles=3)
car = V.append_asset('toon_vehicles', 'Toon_Car'); V.spin_wheels(car, 1, 48, metres=6)
V.set_pixel_filter('Closest'); V.render_setup()   # realistic look: render at 50%, then V.ps1_upscale(raw, out)
# v4: V.walk(zombie) shambles; V.hold(robber, pistol); V.fx_play(explosion, start=40); V.debris_physics(chunks)
```

The API is the same as `realpoly_assets` and `lp_assets` (`pose`, `presets`, `set_expression`, `expressions`, `gaze`, `look`, `walk`, `steam`), plus `spin_wheels`, `doorbell_cam(loc, target)` (11-12 mm wide camera) and `doorbell_overlay(raw, out)` (system Python + PIL: fisheye warp, vignette, timestamp, LIVE tag). `caption(src, dst, text)` burns the yellow outlined caption.

## Rebuilding

`_src/` holds the build scripts, e.g. `blender -b --factory-startup -P _src/toon_desert.py`. The scripts use absolute `/workspace/...` paths. `toon_characters.py` reuses the v1 builder from `cartoon_lowpoly/_src/characters.py`, which was at `/workspace/assets_lowpoly/_src` when it was built. All textures are procedural (numpy + PIL), generated by `_src/tex_v2.py`, `_src/tex_v3.py` and `_src/tex_v4.py` (`python3 tex_v3.py characters_v3 cast2 animals sets`).
