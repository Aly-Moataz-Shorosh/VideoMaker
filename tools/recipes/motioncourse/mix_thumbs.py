"""Mix two Higgsfield thumbnail versions locally, no credits (Aly 2026-12-05 closing video: «مكس بين الاتنين: عجبني دي و الابتسامة»):
HIM (left) from art A + the RIGHT side from art B. Same layout draft -> same places, so a polygon seam with a soft edge works.
- A is shifted left (--shift px, 1280 scale) so his hand does not touch B's panel (overlap law).
- the seam must hold HIS WHOLE ARM from A, else B's arm shows as a ghost arm in the soft edge.
- whatever of A's graphics come along beside his arm (bee, gold swirl) is replaced by a smooth fill of the dark blurred background
  (blur of the dark pixels only + light grain); cv2.inpaint left blotches.
- the series strip band (y >= 596) always comes from B.
Check: zoom on the seam (no ghost arm, no blotch) before sending.
Usage: python -X utf8 mix_thumbs.py <A.png> <B.png> <out.png> [--shift 55] [--clean x0,x1,y0,y1] [--seam "x,y x,y ..."]"""
import argparse
import cv2
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

p = argparse.ArgumentParser()
p.add_argument('a'); p.add_argument('b'); p.add_argument('out')
p.add_argument('--shift', type=int, default=55)
p.add_argument('--clean', default='412,530,240,470')                       # box beside his arm to clean (1280 scale)
p.add_argument('--seam', default='0,0 415,0 415,250 505,290 505,598 0,598')  # polygon taken from A (1280 scale)
o = p.parse_args()
a = Image.open(o.a).convert('RGB'); b = Image.open(o.b).convert('RGB'); S = a.size[0] / 1280
a2 = Image.new('RGB', a.size); a2.paste(a, (-int(o.shift * S), 0))
A = np.array(a2).astype(np.float32)
x0, x1, y0, y1 = [int(float(v) * S) for v in o.clean.split(',')]
box = A[y0:y1, x0:x1].astype(np.uint8); lum = box.max(axis=2).astype(int)
hsv = cv2.cvtColor(box, cv2.COLOR_RGB2HSV)
skin = (hsv[:, :, 0] < 25) & (hsv[:, :, 1] > 50) & (hsv[:, :, 1] < 170) & (lum > 90)
mk = np.zeros(A.shape[:2], np.uint8); mk[y0:y1, x0:x1] = ((lum > 75) & ~skin).astype(np.uint8) * 255
mk = cv2.dilate(mk, np.ones((15, 15), np.uint8))
w = (mk == 0).astype(np.float32) * (A.max(axis=2) < 70).astype(np.float32)   # only dark background feeds the fill
fill = cv2.GaussianBlur(A * w[..., None], (0, 0), 45) / np.maximum(cv2.GaussianBlur(w, (0, 0), 45)[..., None], 1e-3)
soft = cv2.GaussianBlur(mk.astype(np.float32) / 255, (0, 0), 4)[..., None]
A = A * (1 - soft) + fill * soft + np.random.normal(0, 2.2, A.shape) * soft
a2 = Image.fromarray(np.clip(A, 0, 255).astype(np.uint8))
m = Image.new('L', a.size, 0)
ImageDraw.Draw(m).polygon([tuple(int(float(v) * S) for v in pt.split(',')) for pt in o.seam.split()], fill=255)
m = m.filter(ImageFilter.GaussianBlur(int(6 * S)))
band = Image.new('L', a.size, 0); ImageDraw.Draw(band).rectangle([0, int(596 * S), a.size[0], a.size[1]], fill=255)
out = Image.composite(a2, b, ImageChops.subtract(m, band)); out.save(o.out)
out.resize((1280, 720), Image.LANCZOS).convert('RGB').save(o.out.rsplit('.', 1)[0] + '_1280.jpg', quality=92)
print('mix', o.out)
