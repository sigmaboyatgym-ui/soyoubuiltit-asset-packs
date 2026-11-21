from PIL import Image, ImageDraw, ImageFont
R = '/workspace/assets_v2/'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
packs = ['real_characters', 'real_characters2', 'real_animals', 'real_kitchen', 'real_bathroom', 'real_backyard', 'real_garage', 'real_office',
         'real_livingroom', 'real_kidsbedroom', 'real_porch', 'real_store', 'real_street_night', 'toon_characters', 'toon_classroom', 'toon_grocery', 'toon_desert', 'toon_vehicles']
sc = Image.new('RGB', (4 * 540 + 30, 960), (28, 31, 44))
for i, n in enumerate(['v3_cat_cup', 'v3_doorbell', 'v3_husky_kitten', 'v3_bedroom_night']):
    sc.paste(Image.open(f'{R}showcase/{n}.png').convert('RGB').resize((540, 960), Image.LANCZOS), (i * 550, 0))
import json
NA = sum(len(json.load(open(f'{R}{p}/assets.json'))) for p in packs)
cells = [Image.open(f'{R}{p}/preview_{p}.png').convert('RGB') for p in packs] + [sc]
CW, CH = 900, 900; P = 24; H = 110; cols = 5; rows = 4
W = P + cols * (CW + P); HT = H + rows * (CH + P) + P
im = Image.new('RGB', (W, HT), (16, 18, 26)); dr = ImageDraw.Draw(im)
dr.text((P, 26), f'So You Built It: low-poly 3D asset packs v2 ({len(packs)} packs, {NA} assets)', font=ImageFont.truetype(FB, 52), fill=(255, 200, 60))
for i, s in enumerate(cells):
    r, c = divmod(i, cols); x = P + c * (CW + P); y = H + r * (CH + P)
    dr.rounded_rectangle((x, y, x + CW, y + CH), 18, fill=(28, 31, 44))
    s.thumbnail((CW - 20, CH - 20), Image.LANCZOS)
    im.paste(s, (x + (CW - s.width) // 2, y + (CH - s.height) // 2))
r_, c_ = divmod(len(cells) - 1, cols); dr.text((P + c_ * (CW + P) + 20, H + r_ * (CH + P) + 14), 'Showcase scenes (v3)', font=ImageFont.truetype(FB, 30), fill=(255, 200, 60))
im.save(R + 'overview.png', optimize=True); print(im.size)
