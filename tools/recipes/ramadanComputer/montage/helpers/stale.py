"""Is every clip in the montage really made from the PRESENT code?  (m40 was not: code 13:21, clip 11:32, and four notes were ticked.)
1) from motion-library: node src/ram/render.mjs png <dir> id:frame ...   2) python stale.py <dir>     -> the scenes whose picture differs from their clip."""
import sys, os, re, glob, subprocess, numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor as TP
sys.stdout.reconfigure(encoding='utf-8'); W, H = 480, 270
def one(f):
    c, n = re.match(r'(.+)_(\d+)\.png$', os.path.basename(f)).groups(); a = cv2.imread(f, -1)
    if a is None: return None
    a = a.astype(np.float32); a = a[..., :3] * (a[..., 3:] / 255) if a.shape[2] == 4 else a; a = cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA)
    d = subprocess.run(['ffmpeg', '-v', 'error', '-threads', '2', '-ss', f'{max(0, int(n) - .5) / 30:.4f}', '-i', f'G:/Temp/ram/clips/{c}.mov', '-frames:v', '1', '-vf', f'scale={W}:{H}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-'], capture_output=True).stdout
    if len(d) != W * H * 4: return c, int(n), 999., 999.
    b = np.frombuffer(d, np.uint8).reshape(H, W, 4).astype(np.float32); b = b[..., :3] * (b[..., 3:] / 255); x = np.abs(a - b).max(-1); return c, int(n), float(x.mean()), float((x > 40).mean() * 100)
with TP(4) as e: R = [r for r in e.map(one, sorted(glob.glob(sys.argv[1] + '/*.png'))) if r]
print(len(R), 'frames compared'); [print(f'{c:12} frame {n:5} mean {m:6.2f}  different area {p:5.1f} %') for c, n, m, p in sorted(R, key=lambda r: -r[3])[:32]]
