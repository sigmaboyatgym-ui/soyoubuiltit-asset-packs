# Hospital / clinic set for body and "what happens when" explainers.
import sys, math; sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
reset(); PACK = 'real_hospital'

tile = T('H_Tile', 'v4_hosp_tile', 0.8)
wallp = T('H_Wall', 'v2_paint_white', 0.7)
steel = T('H_Steel', 'v2_steel', 0.5)
chr_ = T('H_Chr', 'v2_chrome', 0.3)
wht  = T('H_Wht', 'v2_plastic_white', 0.3)
blu  = T('H_Blu', 'v2_fabric_blue', 0.4)
sheet = T('H_Sheet', 'v2_towel_white', 0.5)
blk  = T('H_Blk', 'v2_plastic_black', 0.25)
red  = T('H_Red', 'v2_paint_red', 0.3)
grn  = T('H_Grn', 'v2_plastic_green', 0.3)
ylw  = T('H_Ylw', 'v2_plastic_yellow', 0.3)
scr  = T('H_Scr', 'v2_screen_desktop', 1.0, emit=0.8)
wood = T('H_Wood', 'v2_wood_oak', 0.5)
grey = T('H_Grey', 'v2_paint_grey', 0.4)
cur  = T('H_Cur', 'v2_fabric_blue', 0.6, tint=(0.7, 0.85, 0.9))

simple('Hosp_Floor', [floor_slab(2.0, 2.0, tile)], 'set', '2 x 2 m hospital tile floor, top at z=0. Tile for a ward or clinic.')
simple('Hosp_Wall', wall(2.0, 2.4, wallp, t=0.08, band=(0.85, T('H_Wains', 'v2_paint_cream', 0.6))), 'set', '2 m wide, 2.4 m hospital wall, cream wainscot to 0.85 m, faces -Y.')

# Hospital bed
P = [cube((2.05, 0.92, 0.06), (0, 0, 0.42), m=steel, bevel=0.01),  # frame
     cube((0.05, 0.05, 0.42), ( 0.95,  0.40, 0.21), m=steel),
     cube((0.05, 0.05, 0.42), ( 0.95, -0.40, 0.21), m=steel),
     cube((0.05, 0.05, 0.42), (-0.95,  0.40, 0.21), m=steel),
     cube((0.05, 0.05, 0.42), (-0.95, -0.40, 0.21), m=steel),
     cube((2.00, 0.88, 0.12), (0, 0, 0.51), m=sheet, bevel=0.02),  # mattress
     cube((0.36, 0.50, 0.10), (-0.72, 0, 0.62), m=wht, bevel=0.03),  # pillow
     cube((1.4, 0.86, 0.03), (0.15, 0, 0.59), m=blu, bevel=0.01),  # blanket
     # side rail
     cube((1.2, 0.02, 0.22), (0.1, 0.47, 0.68), m=chr_),
     cube((1.2, 0.02, 0.22), (0.1, -0.47, 0.68), m=chr_),
     cube((0.06, 0.88, 0.28), (1.04, 0, 0.70), m=wht, bevel=0.01)]  # headboard
simple('Hospital_Bed', P, 'furniture', 'hospital bed, 2.05 x 0.92 m, mattress top at 0.57 m, pillow at the -X end. Origin at the base. Pose a character lie_back on the mattress.')

# IV stand
P = [cyl(0.012, 1.70, (0, 0, 0.85), m=chr_, seg=8),
     cyl(0.10, 0.02, (0, 0, 0.02), m=steel, seg=8),
     *[cyl(0.01, 0.28, (math.cos(a)*0.12, math.sin(a)*0.12, 0.02), (R(90), 0, R(a*57)), steel, 6) for a in (0, 1.57, 3.14, 4.71)],
     cube((0.12, 0.04, 0.18), (0.12, 0, 1.45), m=T('H_Bag', 'v2_plastic_white', 0.2, tint=(0.7, 0.9, 0.95)), bevel=0.01),
     cyl(0.003, 0.80, (0.12, 0, 1.00), m=T('H_Tube', 'v2_plastic_white', 0.1), seg=5)]
simple('IV_Stand', P, 'prop', 'IV pole, 1.70 m, bag on the +X side, tube hanging down. Origin at the base. Park it beside Hospital_Bed at the pillow end.')

