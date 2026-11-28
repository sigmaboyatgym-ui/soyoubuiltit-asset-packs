# So You Built It — realistic low-poly library index

All `real_*` packs share the same style: faceted low-poly geometry, crunchy Closest-filtered photo-like textures, matte, PS1 / early-Sims. Load them with `v2_assets.py` (`V.append_asset(pack, name)`). Characters use `V.pose`, `V.walk`, `V.gaze`, `V.hold`, `V.attach`. FX use `V.fx_play`.

Units are metres, Z up, fronts face −Y, origins at the base unless a README says otherwise.

## By genre — what to use

### Pets, cats and dogs (“why your cat does X”)
- **Characters / animals:** `real_characters` (Cat_Tabby, Cat_Orange, Cat_Black, Cat_Calico, Dog_Golden) and `real_animals` (Black_Cat, Grey_Cat, Kitten, Pug, Husky, plus hamster, parrot, goldfish, squirrel, raccoon).
- **Cat poses:** stand, sit, loaf, lie, **lie_side**, stretch, jump, groom, swipe, crouch_swipe, **pounce**, **knead**, **run** (zoomies), look_left, look_up, head_tilt. Dogs share these plus `happy`.
- **Pet gear:** `real_pets_gear` — Litter_Box, Litter_Scoop, Scratching_Post, Cat_Tree (platforms at 0.61 m and 1.01 m), Cat_Bed, Laser_Pointer, Yarn_Ball, Cat_Box (a cat can sit in it), Toy_Mouse, Cat_Carrier, Leash, Dog_Bed, Dog_Bowl, Cone_Collar, Treat_Bag, Vet_Scale.
- **Around the house:** `real_backyard` (Dog_House, Dog_Water_Bowl, Dog_Food_Bag, Ball, Tennis_Ball, Frisbee, Kiddie_Pool), `real_kitchen` (Cat_Food_Bowl), `real_livingroom` / `real_porch` for everyday rooms.

Example: *Why your cat sits in the box* — Cat_Box + any cat, `V.pose(cat, 'sit')`. *Zoomies* — `V.pose(cat, 'run')` or `V.walk` through a hall of `real_livingroom` / `real_kidsbedroom`. *Vet visit* — Vet_Scale, Cone_Collar, Cat_Carrier, plus `real_hospital` Exam_Table.

### Home and everyday
- Kitchen: `real_kitchen` (room, counters, appliances, table, dishes, food).
- Bathroom / laundry: `real_bathroom` (toilet, vanity, tub, laundry basket, hamper-adjacent props).
- Bedroom: `real_kidsbedroom` (kid bed with sleeper/blanket poses), living spaces in `real_livingroom`.
- Entry: `real_porch` (door, doorbell camera, packages, mailbox).
- Phone / laptop / TV: `real_office` (Laptop, Smartphone, Monitor), `real_livingroom` (TV, Remote), characters have `hold_phone` and `typing` poses.

### Human body and science
- `real_anatomy` — Skull, Skull_Cutaway, Brain (with Amygdala), Heart, Body_Xray, Coin (for the “time slows down” beat).
- `real_body_science` — Lungs, Stomach, Eye, Eye_Cutaway, Cell, Virus, Bacterium, DNA, Blood_Cell, Thermometer, Microscope.
- Scale eyes ~8–12× and cells/DNA as schematic hero props. Pair a `real_hospital` bed or exam table with a `real_characters` patient (`lie_back`).

### Outdoors and nature
- `real_nature` — Tree, Pine_Tree, Sapling, Bush, Grass_Tuft, Rock, Pebbles, Fallen_Log, Tree_Stump, Dirt_Mound, 1 m Grass/Dirt/Sand patches, Water_Plane, Wave_Foam, Beach_Umbrella, Driftwood.
- `real_backyard` — lawn, fence, deck, shed, patio, a simpler Tree/Bush, hose, pool.
- Tile the 1 m patches for a park, forest floor or beach.

### Weather and sky
- `real_weather_fx` — Rain_Curtain (stack 2–3 between camera and subject), Snow_Flakes, Snow_Drift, Lightning, Sun, Moon, Stars, Cloud, Storm_Cloud, Puddle, Icicle.
- Hang Lightning under a Storm_Cloud; put rain cards in front of a `real_street_night` or `real_porch` shot.

