import sys, glob
from PIL import Image
fs = sorted(glob.glob(sys.argv[1] + '/*.png')); n = len(fs); c = 3 if n > 4 else 2; ims = [Image.open(f).convert('RGBA') for f in fs]; w, h = ims[0].size
s = Image.new('RGB', (c * (w + 6), -(-n // c) * (h + 6)), (60, 120, 60))
for i, m in enumerate(ims): s.paste(m, ((i % c) * (w + 6), (i // c) * (h + 6)), m)
s.save(sys.argv[2], quality=90)
