# Compose preview sheets with PIL:  python3 compose.py <pack> <title> [cols] [tilesdir] [out]
import sys, json, os
from PIL import Image, ImageDraw, ImageFont
ROOT = '/workspace/assets_realpoly'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def sheet(pack, title, cols=6, sub='_tiles', out=None, bgc=(24, 27, 38), tilec=(232, 228, 220)):
    meta = json.load(open(f'{ROOT}/{pack}/{sub}/tiles.json'))
    T = 300; L = 40; P = 14; H = 90
    n = len(meta); rows = (n + cols - 1) // cols
    W = P + cols * (T + P); Ht = H + rows * (T + L + P) + P
    im = Image.new('RGB', (W, Ht), bgc); dr = ImageDraw.Draw(im)
    dr.text((P + 4, 18), title, font=ImageFont.truetype(FB, 40), fill=(255, 200, 60))
    dr.text((W - P - 4, 30), f'{n} items', font=ImageFont.truetype(FR, 24), fill=(180, 185, 200), anchor='ra')
    fl = ImageFont.truetype(FB, 17)
    for i, m in enumerate(meta):
        r, c = divmod(i, cols); x = P + c * (T + P); y = H + r * (T + L + P)
        dr.rounded_rectangle((x, y, x + T, y + T + L), 14, fill=tilec)
        t = Image.open(m['file']).convert('RGBA').resize((T - 12, T - 12), Image.LANCZOS)
        im.paste(t, (x + 6, y + 6), t)
        lab = m['label']
        while fl.getlength(lab) > T - 10 and len(lab) > 4: lab = lab[:-2] + '…' if not lab.endswith('…') else lab[:-2] + '…'
        dr.text((x + T // 2, y + T + L // 2 - 2), lab, font=fl, fill=(30, 32, 44) if sum(tilec) > 300 else (235, 235, 245), anchor='mm')
    out = out or f'{ROOT}/{pack}/preview_{pack}.png'
    im.save(out, optimize=True); print(out, im.size)
if __name__ == '__main__':
    a = sys.argv
    sheet(a[1], a[2], int(a[3]) if len(a) > 3 else 6, a[4] if len(a) > 4 else '_tiles', a[5] if len(a) > 5 else None,
          tilec=(30, 33, 46) if (len(a) > 6 and a[6] == 'dark') else (232, 228, 220))
