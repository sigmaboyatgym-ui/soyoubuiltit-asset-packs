# Pet gear for cat/dog explainer videos (litter, trees, toys, leash, vet).
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
reset(); PACK = 'real_pets_gear'

plas = T('PG_Plas', 'v2_plastic_grey', 0.3)
plb  = T('PG_Blue', 'v2_plastic_blue', 0.3)
plp  = T('PG_Pink', 'v2_plastic_red', 0.35, tint=(1.0, 0.55, 0.7))
wht  = T('PG_Wht', 'v2_plastic_white', 0.3)
card = T('PG_Card', 'v2_cardboard', 0.4)
sis  = T('PG_Sisal', 'v2_canvas_beige', 0.25)
wood = T('PG_Wood', 'v2_wood_oak', 0.5)
carpet = T('PG_Carp', 'v2_carpet_grey', 0.4)
fur  = T('PG_Fur', 'v2_fur_tabby', 0.2)
ylw  = T('PG_Ylw', 'v2_plastic_yellow', 0.25)
red  = T('PG_Red', 'v2_collar_red', 0.2)
blk  = T('PG_Blk', 'v2_plastic_black', 0.25)
met  = T('PG_Met', 'v2_steel', 0.4)
chr  = T('PG_Chr', 'v2_chrome', 0.3)
soil = T('PG_Soil', 'v2_soil', 0.2)
cer  = T('PG_Cer', 'v2_ceramic', 0.3)
leaf = T('PG_Leaf', 'v2_leaves', 0.3)
yarnm = T('PG_Yarn', 'v2_fabric_blue', 0.15)
org  = T('PG_Org', 'v3_tank_orange', 0.3) if False else T('PG_Org', 'v2_plastic_red', 0.3, tint=(1.0, 0.45, 0.1))

# Litter box with litter
P = [cube((0.42, 0.32, 0.04), (0, 0, 0.02), m=plb, bevel=0.01),
     cube((0.42, 0.02, 0.14), (0, -0.15, 0.09), m=plb, bevel=0.004),
     cube((0.42, 0.02, 0.14), (0,  0.15, 0.09), m=plb, bevel=0.004),
     cube((0.02, 0.28, 0.14), (-0.20, 0, 0.09), m=plb, bevel=0.004),
     cube((0.02, 0.28, 0.14), ( 0.20, 0, 0.09), m=plb, bevel=0.004),
     cube((0.36, 0.26, 0.03), (0, 0, 0.045), m=soil)]
simple('Litter_Box', P, 'pet', 'open litter box, 42 x 32 cm, litter surface at ~5 cm. Origin at the base.')

# Scoop
P = [cyl(0.008, 0.22, (0, 0.10, 0.03), (R(90), 0, 0), plas, 6),
     cube((0.08, 0.10, 0.008), (0, -0.04, 0.02), m=plas, bevel=0.002),
     cube((0.006, 0.09, 0.018), (-0.037, -0.04, 0.028), m=plas),
     cube((0.006, 0.09, 0.018), ( 0.037, -0.04, 0.028), m=plas)]
simple('Litter_Scoop', P, 'pet', 'litter scoop, 22 cm, scoop faces -Y. Origin at the base.')

# Scratching post
P = [cube((0.28, 0.28, 0.04), (0, 0, 0.02), m=wood, bevel=0.006),
     cyl(0.04, 0.62, (0, 0, 0.35), m=sis, seg=10),
     cube((0.16, 0.16, 0.03), (0, 0, 0.675), m=wood, bevel=0.004)]
simple('Scratching_Post', P, 'pet', 'sisal scratching post, 70 cm, 28 cm base. Origin at the base.')

# Cat tree (base, two posts, platforms, hidey cube, dangly toy)
P = [cube((0.55, 0.45, 0.05), (0, 0, 0.025), m=wood, bevel=0.008),
     cyl(0.035, 0.55, (-0.14, 0.0, 0.32), m=sis, seg=8),
     cyl(0.035, 0.95, (0.14, 0.05, 0.52), m=sis, seg=8),
     cube((0.32, 0.28, 0.03), (-0.10, 0.0, 0.61), m=carpet, bevel=0.004),
     cube((0.30, 0.26, 0.03), (0.12, 0.04, 1.01), m=carpet, bevel=0.004),
     cube((0.22, 0.22, 0.18), (-0.14, 0.0, 0.15), m=carpet, bevel=0.01),  # hidey
     cube((0.14, 0.02, 0.12), (-0.14, -0.11, 0.14), m=blk),  # opening
     cyl(0.006, 0.14, (0.12, 0.04, 0.90), m=red, seg=5),
     ico(0.025, (0.12, 0.04, 0.82), fur, 1)]
