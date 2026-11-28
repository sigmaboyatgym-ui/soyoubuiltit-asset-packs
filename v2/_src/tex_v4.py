# v4 textures: zombies, robbers, weapons/props, fx, abandoned mall, abandoned shops, bunker. numpy + PIL only (procedural, original).
# python3 tex_v4.py zombies robbers props fx mall shops bunker   -> /workspace/assets_v2/textures/v4_*.png
import sys, math
sys.path.insert(0, '/workspace/assets_v2/_src')
from tex_v3 import *
from tex_v3 import _uv, _blob, _blur, MT
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
FONT_B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FONT_M = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'

def load(name): return np.asarray(Image.open(f'{OUT}/{name}.png').convert('RGB')).astype(np.float32) / 255

def grime(name, amt=0.35, seed=1, rgb=(70, 60, 45), stains=True):
    """Darken an existing texture with dirt / water stains (in place)."""
    a = load(name); n, w = a.shape[:2]
    g = np.asarray(Image.fromarray((fbm(n, 4, 4, seed) * 255).astype(np.uint8)).resize((w, n))).astype(np.float32) / 255
    m = np.clip((g - 0.45) * 2.4, 0, 1) * amt
    a = lerp(a, C(rgb), m)
    if stains:   # vertical drips
        r = np.random.default_rng(seed); xs = r.integers(0, w, 7)
        yy, xx = np.mgrid[0:n, 0:w].astype(np.float32)
        for x0 in xs:
            L = r.uniform(0.2, 0.7) * n; wd = r.uniform(2, 6)
            dm = np.exp(-((xx - x0) / wd) ** 2) * np.clip(1 - yy / L, 0, 1)
            a = lerp(a, a * 0.7, dm * 0.6)
    return save(name, a)

def torn(name, skin_rgb, seed=1, holes=5, dirt=0.45, blood=False):
    """Rips (skin showing, dark frayed rim) + grime on a clothing texture (in place). Not gory: just dirt and holes."""
    a = load(name); n, w = a.shape[:2]; u, v = _uv(n)
    r = np.random.default_rng(seed)
    a = lerp(a, C((80, 70, 52)), np.clip((fbm(n, 5, 4, seed + 3) - 0.5) * 2.0, 0, 1) * dirt)
    for i in range(holes):
        cu, cv = r.uniform(0.08, 0.92), r.uniform(0.1, 0.9); ru, rv = r.uniform(0.03, 0.08), r.uniform(0.02, 0.06)
        jag = 0.55 + 0.9 * fbm(n, 24, 2, seed + 10 + i)
        d = ((u - cu) / ru) ** 2 + ((v - cv) / rv) ** 2
        hole = d < jag * 0.8; rim = (d < jag * 1.25) & ~hole
        a[rim] = a[rim] * 0.45
        a[hole] = C(skin_rgb) * (0.75 + 0.2 * fbm(n, 10, 2, seed + i)[hole][..., None])
    return save(name, a)

def zombie_face(name, rgb, seed=1, lip=(96, 92, 96)):
    face_v3(name, rgb, seed=seed, blush=0.0, lip=lip, lip_amt=0.6, age=0.8, contour=1.6, liner=0.0, stubble=0.15)
    a = load(name); n = a.shape[0]; u, v = _uv(n)
    for cu in (0.3075, 0.6925):   # sunken dark sockets
        a = lerp(a, C((34, 30, 32)), np.clip(_blob(u, v, cu, 0.525, 0.11, 0.075, 2.2) * 1.2, 0, 1) * 0.75)
    a = lerp(a, C((70, 80, 64)), np.clip((fbm(n, 6, 4, seed + 7) - 0.5) * 2.5, 0, 1) * 0.5)   # mottling
    for i, (cu, cv) in enumerate(((0.2, 0.75), (0.78, 0.35), (0.6, 0.8))):                       # bruises
        a = lerp(a, C((88, 78, 96)), _blob(u, v, cu, cv, 0.08, 0.06) * 0.45)
    r = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    for k in range(0):   # (veins disabled: read as scratches at PS1 res)
        x0 = r.choice([0.1, 0.9]) * n; y0 = r.uniform(0.15, 0.75) * n; ang = r.uniform(0, math.pi)
        d = np.abs((xx - x0) * math.sin(ang) - (yy - y0) * math.cos(ang)); L = np.hypot(xx - x0, yy - y0)
        a = lerp(a, C((60, 70, 70)), (np.exp(-(d / 1.2) ** 2) * (L < n * 0.12)) * 0.5)
    return save(name, a)

def zskin(name, rgb, seed):
    MT.skin(name, rgb, seed=seed); a = load(name); n = a.shape[0]
    a = lerp(a, C((80, 74, 88)), np.clip((fbm(n, 5, 4, seed + 1) - 0.55) * 3, 0, 1) * 0.45)
    a = lerp(a, C((70, 76, 58)), np.clip((fbm(n, 9, 3, seed + 2) - 0.5) * 3, 0, 1) * 0.35)
    return save(name, a)

