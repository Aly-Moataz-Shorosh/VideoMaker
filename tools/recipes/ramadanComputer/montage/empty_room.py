"""The room without him, from his own shot: the median of the frames where his mask leaves a pixel free; what is never free is filled along the row and softened.
python empty_room.py <cut folder of cut_out.py: bg_NNNN.jpg> <mask .npz, 60 fps> <out .jpg>      then: clean_cut.py"""
import sys, glob, numpy as np, cv2; sys.path.insert(0, 'tools'); from body_on_timeline import masks
D, z, OUT = sys.argv[1:4]; m, x0 = masks(z); N = len(glob.glob(D + '/bg_*.jpg')); I, M = [], []
for k in range(0, N, 7):
    I.append(cv2.imread(f'{D}/bg_{k:04d}.jpg')); a = np.zeros((1080, 1920), np.uint8); a[:, x0:x0 + m.shape[2]] = m[min(k * 2, len(m) - 1)]; M.append(cv2.dilate((a > 12).astype(np.uint8), np.ones((31, 31))))
I = np.stack(I); M = np.stack(M).astype(bool); o = np.zeros((1080, 1920, 3), np.uint8); print('never free %', round(M.all(0).mean() * 100, 2))
for y in range(0, 1080, 60): o[y:y + 60] = np.ma.median(np.ma.masked_array(I[:, y:y + 60], np.repeat(M[:, y:y + 60, :, None], 3, 3)), axis=0).filled(0).astype(np.uint8)
h = cv2.dilate(M.all(0).astype(np.uint8), np.ones((9, 9))); o = o.astype(np.float32); f = o.copy()
for y in range(1080):
    x = np.where(h[y] > 0)[0]
    if len(x) == 0: continue
    a, b = x[0], x[-1]; k = np.linspace(0, 1, b - a + 1)[:, None]; f[y, a:b + 1] = o[y, max(0, a - 14):a].mean(0) * (1 - k) + o[y, b + 1:b + 15].mean(0) * k
g = cv2.GaussianBlur(f, (0, 0), 7); w = cv2.GaussianBlur(h.astype(np.float32), (0, 0), 4)[:, :, None]; f = f * (1 - w) + g * w + np.random.default_rng(1).normal(0, 2.2, f.shape) * w
cv2.imwrite(OUT, np.clip(f, 0, 255).astype(np.uint8), [1, 93]); print('ok', OUT)
