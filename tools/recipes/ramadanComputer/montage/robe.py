"""The shepherd's clothes (S10): his own black shirt and trousers become undyed wool, folds and light from the real frame; hands, neck, head and face are never touched.
python robe.py <cut id> [first last]  : cut/<id>/me_NNNN.webp -> cut/<id>/cl_NNNN.webp"""
import cv2, sys, glob, os, numpy as np; from concurrent.futures import ProcessPoolExecutor as PE
D = 'motion-library/public_ram/cut/'; rng = np.random.default_rng(4); W, H = 1920, 1080
def weave():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); a = np.sin(x * 2 * np.pi / 5) * .5 + np.sin(y * 2 * np.pi / 6) * .5; n = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 2.2) * 2.6 + cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 14) * 12; return a * .035 + n * .045
TX = weave()
def parts(f):
    im = cv2.imread(f, -1); b, A = im[:, :, :3], im[:, :, 3].astype(np.float32) / 255; L = cv2.cvtColor(b, cv2.COLOR_BGR2GRAY).astype(np.float32); y = cv2.cvtColor(b, cv2.COLOR_BGR2YCrCb); solid = A > .5
    skin = ((y[:, :, 1] > 138) & (L > 62) & solid).astype(np.uint8); return b, A, L, solid, cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((5, 5)))
def meas(f):
    b, A, L, solid, skin = parts(f); w = solid.sum(1); ys = np.where(w > 40)[0]
    if len(ys) < 200: return [np.nan] * 4
    # the head: widest skin blob whose top is near the top of him; a raised hand is narrower and never over his forehead
    top = next((r for r in ys if (skin[r:r + 60].sum() > 1500)), ys[0]); c, lb, st, ce = cv2.connectedComponentsWithStats(skin); B = [i for i in range(1, c) if st[i][4] > 3000 and st[i][1] < top + 120]
    i = max(B, key=lambda i: st[i][4]) if B else 0; q = np.where(lb[st[i][1]:st[i][1] + 130] == i)[1] if B else np.where(solid)[1]; s = cv2.GaussianBlur(L, (0, 0), 1.6); m = solid & (skin == 0); m[:top + 230] = False
    return [st[i][1] - 34 if B else top, np.median(q), *np.percentile(s[m], (4, 97))]
def one(a):
    f, top, fx, lo, hi = a; b, A, L, solid, skin = parts(f)
    if solid.sum() < 9000 or not np.isfinite(top): cv2.imwrite(f.replace('me_', 'cl_'), np.zeros((H, W, 4), np.uint8)); return
    chin = top + 222; cloth = (solid & (cv2.dilate(skin, np.ones((5, 5))) == 0)).astype(np.uint8); cloth[:int(top + 150)] = 0
    yy, xx = np.mgrid[0:H, 0:W]; cloth[((xx - fx) / 88.) ** 2 + ((yy - (top + 112)) / 122.) ** 2 < 1] = 0; cloth = cv2.morphologyEx(cloth, cv2.MORPH_CLOSE, np.ones((5, 5)))
    m = cv2.GaussianBlur(cloth.astype(np.float32), (0, 0), 1.3) * A
    s = cv2.GaussianBlur(L, (0, 0), 1.6); s = np.clip((s - lo) / max(8, hi - lo), 0, 1); s = .40 + .62 * s ** .8
    e = cv2.GaussianBlur(cloth.astype(np.float32), (0, 0), 16); s *= .62 + .38 * np.clip((e - .45) / .5, 0, 1)      # round edges
    # one plain colour (Aly, S44: stripes and a belt slid on him when he turned); the weave moves with him
    col = np.ones((H, W, 3), np.float32) * np.array([118, 158, 184], np.float32); tx = np.roll(TX, (int(round(top)), int(round(fx))), (0, 1))
    out = np.clip(col * (s + tx)[..., None], 0, 255); cv2.imwrite(f.replace('me_', 'cl_'), np.dstack([out.astype(np.uint8), (m * 255).astype(np.uint8)]), [cv2.IMWRITE_WEBP_QUALITY, 90])
if __name__ == '__main__':
    F = sorted(glob.glob(D + sys.argv[1] + '/me_*.webp')); F = F[int(sys.argv[2]):int(sys.argv[3])] if len(sys.argv) > 3 else F
    with PE(6) as e:
        M = np.array(list(e.map(meas, F, chunksize=8)), float); from scipy.signal import medfilt; from scipy.ndimage import gaussian_filter1d as G; n = np.arange(len(F))
        for c in range(4): ok = np.isfinite(M[:, c]); M[:, c] = np.interp(n, n[ok], M[ok, c]); M[:, c] = np.median(M[:, c]) if c > 1 else (G(medfilt(M[:, c], 9), 2.5) if len(F) > 30 else M[:, c])
        list(e.map(one, [(f, *M[i]) for i, f in enumerate(F)], chunksize=8))
    print(len(F), 'frames of clothes')
