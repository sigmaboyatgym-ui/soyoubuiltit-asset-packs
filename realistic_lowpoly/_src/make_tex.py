# Procedural "photo-ish" low-res textures for the realpoly packs (numpy + PIL). All tileable unless noted.
# python3 make_tex.py   -> /workspace/assets_realpoly/textures/*.png
import numpy as np, os, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont
OUT = '/workspace/assets_realpoly/textures'; os.makedirs(OUT, exist_ok=True)
RNG = np.random.default_rng(7)

def noise(n, cells, seed=None, aspect=1):
    """tileable value noise in [0,1], size n x n*aspect (h x w), `cells` lattice cells across height."""
    r = np.random.default_rng(seed) if seed is not None else RNG
    ch, cw = max(1, cells), max(1, int(cells * aspect))
    g = r.random((ch, cw)).astype(np.float32)
    big = np.tile(g, (3, 3))
    W0 = int(n * aspect); im = Image.fromarray(big).resize((cw * 3 * (W0 // cw + 1), ch * 3 * (n // ch + 1)), Image.BICUBIC)
    a = np.asarray(im)
    H, W = a.shape; h3, w3 = H // 3, W // 3
    a = a[h3:2 * h3, w3:2 * w3]
    a = np.asarray(Image.fromarray(a).resize((int(n * aspect), n), Image.BICUBIC))
    return np.clip(a, 0, 1)

def fbm(n, base=4, octs=5, seed=0, aspect=1, gain=0.5):
    acc = np.zeros((n, int(n * aspect)), np.float32); amp = 1; tot = 0
    for o in range(octs):
        acc += amp * noise(n, base * 2 ** o, seed * 31 + o, aspect); tot += amp; amp *= gain
    a = acc / tot
    return (a - a.min()) / (a.max() - a.min() + 1e-6)

def col(rgb, v, spread=0.25):
    """colorize scalar field v (0..1) around rgb (0-255)."""
    c = np.array(rgb, np.float32)[None, None, :] / 255
    return c * (1 - spread + 2 * spread * v[..., None])

def save(name, a):
    a = np.clip(a, 0, 1)
    Image.fromarray((a * 255).astype(np.uint8)).save(f'{OUT}/{name}.png'); return name

def grain(n, amt=0.06, seed=0, aspect=1):
    r = np.random.default_rng(seed + 999)
    return (r.random((n, int(n * aspect))) - 0.5) * amt

def lerp(a, b, t):
    return a + (b - a) * t[..., None] if np.ndim(t) == 2 else a + (b - a) * t

# ---------------- fur ----------------
def fur(name, base, dark, light, stripe_amt=0.75, n=256, seed=1, freq=9):
    yy, xx = np.mgrid[0:n, 0:n] / n
    warp = fbm(n, 3, 3, seed + 1) - 0.5
    s = np.sin(2 * math.pi * (xx * freq + warp * 1.4 + (fbm(n, 6, 2, seed + 2) - 0.5) * 0.4))
    stripes = np.clip((s - 0.15) * 1.6, 0, 1) * stripe_amt * np.clip((fbm(n, 5, 3, seed + 5) - 0.2) * 2.5, 0.25, 1)
    # directional fur grain: noise stretched vertically
    r = np.random.default_rng(seed)
    g = r.random((n // 2, n)).astype(np.float32)
    g = np.asarray(Image.fromarray(g).resize((n, n * 2), Image.BILINEAR))[:n]
    g = np.roll(g, 0)
    big = fbm(n, 4, 4, seed + 3)
    c = lerp(np.array(base) / 255, np.array(light) / 255, np.clip(big - 0.45, 0, 1) * 1.3)
    c = lerp(c, np.array(dark) / 255, stripes)
    c = c * (0.82 + 0.3 * g[..., None]) + grain(n, 0.05, seed)[..., None]
    return save(name, c)

def eye(name, iris=(150, 170, 60), n=128):
    yy, xx = (np.mgrid[0:n, 0:n] + 0.5) / n * 2 - 1
    r = np.sqrt(xx ** 2 + yy ** 2)
    c = np.ones((n, n, 3)) * np.array(iris) / 255 * (0.75 + 0.45 * (1 - r))[..., None]
    c += (fbm(n, 8, 3, 5) - 0.5)[..., None] * 0.2
    pupil = (np.abs(xx) < 0.16 * (1 - yy ** 2) ** 0.5)
    c[pupil] = (0.02, 0.02, 0.02)
    c[r > 0.92] = (0.08, 0.06, 0.04)
    hl = ((xx + 0.35) ** 2 + (yy + 0.4) ** 2) < 0.02
    c[hl] = (0.95, 0.95, 0.9)
    return save(name, c)

# ---------------- human ----------------
def skin(name, rgb, n=256, seed=11):
    v = fbm(n, 6, 5, seed) * 0.6 + fbm(n, 30, 2, seed + 1) * 0.4
    c = col(rgb, v, 0.07) + grain(n, 0.03, seed)[..., None]
    return save(name, c)

def face(name, skin_rgb, lip=(170, 95, 90), brow=(60, 40, 30), iris=(70, 50, 35), n=256, male=False, seed=21):
    """front-projected face: u = x across head width, v = z up head height. Eyes at v~0.55."""
    base = col(skin_rgb, fbm(n, 6, 5, seed), 0.07)
    im = Image.fromarray((np.clip(base, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    def P(u, v): return (u * n, (1 - v) * n)
    sk = np.array(skin_rgb)
    sh = tuple(int(x) for x in sk * 0.78); sh2 = tuple(int(x) for x in sk * 0.88)
    # eye sockets shading
    for u in (0.33, 0.67):
        d.ellipse([*P(u - 0.12, 0.62), *P(u + 0.12, 0.49)], fill=sh2)
    # cheeks/jaw shading at sides
    d.rectangle([*P(0, 1), *P(0.09, 0)], fill=sh2); d.rectangle([*P(0.91, 1), *P(1, 0)], fill=sh2)
    for u in (0.33, 0.67):
        d.ellipse([*P(u - 0.085, 0.585), *P(u + 0.085, 0.525)], fill=(235, 228, 220))
        d.ellipse([*P(u - 0.035, 0.587), *P(u + 0.035, 0.523)], fill=iris)
        d.ellipse([*P(u - 0.016, 0.57), *P(u + 0.016, 0.54)], fill=(15, 10, 8))
        d.line([*P(u - 0.09, 0.588), *P(u + 0.09, 0.588)], fill=(40, 28, 22), width=max(1, n // 85))  # lash line
        bw = n // 40 if male else n // 60
        d.line([*P(u - 0.1, 0.645 if u < .5 else 0.66), *P(u + 0.1, 0.66 if u < .5 else 0.645)], fill=brow, width=bw)
    # nose
    d.polygon([P(0.5, 0.56), P(0.455, 0.38), P(0.545, 0.38)], fill=sh2)
    d.ellipse([*P(0.44, 0.40), *P(0.56, 0.35)], fill=sh)
    d.ellipse([*P(0.46, 0.385), *P(0.49, 0.36)], fill=tuple(int(x) for x in sk * 0.5))
    d.ellipse([*P(0.51, 0.385), *P(0.54, 0.36)], fill=tuple(int(x) for x in sk * 0.5))
    # mouth
    d.ellipse([*P(0.38, 0.30), *P(0.62, 0.235)], fill=lip)
    d.line([*P(0.39, 0.268), *P(0.61, 0.268)], fill=tuple(int(x * 0.55) for x in lip), width=max(1, n // 120))
    if male:  # light stubble on jaw
        st = np.asarray(im).astype(np.float32) / 255
        yy, xx = np.mgrid[0:n, 0:n] / n
        m = ((1 - yy) < 0.33) & ((1 - yy) > 0.05) & (np.abs(xx - 0.5) < 0.42) & ~(((1 - yy) > 0.22) & ((1 - yy) < 0.31) & (np.abs(xx - 0.5) < 0.13))
        st[m] *= (0.86 + 0.08 * np.random.default_rng(3).random(m.sum()))[:, None]
        im = Image.fromarray((st * 255).astype(np.uint8))
    im = im.filter(ImageFilter.GaussianBlur(n / 300))
    a = np.asarray(im).astype(np.float32) / 255 + grain(n, 0.03, seed)[..., None]
    return save(name, a)

def hair(name, rgb, n=256, seed=31):
    r = np.random.default_rng(seed)
    g = r.random((n, n // 4)).astype(np.float32)
    g = np.asarray(Image.fromarray(g).resize((n, n), Image.BILINEAR))   # strands along v
    v = 0.55 * g + 0.45 * fbm(n, 4, 3, seed)
    return save(name, col(rgb, v, 0.35))

def fabric(name, rgb, n=256, seed=41, weave=0.06, folds=0.18, spread=0.12):
    yy, xx = np.mgrid[0:n, 0:n]
    w = ((xx % 2) ^ (yy % 2)) * weave
    v = fbm(n, 3, 4, seed) * folds * 3 + fbm(n, 24, 2, seed + 1) * 0.3 + w
    v = (v - v.min()) / (v.max() - v.min())
    return save(name, col(rgb, v, spread) + grain(n, 0.03, seed)[..., None])

def denim(name, rgb, n=256, seed=51):
    yy, xx = np.mgrid[0:n, 0:n]
    tw = (((xx + yy) // 2) % 2) * 0.12
    v = fbm(n, 4, 4, seed) * 0.6 + tw + fbm(n, 40, 2, seed + 2) * 0.25
    v = (v - v.min()) / (v.max() - v.min())
    return save(name, col(rgb, v, 0.2))

# ---------------- interior ----------------
def wood_planks(name, rgb, n=512, rows=6, seed=61, gap=(0.25, 0.18, 0.12), var=0.18):
    a = np.zeros((n, n, 3), np.float32); r = np.random.default_rng(seed); h = n // rows
    yy, xx = np.mgrid[0:h, 0:n]
    for i in range(rows):
        off = r.integers(0, n); plen = n // r.choice([1, 2])
        grain_ = np.sin((yy / h * 6 + fbm(n, 2, 3, seed + i, aspect=1)[:h] * 4) * math.pi * 2) * 0.5 + 0.5
        streak = np.asarray(Image.fromarray(r.random((h // 3 + 1, n // 24 + 1)).astype(np.float32)).resize((n, h), Image.BICUBIC))
        tone = 1 + r.uniform(-var, var)
        v = 0.55 * grain_ * 0.4 + 0.6 * streak + 0.2
        c = np.array(rgb) / 255 * tone * (0.75 + 0.4 * v[..., None])
        # board end joints
        x0 = (xx + off) % plen
        c[x0 < 2] *= 0.45
        c[:2] = np.array(gap)
        a[i * h:(i + 1) * h] = c
    return save(name, a + grain(n, 0.03, seed)[..., None])

def wood(name, rgb, n=256, seed=71, ring=10):
    """straight-grain wood; grain lines run vertically (along v)."""
    yy, xx = np.mgrid[0:n, 0:n] / n
    w = fbm(n, 2, 3, seed) - 0.5
    g = np.sin((xx * ring * 2.2 + w * 0.9 + 0.15 * np.sin(yy * 2 * math.pi * 2)) * math.pi * 2) * 0.5 + 0.5
    st = np.asarray(Image.fromarray(np.random.default_rng(seed).random((6, n // 3)).astype(np.float32)).resize((n, n), Image.BICUBIC))
    v = 0.35 * g ** 2 + 0.45 * st + 0.2 * fbm(n, 24, 2, seed + 3)
    return save(name, col(rgb, v, 0.2) + grain(n, 0.02, seed)[..., None])

def concrete(name, rgb, n=256, seed=81, spread=0.12, specks=0.08):
    v = fbm(n, 4, 6, seed) * 0.7 + fbm(n, 32, 2, seed + 1) * 0.3
    c = col(rgb, v, spread)
    r = np.random.default_rng(seed); sp = r.random((n, n)) < specks * 0.1
    c[sp] *= 0.7
    return save(name, c + grain(n, 0.04, seed)[..., None])

def carpet(name, rgb, n=256, seed=91):
    r = np.random.default_rng(seed)
    v = r.random((n, n)) * 0.5 + fbm(n, 8, 3, seed) * 0.5
    return save(name, col(rgb, v, 0.16))

def stucco(name, rgb, n=256, seed=101):
    v = fbm(n, 16, 4, seed, gain=0.65) ** 1.3
    blobs = (fbm(n, 40, 2, seed + 1) > 0.62) * 0.12
    return save(name, col(rgb, np.clip(v + blobs, 0, 1), 0.13) + grain(n, 0.03, seed)[..., None])

def paint(name, rgb, n=128, seed=111, spread=0.04):
    return save(name, col(rgb, fbm(n, 4, 4, seed), spread) + grain(n, 0.015, seed)[..., None])

def brick(name, rgb=(150, 72, 52), mortar=(170, 165, 155), n=512, rows=16, seed=121):
    r = np.random.default_rng(seed); a = np.zeros((n, n, 3), np.float32); h = n // rows; bw = h * 2
    yy, xx = np.mgrid[0:n, 0:n]
    base = fbm(n, 30, 3, seed)
    for i in range(rows):
        off = (bw // 2) * (i % 2)
        for j in range(-1, n // bw + 1):
            x0 = j * bw + off; tone = r.uniform(0.75, 1.15)
            hue = np.array(rgb) / 255 * tone * np.array([1, r.uniform(0.9, 1.08), r.uniform(0.9, 1.1)])
            sl = (slice(i * h, (i + 1) * h), slice(max(0, x0), min(n, x0 + bw)))
            if sl[1].start >= sl[1].stop: continue
            a[sl] = hue * (0.8 + 0.35 * base[sl][..., None])
    m = np.zeros((n, n), bool); m[(yy % h) < 3] = True
    for i in range(rows):
        off = (bw // 2) * (i % 2)
        rowm = (yy >= i * h) & (yy < (i + 1) * h)
        m |= rowm & (((xx - off) % bw) < 3)
    a[m] = np.array(mortar) / 255 * (0.85 + 0.2 * base[m][:, None])
    return save(name, a + grain(n, 0.04, seed)[..., None])

def granite(name, rgb=(120, 112, 105), n=256, seed=131):
    r = np.random.default_rng(seed)
    v = fbm(n, 12, 3, seed) * 0.4 + r.random((n, n)) * 0.6
    c = col(rgb, v, 0.3); c[r.random((n, n)) < 0.04] *= 0.4
    return save(name, c)

def tiger(name, n=512, seed=141):
    yy, xx = np.mgrid[0:n, 0:n] / n
    w = fbm(n, 3, 4, seed) - 0.5; w2 = fbm(n, 8, 3, seed + 1) - 0.5
    s = np.sin(2 * math.pi * (xx * 7 + w * 1.6 + yy * 0.6)) + w2 * 1.2
    stripe = np.clip((s - 0.55) * 4, 0, 1) * (fbm(n, 5, 2, seed + 2) > 0.3)
    base = lerp(np.array([215, 120, 30]) / 255, np.array([240, 200, 140]) / 255, np.clip(fbm(n, 4, 3, seed + 3) - 0.4, 0, 1))
    c = lerp(base, np.array([25, 18, 12]) / 255, stripe)
    return save(name, c * (0.88 + 0.2 * fbm(n, 40, 2, seed + 4)[..., None]))

def sheets(name, rgb=(222, 205, 178), n=256, seed=151):
    yy, xx = np.mgrid[0:n, 0:n] / n
    folds = np.sin((xx * 3 + fbm(n, 2, 3, seed) * 2) * math.pi * 2) * 0.5 + 0.5
    v = folds * 0.4 + fbm(n, 6, 4, seed + 1) * 0.6
    return save(name, col(rgb, v, 0.1))

def cardboard(name, rgb=(178, 136, 88), n=256, seed=161):
    yy, xx = np.mgrid[0:n, 0:n] / n
    flute = (np.sin(xx * 2 * math.pi * 40) * 0.5 + 0.5) * 0.08
    v = fbm(n, 6, 5, seed) * 0.8 + flute
    c = col(rgb, v, 0.12); r = np.random.default_rng(seed); c[r.random((n, n)) < 0.01] *= 0.75
    return save(name, c)

def siding(name, rgb=(140, 145, 148), n=256, boards=10, seed=171):
    yy, xx = np.mgrid[0:n, 0:n]
    h = n // boards; t = (yy % h) / h
    shade = 0.8 + 0.25 * t          # lap shadow at top of each board
    v = fbm(n, 8, 3, seed)
    c = col(rgb, v, 0.06) * shade[..., None]
    c[(yy % h) < 2] *= 0.55
    return save(name, c + grain(n, 0.025, seed)[..., None])

def shingles(name, rgb=(62, 60, 60), n=256, rows=8, seed=181):
    r = np.random.default_rng(seed); a = np.zeros((n, n, 3), np.float32); h = n // rows; w = n // 8
    gr = r.random((n, n)) * 0.5 + fbm(n, 20, 2, seed) * 0.5
    for i in range(rows):
        off = (w // 2) * (i % 2)
        for j in range(-1, 9):
            tone = r.uniform(0.75, 1.2)
            x0 = j * w + off
            sl = (slice(i * h, (i + 1) * h), slice(max(0, x0), max(0, min(n, x0 + w - 2))))
            if sl[1].start < sl[1].stop: a[sl] = np.array(rgb) / 255 * tone
    a *= (0.75 + 0.4 * gr[..., None])
    yy = np.mgrid[0:n, 0:n][0]; a[(yy % h) > h - 3] *= 0.45
    return save(name, a)

def grass(name, n=256, seed=191):
    r = np.random.default_rng(seed)
    g = r.random((n, n)).astype(np.float32)
    g = np.asarray(Image.fromarray(g).resize((n, n * 2), Image.BILINEAR))[:n]
    patches = fbm(n, 4, 4, seed)
    c = lerp(np.array([70, 105, 40]) / 255, np.array([120, 140, 60]) / 255, patches)
    return save(name, c * (0.6 + 0.6 * g[..., None]))

def leaves(name, rgb=(55, 90, 38), n=256, seed=201, density=900):
    r = np.random.default_rng(seed)
    im = Image.fromarray((col(rgb, fbm(n, 4, 3, seed), 0.3) * 0.6 * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for _ in range(density):
        x, y = r.random(2) * n; s = r.uniform(3, 7); t = r.uniform(0.6, 1.4)
        cc = tuple(int(min(255, c * t)) for c in rgb)
        for dx in (-n, 0, n):
            for dy in (-n, 0, n):
                d.ellipse([x + dx - s, y + dy - s * 0.6, x + dx + s, y + dy + s * 0.6], fill=cc)
    return save(name, np.asarray(im).astype(np.float32) / 255)

def bark(name, rgb=(85, 65, 48), n=128, seed=211):
    r = np.random.default_rng(seed)
    g = np.asarray(Image.fromarray(r.random((n // 6, n)).astype(np.float32)).resize((n, n), Image.BICUBIC))
    return save(name, col(rgb, 0.6 * g + 0.4 * fbm(n, 8, 3, seed), 0.35))

def asphalt(name, n=256, seed=221):
    r = np.random.default_rng(seed)
    v = r.random((n, n)) * 0.6 + fbm(n, 6, 4, seed) * 0.4
    return save(name, col((70, 70, 72), v, 0.25))

def sidewalk(name, n=256, seed=231):
    v = fbm(n, 6, 5, seed)
    c = col((168, 165, 158), v, 0.1)
    c[:2] *= 0.5; c[:, :2] *= 0.5   # slab joints (1 tile = 1.5 m slab)
    return save(name, c + grain(n, 0.04, seed)[..., None])

def bill(name, n=256):
    """generic banknote (no real currency design): green-grey paper, border, portrait oval, numerals."""
    w, h = n, n // 2 + n // 32
    base = col((196, 206, 180), fbm(h, 6, 4, 3, aspect=w / h), 0.08)
    im = Image.fromarray((np.clip(base, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    g = (70, 100, 70)
    d.rectangle([4, 4, w - 5, h - 5], outline=g, width=3)
    d.rectangle([10, 10, w - 11, h - 11], outline=(110, 140, 105), width=1)
    d.ellipse([w * 0.38, h * 0.18, w * 0.62, h * 0.82], fill=(150, 170, 140), outline=g, width=2)
    d.ellipse([w * 0.45, h * 0.28, w * 0.55, h * 0.5], fill=(95, 120, 90))
    d.pieslice([w * 0.42, h * 0.48, w * 0.58, h * 0.95], 180, 360, fill=(95, 120, 90))
    try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', h // 4)
    except Exception: f = None
    for x, y in ((16, 14), (w - 50, h - 48)): d.text((x, y), '100', fill=g, font=f)
    for i in range(6): d.line([w * 0.08, h * (0.55 + i * 0.06), w * 0.3, h * (0.55 + i * 0.06)], fill=(120, 145, 115))
    im = im.filter(ImageFilter.GaussianBlur(0.4))
    return save(name, np.asarray(im).astype(np.float32) / 255)

def paper(name, n=256, lined=True):
    c = col((238, 236, 228), fbm(n, 4, 3, 5), 0.03)
    if lined:
        for y in range(28, n, 14): c[y] = (0.62, 0.72, 0.85)
        c[:, 30] = (0.85, 0.5, 0.5)
        # pencil scribbles
        r = np.random.default_rng(4)
        for y in range(42, n - 30, 14):
            L = r.integers(80, 210); xs = np.arange(36, 36 + L)
            ys = (y - 3 + np.sin(xs * 0.9) * 2).astype(int)
            c[ys, xs] = (0.3, 0.3, 0.35)
    return save(name, c)

def leather(name, rgb=(120, 52, 38), n=256, seed=241):
    r = np.random.default_rng(seed)
    v = fbm(n, 16, 3, seed) * 0.6 + r.random((n, n)) * 0.4
    return save(name, col(rgb, v, 0.18))

def phone_screen(name, w=128, h=256):
    yy, xx = np.mgrid[0:h, 0:w] / np.array([h, w])[:, None, None] if False else (np.mgrid[0:h, 0:w][0] / h, np.mgrid[0:h, 0:w][1] / w)
    c = lerp(np.array([40, 60, 140]) / 255, np.array([200, 90, 120]) / 255, yy)
    im = Image.fromarray((c * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
    d.text((w // 2, 60), '9:41', fill=(255, 255, 255), font=f, anchor='mm')
    d.rounded_rectangle([12, 120, w - 12, 150], 6, fill=(235, 235, 240))
    return save(name, np.asarray(im).astype(np.float32) / 255)

def litter(name, n=128, seed=251):
    r = np.random.default_rng(seed)
    v = r.random((n, n)) * 0.7 + fbm(n, 10, 2, seed) * 0.3
    return save(name, col((175, 168, 155), v, 0.3))

def kibble(name, n=128, seed=261):
    r = np.random.default_rng(seed)
    im = Image.fromarray((np.ones((n, n, 3)) * np.array([70, 40, 20])).astype(np.uint8)); d = ImageDraw.Draw(im)
    for _ in range(260):
        x, y = r.random(2) * n; s = r.uniform(3, 6); t = r.uniform(0.7, 1.3)
        d.ellipse([x - s, y - s, x + s, y + s], fill=tuple(int(min(255, c * t)) for c in (150, 95, 50)))
    return save(name, np.asarray(im).astype(np.float32) / 255)

def sky(name, w=256, h=512):
    yy = np.mgrid[0:h, 0:w][0] / h
    c = lerp(np.array([110, 150, 205]) / 255, np.array([205, 220, 232]) / 255, yy)
    cl = np.clip((fbm(h, 4, 5, 9, aspect=w / h) - 0.55) * 3, 0, 1) * np.clip(yy * 1.5, 0, 1) * 0.7
    c = lerp(c, np.ones(3) * 0.95, cl)
    return save(name, c)

def window_glass(name, n=128):
    yy, xx = np.mgrid[0:n, 0:n] / n
    c = lerp(np.array([40, 48, 55]) / 255, np.array([110, 125, 135]) / 255, np.clip(yy * 0.8 + fbm(n, 3, 3, 4) * 0.3, 0, 1))
    return save(name, c)

def curtain(name, rgb=(196, 186, 165), n=256, seed=271):
    xx = np.mgrid[0:n, 0:n][1] / n
    pleat = np.sin(xx * 2 * math.pi * 8) * 0.5 + 0.5
    return save(name, col(rgb, 0.55 * pleat + 0.45 * fbm(n, 8, 3, seed), 0.15))

def plastic(name, rgb, n=128, seed=281):
    return save(name, col(rgb, fbm(n, 6, 3, seed), 0.06) + grain(n, 0.02, seed)[..., None])

if __name__ == '__main__':
    fur('fur_tabby', (124, 108, 88), (52, 42, 32), (170, 154, 130), 0.6, seed=1, freq=13)
    fur('fur_tabby_light', (190, 176, 152), (120, 105, 85), (225, 215, 196), 0.25, seed=2)
    fur('fur_orange', (196, 112, 50), (150, 70, 28), (228, 160, 95), 0.5, seed=3, freq=12)
    fur('fur_orange_light', (232, 185, 130), (205, 140, 80), (245, 215, 175), 0.2, seed=4)
    plastic('cat_nose', (190, 120, 115), seed=5)
    eye('eye_cat_green', (120, 135, 60)); eye('eye_cat_amber', (175, 135, 50))
    skin('skin_light', (226, 180, 150), seed=11); skin('skin_fair', (236, 196, 170), seed=12)
    face('face_woman', (226, 180, 150), lip=(176, 100, 95), brow=(55, 38, 28), iris=(70, 50, 35))
    face('face_man', (236, 196, 170), lip=(185, 120, 110), brow=(130, 60, 30), iris=(80, 100, 90), male=True, seed=22)
    hair('hair_darkbrown', (58, 40, 28), seed=31); hair('hair_redbrown', (125, 58, 30), seed=32)
    fabric('fabric_black', (34, 33, 35), seed=41, spread=0.18); fabric('fabric_charcoal', (52, 54, 58), seed=42)
    fabric('leggings_beige', (196, 170, 140), seed=43, folds=0.25); fabric('socks_black', (26, 26, 28), seed=44)
    fabric('socks_grey', (130, 128, 125), seed=45); denim('pants_dark', (42, 44, 52)); fabric('shorts_navy', (40, 48, 70), seed=46)
    wood_planks('floor_wood_light', (196, 152, 106), seed=61); wood_planks('floor_wood_dark', (78, 56, 42), seed=62, gap=(0.08, 0.06, 0.05))
    concrete('floor_grey', (128, 128, 126), seed=81); carpet('carpet_beige', (176, 162, 140)); carpet('rug_grey', (110, 108, 110), seed=92)
    stucco('stucco_purple', (122, 92, 140)); stucco('wall_beige', (212, 196, 168), seed=102); paint('paint_white', (232, 230, 224))
    wood('wood_door', (150, 100, 58), seed=71, ring=6); wood('wood_dark', (92, 58, 36), seed=72); wood('wood_table', (130, 88, 55), seed=73)
    wood('wood_cabinet', (176, 140, 98), seed=74, ring=5)
    brick('brick', (150, 72, 52)); granite('granite', (110, 104, 98))
    tiger('tiger_print'); sheets('sheets_beige'); fabric('pillow_white', (232, 228, 218), seed=47, folds=0.12, spread=0.06)
    fabric('couch_grey', (118, 118, 120), seed=48, spread=0.14); curtain('curtain_cream'); window_glass('glass_dark'); sky('sky')
    cardboard('cardboard'); cardboard('cardboard_inner', (160, 125, 85), seed=162); plastic('tape_brown', (180, 140, 90))
    plastic('ceramic_white', (230, 228, 222)); plastic('plastic_blue', (70, 110, 170)); plastic('plastic_grey', (150, 150, 152)); kibble('kibble')
    leather('notebook_cover', (122, 54, 36)); paper('paper_lined'); paper('paper_plain', lined=False); bill('bill')
    plastic('phone_body', (30, 30, 34)); phone_screen('phone_screen'); fabric('lamp_shade', (226, 214, 190), seed=49, spread=0.06)
    plastic('metal_brass', (170, 140, 80)); fabric('felt_grey', (140, 135, 130), seed=50); plastic('feather_pink', (225, 120, 150))
    litter('litter'); plastic('plastic_teal', (80, 140, 140)); plastic('plastic_red', (180, 50, 45))
    siding('siding_grey'); shingles('shingles_dark'); grass('grass'); leaves('leaves_tree'); leaves('leaves_bush', (60, 95, 45), seed=202, density=1200)
    bark('bark'); asphalt('asphalt'); sidewalk('sidewalk'); concrete('concrete_step', (160, 158, 152), seed=82); paint('trim_white', (225, 225, 220), seed=112)
    paint('door_red', (120, 40, 35), seed=113); paint('garage_white', (210, 208, 202), seed=114); concrete('mulch', (70, 50, 35), seed=83, spread=0.4, specks=1.5)
    paint('mailbox_black', (30, 30, 32), seed=115); wood('fence_wood', (150, 120, 90), seed=75, ring=4)
    print(len(os.listdir(OUT)), 'textures')
