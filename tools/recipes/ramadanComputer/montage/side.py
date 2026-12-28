"""Which side of him is free in every planned clip (Aly S32: right or left, by where he stands and where he looks).  python side.py  -> <montage_work>/ex/side.json {clip: {l, r, face, look, side}}  (1920 px; l / r = outer edges of his body with arms, look < 0 = head turned to the left of the picture)"""
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from ep import EP
import json, sys, os, subprocess, numpy as np, cv2; from concurrent.futures import ThreadPoolExecutor as TP
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from plan import C
E = 'projects/2026-12-07 youtube ramadanComputer/input/' + EP + '/'; TL = json.load(open(E + 'montage_work/ex/tl.json')); W, H = 640, 360
def fr(t):
    q = next((q for q in TL if q[0] <= t < q[1]), None)
    if not q: return None
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{q[2] + t - q[0]:.3f}', '-i', E + EP + '_LIGHT.mp4', '-frames:v', '1', '-vf', f'scale={W}:{H}', '-pix_fmt', 'bgr24', '-f', 'rawvideo', '-'], capture_output=True).stdout; return np.frombuffer(p, np.uint8).reshape(H, W, 3) if len(p) == W * H * 3 else None
def main():
    J = [(c[0], c[1] + c[2] * (i + .5) / 9) for c in C if c[5] == 'alpha' for i in range(9)]
    with TP(10) as e: F = list(e.map(lambda j: fr(j[1]), J))
    bg = np.median(np.stack([f for f in F[::5] if f is not None]), 0).astype(np.int16); D = {}
    for (n, t), f in zip(J, F):
        if f is None: continue
        m = (np.abs(f.astype(np.int16) - bg).max(2) > 34).astype(np.uint8); m[:, :60] = 0; m[:, 560:] = 0; m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5))); k, L, S, _ = cv2.connectedComponentsWithStats(cv2.dilate(m, np.ones((9, 9))))
        if k < 2: continue
        b = (L == 1 + np.argmax(S[1:, 4])) & (m > 0); xs = np.where(b.sum(0) > 6)[0]; y = cv2.cvtColor(f, cv2.COLOR_BGR2YCrCb); sk = b & (y[:, :, 1] > 138) & (y[:, :, 1] < 182) & (y[:, :, 0] > 60); sk[190:] = 0; fy, fx = np.where(sk)
        if len(xs) < 20 or len(fx) < 60: continue
        top = fy < np.percentile(fy, 70); cx = np.median(fx[top]); tor = np.where(b[200:300].sum(0) > 45)[0]; hair = np.where(b[max(0, int(fy.min()) - 14):int(fy.min()) + 6].sum(0) > 3)[0]; D.setdefault(n, []).append((xs[0] * 3, xs[-1] * 3, cx * 3, ((cx - hair.mean()) * 3 if len(hair) else 0)))
    out = {}
    for n, v in D.items(): a = np.array(v); out[n] = dict(l=int(np.percentile(a[:, 0], 15)), r=int(np.percentile(a[:, 1], 85)), face=int(np.median(a[:, 2])), look=round(float(np.median(a[:, 3])), 1))
    json.dump(out, open(E + 'montage_work/ex/side.json', 'w')); 
    for n, o in out.items(): print(f"{n:9s} left free {o['l']:5d}  right free {1920 - o['r']:5d}  face {o['face']:5d}  look {o['look']}")
if __name__ == '__main__': main()
