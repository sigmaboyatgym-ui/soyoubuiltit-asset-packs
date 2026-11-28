# Cheap space / sky props: planet, rocket, astronaut, satellite, telescope.
import sys, math; sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
reset(); PACK = 'real_space'

earth = T('SP_Earth', 'v4_earth', 1.0)
moon  = T('SP_Moon', 'v4_moon', 1.0)
wht   = T('SP_Wht', 'v2_plastic_white', 0.3)
blk   = T('SP_Blk', 'v2_plastic_black', 0.25)
silv  = T('SP_Sil', 'v2_steel', 0.4)
gold  = T('SP_Gold', 'v4_gold', 0.3)
red   = T('SP_Red', 'v2_paint_red', 0.3)
orng  = T('SP_Or', 'v2_plastic_red', 0.3, tint=(1.0, 0.45, 0.1), emit=1.4)
navy  = T('SP_Navy', 'v2_paint_navy', 0.4)
vis   = T('SP_Vis', 'v2_chrome', 0.2, tint=(0.4, 0.7, 0.8), emit=0.3)
wood  = T('SP_Wood', 'v2_wood_oak', 0.5)

# Planet Earth (1 m globe — scale up in the sky)
simple('Planet_Earth', [ico(0.50, (0, 0, 0.50), earth, 2)], 'sky',
       'Earth globe, 1 m diameter. Origin at the base. Scale 8-20 and hang it in the sky, or keep at 1 m on a desk for a classroom shot.')

simple('Planet_Moon', [ico(0.27, (0, 0, 0.27), moon, 2)], 'sky',
       'Moon globe, 54 cm diameter (about 0.27x Earth if you use both at these sizes). Origin at the base. Scale to match the shot.')

# Rocket (standing, ~1.6 m display-size, scale up for a launch)
P = [cyl(0.12, 0.90, (0, 0, 0.70), m=wht, seg=10, r2=0.10),
     cyl(0.10, 0.28, (0, 0, 1.22), m=wht, seg=10, r2=0.02),  # nose
     cyl(0.13, 0.20, (0, 0, 0.30), m=red, seg=10),
     # fins
     *[cube((0.04, 0.18, 0.22), (math.cos(a)*0.16, math.sin(a)*0.16, 0.22), rot=(0, 0, R(math.degrees(a))), m=red, bevel=0.004) for a in (0, 2.09, 4.19)],
     # windows
     ico(0.03, (0, -0.11, 0.85), vis, 0),
     # fire
     cyl(0.08, 0.20, (0, 0, 0.10), m=orng, seg=6, r2=0.02)]
simple('Rocket', P, 'vehicle', 'display rocket, 1.4 m tall, nose +Z, fins at the base, a little exhaust at z=0. Origin at the base. Scale 4-10 for a launch; parent to a moving empty.')

# Astronaut (static suited figure, T-ish stand, not a full rig)
# ~1.8 m, visor faces -Y
P = []
# legs
P += [cyl(0.07, 0.42, ( 0.10, 0, 0.28), m=wht, seg=8), cyl(0.07, 0.42, (-0.10, 0, 0.28), m=wht, seg=8)]
P += [ico(0.08, ( 0.10, 0.02, 0.07), wht, 0, (1.1, 1.3, 0.6)), ico(0.08, (-0.10, 0.02, 0.07), wht, 0, (1.1, 1.3, 0.6))]
# torso
P.append(cube((0.36, 0.24, 0.48), (0, 0, 0.75), m=wht, bevel=0.03))
P.append(cube((0.16, 0.06, 0.20), (0, -0.14, 0.72), m=navy, bevel=0.01))  # chest pack
# backpack
P.append(cube((0.28, 0.14, 0.36), (0, 0.18, 0.78), m=wht, bevel=0.02))
# helmet
P.append(ico(0.14, (0, 0, 1.14), wht, 1))
P.append(ico(0.11, (0, -0.06, 1.14), vis, 1, (1.0, 0.5, 0.85)))
# arms slightly out
P += [cyl(0.055, 0.38, ( 0.26, 0, 0.70), (0, 0, R(-20)), wht, 7),
      cyl(0.055, 0.38, (-0.26, 0, 0.70), (0, 0, R(20)), wht, 7),
      ico(0.06, ( 0.38, 0, 0.50), wht, 0), ico(0.06, (-0.38, 0, 0.50), wht, 0)]
simple('Astronaut', P, 'character', 'static spacesuit figure, 1.8 m, visor faces -Y, not a rigged character (no V.pose). Origin at the base. For a floating shot, rotate and hide the sense of gravity; for a walk-on, stand it on a surface.')

# Satellite
P = [cube((0.30, 0.30, 0.20), (0, 0, 0.20), m=silv, bevel=0.01),
     cube((0.70, 0.02, 0.40), (0.55, 0, 0.20), m=navy, bevel=0.004),
     cube((0.70, 0.02, 0.40), (-0.55, 0, 0.20), m=navy, bevel=0.004),
     cyl(0.04, 0.16, (0, 0, 0.38), m=gold, seg=8),
     cyl(0.12, 0.02, (0, 0, 0.48), m=silv, seg=8)]
simple('Satellite', P, 'prop', 'box satellite with two solar panels along X, 1.6 m wide, dish up +Z. Origin at the base of the bus. Hang it in the sky next to Planet_Earth.')

# Telescope (backyard / observatory)
P = [cyl(0.06, 0.50, (0, 0, 0.55), (R(-40), 0, 0), silv, 10),
     cyl(0.07, 0.06, (0, -0.18, 0.38), (R(-40), 0, 0), silv, 10),
     cyl(0.025, 0.08, (0, 0.16, 0.72), (R(-40), 0, 0), blk, 8),
     # mount
     cube((0.08, 0.08, 0.36), (0, 0, 0.22), m=wht, bevel=0.006),
     cube((0.36, 0.36, 0.04), (0, 0, 0.04), m=wht, bevel=0.006),
     cyl(0.04, 0.08, (0, 0.12, 0.38), (R(90), 0, 0), silv, 8)]
simple('Telescope', P, 'prop', 'backyard telescope on a mount, 0.75 m, tube pointed up and toward -Y. Origin at the base. Pair with Moon or Planet_Earth in the sky.')

items = default_items()
for it in items:
    if it.get('label') in ('Planet_Earth', 'Rocket', 'Astronaut'):
        it['view'] = (1.4, -2.0, 0.6)
    elif it.get('label') == 'Satellite':
        it['view'] = (1.2, -1.6, 0.5)
finish_pack(PACK, items,
    'Realistic low-poly: Space',
    'Earth and Moon globes, a display rocket, a static astronaut figure, a satellite and a backyard telescope. Same faceted crunchy PS1 look. The astronaut is a posed prop, not a rigged character. Scale the planets and rocket up for sky / launch shots.',
    usage=[
        "earth = V.append_asset('real_space', 'Planet_Earth'); earth.location = (0, 8, 6); earth.scale = (12, 12, 12)",
        "rocket = V.append_asset('real_space', 'Rocket')  # scale 6-10 for a launch, origin at the base",
        "astro = V.append_asset('real_space', 'Astronaut')  # static prop, visor faces -Y",
    ],
    cols=3, res=180)
print('PACK_SPACE_DONE')
