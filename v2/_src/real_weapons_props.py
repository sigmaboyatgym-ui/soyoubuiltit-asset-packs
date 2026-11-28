# Realistic (PS1) game-style weapon and heist props. Simple blocky detail, grip empties for V.attach().
import sys; sys.path.insert(0, '/workspace/assets_v2/_src')
from kit_v4 import *
reset(); PACK = 'real_weapons_props'

gun = T('W_Gun', 'v4_gun_black', 0.2); metal = T('W_Metal', 'v4_gunmetal', 0.25)
stock = T('W_Stock', 'v4_wood_stock', 0.3); batm = T('W_Bat', 'v4_wood_bat', 0.3)
red = T('W_Red', 'v4_paint_red', 0.3); duf = T('W_Duffel', 'v4_duffel', 0.4)
bill = T('W_Bill', 'v4_bill', 1); cashs = T('W_CashS', 'v4_cash_side', 1)
olive = T('W_Olive', 'v4_olive', 0.3); safe_g = T('W_Safe', 'v4_safe_green', 0.5)
regm = T('W_Reg', 'v4_register', 0.4); keys = T('W_Keys', 'v4_register_keys', 1)
scr = screen_mat('W_RegScr', 'v4_register_screen', 1.0); led = screen_mat('W_LED', 'v4_led_timer', 2.0)
dyn = T('W_Dyn', 'v4_dynamite', 1); yel = T('W_Yel', 'v4_yellow', 0.3)
wred = T('W_WireR', 'v4_wire_red', 0.2); wblu = T('W_WireB', 'v4_wire_blue', 0.2)
flashm = T('W_Flash', 'v4_flashlight', 0.3); gold = T('W_Gold', 'v4_gold', 0.2)
sack = T('W_Sack', 'v4_sack', 0.4); slbl = T('W_SackL', 'v4_sack_label', 1)
walk = T('W_Walk', 'v4_walkie_face', 1); steeld = T('W_Steel', 'v4_steel_matte', 0.3)
blk = mat('W_Blk', (0.06, 0.06, 0.07)); emit_l = emit_mat('W_Lens', (0.95, 0.95, 0.8), 2.5)

def grip(o, loc, size=0.02):
    e = bpy.data.objects.new(o.name + '_Grip', None)
    e.empty_display_type = 'SPHERE'; e.empty_display_size = size
    e.parent = o; e.location = Vector(loc); e['lp_nobounds'] = 1
    bpy.context.scene.collection.objects.link(e)
    o['grip'] = [round(float(x), 4) for x in loc]
    return e

def weapon(name, parts, grip_loc, note, cat='prop'):
    o = simple(name, parts, cat, note)
    grip(o, grip_loc)
    return o

# -------- pistol (barrel -Y, sits on the grip butt) --------
# overall ~ 0.22 m, grip at the back
# slightly lighter slide + steel rib so the gun reads against black clothes
P = [cube((0.032, 0.16, 0.028), (0, -0.04, 0.095), m=steeld, bevel=0.003),  # slide (lighter steel)
     cube((0.018, 0.14, 0.004), (0, -0.04, 0.111), m=metal),                # top rib / highlight
     cube((0.028, 0.07, 0.018), (0, 0.02, 0.075), m=metal),                 # frame
     cube((0.024, 0.028, 0.075), (0, 0.055, 0.045), rot=(R(-8), 0, 0), m=gun, bevel=0.003),  # dark grip
     cube((0.01, 0.03, 0.01), (0, -0.005, 0.068), m=blk),                    # trigger
     cube((0.006, 0.022, 0.018), (0, 0.01, 0.06), m=gun),                    # guard
     cube((0.008, 0.012, 0.01), (0, -0.11, 0.112), m=blk),                   # front sight
     cyl(0.007, 0.04, (0, -0.13, 0.09), (R(90), 0, 0), metal, 8)]            # muzzle
weapon('Pistol', P, (0, 0.055, 0.05),
       'game-prop pistol, 22 cm, barrel -Y, lighter steel slide so it reads against dark clothes. Origin at the grip butt. Grip empty on the handle. V.hold(char, pistol) or V.attach(char, pistol, bone="hand.R")')

