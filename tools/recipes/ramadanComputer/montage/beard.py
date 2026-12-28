"""S115: his beard must keep its own colour under coloured clothes. The clothes mask (cl_) had taken the shaded strip of beard under the chin: it is the cloth that lies between the face and the skin of the neck.
python beard.py <cut folder, e.g. m02> [test frame ...]      reads cl_####.webp + me_####.webp, writes cb_####.webp (clothes without the beard)."""
import sys, os, glob, json, cv2, numpy as np
from concurrent.futures import ProcessPoolExecutor as PP
D = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../../../motion-library/public_ram/cut/' + sys.argv[1]) + '/'
def load(n): return cv2.imread(f'{D}cl_{n}.webp', -1), cv2.imread(f'{D}me_{n}.webp', -1)
def find(n):      # columns where cloth lies between two runs of skin: (x, end of the face, start of the neck)
    c, m = load(n); P = (m[..., 3] > 128) & (c[..., 3] < 110); ys, xs = np.where(P[:700]);
    if len(ys) < 500: return n, None, []
    top = int(ys.min()); head = P[top:top + 260]; hx = np.where(head[60:200].sum(0) > 25)[0]
    if len(hx) < 60: return n, None, []
    x0, x1 = int(hx.min()), int(hx.max()); H = (x1 - x0) * 1.32; pts = []; hsv = cv2.cvtColor(m[..., :3], cv2.COLOR_BGR2HSV)
    for x in range(x0, x1 + 1):
        col = P[top:min(1080, top + int(H * 1.75)), x].astype(np.int8); d = np.diff(np.r_[0, col, 0]); a, b = np.where(d == 1)[0], np.where(d == -1)[0]; R = [(p, q) for p, q in zip(a, b) if q - p >= 5]
        for (p, q), (r, s) in zip(R, R[1:]):
            if q > H * .62 and 4 <= r - q <= H * .34 and hsv[top + r + 1:top + min(s, r + 9), x, 2].mean() > 70: pts.append((x, top + q, top + r)); break
    return n, (x0, x1, top, H), pts
def write(a):
    n, box, cf, pts = a; c, m = load(n)
    if box and cf is not None:
        x0, x1, top, H = box; P = (m[..., 3] > 128) & (c[..., 3] < 110); M = np.zeros(c.shape[:2], np.float32); known = {x: (q, r) for x, q, r in pts}
        for x in range(x0, x1 + 1):
            y = np.polyval(cf, x - (x0 + x1) / 2); col = np.where(P[top:int(top + H * 1.02), x])[0]
            if len(col) < 20: continue
            q = top + int(col.max()); e = known[x][1] if x in known else min(y, top + H * 1.28)
            if e > q - 40: M[int(max(top + H * .55, q - 40)):int(round(e)) + 1, x] = 1
        M = cv2.morphologyEx(M, cv2.MORPH_CLOSE, np.ones((5, 9), np.uint8)); M = cv2.GaussianBlur(M, (0, 0), 1.3); c = c.copy(); c[..., 3] = (c[..., 3] * (1 - np.clip(M * 1.25, 0, 1))).astype(np.uint8)
    cv2.imwrite(f'{D}cb_{n}.webp', c, [cv2.IMWRITE_WEBP_QUALITY, 90]); return n
if __name__ == '__main__':
    N = [os.path.basename(f)[3:7] for f in sorted(glob.glob(D + 'cl_*.webp'))]; want = [int(x) for x in sys.argv[2:]]; use = [n for n in N if not want or any(abs(int(n) - w) <= 4 for w in want)]
    with PP(6) as e: F = dict((n, (b, p)) for n, b, p in e.map(find, use, chunksize=8))
    fit = {}
    for n, (b, p) in F.items():
        if b and len(p) >= 25: q = np.array(p, float); k = q[:, 2]; md = np.median(k); s = np.abs(k - md) < 60; fit[int(n)] = np.polyfit(q[s, 0] - (b[0] + b[1]) / 2, k[s] - b[2], 2) if s.sum() > 20 else None
    fit = {k: v for k, v in fit.items() if v is not None and -.02 < v[0] < -.0004}; J = []
    for n in use:
        i = int(n); near = [fit[j] for j in range(i - 4, i + 5) if j in fit]; b, p = F[n]; cf = np.median(near, 0) + [0, 0, b[2]] if near and b and (i in fit or len(near) >= 4) else None
        if not want or i in want: J.append((n, b, cf, p))
    with PP(6) as e: list(e.map(write, J, chunksize=8))
    print(len(J), 'frames, beard found on', sum(j[2] is not None for j in J))
