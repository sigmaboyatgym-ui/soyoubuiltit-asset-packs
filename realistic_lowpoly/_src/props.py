# Realpoly props: cardboard box, bowls, notebook+paper, money, phone, lamps, cat toys, litter box, mug.
import sys; sys.path.insert(0, '/workspace/assets_realpoly/_src')
from rplib import *
from rplib import _obj
reset()
PACK = 'props'
CB = tmat('Cardboard', 'cardboard', 0.5); CBI = tmat('CardboardInner', 'cardboard_inner', 0.5); TP = tmat('Tape', 'tape_brown', 0.3, rough=0.5)

def box_open():
    W, Dp, H, t = 0.55, 0.42, 0.36, 0.008
    P = [cube((W, Dp, t), (0, 0, t / 2), m=CBI)]
    P += [cube((W, t, H), (0, s * (Dp / 2 - t / 2), H / 2), m=CB) for s in (1, -1)]
    P += [cube((t, Dp - 2 * t, H), (s * (W / 2 - t / 2), 0, H / 2), m=CB) for s in (1, -1)]
    P.append(cube((0.06, 0.002, 0.12), (0, -Dp / 2 - 0.001, H - 0.06), m=TP))
    # flaps hinged on the top edges, opened outward (leaning out and down)
    # long-side flaps (along x) hinge on y=+-Dp/2 ; short-side flaps hinge on x=+-W/2
    for s in (1, -1):
        o = cube((W - 0.004, Dp / 2 - 0.01, t), (0, 0, 0), m=CB)
        for v in o.data.vertices: v.co.y += (Dp / 2 - 0.01) / 2
        o.data.transform(Matrix.Rotation(R(38), 4, 'X'))             # open: up-and-out over +y
        if s < 0: o.data.transform(Matrix.Rotation(R(180), 4, 'Z'))
        o.data.transform(Matrix.Translation((0, s * (Dp / 2 + t / 2), H + 0.002))); P.append(o)
        o = cube((Dp / 2 - 0.01, Dp - 0.03, t), (0, 0, 0), m=CB)
        for v in o.data.vertices: v.co.x += (Dp / 2 - 0.01) / 2
        o.data.transform(Matrix.Rotation(R(-30), 4, 'Y'))            # open: up-and-out over +x
        if s < 0: o.data.transform(Matrix.Rotation(R(180), 4, 'Z'))
        o.data.transform(Matrix.Translation((s * (W / 2 + t / 2), 0, H + 0.002))); P.append(o)
    return register('Cardboard_Box_Open', join(P, 'Cardboard_Box_Open'), 'prop', '0.55x0.42x0.36 m open box, flaps out; a cat fits inside (floor at z=0.008) (ref a)')
box_open()

def bowl(name, m, fill, fill_z, note):
    prof = [(0.06, 0.0), (0.085, 0.0), (0.1, 0.055), (0.095, 0.058), (0.08, 0.012), (0.0, 0.012)]
    P = [lathe(prof, m, 16)]
    if fill: P.append(cyl(0.083 if fill_z > 0.03 else 0.08, 0.004, (0, 0, fill_z), m=fill, seg=16))
    return register(name, join(P, name), 'prop', note)
CER = tmat('Ceramic', 'ceramic_white', 0.2, rough=0.6); BL = tmat('BowlBlue', 'plastic_blue', 0.2, rough=0.7)
KB = tmat('Kibble', 'kibble', 0.08)
WAT = tmat('Water', 'glass_dark', 0.3, rough=0.25, tint=(0.8, 0.9, 1.0))
bowl('Food_Bowl', BL, KB, 0.042, 'blue cat food bowl with kibble, 20 cm')
bowl('Water_Bowl', CER, WAT, 0.04, 'white ceramic water bowl, 20 cm')

LE = tmat('NotebookCover', 'notebook_cover', 0.3); PG = tmat('Pages', 'paper_plain', 0.2)
PL = tmat('PaperLined', 'paper_lined', 1)
def notebook():
    P = [cube((0.215, 0.285, 0.003), (0, 0, 0.0015), m=LE), cube((0.205, 0.278, 0.012), (0.003, 0, 0.009), m=PG),
         cube((0.215, 0.285, 0.003), (0, 0, 0.0165), m=LE), cube((0.012, 0.285, 0.018), (-0.1015, 0, 0.009), m=LE)]
    sheet = poly([(-0.105, -0.148, 0), (0.105, -0.148, 0), (0.105, 0.148, 0), (-0.105, 0.148, 0)], [(0, 1, 2, 3)], PL, uv='top')
    sheet.data.transform(Matrix.Rotation(R(14), 4, 'Z')); sheet.data.transform(Matrix.Translation((0.04, -0.03, 0.0185)))
    P.append(sheet)
    return register('Notebook_Paper', join(P, 'Notebook_Paper'), 'prop', 'red-brown notebook (A4) with a loose lined white sheet on it (ref b)')
