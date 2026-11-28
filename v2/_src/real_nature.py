# Outdoors / nature: trees, rocks, logs, beach, water. Realistic low-poly PS1 style.
import sys, math; sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
reset(); PACK = 'real_nature'

bark = T('N_Bark', 'v2_bark', 0.7)
pine = T('N_Pine', 'v3_wood_pine', 0.6)
leaf = T('N_Leaf', 'v2_leaves', 0.5)
need = T('N_Need', 'v4_needles', 0.5)
dead = T('N_Dead', 'v4_dead_leaves', 0.4)
dirt = T('N_Dirt', 'v2_dirt', 0.5)
gras = T('N_Gras', 'v2_grass', 0.5)
sand = T('N_Sand', 'v4_sand', 0.6)
conc = T('N_Rock', 'v2_concrete', 0.5)
gran = T('N_Gran', 'v2_counter_granite', 0.4)
wat  = T('N_Wat', 'v2_water_blue', 0.8, tint=(0.4, 0.65, 0.8))
foam = T('N_Foam', 'v4_foam', 0.5, alpha=True)
moss = T('N_Moss', 'v2_grass', 0.3, tint=(0.35, 0.5, 0.25))

# Tree (deciduous) ~2.4 m
P = [cyl(0.10, 0.70, (0, 0, 0.35), m=bark, seg=8),
     cyl(0.07, 0.45, (0.08, 0, 0.90), (0, 0, R(25)), m=bark, seg=6),
     cyl(0.06, 0.40, (-0.06, 0.04, 0.95), (0, 0, R(-20)), m=bark, seg=6),
     ico(0.38, (0.05, 0, 1.45), leaf, 1, (1.15, 1.05, 0.85)),
     ico(0.32, (-0.18, 0.08, 1.35), leaf, 1, (1.1, 1.0, 0.8)),
     ico(0.28, (0.16, -0.08, 1.65), leaf, 1, (1.0, 1.0, 0.75))]
simple('Tree', P, 'nature', 'deciduous tree, ~2.0 m canopy, trunk 20 cm. Origin at the base. Scale 1.4 for a large tree.')

# Pine ~2.6 m, stacked cones
P = [cyl(0.08, 0.90, (0, 0, 0.45), m=bark, seg=7, r2=0.05)]
for z, r, h in ((0.85, 0.55, 0.70), (1.30, 0.42, 0.65), (1.70, 0.30, 0.60), (2.05, 0.18, 0.45)):
    P.append(cyl(r, h, (0, 0, z + h*0.25), m=need, seg=8, r2=0.02))
simple('Pine_Tree', P, 'nature', 'pine tree, 2.4 m, needle textures. Origin at the base.')

# Sapling
P = [cyl(0.03, 0.40, (0, 0, 0.20), m=bark, seg=6),
     ico(0.16, (0, 0, 0.50), leaf, 1, (1.1, 1.0, 0.8))]
simple('Sapling', P, 'nature', 'young tree, 0.65 m. Origin at the base.')

# Bush
P = [ico(0.22, (0, 0, 0.20), leaf, 1, (1.3, 1.2, 0.85)),
     ico(0.16, (0.12, 0.06, 0.22), leaf, 1, (1.0, 1.0, 0.8)),
     ico(0.14, (-0.10, -0.05, 0.18), leaf, 1, (1.0, 1.1, 0.75))]
simple('Bush', P, 'nature', 'leafy bush, 45 cm tall, 50 cm across. Origin at the base.')

# Grass tuft
P = []
for i in range(7):
    a = i * 0.9; x, y = 0.04*math.cos(a), 0.04*math.sin(a)
    P.append(cube((0.012, 0.004, 0.10 + (i%3)*0.03), (x, y, 0.06), rot=(R(-12), 0, R(a*57)), m=gras, bevel=0.002))
simple('Grass_Tuft', P, 'nature', 'clump of grass, 13 cm. Scatter and rotate for a lawn or field.')

# Rock medium
P = [ico(0.16, (0, 0, 0.10), conc, 1, (1.3, 1.0, 0.75), rot=(R(15), R(8), R(20))),
     ico(0.10, (0.10, 0.04, 0.08), gran, 0, (1.1, 0.9, 0.7))]
simple('Rock', P, 'nature', 'mid-size boulder, ~30 cm. Origin at the base. Scale and rotate for variety.')

# Pebbles cluster
P = [ico(0.035, (0.00, 0.00, 0.025), gran, 0, (1.3, 1.0, 0.7)),
     ico(0.028, (0.06, 0.03, 0.02), conc, 0, (1.1, 1.2, 0.6)),
     ico(0.022, (-0.05, 0.02, 0.016), gran, 0, (1.2, 0.9, 0.7)),
     ico(0.018, (0.03, -0.05, 0.014), conc, 0, (1.0, 1.1, 0.6))]