# revolver
P = [cube((0.03, 0.12, 0.026), (0, -0.03, 0.1), m=metal, bevel=0.003),
     cyl(0.022, 0.035, (0, 0.02, 0.1), (R(90), 0, 0), metal, 10),  # cylinder
     cube((0.024, 0.028, 0.08), (0, 0.055, 0.05), rot=(R(-12), 0, 0), m=stock, bevel=0.004),
     cube((0.01, 0.025, 0.01), (0, 0.0, 0.072), m=blk),
     cyl(0.008, 0.06, (0, -0.11, 0.1), (R(90), 0, 0), metal, 8)]
weapon('Revolver', P, (0, 0.055, 0.055),
       'game-prop revolver, 20 cm, barrel -Y, wood grip. Origin at the base. Grip empty on the handle')

# shotgun
P = [cyl(0.012, 0.55, (0, -0.12, 0.08), (R(90), 0, 0), metal, 8),          # barrel
     cyl(0.014, 0.22, (0, 0.02, 0.055), (R(90), 0, 0), gun, 8),            # pump / forend
     cube((0.03, 0.12, 0.04), (0, 0.12, 0.07), m=gun, bevel=0.003),         # receiver
     cube((0.026, 0.03, 0.08), (0, 0.16, 0.04), rot=(R(-8), 0, 0), m=stock),
     cube((0.03, 0.22, 0.035), (0, 0.28, 0.07), rot=(R(12), 0, 0), m=stock, bevel=0.006),  # stock
     cube((0.012, 0.03, 0.02), (0, 0.08, 0.04), m=blk)]
weapon('Shotgun', P, (0, 0.16, 0.05),
       'game-prop pump shotgun, 70 cm, barrel -Y, wood stock. Origin at the base. Grip empty at the wrist of the stock')

# rifle
P = [cyl(0.01, 0.7, (0, -0.18, 0.1), (R(90), 0, 0), metal, 8),
     cube((0.035, 0.18, 0.05), (0, 0.15, 0.09), m=gun, bevel=0.003),  # receiver
     cube((0.028, 0.16, 0.04), (0, 0.0, 0.07), m=stock),               # handguard
     cube((0.028, 0.26, 0.04), (0, 0.36, 0.1), rot=(R(6), 0, 0), m=stock, bevel=0.006),
     cube((0.024, 0.03, 0.09), (0, 0.22, 0.05), rot=(R(-6), 0, 0), m=gun),
     cube((0.03, 0.04, 0.04), (0, 0.08, 0.13), m=gun),  # rear sight
     cube((0.012, 0.012, 0.025), (0, -0.45, 0.13), m=gun)]
weapon('Rifle', P, (0, 0.22, 0.06),
       'game-prop rifle, 85 cm, barrel -Y, wood furniture. Origin at the base. Grip empty at the pistol grip')

# baseball bat
P = [lathe([(0, 0), (0.018, 0), (0.016, 0.12), (0.02, 0.3), (0.032, 0.55), (0.036, 0.72), (0.03, 0.82), (0, 0.84)], batm, 10, close_top=True),
     cyl(0.02, 0.02, (0, 0, 0.01), m=blk, seg=8)]  # knob
weapon('Baseball_Bat', P, (0, 0, 0.12),
       'wood baseball bat, 84 cm, stands on the knob. Grip empty low on the handle. Swing with the barrel up +Z, or rotate to hold along the arm')

# crowbar
P = [seg(Vector((0, 0, 0.02)), Vector((0, 0, 0.55)), 0.012, m=red, sides=6),
     # hook at the top, opening toward -Y
     seg(Vector((0, 0, 0.55)), Vector((0, -0.04, 0.62)), 0.011, m=metal, sides=6),
     seg(Vector((0, -0.04, 0.62)), Vector((0, -0.07, 0.55)), 0.01, m=metal, sides=6),
     # chisel at the bottom, slightly bent
     seg(Vector((0, 0, 0.02)), Vector((0, 0.03, 0.0)), 0.011, 0.006, m=metal, sides=6)]
