import json, os
R = '/workspace/assets_v2'
INFO = {
 'real_characters': ('Realistic low-poly characters', 'Rigged cats (tabby, orange, black, calico), a golden retriever, woman, man, kid and two POV-leg rigs. Eye and lid bones drive gaze and blinks; humans have face shape keys. v3 polish: layered shoulder-length hair on the woman, retriever head with real muzzle/stop/flap ears, cat sit + lie_side fixed, sweeping mackerel stripes, new face textures (sockets, creases, painted lips/brows), fewer joint seams.'),
 'real_characters2': ('Realistic low-poly characters 2', 'Nine more rigged people on the same rig/pose set as real_characters: Teen_Boy, Kid_Girl and Toddler (child proportions), Grandma (bun, glasses, age lines), Delivery_Driver (brown polo + shorts uniform, ball cap, boots, stubble face; pose carry + Parcel_Box prop, attach with v2_assets.hold()), Police_Officer (peaked cap, badge, duty belt), and three varied adults (Marcus, Mei, Tasha).'),
 'real_animals': ('Realistic low-poly animals', 'Rigged Black_Cat, Grey_Cat, Kitten, Pug, Husky (deep chest, curled tail, prick ears, grey/white mask), Squirrel and Raccoon (quadruped rig: cat/dog pose set + walk cycle; squirrel and raccoon add sit_up), a Hamster, a perched scarlet-macaw Parrot (wings, head, tail bones) with a Parrot_Perch, and a Goldfish_Bowl whose goldfish is a separate rigged child ("Goldfish": swim / tail / turn poses).'),
 'real_livingroom': ('Realistic low-poly living room', 'Living room v2: couch, armchair, TV (on/off) + media console, coffee table, Persian rug, floor and table lamps, bookshelf, plant, pillows, wall art, walls with window + curtains.'),
 'real_kidsbedroom': ("Realistic low-poly kid's bedroom", 'Kid bed, Kid_Bed_Sleeper + Blanket_Over (lay a character in pose lie_sleep under the blanket), nightstand + lamp, desk + chair, toy chest, blocks, ball, truck, teddy bear, posters, low bookshelf, round play rug, star wallpaper and a night window.'),
 'real_porch': ('Realistic low-poly front porch', 'Deck, steps, house front with door opening + hinged red Front_Door, Doorbell_Camera, porch light, door mat, delivery packages, planter, railing, columns, roof, mailbox, lawn, walkway and hedge. `v2_assets.doorbell_cam()` + `doorbell_overlay()` make the fisheye doorbell look.'),
 'real_store': ('Realistic low-poly convenience store', 'Stocked gondola shelves (wall + double island), 3-door drinks cooler, checkout counter, produce crate, polished Banana_Bunch and Soup_Can with a readable label, aisle sign, ceiling panel, cart and basket.'),
 'real_street_night': ('Realistic low-poly street at night', 'Road segment, sidewalk + curb, streetlight (emissive head), two-storey brick facade with lit windows, parked hatchback with dark matte tinted windows, hydrant, wheelie bins, stop + street sign, bench, litter bin and manhole.'),
 'real_kitchen': ('Realistic low-poly kitchen', 'Floors, walls, counters, appliances, cookware and countertop props.'),
 'real_bathroom': ('Realistic low-poly bathroom', 'Tile floor and walls, fixtures, cabinet and bathroom props.'),
 'real_backyard': ('Realistic low-poly backyard', 'Lawn, fence, gate, tree, bush, dog house, grill, patio furniture and yard toys.'),
 'real_garage': ('Realistic low-poly garage', 'Concrete floor, walls, roll-up door, car, workbench, shelving, boxes and tools.'),
 'real_office': ('Realistic low-poly office', 'Carpet floor, walls, desk, chair, computer gear, storage and desk props.'),
 'toon_characters': ('Cartoon low-poly characters', 'Built with the v1 character builder (same Brother and Robot designs), plus Teacher (visible bun), Kid_Student (child proportions: bigger head, shorter limbs, full back hair) and Shopkeeper. Rigid faceted parts on bones, face shape keys.'),
 'toon_classroom': ('Cartoon low-poly classroom', 'Floor, walls, chalkboard, desks, chairs, bookshelf and school props (blue/red Paper_Airplane).'),
 'toon_grocery': ('Cartoon low-poly grocery store', 'Floor, wall, shelving, products (SOUP can label, 5-banana bunch), produce, checkout, carts and signs.'),
 'toon_desert': ('Cartoon low-poly desert', 'Ground, dunes, mesa, arch, canyon wall, rocks, cacti, road, signs and camp props.'),
 'toon_vehicles': ('Cartoon low-poly vehicles', 'Car, taxi, van, school bus, bicycle, motorcycle, rocket and launch pad, with dark tinted windows. Wheels are separate child objects (`<Vehicle>_Wheel_FL` etc.) for `spin_wheels()`.'),
}
rig = {}
for p in ('real_characters', 'real_characters2', 'real_animals', 'toon_characters'):
    rig.update(json.load(open(f'/tmp/rig_{p}.json')))
for p, (title, desc) in INFO.items():
    A = json.load(open(f'{R}/{p}/assets.json'))
    style = 'PS1/early-Sims realistic low-poly: faceted geometry, photo-like textures with Closest (pixel) filtering.' if p.startswith('real') else 'Matte flat-shaded cartoon low-poly, same palette and facet style as the v1 `cartoon_lowpoly` packs.'
    L = [f'# {title} (v2)', '', desc, '', f'Style: {style}', '', f'![preview](preview_{p}.png)', '',
         f'**{len(A)} assets.** Files: `{p}.blend` (one collection per asset, marked as assets), `{p}.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).', '',
         '| Asset | Category | Size W x D x H (m) | Notes |', '|---|---|---|---|']
    for a in A:
        s = a['size_m']; L.append(f"| {a['name']} | {a['category']} | {s[0]:.2f} x {s[1]:.2f} x {s[2]:.2f} | {a.get('note', '')} |")
    rr = [a['name'] for a in A if a['name'] in rig]
    if rr:
        L += ['', '## Rigs', '', '| Character | Bones | Pose presets | Expressions |', '|---|---|---|---|']
        for n in rr:
            r = rig[n]; L.append(f"| {n} | {r['bones']} | {', '.join(r['poses'])} | {', '.join(r['expressions']) or '-'} |")
        L += ['', 'Use `v2_assets.pose(top, name)`, `set_expression(top, name)`, `gaze(top, target)` and `walk(top)`. Pose presets rotate bones about world axes.']
    L += ['', '## Conventions', '', '1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Materials are matte. Textures are procedural, made by `_src/tex_v2.py` + `_src/tex_v3.py` (numpy/PIL, no downloaded images).', '']
    open(f'{R}/{p}/README.md', 'w').write('\n'.join(L)); print(p, len(A))
