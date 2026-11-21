# Realpoly asset packs ("low poly AI" / PS1 cat-video look)

Low-poly geometry with visible facets + realistic, slightly low-res photo-like textures with crunchy (Closest) pixels,
soft flat lighting, matte materials, believable real-world proportions. Built for the PolyShorts / Pixel Reels style cat
videos. **Not** the cartoon flat-colour packs in `/workspace/assets_lowpoly`.

| Pack | Assets | Contents |
|---|---|---|
| `characters/` | 5 | Cat_Tabby, Cat_Orange, Woman, Man, POV_Legs |
| `interior/` | 22 | Floor_Wood_Light, Floor_Wood_Dark, Floor_Grey, Floor_Carpet, Wall_Purple, Wall_Purple_Window, Wall_Purple_Door, Wall_Beige, Wall_Beige_Window, Wall_Brick, Door_Wood, Door_Wood_Open, Window_Curtains, Window_Plain, Bed_Queen_Beige, Bed_Queen_Tiger, Couch_Grey, Table_Coffee, Table_Dining, Nightstand, Kitchen_Counter, Rug_Grey |
| `props/` | 15 | Cardboard_Box_Open, Food_Bowl, Water_Bowl, Notebook_Paper, Money_Pile, Money_Stack, Phone, Table_Lamp, Floor_Lamp, Cat_Toy_Mouse, Cat_Toy_Wand, Yarn_Ball, Litter_Box, Mug, Throw_Pillow |
| `exterior/` | 16 | House_Suburban, Lawn_Tile, Sidewalk, Driveway, Mulch_Bed, Street, Tree_Maple, Tree_Small, Tree_Pine, Bush_Round, Bush_Row, Hedge, Porch_Step, Mailbox, Fence_Wood, Sky_Backdrop |

**58 assets total.** `overview.png` shows everything; each pack has `preview_<pack>.png` and its own README.

## Helper: `realpoly_assets.py`
```python
import sys; sys.path.insert(0, '/workspace/assets_realpoly')
import realpoly_assets as RP
cat = RP.append_asset('characters', 'Cat_Tabby', (0, 0, 0), rot_z=180)
RP.pose(cat, 'sit'); RP.look(cat, yaw=20, pitch=10)       # presets + head turn
RP.walk(cat, start=1, cycles=3)                           # keyframed walk cycle that moves the cat forward
RP.set_pixel_filter('Closest')                            # or 'Linear' to smooth all textures
RP.render_setup(scale=50)                                 # EEVEE, AgX, half-res render ...
RP.ps1_upscale('raw.png', 'frame.png')                    # ... nearest-neighbour upscale to 1080x1920 = PS1 crunch
RP.caption('frame.png', 'frame_cap.png', 'he found the rent money')   # bold yellow, black outline, lower-middle
```
`list_assets(pack)`, `append_asset`, `pose`, `look`, `walk`, `walk_pose`, `set_pixel_filter`, `render_setup`, `ps1_upscale`, `caption`.

## Test scenes (`test_scenes/`, 1080x1920)
- `scene_b_cat_money.png` - tabby on a dark floor by a grey couch with a notebook + paper and a pile of bills (ref b)
- `scene_c_window_house.png` - back of a tabby's head looking out a window at a grey house across the street (ref c)
- `scene_e_pov_bed.png` - POV from bed: legs on a tiger-print blanket, cat walking to an open wooden door, purple walls (ref e)
Each has a `_nocap.png` version and a `.blend`. Rendered at 540x960 and nearest-upscaled (the intended crunchy look).
Rebuild: `blender -b --factory-startup -t 2 -P _src/scenes.py -- b` (or c, e; add `full` for native 1080x1920).

## Textures
`textures/` holds the 76 procedural PNGs (numpy/PIL, `_src/make_tex.py`), all 128-512 px, no third-party images.

## Captions for video
Bold yellow (#FFDD00) Archivo Black, thick black outline, lower-middle (~70% height), 3-4 words per line.
