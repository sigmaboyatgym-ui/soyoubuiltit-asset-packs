# Realistic low-poly front porch: house front with door, doorbell camera, steps, porch light, packages, railing.
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from envkit import *
reset(); PACK = 'real_porch'
deck = T('PO_Deck', 'v2_deck', 1.0); siding = T('PO_Siding', 'v3_siding_blue', 1.0); trim = T('PO_Trim', 'v3_paint_trim', 1); door_m = T('PO_Door', 'v3_paint_door_red', 0.8)
brass = T('PO_Brass', 'v2_brass', 0.2); blk = T('PO_Black', 'v2_plastic_black', 0.2); conc = T('PO_Concrete', 'v2_concrete', 1.0); glass = T('PO_Glass', 'v3_glass_tint', 1)
lit = emit_mat('PO_LampGlow', (1, 0.82, 0.55), 2.5); lens_m = emit_mat('PO_CamRing', (0.3, 0.6, 1.0), 1.5); card = T('PO_Card', 'v2_cardboard', 0.5); tape = T('PO_Tape', 'v2_plastic_yellow', 0.2)
mat_m = T('PO_Mat', 'v3_doormat', 1); lbl = T('PO_Label', 'v3_label_package', 1); terra = T('PO_Terra', 'v2_terracotta', 0.3); leaf = T('PO_Leaf', 'v2_leaves', 0.3); soil = T('PO_Soil', 'v2_soil', 0.2)
grass = T('PO_Grass', 'v2_grass', 1.0); num = T('PO_Num', 'v3_house_number', 1); white = T('PO_White', 'v2_plastic_white', 0.2); steel = T('PO_Steel', 'v2_steel_dark', 0.3)
mail = T('PO_Mailbox', 'v2_paint_black', 0.3); hedge = T('PO_Hedge', 'v2_hedge', 0.6); walk = T('PO_Walk', 'v3_sidewalk', 1.0)
# porch deck 4 x 2.4 at z=0.45 (top), front edge y=-1.2. House wall at y=+1.2.
simple('Porch_Deck', [cube((4, 2.4, 0.08), (0, 0, 0.41), m=deck), cube((4, 0.04, 0.37), (0, -1.18, 0.185), m=trim), cube((0.04, 2.4, 0.37), (-1.98, 0, 0.185), m=trim), cube((0.04, 2.4, 0.37), (1.98, 0, 0.185), m=trim)],
       'structure', '4 x 2.4 m deck, top z=0.45, front edge y=-1.2', origin=(0, 0, 0))
P = wall(4.4, 2.9, siding, t=0.14, hole=(-0.48, 0.48, 0, 2.1)) + [cube((1.12, 0.06, 0.1), (0, -0.08, 2.15), m=trim)] + [cube((0.08, 0.06, 2.1), (s * 0.52, -0.08, 1.05), m=trim) for s in (-1, 1)]
P += window_frame(1.0, 1.9, 0.9, 2.2, 0.14, trim, glass, sill_m=trim) + [cube((0.26, 0.02, 1.32), (0.85, -0.08, 1.55), m=T('PO_Shutter', 'v3_paint_green_dark', 0.4)), cube((0.26, 0.02, 1.32), (2.05, -0.08, 1.55), m=T('PO_Shutter', 'v3_paint_green_dark', 0.4))]
P += [fit_uv(cube((0.2, 0.01, 0.15), (-0.9, -0.075, 1.85), m=num))]
simple('House_Front_Door', P, 'structure', '4.4 x 2.9 m house front (siding) with door opening 0.96 x 2.1 m centred at x=0, window right; base z=0 (stand on Porch_Deck top: z=0.45)')
P = [cube((0.92, 0.045, 2.06), (0.46, 0, 1.03), m=door_m, bevel=0.004)]
for zx in ((0.25, 0.25, 0.75), (0.67, 0.25, 0.75)):
    pass
for (x, z, w, h) in ((0.25, 0.5, 0.3, 0.55), (0.67, 0.5, 0.3, 0.55), (0.25, 1.35, 0.3, 0.75), (0.67, 1.35, 0.3, 0.75)):
    P.append(cube((w, 0.01, h), (x, -0.026, z), m=T('PO_DoorPanel', 'v2_paint_red', 0.7), bevel=0.01))
P += [cyl(0.03, 0.02, (0.82, -0.04, 1.0), (R(90), 0, 0), brass, 10), cube((0.03, 0.02, 0.12), (0.82, -0.033, 1.08), m=brass), cyl(0.012, 0.03, (0.46, -0.04, 1.75), (R(90), 0, 0), brass, 8)]
simple('Front_Door', P, 'structure', 'red panel front door 0.92 x 2.06 m, origin = hinge at x=0 (rotate Z to open; negative opens inward)', origin=(0, 0, 0))
P = [cube((0.06, 0.03, 0.15), (0, 0, 0.075), m=blk, bevel=0.008), cyl(0.016, 0.01, (0, -0.016, 0.105), (R(90), 0, 0), T('PO_CamLens', 'v3_screen_off', 1), 10),
     torus(0.017, 0.002, (0, -0.017, 0.105), (R(90), 0, 0), lens_m, 12, 4), cyl(0.012, 0.006, (0, -0.016, 0.035), (R(90), 0, 0), white, 10)]
