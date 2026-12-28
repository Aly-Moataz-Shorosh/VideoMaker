"""His own shot at any second of the timeline, read from the phone original exactly as Premiere 2020 shows it, with the series colour (deeper.cube + depth.png of natural.py). 30 fps, bgr24.
His phone writes HDR (HLG, BT.2020). Premiere 2020 turns its wide colours into Rec.709 (gamma 2.2) BEFORE the look, and blends the depth picture in linear light. Measured 2026-12-27 on Premiere's own screen: mean error 1.0 of 255 this way, 5.8 when the file was read as plain Rec.709 (that older version looked paler than Premiere). The look he chose on 2026-12-27 = deeper.cube as Premiere shows it.
for im in shot(timeline clips [[start, end, in], ...], recording, cube, depth png, first second, frames): ..."""
import subprocess, os, re, numpy as np, cv2
W, H = 1920, 1080
def stretches(TL, a, N):      # source seconds of the N frames, split where his edit cuts
    src = lambda t: next((i + t - s for s, e, i in TL if s <= t < e), None) or min((abs(t - e), i + e - s - 1 / 60) for s, e, i in TL)[1]; w = [src(a + k / 30 + 1e-4) for k in range(N)]; o = [[w[0]]]
    for p, q in zip(w, w[1:]): o[-1].append(q) if abs(q - p - 1 / 30) < .004 else o.append([q])
    return o
P = np.array([[1.6605, -.5876, -.0728], [-.1246, 1.1329, -.0083], [-.0182, -.1006, 1.1187]])      # BT.2020 -> Rec.709 colours, linear light
HALF = np.array([-.0033, .0016, -.0042])      # Premiere's 10-bit colour middle sits half a step lower than ffmpeg's (a touch greener)
def read_cube(f): L = open(f).read().split('\n'); n = int(next(l for l in L if 'SIZE' in l).split()[1]); return np.array([[float(x) for x in l.split()] for l in L if re.match(r'^[-\d.]+(e-?\d+)? [-\d.]+(e-?\d+)? [-\d.]+(e-?\d+)?$', l.strip())]).reshape(n, n, n, 3)      # [blue][green][red]
def write_cube(f, C): open(f, 'w').write(f'LUT_3D_SIZE {len(C)}\n' + '\n'.join('%.6f %.6f %.6f' % tuple(v) for v in C.reshape(-1, 3)) + '\n')
def to709(x): return np.clip(np.clip(x, 0, 1) ** 2.2 @ P.T, 0, 1) ** (1 / 2.2)
def grid(n=65): g = np.linspace(0, 1, n); b, gr, r = np.meshgrid(g, g, g, indexing='ij'); return np.stack([r, gr, b], -1)
def sample(C, x):
    from scipy.ndimage import map_coordinates as mc
    q = x.reshape(-1, 3).T * (len(C) - 1); return np.stack([mc(C[..., k], [q[2], q[1], q[0]], order=1) for k in range(3)], 1).reshape(x.shape)
def premiere(cube):      # one cube = Premiere's colour change + the look; made again when the look is newer
    o = cube[:-5] + '_as_premiere.cube'
    if not os.path.exists(o) or os.path.getmtime(o) < os.path.getmtime(cube): write_cube(o, sample(read_cube(cube), to709(grid() + HALF)))
    return o
def shot(TL, rec, cube, depth, a, N):
    D = (1 - cv2.imread(depth, -1)[:, :, 3:].astype(np.float32) / 255) ** (1 / 2.2); cube = premiere(cube); rng = np.random.default_rng(0); noise = rng.uniform(-.5, .5, (H, W + 64, 1)).astype(np.float32)
    vf = "scale=in_color_matrix=bt2020:in_range=tv:out_range=pc,format=gbrp16le,lut3d=file='" + cube.replace(':', '\\:') + "':interp=tetrahedral,format=bgr24"
    for w in stretches(TL, a, N):
        q = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-read_intervals', f'{max(w[0] - 1, 0):.3f}%{w[-1] + .5:.3f}', '-show_entries', 'packet=pts_time', '-of', 'csv=p=0', rec], capture_output=True, text=True).stdout
        pts = np.array(sorted({float(x.strip(',')) for x in q.split() if x.strip(',') not in ('', 'N/A')})); idx = [int(np.searchsorted(pts, t + .001, 'right')) - 1 for t in w]; assert idx[0] >= 0 and max(t - pts[i] for t, i in zip(w, idx)) < .035, 'recording frame missing'
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{max(pts[idx[0]] - .004, 0):.4f}', '-i', rec, '-frames:v', str(idx[-1] - idx[0] + 1), '-fps_mode', 'passthrough', '-vf', vf, '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, bufsize=W * H * 3); cur = idx[0] - 1
        for i in idx:      # the last frame that started at or before this moment
            while cur < i: f = np.frombuffer(p.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3); cur += 1
            x = int(rng.integers(0, 64)); yield np.clip(f * D + noise[:, x:x + W], 0, 255).round().astype(np.uint8)
        p.stdout.close(); p.wait()
