# Organs, cells and science props that sit next to real_anatomy.
import sys, math; sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
reset(); PACK = 'real_body_science'

lung_t = T('B_Lung', 'v4_lung', 0.5)
cell_t = T('B_Cell', 'v4_cell', 0.4)
vir_t  = T('B_Vir', 'v4_virus', 0.3)
bone   = T('B_Bone', 'v4_bone', 0.4)
flesh  = T('B_Flsh', 'v4_heart', 0.4, tint=(0.7, 0.4, 0.4))
stom   = T('B_Stom', 'v4_heart', 0.5, tint=(0.75, 0.5, 0.4))
eye_w  = T('B_EyeW', 'v2_plastic_white', 0.2)
iris   = T('B_Iris', 'v2_eye_brown', 0.4)
sclera = mat('B_Scl', (0.93, 0.93, 0.9), 0.6)
pupil  = mat('B_Pup', (0.05, 0.04, 0.03), 0.4)
dna_a  = T('B_DNAA', 'v2_plastic_red', 0.2)
dna_b  = T('B_DNAB', 'v2_plastic_blue', 0.2)
nuc    = T('B_Nuc', 'v2_plastic_red', 0.2, tint=(0.55, 0.15, 0.35))
glass  = T('B_Glas', 'v2_glass_green', 0.3, alpha=True, tint=(0.8, 0.9, 0.85))
blk    = T('B_Blk', 'v2_plastic_black', 0.25)
silv   = T('B_Sil', 'v2_steel', 0.4)
wht    = T('B_Wht', 'v2_plastic_white', 0.3)
red_e  = mat('B_RBC', (0.75, 0.12, 0.12), 0.5)

# Lungs (pair + trachea)
P = [ico(0.13, (-0.10, 0, 0.16), lung_t, 1, (0.85, 0.7, 1.25)),
     ico(0.12, ( 0.10, 0, 0.15), lung_t, 1, (0.80, 0.7, 1.15)),
     ico(0.06, (-0.10, 0, 0.28), lung_t, 0, (0.9, 0.7, 0.7)),
     ico(0.055, ( 0.10, 0, 0.26), lung_t, 0, (0.9, 0.7, 0.7)),
     cyl(0.018, 0.16, (0, 0, 0.36), m=T('B_Trach', 'v4_bone', 0.3, tint=(0.85, 0.75, 0.65)), seg=8),
     cyl(0.012, 0.08, (-0.04, 0, 0.26), (0, 0, R(35)), T('B_Bron', 'v4_bone', 0.3, tint=(0.85, 0.75, 0.65)), 6),
     cyl(0.012, 0.08, ( 0.04, 0, 0.25), (0, 0, R(-35)), T('B_Bron', 'v4_bone', 0.3, tint=(0.85, 0.75, 0.65)), 6)]
simple('Lungs', P, 'anatomy', 'pair of lungs with trachea, ~32 cm tall, ~28 cm across. Origin at the base of the lower lobes, trachea up +Z. Faces -Y.')

# Stomach (J shape)
P = [ico(0.09, (0, 0, 0.10), stom, 1, (1.15, 0.8, 0.9)),
     ico(0.07, (0.06, 0.02, 0.16), stom, 1, (0.9, 0.7, 0.85)),
     cyl(0.025, 0.10, (-0.04, 0, 0.20), (0, 0, R(25)), stom, 8),
     cyl(0.02, 0.06, (0.10, 0.02, 0.08), (0, R(50), 0), stom, 6)]
simple('Stomach', P, 'anatomy', 'stomach, ~22 cm, J-shape, cardia up and slightly -X, pylorus toward +X. Origin at the base.')

# Eye (whole)
P = [ico(0.024, (0, 0, 0.024), sclera, 2),
     ico(0.012, (0, -0.018, 0.024), iris, 1, (1.0, 0.5, 1.0)),
     ico(0.006, (0, -0.022, 0.024), pupil, 0)]
simple('Eye', P, 'anatomy', 'eyeball, 24 mm, looks toward -Y. Origin at the base. Scale 8-12 for a hero close-up.')

# Eye cutaway
P = [ico(0.024, (0, 0, 0.024), sclera, 2),
     ico(0.018, (0, 0, 0.024), T('B_Humor', 'v2_water_blue', 0.2, tint=(0.85, 0.9, 0.85), alpha=True), 1),
     ico(0.012, (0, -0.016, 0.024), iris, 1, (1.0, 0.45, 1.0)),
     ico(0.006, (0, -0.020, 0.024), pupil, 0),
     # cut plane: a flat disc on +Y so the interior shows from a typical camera (-Y-ish is front; show cut on +X)
     ]
# actually clip is hard; use a half-ish: place a darker inner wall on +X
P.append(cyl(0.023, 0.002, (0.012, 0, 0.024), (0, R(90), 0), T('B_Ret', 'v4_lung', 0.3), 10))
simple('Eye_Cutaway', P, 'anatomy', 'eyeball with a cut face toward +X showing iris, pupil and inner humor, 24 mm. Looks toward -Y. Scale 8-12 for a close-up. Origin at the base.')

# Cell
P = [ico(0.05, (0, 0, 0.05), cell_t, 2, (1.15, 1.0, 0.9)),
     ico(0.016, (0.008, -0.004, 0.05), nuc, 1),
     ico(0.006, (-0.02, 0.01, 0.055), T('B_Mit', 'v4_heart', 0.2, tint=(0.8, 0.4, 0.25)), 0, (1.4, 0.8, 0.8)),
     ico(0.005, (0.02, 0.015, 0.04), T('B_Mit', 'v4_heart', 0.2, tint=(0.8, 0.4, 0.25)), 0, (1.3, 0.8, 0.8))]
