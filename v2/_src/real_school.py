# Realistic school / classroom pack (desk, board, backpack, supplies).
import sys, math; sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
reset(); PACK = 'real_school'

lino = T('S_Lino', 'v2_tile_slate', 0.8)
wallp = T('S_Wall', 'v2_paint_cream', 0.7)
wood = T('S_Wood', 'v2_wood_oak', 0.6)
pine = T('S_Pine', 'v3_wood_pine', 0.5)
chalk = T('S_Chalk', 'v4_chalkboard', 0.8)
met = T('S_Met', 'v2_steel', 0.4)
wht = T('S_Wht', 'v2_plastic_white', 0.3)
blk = T('S_Blk', 'v2_plastic_black', 0.25)
red = T('S_Red', 'v2_plastic_red', 0.3)
blu = T('S_Blu', 'v2_plastic_blue', 0.3)
ylw = T('S_Ylw', 'v2_plastic_yellow', 0.3)
grn = T('S_Grn', 'v2_plastic_green', 0.3)
navy = T('S_Navy', 'v2_paint_navy', 0.4)
paper = T('S_Paper', 'v2_paper', 0.5)
lined = T('S_Lined', 'v2_paper_lined', 0.5)
fab = T('S_Fab', 'v2_fabric_grey', 0.4)

simple('Class_Floor', [floor_slab(2.0, 2.0, lino)], 'set', '2 x 2 m classroom floor, top at z=0.')
simple('Class_Wall', wall(2.4, 2.6, wallp, t=0.08), 'set', '2.4 m wide, 2.6 m classroom wall, faces -Y.')

# School desk (chipboard top, metal legs, under-shelf)
P = [cube((0.70, 0.50, 0.03), (0, 0, 0.72), m=wood, bevel=0.006),
     cube((0.04, 0.04, 0.72), ( 0.30,  0.20, 0.36), m=met),
     cube((0.04, 0.04, 0.72), ( 0.30, -0.20, 0.36), m=met),
     cube((0.04, 0.04, 0.72), (-0.30,  0.20, 0.36), m=met),
     cube((0.04, 0.04, 0.72), (-0.30, -0.20, 0.36), m=met),
     cube((0.62, 0.40, 0.016), (0, 0, 0.50), m=wood)]
simple('School_Desk', P, 'furniture', 'student desk, 70 x 50 cm, top at 0.72 m, faces -Y. Origin at the base.')

# Chair
P = [cube((0.38, 0.38, 0.04), (0, 0, 0.44), m=wood, bevel=0.006),
     cube((0.38, 0.04, 0.34), (0, 0.17, 0.64), m=wood, bevel=0.004),
     cube((0.03, 0.03, 0.44), ( 0.15,  0.15, 0.22), m=met),
     cube((0.03, 0.03, 0.44), ( 0.15, -0.15, 0.22), m=met),
     cube((0.03, 0.03, 0.44), (-0.15,  0.15, 0.22), m=met),
     cube((0.03, 0.03, 0.44), (-0.15, -0.15, 0.22), m=met)]
simple('School_Chair', P, 'furniture', 'student chair, seat at 0.44 m, faces -Y. Origin at the base.')

# Chalkboard
P = [cube((1.80, 0.04, 1.10), (0, 0, 1.20), m=chalk, bevel=0.01),
     cube((1.88, 0.05, 0.05), (0, 0, 1.76), m=wood),
     cube((1.88, 0.05, 0.05), (0, 0, 0.64), m=wood),
     cube((0.05, 0.05, 1.14), ( 0.92, 0, 1.20), m=wood),
     cube((0.05, 0.05, 1.14), (-0.92, 0, 1.20), m=wood),
     cube((1.80, 0.10, 0.04), (0, 0.04, 0.62), m=wood)]  # chalk tray
simple('Chalkboard', P, 'set', 'chalkboard, 1.80 x 1.10 m, tray at 0.62 m, board centre at 1.20 m. Origin at the floor under the board, faces -Y. Put it against Class_Wall.')

# Backpack
P = [cube((0.28, 0.16, 0.38), (0, 0, 0.20), m=navy, bevel=0.02),
     cube((0.20, 0.04, 0.18), (0, -0.10, 0.18), m=navy, bevel=0.01),  # front pocket
     cube((0.04, 0.01, 0.28), ( 0.10, 0.10, 0.22), rot=(R(-12), 0, 0), m=blk),
     cube((0.04, 0.01, 0.28), (-0.10, 0.10, 0.22), rot=(R(-12), 0, 0), m=blk),
     cube((0.22, 0.12, 0.04), (0, 0, 0.40), m=navy, bevel=0.01)]
simple('Backpack', P, 'prop', 'school backpack, 38 cm tall, front pocket faces -Y, straps toward +Y (the back). Origin at the base. Hang it on a chair or set it on the floor.')

# Notebook
P = [cube((0.16, 0.22, 0.012), (0, 0, 0.006), m=blu, bevel=0.002),
     cube((0.14, 0.20, 0.002), (0.005, 0, 0.013), m=lined)]
simple('Notebook', P, 'prop', 'spiral-less notebook, 16 x 22 cm, cover blue, faces up. Origin at the base. Sit it on School_Desk.')