notebook()

BILL = tmat('Bill', 'bill', 1)
def bill_plane(x, y, z, rot):
    o = poly([(-0.078, -0.033, 0), (0.078, -0.033, 0), (0.078, 0.033, 0), (-0.078, 0.033, 0)], [(0, 1, 2, 3)], BILL, uv='top')
    o.data.transform(Matrix.Rotation(R(rot), 4, 'Z')); o.data.transform(Matrix.Translation((x, y, z))); return o
def stack(x, y, z, rot, h=0.02):
    o = cube((0.156, 0.066, h), (0, 0, h / 2), m=BILL, uv='top')
    band = cube((0.03, 0.068, h + 0.002), (0, 0, h / 2), m=tmat('Band', 'paper_plain', 0.1, tint=(0.95, 0.85, 0.6)))
    o = join([o, band], 'stack', origin=None)
    o.data.transform(Matrix.Rotation(R(rot), 4, 'Z')); o.data.transform(Matrix.Translation((x, y, z))); return o
def money_pile():
    """No interpenetration: 2 side-by-side stacks, 1 stack bridging them, loose bills on the floor around them
    (outside the stack footprint) and a few flat on the top stack."""
    rr = random.Random(3); P = []
    P.append(stack(-0.045, 0.0, 0, 90)); P.append(stack(0.045, 0.0, 0, 90))          # 66 mm wide each, 90 mm apart
    P.append(stack(0.0, 0.0, 0.0202, 0, 0.018))                                         # bridges both (top z=0.0382)
    i = 0
    while i < 14:
        a = rr.uniform(0, 2 * math.pi); r = rr.uniform(0.2, 0.3)
        P.append(bill_plane(math.cos(a) * r, math.sin(a) * r * 0.8, 0.0005 + i * 0.0005, rr.uniform(0, 180))); i += 1
    for k in range(3):
        P.append(bill_plane(rr.uniform(-0.01, 0.01), rr.uniform(-0.005, 0.005), 0.0386 + k * 0.0005, rr.uniform(-12, 12)))
    return register('Money_Pile', join(P, 'Money_Pile'), 'prop', 'pile of generic banknotes: 3 banded stacks + loose bills, no clipping (ref b)')
money_pile()
o = stack(0, 0, 0, 0, 0.025); o.name = 'Money_Stack'; register('Money_Stack', o, 'prop', 'one banded stack of generic banknotes')

def phone():
    P = [cube((0.072, 0.15, 0.008), (0, 0, 0.004), m=tmat('PhoneBody', 'phone_body', 0.1, rough=0.5), bevel=0.006, bseg=2)]
    P.append(poly([(-0.032, -0.07, 0.0081), (0.032, -0.07, 0.0081), (0.032, 0.07, 0.0081), (-0.032, 0.07, 0.0081)], [(0, 1, 2, 3)],
                  tmat('PhoneScreen', 'phone_screen', 1, rough=0.3, emit=0.6), uv='top'))
    return register('Phone', join(P, 'Phone'), 'prop', 'smartphone lying flat, lock screen glows')
phone()

SHD = tmat('LampShade', 'lamp_shade', 0.4, emit=0.35); BRS = tmat('Brass', 'metal_brass', 0.2, rough=0.45)
def table_lamp():
    P = [lathe([(0.0, 0.0), (0.09, 0.0), (0.09, 0.02), (0.05, 0.04), (0.0, 0.04)], BRS, 12)]
    P.append(seg((0, 0, 0.04), (0, 0, 0.36), 0.012, None, BRS, 8))
    P.append(lathe([(0.11, 0.0), (0.075, 0.0)], SHD, 12) if False else cyl(0.15, 0.22, (0, 0, 0.42), m=SHD, seg=12, r2=0.1))
    return register('Table_Lamp', join(P, 'Table_Lamp'), 'prop', 'brass table lamp with glowing fabric shade, 0.53 m')
