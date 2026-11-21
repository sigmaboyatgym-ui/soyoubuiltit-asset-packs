import numpy as np
from PIL import Image, ImageFilter, ImageDraw
out = '/workspace/assets_lowpoly/fx_props/textures/'
rng = np.random.default_rng(3)
def noise(n, octaves=5):
    acc = np.zeros((n, n)); amp = 1; tot = 0
    for o in range(octaves):
        s = 2 ** (o + 2)
        g = rng.random((s, s))
        im = Image.fromarray((g * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC)
        acc += np.asarray(im) / 255 * amp; tot += amp; amp *= 0.5
    return acc / tot
N = 512
y, x = np.mgrid[0:N, 0:N] / N - 0.5
r = np.sqrt(x ** 2 + y ** 2)
def save(rgb, a, name):
    img = np.dstack([rgb[..., 0], rgb[..., 1], rgb[..., 2], a])
    Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8), 'RGBA').save(out + name)
nz = noise(N)
blob = np.clip(1 - r / 0.45, 0, 1) ** 1.2
a = np.clip((blob * (0.55 + nz * 0.9)) - 0.15, 0, 1) ** 1.1
# posterize slightly for stylized look
a = np.round(a * 5) / 5
shade = 0.75 + 0.25 * (0.5 - y)  # lighter top
save(np.dstack([shade] * 3), a * 0.9, 'smoke_light.png')
save(np.dstack([shade * 0.25, shade * 0.24, shade * 0.23]), a * 0.95, 'smoke_dark.png')
# dust specks
d = np.zeros((N, N)); im = Image.fromarray(d.astype(np.uint8)); dr = ImageDraw.Draw(im)
for i in range(140):
    cx, cy = rng.integers(0, N, 2); s = rng.integers(1, 5); v = int(rng.integers(120, 255))
    dr.ellipse((cx - s, cy - s, cx + s, cy + s), fill=v)
im = im.filter(ImageFilter.GaussianBlur(1.2))
a = np.asarray(im) / 255
save(np.dstack([np.ones((N, N)), np.ones((N, N)) * 0.9, np.ones((N, N)) * 0.75]), a, 'dust_specks.png')
# fire card (flame shape)
fx = x * 2.2; fy = (y + 0.5)  # 0 top .. 1 bottom
w = 0.42 * np.clip(fy, 0, 1) ** 0.7 * np.sqrt(np.clip((1 - fy) / 0.3, 0, 1))
nz2 = noise(N, 4)
flame = np.clip(1 - np.abs(fx + (nz2 - 0.5) * 0.35 * (1 - fy)) / (w + 1e-3), 0, 1) * (fy > 0.06)
flame = np.clip(flame * 1.6 - 0.2, 0, 1)
t = np.clip(flame * (0.4 + fy * 0.8), 0, 1)
t = np.round(t * 4) / 4
rgb = np.dstack([np.ones_like(t), 0.25 + 0.7 * t, 0.05 + 0.5 * t ** 3])
save(rgb, np.clip(flame * 1.3, 0, 1), 'fire_card.png')
# spark streak
s = np.exp(-(x / 0.012) ** 2) * np.clip(1 - np.abs(y) / 0.5, 0, 1) ** 0.6
save(np.dstack([np.ones_like(s), 0.75 + 0 * s, 0.3 + 0 * s]), s, 'spark_streak.png')
# rain sheet (vertical streaks), 512x1024
H = 1024; im = Image.new('L', (N, H), 0); dr = ImageDraw.Draw(im)
for i in range(260):
    cx = int(rng.integers(0, N)); cy = int(rng.integers(-60, H)); L = int(rng.integers(30, 90)); v = int(rng.integers(70, 200))
    dr.line((cx, cy, cx - L * 0.08, cy + L), fill=v, width=int(rng.integers(1, 3)))
a = np.asarray(im.filter(ImageFilter.GaussianBlur(0.6))) / 255
img = np.dstack([np.full((H, N), 0.8), np.full((H, N), 0.88), np.full((H, N), 1.0), a])
Image.fromarray((img * 255).astype(np.uint8), 'RGBA').save(out + 'rain_sheet.png')
print('ok')
