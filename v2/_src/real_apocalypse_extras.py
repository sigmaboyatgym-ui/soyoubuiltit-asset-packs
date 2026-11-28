# Survivors, soldier, barricade, burning car, tent, camp — extras for zombie / collapse stories.
import sys, math; sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
from rc_cast import human_mats, tile, x_tatters, x_belt
reset(); PACK = 'real_apocalypse_extras'; chars = []

def person(name, k, note, P, top, pants, shoe, hair, brow, eye, sock=None, **mx):
    M = human_mats(name, f'v3_skin_{k}', f'v3_face_{k}', top, pants, shoe, hair, brow, f'v3_lip_{k}', eye, sock=sock, **mx)
    P = dict(P); P['mats'] = M
    a, b = human(name, P)
    add_poses(a, ROBBER_POSES)
    ground_presets(a, b)
    register(name, a, 'character', note); chars.append((name, a, b)); return a

# Shared clothing mats for extras
olive = tmat('AP_Olive', 'v4_olive', 0.35)
od    = tmat('AP_OD', 'v4_od_green', 0.35)
hat   = tmat('AP_Helm', 'v4_hardhat', 0.25, tint=(0.30, 0.38, 0.22))
knit  = tmat('AP_Knit', 'v4_knit_black', 0.2)
hood  = tmat('AP_Hood', 'v4_hoodie_grey', 0.3)

person('Survivor_Man', 'marcus',
       '1.82 m, heavyset survivor; dirty grey hoodie, dark jeans, work boots, beanie, short beard. Same face as Marcus in a collapse outfit. All human poses plus run, crouch_sneak, aiming, carry_duffel.',
       dict(h=1.82, sex='m', top='long', bottom='jeans', hair='buzz', seed=51, width_k=1.14, belly=0.04, feet='boot',
            extras=[x_beanie(knit), x_tatters(tmat('AP_Tat1', 'v4_hoodie_grey', 0.3), n=5, seed=51)]),
       ('v4_hoodie_grey', 0.35), ('v4_jeans_black', 0.35), 'v4_boot_black', 'v3_hair_black',
       (0.03, 0.02, 0.018), 'v2_eye_darkbrown', sock='v3_sock_black')

person('Survivor_Woman', 'tasha',
       '1.74 m, athletic survivor; worn olive jacket, black jeans, boots, hood up. Same face as Tasha in a collapse outfit. All human poses plus run and crouch_sneak.',
       dict(h=1.74, sex='f', top='long', bottom='jeans', hair='afro', seed=52, limb_k=1.02, feet='boot',
            extras=[x_hood_up(od), x_tatters(od, n=4, seed=52)]),
       ('v4_od_green', 0.35), ('v4_jeans_black', 0.35), 'v4_boot_black', 'v3_hair_afro',
       (0.03, 0.02, 0.018), 'v2_eye_darkbrown', sock='v3_sock_black')

person('Soldier', 'officer',
       '1.80 m; olive fatigues, cargo pants, combat boots, helmet. Same face as Police_Officer in military gear. All human poses plus run, crouch_sneak and aiming.',
       dict(h=1.80, sex='m', top='long', bottom='jeans', hair='buzz', seed=53, width_k=1.06, feet='boot',
            extras=[x_hardhat(hat), x_belt(tmat('AP_Belt', 'v3_leather_black', 0.15), tmat('AP_Pouch', 'v4_od_green', 0.3), holster=True)]),
       ('v4_olive', 0.35), ('v4_cargo_olive', 0.35), 'v4_boot_black', 'v3_hair_officer',
       (0.04, 0.03, 0.025), 'v2_eye_brown', sock='v3_sock_black')