simple('Cat_Tree', P, 'pet', 'two-level cat tree with a hidey-cube and dangly toy, 1.04 m. Origin at the base, front -Y.')

# Cat bed (donut)
P = [ico(0.16, (0, 0, 0.05), plp, 1, (1.5, 1.5, 0.45)),
     ico(0.11, (0, 0, 0.055), plp, 1, (1.45, 1.45, 0.22)),
     cube((0.18, 0.18, 0.02), (0, 0, 0.025), m=plp, bevel=0.02)]  # inner cushion - actually a depressed center is enough
# donut: big torus-ish + cushion
P = [ico(0.20, (0, 0, 0.07), plp, 1, (1.15, 1.15, 0.45)),
     cyl(0.10, 0.03, (0, 0, 0.04), m=wht, seg=10),
     ico(0.11, (0, 0, 0.09), plp, 1, (1.2, 1.2, 0.35))]
# cut isn't easy; use a ring of icos + cushion
P = [cyl(0.22, 0.08, (0, 0, 0.04), m=plp, seg=12, r2=0.18),
     cyl(0.18, 0.10, (0, 0, 0.07), m=plp, seg=12, r2=0.12),
     cyl(0.12, 0.03, (0, 0, 0.035), m=wht, seg=10)]
simple('Cat_Bed', P, 'pet', 'plush round cat bed, 44 cm across, cushion at 3.5 cm. Origin at the base.')

# Laser pointer
P = [cyl(0.008, 0.11, (0, 0, 0.008), (R(90), 0, 0), blk, 8),
     cyl(0.009, 0.02, (0, 0.06, 0.008), (R(90), 0, 0), met, 8),
     ico(0.006, (0, -0.055, 0.008), ylw, 0)]
simple('Laser_Pointer', P, 'pet', 'hand-held laser pointer, 13 cm, beam end toward -Y (yellow lens). Origin at the base. V.attach to hand.R.')

# Yarn ball
P = [ico(0.055, (0, 0, 0.055), yarnm, 2),
     cyl(0.003, 0.10, (0.02, 0.0, 0.04), (R(70), 0, R(20)), yarnm, 5),
     cyl(0.003, 0.08, (-0.01, 0.03, 0.07), (R(20), R(40), 0), yarnm, 5)]
simple('Yarn_Ball', P, 'pet', 'ball of yarn, 11 cm, with loose strands. Origin at the base.')

# Cardboard box (open, cat-sized)
P = [cube((0.36, 0.30, 0.008), (0, 0, 0.004), m=card),
     cube((0.36, 0.008, 0.22), (0, -0.146, 0.11), m=card),
     cube((0.36, 0.008, 0.22), (0,  0.146, 0.11), m=card),
     cube((0.008, 0.284, 0.22), (-0.176, 0, 0.11), m=card),
     cube((0.008, 0.284, 0.22), ( 0.176, 0, 0.11), m=card),
     # flaps open
     cube((0.36, 0.12, 0.006), (0, -0.22, 0.23), rot=(R(25), 0, 0), m=card),
     cube((0.36, 0.12, 0.006), (0,  0.22, 0.23), rot=(R(-25), 0, 0), m=card)]
simple('Cat_Box', P, 'pet', 'open cardboard box a cat can sit in, 36 x 30 cm, 22 cm walls, flaps up. Origin at the base, opening up.')

# Toy mouse
P = [ico(0.028, (0, 0.01, 0.028), greym if False else T('PG_Mse', 'v2_fur_black', 0.15), 1, (0.9, 1.4, 0.8)),
     ico(0.012, (0, -0.03, 0.038), T('PG_Mse', 'v2_fur_black', 0.15), 1, (0.8, 0.8, 0.9)),
     cyl(0.003, 0.08, (0, 0.07, 0.03), (R(80), 0, R(20)), red, 4),
     ico(0.008, (-0.016, -0.012, 0.048), T('PG_Mse', 'v2_fur_black', 0.15), 0),
     ico(0.008, ( 0.016, -0.012, 0.048), T('PG_Mse', 'v2_fur_black', 0.15), 0)]
simple('Toy_Mouse', P, 'pet', 'plush toy mouse, 8 cm, faces -Y, yarn tail. Origin at the base.')

# Cat carrier
P = [cube((0.48, 0.32, 0.04), (0, 0, 0.02), m=wht, bevel=0.008),
     cube((0.46, 0.30, 0.28), (0, 0, 0.18), m=wht, bevel=0.01),
     cube((0.20, 0.008, 0.14), (0, -0.155, 0.18), m=met),  # grate
     cube((0.008, 0.12, 0.14), (-0.09, -0.155, 0.18), m=met),
     cube((0.008, 0.12, 0.14), ( 0.09, -0.155, 0.18), m=met),
     cube((0.04, 0.16, 0.012), (0, 0, 0.34), m=blk, bevel=0.003)]  # handle