simple('Pebbles', P, 'nature', 'cluster of four pebbles, ~12 cm spread. Origin at the base.')

# Fallen log
P = [cyl(0.09, 0.90, (0, 0, 0.09), (0, R(90), R(12)), pine, 8),
     ico(0.10, (-0.42, 0.02, 0.09), pine, 0, (0.5, 1.0, 1.0)),  # end cap / roots
     cube((0.08, 0.04, 0.02), (0.1, 0.08, 0.12), m=moss, bevel=0.01),
     cube((0.06, 0.03, 0.015), (-0.15, -0.07, 0.14), m=moss, bevel=0.008)]
simple('Fallen_Log', P, 'nature', 'fallen log, 90 cm along X, 18 cm thick, moss patches. Origin at the base.')

# Stump
P = [cyl(0.14, 0.28, (0, 0, 0.14), m=bark, seg=8),
     cyl(0.13, 0.03, (0, 0, 0.29), m=pine, seg=8),
     ico(0.08, (0.12, 0, 0.06), bark, 0, (1.2, 0.6, 0.5))]
simple('Tree_Stump', P, 'nature', 'tree stump, 30 cm tall, 28 cm across, cut face on top. Origin at the base.')

# Dirt mound
P = [ico(0.22, (0, 0, 0.08), dirt, 1, (1.4, 1.2, 0.55))]
simple('Dirt_Mound', P, 'nature', 'dirt mound, 16 cm tall, 60 cm across. Origin at the base.')

# Grass patch (flat ground tile)
P = [cube((1.0, 1.0, 0.04), (0, 0, -0.02), m=gras)]
simple('Grass_Patch', P, 'set', '1 x 1 m grass ground tile, top at z=0. Tile and rotate for a lawn or park.')

# Dirt patch
P = [cube((1.0, 1.0, 0.04), (0, 0, -0.02), m=dirt)]
simple('Dirt_Patch', P, 'set', '1 x 1 m dirt ground tile, top at z=0.')

# Sand patch
P = [cube((1.0, 1.0, 0.04), (0, 0, -0.02), m=sand)]
simple('Sand_Patch', P, 'set', '1 x 1 m sand ground tile, top at z=0. Tile for a beach.')

# Water plane (pond / ocean surface)
P = [cube((1.2, 1.2, 0.02), (0, 0, 0.0), m=wat)]
simple('Water_Plane', P, 'set', '1.2 x 1.2 m water surface, slightly transparent-looking blue, top at z=0. Tile for a pond, pool or ocean.')

# Wave foam
P = [cube((1.0, 0.18, 0.02), (0, 0, 0.01), m=foam, bevel=0.02)]
simple('Wave_Foam', P, 'fx', '1 m strip of sea foam, use on a Water_Plane edge. Origin at the base, length along X.')

# Beach umbrella
P = [cyl(0.012, 1.40, (0, 0, 0.70), m=T('N_Pole', 'v2_plastic_white', 0.2), seg=6),
     cyl(0.55, 0.06, (0, 0, 1.42), m=T('N_Umb', 'v2_plastic_red', 0.4), seg=8, r2=0.04)]
simple('Beach_Umbrella', P, 'prop', 'beach umbrella, 1.45 m, red canopy. Origin at the base of the pole.')

# Driftwood
P = [cyl(0.04, 0.50, (0, 0, 0.04), (0, R(90), R(-18)), pine, 6),
     cyl(0.025, 0.22, (0.10, 0.04, 0.07), (R(20), R(50), 0), pine, 5)]
simple('Driftwood', P, 'nature', 'bleached branch, 50 cm along X. Origin at the base.')

items = default_items()
# ground tiles need a higher camera so they don't fill the frame
for it in items:
    lab = it.get('label','')
    if lab in ('Grass_Patch','Dirt_Patch','Sand_Patch','Water_Plane','Wave_Foam'):
        it['view'] = (1.2, -1.6, 1.1)
    elif lab in ('Tree','Pine_Tree','Beach_Umbrella'):
        it['view'] = (1.4, -2.2, 0.6)
finish_pack(PACK, items,
    'Realistic low-poly: Nature',
    'Trees (deciduous, pine, sapling), bush, grass tuft, rocks, pebbles, fallen log, stump, dirt mound, 1 m ground tiles (grass, dirt, sand), water plane, wave foam, beach umbrella and driftwood. Same faceted crunchy PS1 look. Tile the patches for forests, parks and beaches.',
    usage=[
        "tree = V.append_asset('real_nature', 'Tree')",
        "for i in range(4):",
        "    p = V.append_asset('real_nature', 'Grass_Patch'); p.location = (i, 0, 0)",
        "water = V.append_asset('real_nature', 'Water_Plane'); foam = V.append_asset('real_nature', 'Wave_Foam')",
    ],
    cols=4, res=180)
print('PACK_NATURE_DONE')