# Gurney
P = [cube((1.85, 0.62, 0.05), (0, 0, 0.72), m=steel, bevel=0.008),
     cube((1.80, 0.58, 0.08), (0, 0, 0.78), m=blu, bevel=0.01),
     cube((0.04, 0.04, 0.72), ( 0.85,  0.26, 0.36), m=steel),
     cube((0.04, 0.04, 0.72), ( 0.85, -0.26, 0.36), m=steel),
     cube((0.04, 0.04, 0.72), (-0.85,  0.26, 0.36), m=steel),
     cube((0.04, 0.04, 0.72), (-0.85, -0.26, 0.36), m=steel),
     ico(0.04, ( 0.85,  0.26, 0.04), blk, 0), ico(0.04, ( 0.85, -0.26, 0.04), blk, 0),
     ico(0.04, (-0.85,  0.26, 0.04), blk, 0), ico(0.04, (-0.85, -0.26, 0.04), blk, 0)]
simple('Gurney', P, 'furniture', 'wheeled gurney, 1.85 x 0.62 m, pad top at 0.82 m. Origin at the base.')

# Exam table
P = [cube((0.70, 0.55, 0.72), (0, 0, 0.36), m=wht, bevel=0.01),
     cube((1.50, 0.58, 0.08), (-0.15, 0, 0.76), m=blu, bevel=0.015),
     cube((0.08, 0.55, 0.20), (0.39, 0, 0.86), m=wht, bevel=0.008)]
simple('Exam_Table', P, 'furniture', 'clinic exam table, pad 1.50 x 0.58 m, top at 0.80 m, headrest at +X. Origin at the base.')

# Heart monitor
P = [cube((0.32, 0.18, 0.26), (0, 0, 0.25), m=wht, bevel=0.008),
     cube((0.26, 0.02, 0.16), (0, -0.095, 0.28), m=scr),
     cyl(0.012, 0.22, (0, 0, 0.08), m=steel, seg=6),
     cube((0.22, 0.16, 0.04), (0, 0, 0.02), m=steel, bevel=0.004)]
simple('Heart_Monitor', P, 'electronics', 'bedside heart monitor on a short stand, 0.36 m tall, screen faces -Y. Origin at the base. Sit it on a nightstand or the floor.')

# Waiting chair
P = [cube((0.50, 0.48, 0.08), (0, 0, 0.42), m=blu, bevel=0.01),
     cube((0.50, 0.06, 0.42), (0, 0.22, 0.70), m=blu, bevel=0.01),
     cube((0.04, 0.04, 0.42), ( 0.20,  0.20, 0.21), m=steel),
     cube((0.04, 0.04, 0.42), ( 0.20, -0.20, 0.21), m=steel),
     cube((0.04, 0.04, 0.42), (-0.20,  0.20, 0.21), m=steel),
     cube((0.04, 0.04, 0.42), (-0.20, -0.20, 0.21), m=steel)]
simple('Waiting_Chair', P, 'furniture', 'clinic waiting-room chair, seat at 0.42 m, faces -Y. Origin at the base.')

# Privacy curtain
P = [cyl(0.012, 2.00, (0, 0, 1.00), m=chr_, seg=6),
     cube((1.20, 0.04, 0.04), (0.60, 0, 1.98), m=chr_),
     cube((1.16, 0.03, 1.70), (0.60, 0, 1.10), m=cur)]
simple('Privacy_Curtain', P, 'furniture', 'privacy curtain on a ceiling-height pole, 2.0 m tall, drape 1.16 m along +X. Origin at the pole base.')

# Stethoscope
P = [torus(0.07, 0.007, (0, 0, 0.01), m=blk, seg=12, rseg=5),
     cyl(0.005, 0.16, (0.05, 0.04, 0.01), (0, R(90), R(30)), blk, 5),
     cyl(0.005, 0.16, (-0.05, 0.04, 0.01), (0, R(90), R(-30)), blk, 5),
     ico(0.018, (0, -0.07, 0.015), chr_, 0)]
simple('Stethoscope', P, 'prop', 'stethoscope lying flat, 20 cm, chest piece toward -Y. Origin at the base. V.attach to a hand or drape on a neck.')

# Syringe
P = [cyl(0.009, 0.10, (0, 0, 0.01), (0, R(90), 0), T('H_Syr', 'v2_plastic_white', 0.1, tint=(0.85, 0.95, 0.95), alpha=True), 8),
     cyl(0.011, 0.02, (0.06, 0, 0.01), (0, R(90), 0), wht, 8),
     cyl(0.002, 0.04, (-0.07, 0, 0.01), (0, R(90), 0), steel, 5),
     cube((0.02, 0.006, 0.012), (0.075, 0, 0.01), m=red)]
