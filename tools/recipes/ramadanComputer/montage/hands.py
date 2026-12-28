"""Where his two hands are on every frame (30 fps) of a stretch of his cut: skin-coloured blobs over the black shirt, face left out.  python hands.py <second> <seconds> <out.json>  -> [[left hand x, y, tip x, y] or null, [right ...] or null] per frame in 1920x1080 (left = left on the picture)"""
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from ep import EP
import sys, json, subprocess, numpy as np, cv2
E = 'projects/2026-12-07 youtube ramadanComputer/input/' + EP + '/'; TL = json.load(open(E + 'montage_work/ex/tl.json')); W, H = 960, 540
def frames(a, n):
    k = 0
    while k < n:
        t = a + k / 30; s, e, i = next(q for q in TL if q[0] <= t < q[1]); m = min(n - k, max(1, int(np.ceil((e - t) * 30 - 1e-6)))); p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{i + t - s:.4f}', '-i', E + EP + '_LIGHT.mp4', '-frames:v', str(m), '-vf', f'fps=30,scale={W}:{H}', '-pix_fmt', 'bgr24', '-f', 'rawvideo', '-'], capture_output=True).stdout
        f = np.frombuffer(p, np.uint8).reshape(-1, H, W, 3); yield from f; k += m
        for _ in range(m - len(f)): yield f[-1]
def track(a, d):
    n = round(d * 30); out = []; face = None; F = list(frames(a, n)); far = [f for q in range(8) for f in frames(min(TL[-1][1] - 1, max(0, a - 260 + q * 65)), 1)]; bg = np.median(np.stack(F[::max(1, n // 24)] + far), 0).astype(np.int16)
    for im in F:
        y = cv2.cvtColor(im, cv2.COLOR_BGR2YCrCb); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); m = ((y[:, :, 1] > 140) & (y[:, :, 1] < 180) & (y[:, :, 2] > 85) & (y[:, :, 2] < 125) & (y[:, :, 0] > 70) & (hsv[:, :, 1] > 55)).astype(np.uint8); m &= (np.abs(im.astype(np.int16) - bg).max(2) > 26).astype(np.uint8); m[:, :190] = 0; m[:, 760:] = 0; m[430:, :330] = 0; m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3))); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9))); c, L, S, C = cv2.connectedComponentsWithStats(m)
        B = sorted([(S[i][4], i) for i in range(1, c) if S[i][4] > 220], reverse=True)[:8]; f = [i for _, i in B if C[i][1] < 215 and 330 < C[i][0] < 660 and S[i][3] > 40]; f = min(f, key=lambda i: abs(C[i][0] - (face or 490)) + .4 * abs(C[i][1] - 110)) if f else None
        if f is not None: face = C[f][0]
        hs = [i for _, i in B if i != f and not (abs(C[i][0] - (face or 490)) < 45 and C[i][1] < 175)][:2]; r = []
        for i in hs: ys, xs = np.where(L == i); cx, cy = C[i]; s = -1 if cx < (face or 490) else 1; q = np.argmax(np.hypot(xs - (face or 490), (ys - 330) * .6)); r.append([round(2 * cx, 1), round(2 * cy, 1), int(2 * xs[q]), int(2 * ys[q])])
        r = [h for h in r if np.hypot(h[0] - 1250, h[1] - 554) > 30]; r.sort(); fx = 2 * (face or 490); out.append([next((h for h in r if h[0] < fx), None), next((h for h in r[::-1] if h[0] >= fx), None)])
    return out
if __name__ == '__main__':
    a, d = float(sys.argv[1]), float(sys.argv[2]); o = track(a, d); json.dump(o, open(sys.argv[3], 'w')); print(len(o), 'frames, left seen', sum(h[0] is not None for h in o), 'right seen', sum(h[1] is not None for h in o)); print([[int(v) for v in h[0][:2]] if h[0] else None for h in o[::15]]); print([[int(v) for v in h[1][:2]] if h[1] else None for h in o[::15]])