weapon('Crowbar', P, (0, 0, 0.2),
       'red crowbar, 62 cm, hook at the top opening -Y. Origin at the chisel. Grip empty mid-shaft')

# flashlight
P = [cyl(0.018, 0.16, (0, 0, 0.09), m=flashm, seg=10),
     cyl(0.028, 0.04, (0, 0, 0.19), m=flashm, seg=10),
     cyl(0.022, 0.01, (0, 0, 0.215), m=emit_l, seg=10),
     cube((0.012, 0.008, 0.02), (0.02, 0, 0.1), m=yel)]  # switch
weapon('Flashlight', P, (0, 0, 0.09),
       'flashlight, 22 cm, beam +Z (stand it up). For a handheld beam along -Y, rotate 90° around X. Grip empty mid-body. Lens is slightly emissive')

# duffel bag of cash
P = [lathe([(0, 0.06), (0.18, 0.06), (0.22, 0.1), (0.22, 0.28), (0.18, 0.34), (0, 0.34)], duf, 12, loc=(0, 0, 0), scale=(1.4, 1.0, 1), close_top=True, close_bottom=True)]
# better: a stretched duffel along X
P = [cube((0.55, 0.28, 0.28), (0, 0, 0.16), m=duf, bevel=0.04, bseg=2),
     # ends
     cyl(0.14, 0.08, (-0.28, 0, 0.16), (0, R(90), 0), duf, 10),
     cyl(0.14, 0.08, (0.28, 0, 0.16), (0, R(90), 0), duf, 10),
     # strap
     torus(0.16, 0.012, (0, 0, 0.30), (0, R(90), 0), duf, 12, 5, scale=(1, 1.0, 0.7)),
     # zipper
     cube((0.4, 0.02, 0.01), (0, 0, 0.305), m=steeld)]
# cash peeking out
for i, x in enumerate((-0.1, 0, 0.1)):
    P.append(cube((0.07, 0.02, 0.03), (x, -0.02, 0.31), rot=(0, 0, R(10 * (i - 1))), m=bill))
weapon('Duffel_Cash', P, (0, 0, 0.34),
       'duffel bag stuffed with cash, 55 cm, strap on top. Origin at the base. Grip empty on the strap (use align="upright" in V.attach, or pose carry_duffel)')

# banded bill stack: paper-edge sides, a couple of fanned bills, green-tinted band
band = mat('W_Band', (0.22, 0.48, 0.22))
P = [cube((0.14, 0.065, 0.028), (0, 0, 0.018), m=cashs, bevel=0.001)]          # body, paper edges
P.append(fit_uv(cube((0.14, 0.065, 0.0012), (0, 0, 0.033), m=bill), 'xy'))     # top face
P.append(fit_uv(cube((0.14, 0.065, 0.0012), (0, 0, 0.003), m=bill), 'xy'))     # bottom face
# slightly fanned extra bills on top
for i, (off, rz) in enumerate(((-0.004, -6), (0.003, 5), (0.0, 2))):
    P.append(fit_uv(cube((0.14, 0.065, 0.001), (0, off, 0.034 + i * 0.0012), rot=(0, 0, R(rz)), m=bill), 'xy'))
# wrapping band
P += [cube((0.152, 0.016, 0.014), (0, 0, 0.018), m=band),
      cube((0.016, 0.076, 0.014), (0, 0, 0.018), m=band)]
simple('Cash_Stack', P, 'prop', 'stack of stylized (not real-currency) bills with paper edges and a green band, 14 cm')

# cash register
P = [cube((0.4, 0.36, 0.22), (0, 0, 0.13), m=regm, bevel=0.008),
     cube((0.36, 0.14, 0.16), (0, 0.08, 0.30), m=regm, bevel=0.006),  # display housing
     fit_uv(cube((0.22, 0.01, 0.08), (0, 0.0, 0.32), m=scr)),
     fit_uv(cube((0.32, 0.18, 0.01), (0, -0.04, 0.245), m=keys)),
     cube((0.14, 0.2, 0.04), (0, 0.05, 0.03), m=steeld),  # drawer
     cube((0.06, 0.02, 0.01), (0, -0.17, 0.14), m=steeld)]
