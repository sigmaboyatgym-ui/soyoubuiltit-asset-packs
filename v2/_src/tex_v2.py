# Procedural textures for the v2 packs (numpy + PIL only; nothing downloaded -> all original / CC0-compatible).
import sys, os, math
sys.path.insert(0, '/workspace/assets_realpoly/_src')
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import make_tex as MT
OUT = '/workspace/assets_v2/textures'; os.makedirs(OUT, exist_ok=True)
MT.OUT = OUT
from make_tex import noise, fbm, col, grain, lerp, save

def C(rgb): return np.array(rgb, np.float32) / 255

def furgrain(h, w, seed, stretch=8):
    r = np.random.default_rng(seed)
    g = r.random((max(2, h // stretch), w)).astype(np.float32)
    g = np.asarray(Image.fromarray(g).resize((w, h), Image.BILINEAR))
    return g

def tube_fur(name, base, dark, belly, stripes=0.8, k=5, n=256, seed=1, dorsal=0.5, patches=None, rings_only=False, tip=None):
    """Tube-UV fur: u (x) = around the body (0/1 = top/dorsal, 0.5 = belly), v (y) = along the body, tiles in both.
    k stripes per repeat. Stripes fade toward the belly."""
    h = w = n
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); u = xx / w; v = 1 - yy / h
    bellym = 0.5 - 0.5 * np.cos(2 * math.pi * u)            # 0 dorsal .. 1 belly
    warp = (fbm(n, 3, 3, seed + 1) - 0.5) * 0.35 + 0.18 * np.sin(2 * math.pi * u) ** 2
    s = np.sin(2 * math.pi * (v * k + warp))
    band = np.clip((s - 0.05) * 2.2, 0, 1)
    breakup = np.clip((fbm(n, 6, 3, seed + 5) - 0.25) * 2.2, 0.3, 1)
    sm = band * breakup * stripes * np.clip(1.15 - bellym * 1.5, 0, 1)
    if not rings_only:
        sm = np.maximum(sm, dorsal * np.exp(-((np.minimum(u, 1 - u)) / 0.07) ** 2) * (0.6 + 0.4 * breakup))
    c = lerp(C(base), C(dark), sm)
    c = lerp(c, C(belly), np.clip((bellym - 0.62) * 3.2, 0, 1))
    if patches:   # (rgb, threshold) calico-style blobs
        for i, (rgb, th) in enumerate(patches):
            pm = np.clip((fbm(n, 3, 4, seed + 40 + i) - th) * 8, 0, 1) * np.clip(1.3 - bellym * 1.4, 0, 1)
            c = lerp(c, C(rgb), pm)
    g = furgrain(h, w, seed, 10)
    c = c * (0.84 + 0.28 * g[..., None]) + grain(n, 0.04, seed)[..., None]
    return save(name, c)

def cat_face(name, base, dark, light, nose=(196, 128, 122), n=256, seed=3, mstripes=True, mask=None):
    """Front-projected cat head: u across head width, v up. Eyes ~ (0.29/0.71, 0.56), nose (0.5, 0.36)."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32); u = xx / n; v = 1 - yy / n
    c = np.ones((n, n, 3)) * C(base)
    c = c * (0.9 + 0.2 * fbm(n, 5, 3, seed)[..., None])
    def blob(cu, cv, ru, rv): return np.exp(-(((u - cu) / ru) ** 2 + ((v - cv) / rv) ** 2))
    if mstripes:
        for k, cu in enumerate((0.38, 0.46, 0.54, 0.62)):
            st = np.exp(-((u - cu - (v - 0.8) * (0.15 if cu < .5 else -0.15) * (1 if k in (0, 3) else 0.3)) / 0.022) ** 2) * (v > 0.66)
            c = lerp(c, C(dark), np.clip(st, 0, 1) * 0.85)
        for cu in (0.2, 0.8):   # cheek stripes
            for dv in (0.0, 0.06):
                st = np.exp(-((v - 0.42 - dv - (u - cu) * (0.4 if cu < .5 else -0.4)) / 0.016) ** 2) * (np.abs(u - cu) < 0.13)
                c = lerp(c, C(dark), np.clip(st, 0, 1) * 0.7)
    lm = np.clip(blob(0.5, 0.3, 0.2, 0.14) * 1.6 + blob(0.5, 0.18, 0.16, 0.12) * 1.4, 0, 1)
    c = lerp(c, C(light), lm * 0.95)
    for cu in (0.29, 0.71):    # dark eye liner around socket
        ring = np.exp(-((np.sqrt(((u - cu) / 1.0) ** 2 + ((v - 0.56) / 0.8) ** 2) - 0.085) / 0.018) ** 2)
        c = lerp(c, C(dark) * 0.8, ring * 0.22)
    if mask is not None: c = lerp(c, C(mask[0]), np.clip((fbm(n, 2, 3, seed + 9) - mask[1]) * 6, 0, 1) * (u < 0.5))
    g = furgrain(n, n, seed + 7, 6)
    c = c * (0.86 + 0.24 * g[..., None]) + grain(n, 0.03, seed)[..., None]
    return save(name, c)

def eye_tex(name, iris, pupil='round', iris_r=0.27, n=128, sclera=(236, 232, 226), pupil_r=0.1, ring=0.6):
    """Front-projected eyeball (square = the eyeball's front silhouette). Iris centred."""
    yy, xx = (np.mgrid[0:n, 0:n] + 0.5) / n * 2 - 1; yy = -yy
    r = np.sqrt(xx ** 2 + yy ** 2)
    c = np.ones((n, n, 3)) * C(sclera)
    c = lerp(c, C((205, 150, 140)), np.clip((r - 0.75) * 2.5, 0, 1) * 0.5)
    ir = r / iris_r
    ic = C(iris) * (0.65 + 0.55 * (1 - ir))[..., None] * (0.85 + 0.3 * fbm(n, 10, 3, 5)[..., None])
    ic = lerp(ic, C(iris) * 0.35, np.clip((ir - 0.86) * 8, 0, 1))      # limbal ring
    m = ir < 1
    c[m] = ic[m]
    if pupil == 'slit': pm = (np.abs(xx) < pupil_r * 0.55 * np.sqrt(np.clip(1 - (yy / (iris_r * 0.95)) ** 2, 0, 1))) & m
    else: pm = r < pupil_r
    c[pm] = (0.015, 0.012, 0.012)
    hl = ((xx + iris_r * 0.4) ** 2 + (yy - iris_r * 0.4) ** 2) < (iris_r * 0.16) ** 2
    c[hl] = (0.97, 0.97, 0.95)
    return save(name, c)

def face_skin(name, rgb, n=512, seed=21, blush=0.25, stubble=0.0, freckles=0.0):
    """Front-projected head skin: u across head width, v chin(0)->crown(1). Subtle shading only (features are geometry)."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32); u = xx / n; v = 1 - yy / n
    c = col(rgb, fbm(n, 8, 5, seed), 0.06)
    def blob(cu, cv, ru, rv): return np.exp(-(((u - cu) / ru) ** 2 + ((v - cv) / rv) ** 2))
    red = C((214, 120, 110))
    for cu in (0.27, 0.73): c = lerp(c, red, blob(cu, 0.36, 0.1, 0.07) * blush)
    c = lerp(c, red, blob(0.5, 0.36, 0.035, 0.04) * blush * 0.8)            # nose tip
    sh = C(rgb) * 0.8
    for cu in (0.32, 0.68): c = lerp(c, sh, blob(cu, 0.45, 0.08, 0.025) * 0.35)   # under-eye
    for cu in (0.455, 0.545): c = lerp(c, C(rgb) * 0.45, blob(cu, 0.315, 0.016, 0.012) * 0.8)  # nostrils
    c = lerp(c, sh, blob(0.5, 0.17, 0.1, 0.03) * 0.3)                       # under lip
    if stubble:
        r = np.random.default_rng(seed + 3).random((n, n))
        m = np.clip(blob(0.5, 0.12, 0.36, 0.2) * 1.4, 0, 1) * np.clip((0.36 - v) * 8, 0, 1)
        m *= 1 - np.clip(blob(0.5, 0.25, 0.1, 0.045) * 1.5, 0, 1)
        m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(n / 60))) / 255
        c = c * (1 - m[..., None] * stubble * (0.55 + 0.45 * r[..., None]))
    if freckles:
        r = np.random.default_rng(seed + 5).random((n, n)) > 1 - freckles
        fm = r * (blob(0.5, 0.4, 0.3, 0.12) > 0.3)
        c[fm] = c[fm] * 0.8
    c = c + grain(n, 0.02, seed)[..., None]
    return save(name, c)

def hair_v2(name, rgb, n=256, seed=31, hi=0.25):
    r = np.random.default_rng(seed)
    g = r.random((n, n // 3)).astype(np.float32)
    g = np.asarray(Image.fromarray(g).resize((n, n), Image.BILINEAR))
    g2 = np.asarray(Image.fromarray(r.random((n, n // 8)).astype(np.float32)).resize((n, n), Image.BILINEAR))
    v = 0.5 * g + 0.3 * g2 + 0.2 * fbm(n, 4, 3, seed)
    return save(name, col(rgb, v, 0.32) * (1 + hi * (fbm(n, 2, 2, seed + 1)[..., None] - 0.5)))

def knit(name, rgb, n=256, seed=41, rib=24, amt=0.12):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    rb = (np.sin(2 * math.pi * xx / n * rib) * 0.5 + 0.5) * amt
    v = fbm(n, 3, 4, seed) * 0.5 + rb + fbm(n, 30, 2, seed + 1) * 0.2
    v = (v - v.min()) / (v.max() - v.min())
    return save(name, col(rgb, v, 0.14))

def plaid(name, a, b, c3, n=256, k=4):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n
    sx = (np.sin(2 * math.pi * xx * k) > 0.3).astype(np.float32); sy = (np.sin(2 * math.pi * yy * k) > 0.3).astype(np.float32)
    lx = (np.abs(np.sin(2 * math.pi * xx * k * 2)) > 0.97); ly = (np.abs(np.sin(2 * math.pi * yy * k * 2)) > 0.97)
    cc = np.ones((n, n, 3)) * C(a)
    cc = lerp(cc, C(b), (sx + sy) * 0.35)
    cc[lx | ly] = C(c3)
    cc = cc * (0.9 + 0.12 * fbm(n, 4, 3, 3)[..., None]) + grain(n, 0.03, 1)[..., None]
    return save(name, cc)

def stripes_tex(name, a, b, n=128, k=8, horiz=True):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n
    t = yy if horiz else xx
    m = (np.sin(2 * math.pi * t * k) > 0).astype(np.float32)
    cc = lerp(np.ones((n, n, 3)) * C(a), C(b), m)
    return save(name, cc * (0.92 + 0.1 * fbm(n, 4, 3, 2)[..., None]) + grain(n, 0.02, 3)[..., None])

def golden_fur(name, base, light, n=256, seed=61, k_wave=3, feather=0.0):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32); u = xx / n; v = 1 - yy / n
    bellym = 0.5 - 0.5 * np.cos(2 * math.pi * u)
    wave = np.sin(2 * math.pi * (u * 6 + v * k_wave + fbm(n, 3, 3, seed) * 0.8)) * 0.5 + 0.5
    c = lerp(np.ones((n, n, 3)) * C(base), C(light), np.clip(bellym * 1.2 - 0.2, 0, 1) * 0.8 + wave[..., None][..., 0] * 0.0)
    c = c * (0.93 + 0.08 * wave[..., None])
    g = furgrain(n, n, seed, 14)
    c = c * (0.82 + 0.3 * g[..., None]) + grain(n, 0.03, seed)[..., None]
    return save(name, c)

def dog_face(name, base, light, n=256, seed=71):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32); u = xx / n; v = 1 - yy / n
    c = np.ones((n, n, 3)) * C(base) * (0.9 + 0.2 * fbm(n, 5, 3, seed)[..., None])
    def blob(cu, cv, ru, rv): return np.exp(-(((u - cu) / ru) ** 2 + ((v - cv) / rv) ** 2))
    c = lerp(c, C(light), np.clip(blob(0.5, 0.28, 0.2, 0.2) * 1.3, 0, 1) * 0.8)
    for cu in (0.32, 0.68): c = lerp(c, C(base) * 0.55, blob(cu, 0.58, 0.07, 0.05) * 0.5)
    g = furgrain(n, n, seed + 7, 8)
    c = c * (0.86 + 0.24 * g[..., None]) + grain(n, 0.03, seed)[..., None]
    return save(name, c)

def sole_tex(name, upper, sole, n=128, frac=0.28, lace=None):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n
    c = np.ones((n, n, 3)) * C(upper) * (0.9 + 0.15 * fbm(n, 6, 3, 4)[..., None])
    c[(1 - yy) < frac] = C(sole)
    c[np.abs((1 - yy) - frac) < 0.012] = C(sole) * 0.7
    return save(name, c + grain(n, 0.02, 5)[..., None])

def characters():
    # cats (tube UV)
    tube_fur('v2_fur_tabby', (128, 112, 92), (48, 40, 30), (214, 204, 186), 0.85, k=4, seed=1)
    tube_fur('v2_fur_tabby_leg', (132, 116, 96), (58, 48, 36), (200, 188, 168), 0.75, k=6, seed=2, rings_only=True, dorsal=0)
    tube_fur('v2_fur_tabby_tail', (124, 108, 88), (40, 34, 26), (150, 136, 116), 0.95, k=3, seed=3, rings_only=True, dorsal=0)
    cat_face('v2_face_tabby', (130, 114, 94), (50, 42, 32), (222, 212, 196), seed=4)
    tube_fur('v2_fur_orange', (204, 118, 52), (158, 74, 28), (240, 200, 150), 0.6, k=4, seed=5)
    tube_fur('v2_fur_orange_leg', (210, 126, 60), (166, 84, 36), (236, 196, 146), 0.55, k=6, seed=6, rings_only=True, dorsal=0)
    tube_fur('v2_fur_orange_tail', (200, 114, 48), (150, 70, 26), (220, 150, 90), 0.75, k=3, seed=7, rings_only=True, dorsal=0)
    cat_face('v2_face_orange', (206, 120, 54), (160, 78, 30), (242, 212, 170), seed=8)
    tube_fur('v2_fur_black', (30, 28, 30), (18, 17, 19), (44, 42, 44), 0.2, k=4, seed=9, dorsal=0)
    tube_fur('v2_fur_black_leg', (30, 28, 30), (20, 19, 21), (40, 38, 40), 0.1, k=6, seed=10, rings_only=True, dorsal=0)
    cat_face('v2_face_black', (32, 30, 32), (18, 17, 19), (40, 38, 40), seed=11, mstripes=False)
    tube_fur('v2_fur_calico', (232, 224, 212), (210, 200, 190), (240, 236, 228), 0.0, k=4, seed=12, dorsal=0,
             patches=[((205, 120, 52), 0.52), ((40, 36, 34), 0.6)])
    tube_fur('v2_fur_calico_leg', (236, 230, 220), (220, 212, 200), (244, 240, 232), 0.0, k=6, seed=13, rings_only=True, dorsal=0,
             patches=[((205, 120, 52), 0.62)])
    cat_face('v2_face_calico', (234, 226, 214), (60, 52, 46), (244, 240, 234), seed=14, mstripes=False, mask=((205, 120, 52), 0.45))
    eye_tex('v2_eye_cat_green', (128, 150, 60), 'slit', iris_r=0.46, pupil_r=0.3)
    eye_tex('v2_eye_cat_amber', (196, 146, 52), 'slit', iris_r=0.46, pupil_r=0.3)
    eye_tex('v2_eye_dog', (92, 58, 30), 'round', iris_r=0.42, pupil_r=0.2, sclera=(60, 40, 30))
    MT.plastic('v2_nose_pink', (196, 130, 124), seed=15); MT.plastic('v2_nose_black', (24, 22, 22), seed=16)
    MT.plastic('v2_paw_pad', (120, 80, 78), seed=17)
    golden_fur('v2_fur_golden', (200, 146, 72), (232, 196, 132), seed=61)
    golden_fur('v2_fur_golden_leg', (206, 152, 78), (228, 186, 118), seed=62)
    dog_face('v2_face_golden', (204, 150, 76), (230, 190, 126), seed=63)
    MT.plastic('v2_collar_red', (170, 40, 36), seed=64); MT.plastic('v2_tag_gold', (190, 150, 70), seed=65)
    # humans
    eye_tex('v2_eye_brown', (92, 60, 36), iris_r=0.36, pupil_r=0.12, sclera=(226, 218, 208)); eye_tex('v2_eye_hazel', (110, 100, 60), iris_r=0.36, pupil_r=0.12, sclera=(226, 218, 208)); eye_tex('v2_eye_blue', (80, 120, 150), iris_r=0.36, pupil_r=0.12, sclera=(226, 218, 208))
    face_skin('v2_face_woman', (226, 184, 156), seed=21, blush=0.14)
    face_skin('v2_face_man', (214, 170, 140), seed=22, blush=0.08, stubble=0.16)
    face_skin('v2_face_kid', (236, 198, 172), seed=23, blush=0.16, freckles=0.006)
    for nm, rgb, s in (('v2_skin_woman', (226, 184, 156), 24), ('v2_skin_man', (214, 170, 140), 25), ('v2_skin_kid', (236, 198, 172), 26),
                       ('v2_skin_pov', (222, 178, 148), 27)):
        MT.skin(nm, rgb, seed=s)
    hair_v2('v2_hair_brown', (70, 46, 30), seed=31); hair_v2('v2_hair_dark', (34, 26, 22), seed=32)
    hair_v2('v2_hair_blonde', (176, 140, 88), seed=33); hair_v2('v2_hair_auburn', (118, 58, 32), seed=34)
    knit('v2_tee_white', (226, 224, 218), seed=41, rib=40, amt=0.05); knit('v2_sweater_sage', (126, 142, 118), seed=42)
    knit('v2_hoodie_grey', (128, 130, 134), seed=43, amt=0.06); MT.denim('v2_jeans', (54, 66, 92)); MT.denim('v2_jeans_dark', (36, 40, 52))
    MT.fabric('v2_leggings_black', (32, 32, 34), seed=44, folds=0.25); MT.fabric('v2_shorts_khaki', (164, 146, 108), seed=45)
    plaid('v2_pajama_plaid', (70, 88, 120), (40, 52, 80), (180, 60, 60)); stripes_tex('v2_tee_stripe', (220, 70, 60), (236, 232, 220), k=10)
    MT.fabric('v2_sock_white', (226, 224, 220), seed=46, folds=0.1, spread=0.05); MT.fabric('v2_sock_grey', (126, 126, 128), seed=47)
    sole_tex('v2_sneaker_white', (230, 228, 224), (200, 196, 190)); sole_tex('v2_sneaker_red', (178, 50, 44), (236, 232, 226))
    sole_tex('v2_shoe_black', (36, 34, 34), (22, 22, 22), frac=0.18); sole_tex('v2_slipper', (150, 120, 100), (90, 70, 60), frac=0.22)
    MT.plastic('v2_lip_woman', (180, 98, 96), seed=48); MT.plastic('v2_lip_man', (176, 116, 104), seed=49); MT.plastic('v2_lip_kid', (204, 124, 116), seed=50)
    MT.plastic('v2_mouth_dark', (52, 20, 22), seed=51); MT.plastic('v2_teeth', (232, 228, 214), seed=52)


# ======================= environment textures =======================
def tiles(name, rgb, grout=(190, 186, 178), n=256, rows=4, gw=0.04, spread=0.05, seed=301, offset=False):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n * rows
    if offset: xx = xx + (np.floor(yy) % 2) * 0.5
    fx = xx % 1; fy = yy % 1
    g = (fx < gw) | (fy < gw)
    r = np.random.default_rng(seed); per = r.random((rows + 1, rows + 2)) * 0.08 - 0.04
    c = np.ones((n, n, 3)) * C(rgb) * (1 + per[np.floor(yy).astype(int) % rows, np.floor(xx).astype(int) % (rows + 1)][..., None])
    c = c * (1 - spread + 2 * spread * fbm(n, 6, 3, seed)[..., None])
    c[g] = C(grout) * (0.9 + 0.1 * fbm(n, 12, 2, seed + 1)[g][..., None])
    return save(name, c + grain(n, 0.02, seed)[..., None])

def brushed(name, rgb, n=128, seed=311):
    r = np.random.default_rng(seed)
    g = np.asarray(Image.fromarray(r.random((n, 8)).astype(np.float32)).resize((n, n), Image.BILINEAR))
    return save(name, col(rgb, 0.6 * g + 0.4 * fbm(n, 3, 3, seed), 0.08))

def screen(name, kind='desktop', w=256, h=160):
    im = Image.new('RGB', (w, h), (20, 24, 30)); d = ImageDraw.Draw(im)
    if kind == 'desktop':
        for y in range(h): d.line([(0, y), (w, y)], fill=(40 + y // 3, 80 + y // 4, 140 + y // 5))
        d.rectangle([0, h - 14, w, h], fill=(28, 30, 36))
        for i in range(7): d.rounded_rectangle([60 + i * 20, h - 12, 74 + i * 20, h - 2], 3, fill=[(230, 80, 70), (80, 180, 90), (70, 130, 230), (240, 190, 60), (160, 90, 200), (90, 200, 200), (220, 220, 220)][i])
        d.rectangle([30, 22, 180, 110], fill=(245, 245, 245)); d.rectangle([30, 22, 180, 32], fill=(210, 212, 216))
        for i in range(7): d.rectangle([38, 40 + i * 9, 38 + (130 if i % 3 else 90), 44 + i * 9], fill=(150, 152, 160))
    elif kind == 'video':
        d.rectangle([0, 0, w, h], fill=(18, 18, 18)); d.rectangle([14, 12, w - 14, h - 34], fill=(70, 120, 90))
        d.ellipse([w // 2 - 30, 30, w // 2 + 30, 90], fill=(220, 160, 90)); d.rectangle([14, h - 28, w - 14, h - 24], fill=(90, 90, 90))
        d.rectangle([14, h - 28, w // 2, h - 24], fill=(230, 40, 40))
    elif kind == 'tv':
        for y in range(h): d.line([(0, y), (w, y)], fill=(90 + y // 4, 150 - y // 3, 200 - y // 2))
        d.polygon([(0, h), (70, 70), (140, h)], fill=(60, 110, 70)); d.polygon([(90, h), (180, 60), (256, h)], fill=(50, 95, 60))
        d.ellipse([190, 18, 220, 48], fill=(255, 230, 160))
    elif kind == 'phone':
        d.rectangle([0, 0, w, h], fill=(240, 240, 244)); d.rectangle([0, 0, w, 18], fill=(60, 60, 70))
        for i in range(5): d.rounded_rectangle([12, 26 + i * 26, w - 12, 46 + i * 26], 6, fill=(220, 222, 230) if i % 2 else (80, 150, 250))
    return save(name, np.asarray(im).astype(np.float32) / 255 * 0.97)

def keyboard(name, n=256):
    im = Image.new('RGB', (n, n // 3), (40, 40, 44)); d = ImageDraw.Draw(im)
    kw = n / 15
    for r in range(5):
        for k in range(15 if r < 4 else 1):
            if r == 4: d.rectangle([kw * 4, 4 + r * kw * 1.0, kw * 11, r * kw + kw * 0.85], fill=(70, 70, 76)); continue
            d.rectangle([k * kw + 1.5, 3 + r * kw, k * kw + kw - 1.5, r * kw + kw * 0.85], fill=(70, 70, 76))
    return save(name, np.asarray(im).astype(np.float32) / 255)

def label(name, bg, fg, text_lines, w=128, h=192, band=None, seed=1):
    from PIL import ImageFont
    im = Image.new('RGB', (w, h), bg); d = ImageDraw.Draw(im)
    if band: d.rectangle([0, int(h * band[0]), w, int(h * band[1])], fill=band[2])
    try: f = ImageFont.truetype('/usr/share/fonts/truetype/sand-box/google/Archivo Black/ArchivoBlack-Regular.ttf', int(w / (5.2 if max(len(t) for t in text_lines) < 5 else 7.2)))
    except Exception: f = ImageFont.load_default()
    for i, t in enumerate(text_lines):
        d.text((w / 2, h * (0.3 + i * 0.2)), t, font=f, fill=fg, anchor='mm')
    return save(name, np.asarray(im).astype(np.float32) / 255 + grain(1, 0.0, 0)[..., None] if False else np.asarray(im).astype(np.float32) / 255)

def can_label(name, bg, band_c, fg, text, w=224, h=192):
    # wrap label for a can (UV wraps twice around): big centred word on a light band, coloured top/bottom, gold rims
    from PIL import ImageFont
    im = Image.new('RGB', (w, h), bg); d = ImageDraw.Draw(im)
    d.rectangle([0, int(h * 0.27), w, int(h * 0.73)], fill=band_c)
    for y in (0.27, 0.73): d.rectangle([0, int(h * y) - 3, w, int(h * y) + 3], fill=(236, 190, 60))
    fp = '/usr/share/fonts/truetype/sand-box/google/Archivo Black/ArchivoBlack-Regular.ttf'
    sz = 80
    f = ImageFont.truetype(fp, sz)
    while d.textlength(text, font=f) > w * 0.84: sz -= 2; f = ImageFont.truetype(fp, sz)
    d.text((w / 2, h * 0.5), text, font=f, fill=fg, anchor='mm')
    return save(name, np.asarray(im).astype(np.float32) / 255)

def wallpaper(name, a, b, n=256, k=8, seed=321):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n
    m = (np.sin(2 * math.pi * xx * k) > 0.85).astype(np.float32) * 0.6
    c = lerp(np.ones((n, n, 3)) * C(a), C(b), m)
    return save(name, c * (0.94 + 0.08 * fbm(n, 5, 3, seed)[..., None]))

def carpaint(name, rgb, n=128, seed=331):
    return save(name, col(rgb, fbm(n, 4, 3, seed), 0.05) + grain(n, 0.015, seed)[..., None])

def tire(name, n=128):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n
    m = (np.sin(2 * math.pi * xx * 24) > 0.4).astype(np.float32)
    return save(name, np.ones((n, n, 3)) * 0.07 * (1 + 0.5 * m[..., None]) + grain(n, 0.02, 3)[..., None])

def fence_boards(name, rgb, n=256, boards=6, seed=341):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n
    b = np.floor(xx * boards); fx = (xx * boards) % 1
    r = np.random.default_rng(seed); per = r.random(boards + 1) * 0.18 - 0.09
    grainv = fbm(n, 3, 4, seed, aspect=1)
    g2 = np.asarray(Image.fromarray(r.random((n // 16, n)).astype(np.float32)).resize((n, n), Image.BILINEAR))
    c = np.ones((n, n, 3)) * C(rgb) * (1 + per[b.astype(int)][..., None]) * (0.85 + 0.2 * g2.T[..., None] + 0.1 * grainv[..., None])
    c[fx < 0.03] *= 0.45
    return save(name, c)

def dirt(name, rgb=(110, 84, 60), n=256, seed=351):
    v = fbm(n, 5, 5, seed); s = (np.random.default_rng(seed).random((n, n)) > 0.985)
    c = col(rgb, v, 0.25); c[s] = c[s] * 0.6
    return save(name, c)

def env():
    for nm, f in (('kitchen', None),):
        pass
    tiles('v2_tile_white', (232, 230, 224), (176, 172, 164), rows=6, seed=301)
    tiles('v2_tile_checker_floor', (226, 222, 214), (150, 146, 140), rows=4, seed=302)
    tiles('v2_tile_blue', (120, 160, 186), (210, 210, 205), rows=8, seed=303)
    tiles('v2_tile_slate', (92, 94, 98), (60, 60, 62), rows=3, seed=304, spread=0.1)
    tiles('v2_subway', (236, 234, 228), (190, 186, 180), rows=8, seed=305, offset=True)
    brushed('v2_steel', (168, 170, 172)); brushed('v2_steel_dark', (70, 72, 76), seed=312)
    MT.wood('v2_wood_oak', (176, 132, 84), seed=361, ring=8); MT.wood('v2_wood_walnut', (96, 64, 42), seed=362, ring=7)
    MT.wood('v2_wood_white', (226, 222, 214), seed=363, ring=4); MT.wood('v2_wood_cedar', (168, 104, 66), seed=364, ring=6)
    MT.wood_planks('v2_floor_oak', (184, 140, 92), seed=365); MT.wood_planks('v2_deck', (150, 110, 78), seed=366, gap=(0.12, 0.08, 0.06))
    MT.granite('v2_counter_granite', (120, 116, 112)); MT.paint('v2_paint_white', (232, 230, 224)); MT.paint('v2_paint_sage', (160, 176, 150), seed=367)
    MT.paint('v2_paint_cream', (226, 214, 190), seed=368); MT.paint('v2_paint_grey', (170, 172, 174), seed=369); MT.paint('v2_paint_navy', (52, 64, 92), seed=370)
    MT.paint('v2_paint_red', (160, 40, 36), seed=371); MT.paint('v2_paint_black', (28, 28, 30), seed=372); MT.paint('v2_paint_yellow', (220, 180, 60), seed=373)
    MT.plastic('v2_ceramic', (236, 234, 228)); MT.plastic('v2_plastic_black', (30, 30, 32)); MT.plastic('v2_plastic_white', (226, 226, 222))
    MT.plastic('v2_plastic_red', (180, 50, 44)); MT.plastic('v2_plastic_blue', (60, 110, 180)); MT.plastic('v2_plastic_green', (70, 140, 80))
    MT.plastic('v2_plastic_yellow', (230, 190, 50)); MT.plastic('v2_rubber', (24, 24, 24)); MT.plastic('v2_plastic_grey', (130, 132, 134))
    MT.fabric('v2_fabric_grey', (120, 120, 124), seed=381); MT.fabric('v2_fabric_blue', (60, 80, 120), seed=382); MT.fabric('v2_towel_white', (228, 226, 220), seed=383, weave=0.14)
    MT.fabric('v2_towel_teal', (70, 140, 140), seed=384, weave=0.14); MT.fabric('v2_canvas_beige', (196, 180, 150), seed=385)
    MT.carpet('v2_carpet_grey', (118, 118, 122)); MT.carpet('v2_bathmat', (150, 170, 190), seed=386)
    MT.curtain('v2_shower_curtain', (210, 220, 226)); MT.leather('v2_leather_black', (36, 34, 34)); MT.leather('v2_leather_tan', (150, 110, 74))
    MT.grass('v2_grass'); MT.leaves('v2_leaves', (58, 96, 40)); MT.leaves('v2_hedge', (50, 84, 36), seed=387, density=1400); MT.bark('v2_bark')
    MT.concrete('v2_concrete', (150, 148, 144), seed=388); MT.concrete('v2_concrete_garage', (130, 128, 124), seed=389, spread=0.16, specks=0.3)
    MT.asphalt('v2_asphalt'); MT.brick('v2_brick', (150, 74, 54)); MT.siding('v2_siding', (190, 196, 200)); dirt('v2_dirt'); dirt('v2_mulch', (80, 52, 34), seed=352)
    fence_boards('v2_fence', (160, 120, 84)); fence_boards('v2_fence_grey', (150, 146, 140), seed=342)
    carpaint('v2_car_blue', (40, 70, 130)); carpaint('v2_car_red', (150, 30, 30)); carpaint('v2_car_silver', (170, 172, 176)); tire('v2_tire')
    MT.fabric('v2_seat_cloth', (54, 56, 62), seed=390, weave=0.1); MT.plastic('v2_dash', (40, 40, 44), seed=391)
    screen('v2_screen_desktop', 'desktop'); screen('v2_screen_video', 'video'); screen('v2_screen_tv', 'tv'); screen('v2_screen_phone', 'phone', 96, 192)
    keyboard('v2_keyboard'); MT.paper('v2_paper', lined=False); MT.paper('v2_paper_lined'); MT.cardboard('v2_cardboard')
    wallpaper('v2_wallpaper_stripe', (220, 214, 196), (196, 186, 164)); MT.stucco('v2_wall_beige', (214, 200, 174), seed=392)
    MT.paint('v2_whiteboard', (244, 244, 242), seed=393, spread=0.015)
    label('v2_label_cereal', (220, 60, 40), (255, 230, 60), ['CRUNCH', 'O\'S'], band=(0.65, 0.8, (250, 200, 40)))
    label('v2_label_milk', (240, 240, 236), (40, 90, 170), ['MILK', '1 GAL'], band=(0.7, 0.85, (60, 120, 200)))
    label('v2_label_catfood', (60, 120, 70), (255, 255, 255), ['MEOW', 'MIX'], band=(0.62, 0.78, (240, 200, 60)))
    label('v2_label_soap', (110, 180, 200), (255, 255, 255), ['SUDS'], band=(0.6, 0.75, (255, 255, 255)))
    label('v2_label_oil', (40, 40, 44), (240, 200, 40), ['MOTOR', 'OIL'], band=(0.62, 0.74, (240, 200, 40)))
    label('v2_label_dogfood', (180, 60, 40), (255, 240, 200), ['WOOF', 'CHOW'], band=(0.62, 0.78, (255, 240, 200)))
    MT.plastic('v2_water_blue', (120, 180, 210)); MT.plastic('v2_glass_green', (60, 110, 70)); MT.plastic('v2_terracotta', (176, 96, 64))
    MT.plastic('v2_soil', (60, 42, 30)); MT.plastic('v2_brass', (176, 146, 84)); MT.plastic('v2_chrome', (196, 198, 202))
    MT.sky('v2_sky')

def toon_eye(name, iris, n=128, iris_r=0.62, pupil_r=0.36):
    """Cartoon eye: big flat iris + pupil + two highlights, thin soft edge."""
    yy, xx = (np.mgrid[0:n, 0:n] + 0.5) / n * 2 - 1; yy = -yy
    r = np.sqrt(xx ** 2 + yy ** 2)
    c = np.ones((n, n, 3)) * C((250, 248, 244))
    m = r < iris_r; c[m] = C(iris)
    c = lerp(c, C(iris) * 0.6, (np.clip((r / iris_r - 0.85) * 10, 0, 1) * m)[..., None])
    c[r < pupil_r] = C((22, 18, 20))
    c[((xx + 0.2) ** 2 + (yy - 0.22) ** 2) < 0.15 ** 2] = (1, 1, 1)
    c[((xx - 0.16) ** 2 + (yy + 0.16) ** 2) < 0.065 ** 2] = (1, 1, 1)
    return save(name, c)

def flat(name, hexs, n=64, seed=1, spread=0.025):
    h = hexs.lstrip('#'); rgb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return save(name, col(rgb, fbm(n, 4, 3, seed), spread))

def chalkboard(name, n=512):
    from PIL import ImageFont
    a = col((52, 92, 70), fbm(n, 6, 4, 901), 0.06)
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    try: f = ImageFont.truetype('/usr/share/fonts/truetype/sand-box/google/Archivo Black/ArchivoBlack-Regular.ttf', 54)
    except Exception: f = ImageFont.load_default()
    d.text((40, 40), '2 + 2 = ?', fill=(236, 236, 226), font=f)
    d.text((40, 140), 'A  B  C', fill=(240, 230, 160), font=f)
    d.ellipse([340, 260, 470, 390], outline=(236, 236, 226), width=6); d.line([(60, 330), (300, 330)], fill=(236, 200, 200), width=6)
    d.line([(60, 400), (240, 400)], fill=(236, 236, 226), width=5)
    im = im.filter(ImageFilter.GaussianBlur(0.8)); im.save(f'{OUT}/{name}.png'); return name

def strata(name, n=256, seed=911):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n
    warp = (fbm(n, 2, 3, seed) - 0.5) * 0.035
    bands = [(214, 126, 78), (196, 104, 62), (232, 160, 104), (180, 92, 58), (222, 140, 90), (240, 186, 130)]
    k = ((yy + warp) * 9).astype(int) % len(bands)
    c = np.array(bands, np.float32)[k] / 255
    return save(name, c * (0.95 + 0.07 * fbm(n, 8, 3, seed + 1)[..., None]))

def road(name, n=256):
    c = col((72, 72, 78), fbm(n, 8, 3, 921), 0.04)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n
    c[(np.abs(xx - 0.5) < 0.012) & ((yy * 4) % 1 < 0.55)] = C((250, 214, 70))
    for e in (0.04, 0.96): c[np.abs(xx - e) < 0.01] = C((236, 236, 230))
    return save(name, c)

def melon(name, n=256):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n
    w = np.sin(2 * math.pi * (xx * 10 + 0.06 * np.sin(yy * 25))) 
    c = lerp(np.ones((n, n, 3)) * C((120, 190, 100)), C((46, 120, 62)), np.clip((w - 0.1) * 3, 0, 1)[..., None])
    return save(name, c)

def toon_tex():
    melon('t_melon')
    toon_eye('t_eye_brown', (120, 76, 44)); toon_eye('t_eye_blue', (70, 130, 200)); toon_eye('t_eye_green', (80, 150, 90))
    toon_eye('t_eye_dark', (60, 44, 36)); toon_eye('t_eye_hazel', (150, 116, 60))
    chalkboard('t_chalkboard'); strata('t_canyon'); road('t_road')
    flat('t_sand', '#e9c38a', 128, 931, 0.04); flat('t_floor_wood', '#d9a46a', 64, 932, 0.03); flat('t_floor_tile', '#e8e4da', 64, 933, 0.02)
    label('t_label_cereal', (240, 90, 60), (255, 236, 90), ['YUM', 'O\'S'], band=(0.65, 0.8, (255, 210, 60)))
    label('t_label_milk', (250, 250, 246), (60, 120, 220), ['MILK'], band=(0.7, 0.85, (90, 160, 240)))
    can_label('t_label_soup', (206, 40, 40), (255, 252, 244), (200, 30, 30), 'SOUP')
    label('t_label_beans', (90, 160, 90), (255, 255, 230), ['BEAN'], band=(0.6, 0.75, (255, 220, 90)))
    label('t_label_chips', (250, 200, 50), (220, 60, 40), ['CHIP', 'S!'], band=(0.62, 0.78, (220, 60, 40)))
    label('t_label_soda', (60, 140, 230), (255, 255, 255), ['FIZZ'], band=(0.62, 0.74, (255, 255, 255)))
    label('t_label_juice', (255, 150, 50), (255, 255, 255), ['OJ'], band=(0.62, 0.78, (90, 180, 70)))
    label('t_sign_sale', (230, 50, 60), (255, 255, 255), ['SALE'], w=192, h=96)
    label('t_sign_market', (60, 150, 90), (255, 255, 255), ['MARKET'], w=256, h=64)
    label('t_sign_school', (60, 100, 200), (255, 255, 255), ['ABC'], w=192, h=96)
    label('t_plate', (250, 250, 246), (40, 60, 140), ['BRO 1'], w=128, h=64)
    label('t_bus_side', (252, 196, 40), (30, 30, 30), ['SCHOOL', 'BUS'], w=256, h=96)

if __name__ == '__main__':
    for w in (sys.argv[1:] or ['characters', 'env']): globals()[w]()
    print(len(os.listdir(OUT)), 'textures')
