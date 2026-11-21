from PIL import Image, ImageDraw, ImageFont
R = '/workspace/assets_v2/'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
packs = ['real_characters', 'real_kitchen', 'real_bathroom', 'real_backyard', 'real_garage', 'real_office',
         'toon_characters', 'toon_classroom', 'toon_grocery', 'toon_desert', 'toon_vehicles']
sc = Image.new('RGB', (4 * 540 + 30, 960), (28, 31, 44))
for i, n in enumerate(['real_kitchen_cat', 'real_backyard_dog', 'toon_classroom', 'toon_desert']):
    sc.paste(Image.open(f'{R}showcase/{n}.png').convert('RGB').resize((540, 960), Image.LANCZOS), (i * 550, 0))
cells = [Image.open(f'{R}{p}/preview_{p}.png').convert('RGB') for p in packs] + [sc]
CW, CH = 900, 900; P = 24; H = 110; cols = 4; rows = 3
W = P + cols * (CW + P); HT = H + rows * (CH + P) + P
im = Image.new('RGB', (W, HT), (16, 18, 26)); dr = ImageDraw.Draw(im)
dr.text((P, 26), 'So You Built It: low-poly 3D asset packs v2 (11 packs, 190 assets)', font=ImageFont.truetype(FB, 52), fill=(255, 200, 60))
for i, s in enumerate(cells):
    r, c = divmod(i, cols); x = P + c * (CW + P); y = H + r * (CH + P)
    dr.rounded_rectangle((x, y, x + CW, y + CH), 18, fill=(28, 31, 44))
    s.thumbnail((CW - 20, CH - 20), Image.LANCZOS)
    im.paste(s, (x + (CW - s.width) // 2, y + (CH - s.height) // 2))
dr.text((P + 3 * (CW + P) + 20, H + 2 * (CH + P) + 14), 'Showcase scenes', font=ImageFont.truetype(FB, 30), fill=(255, 200, 60))
im.save(R + 'overview.png', optimize=True); print(im.size)
