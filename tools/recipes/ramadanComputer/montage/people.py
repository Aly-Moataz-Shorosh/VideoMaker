"""Intro, S14 S22 S29: famous people cut out of their real films and printed like the outro (two inks, dots, a paper edge).  python people.py <name> [...] | python people.py sheet
name: film, first second, seconds, the part of the frame to look at (0-1: x0 y0 x1 y1), how much of him to keep under the head (in head heights), mirrored"""
import cv2, sys, os, glob, numpy as np
P = {'dahih0': ('dahih_talk', 1097.95, 2.40, (0, 0, 1, 1), 2.1, 0), 'dahih': ('dahih_talk', 1120.95, 5.00, (0, 0, 1, 1), 3.4, 0), 'vs0': ('vsauce_tedx', 780.35, 1.25, (.15, .02, .85, 1), 2.7, 0), 'vs1': ('vsauce_tedx', 825.30, 5.20, (.34, .02, .90, .92), 3.6, 0), 'hopper': ('hopper_nanosecond', 39.40, 5.00, (.02, .02, .98, .97), 3.0, 0), 'jifri': ('jifri', 0, 6.0, (.315, 0, .99, 1), 9, 0), 'dennett_t': ('dennett', 45.10, 5.80, (.42, 0, 1, 1), 2.7, 0), 'jt_a': ('jif_term', 8.96, 4.06, (.04, 0, .96, .735), 2.35, 0), 'jt_b': ('jif_term', 18.84, 3.0, (.04, 0, .96, .735), 2.35, 0), 'waleed': ('waleed', 149.44, 4.44, (.47, .06, 1, .90), 2.6, 0), 'jobs': ('jobs_stanford', 307.40, 4.35, (0, 0, 1, .86), 2.6, 0)}
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/people_times.py').read()) if os.path.exists(os.path.dirname(os.path.abspath(__file__)) + '/people_times.py') else None
GAM = {'hopper': 1.9, 'dahih': 1.45, 'dahih0': 1.45, 'jifri': .62, 'jt_a': .75, 'jt_b': .75, 'dennett_t': .7}
BONE, INK, RED = np.array([150, 181, 210], np.float32), np.array([11, 12, 20], np.float32), np.array([27, 44, 168], np.float32); OUT = 'motion-library/public_ram/ppl/'; H = 960
def run(n):
    import onnxruntime as ort; from scipy.ndimage import gaussian_filter1d as G
    f, a, d, (x0, y0, x1, y1), keep, flip = P[n]; c = cv2.VideoCapture(f'G:/Temp/ram/vid/{f}.mp4'); N = round(d * 30); so = ort.SessionOptions(); so.intra_op_num_threads = 6; s = ort.InferenceSession('tools/models/rvm_mobilenetv3_fp32.onnx', so, providers=['CPUExecutionProvider']); mem = [np.zeros([1, 1, 1, 1], np.float32)] * 4; F, A = [], []; fps = c.get(5); last = -1; im = None
    c.set(1, int(a * fps)); k0 = int(a * fps); k = k0 - 1
    for i in range(N):
        want = int((a + i / 30) * fps)
        while k < want or im is None: ok, im = c.read(); k += 1
        h, w = im.shape[:2]; q = im[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]; z = max(1, 720 / q.shape[0]); q = cv2.resize(q, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC)
        _, p, *mem = s.run(None, {'src': cv2.cvtColor(q, cv2.COLOR_BGR2RGB).astype(np.float32).transpose(2, 0, 1)[None] / 255, **{f'r{j + 1}i': mem[j] for j in range(4)}, 'downsample_ratio': np.array([.45], np.float32)}); F.append(q); A.append(p[0, 0])
    # steady crop: his middle and the top of his head, smoothed
    X, T, W = [], [], []
    for p in A:
        m = p > .5; r = np.where(m.sum(1) > 12)[0]; t = r[0] if len(r) else 0; b = np.where(m[t:t + 110].any(0))[0]; X.append(b.mean() if len(b) else np.nan); T.append(t)
    X = np.array(X, float); ok = np.isfinite(X); X = np.interp(np.arange(N), np.where(ok)[0], X[ok]); X = G(X, 9); T = G(np.array(T, float), 12); hd = np.median([np.ptp(np.where(p[int(t):int(t) + 90] > .5)[1]) if (p[int(t):int(t) + 90] > .5).any() else 90 for p, t in zip(A, T)])
    hh = np.median([f_.shape[0] for f_ in F]) - np.median(T); crop = min(hh, keep * hd * 1.25); z = H / crop; o = OUT + n; os.makedirs(o, exist_ok=True); WW = 1200; yy, xx = np.mgrid[0:H + 40, 0:WW].astype(np.float32); per = 6.4; u, v = (xx + yy) * .7071 * np.pi / per, (xx - yy) * .7071 * np.pi / per; dot = (np.cos(u) * np.cos(v)) * .5
    lo, hi = np.percentile(np.concatenate([cv2.cvtColor(q, cv2.COLOR_BGR2GRAY)[p > .7][::97] for q, p in zip(F, A)]), (4, 96)); cla = cv2.createCLAHE(2.2, (6, 6))
    for i, (q, p) in enumerate(zip(F, A)):
        M = np.float32([[z, 0, WW / 2 - X[i] * z], [0, z, 40 - T[i] * z]]); g = cla.apply(cv2.cvtColor(q, cv2.COLOR_BGR2GRAY)); g = cv2.warpAffine(g, M, (WW, H + 40), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); al = cv2.warpAffine(p, M, (WW, H + 40), flags=cv2.INTER_LINEAR)
        g = g.astype(np.float32); g = np.clip((g - lo) / max(20, hi - lo), 0, 1) ** GAM.get(n, 1); g = np.clip(g + .55 * (g - cv2.GaussianBlur(g, (0, 0), 7)), 0, 1); k = np.clip((g + dot * .52 - .46) * 9 + .5, 0, 1)[..., None]; col = INK * (1 - k) + BONE * k
        al = np.clip((cv2.GaussianBlur(al, (0, 0), 1.6) - .45) * 6, 0, 1); n_, lb, st, _ = cv2.connectedComponentsWithStats((al > .4).astype(np.uint8)); 
        if n_ > 1: big = 1 + np.argmax(st[1:, 4]); al *= cv2.dilate((lb == big).astype(np.float32), np.ones((5, 5)))
        edge = cv2.GaussianBlur(cv2.dilate(al, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))), (0, 0), 1.2); col = col * al[..., None] + BONE * 1.08 * (1 - al[..., None]); cv2.imwrite(f'{o}/{i:04d}.webp', np.dstack([np.clip(col, 0, 255).astype(np.uint8), (edge * 255).astype(np.uint8)]), [cv2.IMWRITE_WEBP_QUALITY, 82])
    os.makedirs('G:/Temp/ram/ppl', exist_ok=True); import subprocess; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-i', f'G:/Temp/ram/vid/{f}.mp4', '-t', str(d), '-vn', '-ac', '1', '-ar', '48000', '-af', 'highpass=f=90', '-c:a', 'pcm_s24le', f'G:/Temp/ram/ppl/{n}.wav']); print(n, N, 'frames, zoom', round(z, 2), flush=True)
if __name__ == '__main__':
    if sys.argv[1] == 'sheet':
        R = []
        for n in P:
            f = sorted(glob.glob(OUT + n + '/*.webp'))
            for k in (.1, .5, .9):
                if f: m = cv2.imread(f[int(len(f) * k)], -1).astype(np.float32); a = m[:, :, 3:] / 255; b = np.array([(27, 44, 168), (11, 12, 20)][list(P).index(n) % 2], np.float32); R.append(cv2.resize((m[:, :, :3] * a + b * (1 - a)).astype(np.uint8), (360, 300), interpolation=3))
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack(R[i:i + 6]) for i in range(0, len(R) - len(R) % 6, 6)] + ([np.hstack(R[-(len(R) % 6):] + [np.zeros((300, 360, 3), np.uint8)] * (6 - len(R) % 6))] if len(R) % 6 else [])), [1, 90])
    else: [run(n) for n in sys.argv[1:]]
