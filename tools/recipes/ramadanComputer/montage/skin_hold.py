"""The room keeps the whole strength of the look, his skin goes part of the way back to the hue the phone recorded.   python skin_hold.py <look .cube> <out .cube> [amount 0..1, default .5]
amount 0 = the look as it is (skin 10 degrees redder than the phone), 1 = calm skin. Aly 2026-12-27, looking at both on his own frames: «بين الاتنين دول» = .5 = the colour of the Ramadan series."""
import sys, os, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from shot import read_cube, write_cube, grid
A, OUT = sys.argv[1:3]; amount = float(sys.argv[3]) if len(sys.argv) > 3 else .5; C = read_cube(A); n = len(C); X = grid(n)
lab = lambda z: cv2.cvtColor(np.clip(z, 0, 1).reshape(1, -1, 3).astype(np.float32), cv2.COLOR_RGB2Lab)[0]; back = lambda z: cv2.cvtColor(z[None].astype(np.float32), cv2.COLOR_Lab2RGB)[0]
i, o = lab(X), lab(C); hue = lambda q: np.degrees(np.arctan2(q[:, 2], q[:, 1])); ch = lambda q: np.hypot(q[:, 1], q[:, 2]); st = lambda v, a, b: np.clip((v - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((v - a) / (b - a), 0, 1))
h, c = hue(i), ch(i); w = st(h, 18, 36) * (1 - st(h, 68, 88)) * st(c, 6, 13) * (1 - st(c, 34, 50)) * st(i[:, 0], 12, 28)      # how much a colour is his skin
ho, co = hue(o), ch(o); d = (h - ho + 180) % 360 - 180; H = np.radians(ho + d * .85 * w); K = co * (1 - w) + np.minimum(co, c * 1.22) * w; calm = np.clip(back(np.stack([o[:, 0], K * np.cos(H), K * np.sin(H)], 1)), 0, 1).reshape(C.shape)
write_cube(OUT, C * (1 - amount) + calm * amount); print('ok', n, 'amount', amount)