# Pencil
P = [cyl(0.004, 0.18, (0, 0, 0.004), (0, R(90), 0), ylw, 6),
     cyl(0.004, 0.018, (-0.095, 0, 0.004), (0, R(90), 0), T('S_WoodTip', 'v3_wood_pine', 0.1), 6, r2=0.001),
     cyl(0.0045, 0.016, (0.095, 0, 0.004), (0, R(90), 0), red, 6)]
simple('Pencil', P, 'prop', 'pencil, 19 cm along X, tip toward -X. Origin at the base.')

# Globe
P = [ico(0.12, (0, 0, 0.20), T('S_Earth', 'v4_earth', 1.0), 2),
     cyl(0.008, 0.08, (0, 0, 0.06), m=met, seg=6),
     cyl(0.05, 0.02, (0, 0, 0.012), m=wood, seg=8),
     torus(0.13, 0.005, (0, 0, 0.20), rot=(R(90), 0, 0), m=met, seg=12, rseg=5)]
simple('Globe', P, 'prop', 'desktop globe, 22 cm tall, 24 cm diameter. Origin at the base.')

# Locker
P = [cube((0.36, 0.40, 1.70), (0, 0, 0.85), m=T('S_Lock', 'v2_paint_grey', 0.5, tint=(0.45, 0.55, 0.65)), bevel=0.008),
     cube((0.32, 0.01, 1.55), (0, -0.205, 0.85), m=T('S_Lock2', 'v2_paint_grey', 0.5, tint=(0.4, 0.5, 0.6))),
     cube((0.03, 0.02, 0.08), (0.10, -0.22, 0.90), m=met, bevel=0.004),
     cube((0.36, 0.40, 0.03), (0, 0, 1.715), m=met)]
simple('Locker', P, 'furniture', 'school locker, 0.36 x 0.40 x 1.72 m, door faces -Y. Origin at the base. Duplicate in a row along X.')

# Lunch tray
P = [cube((0.36, 0.26, 0.016), (0, 0, 0.01), m=grn, bevel=0.008),
     cube((0.14, 0.10, 0.02), (-0.08, 0.04, 0.024), m=grn, bevel=0.006),
     cube((0.10, 0.10, 0.02), (0.10, 0.04, 0.024), m=grn, bevel=0.006),
     # a bland lunch
     cube((0.08, 0.08, 0.02), (-0.08, 0.04, 0.04), m=T('S_Bread', 'v2_canvas_beige', 0.2), bevel=0.01),
     ico(0.025, (0.10, 0.04, 0.04), red, 0)]
simple('Lunch_Tray', P, 'prop', 'cafeteria lunch tray with a sandwich and an apple, 36 x 26 cm. Origin at the base.')

# Textbook
P = [cube((0.20, 0.26, 0.028), (0, 0, 0.014), m=red, bevel=0.002),
     cube((0.188, 0.248, 0.022), (0.004, 0, 0.014), m=paper)]
simple('Textbook', P, 'prop', 'hardcover textbook, 20 x 26 cm, red cover. Origin at the base.')

# Bulletin board
P = [cube((1.00, 0.03, 0.70), (0, 0, 1.20), m=T('S_Cork', 'v2_canvas_beige', 0.6), bevel=0.006),
     cube((1.06, 0.04, 0.04), (0, 0, 1.56), m=wood),
     cube((1.06, 0.04, 0.04), (0, 0, 0.84), m=wood),
     cube((0.10, 0.005, 0.12), (-0.25, -0.02, 1.30), m=ylw),
     cube((0.12, 0.005, 0.10), (0.20, -0.02, 1.10), m=blu)]
simple('Bulletin_Board', P, 'set', 'cork bulletin board, 1.00 x 0.70 m, centre at 1.20 m. Origin at the floor under the board, faces -Y.')

# Teacher desk (wider)
P = [cube((1.40, 0.70, 0.04), (0, 0, 0.74), m=wood, bevel=0.008),
     cube((1.36, 0.66, 0.60), (0, 0, 0.30), m=pine, bevel=0.006),
     cube((0.36, 0.01, 0.18), (0.40, -0.335, 0.40), m=blk)]  # drawer face
simple('Teacher_Desk', P, 'furniture', "teacher's desk, 1.40 x 0.70 m, top at 0.74 m, front faces -Y. Origin at the base.")

items = default_items()
for it in items:
    if it.get('label') in ('Class_Floor', 'Class_Wall', 'Chalkboard', 'Bulletin_Board', 'Locker', 'Teacher_Desk'):
        it['view'] = (1.8, -2.2, 1.0)
    elif it.get('label') in ('School_Desk', 'School_Chair'):
        it['view'] = (1.0, -1.4, 0.6)
finish_pack(PACK, items,
    'Realistic low-poly: School',
    'Classroom set: floor, wall, student desk and chair, chalkboard, backpack, notebook, pencil, globe, locker, lunch tray, textbook, bulletin board and a teacher desk. Same faceted crunchy PS1 look. Pair with real_characters kids, Teen_Boy, Kid_Girl and a teacher-like adult (Mei or Grandma).',
    usage=[
        "desk = V.append_asset('real_school', 'School_Desk')",
        "chair = V.append_asset('real_school', 'School_Chair'); chair.location = desk.location + Vector((0, 0.55, 0))",
        "V.pose(kid, 'sit'); kid.location = chair.location + Vector((0, 0, 0.44))",
    ],
    cols=4, res=180)
print('PACK_SCHOOL_DONE')
