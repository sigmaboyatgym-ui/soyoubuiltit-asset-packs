# Realistic low-poly kid's bedroom: bed, nightstand + lamp, desk, toys, posters, night window, rug.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from envkit import *
reset(); PACK = 'real_kidsbedroom'
carpet = T('KB_Carpet', 'v3_carpet_beige', 1.2); wallm = T('KB_Wall', 'v3_paint_kidwall', 1.2); stars = T('KB_Stars', 'v3_wall_stars', 0.8); trim = T('KB_Trim', 'v3_paint_trim', 1)
pine = T('KB_Pine', 'v3_wood_pine', 0.7); white = T('KB_White', 'v2_wood_white', 0.7); blanket = T('KB_Blanket', 'v3_bed_dots', 0.6); sheet = T('KB_Sheet', 'v3_sheet_white', 0.6)
blue = T('KB_Blue', 'v3_blanket_blue', 0.6); night = T('KB_NightGlass', 'v3_glass_tint', 1); shade = T('KB_Shade', 'v3_lamp_shade', 0.4); bulb = emit_mat('KB_Bulb', (1, 0.8, 0.55), 2.5)
red = T('KB_Red', 'v2_plastic_red', 0.2); yel = T('KB_Yellow', 'v2_plastic_yellow', 0.2); grn = T('KB_Green', 'v2_plastic_green', 0.2); blu = T('KB_PBlue', 'v2_plastic_blue', 0.2)
org = T('KB_Orange', 'v3_toy_orange', 0.2); blk = T('KB_Black', 'v2_plastic_black', 0.2); paper = T('KB_Paper', 'v2_paper', 0.3); steel = T('KB_Steel', 'v2_steel', 0.3)
plush = T('KB_Plush', 'v2_fur_golden', 0.2); plush_l = T('KB_PlushLight', 'v2_paint_cream', 0.3); moon = emit_mat('KB_Moon', (0.75, 0.82, 1.0), 1.0)
simple('KB_Floor', [floor_slab(4, 4, carpet, 0.05)], 'structure', '4 x 4 m carpet floor, top z=0', origin=(0, 0, 0))
simple('KB_Wall', wall(4, 2.5, wallm, t=0.12, base_m=trim), 'structure', '4 m painted wall 2.5 m with baseboard')
simple('KB_Wall_Stars', wall(4, 2.5, stars, t=0.12, base_m=trim), 'structure', '4 m star-wallpaper wall')
P = wall(4, 2.5, wallm, t=0.12, hole=(-0.6, 0.6, 0.9, 2.0), base_m=trim) + window_frame(-0.6, 0.6, 0.9, 2.0, 0.12, trim, night, sill_m=trim)
P += [fit_uv(cube((1.1, 0.004, 0.0), (0, 0.04, 1.45), m=night)) for _ in ()]
P += [cube((0.34, 0.03, 1.15), (s * 0.78, -0.1, 1.48), m=blue) for s in (-1, 1)]
P.append(seg((-1.0, -0.1, 2.1), (1.0, -0.1, 2.1), 0.01, m=steel, sides=6)); P.append(cyl(0.06, 0.01, (0.3, 0.06, 1.75), (R(90), 0, 0), moon, 10))
simple('KB_Wall_Window_Night', P, 'structure', '4 m wall with night window (dark glass, moon glow), blue curtains')
# bed: single 1.0 x 2.0, mattress top z=0.52, headboard toward +Y
P = [cube((1.04, 2.04, 0.2), (0, 0, 0.2), m=pine, bevel=0.01), cube((1.04, 0.06, 0.9), (0, 1.02, 0.55), m=pine, bevel=0.015), cube((1.04, 0.05, 0.5), (0, -1.02, 0.3), m=pine, bevel=0.012)]
P += [cyl(0.03, 0.12, (sx * 0.48, sy * 0.98, 0.06), m=pine, seg=6) for sx in (-1, 1) for sy in (-1, 1)]
P += [cube((0.96, 1.96, 0.2), (0, 0, 0.4), m=sheet, bevel=0.03, bseg=2), cube((1.06, 1.45, 0.06), (0, -0.25, 0.5), m=blanket, bevel=0.02, bseg=2),
      cube((1.07, 0.18, 0.08), (0, 0.44, 0.52), m=blanket, bevel=0.03, bseg=2), cube((0.62, 0.36, 0.12), (0, 0.76, 0.56), m=sheet, bevel=0.05, bseg=2)]
