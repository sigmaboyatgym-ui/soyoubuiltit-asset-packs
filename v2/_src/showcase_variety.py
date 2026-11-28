"""1080x1920 genre montage from pack preview sheets (no Blender)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, json

R = '/workspace/assets_v2/'
OUT = R + 'showcase/variety_genres.png'
os.makedirs(R + 'showcase', exist_ok=True)
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
title_f = ImageFont.truetype(FB, 46)
sub_f = ImageFont.truetype(FR, 22)
lab_f = ImageFont.truetype(FB, 28)
tiny_f = ImageFont.truetype(FR, 16)

# genre, pack, caption
CELLS = [
    ('Pets & animals', 'real_pets_gear', 'cats, dogs, litter, cat tree, toys'),
    ('Home & everyday', 'real_kitchen', 'kitchen, bathroom, bedroom, TV, phone'),
    ('Body & science', 'real_body_science', 'brain, heart, lungs, cells, DNA'),
    ('Nature', 'real_nature', 'trees, rocks, beach, water'),
    ('Weather & sky', 'real_weather_fx', 'rain, snow, lightning, sun, moon'),
    ('City & cars', 'real_street_night', 'streets, sedan, night, hydrants'),
    ('School', 'real_school', 'desk, chalkboard, backpack, locker'),
    ('Work / office', 'real_office', 'desk, laptop, cubicle, whiteboard'),
    ('Hospital', 'real_hospital', 'bed, gurney, IV, wheelchair'),
    ('Apocalypse', 'real_apocalypse_extras', 'survivors, soldier, barricade, tent'),
    ('Action & heist', 'real_weapons_props', 'guns, robbers, zombies, FX'),
    ('Space', 'real_space', 'Earth, rocket, astronaut, telescope'),
]

W, H = 1080, 1920
BG = (16, 18, 26)
CARD = (28, 31, 44)
GOLD = (255, 200, 60)
WHITE = (240, 236, 228)
MUTED = (160, 165, 180)

im = Image.new('RGB', (W, H), BG)
dr = ImageDraw.Draw(im)

# header
dr.text((48, 36), 'SO YOU BUILT IT', font=sub_f, fill=GOLD)
dr.text((48, 68), 'Realistic low-poly library', font=title_f, fill=WHITE)

# count
npacks = len([p for p in os.listdir(R) if p.startswith('real_') and os.path.isdir(os.path.join(R,p)) and os.path.exists(os.path.join(R,p,'assets.json'))])
na = 0
for p in os.listdir(R):
    aj = os.path.join(R, p, 'assets.json')
    if p.startswith('real_') and os.path.exists(aj):
        na += len(json.load(open(aj)))
dr.text((48, 128), f'{npacks} realistic packs  ·  {na} assets  ·  same PS1 crunchy style', font=sub_f, fill=MUTED)

cols, rows = 3, 4
pad_x, pad_y = 36, 24
top = 180
bottom = 70
grid_h = H - top - bottom
cell_w = (W - pad_x * (cols + 1)) // cols
cell_h = (grid_h - pad_y * (rows - 1)) // rows
label_h = 70
img_h = cell_h - label_h - 16

def load_preview(pack):
    for name in (f'preview_{pack}.png', 'preview.png'):
        path = os.path.join(R, pack, name)
        if os.path.exists(path):
            return Image.open(path).convert('RGB')
    return None

for i, (title, pack, cap) in enumerate(CELLS):
    r, c = divmod(i, cols)
    x = pad_x + c * (cell_w + pad_x)
    y = top + r * (cell_h + pad_y)
    dr.rounded_rectangle((x, y, x + cell_w, y + cell_h), 18, fill=CARD)
    prev = load_preview(pack)
    if prev:
        # center-crop to fit img area
        box = (x + 8, y + 8, x + cell_w - 8, y + 8 + img_h)
        bw, bh = box[2]-box[0], box[3]-box[1]
        pw, ph = prev.size
        scale = max(bw / pw, bh / ph)
        nw, nh = int(pw * scale), int(ph * scale)
        prev = prev.resize((nw, nh), Image.LANCZOS)
        cx, cy = (nw - bw)//2, max(0, (nh - bh)//2)
        prev = prev.crop((cx, cy, cx+bw, cy+bh))
        # rounded paste
        mask = Image.new('L', (bw, bh), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, bw-1, bh-1), 12, fill=255)
        im.paste(prev, (box[0], box[1]), mask)
    tx, ty = x + 14, y + 8 + img_h + 8
    dr.text((tx, ty), title, font=lab_f, fill=GOLD)
    dr.text((tx, ty + 32), cap, font=tiny_f, fill=MUTED)

dr.text((48, H - 48), 'Use INDEX.md for which pack to load for a given video type.', font=tiny_f, fill=MUTED)
im.save(OUT, quality=92, optimize=True)
print('WROTE', OUT, im.size)