def decal(name, kind, n=128, seed=1, text=None, rgb=(220, 40, 160)):
    """RGBA decals: bullet_hole, scorch, graffiti, crack."""
    u, v = _uv(n); r = np.random.default_rng(seed); A = np.zeros((n, n)); c = np.zeros((n, n, 3))
    if kind == 'bullet_hole':
        d = np.hypot(u - 0.5, v - 0.5)
        A = np.clip((0.42 - d) / 0.05, 0, 1) * 0.0
        yy, xx = np.mgrid[0:n, 0:n]
        im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
        for k in range(9):
            ang = r.uniform(0, 2 * math.pi); L = r.uniform(0.18, 0.42) * n
            dr.line([n / 2, n / 2, n / 2 + math.cos(ang) * L, n / 2 + math.sin(ang) * L], fill=(40, 40, 40, 170), width=1)
        dr.ellipse([n * 0.36, n * 0.36, n * 0.64, n * 0.64], fill=(120, 118, 112, 200))
        dr.ellipse([n * 0.42, n * 0.42, n * 0.58, n * 0.58], fill=(12, 10, 10, 255))
        return save(name, np.asarray(im).astype(np.float32) / 255)
    if kind == 'scorch':
        d = np.hypot(u - 0.5, v - 0.5) * (0.8 + 0.5 * fbm(n, 6, 4, seed))
        A = np.clip((0.45 - d) / 0.25, 0, 1) ** 1.3
        c = np.ones((n, n, 3)) * C((16, 12, 10)) * (0.8 + 0.6 * fbm(n, 12, 2, seed + 1)[..., None])
        return save(name, np.dstack([c, A * 0.95]))
    if kind == 'graffiti':
        w, h = n * 2, n
        im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
        for k in range(3):   # spray swirls / arcs
            cx, cy, rr = r.uniform(0.1, 0.9) * w, r.uniform(0.2, 0.8) * h, r.uniform(0.15, 0.4) * h
            dr.arc([cx - rr * 1.6, cy - rr, cx + rr * 1.6, cy + rr], r.uniform(0, 180), r.uniform(200, 340), fill=(*[int(x) for x in r.integers(40, 255, 3)], 210), width=5)
        f = ImageFont.truetype(FONT_B, int(h * 0.36))
        while f.getlength(text) > w * 0.9: f = ImageFont.truetype(FONT_B, f.size - 2)
        dr.text((w / 2 + 4, h / 2 + 4), text, font=f, fill=(10, 10, 10, 230), anchor='mm')
        dr.text((w / 2, h / 2), text, font=f, fill=(*rgb, 255), anchor='mm', stroke_width=3, stroke_fill=(250, 250, 250, 255))
        im = im.rotate(r.uniform(-6, 6), resample=Image.BILINEAR)
        a = np.asarray(im).astype(np.float32) / 255
        a[..., 3] *= np.clip(0.7 + 0.6 * fbm(h, 8, 3, seed, aspect=2), 0, 1)   # spray breakup
        return save(name, a)

def panel(name, w, h, bg, items, seed=1):
    """Generic device faceplate: items = [('rect'|'circle'|'text', box, fill, txt?)] in 0..1 coords."""
    im = Image.new('RGB', (w, h), tuple(bg)); dr = ImageDraw.Draw(im)
    for it in items:
        k, (x0, y0, x1, y1), fill = it[:3]; bb = [x0 * w, y0 * h, x1 * w, y1 * h]
        if k == 'rect': dr.rectangle(bb, fill=tuple(fill))
        elif k == 'circle': dr.ellipse(bb, fill=tuple(fill), outline=(20, 20, 20), width=1)
        elif k == 'text':
            f = ImageFont.truetype(it[4] if len(it) > 4 else FONT_B, max(6, int((y1 - y0) * h)))
            while f.getlength(it[3]) > (x1 - x0) * w and f.size > 6: f = ImageFont.truetype(f.path, f.size - 1)
            dr.text(((x0 + x1) / 2 * w, (y0 + y1) / 2 * h), it[3], font=f, fill=tuple(fill), anchor='mm')
    a = np.asarray(im).astype(np.float32) / 255
    return save(name, a * (0.93 + 0.1 * fbm(h, 4, 2, seed, aspect=w / h)[..., None]))

def corrugated(name, rgb, n=256, k=16, rust=0.3, seed=1):
    u, v = _uv(n)
    c = col(rgb, fbm(n, 4, 3, seed), 0.08) * (0.78 + 0.22 * (0.5 + 0.5 * np.sin(2 * math.pi * v * k)))[..., None]
    c = lerp(c, C((120, 66, 34)), np.clip((fbm(n, 6, 4, seed + 1) - 0.6) * 3, 0, 1) * rust)
    return save(name, c + grain(n, 0.03, seed)[..., None])