simple('Cash_Register', P, 'prop', 'cash register, 40 cm, screen and keys face -Y, drawer toward -Y. Counter-top z=0')

# safe closed / open
def safe(name, open_=False):
    P = [cube((0.5, 0.45, 0.6), (0, 0.02, 0.3), m=safe_g, bevel=0.01),
         # door
         cube((0.44, 0.05, 0.52), ((0.35, -0.22, 0.3) if open_ else (0, -0.22, 0.3)),
              rot=(0, 0, R(-110) if open_ else 0), m=safe_g, bevel=0.006)]
    # The door rotation around its own center is wrong for a hinged door. Place a door whose origin we can't easily shift.
    # Rebuild door as a cube offset to the +X hinge when open.
    P = [cube((0.5, 0.45, 0.6), (0, 0.02, 0.3), m=safe_g, bevel=0.01)]
    if not open_:
        P.append(cube((0.44, 0.05, 0.52), (0, -0.22, 0.3), m=steeld, bevel=0.006))
        P.append(cyl(0.04, 0.02, (0.12, -0.25, 0.3), (R(90), 0, 0), gold, 10))  # dial
        P.append(cube((0.03, 0.03, 0.08), (-0.14, -0.26, 0.3), m=steeld))  # handle
    else:
        # door swung to the left, around the -X jamb
        P.append(cube((0.05, 0.44, 0.52), (-0.25, -0.42, 0.3), m=steeld, bevel=0.006))
        P.append(cyl(0.04, 0.02, (-0.28, -0.3, 0.3), (0, R(90), 0), gold, 10))
        # interior + cash
        P.append(cube((0.4, 0.35, 0.02), (0, 0.0, 0.18), m=steeld))
        P.append(cube((0.4, 0.35, 0.02), (0, 0.0, 0.38), m=steeld))
        for z in (0.22, 0.42):
            for x in (-0.1, 0.1):
                P.append(cube((0.1, 0.05, 0.02), (x, -0.05, z), m=bill))
    P.append(cube((0.52, 0.48, 0.04), (0, 0.02, 0.02), m=steeld))  # feet slab
    return simple(name, P, 'prop',
                  ('closed green safe, 50 cm, dial and handle face -Y' if not open_ else
                   'open green safe, door swung to -X, cash on the shelves, 50 cm'))
safe('Safe_Closed', False)
safe('Safe_Open', True)

# dynamite bundle
P = []
for i, (x, y) in enumerate(((-0.025, 0.0), (0.025, 0.0), (0.0, 0.022), (0.0, -0.022), (0.0, 0.0))):
    P.append(cyl(0.016, 0.22, (x, y, 0.12), m=dyn, seg=8))
    # UV wrap roughly automatic via box
P.append(cube((0.08, 0.08, 0.02), (0, 0, 0.12), m=yel))  # tape
# fuse
P.append(seg(Vector((0, 0, 0.23)), Vector((0.02, 0, 0.32)), 0.004, m=blk, sides=4))
simple('Dynamite_Bundle', P, 'prop', 'bundle of 5 TNT sticks, 22 cm, tape around the middle, fuse up. Game-prop, fictional')

# timer bomb with LED
P = [cube((0.22, 0.14, 0.1), (0, 0, 0.07), m=olive, bevel=0.006),
     fit_uv(cube((0.14, 0.01, 0.05), (0, -0.072, 0.09), m=led)),
     # sticks on the sides
     cyl(0.015, 0.18, (-0.13, 0, 0.08), (0, 0, 0), dyn, 8),
     cyl(0.015, 0.18, (0.13, 0, 0.08), (0, 0, 0), dyn, 8),
     # wires
     seg(Vector((-0.13, 0, 0.17)), Vector((-0.04, -0.04, 0.1)), 0.003, m=wred, sides=4),
     seg(Vector((0.13, 0, 0.17)), Vector((0.04, -0.04, 0.1)), 0.003, m=wblu, sides=4),
     cube((0.03, 0.02, 0.02), (0.07, -0.07, 0.05), m=blk)]  # switch