table_lamp()
def floor_lamp():
    P = [cyl(0.15, 0.03, (0, 0, 0.015), m=BRS, seg=12), seg((0, 0, 0.03), (0, 0, 1.4), 0.014, None, BRS, 8),
         cyl(0.22, 0.3, (0, 0, 1.5), m=SHD, seg=12, r2=0.15)]
    return register('Floor_Lamp', join(P, 'Floor_Lamp'), 'prop', 'brass floor lamp with glowing shade, 1.65 m')
floor_lamp()

FT = tmat('Felt', 'felt_grey', 0.1); PK = tmat('Feather', 'feather_pink', 0.1); RED = tmat('Yarn', 'plastic_red', 0.05)
def toy_mouse():
    P = [ball(1, (0, 0, 0.025), FT, 8, 6, (0.03, 0.05, 0.025)), ball(1, (0, -0.045, 0.022), FT, 6, 4, (0.016, 0.02, 0.014))]
    for s in (1, -1): P.append(cyl(0.012, 0.004, (s * 0.016, -0.03, 0.045), (R(70), 0, 0), PK, 8))
    P.append(seg((0, 0.048, 0.015), (0.03, 0.12, 0.004), 0.003, 0.002, RED, 4))
    return register('Cat_Toy_Mouse', join(P, 'Cat_Toy_Mouse'), 'prop', 'grey felt toy mouse')
toy_mouse()
def toy_wand():
    P = [seg((0, 0, 0.01), (0.55, 0.0, 0.03), 0.006, 0.005, tmat('Stick', 'wood_table', 0.2), 6),
         seg((0.55, 0, 0.03), (0.7, 0.05, 0.005), 0.0015, None, RED, 4)]
    for i in range(5): P.append(cube((0.012, 0.09, 0.002), (0.72 + i * 0.004, 0.08, 0.006 + i * 0.002), (0, 0, R(-30 + i * 15)), PK, taper=(0.2, 1)))
    return register('Cat_Toy_Wand', join(P, 'Cat_Toy_Wand'), 'prop', 'feather wand toy lying on the floor')
toy_wand()
def yarn():
    o = ico(0.045, (0, 0, 0.045), RED, 1); o.name = 'Yarn_Ball'; return register('Yarn_Ball', o, 'prop', 'red yarn ball')
yarn()

TEAL = tmat('LitterTray', 'plastic_teal', 0.3, rough=0.7); LT = tmat('Litter', 'litter', 0.2)
def litter_box():
    W, Dp, H, t = 0.5, 0.38, 0.14, 0.012
    P = [cube((W, Dp, t), (0, 0, t / 2), m=TEAL)]
    P += [cube((W, t, H), (0, s * (Dp / 2 - t / 2), H / 2), m=TEAL) for s in (1, -1)]
    P += [cube((t, Dp - 2 * t, H), (s * (W / 2 - t / 2), 0, H / 2), m=TEAL) for s in (1, -1)]
    P.append(cube((W - 2 * t - 0.001, Dp - 2 * t - 0.001, 0.07), (0, 0, t + 0.035), m=LT))
    P.append(cube((W + 0.02, 0.03, 0.012), (0, Dp / 2 + 0.002, H + 0.006), m=TEAL)); P.append(cube((W + 0.02, 0.03, 0.012), (0, -Dp / 2 - 0.002, H + 0.006), m=TEAL))
    sc = [cube((0.12, 0.1, 0.004), (0.36, 0, 0.002), m=TEAL), cube((0.14, 0.025, 0.006), (0.49, 0, 0.003), m=TEAL)]
    P += sc
    return register('Litter_Box', join(P, 'Litter_Box'), 'prop', 'teal litter tray with litter + scoop')
litter_box()
def mug():
    P = [lathe([(0.0, 0.0), (0.04, 0.0), (0.042, 0.1), (0.038, 0.1), (0.036, 0.012), (0.0, 0.012)], CER, 12),
         torus(0.03, 0.007, (0.04, 0, 0.055), (R(90), R(90), 0), CER, 10, 5, arc=math.pi)]
    return register('Mug', join(P, 'Mug'), 'prop', 'white coffee mug')
mug()
def pillow_throw():
    o = cube((0.45, 0.14, 0.45), (0, 0, 0.225), m=tmat('ThrowPillow', 'curtain_cream', 0.5, tint=(0.75, 0.8, 0.85)), bevel=0.05, bseg=2, taper=(0.9, 0.7))
    o.name = 'Throw_Pillow'; return register('Throw_Pillow', o, 'prop', 'throw pillow (standing)')
pillow_throw()

organize(PACK)
save_export(PACK)
render_tiles(PACK, default_items(), res=320)