# ---- props ----
plank = T('AP_Plank', 'v3_wood_pine', 0.6)
darkw = T('AP_DarkW', 'v4_wood_dark', 0.5)
rust  = T('AP_Rust', 'v2_steel', 0.5, tint=(0.35, 0.22, 0.12))
char  = T('AP_Char', 'v2_paint_black', 0.4, tint=(0.12, 0.10, 0.08))
scorch= T('AP_Scorch', 'v4_decal_scorch', 0.8, alpha=True)
met   = T('AP_Met', 'v4_metal_dark', 0.5)
canvas= T('AP_Canv', 'v2_canvas_beige', 0.5, tint=(0.55, 0.52, 0.40))
sack  = T('AP_Sack', 'v4_sack', 0.4)
olivep= T('AP_OliveP', 'v4_olive', 0.4)
orng  = mat('AP_Flame', (1.0, 0.4, 0.08), 0.5, emit=3.0)
yel   = mat('AP_Core', (1.0, 0.8, 0.3), 0.4, emit=4.0)
blk   = T('AP_Blk', 'v2_plastic_black', 0.25)
glassd= T('AP_Gls', 'v4_glass_dirty', 0.5, alpha=True)
yelp  = T('AP_Yel', 'v4_hazard', 0.4)
wht   = T('AP_Wht', 'v2_plastic_white', 0.3)
tire  = T('AP_Tire', 'v2_paint_black', 0.3)

# Barricade of planks + pallet
P = [cube((1.60, 0.12, 0.04), (0, 0, 0.40), rot=(0, 0, R(-8)), m=plank),
     cube((1.50, 0.12, 0.04), (0.05, 0.04, 0.70), rot=(0, 0, R(6)), m=plank),
     cube((1.40, 0.12, 0.04), (-0.04, -0.03, 1.00), rot=(0, 0, R(-4)), m=darkw),
     cube((0.10, 0.10, 1.20), (-0.70, 0, 0.60), m=plank),
     cube((0.10, 0.10, 1.20), ( 0.70, 0.06, 0.60), m=plank),
     cube((0.80, 0.70, 0.14), (0.15, 0.35, 0.07), rot=(0, 0, R(20)), m=darkw),  # pallet leaning
     *[cube((0.80, 0.06, 0.02), (0.15, 0.35 + 0.02, 0.16 + i*0.04), rot=(0, 0, R(20)), m=plank) for i in range(3)]]
simple('Barricade', P, 'set', 'wood plank barricade, 1.6 m wide, 1.2 m tall, a pallet leaning on the +Y side. Origin at the base, faces -Y. Line these across a mall corridor or a street.')

# Burning car (nose -Y, similar scale to Car_Sedan)
P = [cube((1.80, 3.20, 0.55), (0, 0.10, 0.55), m=char, bevel=0.04),  # body
     cube((1.70, 1.40, 0.45), (0, 0.20, 1.05), m=char, bevel=0.03),  # cabin
     # missing / dirty windows
     cube((1.60, 0.04, 0.32), (0, -0.52, 1.10), m=glassd),
     cube((0.04, 1.10, 0.32), ( 0.86, 0.15, 1.10), m=glassd),
     cube((0.04, 1.10, 0.32), (-0.86, 0.15, 1.10), m=glassd),
     # hood scorch
     cube((1.20, 1.00, 0.01), (0, -1.10, 0.84), m=scorch),
     # wheels (two sagging)
     cyl(0.33, 0.22, ( 0.85, -1.20, 0.28), (0, R(90), 0), tire, 8),
     cyl(0.33, 0.22, (-0.85, -1.20, 0.28), (0, R(90), 0), tire, 8),
     cyl(0.33, 0.22, ( 0.85,  1.30, 0.28), (0, R(90), 0), tire, 8),
     cyl(0.33, 0.22, (-0.85,  1.30, 0.22), (0, R(90), R(18)), tire, 8),
     # fire on the hood / cabin
     ico(0.16, (0.05, -0.9, 0.95), yel, 0, (1.1, 0.9, 1.4)),
     ico(0.22, (0.0, -0.6, 1.15), orng, 0, (1.2, 1.0, 1.6)),
     ico(0.18, (0.1, 0.1, 1.35), orng, 0, (1.0, 0.9, 1.5)),
     ico(0.14, (-0.1, -0.3, 1.55), mat('AP_Smk', (0.15, 0.14, 0.13), 0.8), 1, (1.4, 1.3, 1.2))]