for s in (-1, 1): P.append(cube((0.03, 1.45, 0.22), (s * 0.545, -0.25, 0.39), m=blanket))
simple('Kid_Bed', P, 'furniture', 'single bed 1 x 2 m: blanket top z~0.53, pillow at +Y (y~0.76). Lie a cat on it at z=0.53')
# sleeper variant: bare made bed (sheet on mattress, flat pillow) + a separate rounded blanket that goes OVER a lying character
P = [cube((1.04, 2.04, 0.2), (0, 0, 0.2), m=pine, bevel=0.01), cube((1.04, 0.06, 0.9), (0, 1.02, 0.55), m=pine, bevel=0.015), cube((1.04, 0.05, 0.5), (0, -1.02, 0.3), m=pine, bevel=0.012)]
P += [cyl(0.03, 0.12, (sx * 0.48, sy * 0.98, 0.06), m=pine, seg=6) for sx in (-1, 1) for sy in (-1, 1)]
P += [cube((0.96, 1.96, 0.2), (0, 0, 0.4), m=sheet, bevel=0.03, bseg=2), cube((0.6, 0.34, 0.07), (0, 0.78, 0.535), m=sheet, bevel=0.03, bseg=2)]
simple('Kid_Bed_Sleeper', P, 'furniture', 'same bed, no blanket: mattress top z=0.50, flat pillow top z=0.57 at y=+0.78. Lay a character in pose lie_sleep at z=0.50 (the pose rests its back on z=0; Kid_Girl: root at bed y-0.15 puts her head on the pillow), then add Blanket_Over')
bl = []
prof = [(-0.53, 0.0), (-0.53, 0.06), (-0.5, 0.13), (-0.38, 0.22), (-0.15, 0.27), (0.15, 0.27), (0.38, 0.22), (0.5, 0.13), (0.53, 0.06), (0.53, 0.0)]
o = extrude_profile([(x, z * 1.15) for x, z in prof], 1.36, blanket)
bl.append(o)
for s_ in (-1, 1): bl.append(cube((1.08, 0.08, 0.05), (0, s_ * 0.0, 0), m=blanket) if False else None)
bl = [b for b in bl if b is not None]
bl.append(cube((0.8, 0.12, 0.035), (0, 0.66, 0.305), m=sheet, bevel=0.012))
blo = simple('Blanket_Over', bl, 'decor', 'rounded blanket 1.06 x 1.36 m, 0.31 m high, sheet fold at +Y. Put it on Kid_Bed_Sleeper at bed (x, y-0.3, 0.47) to cover a sleeping kid from the feet to the shoulders')
P = cabinet(0.45, 0.4, 0.5, white, white, steel, doors=1, drawer=True, toe=0.04)
simple('Nightstand', P, 'furniture', 'white nightstand, top z=0.5')
P = [cyl(0.07, 0.02, (0, 0, 0.01), m=yel, seg=10), cyl(0.012, 0.2, (0, 0, 0.12), m=yel, seg=6), cyl(0.12, 0.15, (0, 0, 0.27), m=shade, seg=10, r2=0.08), ball(0.03, (0, 0, 0.23), m=bulb, seg=8, rings=5)]
simple('Night_Lamp', P, 'lighting', 'kid lamp 0.35 m; warm emissive bulb at z=0.23 (add a point light there)')
P = [cube((1.1, 0.55, 0.03), (0, 0, 0.7), m=white, bevel=0.004)] + leg4(1.1, 0.55, 0.685, 0.02, white, 0.04, sides=4)
P += [cube((0.3, 0.22, 0.01), (-0.2, -0.05, 0.72), rot=(0, 0, R(10)), m=paper), cyl(0.04, 0.1, (0.38, 0.12, 0.765), m=blu, seg=8)]
for i, c in enumerate((red, yel, grn, blu)): P.append(cyl(0.004, 0.16, (0.38 + 0.01 * (i - 1.5), 0.12, 0.84), rot=(R(6 * (i - 1.5)), 0, 0), m=c, seg=5))
simple('Kid_Desk', P, 'furniture', '1.1 m kid desk with drawing paper + pencil cup, top z=0.715')
P = [cube((0.38, 0.38, 0.03), (0, 0, 0.42), m=red, bevel=0.01), cube((0.36, 0.03, 0.32), (0, 0.17, 0.62), m=red, bevel=0.01)] + leg4(0.38, 0.38, 0.41, 0.015, steel, 0.03, sides=5)
simple('Kid_Chair', P, 'furniture', 'red kid chair, seat z=0.435')
P = [cube((0.8, 0.45, 0.4), (0, 0, 0.2), m=blu, bevel=0.015), cube((0.82, 0.47, 0.04), (0, 0, 0.42), m=blu, bevel=0.01), cube((0.3, 0.02, 0.06), (0, -0.234, 0.3), m=yel)]
simple('Toy_Chest', P, 'furniture', 'blue toy chest 0.8 m, lid top z=0.44')
P = []
for i, (c, x, y, z) in enumerate(((red, 0, 0, 0), (yel, 0.085, 0.01, 0), (grn, 0.04, 0.0, 0.08), (blu, 0.17, -0.03, 0), (org, 0.13, -0.02, 0.08))):
    P.append(cube((0.08, 0.08, 0.08), (x, y, z + 0.04), rot=(0, 0, R(7 * i)), m=c, bevel=0.006))
