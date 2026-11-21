import sys, json
from PIL import Image
d = sys.argv[1]; out = sys.argv[2]; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 5
meta = json.load(open(d + '/tiles.json'))
ims = [Image.open(m['file']) for m in meta]; S = ims[0].size[0]
W = Image.new('RGB', (S * min(cols, len(ims)), S * ((len(ims) + cols - 1) // cols)), (225, 222, 215))
for i, im in enumerate(ims): W.paste(im, ((i % cols) * S, (i // cols) * S), im)
W.save(out)