simple('Burning_Car', P, 'vehicle', 'burned sedan on fire, ~4.2 m, nose toward -Y, flames on the hood and cabin. Origin at the base (wheel contact). Drop extra real_fx Fire or Smoke_Plume on the hood for a bigger blaze.')

# Tent
P = [cube((2.00, 1.40, 0.02), (0, 0, 0.01), m=canvas),  # floor
     # two sloped sides meeting at a ridge along X
     cube((2.00, 0.02, 1.10), (0,  0.38, 0.55), rot=(R(32), 0, 0), m=canvas),
     cube((2.00, 0.02, 1.10), (0, -0.38, 0.55), rot=(R(-32), 0, 0), m=canvas),
     # ends
     cube((0.02, 0.70, 0.70), ( 1.00, 0, 0.40), m=canvas),
     cube((0.02, 0.50, 0.50), (-1.00, 0, 0.35), m=canvas),  # open-ish back? front door
     # door flap open
     cube((0.02, 0.55, 0.85), (-1.05, 0.35, 0.42), rot=(0, 0, R(-25)), m=canvas),
     cyl(0.015, 1.15, (0, 0, 0.55), (0, R(90), 0), T('AP_Pole', 'v2_steel', 0.3), 6)]
simple('Tent', P, 'set', 'two-person ridge tent, 2.0 x 1.4 m, 1.0 m tall, door flap at the -X end. Origin at the base.')

# Gas mask (prop, attach to a face or set on a table)
P = [ico(0.09, (0, 0, 0.07), blk, 1, (1.0, 0.9, 0.85)),
     cyl(0.035, 0.08, (0, -0.08, 0.05), (R(90), 0, 0), met, 8),
     ico(0.03, ( 0.035, -0.06, 0.08), T('AP_Lens', 'v2_chrome', 0.2, tint=(0.3, 0.4, 0.3)), 0),
     ico(0.03, (-0.035, -0.06, 0.08), T('AP_Lens', 'v2_chrome', 0.2, tint=(0.3, 0.4, 0.3)), 0),
     cube((0.12, 0.03, 0.04), (0, 0.08, 0.09), m=olivep, bevel=0.006)]  # strap
simple('Gas_Mask', P, 'prop', 'gas mask, 16 cm, visor and filter face -Y. Origin at the base. Place it on a table, or parent it to a character head and hide the face.')

# Ammo / military crate
P = [cube((0.80, 0.50, 0.40), (0, 0, 0.20), m=olivep, bevel=0.01),
     cube((0.84, 0.08, 0.04), (0, 0, 0.42), m=met),
     cube((0.10, 0.08, 0.04), ( 0.30, 0, 0.44), m=met),
     cube((0.10, 0.08, 0.04), (-0.30, 0, 0.44), m=met),
     cube((0.16, 0.002, 0.08), (0, -0.251, 0.22), m=yelp)]
simple('Ammo_Crate', P, 'prop', 'olive military crate, 80 x 50 x 40 cm, stencil faces -Y. Origin at the base. Stack or use as a cover prop.')

# Campfire (ring of rocks + fire)
rock = T('AP_Rock', 'v2_concrete', 0.4)
P = [ico(0.06, (0.16, 0.02, 0.04), rock, 0, (1.2, 0.9, 0.6)),
     ico(0.05, (-0.14, 0.08, 0.03), rock, 0, (1.1, 1.0, 0.55)),
     ico(0.055, (0.04, -0.16, 0.03), rock, 0, (1.3, 0.9, 0.5)),
     ico(0.05, (-0.08, -0.12, 0.03), rock, 0, (1.1, 1.1, 0.5)),
     ico(0.05, (0.12, 0.14, 0.03), rock, 0, (1.0, 1.2, 0.5)),
     cube((0.12, 0.03, 0.03), (0.02, 0.0, 0.04), rot=(0, 0, R(20)), m=darkw),
     cube((0.10, 0.03, 0.03), (-0.02, 0.03, 0.05), rot=(0, 0, R(-40)), m=darkw),
     ico(0.07, (0, 0, 0.10), yel, 0, (1, 1, 1.4)),
     ico(0.09, (0.01, 0, 0.16), orng, 0, (1, 1, 1.6))]