simple('Toy_Blocks', P, 'toy', 'stack of 8 cm toy blocks')
P = [ball(0.11, (0, 0, 0.11), m=red, seg=12, rings=8), torus(0.11, 0.006, (0, 0, 0.11), (R(90), 0, 0), yel, 16, 4)]
simple('Toy_Ball', P, 'toy', '22 cm play ball')
P = [cube((0.3, 0.14, 0.12), (0, 0, 0.11), m=red, bevel=0.015), cube((0.16, 0.12, 0.08), (0.03, 0, 0.2), m=red, bevel=0.012), cube((0.1, 0.122, 0.06), (0.05, 0, 0.2), m=T('KB_CarGlass', 'v3_glass_tint', 1))]
for sx in (-0.1, 0.1):
    for sy in (-0.075, 0.075): P += [cyl(0.04, 0.025, (sx, sy, 0.045), (R(90), 0, 0), blk, 10)]
simple('Toy_Truck', P, 'toy', '30 cm toy truck')
P = [ball(0.09, (0, 0, 0.09), m=plush, seg=10, rings=7, scale=(1, 0.9, 1)), ball(0.07, (0, -0.02, 0.22), m=plush, seg=10, rings=7)]
for s in (-1, 1): P += [ball(0.028, (s * 0.055, -0.01, 0.285), m=plush, seg=8, rings=5), ball(0.033, (s * 0.09, -0.05, 0.06), m=plush, seg=8, rings=5), ball(0.033, (s * 0.07, -0.06, 0.13), m=plush, seg=8, rings=5),
                        ball(0.009, (s * 0.025, -0.083, 0.235), m=blk, seg=6, rings=4)]
P += [ball(0.03, (0, -0.08, 0.205), m=plush_l, seg=8, rings=5), ball(0.009, (0, -0.108, 0.215), m=blk, seg=6, rings=4)]
simple('Teddy_Bear', P, 'toy', '30 cm teddy bear (sitting)')
for nm, tex in (('Poster_Space', 'v3_poster_space'), ('Poster_Dino', 'v3_poster_dino'), ('Poster_Ball', 'v3_poster_ball')):
    simple(nm, [fit_uv(cube((0.45, 0.006, 0.6), (0, 0, 0.3), m=T('KB_' + nm, tex, 1)))], 'decor', '45 x 60 cm poster (hang flat on a wall, back at y=+0.003)')
P = [cube((0.8, 0.3, 0.02), (0, 0, z), m=white) for z in (0.01, 0.4, 0.8)] + [cube((0.02, 0.3, 0.82), (s * 0.39, 0, 0.41), m=white) for s in (-1, 1)]
rr = random.Random(9)
for z in (0.02, 0.41):
    x = -0.36
    while x < 0.3:
        w = rr.uniform(0.03, 0.06); h = rr.uniform(0.18, 0.3)
        P += book(w, 0.2, h, rr.choice([red, yel, grn, blu, org]), paper, (x + w / 2, -0.02, z)); x += w + 0.004
P += [cube((0.08, 0.08, 0.08), (0.25, -0.03, 0.85), m=yel, bevel=0.006)]
simple('Kid_Bookshelf', P, 'furniture', '0.8 m low white bookshelf with picture books')
r = cyl(0.8, 0.012, (0, 0, 0.006), m=T('KB_Rug', 'v3_rug_kids', 1), seg=20); fit_uv(r, 'xy')
simple('Rug_Round', [r], 'decor', '1.6 m round play rug')
P = [ball(0.12, (0, 0, 0.12), m=T('KB_Globe', 'v2_plastic_blue', 0.2), seg=12, rings=8), torus(0.135, 0.006, (0, 0, 0.12), (0, R(23), 0), steel, 16, 4)]
simple('Night_Light_Globe', P, 'lighting', 'globe night-light, 25 cm')
finish(PACK)
