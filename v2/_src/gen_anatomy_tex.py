"""Crunchy PS1 textures for the realistic anatomy pack. Writes v4_*.png under textures/."""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
import numpy as np

TEX = '/workspace/assets_v2/textures'
os.makedirs(TEX, exist_ok=True)
FONT = '/usr/share/fonts/truetype/sand-box/google/Archivo Black/ArchivoBlack-Regular.ttf'

def _noise(h, w, rng, octaves=4):
    acc = np.zeros((h, w), np.float32)
    for o in range(octaves):
        s = 8 * (2 ** o)
        yy, xx = np.mgrid[0:h, 0:w]
        # value noise via random grid
        gw, gh = max(4, w // s), max(4, h // s)
        grid = rng.rand(gh + 2, gw + 2).astype(np.float32)
        # bilinear sample
        fx = (xx / w) * gw
        fy = (yy / h) * gh
        x0 = np.floor(fx).astype(int); y0 = np.floor(fy).astype(int)
        tx, ty = fx - x0, fy - y0
        g00 = grid[y0, x0]; g10 = grid[y0, x0 + 1]
        g01 = grid[y0 + 1, x0]; g11 = grid[y0 + 1, x0 + 1]
        n = (g00 * (1 - tx) + g10 * tx) * (1 - ty) + (g01 * (1 - tx) + g11 * tx) * ty
        acc += n / (2 ** o)
    acc -= acc.min(); acc /= (acc.max() + 1e-8)
    return acc

def _save(name, arr):
    """arr HxWx3 or HxWx4 float 0-1."""
    a = np.clip(arr, 0, 1)
    if a.shape[-1] == 3:
        im = Image.fromarray((a * 255).astype(np.uint8), 'RGB')
    else:
        im = Image.fromarray((a * 255).astype(np.uint8), 'RGBA')
    # crunch: down-up
    im = im.resize((im.width // 2, im.height // 2), Image.BILINEAR).resize(im.size, Image.NEAREST)
    path = os.path.join(TEX, name)
    im.save(path)
    print('wrote', path, im.size)
    return path

def bone(name='v4_bone.png', dark=False, size=128):
    rng = np.random.RandomState(3 if dark else 1)
    n = _noise(size, size, rng, 5)
    pores = _noise(size, size, np.random.RandomState(9 if dark else 7), 3)
    if dark:
        c0 = np.array([0.28, 0.22, 0.16])
        c1 = np.array([0.42, 0.34, 0.26])
    else:
        c0 = np.array([0.62, 0.54, 0.42])  # darker ivory, not near-white
        c1 = np.array([0.78, 0.70, 0.55])
    rgb = c0[None, None, :] * (1 - n[..., None]) + c1[None, None, :] * n[..., None]
    # pores / pits
    mask = pores > 0.72
    rgb[mask] *= 0.72
    # a few cracks
    yy, xx = np.mgrid[0:size, 0:size]
    for i, seed in enumerate((11, 22, 33)):
        rr = np.random.RandomState(seed + (10 if dark else 0))
        ang = rr.uniform(0, math.pi)
        cx, cy = rr.uniform(0.2, 0.8) * size, rr.uniform(0.2, 0.8) * size
        d = abs((xx - cx) * math.sin(ang) - (yy - cy) * math.cos(ang))
        along = abs((xx - cx) * math.cos(ang) + (yy - cy) * math.sin(ang))
        crack = (d < 0.8) & (along < size * 0.35)
        rgb[crack] *= 0.55
    # mild blotches
    rgb *= 0.92 + 0.12 * pores[..., None]
    _save(name, rgb)

def brain(name='v4_brain.png', size=256, cerebellum=False):
    rng = np.random.RandomState(4 if cerebellum else 2)
    n = _noise(size, size, rng, 5)
    yy, xx = np.mgrid[0:size, 0:size]
    # irregular fold bands (warped, not regular zigzags)
    warp = (_noise(size, size, np.random.RandomState(5), 3) - 0.5) * 18
    if cerebellum:
        # tighter horizontal folds
        bands = np.sin((yy + warp * 0.6) / size * math.pi * 22)
    else:
        bands = np.sin(((yy * 0.85 + xx * 0.25) + warp) / size * math.pi * 10)
        bands += 0.45 * np.sin(((yy * 0.2 - xx * 0.9) + warp * 0.7) / size * math.pi * 8)
    folds = 0.5 + 0.5 * np.tanh(bands * 1.4)
    folds = 0.35 + 0.65 * folds
    # pink / grey cortex
    if cerebellum:
        c_hi = np.array([0.72, 0.52, 0.55])
        c_lo = np.array([0.42, 0.30, 0.34])
    else:
        c_hi = np.array([0.78, 0.52, 0.56])  # pink
        c_lo = np.array([0.45, 0.38, 0.40])  # grey-mauve sulci
    rgb = c_lo[None, None, :] * (1 - folds[..., None]) + c_hi[None, None, :] * folds[..., None]
    rgb *= 0.88 + 0.18 * n[..., None]
    # small vessels
    v = _noise(size, size, np.random.RandomState(8), 2)
    rgb[v > 0.82] = rgb[v > 0.82] * 0.7 + np.array([0.45, 0.12, 0.14]) * 0.3
    _save(name, rgb)

def heart(name='v4_heart.png', size=256):
    rng = np.random.RandomState(6)
    n = _noise(size, size, rng, 4)
    yy, xx = np.mgrid[0:size, 0:size]
    warp = (_noise(size, size, np.random.RandomState(12), 2) - 0.5) * 10
    fibers = 0.5 + 0.5 * np.sin((yy * 1.6 + warp) / size * math.pi * 16)
    fibers = 0.4 + 0.6 * fibers
    c_hi = np.array([0.48, 0.10, 0.10])   # maroon highlight
    c_lo = np.array([0.22, 0.05, 0.06])   # dark muscle
    rgb = c_lo[None, None, :] * (1 - fibers[..., None]) + c_hi[None, None, :] * fibers[..., None]
    rgb *= 0.9 + 0.15 * n[..., None]
    # fat flecks
    fleck = _noise(size, size, np.random.RandomState(15), 3)
    rgb[fleck > 0.78] = rgb[fleck > 0.78] * 0.5 + np.array([0.45, 0.28, 0.16]) * 0.5
    _save(name, rgb)

def heart_fat(name='v4_heart_fat.png', size=128):
    rng = np.random.RandomState(16)
    n = _noise(size, size, rng, 4)
    c0 = np.array([0.55, 0.38, 0.22])
    c1 = np.array([0.72, 0.55, 0.36])
    rgb = c0 + (c1 - c0) * n[..., None]
    _save(name, rgb)

def xray(name='v4_xray_body.png', size=128):
    rng = np.random.RandomState(18)
    n = _noise(size, size, rng, 4)
    c0 = np.array([0.18, 0.32, 0.40])
    c1 = np.array([0.28, 0.42, 0.50])
    rgb = c0 + (c1 - c0) * n[..., None]
    _save(name, rgb)

def label(name='v4_amygdala_label.png'):
    W, H = 640, 160
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    font = ImageFont.truetype(FONT, 78)
    d.text((W // 2, H // 2), 'AMYGDALA', font=font, fill=(255, 228, 160, 255),
           anchor='mm', stroke_width=10, stroke_fill=(0, 0, 0, 255))
    path = os.path.join(TEX, name)
    im.save(path)
    print('wrote', path)
    return path

def main():
    bone('v4_bone.png', dark=False)
    bone('v4_bone_dark.png', dark=True)
    brain('v4_brain.png', cerebellum=False)
    brain('v4_cerebellum.png', cerebellum=True)
    heart()
    heart_fat()
    xray()
    label()
    print('ANATOMY_TEX_DONE')

if __name__ == '__main__':
    main()