simple('Campfire', P, 'fx', 'rock-ring campfire, 40 cm across, flames to ~25 cm. Origin at the base. Add real_fx Fire or Smoke_Plume on top for a bigger fire.')

# Sleeping bag
P = [ico(0.16, (0, 0.10, 0.07), sack, 1, (1.15, 2.4, 0.45)),
     ico(0.10, (0, -0.28, 0.08), sack, 1, (1.1, 0.9, 0.55)),  # hood
     cube((0.22, 0.08, 0.02), (0, -0.20, 0.12), m=olivep, bevel=0.008)]
simple('Sleeping_Bag', P, 'prop', 'sleeping bag, ~80 cm long along Y, hood at -Y, 12 cm thick. Origin at the base. Park it in the Tent.')

# Road barrier / sawhorse
P = [cube((1.40, 0.06, 0.18), (0, 0, 0.80), m=yelp, bevel=0.006),
     cube((0.08, 0.08, 0.80), ( 0.55,  0.10, 0.40), rot=(R(12), 0, 0), m=plank),
     cube((0.08, 0.08, 0.80), ( 0.55, -0.10, 0.40), rot=(R(-12), 0, 0), m=plank),
     cube((0.08, 0.08, 0.80), (-0.55,  0.10, 0.40), rot=(R(12), 0, 0), m=plank),
     cube((0.08, 0.08, 0.80), (-0.55, -0.10, 0.40), rot=(R(-12), 0, 0), m=plank)]
simple('Road_Barrier', P, 'set', 'striped road barrier, 1.4 m wide, 0.9 m tall. Origin at the base, faces -Y. Line these across a street.')

# ---- tiles: stand + one pose each, no face sheets (cheaper)
A = {n: a for n, a, b in chars}
char_names = set(A)
items = [tile(n, A[n], view=(0.55, -1.1, 0.15)) for n in A]
items += [tile('Survivor_Man (run)', A['Survivor_Man'], 'run', view=(0.6, -1.1, 0.15)),
          tile('Survivor_Woman (crouch_sneak)', A['Survivor_Woman'], 'crouch_sneak', view=(0.7, -1.2, 0.2)),
          tile('Soldier (aiming)', A['Soldier'], 'aiming', view=(0.55, -1.1, 0.15))]
# props only from ASSETS
for n, top, cat, note in ASSETS:
    if n in char_names:
        continue
    view = (0.8, -1.3, 0.4)
    if n in ('Barricade', 'Burning_Car', 'Tent', 'Road_Barrier'):
        view = (2.2, -3.0, 1.0)
    items.append(dict(label=n, tops=[top], view=view))

finish_pack(PACK, items,
    'Realistic low-poly: Apocalypse Extras',
    'Two survivors and a soldier (rigged, all human poses plus run / crouch / aiming), plus a wood barricade, burning car, tent, gas mask, ammo crate, campfire, sleeping bag and a road barrier. Same faceted crunchy PS1 look. Pair with real_zombies, real_weapons_props, real_abandoned_mall, real_abandoned_shops, real_bunker and real_fx. Survivor faces are the same actors as Marcus, Tasha and Police_Officer in collapse outfits.',
    usage=[
        "man = V.append_asset('real_apocalypse_extras', 'Survivor_Man'); V.pose(man, 'run')",
        "car = V.append_asset('real_apocalypse_extras', 'Burning_Car')",
        "bar = V.append_asset('real_apocalypse_extras', 'Barricade')",
        "V.append_asset('real_fx', 'Smoke_Plume').location = car.location + Vector((0, -0.6, 1.0))",
    ],
    cols=4, res=200)
print('PACK_APOC_DONE')