simple('Cat_Carrier', P, 'pet', 'hard-sided cat carrier, 48 x 32 x 34 cm, door grate faces -Y. Origin at the base.')

# Leash (coiled)
P = [torus(0.07, 0.012, (0, 0, 0.014), m=red, seg=12, rseg=5),
     torus(0.065, 0.012, (0.01, 0.005, 0.036), m=red, seg=12, rseg=5),
     torus(0.06, 0.012, (0.015, -0.004, 0.058), m=red, seg=12, rseg=5),
     cyl(0.007, 0.05, (0.09, 0, 0.04), m=chr, seg=8),
     cube((0.025, 0.01, 0.035), (0.13, 0, 0.04), m=chr, bevel=0.002)]
simple('Leash', P, 'pet', 'coiled dog leash with a metal clip, 18 cm coil. Origin at the base.')

# Dog bed
P = [cube((0.70, 0.50, 0.05), (0, 0, 0.025), m=T('PG_Denim', 'v2_fabric_grey', 0.5), bevel=0.02),
     cube((0.70, 0.06, 0.10), (0, -0.22, 0.08), m=T('PG_Denim', 'v2_fabric_grey', 0.5), bevel=0.02),
     cube((0.70, 0.06, 0.10), (0,  0.22, 0.08), m=T('PG_Denim', 'v2_fabric_grey', 0.5), bevel=0.02),
     cube((0.06, 0.38, 0.10), (-0.32, 0, 0.08), m=T('PG_Denim', 'v2_fabric_grey', 0.5), bevel=0.02),
     cube((0.06, 0.38, 0.10), ( 0.32, 0, 0.08), m=T('PG_Denim', 'v2_fabric_grey', 0.5), bevel=0.02)]
simple('Dog_Bed', P, 'pet', 'bolster dog bed, 70 x 50 cm, mattress at 5 cm. Origin at the base, opening along the long sides.')

# Dog bowl (food)
P = [cyl(0.09, 0.05, (0, 0, 0.03), m=met, seg=12, r2=0.07),
     cyl(0.065, 0.015, (0, 0, 0.02), m=T('PG_Kib', 'v2_label_dogfood', 0.2), seg=10)]
simple('Dog_Bowl', P, 'pet', 'steel dog food bowl with kibble, 18 cm. Origin at the base. Pair with backyard Dog_Water_Bowl.')

# Cone of shame
P = [cyl(0.07, 0.22, (0, 0, 0.16), m=ylw, seg=10, r2=0.18),
     cyl(0.068, 0.03, (0, 0, 0.04), m=wht, seg=10)]
simple('Cone_Collar', P, 'pet', 'vet Elizabethan collar (cone of shame), 22 cm, sits around a pet neck (slide onto the neck, origin at the small end / base).')

# Treat bag
P = [cube((0.10, 0.04, 0.14), (0, 0, 0.07), m=org, bevel=0.008),
     cube((0.08, 0.002, 0.05), (0, -0.021, 0.09), m=wht)]
simple('Treat_Bag', P, 'pet', 'standup treat bag, 14 cm, label faces -Y. Origin at the base.')

# Vet exam scale (small platform)
P = [cube((0.50, 0.30, 0.04), (0, 0, 0.02), m=wht, bevel=0.006),
     cube((0.12, 0.08, 0.03), (0.16, -0.08, 0.055), m=blk, bevel=0.003),
     cube((0.08, 0.004, 0.02), (0.16, -0.10, 0.07), m=T('PG_LCD', 'v2_plastic_black', 0.1, emit=0.3))]
simple('Vet_Scale', P, 'pet', 'vet platform scale, 50 x 30 cm, display at the +X,-Y corner. Top at 4 cm. Origin at the base.')

items = default_items()
finish_pack(PACK, items,
    'Realistic low-poly: Pet Gear',
    'Litter box, scratching post, cat tree, beds, toys (laser, yarn, mouse, box), carrier, leash, dog bowl, cone collar, treats and a vet scale. Same faceted crunchy PS1 look. Built for “why your cat does X” and everyday pet stories, next to real_characters cats and real_animals.',
    usage=[
        "box = V.append_asset('real_pets_gear', 'Cat_Box')",
        "V.pose(cat, 'sit'); cat.location = box.location + Vector((0, 0, 0.05))",
        "tree = V.append_asset('real_pets_gear', 'Cat_Tree')  # platforms at 0.61 m and 1.01 m",
    ],
    cols=4, res=180)
print('PACK_PETS_DONE')
