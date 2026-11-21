from PIL import Image, ImageDraw, ImageFont
R = '/workspace/assets_realpoly/'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
packs = [('characters/preview_characters.png', 'Characters'), ('interior/preview_interior.png', 'Interior'),
         ('props/preview_props.png', 'Props'), ('exterior/preview_exterior.png', 'Exterior')]
scenes = ['test_scenes/scene_b_cat_money.png', 'test_scenes/scene_c_window_house.png', 'test_scenes/scene_e_pov_bed.png']
CW, CH = 1100, 1000; P = 24; H = 110; SW = 560; SH = 996
W = P + 2 * (CW + P) + 3 * (SW + P); HT = H + 2 * (CH + P) + P
im = Image.new('RGB', (W, HT), (16, 18, 26)); dr = ImageDraw.Draw(im)
dr.text((P, 26), 'Realpoly asset packs: low-poly + crunchy photo textures (PS1 / early-Sims cat-video look)', font=ImageFont.truetype(FB, 50), fill=(255, 200, 60))
for i, (f, t) in enumerate(packs):
    r, c = divmod(i, 2); x = P + c * (CW + P); y = H + r * (CH + P)
    dr.rounded_rectangle((x, y, x + CW, y + CH), 18, fill=(28, 31, 44))
    s = Image.open(R + f).convert('RGB'); s.thumbnail((CW - 20, CH - 20), Image.LANCZOS)
    im.paste(s, (x + (CW - s.width) // 2, y + (CH - s.height) // 2))
x0 = P + 2 * (CW + P)
dr.text((x0, H - 4), 'Test scenes (refs b, c, e)', font=ImageFont.truetype(FB, 34), fill=(255, 200, 60))
for i, f in enumerate(scenes):
    s = Image.open(R + f).convert('RGB').resize((SW, SH), Image.LANCZOS)
    im.paste(s, (x0 + i * (SW + P), H + 50))
im.save(R + 'overview.png', optimize=True); print(im.size)