def flames(name, n=128, seed=1):
    u, v = _uv(n)
    f = fbm(n, 4, 4, seed) * 0.6 + (1 - v) * 0.6
    c = lerp(lerp(np.ones((n, n, 3)) * C((255, 250, 180)), C((255, 150, 30)), np.clip((f - 0.5) * 3, 0, 1)), C((200, 50, 10)), np.clip((0.75 - f) * 3, 0, 1))
    return save(name, c)


def can_label_front(name, bg, band_c, fg, text, w=256, h=192):
    """Cylindrical-UV label: the word sits at u=0.25 (the -Y face) and again at u=0.75, each in a 0.38-wide panel, so it never wraps off the front."""
    im = Image.new('RGB', (w, h), tuple(bg)); d = ImageDraw.Draw(im)
    d.rectangle([0, int(h * 0.27), w, int(h * 0.73)], fill=tuple(band_c))
    for y in (0.27, 0.73): d.rectangle([0, int(h * y) - 3, w, int(h * y) + 3], fill=(236, 190, 60))
    fp = FONT_B
    sz = int(h * 0.28)
    f = ImageFont.truetype(fp, sz)
    maxw = w * 0.36
    while f.getlength(text) > maxw and f.size > 8: f = ImageFont.truetype(fp, f.size - 1)
    for cx in (int(0.25 * w), int(0.75 * w)):
        d.text((cx, h * 0.5), text, font=f, fill=tuple(fg), anchor='mm')
    a = np.asarray(im).astype(np.float32) / 255
    return save(name, a)

def fire_card(name, n=64, seed=1):
    """Crunchy low-res fire card (transparent edges) for billboard shells."""
    u, v = _uv(n)
    f = fbm(n, 4, 4, seed) * 0.55 + (1 - v) * 0.7
    f = np.clip(f * (0.4 + 0.8 * (1 - np.abs(u - 0.5) * 2)), 0, 1)
    rgb = lerp(lerp(np.ones((n, n, 3)) * C((255, 250, 180)), C((255, 120, 20)), np.clip((f - 0.45) * 3, 0, 1)),
               C((160, 30, 8)), np.clip((0.7 - f) * 3, 0, 1))
    a = np.clip((f - 0.22) * 3.2, 0, 1)
    out = np.dstack([rgb, a])
    return save(name, out)

def zombies():
    S = {'office': (150, 162, 140), 'cop': (140, 154, 136), 'teen': (158, 166, 142), 'builder': (132, 146, 124), 'crawler': (146, 152, 134), 'shopper': (160, 166, 150)}
    for i, (k, rgb) in enumerate(S.items()):
        zskin(f'v4_zskin_{k}', rgb, 600 + i); zombie_face(f'v4_zface_{k}', rgb, seed=610 + i)
        MT.plastic(f'v4_zlip_{k}', (96, 88, 94), seed=620 + i)
    eye_v3('v4_eye_zombie', (214, 210, 180), iris_r=0.42, pupil_r=0.06, sclera=(72, 66, 58), seed=630)
    hair_v3('v4_zhair_brown', (62, 50, 40), seed=631, grey=0.15); hair_v3('v4_zhair_black', (30, 28, 26), seed=632, grey=0.1)
    hair_v3('v4_zhair_blond', (150, 130, 90), seed=633, grey=0.2); hair_v3('v4_zhair_grey', (120, 116, 110), seed=634, grey=0.3)
    sk = {k: tuple(int(x * 0.9) for x in v) for k, v in S.items()}
    MT.fabric('v4_zshirt_white', (214, 212, 200), seed=640, folds=0.25); torn('v4_zshirt_white', sk['office'], 641)
    MT.fabric('v4_zslacks_grey', (78, 80, 84), seed=642, folds=0.25); torn('v4_zslacks_grey', sk['office'], 643, holes=3)
    MT.fabric('v4_ztie_red', (120, 26, 30), seed=644)
    MT.fabric('v4_zsec_shirt', (92, 104, 128), seed=645, folds=0.2); torn('v4_zsec_shirt', sk['cop'], 646)
    MT.fabric('v4_zsec_pants', (34, 36, 44), seed=647, folds=0.2); torn('v4_zsec_pants', sk['cop'], 648, holes=3)
    knit('v4_zhoodie_red', (150, 40, 40), seed=649, amt=0.06); torn('v4_zhoodie_red', sk['teen'], 650)
    MT.denim('v4_zjeans', (64, 82, 116)); torn('v4_zjeans', sk['teen'], 651, holes=4)
    knit('v4_zvest_orange', (236, 110, 30), seed=652, amt=0.04)
    a = load('v4_zvest_orange'); n = a.shape[0]; u, v = _uv(n)
    for z0 in (0.3, 0.62): a[(v > z0) & (v < z0 + 0.06)] = C((200, 204, 200))
    save('v4_zvest_orange', a); torn('v4_zvest_orange', sk['builder'], 653, holes=4)
    MT.denim('v4_zjeans_work', (78, 92, 120)); torn('v4_zjeans_work', sk['builder'], 654, holes=3)
    knit('v4_ztee_green', (70, 96, 70), seed=655, amt=0.05); torn('v4_ztee_green', sk['crawler'], 656, holes=6)
    knit('v4_zcardigan', (190, 150, 60), seed=657, rib=20, amt=0.12); torn('v4_zcardigan', sk['shopper'], 658)
    MT.fabric('v4_zskirt', (90, 70, 90), seed=659); torn('v4_zskirt', sk['shopper'], 660, holes=3)
    sole_tex('v4_zshoe_black', (34, 32, 30), (20, 20, 20)); grime('v4_zshoe_black', 0.4, 661, stains=False)
    sole_tex('v4_zsneaker', (200, 200, 196), (220, 218, 214)); grime('v4_zsneaker', 0.6, 662, stains=False)
    sole_tex('v4_zboot', (96, 70, 44), (40, 32, 26), frac=0.25); grime('v4_zboot', 0.4, 663, stains=False)
    MT.plastic('v4_hardhat', (236, 196, 40), seed=664); grime('v4_hardhat', 0.3, 665, stains=False)
    MT.plastic('v4_zsock', (150, 146, 136), seed=666)
    text_label('v4_patch_mallsec', (92, 104, 128), (240, 230, 200), ['MALL', 'SECURITY'], w=128, h=80, sizes=[26, 18])
    print('ok zombies')