### City, street and cars
- `real_street_night` — road, sidewalk, streetlight, facade, parked car, hydrant, bins, stop sign, bench.
- `real_garage` — Car_Sedan, Car_Interior (driver POV), tools, tires.
- `real_apocalypse_extras` — Burning_Car, Road_Barrier (also for action stories).
- `real_abandoned_shops` — Gas_Pump, canopy, oil drum for a gas-station street.

### School
- `real_school` — Class_Floor/Wall, School_Desk, School_Chair, Chalkboard, Backpack, Notebook, Pencil, Globe, Locker, Lunch_Tray, Textbook, Bulletin_Board, Teacher_Desk.
- People: Kid, Kid_Girl, Teen_Boy, Grandma or Mei as a teacher (`real_characters` / `real_characters2`).

### Work / office
- `real_office` — desk, chair, laptop, monitors, cubicle, phone, mug, plant, whiteboard, water cooler.

### Hospital / clinic
- `real_hospital` — Hosp_Floor/Wall, Hospital_Bed, IV_Stand, Gurney, Exam_Table, Heart_Monitor, Waiting_Chair, Privacy_Curtain, Stethoscope, Syringe, Pill_Bottle, Clipboard, Wheelchair, Crash_Cart.
- Staff: reuse Mei / Police_Officer / Delivery_Driver outfits, or a `real_characters` adult in `sit` / `lie_back`.

### Apocalypse and action
- People: `real_zombies` (6 variants, shamble walk), `real_robbers` (3 robbers, guard, cop, clerk), `real_apocalypse_extras` (Survivor_Man, Survivor_Woman, Soldier — run, crouch_sneak, aiming).
- Weapons / heist: `real_weapons_props` (guns, bat, crowbar, cash, bombs, cuffs). Attach guns with `V.attach` on the grip empty; pose `aiming` or `carry_duffel`.
- FX: `real_fx` (Explosion, Fire, Smoke_Plume, Muzzle_Flash, Sparks, Debris, Dust, Glass_Shards, Bullet_Hole, Scorch_Mark, Alarm_Light). Use `V.fx_play`.
- Sets: `real_abandoned_mall`, `real_abandoned_shops`, `real_bunker`, plus Barricade, Burning_Car, Tent, Gas_Mask, Ammo_Crate, Campfire, Sleeping_Bag, Road_Barrier from `real_apocalypse_extras`.

### Space
- `real_space` — Planet_Earth, Planet_Moon, Rocket, Astronaut (static suited figure, not rigged), Satellite, Telescope.
- `real_weather_fx` Sun / Moon / Stars for the sky. Kid bedroom Poster_Space and Night_Light_Globe for a “space from a bedroom” shot.

## Characters — variety and poses

**Ages / types:** Toddler, Kid, Kid_Girl, Teen_Boy, Man, Woman, Marcus (heavyset), Mei, Tasha (athletic), Grandma, Delivery_Driver, Police_Officer, Police_Officer_F, Security_Guard, Store_Clerk, three robbers, six zombies, Survivor_Man, Survivor_Woman, Soldier.

**Skin tones and outfits** are spread across those actors (light, tan, brown, deep). Survivors / Soldier reuse Marcus, Tasha and Police_Officer faces in collapse / military clothes — same people, different costumes.

**Human poses:** stand, stand_relaxed, sit, sit_floor, lie_back, lie_sleep, carry, hold_phone, point, wave, arms_crossed, hands_on_hips, facepalm, shrug, reach, typing, walk, **run**, **talk**, **celebrate**, **fall**, **scared**, look_left/right/up/down. Robbers / survivors / soldier also have crouch_sneak, aiming, aim_one_hand, hands_up, carry_duffel, cuffed.

**Expressions:** neutral, smirk, worried, angry, sleepy, scared, confused, smug, plus pack-specific ones (zombie_groan, etc.). Use `V.set_expression` and `V.gaze`.

## Pack list (realistic only)

See each pack folder’s README for sizes, origins and usage snippets. Toon packs live in this repo too but are a separate style (`toon_*`) and are not required for the realistic pipeline.