simple('Timer_Bomb', P, 'prop', 'game-prop timer bomb, 22 cm, red LED reads 00:10, face -Y. Fictional movie prop')

# grenade
P = [lathe([(0, 0), (0.028, 0), (0.035, 0.03), (0.035, 0.08), (0.028, 0.1), (0.02, 0.11), (0, 0.11)], olive, 10, close_top=True),
     cyl(0.014, 0.025, (0, 0, 0.125), m=metal, seg=8),
     # spoon / lever along +Y
     cube((0.012, 0.05, 0.01), (0, 0.03, 0.12), m=metal),
     torus(0.012, 0.003, (0, 0.0, 0.145), (R(90), 0, 0), metal, 8, 4)]  # pin ring
simple('Grenade', P, 'prop', 'game-prop grenade, 14 cm, pin up, sits on the base. Fictional')

# walkie-talkie
P = [cube((0.06, 0.03, 0.14), (0, 0, 0.08), m=gun, bevel=0.004),
     fit_uv(cube((0.05, 0.005, 0.1), (0, -0.016, 0.08), m=walk)),
     cyl(0.005, 0.08, (0.015, 0, 0.19), m=steeld, seg=6),  # antenna
     cube((0.02, 0.01, 0.015), (0, -0.018, 0.02), m=blk)]
weapon('Walkie_Talkie', P, (0, 0, 0.07),
       'walkie-talkie, 19 cm with antenna, face -Y. Origin at the base. Grip empty mid-body')

# handcuffs
P = [torus(0.04, 0.006, (-0.05, 0, 0.04), (R(90), 0, R(20)), steeld, 12, 5),
     torus(0.04, 0.006, (0.05, 0, 0.04), (R(90), 0, R(-20)), steeld, 12, 5),
     cube((0.04, 0.016, 0.02), (0, 0, 0.04), m=steeld, bevel=0.002),
     # short chain
     *[torus(0.008, 0.003, ((-1 + i) * 0.012, 0.0, 0.04), (0, R(90 if i % 2 else 0), 0), steeld, 8, 4) for i in range(3)]]
simple('Handcuffs', P, 'prop', 'open handcuffs, ~14 cm, lie on the floor (rings standing). Origin at the base')

# a simple wall bracket? skip

items = default_items()
for it in items:
    if it['label'] in ('Shotgun', 'Rifle', 'Baseball_Bat', 'Crowbar'):
        it['view'] = (0.8, -1, 0.3)
    if it['label'] in ('Safe_Closed', 'Safe_Open', 'Cash_Register', 'Duffel_Cash'):
        it['view'] = (0.7, -1, 0.35)

finish_pack(PACK, items, 'Realistic low-poly: Weapons and Props',
            'Game-style heist props (fictional, cartoonish, not real-weapon references): Pistol, Revolver, Shotgun, Rifle, Baseball_Bat, Crowbar, Flashlight, Duffel_Cash, Cash_Stack, Cash_Register, Safe_Closed, Safe_Open, Dynamite_Bundle, Timer_Bomb (LED 00:10), Grenade, Walkie_Talkie and Handcuffs. Guns have the barrel along -Y and a <Name>_Grip empty plus a `grip` custom property so `V.attach(char, prop, bone="hand.R")` drops them in a hand after posing (`aiming`, `carry_duffel`, etc.). Origins are at the base so props also sit on tables or the floor.',
            usage=["rob = V.append_asset('real_robbers', 'Robber_SkiMask', (0, 0, 0)); V.pose(rob, 'aiming')",
                   "gun = V.append_asset('real_weapons_props', 'Pistol', (0, 0, 0)); V.attach(rob, gun, bone='hand.R')",
                   "bag = V.append_asset('real_weapons_props', 'Duffel_Cash', (0, 0, 0)); V.pose(rob, 'carry_duffel'); V.attach(rob, bag, bone='hand.R', align='upright')"],
            cols=6)