simple('Cell', P, 'science', 'animal cell with nucleus and mitochondria, 10 cm (schematic, not to scale). Origin at the base. Scale down for a microscopic field of many cells.')

# Virus
P = [ico(0.04, (0, 0, 0.05), vir_t, 1)]
for i in range(10):
    a = i * 2.3; b = 0.6 + (i % 3) * 0.5
    x, y, z = 0.045*math.sin(a)*math.cos(b), 0.045*math.cos(a)*math.cos(b), 0.05+0.045*math.sin(b)
    P.append(cyl(0.004, 0.03, (x*0.6, y*0.6, z), (R(90-math.degrees(b)), 0, R(math.degrees(a))), vir_t, 5))
    P.append(ico(0.008, (x, y, z), vir_t, 0))
simple('Virus', P, 'science', 'spiky virus particle, 10 cm schematic. Origin at the base. Duplicate and tint for a outbreak field.')

# Bacterium (rod)
P = [cyl(0.018, 0.10, (0, 0, 0.02), (0, R(90), R(15)), T('B_Bac', 'v4_cell', 0.3, tint=(0.55, 0.7, 0.35)), 8),
     ico(0.018, (-0.05, 0.01, 0.02), T('B_Bac', 'v4_cell', 0.3, tint=(0.55, 0.7, 0.35)), 0),
     ico(0.018, ( 0.05, -0.01, 0.02), T('B_Bac', 'v4_cell', 0.3, tint=(0.55, 0.7, 0.35)), 0),
     cyl(0.002, 0.06, (0.08, -0.02, 0.03), (0, R(60), 0), T('B_Flag', 'v2_plastic_grey', 0.1), 5)]
simple('Bacterium', P, 'science', 'rod-shaped bacterium with a flagellum, 12 cm schematic, long axis along X. Origin at the base.')

# DNA helix (two strands + rungs)
P = []
for i in range(14):
    a = i * 0.55
    z = 0.015 + i * 0.018
    x1, y1 = 0.028*math.cos(a), 0.028*math.sin(a)
    x2, y2 = 0.028*math.cos(a+math.pi), 0.028*math.sin(a+math.pi)
    P.append(ico(0.008, (x1, y1, z), dna_a, 0))
    P.append(ico(0.008, (x2, y2, z), dna_b, 0))
    if i % 2 == 0:
        P.append(cyl(0.003, 0.056, (0, 0, z), (R(90), 0, R(math.degrees(a)+90)), wht, 5))
simple('DNA', P, 'science', 'DNA double helix, 26 cm tall schematic. Origin at the base, helix up +Z. Scale 2-4 for a hero shot.')

# Red blood cell
P = [torus(0.03, 0.011, (0, 0, 0.012), m=red_e, seg=12, rseg=6)]
simple('Blood_Cell', P, 'science', 'red blood cell (biconcave disc), 7 cm schematic. Origin at the base. Scatter many for a bloodstream shot.')

# Thermometer
P = [cyl(0.006, 0.14, (0, 0, 0.09), m=wht, seg=8),
     ico(0.012, (0, 0, 0.016), T('B_Bulb', 'v2_plastic_red', 0.1), 1),
     cyl(0.002, 0.10, (0, 0, 0.08), m=T('B_Hg', 'v2_plastic_red', 0.1), seg=5),
     cube((0.008, 0.001, 0.08), (0.007, 0, 0.10), m=blk)]
simple('Thermometer', P, 'prop', 'oral/medical thermometer, 16 cm, bulb at the base, standing up +Z. Rotate 90 for a held shot. Origin at the base.')

# Microscope
P = [cube((0.16, 0.20, 0.03), (0, 0, 0.015), m=blk, bevel=0.006),
     cyl(0.03, 0.18, (0, 0.04, 0.12), m=blk, seg=8),
     cyl(0.04, 0.06, (0, 0.04, 0.24), m=silv, seg=8),
     cyl(0.018, 0.08, (0, 0.04, 0.30), m=blk, seg=8),
     cyl(0.025, 0.03, (0, 0.04, 0.35), m=silv, seg=8),
     cube((0.10, 0.10, 0.008), (0, -0.04, 0.10), m=silv),
     cube((0.04, 0.04, 0.004), (0, -0.04, 0.112), m=glass)]
simple('Microscope', P, 'prop', 'student microscope, 36 cm, eyepiece up, stage toward -Y. Origin at the base. Pair with Cell / Virus on the stage (scaled down).')

items = default_items()
for it in items:
    if it.get('label') in ('Eye', 'Eye_Cutaway', 'Blood_Cell', 'Thermometer'):
        it['view'] = (0.15, -0.25, 0.12)
    elif it.get('label') in ('Cell', 'Virus', 'Bacterium'):
        it['view'] = (0.25, -0.4, 0.15)
    elif it.get('label') == 'Microscope':
        it['view'] = (0.4, -0.7, 0.25)
finish_pack(PACK, items,
    'Realistic low-poly: Body and Science',
    'Lungs, stomach, eye and eye cutaway, a schematic cell, virus, bacterium, DNA helix, red blood cell, thermometer and microscope. Same faceted crunchy PS1 look. Pair with real_anatomy (Skull, Brain, Heart, Body_Xray) for body explainers. Organs are roughly life-size; cells and DNA are schematic (scale them to the shot).',
    usage=[
        "lungs = V.append_asset('real_body_science', 'Lungs')",
        "eye = V.append_asset('real_body_science', 'Eye'); eye.scale = (10, 10, 10)",
        "cell = V.append_asset('real_body_science', 'Cell')  # schematic, not to scale",
    ],
    cols=4, res=180)
print('PACK_BODY_DONE')