simple('Syringe', P, 'prop', 'syringe, 16 cm along X, needle toward -X. Origin at the base. V.attach to hand.R.')

# Pill bottle
P = [cyl(0.025, 0.08, (0, 0, 0.04), m=T('H_Pill', 'v2_plastic_orange' if False else 'v3_tank_orange', 0.2), seg=10),
     cyl(0.026, 0.016, (0, 0, 0.088), m=wht, seg=10),
     cube((0.03, 0.002, 0.04), (0, -0.026, 0.045), m=wht)]
simple('Pill_Bottle', P, 'prop', 'amber pill bottle, 9 cm, label faces -Y. Origin at the base.')

# Clipboard
P = [cube((0.22, 0.32, 0.008), (0, 0, 0.004), m=T('H_Clip', 'v2_plastic_grey', 0.3)),
     cube((0.20, 0.28, 0.002), (0, -0.01, 0.009), m=T('H_Paper', 'v2_paper', 0.4) if True else wht),
     cube((0.06, 0.03, 0.012), (0, 0.14, 0.014), m=steel, bevel=0.002)]
simple('Clipboard', P, 'prop', 'clipboard with paper, 22 x 32 cm, clip at +Y. Origin at the base. V.attach to a hand.')

# Wheelchair
P = [cube((0.42, 0.42, 0.06), (0, 0.02, 0.46), m=blu, bevel=0.01),
     cube((0.42, 0.05, 0.38), (0, 0.22, 0.70), m=blu, bevel=0.01),
     cube((0.04, 0.04, 0.46), ( 0.18,  0.18, 0.23), m=steel),
     cube((0.04, 0.04, 0.46), (-0.18,  0.18, 0.23), m=steel),
     cube((0.04, 0.30, 0.04), ( 0.18, -0.05, 0.44), m=steel),
     cube((0.04, 0.30, 0.04), (-0.18, -0.05, 0.44), m=steel),
     cyl(0.28, 0.04, ( 0.28, 0.0, 0.28), (0, R(90), 0), blk, 10),
     cyl(0.28, 0.04, (-0.28, 0.0, 0.28), (0, R(90), 0), blk, 10),
     cyl(0.08, 0.04, ( 0.12, -0.28, 0.08), (0, R(90), 0), blk, 8),
     cyl(0.08, 0.04, (-0.12, -0.28, 0.08), (0, R(90), 0), blk, 8)]
simple('Wheelchair', P, 'furniture', 'manual wheelchair, seat at 0.46 m, faces -Y, big wheels on X. Origin at the base. Pose a character sit in it and hide or drop the chair legs.')

# Crash cart
P = [cube((0.55, 0.40, 0.90), (0, 0, 0.45), m=red, bevel=0.01),
     cube((0.55, 0.40, 0.03), (0, 0, 0.30), m=wht),
     cube((0.55, 0.40, 0.03), (0, 0, 0.55), m=wht),
     cube((0.50, 0.36, 0.04), (0, 0, 0.92), m=red, bevel=0.006),
     ico(0.03, (0.18, -0.12, 0.97), ylw, 0),
     ico(0.025, (-0.15, 0.10, 0.97), wht, 0)]
simple('Crash_Cart', P, 'furniture', 'red crash cart, 0.55 x 0.40 x 0.94 m. Origin at the base, drawers face -Y.')

items = default_items()
for it in items:
    if it.get('label') in ('Hosp_Floor', 'Hosp_Wall', 'Privacy_Curtain'):
        it['view'] = (1.6, -2.0, 1.0)
    elif it.get('label') in ('Hospital_Bed', 'Gurney', 'Exam_Table'):
        it['view'] = (1.6, -2.2, 0.7)
finish_pack(PACK, items,
    'Realistic low-poly: Hospital',
    'Clinic and ward pieces: tile floor and wall, hospital bed, IV stand, gurney, exam table, heart monitor, waiting chair, privacy curtain, stethoscope, syringe, pill bottle, clipboard, wheelchair and crash cart. Same faceted crunchy PS1 look. Pair with real_anatomy and real_body_science for medical explainers, and real_characters for patients and staff.',
    usage=[
        "bed = V.append_asset('real_hospital', 'Hospital_Bed')",
        "V.pose(patient, 'lie_back'); patient.location = bed.location + Vector((-0.2, 0, 0.57))",
        "iv = V.append_asset('real_hospital', 'IV_Stand'); iv.location = bed.location + Vector((-0.9, 0.5, 0))",
    ],
    cols=4, res=180)
print('PACK_HOSPITAL_DONE')
