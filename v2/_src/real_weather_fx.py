# Weather and sky FX: rain, snow, lightning, sun, moon, clouds, puddle.
import sys, math; sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
reset(); PACK = 'real_weather_fx'

rain_t = T('W_Rain', 'v4_rain', 0.8, alpha=True)
snow_t = T('W_Snow', 'v4_snow', 0.5)
lght   = T('W_Bolt', 'v4_lightning', 1.0, alpha=True, emit=6.0)
stars  = T('W_Stars', 'v4_stars', 1.0, emit=1.2)
sun_t  = T('W_Sun', 'v4_sun', 1.0, emit=8.0)
moon_t = T('W_Moon', 'v4_moon', 1.0, emit=0.4)
cloudc = T('W_Cloud', 'v2_plastic_white', 0.6, tint=(0.92, 0.93, 0.95))
stormc = T('W_Storm', 'v2_plastic_grey', 0.5, tint=(0.45, 0.46, 0.50))
pud    = T('W_Pud', 'v2_water_blue', 0.6, tint=(0.3, 0.4, 0.45), alpha=True)
ice    = T('W_Ice', 'v4_snow', 0.4, tint=(0.75, 0.85, 0.92))

# Rain curtain (vertical card, alpha streaks)
P = [cube((1.00, 0.02, 1.60), (0, 0, 0.80), m=rain_t)]
simple('Rain_Curtain', P, 'fx', '1 x 1.6 m rain streak card (alpha). Place between camera and subject, stack 2-3 at different Y and scale X for a downpour. Origin at the base.')

# Snow flakes (scattered cards + dots)
P = []
Rgen = __import__('random').Random(7)
for i in range(18):
    x = (i * 0.17) % 0.9 - 0.45
    y = ((i * 0.31) % 0.6) - 0.3
    z = 0.15 + (i * 0.23) % 1.2
    s = 0.018 + (i % 3) * 0.008
    P.append(ico(s, (x, y, z), snow_t, 0))
simple('Snow_Flakes', P, 'fx', 'cluster of 18 snowflakes in a 0.9 x 0.6 x 1.3 m volume. Duplicate, rotate and offset in Y for a snowfall. Origin at the base of the volume.')

# Snow drift
P = [ico(0.35, (0, 0, 0.10), snow_t, 1, (1.8, 1.1, 0.45)),
     ico(0.20, (0.25, 0.05, 0.08), snow_t, 0, (1.2, 1.0, 0.4))]
simple('Snow_Drift', P, 'fx', 'snow bank, 20 cm tall, 1.2 m across. Line these along a curb or porch. Origin at the base.')

# Lightning bolt (alpha card + glow)
P = [cube((0.35, 0.02, 1.40), (0, 0, 0.70), m=lght),
     cube((0.08, 0.02, 1.40), (0, 0, 0.70), m=mat('W_Glow', (0.6, 0.75, 1.0), 0.5, emit=4.0))]
simple('Lightning', P, 'fx', '1.4 m lightning bolt card (emissive, alpha). Place in the sky behind a window or over a street, flashlight the scene for one frame. Origin at the base of the bolt.')

# Sun disc
P = [ico(0.22, (0, 0, 0.22), sun_t, 1),
     ico(0.34, (0, 0, 0.22), mat('W_Halo', (1.0, 0.85, 0.4), 0.4, emit=2.0), 1, (1, 1, 0.2))]
simple('Sun', P, 'sky', 'emissive sun disc, 44 cm (scale up to 3-8 in the sky). Origin at the centre-bottom of the disc. Parent to an empty far from the camera.')

# Moon
P = [ico(0.20, (0, 0, 0.20), moon_t, 1)]
simple('Moon', P, 'sky', 'moon disc, 40 cm (scale up in the sky). Origin at the base. Darken the sky behind it.')

# Stars backdrop
P = [cube((2.0, 0.02, 1.4), (0, 0, 0.70), m=stars)]
simple('Stars', P, 'sky', '2.0 x 1.4 m starfield card. Place far behind a night scene, facing the camera. Origin at the base.')

# Cloud
P = [ico(0.28, (0, 0, 0.18), cloudc, 1, (1.6, 1.0, 0.7)),
     ico(0.22, (0.28, 0.04, 0.16), cloudc, 1, (1.3, 1.0, 0.65)),
     ico(0.20, (-0.24, -0.02, 0.15), cloudc, 1, (1.2, 1.0, 0.6))]
simple('Cloud', P, 'sky', 'fluffy cloud, ~1 m across. Duplicate and scale, place high in the sky. Origin at the base.')

# Storm cloud
P = [ico(0.32, (0, 0, 0.16), stormc, 1, (1.8, 1.1, 0.6)),
     ico(0.24, (0.30, 0.05, 0.14), stormc, 1, (1.3, 1.0, 0.55)),
     ico(0.22, (-0.28, -0.04, 0.12), stormc, 1, (1.2, 1.0, 0.5))]
simple('Storm_Cloud', P, 'sky', 'dark storm cloud, ~1.2 m across. Hang Lightning underneath. Origin at the base.')

# Puddle
P = [ico(0.22, (0, 0, 0.008), pud, 1, (1.8, 1.2, 0.12))]
simple('Puddle', P, 'fx', 'ground puddle, 80 x 50 cm, 1 cm thick. Place on a sidewalk or floor after rain. Origin at the base.')

# Icicle
P = [cyl(0.018, 0.22, (0, 0, -0.11), m=ice, seg=6, r2=0.003)]
simple('Icicle', P, 'fx', '22 cm icicle hanging downward from z=0 (origin at the top). Array along a gutter or window frame.')

items = default_items()
for it in items:
    lab = it.get('label','')
    if lab in ('Rain_Curtain','Lightning','Stars'):
        it['view'] = (1.4, -2.0, 0.5)
    elif lab in ('Sun','Moon','Cloud','Storm_Cloud','Snow_Flakes'):
        it['view'] = (1.0, -1.6, 0.4)
finish_pack(PACK, items,
    'Realistic low-poly: Weather and Sky',
    'Rain curtain, snow flakes, snow drift, lightning, sun, moon, stars, cloud, storm cloud, puddle and icicle. Same faceted crunchy PS1 look. Cards are meant to face the camera; put rain between the camera and the set, and hang lightning under a Storm_Cloud.',
    usage=[
        "rain = V.append_asset('real_weather_fx', 'Rain_Curtain'); rain.location = (0, -0.4, 0)",
        "bolt = V.append_asset('real_weather_fx', 'Lightning'); bolt.location = (2, 4, 3)",
        "sun = V.append_asset('real_weather_fx', 'Sun'); sun.location = (4, 6, 8); sun.scale = (6, 6, 6)",
    ],
    cols=4, res=180)
print('PACK_WEATHER_DONE')
