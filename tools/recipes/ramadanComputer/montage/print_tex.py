"""Print / film materials measured on the VIDEOS of Aly's references (COYOTE VS ACME, The Suspects, John Lewis), 2026-12-27.
python print_tex.py <motion-library/public_ram> -> print/: wall_red.jpg, wall_black.jpg, paper_old.jpg, speck0-2.png (stone-litho specks), worn0-2.png (missing ink mask), film0-3.png (scratches + dust), brush0-3.png (dry brush, alpha)"""
import sys, os, numpy as np, cv2
P = sys.argv[1]; O = P + '/print/'; os.makedirs(O, exist_ok=True); W, H = 2200, 1240; g = np.random.default_rng(7)
N = lambda h=H, w=W: g.standard_normal((h, w)).astype(np.float32); B = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
def low(s, h=H, w=W): k = max(1, int(s / 3)); a = B(N(h // k + 2, w // k + 2), s / k); a = cv2.resize(a, (w, h), interpolation=2); return (a - a.mean()) / a.std()
def rgb(c): return np.float32([int(c[5:7], 16), int(c[3:5], 16), int(c[1:3], 16)])
def specks(t=1.15, m=.75):      # worm-like dots: band-passed noise, thicker and thinner by area
    a = B(N(), 1.15) - B(N() * 0 + N(), 1e-3) * 0; a = a - B(a, 2.6); a /= a.std(); return np.clip((a - t + m * low(120) + .25 * low(30)) * 1.6, 0, 1)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); vig = np.clip(1 - .30 * (((xx / W - .5) / .62) ** 2 + ((yy / H - .5) / .62) ** 2) ** 1.25, .45, 1)
def sheets(n, amp):             # big pasted sheets, each a hair lighter or darker, soft seams
    a = np.zeros((H, W), np.float32)
    for _ in range(n): x, y, w, h = g.integers(-200, W), g.integers(-200, H), g.integers(260, 900), g.integers(200, 700); a[max(y, 0):y + h, max(x, 0):x + w] += g.uniform(-amp, amp)
    return B(a, 1.6)
def ghost(f, w, th):            # an old print under the ink
    a = cv2.imread(P + '/pics/' + f, 0); a = cv2.resize(a, (w, int(a.shape[0] * w / a.shape[1])), interpolation=3).astype(np.float32); return np.clip((B(a, 25) - a - th) / 40, 0, 1)
def wall(c, name, roll, sh, gh):
    k = 1 + roll * low(260) + roll * .6 * B(N(), 1) * 1.2 + sheets(26, sh) + roll * .55 * cv2.blur(low(14), (181, 1)) + roll * .4 * cv2.blur(low(14), (1, 141))
    for f, w, x, y, o in gh: q = ghost(f, w, 10); h2, w2 = min(q.shape[0], H - y), min(q.shape[1], W - x); k[y:y + h2, x:x + w2] -= o * q[:h2, :w2] * np.clip(.6 + .5 * low(70)[y:y + h2, x:x + w2], 0, 1)
    k *= vig; im = rgb(c)[None, None] * k[..., None]; return im
cv2.imwrite(O + 'wall_red.jpg', np.clip(wall('#AB2B1A', 'red', .030, .035, [('diff.jpg', 760, 1450, 640, .30), ('loomcards.jpg', 520, 40, 60, .26)]), 0, 255), [1, 94])
b = wall('#100A09', 'black', .10, .10, []); s = specks(1.75, .75); cv2.imwrite(O + 'wall_black.jpg', np.clip(b + s[..., None] * rgb('#4A3E3D') * vig[..., None], 0, 255), [1, 94])
for i in range(3):
    s = specks(1.0, .85); cv2.imwrite(O + f'speck{i}.png', np.dstack([np.full((H, W, 3), rgb('#8C7B7A'), np.uint8), (s * 235).astype(np.uint8)]))
    a = B(N(), 1.5); a /= a.std(); hole = np.clip((a - 2.0 + .7 * low(60)) * 1.5, 0, 1); cv2.imwrite(O + f'worn{i}.png', np.dstack([np.full((H, W, 3), 255, np.uint8), ((1 - .85 * hole) * 255).astype(np.uint8)]))
# folded old paper, cool grey
k = 1 + .022 * low(300) + .012 * low(40) + .016 * B(N(), .8) + sheets(9, .015); dirt = np.clip(low(90) - 1.3, 0, 1) * .07 + np.clip((B(N(), 1.4) * 4.6 - 3.35), 0, 1) * .5
for x in (int(W * .27), int(W * .74)): d = xx - x - 5 * low(200, H, 1)[:, :1]; k += .055 * np.exp(-(d - 5) ** 2 / 30) - .10 * np.exp(-(d + 4) ** 2 / 18) + .035 * np.tanh(d / 90) * np.exp(-(d / 260) ** 2)
for y in (int(H * .47),): d = yy - y - 5 * low(200, 1, W)[:1]; k += .055 * np.exp(-(d - 5) ** 2 / 30) - .10 * np.exp(-(d + 4) ** 2 / 18) + .035 * np.tanh(d / 90) * np.exp(-(d / 260) ** 2)
cv2.imwrite(O + 'paper_old.jpg', np.clip(rgb('#CFD0CC')[None, None] * ((k - dirt) * (vig ** 1.15))[..., None], 0, 255), [1, 94])
for i in range(4):              # film: vertical scratches, hairs, dust
    a = np.zeros((1080, 1920), np.float32)
    for _ in range(g.integers(2, 6)): x = g.uniform(0, 1920); y0, y1 = sorted(g.uniform(-200, 1280, 2)); cv2.line(a, (int(x), int(y0)), (int(x + g.uniform(-14, 14)), int(y1)), float(g.uniform(.15, .55)), 1, cv2.LINE_AA)
    for _ in range(g.integers(14, 30)): cv2.circle(a, (int(g.uniform(0, 1920)), int(g.uniform(0, 1080))), int(g.integers(1, 4)), float(g.uniform(.3, .9)), -1, cv2.LINE_AA)
    for _ in range(3): p = np.cumsum(np.vstack([[g.uniform(0, 1920), g.uniform(0, 1080)], g.normal(0, 9, (16, 2)) + g.normal(0, 5, 2)]), 0).astype(np.int32); cv2.polylines(a, [p], False, float(g.uniform(.3, .6)), 1, cv2.LINE_AA)
    cv2.imwrite(O + f'film{i}.png', np.dstack([np.full((1080, 1920, 3), 240, np.uint8), (np.clip(B(a, .6), 0, 1) * 255).astype(np.uint8)]))
for i in range(4):              # dry brush, 1400 x 260, left to right, bristles run dry
    h, w = 260, 1400; y, x = np.mgrid[0:h, 0:w].astype(np.float32); u = x / w; mid = h / 2 + 16 * np.sin(u * 4 + i) + 8 * np.sin(u * 11 + 2 * i); e = np.abs(y - mid) / (h * (.36 + .05 * np.sin(u * 7 + i)))
    br = cv2.blur(g.standard_normal((h, 1)).astype(np.float32) @ np.ones((1, w), np.float32) + 1.1 * cv2.blur(g.standard_normal((h, w)).astype(np.float32), (171, 1)) * 13, (1, 3)); br /= br.std()
    a = np.clip((1.25 - e * 1.25 - np.clip(u - .35, 0, 1) * 1.25 - np.clip(.05 - u, 0, 1) * 16 + .42 * br - .12 * np.abs(g.standard_normal((h, w)))) * 2.6, 0, 1); a *= np.clip((w - x) / 40, 0, 1) * np.clip(x / 8, 0, 1)
    cv2.imwrite(O + f'brush{i}.png', np.dstack([np.full((h, w, 3), 255, np.uint8), (B(a.astype(np.float32), .7) * 255).astype(np.uint8)]))
print(len(os.listdir(O)), 'files')