def robbers():
    knit('v4_knit_black', (26, 26, 28), seed=700, rib=40, amt=0.18)
    S = {'r1': (214, 170, 140), 'r2': (176, 124, 92), 'r3': (230, 196, 170), 'guard': (120, 82, 60), 'cop2': (226, 184, 156), 'clerk': (200, 156, 120)}
    for i, (k, rgb) in enumerate(S.items()):
        MT.skin(f'v4_skin_{k}', rgb, seed=701 + i); MT.plastic(f'v4_lip_{k}', tuple(int(x * 0.75) for x in rgb), seed=710 + i)
    # ski mask: knit everywhere, eye + mouth holes with skin
    knit('v4_skimask', (24, 24, 26), n=512, seed=720, rib=60, amt=0.2); a = load('v4_skimask'); n = a.shape[0]; u, v = _uv(n)
    face_v3('v4_tmpface', S['r1'], seed=721, blush=0.08, stubble=0.2); f = load('v4_tmpface')
    hole = np.clip(_blob(u, v, 0.5, 0.52, 0.36, 0.075, 4) * 1.4, 0, 1) + np.clip(_blob(u, v, 0.5, 0.222, 0.13, 0.05, 3) * 1.4, 0, 1)
    rim = np.clip(_blob(u, v, 0.5, 0.52, 0.4, 0.1, 4) * 1.4, 0, 1) + np.clip(_blob(u, v, 0.5, 0.222, 0.16, 0.07, 3) * 1.4, 0, 1)
    a = lerp(a, a * 0.5, np.clip(rim, 0, 1)); a = lerp(a, f, np.clip(hole * 1.3, 0, 1)); save('v4_face_skimask', a)
    # hoodie robber: face + black bandana over nose/mouth
    face_v3('v4_face_r2', S['r2'], seed=722, blush=0.04, lip=(120, 80, 66), lip_amt=0.3, contour=1.1); a = load('v4_face_r2')
    band = load('v4_knit_black')[:n // 2 if n > 256 else n, :]; band = np.asarray(Image.fromarray((band * 255).astype(np.uint8)).resize((a.shape[1], a.shape[0]))).astype(np.float32) / 255
    na = a.shape[0]; uu, vv = _uv(na)
    m = (vv < 0.4 - 0.05 * np.cos((uu - 0.5) * math.pi * 2)).astype(np.float32)
    dots = (np.sin(uu * 90) * np.sin(vv * 90) > 0.85).astype(np.float32)
    bandana = lerp(band * 1.3, C((200, 200, 200)), dots * 0.7)
    a = lerp(a, bandana, m); save('v4_face_bandana', a)
    # stripes robber: domino eye mask
    face_v3('v4_face_r3', S['r3'], seed=723, blush=0.12, lip=(170, 110, 100), lip_amt=0.4, stubble=0.5); a = load('v4_face_r3')
    na = a.shape[0]; uu, vv = _uv(na)
    m = np.clip(_blob(uu, vv, 0.5, 0.525, 0.46, 0.07, 4) * 1.5, 0, 1)
    eyes = np.clip(_blob(uu, vv, 0.3075, 0.515, 0.07, 0.035) + _blob(uu, vv, 0.6925, 0.515, 0.07, 0.035), 0, 1)
    a = lerp(a, C((16, 16, 18)), np.clip(m - eyes * 1.2, 0, 1)); save('v4_face_domino', a)
    face_v3('v4_face_guard', S['guard'], seed=724, blush=0.0, lip=(110, 70, 60), lip_amt=0.35, stubble=0.3, contour=1.1)
    face_v3('v4_face_cop2', S['cop2'], seed=725, blush=0.1, lip=(180, 120, 110), lip_amt=0.45, liner=0.3)
    face_v3('v4_face_clerk', S['clerk'], seed=726, blush=0.08, lip=(150, 100, 86), lip_amt=0.35, freckles=0.004)
    stripes_tex('v4_stripes_bw', (232, 230, 224), (24, 24, 26), n=128, k=8)
    MT.fabric('v4_jacket_black', (30, 30, 32), seed=730, folds=0.25); knit('v4_hoodie_grey', (96, 98, 102), seed=731, amt=0.06)
    MT.denim('v4_jeans_black', (40, 42, 48)); MT.fabric('v4_cargo_olive', (76, 78, 56), seed=732, folds=0.25)
    MT.plastic('v4_glove_black', (28, 26, 26), seed=733); MT.leather('v4_glove_leather', (60, 40, 28), seed=734)
    MT.fabric('v4_guard_shirt', (176, 186, 200), seed=735, folds=0.15); MT.fabric('v4_guard_pants', (30, 30, 34), seed=736, folds=0.2)
    text_label('v4_patch_security', (30, 30, 34), (236, 236, 236), ['SECURITY'], w=128, h=48, sizes=[18])
    text_label('v4_logo_security', (26, 26, 30), (230, 230, 230), ['SECURITY'], w=128, h=48, sizes=[18])
    MT.fabric('v4_cap_black', (26, 26, 28), seed=737)
    knit('v4_polo_red', (176, 36, 40), seed=738, rib=40, amt=0.05); MT.fabric('v4_apron_green', (40, 96, 64), seed=739, folds=0.15)
    text_label('v4_nametag', (240, 240, 236), (30, 30, 30), ['HI, I\'M', 'SAM'], w=96, h=64, sizes=[14, 24], stripe=(0, 0.22, (200, 40, 40)))
    sole_tex('v4_boot_black', (30, 28, 28), (14, 14, 14), frac=0.25); sole_tex('v4_sneaker_grey', (110, 110, 116), (220, 218, 214))
    hair_v3('v4_hair_r3', (60, 44, 30), seed=740); hair_v3('v4_hair_clerk', (44, 30, 22), seed=741, curl=0.4); hair_v3('v4_hair_cop2', (150, 100, 50), seed=742)
    print('ok robbers')

def props():
    MT.plastic('v4_gunmetal', (52, 54, 58), seed=800); MT.plastic('v4_gun_black', (26, 26, 28), seed=801); MT.wood('v4_wood_stock', (120, 70, 38), seed=802, ring=8)
    brushed('v4_steel_matte', (150, 152, 156), seed=803); MT.wood('v4_wood_bat', (214, 182, 130), seed=804, ring=5); MT.paint('v4_paint_red', (170, 30, 30), seed=805)
    MT.fabric('v4_duffel', (30, 32, 36), seed=806, weave=0.15, folds=0.3); MT.bill('v4_bill'); MT.plastic('v4_olive', (78, 86, 52), seed=807)
    a = np.ones((64, 128, 3)) * C((176, 196, 160)); a[:, ::3] *= 0.86; a[24:40, :] = C((196, 170, 90)); save('v4_cash_side', a + grain(64, 0.04, 808, aspect=2)[..., None])
    MT.paint('v4_safe_green', (44, 62, 52), seed=809); MT.paint('v4_register', (60, 62, 66), seed=810)
    text_label('v4_dynamite', (190, 30, 26), (250, 240, 220), ['TNT'], w=128, h=64, sizes=[30])
    panel('v4_led_timer', 128, 48, (8, 8, 8), [('text', (0.05, 0.1, 0.95, 0.9), (255, 30, 20), '00:10', FONT_M)])
    panel('v4_register_screen', 96, 48, (20, 40, 30), [('text', (0.05, 0.15, 0.95, 0.85), (90, 255, 140), '$0.00', FONT_M)])
    panel('v4_walkie_face', 64, 128, (26, 26, 28), [('rect', (0.1, 0.08, 0.9, 0.4), (70, 70, 74)), ('rect', (0.15, 0.48, 0.85, 0.62), (110, 160, 110)),
          ('circle', (0.2, 0.7, 0.45, 0.82), (60, 60, 64)), ('circle', (0.55, 0.7, 0.8, 0.82), (200, 40, 40))])
    panel('v4_register_keys', 128, 96, (70, 72, 76), [*(('rect', (0.06 + c * 0.22, 0.08 + r * 0.22, 0.24 + c * 0.22, 0.26 + r * 0.22), (220, 216, 206)) for c in range(4) for r in range(4))])
    MT.plastic('v4_yellow', (230, 190, 40), seed=811); MT.plastic('v4_wire_red', (200, 30, 30), seed=812); MT.plastic('v4_wire_blue', (40, 70, 200), seed=813)
    MT.paint('v4_flashlight', (40, 40, 44), seed=814); MT.plastic('v4_gold', (214, 170, 60), seed=815); MT.fabric('v4_sack', (180, 156, 110), seed=816)
    text_label('v4_sack_label', (180, 156, 110), (40, 90, 40), ['$'], w=64, h=64, sizes=[44])
    print('ok props')

def fx():
    flames('v4_fire'); flames('v4_fire2', seed=2)
    fire_card('v4_fire_card'); fire_card('v4_fire_card2', seed=3); fire_card('v4_fire_card3', seed=5)
    MT.concrete('v4_smoke', (90, 88, 86), seed=820, spread=0.2); MT.concrete('v4_dust', (176, 160, 130), seed=821, spread=0.15)
    decal('v4_decal_bullet', 'bullet_hole', seed=822); decal('v4_decal_scorch', 'scorch', n=256, seed=823)
    MT.concrete('v4_debris', (130, 126, 118), seed=824, spread=0.2, specks=0.15); MT.plastic('v4_glass_shard', (170, 196, 200), seed=825)
    print('ok fx')

def mall():
    tiles('v4_mall_floor', (206, 198, 184), (120, 112, 100), rows=4, seed=830, gw=0.02, spread=0.06); grime('v4_mall_floor', 0.5, 831)
    MT.stucco('v4_mall_wall', (196, 186, 166), seed=832); grime('v4_mall_wall', 0.45, 833)
    corrugated('v4_shutter', (150, 152, 150), k=20, rust=0.45, seed=834); grime('v4_shutter', 0.3, 835)
    for k, (txt, bg, fg) in {'shoes': ('SHOE PALACE', (40, 40, 60), (240, 200, 80)), 'games': ('GAME ZONE', (30, 20, 40), (90, 220, 255)),
                              'candy': ('CANDY CO.', (200, 80, 140), (255, 240, 250)), 'tech': ('TECH HUB', (20, 30, 50), (240, 240, 240)),
                              'food': ('FOOD COURT', (160, 60, 30), (255, 220, 120)), 'cinema': ('CINEMA 6', (60, 10, 10), (255, 210, 90))}.items():
        sign(f'v4_msign_{k}', bg, fg, txt, 512, 96, border=fg); grime(f'v4_msign_{k}', 0.4, 836 + len(k), stains=False)
    MT.concrete('v4_mall_ceiling', (200, 196, 186), seed=840, spread=0.06); grime('v4_mall_ceiling', 0.5, 841)
    tiles('v4_ceiling_tiles', (214, 210, 200), (150, 146, 140), rows=4, seed=842, gw=0.02); grime('v4_ceiling_tiles', 0.55, 843)
    MT.plastic('v4_metal_dark', (60, 62, 64), seed=844); grime('v4_metal_dark', 0.3, 845, stains=False)
    corrugated('v4_esc_step', (110, 112, 114), k=40, rust=0.2, seed=846); MT.plastic('v4_rail_black', (24, 24, 26), seed=847)
    MT.paint('v4_esc_side', (176, 178, 180), seed=848); grime('v4_esc_side', 0.4, 849)
    MT.concrete('v4_fountain', (190, 180, 160), seed=850); grime('v4_fountain', 0.6, 851)
    a = col((60, 70, 40), fbm(128, 6, 4, 852), 0.3); save('v4_sludge', a)
    MT.leaves('v4_dead_leaves', (110, 84, 50), seed=853); MT.bark('v4_dead_stem', (80, 64, 46), seed=854); dirt('v4_dry_soil', (96, 76, 56), seed=855)
    MT.wood('v4_bench_wood', (130, 96, 62), seed=856, ring=6); grime('v4_bench_wood', 0.4, 857, stains=False)
    MT.paper('v4_trash_paper', lined=False); MT.cardboard('v4_trash_card', seed=858); MT.plastic('v4_trash_bag', (30, 30, 32), seed=859)
    decal('v4_graffiti_dead', 'graffiti', 128, 860, text='DEAD MALL', rgb=(240, 60, 160)); decal('v4_graffiti_run', 'graffiti', 128, 861, text='RUN', rgb=(80, 230, 90))
    decal('v4_graffiti_noexit', 'graffiti', 128, 862, text='NO EXIT', rgb=(255, 200, 40))
    sign('v4_mall_directory', (30, 50, 90), (240, 240, 240), 'MALL MAP', 192, 96)
    tint_glass('v4_glass_dirty', base=(60, 70, 72), seed=863)
    print('ok mall')

def shops():
    tiles('v4_lino_dirty', (200, 196, 186), (170, 166, 158), rows=6, seed=870, gw=0.01); grime('v4_lino_dirty', 0.5, 871)
    MT.paint('v4_store_wall', (214, 210, 196), seed=872); grime('v4_store_wall', 0.4, 873)
    panel('v4_pawn_sign', 512, 128, (200, 160, 40), [('text', (0.05, 0.1, 0.95, 0.9), (30, 20, 10), 'PAWN & GOLD')]); grime('v4_pawn_sign', 0.3, 874, stains=False)
    panel('v4_quickmart_sign', 512, 128, (220, 40, 40), [('text', (0.05, 0.1, 0.95, 0.9), (255, 255, 255), 'QUICK MART 24/7')]); grime('v4_quickmart_sign', 0.3, 875, stains=False)
    panel('v4_bank_sign', 512, 96, (24, 40, 70), [('text', (0.05, 0.15, 0.95, 0.85), (230, 200, 120), 'FIRST CITY BANK')])
    MT.fabric('v4_velvet', (90, 20, 30), seed=876); MT.fabric('v4_velvet_black', (24, 22, 26), seed=877)
    MT.granite('v4_marble', (214, 208, 200), seed=878); tiles('v4_bank_floor', (220, 214, 204), (170, 160, 150), rows=3, seed=879, gw=0.012)
    brushed('v4_vault_steel', (150, 150, 148), seed=880); MT.wood('v4_wood_dark', (80, 50, 32), seed=881, ring=8)
    panel('v4_gas_canopy', 512, 64, (230, 230, 226), [('rect', (0, 0.6, 1, 0.8), (200, 30, 30)), ('rect', (0, 0.84, 1, 0.92), (30, 60, 160)), ('text', (0.3, 0.05, 0.7, 0.55), (200, 30, 30), 'GAS')])
    panel('v4_gas_fascia', 512, 80, (200, 30, 30), [('rect', (0, 0.0, 1, 0.12), (250, 250, 245)), ('rect', (0, 0.88, 1, 1), (250, 250, 245)), ('text', (0.15, 0.2, 0.85, 0.8), (250, 250, 245), 'GAS')])
    panel('v4_gas_pump', 128, 256, (220, 220, 216), [('rect', (0, 0, 1, 0.12), (200, 30, 30)), ('rect', (0.15, 0.2, 0.85, 0.38), (20, 30, 24)),
          ('text', (0.2, 0.22, 0.8, 0.36), (90, 255, 140), '00.00', FONT_M), ('rect', (0.2, 0.48, 0.8, 0.6), (40, 40, 44)), ('text', (0.1, 0.65, 0.9, 0.78), (30, 60, 160), 'REGULAR'), ('text', (0.1, 0.8, 0.9, 0.92), (200, 30, 30), '87')])
    grime('v4_gas_pump', 0.35, 882)
    panel('v4_gas_price', 128, 256, (20, 20, 22), [('text', (0.05, 0.02, 0.95, 0.18), (240, 240, 240), 'GAS'), ('text', (0.1, 0.25, 0.9, 0.45), (255, 60, 40), '3.89', FONT_M),
          ('text', (0.1, 0.5, 0.9, 0.7), (255, 60, 40), '4.19', FONT_M), ('text', (0.1, 0.75, 0.9, 0.95), (255, 60, 40), '4.59', FONT_M)])
    MT.paint('v4_paint_drum', (40, 70, 130), seed=883); grime('v4_paint_drum', 0.5, 884)
    product_strip('v4_shelf_looted', [((220, 50, 40), (255, 220, 60), 'CHIPS', 0.09, 0.8), ((60, 120, 200), (255, 255, 255), 'FLAKES', 0.11, 0.92)], seed=885)
    a = load('v4_shelf_looted'); n, w = a.shape[:2]; r = np.random.default_rng(886)
    for i in range(0, w, 32):   # most facings are empty: dark shelf back
        if r.random() < 0.75: a[:, i:i + 32] = C((50, 48, 46)) * (0.9 + 0.1 * r.random())
    save('v4_shelf_looted', a)
    tint_glass('v4_glass_broken', base=(30, 36, 40), seed=887)
    MT.plastic('v4_jewel_gold', (214, 176, 70), seed=888); MT.plastic('v4_jewel_silver', (190, 192, 196), seed=889)
    panel('v4_pawn_wall', 256, 128, (120, 100, 70), [('rect', (0.05, 0.1, 0.3, 0.55), (40, 40, 44)), ('rect', (0.36, 0.1, 0.62, 0.5), (150, 90, 40)), ('rect', (0.7, 0.15, 0.95, 0.5), (200, 200, 200)),
          ('text', (0.1, 0.65, 0.9, 0.9), (250, 240, 200), 'WE BUY GOLD')])
    print('ok shops')

def bunker():
    MT.concrete('v4_bunker_concrete', (128, 126, 120), seed=900, spread=0.14, specks=0.12); grime('v4_bunker_concrete', 0.4, 901)
    MT.concrete('v4_bunker_floor', (100, 98, 94), seed=902, spread=0.12); grime('v4_bunker_floor', 0.35, 903, stains=False)
    MT.paint('v4_od_green', (72, 82, 58), seed=904); grime('v4_od_green', 0.35, 905, stains=False)
    MT.paint('v4_steel_grey', (100, 104, 106), seed=906); grime('v4_steel_grey', 0.35, 907)
    stripes_tex('v4_hazard', (230, 190, 30), (24, 24, 24), n=128, k=6, horiz=False)
    a = load('v4_hazard'); n = a.shape[0]; yy, xx = np.mgrid[0:n, 0:n]; a = np.where((((xx + yy) // (n // 6)) % 2 == 0)[..., None], C((230, 190, 30)), C((24, 24, 24))); save('v4_hazard', a)
    MT.fabric('v4_mattress', (90, 100, 70), seed=908, weave=0.12); MT.fabric('v4_wool_grey', (110, 106, 100), seed=909, weave=0.15, folds=0.3)
    can_label_front('v4_can_beans', (160, 40, 30), (240, 200, 60), (250, 240, 220), 'BEANS'); can_label_front('v4_can_ration', (70, 80, 50), (200, 190, 140), (240, 230, 200), 'RATIONS')
    MT.plastic('v4_jug_blue', (90, 140, 200), seed=910)
    panel('v4_radio_face', 256, 128, (60, 66, 52), [('rect', (0.05, 0.1, 0.5, 0.45), (230, 200, 120)), ('text', (0.07, 0.15, 0.48, 0.4), (40, 30, 20), '88  96  104', FONT_M),
          ('circle', (0.58, 0.12, 0.74, 0.44), (30, 30, 30)), ('circle', (0.8, 0.12, 0.96, 0.44), (30, 30, 30)), ('circle', (0.1, 0.58, 0.22, 0.82), (200, 40, 30)),
          ('rect', (0.3, 0.6, 0.95, 0.85), (40, 42, 40))])
    panel('v4_crt_green', 128, 96, (6, 20, 8), [('text', (0.05, 0.05, 0.95, 0.22), (80, 255, 110), 'SYS ONLINE', FONT_M), ('text', (0.05, 0.3, 0.95, 0.46), (80, 255, 110), 'RAD: 0.03', FONT_M),
          ('text', (0.05, 0.54, 0.95, 0.7), (80, 255, 110), 'AIR: OK', FONT_M), ('text', (0.05, 0.78, 0.6, 0.94), (80, 255, 110), '> _', FONT_M)])
    panel('v4_crt_map', 128, 96, (6, 14, 20), [('rect', (0.1, 0.1, 0.9, 0.9), (10, 40, 50)), ('circle', (0.45, 0.4, 0.55, 0.52), (255, 60, 40)), ('text', (0.05, 0.02, 0.6, 0.14), (90, 220, 255), 'SECTOR 7', FONT_M)])
    panel('v4_generator', 256, 128, (70, 82, 56), [('rect', (0.05, 0.1, 0.4, 0.6), (30, 30, 30)), ('circle', (0.1, 0.18, 0.2, 0.38), (230, 230, 220)), ('circle', (0.25, 0.18, 0.35, 0.38), (230, 230, 220)),
          ('rect', (0.5, 0.1, 0.95, 0.3), (230, 190, 30)), ('text', (0.5, 0.1, 0.95, 0.3), (20, 20, 20), 'DANGER'), ('text', (0.05, 0.7, 0.95, 0.92), (230, 230, 220), 'GEN-5000')])
    panel('v4_wall_map', 256, 192, (200, 190, 150), [('rect', (0.1, 0.2, 0.45, 0.6), (150, 170, 120)), ('rect', (0.5, 0.3, 0.9, 0.8), (150, 170, 120)), ('circle', (0.3, 0.35, 0.36, 0.43), (200, 30, 30)),
          ('text', (0.1, 0.03, 0.9, 0.15), (60, 40, 30), 'EVACUATION ROUTES')])
    panel('v4_supply_crate', 128, 64, (120, 96, 60), [('text', (0.1, 0.2, 0.9, 0.8), (40, 30, 20), 'SUPPLIES')])
    MT.fabric('v4_sandbag', (150, 136, 100), seed=911, weave=0.2, folds=0.3); MT.plastic('v4_jerrycan', (150, 40, 30), seed=912)
    panel('v4_blast_sign', 256, 64, (230, 190, 30), [('text', (0.05, 0.1, 0.95, 0.9), (20, 20, 20), 'BLAST DOOR - KEEP SHUT')])
    panel('v4_firstaid', 96, 64, (230, 230, 226), [('rect', (0.42, 0.15, 0.58, 0.85), (200, 30, 30)), ('rect', (0.25, 0.4, 0.75, 0.6), (200, 30, 30))])
    print('ok bunker')

if __name__ == '__main__':
    for w in (sys.argv[1:] or ['zombies']): globals()[w]()
