# v3 additions/polish for the realistic packs: better faces, cat stripes, retriever, new cast/animals/set textures.
# numpy + PIL only (procedural, original). Writes into /workspace/assets_v2/textures.
import sys, math
sys.path.insert(0, '/workspace/assets_v2/_src')
from tex_v2 import *
from tex_v2 import MT
from PIL import ImageFont
FONT_B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

def _uv(n):
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32); return xx / n, 1 - yy / n
def _blob(u, v, cu, cv, ru, rv, p=2): return np.exp(-((np.abs(u - cu) / ru) ** p + (np.abs(v - cv) / rv) ** p))
def _blur(m, r):
    return np.asarray(Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255

def face_v3(name, rgb, n=512, seed=21, blush=0.15, lip=None, lip_amt=0.55, brow=None, brow_amt=0.0, stubble=0.0, freckles=0.0,
            age=0.0, liner=0.0, contour=1.0, beard=None):
    """Front-projected head skin. u across head width, v chin(0)->crown(1). Eyes (0.3075/0.6925, 0.515), mouth (0.5, 0.224),
    nose tip (0.5, 0.35), brows v~0.62. Painted shading makes the low-poly face read as a real face at PS1 resolution."""
    u, v = _uv(n)
    base = C(rgb)
    c = col(rgb, fbm(n, 8, 5, seed), 0.045)
    c = c * (0.97 + 0.06 * fbm(n, 40, 2, seed + 1)[..., None])                         # pores
    sh = base * 0.72; dk = base * 0.55; hi = np.minimum(base * 1.1 + 0.03, 1)
    red = C((206, 112, 104))
    L = lambda col_, m, a=1.0: lerp(c, col_, np.clip(m, 0, 1) * a)
    for cu in (0.3075, 0.6925):
        c = L(sh, _blob(u, v, cu, 0.53, 0.105, 0.06), 0.45 * contour)                 # eye socket
        c = L(dk, _blob(u, v, cu, 0.567, 0.075, 0.009), 0.35)                          # upper lid crease
        c = L(sh, _blob(u, v, cu + (0.02 if cu < .5 else -0.02), 0.468, 0.07, 0.016), 0.35)   # under-eye
        c = L(hi, _blob(u, v, cu + (-0.04 if cu < .5 else 0.04), 0.39, 0.08, 0.05), 0.35 * contour)   # cheekbone highlight
        c = L(sh, _blob(u, v, (0.12 if cu < .5 else 0.88), 0.33, 0.07, 0.12), 0.4 * contour)          # cheek hollow / side
        c = L(red, _blob(u, v, cu + (-0.02 if cu < .5 else 0.02), 0.37, 0.085, 0.06), blush)          # blush
        c = L(sh, _blob(u, v, (0.39 if cu < .5 else 0.61), 0.285, 0.022, 0.06), 0.3 * contour + 0.4 * age)  # nasolabial
        if liner:
            c = L(C((40, 28, 24)), _blob(u, v, cu + (0.01 if cu > .5 else -0.01), 0.548, 0.06, 0.006), liner)
    c = L(hi, _blob(u, v, 0.5, 0.45, 0.028, 0.1), 0.35 * contour)                      # nose bridge highlight
    for cu in (0.465, 0.535): c = L(sh, _blob(u, v, cu, 0.43, 0.012, 0.07), 0.3 * contour)   # nose sides
    c = L(red, _blob(u, v, 0.5, 0.355, 0.03, 0.03), blush * 0.7)                        # nose tip
    for cu in (0.462, 0.538): c = L(base * 0.38, _blob(u, v, cu, 0.322, 0.014, 0.01), 0.85)   # nostrils
    c = L(sh, _blob(u, v, 0.5, 0.275, 0.018, 0.03), 0.3)                               # philtrum
    c = L(sh, _blob(u, v, 0.5, 0.168, 0.09, 0.022), 0.4)                               # under lower lip
    c = L(hi, _blob(u, v, 0.5, 0.12, 0.07, 0.04), 0.25)                                # chin highlight
    c = L(sh, (1 - np.clip(v / 0.09, 0, 1)) * _blob(u, v, 0.5, 0.0, 0.5, 0.2), 0.5)     # under-jaw
    c = L(hi, _blob(u, v, 0.5, 0.74, 0.18, 0.08), 0.22 * contour)                      # forehead
    for cu in (0.16, 0.84): c = L(sh, _blob(u, v, cu, 0.62, 0.07, 0.14), 0.35 * contour)   # temples
    if lip is not None:   # painted lip tint under the lip geometry so edges blend
        lm = _blob(u, v, 0.5, 0.222, 0.15, 0.03, 2.5)
        c = L(C(lip), lm, lip_amt)
    if brow is not None and brow_amt:
        for s in (-1, 1):
            t = np.clip((s * (u - 0.5) - 0.06) / 0.28, 0, 1)
            bz = 0.615 + 0.02 * np.sin(math.pi * np.clip(t, 0, 1)) - 0.012 * t
            bm = np.exp(-((v - bz) / (0.013 * (1 - 0.5 * t))) ** 2) * (s * (u - 0.5) > 0.055) * (s * (u - 0.5) < 0.345)
            c = L(C(brow), bm * (0.7 + 0.3 * fbm(n, 30, 2, seed + 7 + s)), brow_amt)
    if age:
        for i, vz in enumerate((0.7, 0.735, 0.77)):                                         # forehead lines
            m = np.exp(-((v - vz - 0.006 * np.sin(u * 9 + i)) / 0.0035) ** 2) * _blob(u, v, 0.5, vz, 0.2, 1)
            c = L(sh, m, 0.5 * age)
        for cu in (0.18, 0.82):                                                             # crow's feet
            for k in range(3):
                vv = 0.5 + (k - 1) * 0.022; ang = (k - 1) * 0.35
                m = np.exp(-(((v - vv) - (u - cu) * ang) / 0.003) ** 2) * (np.abs(u - cu) < 0.04)
                c = L(sh, m, 0.6 * age)
        for cu in (0.36, 0.64): c = L(sh, _blob(u, v, cu, 0.16, 0.015, 0.05), 0.4 * age)    # marionette lines
        c = L(C((150, 110, 90)), (fbm(n, 24, 3, seed + 9) > 0.78) * _blob(u, v, 0.5, 0.55, 0.45, 0.4), 0.25 * age)   # age spots
    if stubble or beard is not None:
        r = np.random.default_rng(seed + 3).random((n, n))
        m = np.clip(_blob(u, v, 0.5, 0.12, 0.38, 0.22) * 1.5, 0, 1) * np.clip((0.37 - v) * 8, 0, 1)
        m = np.maximum(m, np.clip((0.4 - v) * 6, 0, 1) * ((u < 0.2) | (u > 0.8)) * 0.8)
        m *= 1 - np.clip(_blob(u, v, 0.5, 0.25, 0.1, 0.04) * 1.6, 0, 1)
        m = _blur(m, n / 70)
        if beard is not None:
            c = lerp(c, C(beard) * (0.8 + 0.4 * r[..., None]), (m * (0.65 + 0.35 * r))[..., None] * (stubble or 0.9))
        else:
            c = c * (1 - m[..., None] * stubble * (0.55 + 0.45 * r[..., None]))
    if freckles:
        r = np.random.default_rng(seed + 5).random((n, n)) > 1 - freckles
        fm = r * (_blob(u, v, 0.5, 0.4, 0.3, 0.12) > 0.3)
        fm = _blur(fm.astype(np.float32), 0.8) > 0.15
        c[fm] = c[fm] * 0.82
    c = c + grain(n, 0.018, seed)[..., None]
    return save(name, c)

def eye_v3(name, iris, iris_r=0.44, pupil_r=0.14, n=128, sclera=(218, 208, 198), seed=5):
    yy, xx = (np.mgrid[0:n, 0:n] + 0.5) / n * 2 - 1; yy = -yy
    r = np.sqrt(xx ** 2 + yy ** 2); a = np.arctan2(yy, xx)
    c = np.ones((n, n, 3)) * C(sclera)
    c = lerp(c, C((196, 150, 140)), np.clip((r - 0.62) * 2.5, 0, 1) * 0.55)
    c = c * (1 - 0.35 * np.clip((yy - 0.15) * 1.6, 0, 1))[..., None]                     # upper-lid shadow
    ir = r / iris_r
    fib = 0.5 + 0.5 * np.sin(a * 23 + fbm(n, 6, 2, seed) * 6)
    ic = C(iris) * (0.62 + 0.5 * np.clip(1 - ir, 0, 1) ** 0.7)[..., None] * (0.82 + 0.3 * fib[..., None])
    ic = lerp(ic, C(iris) * 0.3, np.clip((ir - 0.84) * 7, 0, 1))
    ic = ic * (1 - 0.3 * np.clip(yy / iris_r, 0, 1))[..., None]
    m = ir < 1; c[m] = ic[m]
    c[r < pupil_r] = (0.02, 0.016, 0.016)
    hl = ((xx + iris_r * 0.38) ** 2 + (yy - iris_r * 0.38) ** 2) < (iris_r * 0.15) ** 2
    c[hl] = (0.95, 0.95, 0.93)
    return save(name, c)

def tabby_v3(name, base, dark, belly, k=6, n=256, seed=1, kind='body', strength=0.9):
    """Mackerel tabby: narrow stripes run from the dorsal line down the sides and sweep back toward the belly,
    break into dashes low on the flank, plus a 3-line dorsal stripe. Tube UV: u around (0/1 = top), v along."""
    u, v = _uv(n)
    d = np.minimum(u, 1 - u) * 2                                                         # 0 at the spine .. 1 at belly
    warp = (fbm(n, 3, 3, seed + 1) - 0.5) * 0.32 + (fbm(n, 8, 2, seed + 2) - 0.5) * 0.08
    sweep = 0.22 * d ** 1.4                                                              # stripes curve back down the flank
    ph = v * k + sweep * k / 4 + warp
    s = 0.5 + 0.5 * np.cos(2 * math.pi * ph)
    width = 0.66 + 0.16 * d + (fbm(n, 6, 2, seed + 4) - 0.5) * 0.2                                                              # narrower lower down
    band = np.clip((s - width) / (1 - width) * 2.4, 0, 1)
    dash = np.clip((fbm(n, 10, 2, seed + 3) - 0.35 * d) * 3, 0.15, 1)                   # dashes low on the flank
    fade = np.clip(1.25 - d * 1.35, 0, 1)
    sm = band * dash * fade * strength
    if kind == 'body':
        for off in (0.0, 0.035):
            sm = np.maximum(sm, 0.9 * np.exp(-((np.minimum(u, 1 - u) - off) / 0.016) ** 2) * (0.75 + 0.25 * fbm(n, 12, 2, seed + 9)))
    c = lerp(np.ones((n, n, 3)) * C(base), C(dark), sm)
    c = lerp(c, C(belly), np.clip((d - 0.68) * 3.0, 0, 1))
    g = furgrain(n, n, seed, 10)
    c = c * (0.84 + 0.28 * g[..., None]) + grain(n, 0.04, seed)[..., None]
    return save(name, c)

def cat_face_v3(name, base, dark, light, n=256, seed=3, mstripes=True, mask=None, muzzle=0.95, liner=0.5, cheek=True, tip=None):
    u, v = _uv(n)
    c = np.ones((n, n, 3)) * C(base) * (0.9 + 0.2 * fbm(n, 5, 3, seed)[..., None])
    if mstripes:
        # forehead "M": 4 lines converging above the nose bridge
        for k, cu in enumerate((0.4, 0.465, 0.535, 0.6)):
            slope = (cu - 0.5) * 1.5
            st = np.exp(-((u - cu - (v - 0.68) * slope) / 0.014) ** 2) * np.clip((v - 0.63) * 25, 0, 1) * np.clip((0.9 - v) * 12, 0, 1)
            c = lerp(c, C(dark), np.clip(st, 0, 1)[..., None] * 0.85)
        st = np.exp(-((v - 0.66 - 0.4 * np.abs(u - 0.5)) / 0.014) ** 2) * (np.abs(u - 0.5) < 0.12)
        c = lerp(c, C(dark), st[..., None] * 0.7)
        for cu, sg in ((0.13, -1), (0.87, 1)):   # cheek stripes sweeping back from the eye corners
            for dv in (0.0, 0.06):
                st = np.exp(-((v - 0.5 + dv - (u - cu) * 0.5 * sg) / 0.012) ** 2) * np.clip(1 - np.abs(u - cu) / 0.1, 0, 1)
                c = lerp(c, C(dark), st[..., None] * 0.75)
    lm = np.clip(_blob(u, v, 0.5, 0.29, 0.2, 0.13) * 1.4 + _blob(u, v, 0.5, 0.15, 0.16, 0.11) * 1.3, 0, 1)
    lm = lm * (0.75 + 0.25 * furgrain(n, n, seed + 2, 5))
    c = lerp(c, C(light), (lm * muzzle * 0.85)[..., None])
    for cu in (0.29, 0.71):
        ring = np.exp(-((np.sqrt((u - cu) ** 2 + ((v - 0.56) / 0.8) ** 2) - 0.075) / 0.01) ** 2)
        c = lerp(c, C(dark) * 0.6, (ring * liner)[..., None])
        c = lerp(c, C(light), (_blob(u, v, cu, 0.49, 0.06, 0.025) * 0.5)[..., None])   # pale under-eye
    if mask is not None:
        c = lerp(c, C(mask[0]), (np.clip((fbm(n, 2, 3, seed + 9) - mask[1]) * 6, 0, 1) * (u < 0.5))[..., None])
    c = lerp(c, C((70, 44, 42)), (_blob(u, v, 0.5, 0.25, 0.006, 0.04) * 0.6)[..., None])   # philtrum line
    g = furgrain(n, n, seed + 7, 6)
    c = c * (0.86 + 0.24 * g[..., None]) + grain(n, 0.03, seed)[..., None]
    return save(name, c)

def dog_face_v3(name, base, light, n=256, seed=71, mask=None, mask_rgb=None, blaze=0.0, muzzle_dark=None):
    """mask: 'husky' | 'raccoon' | 'pug' | None"""
    u, v = _uv(n)
    c = np.ones((n, n, 3)) * C(base) * (0.9 + 0.2 * fbm(n, 5, 3, seed)[..., None])
    c = lerp(c, C(light), (np.clip(_blob(u, v, 0.5, 0.28, 0.2, 0.2) * 1.3, 0, 1) * 0.8)[..., None])
    for cu in (0.33, 0.67): c = lerp(c, C(base) * 0.6, (_blob(u, v, cu, 0.6, 0.07, 0.05) * 0.45)[..., None])
    if mask == 'husky':
        dark = C(mask_rgb or (70, 72, 78))
        cap = np.clip((v - 0.62) * 8, 0, 1) * (1 - _blob(u, v, 0.5, 0.75, 0.05, 0.2))
        cap = np.maximum(cap, np.clip((np.abs(u - 0.5) - 0.38) * 10, 0, 1) * (v > 0.45))
        for cu in (0.31, 0.69): cap *= 1 - np.clip(_blob(u, v, cu, 0.64, 0.09, 0.05) * 2, 0, 1)    # white brows
        c = lerp(c, dark, cap[..., None]); c = lerp(c, C(light), (_blob(u, v, 0.5, 0.4, 0.17, 0.3) * 0.9)[..., None])
    if mask == 'raccoon':
        dark = C((28, 26, 26))
        band = np.exp(-((v - 0.56) / 0.085) ** 2) * np.clip((np.abs(u - 0.5) - 0.04) * 8, 0, 1) * (np.abs(u - 0.5) < 0.47)
        c = lerp(c, dark, (np.clip(band * 1.4, 0, 1))[..., None])
        for cu in (0.3, 0.7): c = lerp(c, C(light), (_blob(u, v, cu, 0.7, 0.12, 0.035) * 1.0)[..., None])   # white brows
        c = lerp(c, C((240, 236, 228)), (_blob(u, v, 0.5, 0.3, 0.18, 0.1) * 0.9)[..., None])
        c = lerp(c, dark * 1.5, (_blob(u, v, 0.5, 0.7, 0.03, 0.18) * 0.7)[..., None])
    if mask == 'pug':
        dark = C((34, 30, 28))
        m = np.clip(_blob(u, v, 0.5, 0.33, 0.27, 0.22) * 1.8, 0, 1)
        c = lerp(c, dark, m[..., None])
        for cu in (0.33, 0.67): c = lerp(c, dark, (_blob(u, v, cu, 0.58, 0.08, 0.06) * 0.8)[..., None])
        c = lerp(c, dark * 1.6, (np.exp(-((v - 0.5) / 0.01) ** 2) * (np.abs(u - 0.5) < 0.2) * 0.5)[..., None])   # wrinkle
    if blaze: c = lerp(c, C(light), (_blob(u, v, 0.5, 0.65, 0.04, 0.25) * blaze)[..., None])
    g = furgrain(n, n, seed + 7, 8)
    c = c * (0.86 + 0.24 * g[..., None]) + grain(n, 0.03, seed)[..., None]
    return save(name, c)

def plain_fur(name, base, belly=None, dark=None, n=256, seed=81, streak=14, rings=0, ring_rgb=None, back=0.0, belly_sharp=3.2, grizzle=0.0):
    u, v = _uv(n); d = np.minimum(u, 1 - u) * 2
    c = np.ones((n, n, 3)) * C(base) * (0.92 + 0.14 * fbm(n, 4, 3, seed)[..., None])
    if dark is not None and back: c = lerp(c, C(dark), (np.clip(1 - d * 1.8, 0, 1) * back)[..., None])
    if belly is not None: c = lerp(c, C(belly), np.clip((d - 0.6) * belly_sharp, 0, 1)[..., None])
    if rings:
        rm = (np.sin(2 * math.pi * v * rings) > 0.15).astype(np.float32); rm = _blur(rm, 1.2)
        c = lerp(c, C(ring_rgb), rm[..., None] * 0.95)
    if grizzle:
        r = np.random.default_rng(seed).random((n // 2, n)); r = np.asarray(Image.fromarray(r.astype(np.float32)).resize((n, n), Image.NEAREST))
        c = c * (1 - grizzle + 2 * grizzle * (r[..., None] > 0.5))
    g = furgrain(n, n, seed, streak)
    c = c * (0.82 + 0.3 * g[..., None]) + grain(n, 0.035, seed)[..., None]
    return save(name, c)

def feather(name, rgb, rgb2, n=256, seed=91, bars=0):
    u, v = _uv(n)
    c = lerp(np.ones((n, n, 3)) * C(rgb), C(rgb2), np.clip((np.minimum(u, 1 - u) * 2 - 0.5) * 2, 0, 1)[..., None])
    sc = 0.5 + 0.5 * np.sin(2 * math.pi * (v * 10 + 0.5 * np.abs(np.sin(2 * math.pi * u * 6))))
    c = c * (0.85 + 0.2 * sc[..., None])
    if bars: c = c * (1 - 0.3 * (np.sin(2 * math.pi * v * bars) > 0.6)[..., None])
    return save(name, c * (0.9 + 0.15 * fbm(n, 6, 3, seed)[..., None]) + grain(n, 0.03, seed)[..., None])

def hair_v3(name, rgb, n=256, seed=31, hi=0.3, grey=0.0, curl=0.0):
    r = np.random.default_rng(seed)
    g = np.asarray(Image.fromarray(r.random((n, n // 4)).astype(np.float32)).resize((n, n), Image.BILINEAR))
    g2 = np.asarray(Image.fromarray(r.random((n, n // 10)).astype(np.float32)).resize((n, n), Image.BILINEAR))
    vv = 0.5 * g + 0.3 * g2 + 0.2 * fbm(n, 4, 3, seed)
    if curl: vv = 0.4 * vv + 0.6 * (0.5 + 0.5 * np.sin(fbm(n, 12, 2, seed + 4) * 40))
    c = col(rgb, vv, 0.34) * (1 + hi * (fbm(n, 2, 2, seed + 1)[..., None] - 0.5))
    if grey: c = lerp(c, C((200, 198, 194)) * (0.8 + 0.3 * g[..., None]), (r.random((n, n)) < grey)[..., None] * 0.9)
    return save(name, c)

def golden_v3(name, base, light, n=256, seed=61, streak=16, feather_amt=0.0, dark=None):
    u, v = _uv(n); d = np.minimum(u, 1 - u) * 2
    c = np.ones((n, n, 3)) * C(base)
    c = lerp(c, C(light), (np.clip(d * 1.3 - 0.35, 0, 1) * 0.85)[..., None])
    if dark is not None: c = lerp(c, C(dark), (np.clip(0.35 - d, 0, 1) * 1.6)[..., None])
    wav = 0.5 + 0.5 * np.sin(2 * math.pi * (u * 9 + fbm(n, 3, 3, seed) * 1.2))
    c = c * (0.9 + 0.12 * wav[..., None])
    if feather_amt: c = lerp(c, C(light), (feather_amt * np.clip(furgrain(n, n, seed + 3, 4) - 0.4, 0, 1))[..., None])
    g = furgrain(n, n, seed, streak)
    c = c * (0.8 + 0.32 * g[..., None]) + grain(n, 0.03, seed)[..., None]
    return save(name, c)

def text_label(name, bg, fg, lines, w=256, h=128, accent=None, stripe=None, sizes=None, seed=1):
    """Product label with real readable text (PIL font)."""
    im = Image.new('RGB', (w, h), tuple(bg)); d = ImageDraw.Draw(im)
    if stripe: d.rectangle((0, int(h * stripe[0]), w, int(h * stripe[1])), fill=tuple(stripe[2]))
    y = h * 0.5 - (len(lines) - 1) * h * 0.14
    for i, ln in enumerate(lines):
        sz = (sizes or [int(h * 0.34)] + [int(h * 0.16)] * 5)[i]
        f = ImageFont.truetype(FONT_B, sz)
        while f.getlength(ln) > w * 0.9 and sz > 8: sz -= 2; f = ImageFont.truetype(FONT_B, sz)
        d.text((w / 2, y), ln, font=f, fill=tuple(fg if i == 0 or accent is None else accent), anchor='mm'); y += sz * 1.15
    a = np.asarray(im).astype(np.float32) / 255
    a = a * (0.94 + 0.08 * fbm(h, 4, 2, seed, aspect=w / h)[..., None])
    return save(name, a)

def characters_v3():
    # --- people polish ---
    face_v3('v2_face_woman', (226, 184, 156), seed=21, blush=0.14, lip=(190, 118, 112), brow=(70, 48, 34), brow_amt=0.35, liner=0.35)
    face_v3('v2_face_man', (214, 170, 140), seed=22, blush=0.06, lip=(176, 122, 110), lip_amt=0.3, stubble=0.11, brow=(40, 30, 24), brow_amt=0.3)
    face_v3('v2_face_kid', (236, 198, 172), seed=23, blush=0.2, lip=(206, 132, 122), lip_amt=0.4, freckles=0.006, contour=0.6)
    MT.plastic('v2_lip_woman', (178, 108, 104), seed=48); MT.plastic('v2_lip_man', (168, 116, 104), seed=49); MT.plastic('v2_lip_kid', (196, 126, 116), seed=50)
    for nm, iris in (('v2_eye_brown', (92, 60, 36)), ('v2_eye_hazel', (112, 98, 56)), ('v2_eye_blue', (80, 122, 156)), ('v2_eye_green', (86, 120, 74)),
                     ('v2_eye_darkbrown', (52, 34, 24)), ('v2_eye_grey', (118, 128, 136))):
        eye_v3(nm, iris)
    # --- cats ---
    tabby_v3('v2_fur_tabby', (132, 116, 96), (46, 38, 28), (216, 206, 188), k=6, seed=1)
    tabby_v3('v2_fur_tabby_leg', (136, 120, 100), (56, 46, 34), (204, 192, 172), k=7, seed=2, kind='leg', strength=0.75)
    tabby_v3('v2_fur_tabby_tail', (126, 110, 90), (40, 34, 26), (150, 136, 116), k=3, seed=3, kind='leg', strength=1.0)
    cat_face_v3('v2_face_tabby', (134, 118, 98), (48, 40, 30), (226, 216, 200), seed=4)
    tabby_v3('v2_fur_orange', (206, 122, 56), (160, 76, 30), (242, 204, 156), k=6, seed=5, strength=0.65)
    tabby_v3('v2_fur_orange_leg', (210, 128, 62), (168, 86, 38), (238, 198, 150), k=7, seed=6, kind='leg', strength=0.6)
    tabby_v3('v2_fur_orange_tail', (202, 116, 50), (150, 70, 26), (220, 150, 90), k=3, seed=7, kind='leg', strength=0.8)
    cat_face_v3('v2_face_orange', (208, 124, 58), (162, 80, 32), (244, 214, 174), seed=8, liner=0.3)
    # --- golden retriever ---
    golden_v3('v2_fur_golden', (198, 142, 70), (234, 198, 136), seed=61, dark=(170, 116, 52))
    golden_v3('v2_fur_golden_leg', (204, 150, 76), (232, 192, 126), seed=62, streak=10)
    golden_v3('v2_fur_golden_tail', (214, 162, 88), (240, 210, 150), seed=63, streak=6, feather_amt=0.5)
    golden_v3('v2_fur_golden_ear', (176, 118, 54), (210, 160, 90), seed=64, streak=5, feather_amt=0.35)
    dog_face_v3('v2_face_golden', (202, 148, 74), (232, 194, 130), seed=63)


def cast2():
    # skins (limbs) + faces
    S = {'teen': (222, 180, 150), 'girl': (238, 204, 180), 'grandma': (230, 196, 176), 'driver': (196, 144, 106), 'officer': (196, 150, 112),
         'toddler': (240, 206, 182), 'marcus': (104, 70, 52), 'mei': (232, 200, 168), 'tasha': (128, 86, 60)}
    for k, rgb in S.items(): MT.skin(f'v3_skin_{k}', rgb, seed=hash(k) % 97)
    face_v3('v3_face_teen', S['teen'], seed=31, blush=0.12, lip=(186, 124, 112), lip_amt=0.35, freckles=0.003, contour=0.8)
    face_v3('v3_face_girl', S['girl'], seed=32, blush=0.22, lip=(210, 136, 126), lip_amt=0.4, contour=0.5)
    face_v3('v3_face_grandma', S['grandma'], seed=33, blush=0.16, lip=(176, 112, 108), lip_amt=0.45, age=1.0, brow=(190, 186, 180), brow_amt=0.3)
    face_v3('v3_face_driver', S['driver'], seed=34, blush=0.08, lip=(160, 102, 88), lip_amt=0.35, stubble=0.35, contour=1.0)
    face_v3('v3_face_officer', S['officer'], seed=35, blush=0.05, lip=(160, 106, 92), lip_amt=0.3, stubble=0.15, contour=1.0)
    face_v3('v3_face_toddler', S['toddler'], seed=36, blush=0.28, lip=(214, 140, 130), lip_amt=0.45, contour=0.35)
    face_v3('v3_face_marcus', S['marcus'], seed=37, blush=0.0, lip=(96, 60, 52), lip_amt=0.35, beard=(26, 20, 18), stubble=0.95, contour=1.1)
    face_v3('v3_face_mei', S['mei'], seed=38, blush=0.12, lip=(188, 106, 104), lip_amt=0.55, brow=(30, 24, 22), brow_amt=0.35, liner=0.45)
    face_v3('v3_face_tasha', S['tasha'], seed=39, blush=0.05, lip=(118, 70, 64), lip_amt=0.5, liner=0.35, contour=1.1)
    for k, lip in (('teen', (184, 124, 112)), ('girl', (204, 132, 122)), ('grandma', (172, 112, 108)), ('driver', (158, 100, 86)), ('officer', (150, 100, 88)),
                   ('toddler', (210, 138, 128)), ('marcus', (92, 58, 50)), ('mei', (176, 98, 98)), ('tasha', (110, 64, 58))):
        MT.plastic(f'v3_lip_{k}', lip, seed=hash(k) % 50)
    # hair
    hair_v3('v3_hair_teen', (46, 34, 26), seed=41); hair_v3('v3_hair_girl', (120, 74, 40), seed=42); hair_v3('v3_hair_grandma', (176, 172, 168), seed=43, grey=0.3)
    hair_v3('v3_hair_black', (22, 18, 16), seed=44); hair_v3('v3_hair_toddler', (196, 160, 104), seed=45, curl=0.5); hair_v3('v3_hair_afro', (24, 18, 16), seed=46, curl=0.8, hi=0.15)
    hair_v3('v3_hair_officer', (30, 24, 20), seed=47)
    # clothes
    knit('v3_hoodie_navy', (44, 52, 78), seed=51, amt=0.06); MT.fabric('v3_joggers', (58, 58, 62), seed=52, folds=0.2)
    knit('v3_tee_pink', (226, 132, 160), seed=53, rib=36, amt=0.05); MT.fabric('v3_leggings_purple', (96, 70, 130), seed=54)
    knit('v3_cardigan_lav', (150, 136, 176), seed=55, rib=20, amt=0.14); MT.fabric('v3_slacks_beige', (176, 160, 132), seed=56)
    knit('v3_uniform_brown', (74, 52, 34), seed=57, rib=40, amt=0.05); MT.fabric('v3_shorts_brown', (84, 60, 40), seed=58, folds=0.2)
    MT.fabric('v3_police_navy', (30, 38, 62), seed=59, folds=0.15); MT.fabric('v3_police_pants', (24, 28, 44), seed=60, folds=0.2)
    knit('v3_tee_yellow', (236, 200, 70), seed=61, rib=30, amt=0.05); MT.denim('v3_denim_light', (100, 128, 170))
    plaid('v3_flannel_red', (150, 38, 34), (70, 20, 20), (24, 22, 22)); MT.fabric('v3_blazer_navy', (40, 46, 70), seed=62, folds=0.12)
    MT.fabric('v3_trousers_black', (30, 30, 32), seed=63, folds=0.2); knit('v3_tank_orange', (232, 118, 52), seed=64, rib=40, amt=0.05)
    sole_tex('v3_shoe_brown', (100, 66, 40), (60, 40, 26), frac=0.2); sole_tex('v3_boot_black', (28, 26, 26), (16, 16, 16), frac=0.25)
    sole_tex('v3_sneaker_blue', (60, 100, 170), (232, 230, 226)); sole_tex('v3_sneaker_pink', (230, 150, 176), (240, 236, 232))
    sole_tex('v3_sneaker_black', (40, 40, 44), (236, 234, 230)); sole_tex('v3_shoe_toddler', (230, 90, 70), (240, 236, 230), frac=0.3)
    MT.fabric('v3_sock_black', (34, 34, 36), seed=65); MT.fabric('v3_cap_brown', (66, 46, 30), seed=66); MT.plastic('v3_badge_gold', (196, 160, 70), seed=67)
    MT.plastic('v3_police_band', (20, 20, 22), seed=68); MT.plastic('v3_leather_black', (24, 22, 22), seed=69); MT.plastic('v3_frame_dark', (40, 32, 28), seed=70)
    text_label('v3_logo_ship', (74, 52, 34), (236, 196, 80), ['SHIP', 'FAST'], w=128, h=96, sizes=[40, 22])
    text_label('v3_patch_police', (30, 38, 62), (220, 200, 120), ['POLICE'], w=128, h=64, sizes=[26])


def scales(name, base, light, n=256, seed=101):
    u, v = _uv(n)
    c = lerp(np.ones((n, n, 3)) * C(base), C(light), np.clip((np.minimum(u, 1 - u) * 2 - 0.55) * 2.5, 0, 1)[..., None])
    sc = np.abs(np.sin(2 * math.pi * (u * 10 + (np.floor(v * 14) % 2) * 0.5 / 10 * 10))) * np.abs(np.sin(2 * math.pi * v * 7))
    c = c * (0.86 + 0.18 * sc[..., None]) * (0.92 + 0.12 * fbm(n, 6, 3, seed)[..., None])
    return save(name, c + grain(n, 0.02, seed)[..., None])

def animals():
    # black cat (sleek), grey cat (blue-grey), kitten (ginger + white)
    plain_fur('v3_fur_blackcat', (26, 24, 26), (36, 34, 36), seed=81, streak=12)
    plain_fur('v3_fur_blackcat_leg', (24, 22, 24), None, seed=82, streak=8)
    cat_face_v3('v3_face_blackcat', (28, 26, 28), (16, 15, 17), (38, 36, 38), seed=83, mstripes=False, liner=0.0)
    plain_fur('v3_fur_grey', (118, 122, 130), (150, 154, 160), (96, 100, 108), seed=84, back=0.4, streak=12)
    plain_fur('v3_fur_grey_leg', (122, 126, 134), None, seed=85, streak=8)
    cat_face_v3('v3_face_grey', (120, 124, 132), (90, 94, 102), (150, 154, 160), seed=86, mstripes=False, liner=0.2, muzzle=0.5)
    tabby_v3('v3_fur_kitten', (220, 146, 80), (176, 100, 46), (244, 236, 226), k=6, seed=87, strength=0.55)
    plain_fur('v3_fur_kitten_leg', (244, 236, 226), None, seed=88, streak=8)
    tabby_v3('v3_fur_kitten_tail', (214, 138, 72), (170, 92, 40), (230, 170, 110), k=3, seed=89, kind='leg', strength=0.8)
    cat_face_v3('v3_face_kitten', (222, 148, 82), (176, 100, 46), (246, 240, 232), seed=90, liner=0.25, muzzle=1.0)
    eye_tex('v3_eye_cat_yellow', (200, 176, 60), 'slit', iris_r=0.46, pupil_r=0.3); eye_tex('v3_eye_cat_greenblue', (110, 150, 120), 'slit', iris_r=0.46, pupil_r=0.34)
    eye_tex('v3_eye_kitten_blue', (90, 130, 170), 'round', iris_r=0.48, pupil_r=0.26)
    # pug
    golden_v3('v3_fur_pug', (204, 172, 124), (222, 196, 152), seed=91, streak=20)
    golden_v3('v3_fur_pug_leg', (206, 176, 128), (220, 194, 150), seed=92, streak=14)
    dog_face_v3('v3_face_pug', (204, 172, 124), (222, 196, 152), seed=93, mask='pug')
    MT.plastic('v3_pug_ear', (46, 40, 36), seed=94)
    eye_tex('v3_eye_pug', (50, 34, 26), 'round', iris_r=0.6, pupil_r=0.36, sclera=(200, 190, 180))
    # husky
    plain_fur('v3_fur_husky', (110, 112, 118), (236, 234, 230), (52, 54, 60), seed=95, back=0.7, streak=10, belly_sharp=2.4)
    plain_fur('v3_fur_husky_leg', (226, 224, 220), (236, 234, 230), (150, 150, 154), seed=96, back=0.35, streak=8)
    plain_fur('v3_fur_husky_tail', (96, 98, 104), (234, 232, 228), (40, 42, 48), seed=97, back=0.6, streak=6, belly_sharp=3)
    dog_face_v3('v3_face_husky', (236, 234, 230), (240, 238, 234), seed=98, mask='husky', mask_rgb=(78, 80, 86))
    eye_tex('v3_eye_husky', (120, 170, 220), 'round', iris_r=0.46, pupil_r=0.16, sclera=(70, 60, 56))
    # squirrel (eastern grey) + raccoon
    plain_fur('v3_fur_squirrel', (128, 120, 110), (226, 222, 212), (100, 84, 66), seed=99, back=0.35, streak=8, grizzle=0.08)
    plain_fur('v3_fur_squirrel_tail', (120, 112, 104), (196, 190, 182), seed=100, streak=3, grizzle=0.18)
    dog_face_v3('v3_face_squirrel', (132, 124, 114), (220, 216, 206), seed=101)
    plain_fur('v3_fur_raccoon', (112, 108, 104), (150, 146, 140), (70, 66, 62), seed=102, back=0.4, streak=6, grizzle=0.16)
    plain_fur('v3_fur_raccoon_leg', (48, 44, 42), None, seed=103, streak=6, grizzle=0.1)
    plain_fur('v3_fur_raccoon_tail', (150, 144, 136), None, seed=104, streak=6, rings=5, ring_rgb=(34, 32, 30), grizzle=0.08)
    dog_face_v3('v3_face_raccoon', (128, 124, 118), (222, 218, 210), seed=105, mask='raccoon')
    eye_tex('v3_eye_beady', (24, 18, 16), 'round', iris_r=0.7, pupil_r=0.5, sclera=(30, 24, 22))
    # hamster
    plain_fur('v3_fur_hamster', (210, 150, 84), (246, 236, 220), seed=106, streak=10, belly_sharp=2.0)
    plain_fur('v3_fur_hamster_white', (244, 236, 224), None, seed=107, streak=10)
    MT.plastic('v3_pink_skin', (226, 156, 150), seed=108)
    # parrot (scarlet macaw)
    feather('v3_feather_red', (196, 34, 30), (176, 26, 24), seed=109)
    feather('v3_feather_wing', (196, 34, 30), (40, 80, 170), seed=110, bars=6)
    yy = np.mgrid[0:256, 0:256][0] / 256
    wing = np.ones((256, 256, 3)) * C((198, 36, 30))
    wing = lerp(wing, C((236, 196, 50)), ((yy > 0.28) & (yy < 0.45))[..., None].astype(np.float32))
    wing = lerp(wing, C((50, 120, 70)), ((yy >= 0.45) & (yy < 0.52))[..., None].astype(np.float32))
    wing = lerp(wing, C((40, 76, 176)), (yy >= 0.52)[..., None].astype(np.float32))
    u, v = _uv(256); wing = wing * (0.85 + 0.2 * (0.5 + 0.5 * np.sin(2 * math.pi * u * 9))[..., None]) * (0.9 + 0.15 * fbm(256, 6, 3, 9)[..., None])
    save('v3_feather_macaw_wing', wing)
    tail = np.ones((256, 256, 3)) * C((190, 34, 30)); tail = lerp(tail, C((40, 80, 180)), np.clip((yy - 0.55) * 4, 0, 1)[..., None])
    save('v3_feather_macaw_tail', tail * (0.86 + 0.2 * (0.5 + 0.5 * np.sin(2 * math.pi * u * 5))[..., None]))
    u, v = _uv(256); face = np.ones((256, 256, 3)) * C((196, 34, 30))
    for cu in (0.28, 0.72): face = lerp(face, C((238, 232, 226)), np.clip(_blob(u, v, cu, 0.45, 0.16, 0.2) * 2, 0, 1)[..., None])
    for k in range(4):
        for cu in (0.24, 0.76): face = lerp(face, C((120, 40, 36)), (np.exp(-((v - 0.36 - k * 0.04) / 0.006) ** 2) * (np.abs(u - cu) < 0.08))[..., None] * 0.7)
    save('v3_face_macaw', face * (0.9 + 0.12 * fbm(256, 6, 3, 11)[..., None]))
    MT.plastic('v3_beak_ivory', (226, 216, 192), seed=111); MT.plastic('v3_beak_dark', (40, 36, 34), seed=112); MT.plastic('v3_bird_foot', (120, 116, 112), seed=113)
    eye_tex('v3_eye_parrot', (230, 220, 160), 'round', iris_r=0.6, pupil_r=0.3, sclera=(40, 34, 30))
    # goldfish + bowl
    scales('v3_scales_gold', (232, 112, 30), (246, 170, 80), seed=114)
    MT.plastic('v3_fin_orange', (240, 136, 60), seed=115)
    tiles('v3_gravel', (150, 130, 110), n=128, rows=10, gw=0.12, spread=0.25, seed=116)
    MT.plastic('v3_plant_green', (60, 130, 60), seed=117); eye_tex('v3_eye_fish', (220, 200, 140), 'round', iris_r=0.62, pupil_r=0.36)


def tint_glass(name, n=128, seed=401, base=(16, 20, 26)):
    """Dark tinted car/door glass: opaque matte, faint sky gradient + diagonal reflection band (PS1 fake reflection)."""
    u, v = _uv(n)
    c = np.ones((n, n, 3)) * C(base) * (0.8 + 0.5 * v[..., None])
    band = np.exp(-(((u * 0.8 + v) - 1.05) / 0.09) ** 2) * 0.55 + np.exp(-(((u * 0.8 + v) - 1.35) / 0.04) ** 2) * 0.3
    c = c + band[..., None] * C((70, 84, 100)) + v[..., None] ** 3 * C((40, 48, 60)) * 0.6
    return save(name, c * (0.95 + 0.08 * fbm(n, 4, 2, seed)[..., None]))

def rug(name, a, b, c3, n=256, seed=411, kind='persian'):
    u, v = _uv(n); x = np.abs(u - 0.5) * 2; y = np.abs(v - 0.5) * 2; m = np.maximum(x, y)
    im = np.ones((n, n, 3)) * C(a)
    if kind == 'persian':
        im[(m > 0.82) & (m < 0.92)] = C(b); im[m > 0.95] = C(c3)
        med = (x ** 1.3 + y ** 1.3) < 0.35; im[med] = C(b)
        im[((x ** 1.3 + y ** 1.3) < 0.18)] = C(c3)
        diam = (np.abs(x - 0.55) + np.abs(y - 0.55)) < 0.12; im[diam] = C(c3)
        orn = (np.sin(u * 60) * np.sin(v * 60) > 0.6) & (m < 0.8) & ~med; im[orn] = im[orn] * 0.82 + C(b) * 0.18
    elif kind == 'round':
        r = np.sqrt((u - 0.5) ** 2 + (v - 0.5) ** 2) * 2
        for k, cc in ((0.95, c3), (0.75, b), (0.55, a), (0.35, c3), (0.18, b)): im[r < k] = C(cc)
        im[r > 1] = C(a) * 0.95
    elif kind == 'stripe':
        im[(np.floor(v * 10) % 2) == 0] = C(b); im[(np.floor(v * 10) % 5) == 0] = C(c3)
    im = im * (0.85 + 0.25 * fbm(n, 30, 2, seed)[..., None]) + grain(n, 0.03, seed)[..., None]
    return save(name, im)

def dots_wall(name, bg, dot, n=256, k=6, seed=421, shape='star'):
    im = Image.new('RGB', (n, n), tuple(bg)); d = ImageDraw.Draw(im); r = np.random.default_rng(seed)
    for i in range(k * k):
        cx = (i % k + 0.5 + 0.3 * r.random()) * n / k; cy = (i // k + 0.5 + 0.3 * r.random()) * n / k; sz = n / k * 0.18
        if shape == 'star':
            pts = [(cx + sz * (1 if j % 2 == 0 else 0.45) * math.sin(j * math.pi / 5), cy - sz * (1 if j % 2 == 0 else 0.45) * math.cos(j * math.pi / 5)) for j in range(10)]
            d.polygon(pts, fill=tuple(dot))
        else: d.ellipse([cx - sz, cy - sz, cx + sz, cy + sz], fill=tuple(dot))
    a = np.asarray(im).astype(np.float32) / 255
    return save(name, a * (0.93 + 0.08 * fbm(n, 5, 3, seed)[..., None]))

def poster(name, bg, fg, title, sub, art='planet', w=192, h=256, seed=431):
    im = Image.new('RGB', (w, h), tuple(bg)); d = ImageDraw.Draw(im)
    if art == 'planet':
        r = np.random.default_rng(seed)
        for _ in range(60): x, y = r.random() * w, r.random() * h * 0.75; d.point((x, y), fill=(255, 255, 230))
        d.ellipse([w * 0.22, h * 0.14, w * 0.78, h * 0.56], fill=(220, 120, 60)); d.ellipse([w * 0.08, h * 0.32, w * 0.92, h * 0.4], outline=(240, 210, 140), width=5)
        d.rectangle([w * 0.3, h * 0.33, w * 0.7, h * 0.355], fill=(220, 120, 60))
    elif art == 'dino':
        d.polygon([(w * 0.15, h * 0.6), (w * 0.3, h * 0.35), (w * 0.55, h * 0.3), (w * 0.62, h * 0.12), (w * 0.8, h * 0.12), (w * 0.82, h * 0.22), (w * 0.68, h * 0.25),
                   (w * 0.7, h * 0.45), (w * 0.62, h * 0.65), (w * 0.55, h * 0.65), (w * 0.5, h * 0.5), (w * 0.35, h * 0.55), (w * 0.3, h * 0.66), (w * 0.22, h * 0.66)], fill=tuple(fg))
        d.ellipse([w * 0.72, h * 0.14, w * 0.75, h * 0.17], fill=tuple(bg))
    elif art == 'ball':
        d.ellipse([w * 0.25, h * 0.15, w * 0.75, h * 0.53], fill=(230, 120, 40)); d.line([w * 0.25, h * 0.34, w * 0.75, h * 0.34], fill=(30, 20, 10), width=4)
        d.line([w * 0.5, h * 0.15, w * 0.5, h * 0.53], fill=(30, 20, 10), width=4)
    f = ImageFont.truetype(FONT_B, int(h * 0.12))
    while f.getlength(title) > w * 0.9: f = ImageFont.truetype(FONT_B, f.size - 2)
    d.text((w / 2, h * 0.73), title, font=f, fill=tuple(fg), anchor='mm')
    f2 = ImageFont.truetype(FONT_B, int(h * 0.06))
    while f2.getlength(sub) > w * 0.9: f2 = ImageFont.truetype(FONT_B, f2.size - 1)
    d.text((w / 2, h * 0.86), sub, font=f2, fill=tuple(fg), anchor='mm')
    a = np.asarray(im).astype(np.float32) / 255
    return save(name, a * (0.92 + 0.1 * fbm(h, 4, 2, seed, aspect=w / h)[..., None]))

def banana(name, n=256, seed=441):
    u, v = _uv(n)
    c = np.ones((n, n, 3)) * C((232, 196, 60))
    c = c * (0.85 + 0.2 * np.cos((u * 5 % 1 - 0.5) * math.pi)[..., None])        # faceted ridges
    tip = np.clip((np.abs(v - 0.5) - 0.38) / 0.12, 0, 1)[..., None]; c = lerp(c, C((120, 140, 50)), tip * 0.8)
    r = np.random.default_rng(seed); sp = _blur((r.random((n, n)) > 0.996).astype(np.float32), 1.2) * 4
    c = c * (1 - np.clip(sp, 0, 0.7)[..., None] * (1 - C((90, 60, 30))))
    end = (np.abs(v - 0.5) > 0.47)[..., None]; c = np.where(end, C((60, 44, 28)), c)
    return save(name, c + grain(n, 0.02, seed)[..., None])

def soup_label(name, w=256, h=128):
    im = Image.new('RGB', (w, h), (200, 30, 34)); d = ImageDraw.Draw(im)
    d.rectangle([0, int(h * 0.52), w, h], fill=(244, 240, 230)); d.rectangle([0, int(h * 0.5), w, int(h * 0.54)], fill=(220, 180, 60))
    for k in range(2):
        x0 = k * w / 2
        d.text((x0 + w / 4, h * 0.25), 'HOMESTYLE', font=ImageFont.truetype(FONT_B, int(h * 0.1)), fill=(255, 255, 255), anchor='mm')
        d.text((x0 + w / 4, h * 0.68), 'TOMATO', font=ImageFont.truetype(FONT_B, int(h * 0.14)), fill=(190, 30, 34), anchor='mm')
        d.text((x0 + w / 4, h * 0.86), 'SOUP', font=ImageFont.truetype(FONT_B, int(h * 0.13)), fill=(190, 30, 34), anchor='mm')
        d.ellipse([x0 + w * 0.02, h * 0.6, x0 + w * 0.07, h * 0.7], fill=(200, 40, 34))
    a = np.asarray(im).astype(np.float32) / 255
    return save(name, a * (0.94 + 0.07 * fbm(h, 4, 2, 7, aspect=2)[..., None]))

def product_strip(name, specs, w=512, h=128, seed=451):
    """A row of packaged products (front faces) for a shelf facing card."""
    im = Image.new('RGB', (w, h), (30, 30, 34)); d = ImageDraw.Draw(im); x = 0; r = np.random.default_rng(seed); i = 0
    while x < w:
        bg, fg, txt, pw, ph = specs[i % len(specs)]; i += 1
        pw = int(pw * w); ph = int(ph * h); y0 = h - ph
        d.rectangle([x + 1, y0, x + pw - 2, h], fill=tuple(bg))
        d.rectangle([x + 1, y0 + int(ph * 0.62), x + pw - 2, y0 + int(ph * 0.72)], fill=tuple(fg))
        f = ImageFont.truetype(FONT_B, max(8, int(pw * 0.22)))
        while f.getlength(txt) > pw * 0.86 and f.size > 7: f = ImageFont.truetype(FONT_B, f.size - 1)
        d.text((x + pw / 2, y0 + ph * 0.35), txt, font=f, fill=tuple(fg), anchor='mm')
        x += pw
    a = np.asarray(im).astype(np.float32) / 255
    return save(name, a * (0.92 + 0.1 * fbm(h, 6, 2, seed, aspect=w / h)[..., None]))

def lit_window(name, warm=(255, 200, 120), n=128, seed=461, curtain=(180, 70, 50)):
    u, v = _uv(n)
    c = np.ones((n, n, 3)) * C(warm) * (0.75 + 0.35 * v[..., None]) * (0.9 + 0.15 * fbm(n, 3, 2, seed)[..., None])
    side = (np.abs(u - 0.5) > 0.36)[..., None]; c = np.where(side, C(curtain) * (0.7 + 0.3 * np.sin(u * 60)[..., None] ** 2), c)
    return save(name, c)

def sign(name, bg, fg, txt, w=256, h=128, border=None, shape='rect'):
    im = Image.new('RGB', (w, h), tuple(bg)); d = ImageDraw.Draw(im)
    if border: d.rectangle([4, 4, w - 5, h - 5], outline=tuple(border), width=5)
    f = ImageFont.truetype(FONT_B, int(h * 0.5))
    while f.getlength(txt) > w * 0.86: f = ImageFont.truetype(FONT_B, f.size - 2)
    d.text((w / 2, h / 2), txt, font=f, fill=tuple(fg), anchor='mm')
    a = np.asarray(im).astype(np.float32) / 255
    return save(name, a * (0.93 + 0.08 * fbm(h, 4, 2, 3, aspect=w / h)[..., None]))

def sets():
    tint_glass('v3_glass_tint'); tint_glass('v3_glass_store', base=(40, 52, 60), seed=402)
    MT.fabric('v3_couch_fabric', (96, 104, 112), seed=471, weave=0.1, folds=0.12); MT.fabric('v3_couch_cushion', (104, 112, 120), seed=472, weave=0.1)
    MT.fabric('v3_armchair_fabric', (150, 110, 70), seed=473, weave=0.1)
    rug('v3_rug_persian', (140, 40, 40), (210, 170, 110), (40, 46, 80)); rug('v3_rug_kids', (90, 170, 200), (240, 210, 80), (220, 100, 90), kind='round', seed=412)
    rug('v3_rug_stripe', (200, 190, 170), (90, 110, 140), (180, 80, 60), kind='stripe', seed=413)
    dots_wall('v3_wall_stars', (150, 180, 214), (250, 240, 200)); dots_wall('v3_bed_dots', (240, 180, 80), (250, 250, 240), k=8, shape='dot', seed=422)
    MT.fabric('v3_blanket_blue', (70, 110, 170), seed=474, weave=0.12, folds=0.25); MT.fabric('v3_sheet_white', (232, 230, 226), seed=475, weave=0.05, folds=0.2)
    poster('v3_poster_space', (20, 24, 50), (250, 220, 120), 'SPACE', 'EXPLORE THE PLANETS'); poster('v3_poster_dino', (230, 220, 180), (60, 120, 60), 'DINO', 'T-REX RULES', art='dino')
    poster('v3_poster_ball', (40, 70, 140), (250, 250, 250), 'GO TEAM', 'CHAMPIONS 2026', art='ball')
    MT.paint('v3_paint_door_red', (130, 32, 30), seed=476); MT.paint('v3_paint_trim', (236, 234, 228), seed=477); MT.paint('v3_paint_teal', (60, 120, 120), seed=478)
    MT.paint('v3_paint_green_dark', (40, 70, 50), seed=479); MT.paint('v3_paint_hydrant', (190, 40, 30), seed=480, spread=0.08)
    sign('v3_doormat', (90, 62, 40), (40, 26, 16), 'HELLO', 256, 128, border=(40, 26, 16))
    sign('v3_house_number', (30, 30, 32), (230, 220, 190), '42', 128, 96)
    sign('v3_sign_stop', (190, 30, 30), (250, 250, 250), 'STOP', 128, 128, border=(250, 250, 250))
    sign('v3_sign_street', (30, 110, 60), (250, 250, 250), 'MAPLE ST', 256, 64, border=(250, 250, 250))
    sign('v3_sign_aisle', (30, 80, 160), (255, 255, 255), '4  SNACKS', 256, 96, border=(255, 255, 255))
    sign('v3_sign_open', (20, 20, 24), (255, 70, 60), 'OPEN', 192, 96, border=(60, 140, 255))
    sign('v3_price_strip', (240, 236, 220), (30, 30, 30), '$1.99    $3.49    $2.29    $0.99', 512, 32)
    text_label('v3_label_package', (188, 146, 98), (40, 30, 20), ['SHIP FAST', 'FRAGILE  >>  THIS SIDE UP'], 256, 128, stripe=(0.0, 0.08, (210, 190, 120)))
    banana('v3_banana'); soup_label('v3_label_soup')
    product_strip('v3_shelf_snacks', [((220, 50, 40), (255, 220, 60), 'CHIPS', 0.09, 0.8), ((40, 110, 200), (255, 255, 255), 'PRETZ', 0.08, 0.7), ((250, 190, 40), (120, 40, 20), 'CHEEZ', 0.09, 0.85),
                                      ((60, 150, 70), (255, 255, 255), 'SOUR', 0.08, 0.75), ((120, 40, 140), (250, 220, 80), 'PUFFS', 0.085, 0.8)])
    product_strip('v3_shelf_cereal', [((220, 60, 40), (255, 230, 60), "CRUNCH", 0.11, 0.95), ((240, 200, 60), (120, 50, 20), 'OATS', 0.1, 0.9), ((60, 120, 200), (255, 255, 255), 'FLAKES', 0.11, 0.92),
                                      ((140, 80, 40), (255, 230, 200), 'COCOA', 0.1, 0.88)], seed=452)
    product_strip('v3_shelf_cans', [((200, 30, 34), (244, 240, 230), 'SOUP', 0.055, 0.6), ((60, 120, 60), (255, 255, 255), 'PEAS', 0.055, 0.6), ((240, 200, 60), (40, 40, 40), 'CORN', 0.055, 0.6),
                                    ((160, 40, 40), (255, 220, 160), 'BEANS', 0.055, 0.6)], seed=453)
    product_strip('v3_shelf_drinks', [((200, 30, 30), (255, 255, 255), 'COLA', 0.06, 0.9), ((40, 160, 60), (255, 255, 255), 'LIME', 0.06, 0.9), ((30, 60, 160), (255, 255, 255), 'BLU', 0.06, 0.9),
                                      ((250, 140, 30), (255, 255, 255), 'ORNG', 0.06, 0.9), ((230, 230, 230), (30, 120, 200), 'H2O', 0.05, 0.85)], seed=454)
    tiles('v3_store_floor', (226, 224, 218), (200, 198, 192), rows=4, seed=481, gw=0.015, spread=0.04)
    MT.sidewalk('v3_sidewalk'); MT.concrete('v3_curb', (168, 166, 160), seed=482); MT.asphalt('v3_asphalt_night', seed=483)
    lit_window('v3_window_lit'); lit_window('v3_window_lit_blue', warm=(140, 170, 230), curtain=(60, 60, 90), seed=462)
    MT.plastic('v3_bin_green', (46, 90, 60), seed=484); MT.plastic('v3_bin_blue', (40, 80, 150), seed=485); MT.plastic('v3_toy_orange', (240, 130, 40), seed=486)
    MT.plastic('v3_lamp_shade', (236, 224, 196), seed=487); MT.wood('v3_wood_pine', (200, 160, 110), seed=488, ring=6)
    MT.paint('v3_paint_kidwall', (150, 180, 214), seed=489); MT.carpet('v3_carpet_beige', (190, 176, 150), seed=490)
    MT.stucco('v3_wall_living', (200, 190, 170), seed=491); MT.shingles('v3_shingles', seed=492); MT.siding('v3_siding_blue', (120, 146, 170), seed=493)
    MT.brick('v3_brick_dark', (110, 60, 48), seed=494)
    screen('v3_screen_cartoon', 'tv'); MT.plastic('v3_screen_off', (14, 16, 18), seed=495)
    MT.plastic('v3_metal_pole', (70, 74, 78), seed=496); MT.plastic('v3_cooler_frame', (210, 212, 214), seed=497)
    print('ok sets')

if __name__ == '__main__':
    for w in (sys.argv[1:] or ['characters_v3']): globals()[w]()
