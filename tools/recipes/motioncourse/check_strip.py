"""Count the keyframe diamonds Higgsfield drew on the series timeline strip (Aly 2026-12-04: the strip + number are drawn by Higgsfield too).
Prints the diamond centres (x in 1280 px). Must be 25, with the big one (the episode) at its place; else regenerate the strip (2 credits).
Then paste ONLY the band y >= 600 (1280 scale) onto the approved art (face pixels untouched) — see review_thumb_notes.md row 17.
Usage: python -X utf8 check_strip.py <art.png>"""
import sys
import numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int); H, W, _ = a.shape
band = a[int(H * 640 / 720):int(H * 700 / 720)]
g = ((band[:, :, 0] > 180) & (band[:, :, 1] > 130) & (band[:, :, 2] < 110)).sum(axis=0)
runs, inr = [], False
for x, v in enumerate(g):
    if v > 12 and not inr: s, inr = x, True
    elif v <= 12 and inr: runs.append((s, x)); inr = False
xs = [round((s + e) / 2 / W * 1280) for s, e in runs]
print(len(xs), 'diamonds' + ('' if len(xs) == 25 else '  <-- NOT 25, redo'), xs)