simple('Doorbell_Camera', P, 'electronics', 'video doorbell 15 cm (lens at z=0.105, faces -Y). Mount at ~1.2 m beside the door; use v2_assets.doorbell_cam() for the fisheye view')
P = []
for i in range(3):
    P.append(cube((1.6, 0.32, 0.15), (0, -i * 0.3, 0.375 - i * 0.15), m=conc, bevel=0.004))
P = [cube((1.6, 0.3, 0.45 - i * 0.15), (0, -0.15 - i * 0.3, (0.45 - i * 0.15) / 2), m=conc) for i in range(3)]
simple('Porch_Steps', P, 'structure', '3 concrete steps 1.6 m wide; top step back edge at y=0 meets deck top z=0.45 (steps go toward -Y)')
P = [cube((0.12, 0.05, 0.2), (0, 0.025, 0.1), m=blk), cube((0.1, 0.12, 0.02), (0, -0.04, 0.2), m=blk), cyl(0.045, 0.16, (0, -0.06, 0.1), m=T('PO_LampGlass', 'v3_lamp_shade', 0.3), seg=6),
     cyl(0.05, 0.02, (0, -0.06, 0.01), m=blk, seg=6), ball(0.02, (0, -0.06, 0.1), m=lit, seg=8, rings=5)]
simple('Porch_Light', P, 'lighting', 'wall lantern 22 cm (glowing bulb at local (0,-0.06,0.1); add a point light there). Mount at ~1.9 m')
P = [fit_uv(cube((0.75, 0.45, 0.015), (0, 0, 0.0075), m=mat_m), 'xy')]
simple('Door_Mat', P, 'decor', '75 x 45 cm HELLO door mat')
def package(w, d, h, name, note):
    P = [cube((w, d, h), (0, 0, h / 2), m=card, bevel=0.004), cube((w + 0.002, 0.05, 0.002), (0, 0, h + 0.001), m=tape), cube((0.05, d + 0.002, 0.002), (0, 0, h + 0.001), m=tape) if False else cube((w * 0.06, d + 0.002, h * 0.0 + 0.002), (0, 0, h + 0.001), m=tape)]
    P.append(fit_uv(cube((w * 0.6, 0.002, h * 0.45), (0, -d / 2 - 0.001, h * 0.5), m=lbl)))
    return simple(name, P, 'prop', note)
package(0.5, 0.36, 0.3, 'Package_Large', '50 cm delivery box with SHIP FAST label (label faces -Y)')
package(0.32, 0.24, 0.18, 'Package_Small', '32 cm delivery box')
P = [cube((0.35, 0.26, 0.04), (0, 0, 0.02), m=T('PO_Mailer', 'v2_paper', 0.3), bevel=0.01)]
simple('Package_Mailer', P, 'prop', 'padded mailer envelope')
simple('Porch_Planter', potted_plant(0.6, terra, leaf, soil, seed=11, pot_r=0.13), 'decor', 'terracotta planter with leafy plant')
P = [cube((0.08, 0.08, 0.95), (s * 0.96, 0, 0.475), m=trim) for s in (-1, 1)] + [cube((2.0, 0.07, 0.05), (0, 0, 0.93), m=trim), cube((2.0, 0.05, 0.05), (0, 0, 0.1), m=trim)]
P += [cube((0.035, 0.035, 0.78), (-0.88 + i * 0.11, 0, 0.51), m=trim) for i in range(17)]
simple('Porch_Railing', P, 'structure', '2 m white railing section (0.95 m), along X')
P = [cube((0.16, 0.16, 2.5), (0, 0, 1.25), m=trim), cube((0.24, 0.24, 0.06), (0, 0, 0.03), m=trim), cube((0.24, 0.24, 0.06), (0, 0, 2.47), m=trim)]
simple('Porch_Column', P, 'structure', '2.5 m square porch column')
P = [cube((4.4, 2.6, 0.12), (0, 0, 0.06), m=trim), cube((4.5, 2.7, 0.04), (0, 0, 0.14), m=T('PO_Shingle', 'v3_shingles', 1.0))]
simple('Porch_Roof', P, 'structure', 'porch roof slab 4.4 x 2.6 m (put at z=2.95 above deck top)')
P = [cyl(0.04, 1.1, (0, 0, 0.55), m=steel, seg=6), cube((0.2, 0.5, 0.22), (0, 0, 1.2), m=mail, bevel=0.03), cube((0.02, 0.03, 0.12), (0.11, 0.1, 1.28), m=T('PO_Flag', 'v2_plastic_red', 0.2))]
simple('Mailbox', P, 'prop', 'curbside mailbox on post (1.3 m)')
simple('Front_Lawn', [floor_slab(6, 4, grass, 0.05)], 'structure', '6 x 4 m lawn, top z=0', origin=(0, 0, 0))
simple('Front_Walkway', [floor_slab(1.2, 4, walk, 0.03)], 'structure', '1.2 x 4 m concrete walk, top z=0.005', origin=(0, 0, -0.005))
simple('Hedge_Row', [p for i in range(3) for p in bush(0.45, hedge, seed=21 + i, n=5) if not p.location.__setattr__('x', p.location.x + (i - 1) * 0.7)], 'nature', '2 m hedge row (~0.8 m tall)')
finish(PACK)
