from PIL import Image, ImageDraw, ImageFont
R = '/workspace/assets_lowpoly/'
cells = [('characters/preview_characters.png', 'Characters'), ('bunker/preview_bunker.png', 'Bunker'), ('apartment/preview_apartment.png', 'Apartment'),
         ('city/preview_city.png', 'City'), ('fx_props/preview_fx_props.png', 'FX props'), ('rig/preview_rig_demo.png', 'Lighting + vertical camera rig (demo)')]
CW, CH = 1000, 1000; P = 24; H = 110
W = P + 3 * (CW + P); HT = H + 2 * (CH + P) + P
im = Image.new('RGB', (W, HT), (16, 18, 26)); dr = ImageDraw.Draw(im)
dr.text((P, 26), 'So You Built It: low-poly 3D asset packs', font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 52), fill=(255, 200, 60))
for i, (f, t) in enumerate(cells):
    r, c = divmod(i, 3); x = P + c * (CW + P); y = H + r * (CH + P)
    dr.rounded_rectangle((x, y, x + CW, y + CH), 18, fill=(28, 31, 44))
    s = Image.open(R + f).convert('RGB'); s.thumbnail((CW - 20, CH - 20), Image.LANCZOS)
    im.paste(s, (x + (CW - s.width) // 2, y + (CH - s.height) // 2))
    if f.startswith('rig'):
        dr.text((x + 20, y + 20), t, font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30), fill=(255, 200, 60))
im.save(R + 'overview.png', optimize=True); print(im.size)
